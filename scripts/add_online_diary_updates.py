from pathlib import Path
import re

kt = Path("diary-project/app/src/main/java/com/muazzin/diary/MainActivity.kt")
s = kt.read_text(encoding="utf-8")
if "DiaryBundlePathHandler" in s:
    raise SystemExit("Online Diary bundle updater already patched")
if "class DiaryNativeActions" not in s:
    raise SystemExit("DiaryNativeActions missing; run add_diary_app_actions.py first")

old = '.addPathHandler("/assets/", WebViewAssetLoader.AssetsPathHandler(this))'
new = '.addPathHandler("/assets/", DiaryBundlePathHandler())'
if s.count(old) != 1:
    raise SystemExit("Expected exactly one WebView assets path handler")
s = s.replace(old, new, 1)

old_toast = 'if(latest>currentVersion()) runOnUiThread { downloadAndInstall() }\n                    else runOnUiThread { downloadWebBundleIfAvailable(j) }'
new_toast = 'if(latest>currentVersion()) runOnUiThread { downloadAndInstall() }\n                    else runOnUiThread { downloadWebBundleIfAvailable(j) }'
if s.count(old_toast) != 1:
    raise SystemExit("Could not safely locate existing APK latest-check branch")
s = s.replace(old_toast, new_toast, 1)

method_anchor = '        @JavascriptInterface fun downloadAndInstall() {'
web_method = r"""
        private fun webFileSha256(file: File): String {
            val digest = java.security.MessageDigest.getInstance("SHA-256")
            file.inputStream().use { input ->
                val buffer = ByteArray(16384)
                while (true) {
                    val count = input.read(buffer)
                    if (count < 0) break
                    digest.update(buffer, 0, count)
                }
            }
            return digest.digest().joinToString("") { "%02x".format(it.toInt() and 0xff) }
        }

        private fun validDiaryWebUrl(value: String): Boolean {
            return value.matches(Regex("^https://raw\\.githubusercontent\\.com/amuazzinxyz-ops/My-Diary-Updates/[A-Za-z0-9._-]+/web-source/index\\.html$"))
        }

        private fun downloadAndApplyDiaryWebVersion(
            version: Int,
            url: String,
            expected: String,
            cacheName: String,
            label: String
        ) {
            Thread {
                try {
                    val dir = File(filesDir, "diary-web")
                    val versionsDir = File(dir, "versions")
                    if (!versionsDir.exists() && !versionsDir.mkdirs()) throw Exception("Update folder nahi bana")
                    val cached = File(versionsDir, cacheName)
                    val part = File(versionsDir, "$cacheName.part")
                    if (!cached.isFile || webFileSha256(cached) != expected) {
                        if (part.exists()) part.delete()
                        val connection = URL(url).openConnection() as HttpURLConnection
                        connection.connectTimeout = 25000
                        connection.readTimeout = 90000
                        connection.useCaches = false
                        connection.instanceFollowRedirects = true
                        connection.setRequestProperty("Cache-Control", "no-cache, no-store")
                        connection.setRequestProperty("Accept-Encoding", "identity")
                        connection.setRequestProperty("User-Agent", "MyDiaryWebVersionSelector/1.0")
                        val digest = java.security.MessageDigest.getInstance("SHA-256")
                        var total = 0L
                        try {
                            val response = connection.responseCode
                            if (response !in 200..299) throw java.io.IOException("HTTP $response")
                            val finalUrl = connection.url
                            if (finalUrl.protocol != "https" || !(finalUrl.host == "raw.githubusercontent.com" || finalUrl.host == "githubusercontent.com" || finalUrl.host.endsWith(".githubusercontent.com"))) throw Exception("Untrusted update redirect")
                            connection.inputStream.use { input ->
                                part.outputStream().use { output ->
                                    val buffer = ByteArray(16384)
                                    while (true) {
                                        val count = input.read(buffer)
                                        if (count < 0) break
                                        total += count
                                        if (total > 35L * 1024L * 1024L) throw Exception("Diary update file bahut bada hai")
                                        digest.update(buffer, 0, count)
                                        output.write(buffer, 0, count)
                                    }
                                    output.flush()
                                }
                            }
                        } finally { connection.disconnect() }
                        if (total < 1000L) throw Exception("Diary update file adhura hai")
                        val actual = digest.digest().joinToString("") { "%02x".format(it.toInt() and 0xff) }
                        if (actual != expected) throw Exception("Diary update SHA-256 match nahi hua")
                        val head = part.inputStream().use { input ->
                            val bytes = ByteArray(4096)
                            val count = input.read(bytes).coerceAtLeast(0)
                            String(bytes, 0, count, Charsets.UTF_8)
                        }
                        if (!head.contains("<html", true) && !head.contains("<!doctype", true)) throw Exception("Downloaded Diary file valid HTML nahi hai")
                        if (cached.exists() && !cached.delete()) throw Exception("Purani saved copy replace nahi hui")
                        if (!part.renameTo(cached)) throw Exception("Nayi saved copy tayyar nahi hui")
                    }

                    val active = File(dir, "index.html")
                    val staged = File(dir, "index.switch.part")
                    val activeSwitchBackup = File(dir, "index.switch-backup.tmp")
                    if (staged.exists()) staged.delete()
                    cached.inputStream().use { input ->
                        staged.outputStream().use { output -> input.copyTo(output) }
                    }
                    if (webFileSha256(staged) != expected) throw Exception("Saved copy verification fail hua")
                    val activeAlreadyMatches = active.isFile && webFileSha256(active) == expected
                    if (!activeAlreadyMatches) {
                        if (activeSwitchBackup.exists()) activeSwitchBackup.delete()
                        if (active.exists() && !active.renameTo(activeSwitchBackup)) throw Exception("Current Diary page safe nahi ho saka")
                        if (!staged.renameTo(active)) {
                            if (activeSwitchBackup.exists()) activeSwitchBackup.renameTo(active)
                            throw Exception("Selected Diary version apply nahi hua")
                        }
                        if (activeSwitchBackup.exists()) activeSwitchBackup.delete()
                    } else {
                        staged.delete()
                    }

                    // Keep New and Pichla copies in separate files. Do not read, replace,
                    // rename, or delete index.html.previous or any Safe Version recovery state.
                    getSharedPreferences("diary_web_version_selection", MODE_PRIVATE).edit()
                        .putInt("selectedWebVersion", version)
                        .putBoolean("webSelectionExplicit", true)
                        .apply()

                    runOnUiThread {
                        Toast.makeText(this@MainActivity, "$label Web $version lag gaya. Diary refresh ho rahi hai...", Toast.LENGTH_LONG).show()
                        webView.post {
                            webView.evaluateJavascript("try{sessionStorage.setItem('diaryKeepMeOpenAfterUpdate','1')}catch(e){}") { _ ->
                                webView.post {
                                    webView.stopLoading()
                                    webView.clearCache(true)
                                    webView.clearHistory()
                                    webView.loadUrl("https://appassets.androidplatform.net/assets/index.html?diaryVersion=" + System.currentTimeMillis())
                                }
                            }
                        }
                    }
                } catch (error: Exception) {
                    File(filesDir, "diary-web/versions/$cacheName.part").delete()
                    File(filesDir, "diary-web/index.switch.part").delete()
                    val reason = error.message?.take(160) ?: "Unknown error"
                    runOnUiThread {
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle("Diary version nahi lag saka")
                            .setMessage("Wajah: $reason\nAapke notes, photos, PIN aur Safe Version recovery ko change nahi kiya gaya.")
                            .setPositiveButton("Theek hai", null).show()
                    }
                }
            }.start()
        }

        private fun confirmDiaryWebVersion(
            version: Int,
            url: String,
            expected: String,
            cacheName: String,
            label: String
        ) {
            AlertDialog.Builder(this@MainActivity)
                .setTitle("$label Web $version")
                .setMessage("Kya aap Web $version ko abhi My Diary mein lagana chahte hain?\n\nAap baad mein doosra version bhi chun sakte hain.")
                .setPositiveButton("Haan, Lagayein") { _, _ ->
                    downloadAndApplyDiaryWebVersion(version, url, expected, cacheName, label)
                }
                .setNegativeButton("Cancel", null)
                .show()
        }

        private fun downloadWebBundleIfAvailable(j: JSONObject) {
            // New Update is always the newest published candidate.
            // While a candidate is pending, Pichla is the latest approved PASS.
            // Once the candidate is approved, Pichla rotates to the previous approved PASS.
            // Failed/withdrawn candidates are skipped when the next candidate is published.
            val candidateVersion = j.optInt("webVersion", 0)
            val candidateHash = j.optString("webSha256").lowercase()
            val candidateUrl = j.optString("webUrl")
            val approvedVersion = j.optInt("approvedWebVersion", 0)
            val approvedHash = j.optString("approvedWebSha256").lowercase()
            val approvedUrl = j.optString("approvedWebUrl")
            val previousVersion = j.optInt("previousApprovedWebVersion", 0)
            val previousHash = j.optString("previousApprovedWebSha256").lowercase()
            val previousUrl = j.optString("previousApprovedWebUrl")

            val trustedCandidateUrl = "https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/web-source/index.html"
            if (candidateVersion < 1 || approvedVersion < 1 || previousVersion < 1 ||
                candidateVersion < approvedVersion || previousVersion >= approvedVersion ||
                !candidateHash.matches(Regex("[0-9a-f]{64}")) ||
                !approvedHash.matches(Regex("[0-9a-f]{64}")) ||
                !previousHash.matches(Regex("[0-9a-f]{64}")) ||
                !validDiaryWebUrl(approvedUrl) || !validDiaryWebUrl(previousUrl) ||
                candidateUrl != trustedCandidateUrl ||
                (candidateVersion == approvedVersion && candidateHash != approvedHash)) {
                runOnUiThread {
                    AlertDialog.Builder(this@MainActivity)
                        .setTitle("Diary update details sahi nahi hain")
                        .setMessage("New Update aur dono approved PASS Web ke version/checksum verify nahi hue. Koi file install nahi ki gayi.")
                        .setPositiveButton("Theek hai", null).show()
                }
                return
            }

            val hasNewCandidate = candidateVersion > approvedVersion
            val pichlaVersion = if (hasNewCandidate) approvedVersion else previousVersion
            val pichlaHash = if (hasNewCandidate) approvedHash else previousHash
            val pichlaUrl = if (hasNewCandidate) approvedUrl else previousUrl
            val pichlaStatus = if (hasNewCandidate) "Latest Approved PASS" else "Previous Approved PASS"
            val message = "New Update: Web $candidateVersion" +
                (if (hasNewCandidate) " (Naya Candidate — Phone Test Pending)" else " (Latest PASS)") +
                "\n\nPichla Update: Web $pichlaVersion ($pichlaStatus)\n\n" +
                "Dono choices alag-alag Web aur SHA-256 verify karke khulti hain."
            runOnUiThread {
                val dialog = AlertDialog.Builder(this@MainActivity)
                    .setTitle("My Diary — Web Update")
                    .setMessage(message)
                    .setPositiveButton("New Update", null)
                    .setNeutralButton("Pichla Update", null)
                    .setNegativeButton("Cancel", null)
                    .create()
                dialog.setOnShowListener {
                    dialog.getButton(AlertDialog.BUTTON_POSITIVE).apply {
                        // New Update stays active even when it is the latest approved PASS.
                        isEnabled = true
                        setOnClickListener {
                            dialog.dismiss()
                            confirmDiaryWebVersion(candidateVersion, candidateUrl, candidateHash, "index-new.html", "New Update")
                        }
                    }
                    dialog.getButton(AlertDialog.BUTTON_NEUTRAL).apply {
                        isEnabled = true
                        setOnClickListener {
                            dialog.dismiss()
                            confirmDiaryWebVersion(pichlaVersion, pichlaUrl, pichlaHash, "index-approved.html", "Pichla Update")
                        }
                    }
                }
                dialog.show()
            }
        }
"""

if s.count(method_anchor) != 1:
    raise SystemExit("Could not safely locate native updater method insertion point")
s = s.replace(method_anchor, web_method + "\n" + method_anchor, 1)

handler = r"""
    private inner class DiaryBundlePathHandler : WebViewAssetLoader.PathHandler {
        override fun handle(path: String): WebResourceResponse? {
            return try {
                val updated = File(filesDir, "diary-web/index.html")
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
                val useDownloaded = updated.isFile && selectionPrefs.getBoolean("webSelectionExplicit", false)
                val stream = if (path == "index.html" && useDownloaded) updated.inputStream() else assets.open(path)
                val mime = if (path.endsWith(".html", true)) "text/html" else android.webkit.MimeTypeMap.getSingleton().getMimeTypeFromExtension(path.substringAfterLast('.', "")) ?: "application/octet-stream"
                val noCacheHeaders = mapOf(
                    "Cache-Control" to "no-store, no-cache, must-revalidate, max-age=0",
                    "Pragma" to "no-cache",
                    "Expires" to "0"
                )
                WebResourceResponse(mime, "UTF-8", 200, "OK", noCacheHeaders, stream)
            } catch (_: Exception) {
                null
            }
        }
    }
"""

class_start = s.find("class MainActivity")
if class_start < 0:
    raise SystemExit("MainActivity class declaration missing")
idx = s.find("\n}", class_start)
if idx < 0:
    raise SystemExit("MainActivity closing brace missing")
s = s[:idx] + "\n" + handler + s[idx:]
kt.write_text(s, encoding="utf-8")
print("PASS: secure hash-verified online HTML bundle updater added; same WebView origin and bundled fallback retained.")
