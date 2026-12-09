#!/usr/bin/env python3
"""Install the native AES-GCM storage bridge into the extracted My Diary v13 project."""
from pathlib import Path
import shutil
import re

root = Path("diary-project/app/src/main")
main_activity = root / "java/com/muazzin/diary/MainActivity.kt"
if not main_activity.is_file():
    raise SystemExit("BLOCKED: original My Diary v13 MainActivity.kt is missing")

source_dir = Path("scripts/native")
kotlin_source = source_dir / "DiaryEncryptedStorage.kt"
bootstrap_source = source_dir / "diary-encrypted-storage-bootstrap.js"
test_source = source_dir / "DiaryEncryptedStorageInstrumentedTest.kt"
if not kotlin_source.is_file() or not bootstrap_source.is_file() or not test_source.is_file():
    raise SystemExit("BLOCKED: Diary encrypted-storage source or instrumentation test files are missing")

kotlin_target = root / "java/com/muazzin/diary/DiaryEncryptedStorage.kt"
asset_target = root / "assets/diary-encrypted-storage-bootstrap.js"
test_target = root.parent / "androidTest/java/com/muazzin/diary/DiaryEncryptedStorageInstrumentedTest.kt"
kotlin_target.parent.mkdir(parents=True, exist_ok=True)
asset_target.parent.mkdir(parents=True, exist_ok=True)
test_target.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(kotlin_source, kotlin_target)
shutil.copyfile(bootstrap_source, asset_target)
shutil.copyfile(test_source, test_target)

gradle_file = Path("diary-project/app/build.gradle.kts")
gradle_text = gradle_file.read_text(encoding="utf-8")
if "testInstrumentationRunner" not in gradle_text:
    version_match = re.search(r'(?m)^(\s*versionName\s*=\s*"[^"]+")$', gradle_text)
    if not version_match:
        raise SystemExit("BLOCKED: Android defaultConfig versionName insertion point missing")
    version_line = version_match.group(1)
    indent = version_line[:len(version_line) - len(version_line.lstrip())]
    insertion = version_match.end()
    gradle_text = gradle_text[:insertion] + "\n" + indent + 'testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"' + gradle_text[insertion:]
test_dependencies = (
    '    androidTestImplementation("androidx.test.ext:junit:1.2.1")',
    '    androidTestImplementation("androidx.test:runner:1.6.2")',
    '    androidTestImplementation("androidx.test:core:1.6.1")',
)
for dependency in test_dependencies:
    if dependency not in gradle_text:
        gradle_text = gradle_text.replace("dependencies {", "dependencies {\n" + dependency, 1)
gradle_file.write_text(gradle_text, encoding="utf-8")

text = main_activity.read_text(encoding="utf-8")
if "DiaryNativeEncryptedStorage" in text or "DiaryEncryptedStorage.getInstance(this)" in text:
    raise SystemExit("BLOCKED: encrypted storage bridge already appears in MainActivity; refusing duplicate patch")

property_anchor = "    private lateinit var webView: WebView"
if text.count(property_anchor) != 1:
    raise SystemExit("BLOCKED: expected exactly one original WebView property")
text = text.replace(property_anchor, property_anchor + "\n    private lateinit var diaryEncryptedStorage: DiaryEncryptedStorage", 1)

bridge_anchor = '        if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {'
if bridge_anchor not in text:
    raise SystemExit("BLOCKED: original WebView message-listener insertion point missing")
bridge_code = '''        // Install encrypted normal-Diary storage before the first document script runs.
        diaryEncryptedStorage = DiaryEncryptedStorage.getInstance(this)
        webView.addJavascriptInterface(diaryEncryptedStorage, "DiaryNativeEncryptedStorage")
        if (!WebViewFeature.isFeatureSupported(WebViewFeature.DOCUMENT_START_SCRIPT)) {
            throw IllegalStateException("Secure Diary storage requires a supported Android System WebView")
        }
        val diaryEncryptionBootstrap = assets.open("diary-encrypted-storage-bootstrap.js").bufferedReader().use { it.readText() }
        WebViewCompat.addDocumentStartJavaScript(
            webView,
            diaryEncryptionBootstrap,
            setOf("https://appassets.androidplatform.net")
        )

'''
text = text.replace(bridge_anchor, bridge_code + bridge_anchor, 1)
# Move the native Smart Reminder's persistent schedule copies out of clear SharedPreferences.
# Keep the old values until the encrypted copy has been read back and compared exactly.
old_reminder_storage = """    private fun readItems(context: Context): org.json.JSONArray {
        val raw = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(ITEMS, "[]") ?: "[]"
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeItems(context: Context, items: org.json.JSONArray) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(ITEMS, items.toString()).apply()
    }

    private fun readAutoItems(context: Context): org.json.JSONArray {
        val raw = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(AUTO_ITEMS, "[]") ?: "[]"
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeAutoItems(context: Context, items: org.json.JSONArray) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(AUTO_ITEMS, items.toString()).apply()
    }"""
new_reminder_storage = """    private const val ENCRYPTED_PREFS_NAMESPACE = "native:diary_reminders_native_v1"

    @Synchronized
    private fun ensureEncryptedReminderPreferences(context: Context) {
        val legacy = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        val oldItems = legacy.getString(ITEMS, null)
        val oldAutoItems = legacy.getString(AUTO_ITEMS, null)
        val migration = linkedMapOf<String, String>()
        if (oldItems != null) migration[ITEMS] = oldItems
        if (oldAutoItems != null) migration[AUTO_ITEMS] = oldAutoItems
        val encrypted = DiaryEncryptedStorage.getInstance(context)
        encrypted.importNativePreferences(ENCRYPTED_PREFS_NAMESPACE, migration)
        if (oldItems != null && encrypted.getNativePreference(ENCRYPTED_PREFS_NAMESPACE, ITEMS, "[]") != oldItems) {
            throw SecurityException("Diary reminder schedule encryption verification failed")
        }
        if (oldAutoItems != null && encrypted.getNativePreference(ENCRYPTED_PREFS_NAMESPACE, AUTO_ITEMS, "[]") != oldAutoItems) {
            throw SecurityException("Diary auto-reminder encryption verification failed")
        }
        val cleared = legacy.edit().remove(ITEMS).remove(AUTO_ITEMS).commit()
        if (!cleared || legacy.contains(ITEMS) || legacy.contains(AUTO_ITEMS)) {
            throw SecurityException("Legacy Diary reminder preferences could not be cleared after verification")
        }
    }

    private fun readItems(context: Context): org.json.JSONArray {
        ensureEncryptedReminderPreferences(context)
        val raw = DiaryEncryptedStorage.getInstance(context).getNativePreference(ENCRYPTED_PREFS_NAMESPACE, ITEMS, "[]")
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeItems(context: Context, items: org.json.JSONArray) {
        ensureEncryptedReminderPreferences(context)
        DiaryEncryptedStorage.getInstance(context).putNativePreference(ENCRYPTED_PREFS_NAMESPACE, ITEMS, items.toString())
    }

    private fun readAutoItems(context: Context): org.json.JSONArray {
        ensureEncryptedReminderPreferences(context)
        val raw = DiaryEncryptedStorage.getInstance(context).getNativePreference(ENCRYPTED_PREFS_NAMESPACE, AUTO_ITEMS, "[]")
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeAutoItems(context: Context, items: org.json.JSONArray) {
        ensureEncryptedReminderPreferences(context)
        DiaryEncryptedStorage.getInstance(context).putNativePreference(ENCRYPTED_PREFS_NAMESPACE, AUTO_ITEMS, items.toString())
    }"""

if old_reminder_storage not in text:
    raise SystemExit("BLOCKED: expected native Smart Reminder SharedPreferences block was not found exactly")
text = text.replace(old_reminder_storage, new_reminder_storage, 1)

# Web 659 does not understand the encrypted IndexedDB bridge. After this APK embeds
# Web 660, recovery must use the APK-bundled Web 660 instead of rolling back to Web 659.
old_recovery = """    private fun restorePreviousDiaryHtml(): Boolean {
        val current = diaryUpdatedHtmlFile()
        val previous = diaryPreviousHtmlFile()
        val prefs = diaryWebUpdatePrefs()
        return try {
            if (previous.isFile) {
                current.parentFile?.mkdirs()
                previous.copyTo(current, overwrite = true)
                val previousVersion = prefs.getInt("previousWebVersion", 0)
                val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
                prefs.edit()
                    .putInt("webVersion", previousVersion)
                    .putBoolean("forceDownloadedWebBundle", true)
                    .putInt("recoveryPinnedBundleVersion", bundledVersion)
                    .apply()
                true
            } else {
                if (current.exists()) current.delete()
                prefs.edit().putInt("webVersion", 0).putBoolean("forceDownloadedWebBundle", false).apply()
                false
            }
        } catch (error: Exception) {
            android.util.Log.e("MyDiaryRecovery", "Could not restore previous Diary bundle", error)
            false
        }
    }"""
new_recovery = """    private fun restorePreviousDiaryHtml(): Boolean {
        val current = diaryUpdatedHtmlFile()
        val previous = diaryPreviousHtmlFile()
        val prefs = diaryWebUpdatePrefs()
        val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
        return try {
            if (bundledVersion >= 660) {
                if (current.exists() && !current.delete()) throw Exception("Downloaded Diary bundle could not be cleared")
                prefs.edit()
                    .putInt("webVersion", bundledVersion)
                    .putBoolean("forceDownloadedWebBundle", false)
                    .putInt("recoveryPinnedBundleVersion", bundledVersion)
                    .apply()
                true
            } else if (previous.isFile) {
                current.parentFile?.mkdirs()
                previous.copyTo(current, overwrite = true)
                val previousVersion = prefs.getInt("previousWebVersion", 0)
                prefs.edit()
                    .putInt("webVersion", previousVersion)
                    .putBoolean("forceDownloadedWebBundle", true)
                    .putInt("recoveryPinnedBundleVersion", bundledVersion)
                    .apply()
                true
            } else {
                if (current.exists()) current.delete()
                prefs.edit().putInt("webVersion", 0).putBoolean("forceDownloadedWebBundle", false).apply()
                false
            }
        } catch (error: Exception) {
            android.util.Log.e("MyDiaryRecovery", "Could not restore previous Diary bundle", error)
            false
        }
    }"""
old_neutral = """        if (diaryPreviousHtmlFile().isFile) {
            builder.setNeutralButton("Pichhla version restore karein") { _, _ ->
                restorePreviousDiaryHtml()
                diaryWebUpdatePrefs().edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
                reloadSafeDiaryFromNative()
            }
        }"""
new_neutral = """        val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
        if (diaryPreviousHtmlFile().isFile && bundledVersion < 660) {
            builder.setNeutralButton("Pichhla version restore karein") { _, _ ->
                restorePreviousDiaryHtml()
                diaryWebUpdatePrefs().edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
                reloadSafeDiaryFromNative()
            }
        }"""
if old_recovery not in text:
    raise SystemExit("BLOCKED: expected original Web recovery function was not found exactly")
text = text.replace(old_recovery, new_recovery, 1)
if old_neutral not in text:
    raise SystemExit("BLOCKED: expected original previous-version repair button was not found exactly")
text = text.replace(old_neutral, new_neutral, 1)
main_activity.write_text(text, encoding="utf-8")

updated = main_activity.read_text(encoding="utf-8")
manifest = Path("diary-project/app/src/main/AndroidManifest.xml").read_text(encoding="utf-8")
native_text = kotlin_target.read_text(encoding="utf-8")
checks = {
    "native encrypted storage bridge": 'webView.addJavascriptInterface(diaryEncryptedStorage, "DiaryNativeEncryptedStorage")' in updated,
    "document-start bootstrap": "WebViewCompat.addDocumentStartJavaScript" in updated and "WebViewFeature.DOCUMENT_START_SCRIPT" in updated,
    "bootstrap asset copied": asset_target.is_file() and asset_target.stat().st_size > 1000,
    "instrumentation test copied": test_target.is_file() and "normalDiaryRecordsMigrateAndRemainEncrypted" in test_target.read_text(encoding="utf-8"),
    "instrumentation runner configured": 'testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"' in gradle_file.read_text(encoding="utf-8"),
    "instrumentation dependencies configured": all(item in gradle_file.read_text(encoding="utf-8") for item in test_dependencies),
    "AES-GCM native helper copied": kotlin_target.is_file() and "AES/GCM/NoPadding" in native_text and "AndroidKeyStore" in native_text,
    "Android backup remains disabled": 'android:allowBackup="false"' in manifest,
    "Private Locker database not intercepted": "diary_private_locker_v1" not in native_text,
    "normal-data database allowlist": 'database == "diary_diary_safety_v1"' in native_text and 'database == "diary_me_features_v1"' in native_text,
    "encrypted native reminder preferences": 'native:diary_reminders_native_v1' in native_text and "importNativePreferences" in native_text and "ensureEncryptedReminderPreferences" in updated,
    "encrypted web recovery uses APK bundle": "bundledVersion >= 660" in updated and "bundledVersion < 660" in updated,
}
failed = [name for name, passed in checks.items() if not passed]
if failed:
    raise SystemExit("BLOCKED: encrypted storage integration verification failed: " + ", ".join(failed))
print("PASS: native Diary AES-GCM storage bridge installed before WebView document scripts")
print("PASS: only normal Diary localStorage, diary safety snapshots and Me feature records are in scope")
print("PASS: Private Locker database is not intercepted or modified")
print("PASS: Android app backup remains disabled")
, gradle_text)
    if not version_match:
        raise SystemExit("BLOCKED: Android defaultConfig versionName insertion point missing")
    version_line = version_match.group(1)
    indent = version_line[:len(version_line) - len(version_line.lstrip())]
    insertion = version_match.end()
    gradle_text = gradle_text[:insertion] + '\n' + indent + 'testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"' + gradle_text[insertion:]
test_dependencies = (
    '    androidTestImplementation("androidx.test.ext:junit:1.2.1")',
    '    androidTestImplementation("androidx.test:runner:1.6.2")',
    '    androidTestImplementation("androidx.test:core:1.6.1")',
)
for dependency in test_dependencies:
    if dependency not in gradle_text:
        gradle_text = gradle_text.replace("dependencies {", "dependencies {\n" + dependency, 1)
gradle_file.write_text(gradle_text, encoding="utf-8")

text = main_activity.read_text(encoding="utf-8")
if "DiaryNativeEncryptedStorage" in text or "DiaryEncryptedStorage.getInstance(this)" in text:
    raise SystemExit("BLOCKED: encrypted storage bridge already appears in MainActivity; refusing duplicate patch")

property_anchor = "    private lateinit var webView: WebView"
if text.count(property_anchor) != 1:
    raise SystemExit("BLOCKED: expected exactly one original WebView property")
text = text.replace(property_anchor, property_anchor + "\n    private lateinit var diaryEncryptedStorage: DiaryEncryptedStorage", 1)

bridge_anchor = '        if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {'
if bridge_anchor not in text:
    raise SystemExit("BLOCKED: original WebView message-listener insertion point missing")
bridge_code = '''        // Install encrypted normal-Diary storage before the first document script runs.
        diaryEncryptedStorage = DiaryEncryptedStorage.getInstance(this)
        webView.addJavascriptInterface(diaryEncryptedStorage, "DiaryNativeEncryptedStorage")
        if (!WebViewFeature.isFeatureSupported(WebViewFeature.DOCUMENT_START_SCRIPT)) {
            throw IllegalStateException("Secure Diary storage requires a supported Android System WebView")
        }
        val diaryEncryptionBootstrap = assets.open("diary-encrypted-storage-bootstrap.js").bufferedReader().use { it.readText() }
        WebViewCompat.addDocumentStartJavaScript(
            webView,
            diaryEncryptionBootstrap,
            setOf("https://appassets.androidplatform.net")
        )

'''
text = text.replace(bridge_anchor, bridge_code + bridge_anchor, 1)
# Move the native Smart Reminder's persistent schedule copies out of clear SharedPreferences.
# Keep the old values until the encrypted copy has been read back and compared exactly.
old_reminder_storage = """    private fun readItems(context: Context): org.json.JSONArray {
        val raw = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(ITEMS, "[]") ?: "[]"
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeItems(context: Context, items: org.json.JSONArray) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(ITEMS, items.toString()).apply()
    }

    private fun readAutoItems(context: Context): org.json.JSONArray {
        val raw = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(AUTO_ITEMS, "[]") ?: "[]"
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeAutoItems(context: Context, items: org.json.JSONArray) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(AUTO_ITEMS, items.toString()).apply()
    }"""
new_reminder_storage = """    private const val ENCRYPTED_PREFS_NAMESPACE = "native:diary_reminders_native_v1"

    @Synchronized
    private fun ensureEncryptedReminderPreferences(context: Context) {
        val legacy = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        val oldItems = legacy.getString(ITEMS, null)
        val oldAutoItems = legacy.getString(AUTO_ITEMS, null)
        val migration = linkedMapOf<String, String>()
        if (oldItems != null) migration[ITEMS] = oldItems
        if (oldAutoItems != null) migration[AUTO_ITEMS] = oldAutoItems
        val encrypted = DiaryEncryptedStorage.getInstance(context)
        encrypted.importNativePreferences(ENCRYPTED_PREFS_NAMESPACE, migration)
        if (oldItems != null && encrypted.getNativePreference(ENCRYPTED_PREFS_NAMESPACE, ITEMS, "[]") != oldItems) {
            throw SecurityException("Diary reminder schedule encryption verification failed")
        }
        if (oldAutoItems != null && encrypted.getNativePreference(ENCRYPTED_PREFS_NAMESPACE, AUTO_ITEMS, "[]") != oldAutoItems) {
            throw SecurityException("Diary auto-reminder encryption verification failed")
        }
        val cleared = legacy.edit().remove(ITEMS).remove(AUTO_ITEMS).commit()
        if (!cleared || legacy.contains(ITEMS) || legacy.contains(AUTO_ITEMS)) {
            throw SecurityException("Legacy Diary reminder preferences could not be cleared after verification")
        }
    }

    private fun readItems(context: Context): org.json.JSONArray {
        ensureEncryptedReminderPreferences(context)
        val raw = DiaryEncryptedStorage.getInstance(context).getNativePreference(ENCRYPTED_PREFS_NAMESPACE, ITEMS, "[]")
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeItems(context: Context, items: org.json.JSONArray) {
        ensureEncryptedReminderPreferences(context)
        DiaryEncryptedStorage.getInstance(context).putNativePreference(ENCRYPTED_PREFS_NAMESPACE, ITEMS, items.toString())
    }

    private fun readAutoItems(context: Context): org.json.JSONArray {
        ensureEncryptedReminderPreferences(context)
        val raw = DiaryEncryptedStorage.getInstance(context).getNativePreference(ENCRYPTED_PREFS_NAMESPACE, AUTO_ITEMS, "[]")
        return try { org.json.JSONArray(raw) } catch (_: Exception) { org.json.JSONArray() }
    }

    private fun writeAutoItems(context: Context, items: org.json.JSONArray) {
        ensureEncryptedReminderPreferences(context)
        DiaryEncryptedStorage.getInstance(context).putNativePreference(ENCRYPTED_PREFS_NAMESPACE, AUTO_ITEMS, items.toString())
    }"""

if old_reminder_storage not in text:
    raise SystemExit("BLOCKED: expected native Smart Reminder SharedPreferences block was not found exactly")
text = text.replace(old_reminder_storage, new_reminder_storage, 1)

# Web 659 does not understand the encrypted IndexedDB bridge. After this APK embeds
# Web 660, recovery must use the APK-bundled Web 660 instead of rolling back to Web 659.
old_recovery = """    private fun restorePreviousDiaryHtml(): Boolean {
        val current = diaryUpdatedHtmlFile()
        val previous = diaryPreviousHtmlFile()
        val prefs = diaryWebUpdatePrefs()
        return try {
            if (previous.isFile) {
                current.parentFile?.mkdirs()
                previous.copyTo(current, overwrite = true)
                val previousVersion = prefs.getInt("previousWebVersion", 0)
                val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
                prefs.edit()
                    .putInt("webVersion", previousVersion)
                    .putBoolean("forceDownloadedWebBundle", true)
                    .putInt("recoveryPinnedBundleVersion", bundledVersion)
                    .apply()
                true
            } else {
                if (current.exists()) current.delete()
                prefs.edit().putInt("webVersion", 0).putBoolean("forceDownloadedWebBundle", false).apply()
                false
            }
        } catch (error: Exception) {
            android.util.Log.e("MyDiaryRecovery", "Could not restore previous Diary bundle", error)
            false
        }
    }"""
new_recovery = """    private fun restorePreviousDiaryHtml(): Boolean {
        val current = diaryUpdatedHtmlFile()
        val previous = diaryPreviousHtmlFile()
        val prefs = diaryWebUpdatePrefs()
        val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
        return try {
            if (bundledVersion >= 660) {
                if (current.exists() && !current.delete()) throw Exception("Downloaded Diary bundle could not be cleared")
                prefs.edit()
                    .putInt("webVersion", bundledVersion)
                    .putBoolean("forceDownloadedWebBundle", false)
                    .putInt("recoveryPinnedBundleVersion", bundledVersion)
                    .apply()
                true
            } else if (previous.isFile) {
                current.parentFile?.mkdirs()
                previous.copyTo(current, overwrite = true)
                val previousVersion = prefs.getInt("previousWebVersion", 0)
                prefs.edit()
                    .putInt("webVersion", previousVersion)
                    .putBoolean("forceDownloadedWebBundle", true)
                    .putInt("recoveryPinnedBundleVersion", bundledVersion)
                    .apply()
                true
            } else {
                if (current.exists()) current.delete()
                prefs.edit().putInt("webVersion", 0).putBoolean("forceDownloadedWebBundle", false).apply()
                false
            }
        } catch (error: Exception) {
            android.util.Log.e("MyDiaryRecovery", "Could not restore previous Diary bundle", error)
            false
        }
    }"""
old_neutral = """        if (diaryPreviousHtmlFile().isFile) {
            builder.setNeutralButton("Pichhla version restore karein") { _, _ ->
                restorePreviousDiaryHtml()
                diaryWebUpdatePrefs().edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
                reloadSafeDiaryFromNative()
            }
        }"""
new_neutral = """        val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
        if (diaryPreviousHtmlFile().isFile && bundledVersion < 660) {
            builder.setNeutralButton("Pichhla version restore karein") { _, _ ->
                restorePreviousDiaryHtml()
                diaryWebUpdatePrefs().edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
                reloadSafeDiaryFromNative()
            }
        }"""
if old_recovery not in text:
    raise SystemExit("BLOCKED: expected original Web recovery function was not found exactly")
text = text.replace(old_recovery, new_recovery, 1)
if old_neutral not in text:
    raise SystemExit("BLOCKED: expected original previous-version repair button was not found exactly")
text = text.replace(old_neutral, new_neutral, 1)
main_activity.write_text(text, encoding="utf-8")

updated = main_activity.read_text(encoding="utf-8")
manifest = Path("diary-project/app/src/main/AndroidManifest.xml").read_text(encoding="utf-8")
native_text = kotlin_target.read_text(encoding="utf-8")
checks = {
    "native encrypted storage bridge": 'webView.addJavascriptInterface(diaryEncryptedStorage, "DiaryNativeEncryptedStorage")' in updated,
    "document-start bootstrap": "WebViewCompat.addDocumentStartJavaScript" in updated and "WebViewFeature.DOCUMENT_START_SCRIPT" in updated,
    "bootstrap asset copied": asset_target.is_file() and asset_target.stat().st_size > 1000,
    "instrumentation test copied": test_target.is_file() and "normalDiaryRecordsMigrateAndRemainEncrypted" in test_target.read_text(encoding="utf-8"),
    "instrumentation runner configured": 'testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"' in gradle_file.read_text(encoding="utf-8"),
    "instrumentation dependencies configured": all(item in gradle_file.read_text(encoding="utf-8") for item in test_dependencies),
    "AES-GCM native helper copied": kotlin_target.is_file() and "AES/GCM/NoPadding" in native_text and "AndroidKeyStore" in native_text,
    "Android backup remains disabled": 'android:allowBackup="false"' in manifest,
    "Private Locker database not intercepted": "diary_private_locker_v1" not in native_text,
    "normal-data database allowlist": 'database == "diary_diary_safety_v1"' in native_text and 'database == "diary_me_features_v1"' in native_text,
    "encrypted native reminder preferences": 'native:diary_reminders_native_v1' in native_text and "importNativePreferences" in native_text and "ensureEncryptedReminderPreferences" in updated,
    "encrypted web recovery uses APK bundle": "bundledVersion >= 660" in updated and "bundledVersion < 660" in updated,
}
failed = [name for name, passed in checks.items() if not passed]
if failed:
    raise SystemExit("BLOCKED: encrypted storage integration verification failed: " + ", ".join(failed))
print("PASS: native Diary AES-GCM storage bridge installed before WebView document scripts")
print("PASS: only normal Diary localStorage, diary safety snapshots and Me feature records are in scope")
print("PASS: Private Locker database is not intercepted or modified")
print("PASS: Android app backup remains disabled")

# CI validation rerun: regex-based versionName insertion supports the published 1.0.233 baseline.

# Validation rerun after repairing the Gradle versionName regex literal.
