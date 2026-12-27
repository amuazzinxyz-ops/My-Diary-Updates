from pathlib import Path

p = Path("diary-project/app/src/main/java/com/muazzin/diary/MainActivity.kt")
s = p.read_text(encoding="utf-8")
marker = "// DIARY_WEB_STARTUP_RECOVERY_V1"
if marker in s:
    raise SystemExit("Emergency Recovery already applied")

# Keep the existing native WebView and UI intact; only add an Android-side startup guard.
anchor = "    private lateinit var webView: WebView\n"
if s.count(anchor) != 1:
    raise SystemExit("Expected exactly one MainActivity WebView property")
s = s.replace(anchor, anchor + """    // DIARY_WEB_STARTUP_RECOVERY_V1
    private var forceSafeDiaryReload = false
    private var webStartupRecoveryAttempted = false
    private var webStartupHealthCheckScheduled = false
    private var repairDialogShowing = false
""", 1)

anchor = "        setContentView(root)\n\n        val assetLoader ="
if s.count(anchor) != 1:
    raise SystemExit("Could not uniquely locate MainActivity root content view before asset loader")
s = s.replace(anchor, "        setContentView(root)\n        prepareDiaryWebStartupRecovery()\n\n        val assetLoader =", 1)

anchor = "                super.onPageFinished(view, url)\n"
if s.count(anchor) != 1:
    raise SystemExit("Expected exactly one WebView onPageFinished callback")
s = s.replace(anchor, anchor + """                if (url.startsWith("https://appassets.androidplatform.net/assets/index.html")) {
                    scheduleDiaryWebStartupHealthCheck(view)
                }
""", 1)

anchor = "            override fun shouldInterceptRequest(view: WebView, request: WebResourceRequest): android.webkit.WebResourceResponse? {\n"
if s.count(anchor) != 1:
    raise SystemExit("Expected exactly one WebView shouldInterceptRequest callback")
s = s.replace(anchor, """            override fun onReceivedError(view: WebView, request: WebResourceRequest, error: androidx.webkit.WebResourceErrorCompat) {
                if (request.isForMainFrame && request.url.host == "appassets.androidplatform.net") {
                    handleDiaryWebStartupFailure("Diary page load failed")
                }
            }
""" + anchor, 1)

old = '        if (savedInstanceState != null && pendingWidgetTarget == null) webView.restoreState(savedInstanceState)\n        else webView.loadUrl("https://appassets.androidplatform.net/assets/index.html" + if (pendingWidgetTarget != null) "?diary_widget_launch=1" else "")'
new = '        if (savedInstanceState != null && pendingWidgetTarget == null && !forceSafeDiaryReload) webView.restoreState(savedInstanceState)\n        else webView.loadUrl("https://appassets.androidplatform.net/assets/index.html" + if (pendingWidgetTarget != null) "?diary_widget_launch=1" else "")'
if s.count(old) != 1:
    raise SystemExit("Could not safely add safe reload while preserving Home Screen widget launch")
s = s.replace(old, new, 1)

anchor = "    override fun onSaveInstanceState(outState: Bundle) {\n"
if s.count(anchor) != 1:
    raise SystemExit("Could not locate MainActivity lifecycle helper insertion point")
helpers = r'''    // DIARY_WEB_STARTUP_RECOVERY_V1
    private fun diaryUpdatedHtmlFile(): File = File(filesDir, "diary-web/index.html")
    private fun diaryPreviousHtmlFile(): File = File(filesDir, "diary-web/index.html.previous")
    private fun diaryWebUpdatePrefs() = getSharedPreferences("diary_web_updates", MODE_PRIVATE)

    private fun restorePreviousDiaryHtml(): Boolean {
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
    }

    private fun prepareDiaryWebStartupRecovery() {
        val prefs = diaryWebUpdatePrefs()
        val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
        if (prefs.getBoolean("forceDownloadedWebBundle", false) && bundledVersion > prefs.getInt("recoveryPinnedBundleVersion", 0)) {
            prefs.edit().putBoolean("forceDownloadedWebBundle", false).apply()
        }
        if (prefs.getBoolean("webStartupPending", false)) {
            restorePreviousDiaryHtml()
            prefs.edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
            forceSafeDiaryReload = true
            android.widget.Toast.makeText(this, "Pichhla safe Diary version restore kiya ja raha hai.", android.widget.Toast.LENGTH_LONG).show()
        }
        // Only a newly downloaded bundle is pending validation. Do not re-arm
        // rollback on ordinary cold starts after a bundle has already been accepted.
        // The updater sets webStartupPending when it stages a new bundle.
    }

    private fun scheduleDiaryWebStartupHealthCheck(view: WebView) {
        val prefs = diaryWebUpdatePrefs()
        if (!prefs.getBoolean("webStartupPending", false) || webStartupHealthCheckScheduled) return
        webStartupHealthCheckScheduled = true
        view.postDelayed({
            if (isFinishing || isDestroyed) { webStartupHealthCheckScheduled = false; return@postDelayed }
            val healthCheck = "(function(){try{return document.readyState==='complete' && !!document.getElementById('diaryHomeEntryHost') && !!document.getElementById('diaryMyNotesOverlay') && !!document.body && document.body.innerText.trim().length>0;}catch(e){return false;}})()"
            view.evaluateJavascript(healthCheck) { result ->
                if (!webStartupHealthCheckScheduled) return@evaluateJavascript
                webStartupHealthCheckScheduled = false
                if (result == "true") {
                    val target = prefs.getInt("pendingWebVersion", 0)
                    val edit = prefs.edit().putBoolean("webStartupPending", false).remove("pendingWebVersion")
                    if (target > 0) edit.putInt("webVersion", target)
                    edit.apply()
                    webStartupRecoveryAttempted = false
                } else {
                    handleDiaryWebStartupFailure("Diary startup health check failed")
                }
            }
            view.postDelayed({
                if (webStartupHealthCheckScheduled && prefs.getBoolean("webStartupPending", false)) {
                    webStartupHealthCheckScheduled = false
                    handleDiaryWebStartupFailure("Diary startup health check timed out")
                }
            }, 12000L)
        }, 5000L)
    }

    private fun handleDiaryWebStartupFailure(reason: String) {
        if (webStartupRecoveryAttempted) {
            showNativeDiaryRepairDialog(reason)
            return
        }
        webStartupRecoveryAttempted = true
        val restored = restorePreviousDiaryHtml()
        val prefs = diaryWebUpdatePrefs()
        prefs.edit()
            .putBoolean("webStartupPending", true)
            .putInt("pendingWebVersion", if (restored) prefs.getInt("webVersion", 0) else 0)
            .apply()
        android.widget.Toast.makeText(
            this,
            if (restored) "Diary mein dikkat mili. Pichhla safe version wapas lagaya ja raha hai." else "Diary update mein dikkat mili. APK ka built-in safe version khola ja raha hai.",
            android.widget.Toast.LENGTH_LONG
        ).show()
        if (::webView.isInitialized) {
            webView.post {
                webView.stopLoading()
                webView.clearCache(true)
                webView.loadUrl("https://appassets.androidplatform.net/assets/index.html?diarySafeRestore=" + System.currentTimeMillis())
            }
        } else {
            showNativeDiaryRepairDialog(reason)
        }
    }

    private fun reloadSafeDiaryFromNative() {
        diaryWebUpdatePrefs().edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
        webView.post {
            webView.stopLoading()
            webView.clearCache(true)
            webView.clearHistory()
            webView.loadUrl("https://appassets.androidplatform.net/assets/index.html?diaryNativeRepair=" + System.currentTimeMillis())
        }
    }

    private fun showNativeDiaryRepairDialog(reason: String) {
        if (repairDialogShowing || isFinishing || isDestroyed) return
        repairDialogShowing = true
        runOnUiThread {
            val builder = android.app.AlertDialog.Builder(this)
                .setTitle("My Diary — Repair")
                .setMessage("Diary screen sahi tarah nahi khul rahi. Aapke notes, photos aur PIN data ko touch nahi kiya gaya.\n\nWajah: " + reason)
                .setPositiveButton("APK wala safe Diary kholein") { _, _ ->
                    diaryUpdatedHtmlFile().delete()
                    diaryWebUpdatePrefs().edit().putInt("webVersion", 0).putBoolean("forceDownloadedWebBundle", false).putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
                    reloadSafeDiaryFromNative()
                }
                .setNegativeButton("Band karein", null)
            if (diaryPreviousHtmlFile().isFile) {
                builder.setNeutralButton("Pichhla version restore karein") { _, _ ->
                    restorePreviousDiaryHtml()
                    diaryWebUpdatePrefs().edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
                    reloadSafeDiaryFromNative()
                }
            }
            val dialog = builder.create()
            dialog.setOnDismissListener { repairDialogShowing = false }
            dialog.show()
        }
    }

'''
s = s.replace(anchor, helpers + anchor, 1)

# A newer APK-embedded bundle outranks an older downloaded file; newer online updates win.
old_handler = '''                val updated = File(filesDir, "diary-web/index.html")
                val selectionPrefs = getSharedPreferences("diary_web_version_selection", MODE_PRIVATE)
                val bundledVersion = try {
                    assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() }
                } catch (_: Exception) { 0 }
                val seenBundledVersion = selectionPrefs.getInt("apkBundledWebVersionSeen", 0)
                if (bundledVersion > seenBundledVersion) {
                    // A newer APK now carries a newer approved bundle. Prefer that APK asset
                    // once, without changing the separate Safe Version recovery preferences.
                    selectionPrefs.edit()
                        .putInt("apkBundledWebVersionSeen", bundledVersion)
                        .putBoolean("webSelectionExplicit", false)
                        .apply()
                }
                val useDownloaded = updated.isFile && (
                    selectionPrefs.getBoolean("webSelectionExplicit", false) ||
                    selectionPrefs.getInt("selectedWebVersion", 0) >= bundledVersion
                )
                val stream = if (path == "index.html" && useDownloaded) updated.inputStream() else assets.open(path)
'''
new_handler = '''                val updated = File(filesDir, "diary-web/index.html")
                val safePrefs = getSharedPreferences("diary_web_updates", MODE_PRIVATE)
                val selectionPrefs = getSharedPreferences("diary_web_version_selection", MODE_PRIVATE)
                val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
                val seenBundledVersion = selectionPrefs.getInt("apkBundledWebVersionSeen", 0)
                if (bundledVersion > seenBundledVersion) {
                    selectionPrefs.edit()
                        .putInt("apkBundledWebVersionSeen", bundledVersion)
                        .putBoolean("webSelectionExplicit", false)
                        .apply()
                }
                val safeVersion = if (safePrefs.getBoolean("webStartupPending", false)) safePrefs.getInt("pendingWebVersion", safePrefs.getInt("webVersion", 0)) else safePrefs.getInt("webVersion", 0)
                val useDownloaded = updated.isFile && (
                    safePrefs.getBoolean("forceDownloadedWebBundle", false) ||
                    safePrefs.getBoolean("webStartupPending", false) ||
                    selectionPrefs.getBoolean("webSelectionExplicit", false) ||
                    selectionPrefs.getInt("selectedWebVersion", 0) >= bundledVersion ||
                    safeVersion >= bundledVersion
                )
                val stream = if (path == "index.html" && useDownloaded) updated.inputStream() else assets.open(path)
'''
# A downloaded bundle is pending until the native startup health check succeeds.
if "private fun downloadAndApplyDiaryWebVersion(" not in s:
    old_commit = '                    prefs.edit().putInt("webVersion", target).apply()'
    if s.count(old_commit) != 1:
        raise SystemExit(f"Expected one new-bundle version-commit point, found {s.count(old_commit)}")
    s = s.replace(old_commit, '                    prefs.edit().putBoolean("webStartupPending", true).putInt("pendingWebVersion", target).apply()', 1)
    
    # Preserve the last known-good active file, or the APK's bundled HTML if it is newer.
    old_swap = '''                    if (backup.exists()) backup.delete()
                        if (current.exists() && !current.renameTo(backup)) throw Exception("Purana Diary version safe nahi ho saka")
                        if (!part.renameTo(current)) {
                            if (backup.exists()) backup.renameTo(current)
                            throw Exception("Naya Diary update apply nahi hua")
                        }
    '''
    new_swap = '''                    if (backup.exists()) backup.delete()
                        val bundledVersion = try { assets.open("web-bundle-version.txt").bufferedReader().use { it.readText().trim().toInt() } } catch (_: Exception) { 0 }
                        val installedVersion = prefs.getInt("webVersion", 0)
                        val keepActiveDownloaded = prefs.getBoolean("forceDownloadedWebBundle", false) || bundledVersion <= 0 || installedVersion >= bundledVersion
                        val backupVersion = if (current.isFile && keepActiveDownloaded) installedVersion else bundledVersion
                        if (current.isFile && keepActiveDownloaded) {
                            current.copyTo(backup, overwrite = true)
                        } else {
                            assets.open("index.html").use { input -> backup.outputStream().use { output -> input.copyTo(output) } }
                        }
                        prefs.edit().putInt("previousWebVersion", backupVersion).putBoolean("webStartupPending", true).putInt("pendingWebVersion", target).apply()
                        if (current.exists() && !current.delete()) throw Exception("Purana Diary version replace nahi ho saka")
                        if (!part.renameTo(current)) {
                            if (backup.exists()) backup.copyTo(current, overwrite = true)
                            prefs.edit().putBoolean("webStartupPending", false).remove("pendingWebVersion").apply()
                            throw Exception("Naya Diary update apply nahi hua")
                        }
    '''
    if s.count(old_swap) != 1:
        raise SystemExit("Could not safely stage new bundle with last-known-good fallback")
    s = s.replace(old_swap, new_swap, 1)
else:
    # New/Pichla stores each verified Web copy separately and does not modify
    # index.html.previous or the independent Safe Version recovery preferences.
    if 'getSharedPreferences("diary_web_version_selection"' not in s or 'putBoolean("webSelectionExplicit", true)' not in s:
        raise SystemExit("BLOCKED: New/Pichla selector is not isolated from Safe Version recovery")

prepare_start = s.index("private fun prepareDiaryWebStartupRecovery()")
prepare_end = s.index("private fun scheduleDiaryWebStartupHealthCheck", prepare_start)
prepare_body = s[prepare_start:prepare_end]
if 'putBoolean("webStartupPending", true)' in prepare_body or "if (diaryUpdatedHtmlFile().isFile)" in prepare_body:
    raise SystemExit("BLOCKED: ordinary app startup must not re-arm Web rollback")
if "private fun downloadAndApplyDiaryWebVersion(" in s:
    if 'getSharedPreferences("diary_web_version_selection"' not in s or 'putBoolean("webSelectionExplicit", true)' not in s:
        raise SystemExit("BLOCKED: New/Pichla selector preference isolation is incomplete")
else:
    if 'putBoolean("webStartupPending", true).putInt("pendingWebVersion", target)' not in s:
        raise SystemExit("BLOCKED: new downloaded bundles must still be marked pending for health verification")

p.write_text(s, encoding="utf-8")
print("PASS: startup rollback is armed only for a newly staged Web bundle; normal cold starts do not re-arm it")
print("PASS: native startup health check, one-time automatic rollback, APK-bundled fallback, and Android repair dialog added")
