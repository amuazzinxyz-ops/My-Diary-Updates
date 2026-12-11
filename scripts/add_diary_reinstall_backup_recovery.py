#!/usr/bin/env python3
"""Add isolated uninstall/reinstall backup recovery to the generated My Diary APK source.

This runs only after the original Android project has been transformed into My Diary
and after scripts/add_diary_app_actions.py has installed the existing native bridge.
The manual SAF save and importNotes() paths are deliberately not rewritten.
"""
from pathlib import Path
import re
import sys

KOTLIN = Path("diary-project/app/src/main/java/com/muazzin/diary/MainActivity.kt")
HTML = Path("diary-project/app/src/main/assets/index.html")

if not KOTLIN.is_file() or not HTML.is_file():
    raise SystemExit("BLOCKED: generated My Diary Kotlin/HTML files are missing")

kotlin = KOTLIN.read_text(encoding="utf-8")
html = HTML.read_text(encoding="utf-8")

if "DIARY_REINSTALL_RECOVERY_V1" in kotlin or "diary-reinstall-recovery-v1" in html:
    raise SystemExit("BLOCKED: reinstall recovery patch already exists; refusing duplicate injection")

outer_anchor = '    private var pendingDiaryBackupContent: String? = null'
if kotlin.count(outer_anchor) != 1:
    raise SystemExit("BLOCKED: exact native backup state anchor not found once")

outer = r'''
    private val DIARY_RECOVERY_PICKER_REQUEST_CODE = 7322
    private val DIARY_RECOVERY_TREE_REQUEST_CODE = 7323
    private var pendingDiaryRecoveryPayload: String? = null
    private var pendingDiaryRecoveryId: String? = null

    private fun validateDiaryRecoveryEnvelope(raw: String): JSONObject {
        if (raw.isBlank() || raw.toByteArray(Charsets.UTF_8).size > 50 * 1024 * 1024) {
            throw IllegalArgumentException("Recovery file size is invalid")
        }
        val envelope = JSONObject(raw)
        if (envelope.optString("marker") != "MY_DIARY_REINSTALL_RECOVERY_V1" ||
            envelope.optInt("schemaVersion") != 1 ||
            envelope.optString("packageName") != "com.personal.diaryapp") {
            throw IllegalArgumentException("Not a My Diary recovery file")
        }
        val payloadRaw = envelope.optString("payloadJson")
        if (payloadRaw.isBlank()) throw IllegalArgumentException("Recovery payload missing")
        val digest = java.security.MessageDigest.getInstance("SHA-256")
            .digest(payloadRaw.toByteArray(Charsets.UTF_8))
            .joinToString("") { "%02x".format(it.toInt() and 0xff) }
        if (!digest.equals(envelope.optString("payloadSha256"), ignoreCase = true)) {
            throw IllegalArgumentException("Recovery file integrity check failed")
        }
        val payload = JSONObject(payloadRaw)
        if (payload.optString("app") != "Diary Saheb My Diary" ||
            payload.optInt("version") != 4 || !payload.has("notes") ||
            !payload.optJSONArray("notes").let { it != null }) {
            throw IllegalArgumentException("Unsupported My Diary backup format")
        }
        return envelope
    }

    private fun diaryRecoveryId(envelope: JSONObject): String =
        envelope.optString("payloadSha256") + "|" + envelope.optString("savedAt")

'''
kotlin = kotlin.replace(outer_anchor, outer + outer_anchor, 1)

bridge_anchor = '        @JavascriptInterface fun saveBackup(content: String, suggestedName: String) {'
if kotlin.count(bridge_anchor) != 1:
    raise SystemExit("BLOCKED: exact DiaryAppActions.saveBackup anchor not found once")

bridge = r'''
        private fun recoveryCounts(payload: JSONObject): JSONObject {
            val names = arrayOf("notes", "myDocuments", "myMemories", "myCalendar", "myReminders", "myKharcha", "myUdhaar")
            val counts = JSONObject()
            names.forEach { name -> counts.put(name, payload.optJSONArray(name)?.length() ?: 0) }
            val locker = payload.optJSONObject("privateLocker")
            counts.put("privateLocker", locker?.optJSONArray("entries")?.length() ?: 0)
            return counts
        }

        @JavascriptInterface fun saveReinstallRecoveryBackup(content: String): String {
            return try {
                if (android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.Q) {
                    throw IllegalStateException("Shared Downloads recovery requires Android 10 or newer")
                }
                if (content.isBlank() || content.toByteArray(Charsets.UTF_8).size > 50 * 1024 * 1024) {
                    throw IllegalArgumentException("Backup size is invalid")
                }
                val payload = JSONObject(content)
                if (payload.optString("app") != "Diary Saheb My Diary" || payload.optInt("version") != 4 ||
                    payload.optJSONArray("notes") == null) throw IllegalArgumentException("Invalid My Diary backup")
                val savedAt = java.time.Instant.now().toString()
                val digest = java.security.MessageDigest.getInstance("SHA-256")
                    .digest(content.toByteArray(Charsets.UTF_8))
                    .joinToString("") { "%02x".format(it.toInt() and 0xff) }
                val envelope = JSONObject()
                    .put("marker", "MY_DIARY_REINSTALL_RECOVERY_V1")
                    .put("packageName", "com.personal.diaryapp")
                    .put("schemaVersion", 1)
                    .put("exported", payload.optString("exported"))
                    .put("savedAt", savedAt)
                    .put("payloadSha256", digest)
                    .put("recordCounts", recoveryCounts(payload))
                    .put("payloadJson", content)
                val filename = "My-Diary-Recovery-" + System.currentTimeMillis() + "-" +
                    java.util.UUID.randomUUID().toString().take(8) + ".json"
                val values = android.content.ContentValues().apply {
                    put(android.provider.MediaStore.MediaColumns.DISPLAY_NAME, filename)
                    put(android.provider.MediaStore.MediaColumns.MIME_TYPE, "application/json")
                    put(android.provider.MediaStore.MediaColumns.RELATIVE_PATH,
                        android.os.Environment.DIRECTORY_DOWNLOADS + "/My Diary Recovery/")
                    put(android.provider.MediaStore.MediaColumns.IS_PENDING, 1)
                }
                val uri = contentResolver.insert(android.provider.MediaStore.Downloads.EXTERNAL_CONTENT_URI, values)
                    ?: throw java.io.IOException("Could not create recovery file")
                try {
                    contentResolver.openOutputStream(uri)?.use { it.write(envelope.toString().toByteArray(Charsets.UTF_8)) }
                        ?: throw java.io.IOException("Could not open recovery file")
                    val ready = android.content.ContentValues().apply {
                        put(android.provider.MediaStore.MediaColumns.IS_PENDING, 0)
                    }
                    contentResolver.update(uri, ready, null, null)
                } catch (error: Exception) {
                    contentResolver.delete(uri, null, null)
                    throw error
                }
                val recoveryId = diaryRecoveryId(envelope)
                // This install already has the source data; suppress its own recovery copy.
                // Android clears app-private preferences on uninstall, so a reinstall can discover it.
                val prefs = getSharedPreferences("diary_reinstall_recovery_v1", android.content.Context.MODE_PRIVATE)
                val handled = (prefs.getStringSet("handled_ids", emptySet()) ?: emptySet()).toMutableSet()
                handled.add(recoveryId)
                prefs.edit().putStringSet("handled_ids", handled).apply()
                JSONObject().put("ok", true).put("fileName", filename)
                    .put("id", recoveryId).toString()
            } catch (error: Exception) {
                android.util.Log.e("MyDiaryRecovery", "Recovery copy save failed", error)
                JSONObject().put("ok", false).put("error", error.message ?: "save failed").toString()
            }
        }

        private fun scanDiaryRecoveryTree(root: android.net.Uri): org.json.JSONArray {
            val found = org.json.JSONArray()
            val stack = java.util.ArrayDeque<Pair<android.net.Uri, Int>>()
            val visited = HashSet<String>()
            val rootDocumentId = android.provider.DocumentsContract.getTreeDocumentId(root)
            val rootDocument = android.provider.DocumentsContract.buildDocumentUriUsingTree(root, rootDocumentId)
            stack.add(rootDocument to 0)
            var inspected = 0
            while (stack.isNotEmpty() && inspected < 5000 && found.length() < 100) {
                val (directory, depth) = stack.removeLast()
                if (depth > 12) continue
                val documentId = android.provider.DocumentsContract.getDocumentId(directory)
                val children = android.provider.DocumentsContract.buildChildDocumentsUriUsingTree(directory, documentId)
                val projection = arrayOf(android.provider.DocumentsContract.Document.COLUMN_DOCUMENT_ID, android.provider.DocumentsContract.Document.COLUMN_DISPLAY_NAME, android.provider.DocumentsContract.Document.COLUMN_MIME_TYPE)
                contentResolver.query(children, projection, null, null, null)?.use { cursor ->
                    val idCol = cursor.getColumnIndexOrThrow(android.provider.DocumentsContract.Document.COLUMN_DOCUMENT_ID)
                    val nameCol = cursor.getColumnIndexOrThrow(android.provider.DocumentsContract.Document.COLUMN_DISPLAY_NAME)
                    val mimeCol = cursor.getColumnIndexOrThrow(android.provider.DocumentsContract.Document.COLUMN_MIME_TYPE)
                    while (cursor.moveToNext() && inspected < 5000 && found.length() < 100) {
                        inspected++
                        val id = cursor.getString(idCol) ?: continue
                        val name = cursor.getString(nameCol) ?: ""
                        val mime = cursor.getString(mimeCol) ?: ""
                        val child = android.provider.DocumentsContract.buildDocumentUriUsingTree(directory, id)
                        if (mime == android.provider.DocumentsContract.Document.MIME_TYPE_DIR) {
                            if (visited.add(id)) stack.add(child to (depth + 1))
                        } else if (name.endsWith(".json", ignoreCase = true) || mime == "application/json" || mime == "text/json") {
                            try {
                                val raw = contentResolver.openInputStream(child)?.use { stream ->
                                    val bytes = stream.readBytes()
                                    if (bytes.size > 50 * 1024 * 1024) throw IllegalArgumentException("File too large")
                                    String(bytes, Charsets.UTF_8)
                                } ?: continue
                                val parsed = JSONObject(raw)
                                val envelope = if (parsed.optString("marker") == "MY_DIARY_REINSTALL_RECOVERY_V1") validateDiaryRecoveryEnvelope(raw) else null
                                val payload = if (envelope != null) JSONObject(envelope.getString("payloadJson")) else parsed
                                if (payload.optString("app") != "Diary Saheb My Diary" || payload.optJSONArray("notes") == null) continue
                                val digestInput = if (envelope != null) envelope.optString("payloadSha256") else java.security.MessageDigest.getInstance("SHA-256").digest(raw.toByteArray(Charsets.UTF_8)).joinToString("") { "%02x".format(it.toInt() and 0xff) }
                                val exported = if (envelope != null) envelope.optString("exported") else payload.optString("exported")
                                val savedAt = if (envelope != null) envelope.optString("savedAt") else exported
                                val recoveryId = digestInput + "|" + savedAt
                                val counts = envelope?.optJSONObject("recordCounts") ?: recoveryCounts(payload)
                                found.put(JSONObject().put("id", recoveryId).put("uri", child.toString()).put("fileName", name).put("exported", exported).put("savedAt", savedAt).put("counts", counts))
                            } catch (invalid: Exception) { android.util.Log.d("MyDiaryRecovery", "Ignoring non-My-Diary JSON: " + name) }
                        }
                    }
                }
            }
            val sorted = (0 until found.length()).map { found.getJSONObject(it) }.sortedWith(compareByDescending<JSONObject> { it.optString("exported") }.thenByDescending { it.optString("savedAt") })
            val output = org.json.JSONArray()
            sorted.forEach { output.put(it) }
            return output
        }

        @JavascriptInterface fun isFreshDiaryInstall(): Boolean {
            // PackageInfo timestamps are not a reliable reinstall signal across Android
            // vendors. Use app-private state instead: it survives APK upgrades but is
            // cleared by uninstall, which is exactly the lifecycle this recovery needs.
            return try {
                val prefs = getSharedPreferences("diary_reinstall_recovery_v1", android.content.Context.MODE_PRIVATE)
                val alreadySeen = prefs.getBoolean("install_seen", false)
                if (!alreadySeen) prefs.edit().putBoolean("install_seen", true).apply()
                !alreadySeen
            } catch (_: Exception) { false }
        }

        @JavascriptInterface fun scanReinstallRecoveryBackups(): String {
            val prefs = getSharedPreferences("diary_reinstall_recovery_v1", android.content.Context.MODE_PRIVATE)
            val treeText = prefs.getString("tree_uri", null)
            if (treeText.isNullOrBlank()) return JSONObject().put("accessible", false).put("needsFolderAccess", true).put("items", org.json.JSONArray()).toString()
            return try {
                val all = scanDiaryRecoveryTree(android.net.Uri.parse(treeText))
                val handled = prefs.getStringSet("handled_ids", emptySet()) ?: emptySet()
                val pending = org.json.JSONArray()
                for (i in 0 until all.length()) { val item = all.getJSONObject(i); if (item.optString("id") !in handled) pending.put(item) }
                JSONObject().put("accessible", true).put("needsFolderAccess", false).put("items", pending).toString()
            } catch (error: Exception) {
                android.util.Log.e("MyDiaryRecovery", "Recovery tree scan failed", error)
                JSONObject().put("accessible", false).put("needsFolderAccess", true).put("items", org.json.JSONArray()).put("error", error.message ?: "scan failed").toString()
            }
        }

        @JavascriptInterface fun chooseReinstallRecoveryFolder() {
            this@MainActivity.runOnUiThread {
                try {
                    val intent = android.content.Intent(android.content.Intent.ACTION_OPEN_DOCUMENT_TREE).apply { addFlags(android.content.Intent.FLAG_GRANT_READ_URI_PERMISSION or android.content.Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION) }
                    startActivityForResult(intent, DIARY_RECOVERY_TREE_REQUEST_CODE)
                } catch (error: Exception) { android.widget.Toast.makeText(this@MainActivity, "Storage folder picker nahi khul saka.", android.widget.Toast.LENGTH_LONG).show() }
            }
        }
        @JavascriptInterface fun readReinstallRecoveryBackup(uriText: String): String {
            return try {
                val uri = android.net.Uri.parse(uriText)
                val raw = contentResolver.openInputStream(uri)?.use { stream ->
                    val bytes = stream.readBytes()
                    if (bytes.size > 50 * 1024 * 1024) throw IllegalArgumentException("File too large")
                    String(bytes, Charsets.UTF_8)
                } ?: throw java.io.IOException("Recovery file unavailable")
                val parsed = JSONObject(raw)
                if (parsed.optString("marker") == "MY_DIARY_REINSTALL_RECOVERY_V1") {
                    validateDiaryRecoveryEnvelope(raw).getString("payloadJson")
                } else {
                    if (parsed.optString("app") != "Diary Saheb My Diary" || parsed.optJSONArray("notes") == null) throw IllegalArgumentException("Not a My Diary backup")
                    raw
                }
            } catch (error: Exception) {
                android.util.Log.e("MyDiaryRecovery", "Recovery file read failed", error)
                ""
            }
        }

        @JavascriptInterface fun markReinstallRecoveryHandled(id: String) {
            if (id.isBlank()) return
            val prefs = getSharedPreferences("diary_reinstall_recovery_v1", android.content.Context.MODE_PRIVATE)
            val handled = (prefs.getStringSet("handled_ids", emptySet()) ?: emptySet()).toMutableSet()
            handled.add(id)
            prefs.edit().putStringSet("handled_ids", handled).apply()
        }

        @JavascriptInterface fun pickReinstallRecoveryBackup() {
            this@MainActivity.runOnUiThread {
                try {
                    val intent = android.content.Intent(android.content.Intent.ACTION_OPEN_DOCUMENT).apply {
                        addCategory(android.content.Intent.CATEGORY_OPENABLE)
                        type = "application/json"
                        addFlags(android.content.Intent.FLAG_GRANT_READ_URI_PERMISSION or
                            android.content.Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION)
                    }
                    startActivityForResult(intent, DIARY_RECOVERY_PICKER_REQUEST_CODE)
                } catch (error: Exception) {
                    android.widget.Toast.makeText(this@MainActivity, "Backup file picker nahi khul saka.", android.widget.Toast.LENGTH_LONG).show()
                }
            }
        }

        @JavascriptInterface fun getPickedReinstallRecoveryBackup(): String =
            this@MainActivity.pendingDiaryRecoveryPayload ?: ""

        @JavascriptInterface fun getPickedReinstallRecoveryId(): String =
            this@MainActivity.pendingDiaryRecoveryId ?: ""

'''
kotlin = kotlin.replace(bridge_anchor, bridge + bridge_anchor, 1)

result_anchor = '        if (requestCode != DIARY_BACKUP_REQUEST_CODE) return'
if kotlin.count(result_anchor) != 1:
    raise SystemExit("BLOCKED: exact onActivityResult manual-backup dispatch anchor not found once")
picker_result = r'''
        if (requestCode == DIARY_RECOVERY_TREE_REQUEST_CODE) {
            if (resultCode == Activity.RESULT_OK && data?.data != null) {
                try {
                    val tree = data.data!!
                    val flags = data.flags and Intent.FLAG_GRANT_READ_URI_PERMISSION
                    contentResolver.takePersistableUriPermission(tree, flags)
                    getSharedPreferences("diary_reinstall_recovery_v1", android.content.Context.MODE_PRIVATE).edit().putString("tree_uri", tree.toString()).apply()
                    webView.evaluateJavascript("window.__diaryRecoveryFolderPicked && window.__diaryRecoveryFolderPicked();", null)
                } catch (error: Exception) { android.util.Log.e("MyDiaryRecovery", "Storage folder permission failed", error); Toast.makeText(this@MainActivity, "Folder access save nahi ho saka. Dobara chunein.", Toast.LENGTH_LONG).show() }
            }
            return
        }
        if (requestCode == DIARY_RECOVERY_PICKER_REQUEST_CODE) {
            if (resultCode == Activity.RESULT_OK && data?.data != null) {
                try {
                    val picked = data.data!!
                    val raw = contentResolver.openInputStream(picked)?.use { stream ->
                        val bytes = stream.readBytes()
                        if (bytes.size > 50 * 1024 * 1024) throw IllegalArgumentException("File too large")
                        String(bytes, Charsets.UTF_8)
                    } ?: throw java.io.IOException("Selected file unavailable")
                    val envelope = validateDiaryRecoveryEnvelope(raw)
                    pendingDiaryRecoveryPayload = envelope.getString("payloadJson")
                    pendingDiaryRecoveryId = diaryRecoveryId(envelope)
                    webView.evaluateJavascript("window.__diaryRecoveryFilePicked && window.__diaryRecoveryFilePicked();", null)
                } catch (error: Exception) {
                    android.util.Log.e("MyDiaryRecovery", "Selected recovery file invalid", error)
                    Toast.makeText(this@MainActivity, "Yeh valid My Diary recovery file nahi hai.", Toast.LENGTH_LONG).show()
                }
            }
            return
        }
'''
kotlin = kotlin.replace(result_anchor, picker_result + result_anchor, 1)

# Preserve the existing manual save method verbatim; add a separate recovery copy beside it.
KOTLIN.write_text(kotlin, encoding="utf-8")

manual_anchor = "   if(window.DiaryAppActions&&typeof window.DiaryAppActions.saveBackup==='function'){"
if html.count(manual_anchor) != 1:
    raise SystemExit("BLOCKED: exact manual Backup Banayein call anchor not found once")
recovery_save = """   if(window.DiaryAppActions&&typeof window.DiaryAppActions.saveReinstallRecoveryBackup==='function'){try{window.DiaryAppActions.saveReinstallRecoveryBackup(data);}catch(recoveryError){console.warn('My Diary reinstall recovery copy could not be saved',recoveryError);}}
"""
html = html.replace(manual_anchor, recovery_save + manual_anchor, 1)

# Recovery-only UI and adapter. It dispatches the validated version-4 payload through
# the existing hidden file input, so importNotes(e) and its Private Locker validation remain authoritative.
if html.count("</body>") != 1:
    raise SystemExit("BLOCKED: expected exactly one closing body tag for recovery UI")
recovery_ui = r'''
<script id="diary-reinstall-recovery-v1">
(function(){
  'use strict';
  var bridge=window.DiaryAppActions;
  if(!bridge||typeof bridge.scanReinstallRecoveryBackups!=='function')return;
  var activeCandidate=null,pickedPayload='',pickedId='';
  function escapeText(value){return String(value||'').replace(/[&<>"']/g,function(ch){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch];});}
  function countSummary(counts){
    counts=counts||{};
    return 'Notes '+(counts.notes||0)+' · Documents '+(counts.myDocuments||0)+' · Memories '+(counts.myMemories||0)+' · Calendar '+(counts.myCalendar||0)+' · Reminders '+(counts.myReminders||0)+' · Kharcha '+(counts.myKharcha||0)+' · Udhaar '+(counts.myUdhaar||0)+' · Private Locker '+(counts.privateLocker||0);
  }
  function removePrompt(){var old=document.getElementById('diaryReinstallRecoveryPrompt');if(old)old.remove();}
  function markHandled(id){try{if(id&&bridge.markReinstallRecoveryHandled)bridge.markReinstallRecoveryHandled(id);}catch(_){}}
  function showPrompt(candidate,source){
    activeCandidate=candidate||{};activeCandidate.source=source||'media';
    removePrompt();
    var overlay=document.createElement('div');overlay.id='diaryReinstallRecoveryPrompt';overlay.setAttribute('role','dialog');overlay.setAttribute('aria-modal','true');
    overlay.innerHTML='<div class="diary-reinstall-recovery-card"><button type="button" class="diary-reinstall-recovery-close" aria-label="Close">×</button><h2>Purana Backup Mila Hai</h2><p class="diary-reinstall-recovery-date"></p><p class="diary-reinstall-recovery-counts"></p><button type="button" class="diary-reinstall-recovery-restore">Restore Karein</button><button type="button" class="diary-reinstall-recovery-pick">Doosra Backup Chunein</button></div>';
    var date=activeCandidate.exported||'Date available nahi';var parsed=Date.parse(date);if(!isNaN(parsed))date=new Date(parsed).toLocaleString();
    overlay.querySelector('.diary-reinstall-recovery-date').textContent='Backup date: '+date;
    overlay.querySelector('.diary-reinstall-recovery-counts').textContent=countSummary(activeCandidate.counts);
    overlay.querySelector('.diary-reinstall-recovery-close').addEventListener('click',function(){markHandled(activeCandidate.id);removePrompt();});
    overlay.querySelector('.diary-reinstall-recovery-pick').addEventListener('click',function(){try{bridge.pickReinstallRecoveryBackup();}catch(_){}});
    overlay.querySelector('.diary-reinstall-recovery-restore').addEventListener('click',function(){restoreCandidate(activeCandidate);});
    document.body.appendChild(overlay);
  }
  function openDiaryAndGetInput(done){
    var input=document.getElementById('diaryMyNotesImportFile');
    if(input){done(input);return;}
    var entry=document.getElementById('diaryMyNotesEntry');
    if(entry)entry.click();
    var started=Date.now();
    (function waitForInput(){
      var found=document.getElementById('diaryMyNotesImportFile');
      if(found){done(found);return;}
      if(Date.now()-started>15000){alert('Diary restore screen nahi khul saka. Dobara koshish karein.');return;}
      setTimeout(waitForInput,250);
    })();
  }
  function dispatchToExistingRestore(payload,id){
    openDiaryAndGetInput(function(input){
      var status=document.getElementById('diaryMyNotesStatus'),observer=null,finished=false;
      function finish(ok){
        if(finished)return;finished=true;
        if(observer)observer.disconnect();
        if(ok){markHandled(id);removePrompt();}
      }
      if(status&&window.MutationObserver){
        observer=new MutationObserver(function(){
          var message=String(status.textContent||'');
          if(/\| My Documents:/.test(message))finish(true);
          else if(message===((window.words&&window.words[window.currentLanguage]&&window.words[window.currentLanguage].invalidBackup)||'Invalid backup'))finish(false);
        });
        observer.observe(status,{childList:true,subtree:true,characterData:true});
      }
      try{
        var transfer=new DataTransfer();
        transfer.items.add(new File([payload],'Diary-My-Notes-Backup.json',{type:'application/json'}));
        input.files=transfer.files;
        input.dispatchEvent(new Event('change',{bubbles:true}));
        setTimeout(function(){if(!finished&&status&&/\| My Documents:/.test(String(status.textContent||'')))finish(true);},1200);
      }catch(error){if(observer)observer.disconnect();alert('Backup restore start nahi ho saka: '+String(error&&error.message||error));}
    });
  }
  function restoreCandidate(candidate){
    var payload='';
    try{
      if(candidate.source==='picked')payload=pickedPayload;
      else payload=bridge.readReinstallRecoveryBackup(candidate.uri);
    }catch(error){payload='';}
    if(!payload){alert('Backup file padh nahi saka. Doosri file chunein.');return;}
    try{
      var parsed=JSON.parse(payload);
      if(parsed.app!=='Diary Saheb My Diary'||!Array.isArray(parsed.notes))throw new Error('Invalid backup');
    }catch(_){alert('Backup file valid nahi hai.');return;}
    dispatchToExistingRestore(payload,candidate.id);
  }
  window.__diaryRecoveryFilePicked=function(){
    try{
      pickedPayload=bridge.getPickedReinstallRecoveryBackup();
      pickedId=bridge.getPickedReinstallRecoveryId();
      if(!pickedPayload||!pickedId)throw new Error('No selected backup');
      var parsed=JSON.parse(pickedPayload);
      showPrompt({id:pickedId,exported:parsed.exported,counts:{notes:(parsed.notes||[]).length,myDocuments:(parsed.myDocuments||[]).length,myMemories:(parsed.myMemories||[]).length,myCalendar:(parsed.myCalendar||[]).length,myReminders:(parsed.myReminders||[]).length,myKharcha:(parsed.myKharcha||[]).length,myUdhaar:(parsed.myUdhaar||[]).length}},'picked');
    }catch(error){alert('Selected recovery backup verify nahi ho saka.');}
  };
  function scan(){
    try{
      var result=JSON.parse(bridge.scanReinstallRecoveryBackups()||'{}');
      if(result.items&&result.items.length){showPrompt(result.items[0],'media');return;}
      var freshInstall=false;try{freshInstall=!!bridge.isFreshDiaryInstall();}catch(_){}
      if(result.needsFolderAccess&&freshInstall){
        showPrompt({id:'',exported:'',counts:{}},'folder');
        var card=document.querySelector('#diaryReinstallRecoveryPrompt .diary-reinstall-recovery-card');
        if(card){card.querySelector('h2').textContent='Mobile Mein Backup Dhoondein';card.querySelector('.diary-reinstall-recovery-date').textContent='Backup jis folder mein rakha hai, us folder ko ek baar chunein. My Diary uske andar backup khud scan karega.';card.querySelector('.diary-reinstall-recovery-counts').textContent='';card.querySelector('.diary-reinstall-recovery-restore').textContent='Folder Chunein';card.querySelector('.diary-reinstall-recovery-restore').onclick=function(){bridge.chooseReinstallRecoveryFolder();};card.querySelector('.diary-reinstall-recovery-pick').style.display='none';card.querySelector('.diary-reinstall-recovery-close').onclick=function(){removePrompt();};}
      }
    }catch(error){console.warn('My Diary recovery scan unavailable',error);}
  }
  window.__diaryRecoveryFolderPicked=function(){removePrompt();setTimeout(scan,250);};

  var style=document.createElement('style');style.id='diary-reinstall-recovery-v1-style';style.textContent='#diaryReinstallRecoveryPrompt{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;padding:18px;background:rgba(20,12,30,.58)}.diary-reinstall-recovery-card{position:relative;width:min(100%,420px);box-sizing:border-box;padding:22px 18px 18px;border:2px solid #d4af37;border-radius:18px;background:#fff;color:#21172d;box-shadow:0 12px 40px #0005;text-align:center}.diary-reinstall-recovery-card h2{margin:0 32px 12px;font-size:21px;color:#4b267c;font-weight:900}.diary-reinstall-recovery-card p{margin:8px 0;font-size:13px;line-height:1.5;overflow-wrap:anywhere}.diary-reinstall-recovery-card button{display:block;width:100%;min-height:42px;margin-top:10px;border:1px solid #9b7b32;border-radius:10px;background:linear-gradient(145deg,#fff4c9,#e8c65d);color:#302300;font-weight:900}.diary-reinstall-recovery-card .diary-reinstall-recovery-close{position:absolute;top:8px;right:8px;width:34px;min-height:34px;margin:0;padding:0;border:0;background:transparent;color:#49345f;font-size:27px}';document.head.appendChild(style);
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(scan,700);},{once:true});else setTimeout(scan,700);
})();
</script>
'''
html = html.replace("</body>", recovery_ui + "\n</body>", 1)
HTML.write_text(html, encoding="utf-8")
print("PASS: isolated reinstall recovery writer/scanner/picker and prompt adapter injected; existing manual backup/import functions were not replaced")
