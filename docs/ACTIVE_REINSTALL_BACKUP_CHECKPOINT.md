## 2026-12-11 — Corrected requirement: find existing backups in the selected phone storage tree

- User's explicit requirement is that a backup stored anywhere accessible on the phone is recognized by My Diary on the first launch after reinstall, then the app offers **Restore Karein**. The first implementation was too narrow because it only scanned `Downloads/My Diary Recovery`; that implementation is superseded and must not be treated as satisfying the requirement.
- Current implementation now asks for a one-time Android Storage Access Framework folder grant on a fresh install, persists the selected tree URI, recursively scans that selected folder and its descendants (bounded depth/file count), and validates candidate content instead of trusting the filename. It recognizes both the new SHA-256 recovery envelope and existing manual My Diary JSON backups, including older versions accepted by the existing `importNotes(e)` restore pipeline.
- A valid candidate is sorted by export timestamp and offered through **Purana Backup Mila Hai → Restore Karein**. Restore still dispatches to the existing hidden import input and existing `importNotes(e)` pipeline. Manual Backup save picker, manual Restore picker, and `importNotes(e)` remain unchanged; regression test compares the manual import function byte-for-byte.
- Fresh-install guard prevents the folder permission prompt from appearing on ordinary app upgrades. A first install/reinstall triggers the one-time folder selection. Android scoped storage does not permit silent recursive access to arbitrary protected folders; the user must grant access to a parent folder through Android's picker. The app can scan that granted tree, but Android may prevent granting storage roots or protected locations such as Android/data. Do not promise access outside granted storage trees.
- Final source commit: `66a9afb8333cb4a590740da03c389ead143b435d`. Feature branch: `feature/reinstall-backup-restore-2026-12-11`; safety branch unchanged: `backup/pre-reinstall-restore-feature-2026-12-11`.
- Workflow run #678 / `48803524450`: recovery contract tests **8/8 PASS**; existing manual Backup/Restore preservation checks PASS; JavaScript syntax checks PASS; Debug APK build PASS; signed Release APK build PASS; signing certificate SHA-256 fingerprint matches the original supplied certificate `23a4e93f3c7911dce18389ea583548700c6ad6a3759707f1cd222d07e2408b5a`.
- Signed candidate artifact: `My-Diary-1.0.234-signed-APK`, artifact ID `16534480129`; app identity `com.personal.diaryapp`, version `1.0.234`, versionCode `233`. This is a **test candidate only**. No release/publish/merge; Main `latest.json` remains unchanged at APK 1.0.233 / code 232 / Web 661. User phone test is still required. No emulator test was run; prior hosted Android 15 emulator boot failure was infrastructure-only.
- My Diary only. MUAZZIN untouched.

# My Diary — Reinstall Backup Recovery — Active Checkpoint

Updated: 2026-12-11

## Project safety
- Repository: amuazzinxyz-ops/My-Diary-Updates
- Feature branch: feature/reinstall-backup-restore-2026-12-11
- Safety branch: backup/pre-reinstall-restore-feature-2026-12-11
- Both branches started from base commit: fb4d59d19de6853d1dc82cac75228761b6a1a685
- Main/latest.json remain unchanged. No feature code has been edited and no APK has been built or published.
- My Diary only. Never modify MUAZZIN.
- Manual Backup/Restore must remain unchanged: preserve the existing Backup Banayein picker, manual import/restore, existing JSON version-4 format and all UI/behavior.

## Last confirmed release baseline
- APK 1.0.233 / versionCode 232 / package com.personal.diaryapp
- APK SHA-256: 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245
- Web Update 661; web SHA-256: 44633f1e33bc47a454b584834256a3c56837dbdeb8b7acc49f06165e37f0b591
- web-source/index.html and diary-web/index.html byte-identical at blob 97cc85037497373149bae7a4f928813113d0ff9c
- latest.json still advertises APK 1.0.233 / 232 and Web 661.
- Next APK version likely 1.0.234 / code 233, but confirm all workflow guards before changing.

## Inspected source
- Downloaded successful workflow artifact ID 16444479817 as /mnt/data/Diary-original-Android-source.zip.
- Extracted to /mnt/data/diary_src.
- Original ZIP MainActivity.kt is the unpatched base. Native Diary actions are injected by scripts/add_diary_app_actions.py.
- In generator, DiaryNativeActions.saveBackup(content, suggestedName) calls startDiaryBackupSave().
- startDiaryBackupSave launches ACTION_CREATE_DOCUMENT (manual save picker).
- onActivityResult handles DIARY_BACKUP_REQUEST_CODE and writes the exact JSON content to the user-selected URI, then calls notifyDiaryBackupResult().
- Do not rewrite/replace those manual methods or change the web importNotes() manual restore logic.
- web-source/index.html backup JSON version is 4 and includes exported ISO timestamp, notes, My Documents, My Memories, Calendar, Reminders, Kharcha, Udhaar, and Private Locker.
- Existing importNotes(e) is the complete manual import path and should remain intact.
- Build workflow .github/workflows/build-diary-from-zip.yml extracts the ZIP, overlays the exact web-source bundle, runs scripts/add_diary_app_actions.py, validates JS, builds APK, and has hardcoded Web 659 / APK 1.0.233 / code 232 release guards. Do not bulk-replace; inspect each guard.
- No source files have been modified yet.

## Android storage finding
- Official Android docs state shared MediaStore media and shared Downloads/document files are not removed on uninstall, unlike app-specific files.
- MediaStore Downloads is available from Android 10 (API 29); documents and downloads created by other apps generally require Storage Access Framework selection.
- Relevant docs:
  - https://developer.android.com/training/data-storage
  - https://developer.android.com/training/data-storage/shared/media
- Proposed safe design to validate: create an additional recovery-only copy in shared Downloads using a distinct native helper, leaving the selected manual backup file untouched. Put a self-identifying metadata envelope inside the recovery copy (app/package ID, schema, exact exported backup date/time, save time, payload SHA-256, payload JSON, record counts). Keep all older copies; never overwrite.
- On next install, scan eligible recovery files, validate marker/hash/schema, choose newest by embedded export timestamp then exact saved timestamp, not filename/count. Renaming the file must not invalidate detection.
- Need verify Android behavior for reinstalled package querying its previously app-created Downloads item on actual emulator/device; do not claim guaranteed until tested.
- One-time prompt must be separate from manual UI: “Purana Backup Mila Hai”, date/time/count, Restore Karein and ×. Reuse existing import behavior via an isolated recovery entry point without altering manual importNotes().
- Track dismissed/restored recovery ID so prompt is one-time per candidate.
- If OS does not permit safe automatic access, use a separate SAF folder/file selection fallback; never silently claim auto-discovery.

## Next steps (continue from here)
1. Re-read this checkpoint and Master Register before edits.
2. Inspect complete generator injection anchors, exact Android manifest/build config, workflow emulator/test jobs, and JS DOM points for isolated recovery prompt.
3. Implement only isolated native recovery storage/scanning plus a separate JS recovery prompt/import adapter. Do not alter existing manual save picker or manual importNotes() behavior.
4. Add tests for envelope metadata/hash/ordering/rename detection/invalid files/one-time prompt and manual backup restore regression.
5. Run source verification, JS syntax, Kotlin/Gradle build, emulator tests, APK integrity/signature/hash and all regression checks. A successful CI test is not a phone PASS; user must confirm phone testing.
6. Do not update Main/latest.json or publish unless all automated checks pass. Then user phone-tests. Release version and exact web bundle must be verified before publishing.
7. Update this checkpoint after every major stage with branch/head commit, changed files, tests, results, and next action.

## User's explicit constraints
- Keep manual Backup/Restore exactly as the user likes it.
- User asked for checkpoints during work so a new chat can continue at the exact point without restarting.
- Do not make unsupported PASS claims; no publish if any test fails.

## Inspection milestone — 2026-12-11
- Re-read the current Main Master Register and live `latest.json`: the confirmed baseline is APK 1.0.233 / versionCode 232 and Web Update 661. The live web source SHA-256 is `44633f1e33bc47a454b584834256a3c56837dbdeb8b7acc49f06165e37f0b591`.
- Confirmed the feature branch build workflow is stale: its header and release guards still target APK 1.0.233 / code 232 with Web 659, and its pre-build feed guard expects APK 1.0.232 / code 231 with Web 659. Before a future release build, these must be deliberately updated to the actual 1.0.233 / 232 / Web 661 baseline and the approved next release 1.0.234 / 233; do not bulk-replace unrelated Web 659 checks.
- Inspected the actual manual Backup/Restore code. `exportNotes()` creates the existing version-4 JSON and calls `DiaryAppActions.saveBackup()`; native `startDiaryBackupSave()` opens `ACTION_CREATE_DOCUMENT`; `onActivityResult()` writes the chosen file. `importNotes(e)` performs the full current restore, including Private Locker validation and merge. These paths remain untouched so far.
- The current build workflow has JavaScript syntax and source guards plus Gradle APK build/signing checks, but no emulator/instrumentation/connected-device test step was found in the inspected workflow. A successful APK build alone cannot prove Android post-reinstall folder access or UI recovery behavior.
- Android storage conclusion: app-private files and persisted SAF grants cannot be relied on after uninstall. Keep recovery copies separate in shared Downloads and plan a one-time SAF folder selection after reinstall where Android does not expose prior app-created Downloads files. Validate actual API-level behavior; do not promise automatic discovery until device/emulator evidence exists.
- No source implementation has been committed. No APK has been built or published. Main, `latest.json`, Web Update 661, the manual backup/restore functions, and MUAZZIN remain unchanged.

## Recovery integration point inspection — 2026-12-11
- Confirmed the existing manual restore input is `#diaryMyNotesImportFile`; its `change` listener is directly bound to the existing `importNotes` function. The separate recovery prompt can hand a validated payload to this same file-input path using a synthetic File/DataTransfer, without rewriting `importNotes(e)` or changing the manual picker/button.
- Confirmed the existing export payload is created in `exportNotes()` as version-4 JSON and includes the exact `exported` ISO timestamp. The separate recovery-only native save call can receive this same serialized payload while leaving the original `saveBackup(data, 'Diary-My-Notes-Backup.json')` call intact.
- The generated native class exposes `DiaryAppActions`; the original project ZIP is only an unpatched base, and native behavior must be added through the generator chain, not by editing the downloaded base artifact.
- Safe implementation order: add a distinct generator script after `add_diary_app_actions.py`; add a recovery-only native writer/scanner with unique files and SHA-256 envelope validation; add an isolated startup prompt and synthetic-file adapter in the APK's bundled HTML; add deterministic metadata/ordering/rename/tamper tests; then run the actual build and device-level checks.
- Important limitation remains: a MediaStore scan after uninstall/reinstall is not yet proven on the target phone. If no eligible files are visible, the recovery flow must offer a SAF file-picker fallback rather than claim that auto-discovery succeeded.
- No source implementation, APK, or release-feed change has been made in this milestone. The existing manual save and restore functions remain byte-for-byte unchanged.


## Implementation and signed build milestone — 2026-12-11

- Feature branch HEAD before this checkpoint update: `a893b89e8b551e36ce7db5f24a742c3c34fbd8e9`.
- Added `scripts/add_diary_reinstall_backup_recovery.py`: a separate post-generator patch that creates a unique recovery envelope in shared `Download/My Diary Recovery/`, validates package/schema/SHA-256, scans and sorts candidates by exported timestamp then saved timestamp, tracks handled IDs, and offers a SAF JSON-file picker fallback. It adds a separate startup prompt and sends the validated version-4 payload through the existing `diaryMyNotesImportFile` change event. The existing `saveBackup()`, `startDiaryBackupSave()`, and `importNotes(e)` code are not rewritten.
- Added `scripts/test_diary_reinstall_backup_recovery.py` with seven contract/regression tests: version-4 payload/hash, tamper rejection, timestamp ordering, one-time handled IDs, exact manual import function preservation, existing manual save-picker preservation, and recovery bridge/prompt/fallback markers.
- Updated `.github/workflows/build-diary-from-zip.yml` to use the actual Main baseline APK 1.0.233/code232/Web661 and next target APK 1.0.234/code233. Release publication is gated to Main only. Feature-branch builds may use the original signing certificate to create a signed test artifact, but cannot publish to Main or change `latest.json`.
- Build run #669 / run ID `48795055570`: build job **SUCCESS**. Recovery generator and contract tests passed; JavaScript syntax checks passed; Debug APK built; Release APK signed and original certificate fingerprint verification passed. Publish step was **SKIPPED** as intended. Signed APK artifact SHA-256: `0e28f3407aa28effcef082ac5db8739723baa13751b20a64d0a09cd4ffe74c00`.
- Added `scripts/test_diary_reinstall_recovery_emulator.py` and an Android 15 emulator job to test creating a recovery file, uninstalling, reinstalling, detecting it or using the SAF fallback, and restoring through the existing import path. The emulator job for run #669 is still **IN PROGRESS** at this checkpoint; do not call it PASS until the job finishes.
- Main and live `latest.json` remain unchanged at APK 1.0.233/code232/Web661. No PR has been merged and no APK/update has been published. Manual Backup/Restore remains the protected regression baseline. My Diary only; MUAZZIN untouched.

## Next action
- Continue polling Android 15 emulator job in run `48795055570`. If it fails, inspect its logs and correct the test/implementation narrowly, then rerun. Verify signed APK metadata/signature/hash after CI. Only after emulator tests pass, update this checkpoint and Master Register and prepare a draft PR for the user's phone test. User phone confirmation is still required; do not publish before that.


## Standard APK build verification milestone — 2026-12-11 (supersedes earlier emulator-pending next action)

- Feature branch current HEAD: `173bd6a768128651565c156d7e7506d32bd60cfe`; safety branch remains `backup/pre-reinstall-restore-feature-2026-12-11` at original base `fb4d59d19de6853d1dc82cac75228761b6a1a685`.
- Removed the hosted Android 15 emulator job after run #669 / job `150019393239` failed before the test script ran: emulator device `emulator-5554` repeatedly disappeared and the runner ended with `Timeout waiting for emulator to boot`. This was runner infrastructure failure, not an app restore assertion. The emulator-only test script was removed from the build workflow; use the normal fast process for native changes: code/contract checks → signed APK build → user phone test. Feature branch concurrency was isolated from Main release builds.
- Recovery lifecycle correction: when a recovery copy is written, its recovery ID is marked handled in app-private preferences for the current installation. Those preferences are removed by uninstall, so a reinstall can offer the old shared Downloads copy. The HTML install marker `diaryRecoveryInstallSeen` prevents prompting existing installations; a fresh install offers the SAF fallback once if MediaStore does not expose the previous file. This avoids showing a restore prompt immediately after creating a backup on the same install.
- Contract/regression tests now **8/8 PASS** in workflow run #673 / run ID `48798626729` (build job `150030414049`); generated JavaScript syntax checks and the complete Android Debug/Release Gradle builds passed. The existing manual `saveBackup()`, `startDiaryBackupSave()`, and `importNotes(e)` implementations remain unchanged; regression test verifies the manual import function is byte-for-byte unchanged and the existing SAF save-picker call remains.
- Signed test APK: My Diary `1.0.234` / versionCode `233`, package `com.personal.diaryapp`. Build verified original signing certificate SHA-256 fingerprint `23a4e93f3c7911dce18389ea583548700c6ad6a3759707f1cd222d07e2408b5a`. APK SHA-256 `493f630106d437c7ed9c8e4d6ca543c847d547d0fbbe4554cb9a47916fafc229`; signed artifact ZIP SHA-256 `9e131c2770da7f64afd0cb262606e0cb0081763242d70e64cdf3200afe79fa8d`; artifact ID `16529496251`.
- Main/live feed independently rechecked: APK `1.0.233` / code `232`, Web Update `661`; live APK SHA-256 remains `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`; web SHA-256 remains `44633f1e33bc47a454b584834256a3c56837dbdeb8b7acc49f06165e37f0b591`; `web-source/index.html` and `diary-web/index.html` remain identical at blob `97cc85037497373149bae7a4f928813113d0ff9c`.
- No merge, publish, or change to Main/latest.json. My Diary only; MUAZZIN untouched. The signed 1.0.234 APK is a test build only.

## Next action
- Prepare a draft PR from this feature branch for the user's phone test. The user must install/test the signed 1.0.234 APK, confirm that recovery backup creation, uninstall/reinstall discovery or SAF fallback, and restore of all exported sections work, and confirm the existing manual Backup/Restore still works. Do not merge/publish or change Main/latest.json until the phone test is confirmed PASS.


## Reinstall recovery first-launch picker correction — 2026-12-11

- User confirmed that APK 1.0.234 installed after uninstall/reinstall showed no Restore prompt and did not request folder permission. Treat that phone test as **FAIL**.
- Root cause found in the implementation's lifecycle gate: relying on `firstInstallTime == lastUpdateTime` did not reliably trigger the first-launch flow on the user's Android device.
- Replaced the unreliable timestamp comparison with an app-private `install_seen` marker. It survives in-place APK updates and is cleared by uninstall. The marker is written only after SAF folder permission is successfully granted, so cancelling the picker retries on the next launch.
- Changed first-launch behavior to invoke Android's SAF folder picker immediately when no recovery backup is visible and no saved folder permission exists. Once a folder is granted, the app recursively scans it and its descendants. Existing manual Backup/Restore importer and save picker remain unchanged.
- Recovery contract tests were updated; full build workflow run **#684**, ID `48807216133`, completed **SUCCESS**. Debug APK build PASS, signed Release APK build PASS, signing certificate verification PASS; publish step SKIPPED. Artifacts: signed APK ID `16534929794`, debug APK ID `16533793571`.
- New test candidate: My Diary **1.0.235 / versionCode 234**, package `com.personal.diaryapp`. Run URL: https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/48807216133
- Main/latest.json remains APK **1.0.233 / code 232 / Web Update 661**. No merge or publish. The 1.0.235 APK is test-only; phone test is still REQUIRED. Do not ask the user to uninstall again. Install 1.0.235 over their currently installed test APK; on first launch it should open the Android folder picker. After selecting the folder containing the backup, verify candidate detection and restore. Keep the existing app/data safe.
- My Diary only; MUAZZIN untouched.
