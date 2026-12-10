package com.muazzin.diary

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import java.nio.charset.StandardCharsets

@RunWith(AndroidJUnit4::class)
class DiaryEncryptedStorageInstrumentedTest {
    @Test
    fun normalDiaryRecordsMigrateAndRemainEncrypted() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        val storage = DiaryEncryptedStorage.getInstance(context)
        assertTrue(JSONObject(storage.initialize()).getBoolean("ok"))

        val secret = "normal-diary-secret-" + System.nanoTime()
        val legacyLocal = JSONArray()
            .put(JSONObject().put("key", "instrumentation-test-key").put("value", secret))
        val migratedLocal = JSONObject(storage.importLocalStorage(legacyLocal.toString()))
        assertTrue(migratedLocal.getBoolean("ok"))
        assertEquals(secret, JSONObject(storage.getItem("instrumentation-test-key")).getString("value"))

        val changedLegacy = JSONArray()
            .put(JSONObject().put("key", "instrumentation-test-key").put("value", "must-not-overwrite"))
        storage.importLocalStorage(changedLegacy.toString())
        assertEquals("migration marker prevents stale legacy overwrite", secret,
            JSONObject(storage.getItem("instrumentation-test-key")).getString("value"))

        val safetyJson = JSONObject().put("notes", "[]").put("trash", "[]").toString()
        val safetyEntries = JSONArray().put(JSONObject().put("key", "latest").put("json", safetyJson))
        val safetyImport = JSONObject(storage.importIndexedDbChunk(
            "diary_diary_safety_v1", "snapshots", safetyEntries.toString(), false
        ))
        assertTrue(safetyImport.getBoolean("ok"))
        assertFalse("migration must not be marked complete before whole-store verification",
            JSONObject(storage.isMigrationComplete("diary_diary_safety_v1", "snapshots")).getBoolean("value"))
        val wrongSafetyFinalize = JSONObject(storage.finalizeIndexedDbMigration(
            "diary_diary_safety_v1", "snapshots", 2
        ))
        assertFalse("wrong expected count must fail closed", wrongSafetyFinalize.getBoolean("ok"))
        assertFalse("failed count verification must not leave a completion marker",
            JSONObject(storage.isMigrationComplete("diary_diary_safety_v1", "snapshots")).getBoolean("value"))
        val safetyFinalize = JSONObject(storage.finalizeIndexedDbMigration(
            "diary_diary_safety_v1", "snapshots", 1
        ))
        assertTrue(safetyFinalize.getBoolean("ok"))
        assertTrue(safetyFinalize.getBoolean("complete"))
        assertEquals(safetyJson, JSONObject(storage.getIndexedDb(
            "diary_diary_safety_v1", "snapshots", "latest"
        )).getString("json"))

        val featureJson = JSONObject().put("id", "instrumentation-record")
            .put("kind", "documents").put("title", secret).toString()
        val featureEntries = JSONArray().put(JSONObject().put("key", "instrumentation-record").put("json", featureJson))
        val featureImport = JSONObject(storage.importIndexedDbChunk(
            "diary_me_features_v1", "records", featureEntries.toString(), false
        ))
        assertTrue(featureImport.getBoolean("ok"))
        val featureFinalize = JSONObject(storage.finalizeIndexedDbMigration(
            "diary_me_features_v1", "records", 1
        ))
        assertTrue(featureFinalize.getBoolean("ok"))
        assertTrue(featureFinalize.getBoolean("complete"))
        val allFeatures = JSONObject(storage.getAllIndexedDb("diary_me_features_v1", "records"))
            .getJSONArray("entries")
        assertEquals(1, allFeatures.length())
        assertEquals(featureJson, allFeatures.getJSONObject(0).getString("json"))

        val reminders = JSONArray().put(JSONObject().put("id", "test-reminder").put("title", secret)).toString()
        storage.importNativePreferences("native:diary_reminders_native_v1", mapOf("items" to reminders))
        assertEquals(reminders, storage.getNativePreference(
            "native:diary_reminders_native_v1", "items", "[]"
        ))
        storage.putNativePreference("native:diary_reminders_native_v1", "auto_items", "[]")
        assertEquals("[]", storage.getNativePreference(
            "native:diary_reminders_native_v1", "auto_items", "[]"
        ))

        val reminderTitle = "Private reminder title " + System.nanoTime()
        val encryptedTitle = storage.encryptReminderIntentField("title", reminderTitle)
        assertFalse("PendingIntent must not contain reminder title in plaintext", encryptedTitle.contains(reminderTitle))
        assertEquals(reminderTitle, storage.decryptReminderIntentField("title", encryptedTitle))
        val reminderDetails = "Private reminder details " + System.nanoTime()
        val encryptedDetails = storage.encryptReminderIntentField("details", reminderDetails)
        assertFalse("PendingIntent must not contain reminder details in plaintext", encryptedDetails.contains(reminderDetails))
        assertEquals(reminderDetails, storage.decryptReminderIntentField("details", encryptedDetails))
        val soundUri = "content://private.example/reminder-sound"
        val encryptedSoundUri = storage.encryptReminderIntentField("soundUri", soundUri)
        assertFalse("PendingIntent must not contain custom sound URI in plaintext", encryptedSoundUri.contains(soundUri))
        assertEquals(soundUri, storage.decryptReminderIntentField("soundUri", encryptedSoundUri))

        val privateLockerDenied = JSONObject(storage.getIndexedDb(
            "diary_private_locker_v1", "records", "private-test"
        ))
        assertFalse("Private Locker must remain outside this encryption bridge",
            privateLockerDenied.getBoolean("ok"))

        val dbFile = context.getDatabasePath("my_diary_encrypted_local_data.db")
        assertTrue("encrypted storage database should exist", dbFile.isFile)
        val relatedFiles = dbFile.parentFile?.listFiles()
            ?.filter { it.name.startsWith(dbFile.name) } ?: emptyList()
        assertTrue("encrypted database files should be present", relatedFiles.isNotEmpty())
        val plaintextFound = relatedFiles.any {
            String(it.readBytes(), StandardCharsets.ISO_8859_1).contains(secret)
        }
        assertFalse("plaintext Diary data must not appear in the encrypted database files", plaintextFound)
    }
}
