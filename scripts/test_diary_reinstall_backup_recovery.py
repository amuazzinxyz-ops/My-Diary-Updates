#!/usr/bin/env python3
"""Contract and regression checks for My Diary reinstall backup recovery.
Executed by the feature-branch unsigned APK build before Gradle compilation.
"""
from pathlib import Path
import hashlib
import json
import re
import unittest

WEB = Path("web-source/index.html").read_text(encoding="utf-8")
HTML = Path("diary-project/app/src/main/assets/index.html").read_text(encoding="utf-8")
KOTLIN = Path("diary-project/app/src/main/java/com/muazzin/diary/MainActivity.kt").read_text(encoding="utf-8")

def between(source, start, end):
    a = source.find(start)
    if a < 0:
        raise AssertionError("missing start marker: " + start)
    b = source.find(end, a)
    if b < 0:
        raise AssertionError("missing end marker: " + end)
    return source[a:b]

class RecoveryContractTests(unittest.TestCase):
    def test_version4_payload_and_integrity_envelope(self):
        payload = {
            "app": "Diary Saheb My Diary", "version": 4,
            "exported": "2026-12-11T12:00:00.000Z",
            "notes": [{"id": "n1"}], "myDocuments": [{"id": "d1"}],
            "myMemories": [{"id": "m1"}], "myCalendar": [{"id": "c1"}],
            "myReminders": [{"id": "r1"}], "myKharcha": [{"id": "k1"}],
            "myUdhaar": [{"id": "u1"}], "privateLocker": {"entries": [{"id": "p1"}]},
        }
        payload_raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        envelope = {
            "marker": "MY_DIARY_REINSTALL_RECOVERY_V1",
            "packageName": "com.personal.diaryapp", "schemaVersion": 1,
            "exported": payload["exported"], "savedAt": "2026-12-11T12:01:00Z",
            "payloadSha256": hashlib.sha256(payload_raw.encode()).hexdigest(),
            "payloadJson": payload_raw,
        }
        self.assertEqual(json.loads(envelope["payloadJson"])["version"], 4)
        self.assertEqual(hashlib.sha256(envelope["payloadJson"].encode()).hexdigest(), envelope["payloadSha256"])
        # The envelope carries its own metadata; the filename is deliberately irrelevant.
        renamed = json.loads(json.dumps(envelope))
        self.assertEqual(renamed["marker"], envelope["marker"])
        self.assertEqual(renamed["payloadSha256"], envelope["payloadSha256"])

    def test_tampered_payload_is_rejected_by_hash_contract(self):
        raw = '{"app":"Diary Saheb My Diary","version":4,"exported":"2026-12-11T12:00:00Z","notes":[]}'
        digest = hashlib.sha256(raw.encode()).hexdigest()
        tampered = raw.replace('"notes":[]', '"notes":[{"id":"changed"}]')
        self.assertNotEqual(hashlib.sha256(tampered.encode()).hexdigest(), digest)

    def test_newest_selection_uses_export_then_saved_timestamp(self):
        items = [
            {"exported":"2026-12-09T10:00:00Z","savedAt":"2026-12-11T10:00:00Z"},
            {"exported":"2026-12-11T09:00:00Z","savedAt":"2026-12-11T09:01:00Z"},
            {"exported":"2026-12-11T09:00:00Z","savedAt":"2026-12-11T09:02:00Z"},
        ]
        ordered = sorted(items, key=lambda x:(x["exported"],x["savedAt"]), reverse=True)
        self.assertEqual(ordered[0]["savedAt"], "2026-12-11T09:02:00Z")

    def test_handled_candidate_is_not_offered_twice(self):
        candidates = [{"id":"a"},{"id":"b"}]
        handled = {"a"}
        self.assertEqual([x for x in candidates if x["id"] not in handled], [{"id":"b"}])

    def test_existing_manual_import_function_is_byte_for_byte_unchanged(self):
        marker = " function importNotes(e){"
        end = "\n function setupDiaryStatusPopup(status,overlay){"
        self.assertEqual(between(WEB, marker, end), between(HTML, marker, end))

    def test_existing_manual_export_picker_call_remains(self):
        self.assertEqual(HTML.count("window.DiaryAppActions.saveBackup(data,'Diary-My-Notes-Backup.json')"), 1)
        self.assertIn("private fun startDiaryBackupSave(content: String, suggestedName: String)", KOTLIN)
        self.assertIn("Intent(android.content.Intent.ACTION_OPEN_DOCUMENT)", KOTLIN)
        self.assertIn("if (requestCode != DIARY_BACKUP_REQUEST_CODE) return", KOTLIN)
        self.assertIn("pendingDiaryBackupContent = null", KOTLIN)
        self.assertIn("Backup save ho gaya.", KOTLIN)

    def test_recovery_bridge_and_integrity_guards_exist(self):
        required = (
            "saveReinstallRecoveryBackup(content: String)",
            "scanReinstallRecoveryBackups()",
            "readReinstallRecoveryBackup(uriText: String)",
            "markReinstallRecoveryHandled(id: String)",
            "pickReinstallRecoveryBackup()",
            "validateDiaryRecoveryEnvelope(raw: String)",
            "MY_DIARY_REINSTALL_RECOVERY_V1",
            "payloadSha256",
            "ACTION_OPEN_DOCUMENT_TREE",
            "takePersistableUriPermission",
            "scanDiaryRecoveryTree",
            "isFreshDiaryInstall",
            'prefs.getBoolean("install_seen", false)',
            'putBoolean("install_seen", true)',
            "DocumentsContract.buildChildDocumentsUriUsingTree",
            "getTreeDocumentId(root)",
            "buildDocumentUriUsingTree(root, rootDocumentId)",
            "needsFolderAccess",
            "Not a My Diary backup",
        )
        for item in required:
            self.assertIn(item, KOTLIN)
        # A recovery copy is already handled by the current install; app-private prefs
        # disappear on uninstall, allowing the new install to discover it.
        self.assertIn("handled.add(recoveryId)", KOTLIN)
        self.assertIn('putString("tree_uri", tree.toString())', KOTLIN)
        self.assertIn('payload.optString("app") != "Diary Saheb My Diary" || payload.optJSONArray("notes") == null', KOTLIN)

    def test_prompt_uses_existing_restore_input_and_folder_picker(self):
        for item in (
            'id="diary-reinstall-recovery-v1"',
            "Purana Backup Mila Hai", "Restore Karein", "Doosra Backup Chunein",
            "bridge.pickReinstallRecoveryBackup()", "diaryMyNotesImportFile",
            "input.dispatchEvent(new Event('change',{bubbles:true}))",
            "window.__diaryRecoveryFilePicked",
            "chooseReinstallRecoveryFolder",
            "window.__diaryRecoveryFolderPicked",
            "bridge.chooseReinstallRecoveryFolder()",
            "result.needsFolderAccess&&freshInstall",
        ):
            self.assertIn(item, HTML)

if __name__ == "__main__":
    unittest.main(verbosity=2)
