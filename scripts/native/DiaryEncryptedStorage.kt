package com.muazzin.diary

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.webkit.JavascriptInterface
import android.util.Base64
import org.json.JSONArray
import org.json.JSONObject
import java.nio.charset.StandardCharsets
import java.security.KeyStore
import java.security.MessageDigest
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec

/** AES-256-GCM encrypted backing store for My Diary's ordinary local data.
 * Private Locker's existing IndexedDB database is deliberately not accepted here.
 */
class DiaryEncryptedStorage(context: Context) {
    companion object {
        private const val KEY_ALIAS = "my_diary_local_data_aes_gcm_v1"
        private const val DATABASE_NAME = "my_diary_encrypted_local_data.db"
        private const val DATABASE_VERSION = 1
        private const val LOCAL_STORAGE_NAMESPACE = "web:localStorage"
        private const val MAX_VALUE_BYTES = 48 * 1024 * 1024
        private const val MAX_IMPORT_BYTES = 96 * 1024 * 1024
        @Volatile private var sharedInstance: DiaryEncryptedStorage? = null

        fun getInstance(context: Context): DiaryEncryptedStorage =
            sharedInstance ?: synchronized(this) {
                sharedInstance ?: DiaryEncryptedStorage(context.applicationContext).also { sharedInstance = it }
            }

        private fun allowedStore(database: String, store: String): Boolean =
            (database == "diary_diary_safety_v1" && store == "snapshots") ||
            (database == "diary_me_features_v1" && store == "records")
    }

    private val lock = Any()
    private val helper = EncryptedStorageDb(context.applicationContext)
    @Volatile private var cachedKey: SecretKey? = null

    private class EncryptedStorageDb(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {
        override fun onConfigure(db: SQLiteDatabase) {
            super.onConfigure(db)
            db.rawQuery("PRAGMA secure_delete=ON", null).use { cursor -> if (cursor.moveToFirst()) cursor.getInt(0) }
            db.setForeignKeyConstraintsEnabled(true)
        }

        override fun onCreate(db: SQLiteDatabase) {
            db.execSQL(
                "CREATE TABLE records (namespace TEXT NOT NULL, key_hash TEXT NOT NULL, " +
                    "key_iv BLOB NOT NULL, key_ciphertext BLOB NOT NULL, value_iv BLOB NOT NULL, " +
                    "value_ciphertext BLOB NOT NULL, ordinal INTEGER NOT NULL, updated_at INTEGER NOT NULL, " +
                    "PRIMARY KEY(namespace,key_hash))"
            )
            db.execSQL("CREATE INDEX records_namespace_order ON records(namespace,ordinal)")
            db.execSQL("CREATE TABLE migrations (name TEXT PRIMARY KEY NOT NULL, completed_at INTEGER NOT NULL)")
        }

        override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
            throw IllegalStateException("Unsupported encrypted Diary storage schema upgrade")
        }
    }

    private data class Sealed(val iv: ByteArray, val ciphertext: ByteArray)
    private data class Stored(val key: String, val value: String, val ordinal: Long)

    private fun jsonResult(block: () -> JSONObject): String = try {
        synchronized(lock) {
            block().put("ok", true).toString()
        }
    } catch (error: Throwable) {
        JSONObject().put("ok", false).put("error", safeError(error)).toString()
    }

    private fun safeError(error: Throwable): String =
        (error.message ?: error.javaClass.simpleName).take(240)

    private fun database(): SQLiteDatabase = helper.writableDatabase

    private fun ensureKey(db: SQLiteDatabase): SecretKey {
        cachedKey?.let { return it }
        val store = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        val existing = store.getKey(KEY_ALIAS, null) as? SecretKey
        if (existing != null) {
            cachedKey = existing
            return existing
        }
        val count = db.rawQuery("SELECT COUNT(*) FROM records", null).use { cursor ->
            if (cursor.moveToFirst()) cursor.getLong(0) else 0L
        }
        if (count > 0L) {
            throw IllegalStateException("Diary encryption key is missing; existing encrypted data was preserved")
        }
        val generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore")
        generator.init(
            KeyGenParameterSpec.Builder(
                KEY_ALIAS,
                KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
            )
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setKeySize(256)
                .setRandomizedEncryptionRequired(true)
                .setUserAuthenticationRequired(false)
                .build()
        )
        return generator.generateKey().also { cachedKey = it }
    }

    private fun seal(key: SecretKey, aad: String, plain: String): Sealed {
        val bytes = plain.toByteArray(StandardCharsets.UTF_8)
        require(bytes.size <= MAX_VALUE_BYTES) { "Diary record exceeds the safe encrypted storage limit" }
        val cipher = Cipher.getInstance("AES/GCM/NoPadding")
        cipher.init(Cipher.ENCRYPT_MODE, key)
        cipher.updateAAD(aad.toByteArray(StandardCharsets.UTF_8))
        return Sealed(cipher.iv, cipher.doFinal(bytes))
    }

    private fun unseal(key: SecretKey, aad: String, iv: ByteArray, ciphertext: ByteArray): String {
        val cipher = Cipher.getInstance("AES/GCM/NoPadding")
        cipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(128, iv))
        cipher.updateAAD(aad.toByteArray(StandardCharsets.UTF_8))
        return String(cipher.doFinal(ciphertext), StandardCharsets.UTF_8)
    }

    /** Protect reminder text and custom sound URI while stored in Android PendingIntents.
     * Notification text is still shown normally when the reminder fires.
     */
    fun encryptReminderIntentField(field: String, value: String): String = synchronized(lock) {
        require(field in setOf("title", "details", "soundUri")) { "Unsupported reminder intent field" }
        val secret = ensureKey(database())
        val sealed = seal(secret, "native:diary_reminder_intents_v1\u0000$field", value)
        Base64.encodeToString(sealed.iv + sealed.ciphertext, Base64.NO_WRAP)
    }

    fun decryptReminderIntentField(field: String, encoded: String): String = synchronized(lock) {
        require(field in setOf("title", "details", "soundUri")) { "Unsupported reminder intent field" }
        val raw = Base64.decode(encoded, Base64.NO_WRAP)
        require(raw.size >= 28) { "Encrypted reminder intent field is incomplete" }
        val secret = ensureKey(database())
        unseal(
            secret,
            "native:diary_reminder_intents_v1\u0000$field",
            raw.copyOfRange(0, 12),
            raw.copyOfRange(12, raw.size)
        )
    }

    private fun keyHash(key: String): String = MessageDigest.getInstance("SHA-256")
        .digest(key.toByteArray(StandardCharsets.UTF_8)).joinToString("") { (it.toInt() and 0xff).toString(16).padStart(2, '0') }

    private fun readStored(db: SQLiteDatabase, secret: SecretKey, namespace: String, key: String): Stored? {
        val hash = keyHash(key)
        db.rawQuery(
            "SELECT key_iv,key_ciphertext,value_iv,value_ciphertext,ordinal FROM records WHERE namespace=? AND key_hash=?",
            arrayOf(namespace, hash)
        ).use { cursor ->
            if (!cursor.moveToFirst()) return null
            val storedKey = unseal(secret, "$namespace\u0000key", cursor.getBlob(0), cursor.getBlob(1))
            if (storedKey != key) throw SecurityException("Encrypted Diary key integrity check failed")
            val value = unseal(secret, "$namespace\u0000value\u0000$key", cursor.getBlob(2), cursor.getBlob(3))
            return Stored(storedKey, value, cursor.getLong(4))
        }
    }

    private fun writeStored(db: SQLiteDatabase, secret: SecretKey, namespace: String, key: String, value: String, preferredOrdinal: Long? = null) {
        val existing = readStored(db, secret, namespace, key)
        val ordinal = existing?.ordinal ?: preferredOrdinal ?: db.rawQuery(
            "SELECT COALESCE(MAX(ordinal),-1)+1 FROM records WHERE namespace=?", arrayOf(namespace)
        ).use { cursor -> if (cursor.moveToFirst()) cursor.getLong(0) else 0L }
        val sealedKey = seal(secret, "$namespace\u0000key", key)
        val sealedValue = seal(secret, "$namespace\u0000value\u0000$key", value)
        val values = ContentValues().apply {
            put("namespace", namespace)
            put("key_hash", keyHash(key))
            put("key_iv", sealedKey.iv)
            put("key_ciphertext", sealedKey.ciphertext)
            put("value_iv", sealedValue.iv)
            put("value_ciphertext", sealedValue.ciphertext)
            put("ordinal", ordinal)
            put("updated_at", System.currentTimeMillis())
        }
        val row = db.insertWithOnConflict("records", null, values, SQLiteDatabase.CONFLICT_REPLACE)
        if (row < 0) throw IllegalStateException("Encrypted Diary record could not be saved")
    }

    private fun allStored(db: SQLiteDatabase, secret: SecretKey, namespace: String): List<Stored> {
        val result = ArrayList<Stored>()
        db.rawQuery(
            "SELECT key_iv,key_ciphertext,value_iv,value_ciphertext,ordinal FROM records WHERE namespace=? ORDER BY ordinal ASC",
            arrayOf(namespace)
        ).use { cursor ->
            while (cursor.moveToNext()) {
                val key = unseal(secret, "$namespace\u0000key", cursor.getBlob(0), cursor.getBlob(1))
                val value = unseal(secret, "$namespace\u0000value\u0000$key", cursor.getBlob(2), cursor.getBlob(3))
                result.add(Stored(key, value, cursor.getLong(4)))
            }
        }
        return result
    }

    private fun migrationDone(db: SQLiteDatabase, name: String): Boolean =
        db.rawQuery("SELECT 1 FROM migrations WHERE name=?", arrayOf(name)).use { it.moveToFirst() }

    private fun markMigration(db: SQLiteDatabase, name: String) {
        val values = ContentValues().apply { put("name", name); put("completed_at", System.currentTimeMillis()) }
        db.insertWithOnConflict("migrations", null, values, SQLiteDatabase.CONFLICT_REPLACE)
    }

    private fun idbNamespace(database: String, store: String): String {
        require(allowedStore(database, store)) { "This Diary database is not in the normal-data encryption scope" }
        return "web:idb:$database:$store"
    }

    private fun nativePreferenceNamespace(namespace: String): String {
        require(namespace == "native:diary_reminders_native_v1") { "This native preference namespace is not in the normal-data encryption scope" }
        return namespace
    }

    fun getNativePreference(namespace: String, key: String, defaultValue: String): String = synchronized(lock) {
        val safeNamespace = nativePreferenceNamespace(namespace)
        val db = database(); val secret = ensureKey(db)
        readStored(db, secret, safeNamespace, key)?.value ?: defaultValue
    }

    fun putNativePreference(namespace: String, key: String, value: String) = synchronized(lock) {
        val safeNamespace = nativePreferenceNamespace(namespace)
        val db = database(); val secret = ensureKey(db)
        writeStored(db, secret, safeNamespace, key, value)
    }

    fun importNativePreferences(namespace: String, values: Map<String, String>) = synchronized(lock) {
        val safeNamespace = nativePreferenceNamespace(namespace)
        val db = database(); val secret = ensureKey(db); val marker = "migration:$safeNamespace:v1"
        if (!migrationDone(db, marker)) {
            db.beginTransaction()
            try {
                values.entries.forEachIndexed { index, entry ->
                    writeStored(db, secret, safeNamespace, entry.key, entry.value, index.toLong())
                    if (readStored(db, secret, safeNamespace, entry.key)?.value != entry.value) {
                        throw SecurityException("Diary native reminder preference migration verification failed")
                    }
                }
                markMigration(db, marker)
                db.setTransactionSuccessful()
            } finally { db.endTransaction() }
        }
    }

    @JavascriptInterface
    fun initialize(): String = jsonResult {
        val db = database()
        val integrity = db.rawQuery("PRAGMA integrity_check", null).use { cursor ->
            if (cursor.moveToFirst()) cursor.getString(0) else "missing"
        }
        if (integrity != "ok") throw IllegalStateException("Encrypted Diary storage integrity check failed")
        ensureKey(db)
        JSONObject().put("schema", DATABASE_VERSION).put("cipher", "AES-256-GCM/AndroidKeyStore")
    }

    @JavascriptInterface
    fun getItem(key: String): String = jsonResult {
        val db = database(); val secret = ensureKey(db)
        val value = readStored(db, secret, LOCAL_STORAGE_NAMESPACE, key)?.value
        JSONObject().put("found", value != null).put("value", value)
    }

    @JavascriptInterface
    fun setItem(key: String, value: String): String = jsonResult {
        val db = database(); val secret = ensureKey(db)
        writeStored(db, secret, LOCAL_STORAGE_NAMESPACE, key, value)
        JSONObject()
    }

    @JavascriptInterface
    fun removeItem(key: String): String = jsonResult {
        val db = database(); ensureKey(db)
        db.delete("records", "namespace=? AND key_hash=?", arrayOf(LOCAL_STORAGE_NAMESPACE, keyHash(key)))
        JSONObject()
    }

    @JavascriptInterface
    fun clear(): String = jsonResult {
        val db = database(); ensureKey(db)
        db.delete("records", "namespace=?", arrayOf(LOCAL_STORAGE_NAMESPACE))
        JSONObject()
    }

    @JavascriptInterface
    fun length(): String = jsonResult {
        val db = database(); ensureKey(db)
        val count = db.rawQuery("SELECT COUNT(*) FROM records WHERE namespace=?", arrayOf(LOCAL_STORAGE_NAMESPACE)).use {
            if (it.moveToFirst()) it.getInt(0) else 0
        }
        JSONObject().put("value", count)
    }

    @JavascriptInterface
    fun keyAt(index: Int): String = jsonResult {
        val db = database(); val secret = ensureKey(db)
        val rows = allStored(db, secret, LOCAL_STORAGE_NAMESPACE)
        JSONObject().put("value", if (index >= 0 && index < rows.size) rows[index].key else JSONObject.NULL)
    }

    @JavascriptInterface
    fun keys(): String = jsonResult {
        val db = database(); val secret = ensureKey(db)
        val result = JSONArray()
        allStored(db, secret, LOCAL_STORAGE_NAMESPACE).forEach { result.put(it.key) }
        JSONObject().put("keys", result)
    }

    @JavascriptInterface
    fun importLocalStorage(itemsJson: String): String = jsonResult {
        require(itemsJson.toByteArray(StandardCharsets.UTF_8).size <= MAX_IMPORT_BYTES) { "Existing Diary data exceeds the safe migration limit" }
        val db = database(); val secret = ensureKey(db); val marker = "migration:localStorage:v1"
        if (!migrationDone(db, marker)) {
            val items = JSONArray(itemsJson)
            db.beginTransaction()
            try {
                for (i in 0 until items.length()) {
                    val item = items.getJSONObject(i)
                    val key = item.getString("key")
                    val value = item.getString("value")
                    writeStored(db, secret, LOCAL_STORAGE_NAMESPACE, key, value, i.toLong())
                    val check = readStored(db, secret, LOCAL_STORAGE_NAMESPACE, key)?.value
                    if (check != value) throw SecurityException("Diary local data verification failed")
                }
                markMigration(db, marker)
                db.setTransactionSuccessful()
            } finally { db.endTransaction() }
        }
        JSONObject().put("count", allStored(db, secret, LOCAL_STORAGE_NAMESPACE).size)
    }

    @JavascriptInterface
    fun isMigrationComplete(dbName: String, store: String): String = jsonResult {
        val namespace = idbNamespace(dbName, store)
        val db = database(); ensureKey(db)
        JSONObject().put("value", migrationDone(db, "migration:$namespace:v1"))
    }

    @JavascriptInterface
    fun importIndexedDbChunk(dbName: String, store: String, entriesJson: String, completeMigration: Boolean): String = jsonResult {
        require(entriesJson.toByteArray(StandardCharsets.UTF_8).size <= MAX_IMPORT_BYTES) { "Diary migration batch exceeds the safe storage limit" }
        val namespace = idbNamespace(dbName, store)
        val db = database(); val secret = ensureKey(db); val marker = "migration:$namespace:v1"
        if (!migrationDone(db, marker)) {
            val entries = JSONArray(entriesJson)
            db.beginTransaction()
            try {
                for (i in 0 until entries.length()) {
                    val entry = entries.getJSONObject(i)
                    val key = entry.getString("key")
                    val json = entry.getString("json")
                    writeStored(db, secret, namespace, key, json)
                    if (readStored(db, secret, namespace, key)?.value != json) throw SecurityException("Diary database migration verification failed")
                }
                db.setTransactionSuccessful()
            } finally { db.endTransaction() }
        }
        JSONObject().put("count", allStored(db, secret, namespace).size).put("complete", migrationDone(db, marker))
    }

    @JavascriptInterface
    fun finalizeIndexedDbMigration(dbName: String, store: String, expectedCount: Int): String = jsonResult {
        require(expectedCount >= 0) { "Diary migration expected record count is invalid" }
        val namespace = idbNamespace(dbName, store)
        val db = database(); val secret = ensureKey(db); val marker = "migration:$namespace:v1"
        val actualCount = allStored(db, secret, namespace).size
        if (!migrationDone(db, marker)) {
            if (actualCount != expectedCount) {
                throw SecurityException("Diary encrypted migration record count verification failed")
            }
            db.beginTransaction()
            try {
                // Recount inside the transaction before committing the completion marker.
                val verifiedCount = allStored(db, secret, namespace).size
                if (verifiedCount != expectedCount) throw SecurityException("Diary encrypted migration changed during verification")
                markMigration(db, marker)
                db.setTransactionSuccessful()
            } finally { db.endTransaction() }
        }
        val finalCount = allStored(db, secret, namespace).size
        if (finalCount != expectedCount) throw SecurityException("Diary encrypted migration final count verification failed")
        JSONObject().put("count", finalCount).put("complete", migrationDone(db, marker))
    }

    @JavascriptInterface
    fun getIndexedDb(dbName: String, store: String, key: String): String = jsonResult {
        val db = database(); val secret = ensureKey(db); val namespace = idbNamespace(dbName, store)
        val value = readStored(db, secret, namespace, key)?.value
        JSONObject().put("found", value != null).put("json", value)
    }

    @JavascriptInterface
    fun getAllIndexedDb(dbName: String, store: String): String = jsonResult {
        val db = database(); val secret = ensureKey(db); val namespace = idbNamespace(dbName, store)
        val entries = JSONArray()
        allStored(db, secret, namespace).forEach { row ->
            entries.put(JSONObject().put("key", row.key).put("json", row.value))
        }
        JSONObject().put("entries", entries)
    }

    @JavascriptInterface
    fun putIndexedDb(dbName: String, store: String, key: String, json: String): String = jsonResult {
        val namespace = idbNamespace(dbName, store)
        require(json.toByteArray(StandardCharsets.UTF_8).size <= MAX_VALUE_BYTES) { "Diary record exceeds the safe encrypted storage limit" }
        val db = database(); val secret = ensureKey(db)
        writeStored(db, secret, namespace, key, json)
        if (readStored(db, secret, namespace, key)?.value != json) throw SecurityException("Diary record verification failed")
        JSONObject()
    }

    @JavascriptInterface
    fun putIndexedDbBatch(dbName: String, store: String, entriesJson: String): String = jsonResult {
        require(entriesJson.toByteArray(StandardCharsets.UTF_8).size <= MAX_IMPORT_BYTES) { "Diary restore batch exceeds the safe encrypted storage limit" }
        val namespace = idbNamespace(dbName, store)
        val db = database(); val secret = ensureKey(db); val entries = JSONArray(entriesJson)
        db.beginTransaction()
        try {
            for (i in 0 until entries.length()) {
                val entry = entries.getJSONObject(i)
                val key = entry.getString("key")
                val json = entry.getString("json")
                writeStored(db, secret, namespace, key, json)
                if (readStored(db, secret, namespace, key)?.value != json) throw SecurityException("Diary restore batch verification failed")
            }
            db.setTransactionSuccessful()
        } finally { db.endTransaction() }
        JSONObject().put("count", entries.length())
    }

    @JavascriptInterface
    fun deleteIndexedDb(dbName: String, store: String, key: String): String = jsonResult {
        val namespace = idbNamespace(dbName, store)
        val db = database(); ensureKey(db)
        db.delete("records", "namespace=? AND key_hash=?", arrayOf(namespace, keyHash(key)))
        JSONObject()
    }
}
