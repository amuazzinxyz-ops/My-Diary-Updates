# My Diary — Private Locker Pattern & Fingerprint Setup Stays Open — Web Update 771 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for My Diary **Web Update 771**. These are user-confirmed phone test results.
- Exact requested corrections in **🔐 Private Locker**:
  - After successfully setting **🔷 Pattern**, the Private Locker remains open and refreshes its settings in place; it does not close and return to the **Me** section.
  - After successfully setting **👆 Fingerprint** (native Android path or supported web fallback), the Private Locker likewise remains open and refreshes its settings in place.
  - **🔷 Pattern Set Karein** is hidden once a Pattern lock is configured, and **👆 Fingerprint Set Karein** is hidden once a Fingerprint lock is configured. The already-configured lock's set action is no longer shown as an available setup button.
- Feature PR **#1063** was merged to Main as commit `f44c4a6a97964cb3dfb455d4164a1703102b9986`. The feature change is confined to **`web-source/index.html`**: it adds an in-place setup-completion refresh for Pattern/Fingerprint and conditionally hides the two setup controls when their respective lock is already configured. Existing Private Locker removal behavior from Web 770 is preserved. No unrelated feature, saved data, PIN, notes, photos, Backup/Restore, alarm, or native Android code was changed.
- Web-only publisher workflow **#1206 / run ID 51578884124** completed **SUCCESS**. Live Main `latest.json` advertises **Web Update 771**, with web SHA-256 `34cda1a124ff7843dcaba1a9e4e787e424bc398e6ae611392eebe3eb4975deae`.
- After publication, Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `e761fc40055bdb0f5fc30079418ff5b884e9f593` (both 827,351 characters).
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. APK metadata and artifact are unchanged. No APK build, signing, or native Android change was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-24). Phone Test: PASS (user-confirmed 2026-12-24).**
- Register safety backup branch created immediately before this Register update: `backup/pre-web771-register-update-2026-12-24`; its Register blob SHA was verified as the pre-edit Main Register blob `9928ee79dfe3c5438cdd6c970684b5e329675691`.
- My Diary only; MUAZZIN untouched.

## Web 772 — Live Web Version 772 — 2026-12-25

- Main was restored to the exact previously approved **Web Update 772** bundle. Current live manifest advertises **webVersion 772** and SHA-256 **dd6c400fe29b97df5b8b853c88e0a7aab4012a6a715b2130d08a9027b934a39a**.
- Live `web-source/index.html` and `diary-web/index.html` are byte-identical; both Git blob SHA values are **6f1d0cb406cfa01349c974828152d3bb904bf327** (827,323 characters each).
- Main update commit: `deee9053e1bdeb8888f899e064c8da7d354b29f4`. Previous Main version safely preserved in a backup branch.
- Web publisher workflow **#1224 / run ID 51644540393** completed **SUCCESS**. Its log explicitly confirms: **“SKIP: published mirror and advertised checksum already match source”**; no new web version was generated.
- APK metadata/artifact were left unchanged: **1.0.237 / versionCode 236**. No APK build or native Android edit was performed.
- After the live Web 772 version was restored, the user confirmed: **Check for Update: PASS** and **Phone Test: PASS**.


# My Diary — Private Locker Unlock PIN Hint Text — Web Update 772 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for **Web Update 772**.
- Exact requested change, and no other UI change: in the **Private Locker unlock PIN** input, replace the placeholder **`4 digit PIN (purana 6 digit PIN bhi chalega)`** with **`4 digit PIN Dale`**. The other occurrence of the old wording elsewhere was intentionally left unchanged.
- Only the exact Private Locker unlock input was edited in **`web-source/index.html`** and mirrored **`diary-web/index.html`**. Both files were verified identical at Git blob SHA **`6f1d0cb406cfa01349c974828152d3bb904bf327`**. The new placeholder occurs exactly once in the source.
- Main **`latest.json`** advertises **Web Update 772** with web SHA-256 **`dd6c400fe29b97df5b8b853c88e0a7aab4012a6a715b2130d08a9027b934a39a`**. Publisher workflow run **#1216** completed **SUCCESS**; its final verification reported the published mirror and advertised checksum already match the source.
- APK metadata and APK artifact were not changed: **versionCode 236 / versionName 1.0.237**, APK SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed). Phone Test: PASS (user-confirmed).**
- Register safety backup branch created before this update: **`backup/pre-web772-register-update-2026-12-24`**.
- My Diary only; MUAZZIN untouched.



## Web 772 — User Test Confirmation After Live Restore — 2026-12-25

- User explicitly confirmed after the live Web 772 restoration: **Check for Update: PASS** and **Phone Test: PASS**.
- Current live `latest.json` was rechecked: **webVersion 772**, web SHA-256 **dd6c400fe29b97df5b8b853c88e0a7aab4012a6a715b2130d08a9027b934a39a**.
- The Web 772 source and published mirror were verified byte-identical at Git blob SHA **6f1d0cb406cfa01349c974828152d3bb904bf327**. Publisher workflow **#1224 / run ID 51644540393** completed **SUCCESS**.
- APK metadata/artifact remain unchanged: **1.0.237 / versionCode 236**. No APK build or native Android code change was made.
- Register backup branch created before this entry: **backup/pre-web772-phone-pass-register-2026-12-25**.
- This entry records the user's fresh post-restore Check for Update and Phone Test confirmation and supersedes the earlier pending-confirmation note above.
- My Diary only; MUAZZIN untouched.


## Web 773 — Private Locker Save Button Labels — 2026-12-25

- Exact requested change in **Private Locker**:
  - New Entry save button: **`New Entry Save Karein`**.
  - Entry Edit save button: **`Entry Edit Save Karein`**.
  - Save button width adjusts to its text, keeps the label on one line, and the action row can wrap on narrow screens.
- Only the two save-button labels and their button sizing behavior were changed. Existing Private Locker functions, PIN, saved entries, notes, photos, Backup/Restore, alarms, and native Android code were not changed.
- Live `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **`6bc8a962894304d9eae28d09fb68aecb7a125ed3`** (827,421 characters each). The two new labels are present; the two old labels are absent.
- Live Main `latest.json` advertises **Web Update 773** and SHA-256 **`d8a9569f44032068cbcc8c325d462b6414e443358130f12dedd2391adc1e8049`**, matching the publisher's computed source checksum.
- APK remains **My Diary 1.0.237 / versionCode 236**, SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, or native Android edit was performed.
- Web-only publisher workflow **#1225 / run ID 51709855653** ended **FAILURE** because its push was rejected as non-fast-forward after another Main update. A fresh live check then confirmed source, mirror, and advertised checksum are all aligned at Web 773.
- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** on **2026-12-25**.
- Register backup branch created before this update: **`backup/pre-web773-register-pass-2026-12-25`**.
- My Diary only; MUAZZIN untouched.

## Current Approved Baseline — Web 773 — 2026-12-25

- **Last approved version:** Web 773.
- **User-confirmed results:** Check for Update PASS; Phone Test PASS.
- **Current APK:** 1.0.237 / versionCode 236 (unchanged).

## Web 774 — Kharcha Summary Lines Removed — 2026-12-25 — USER-CONFIRMED PASS

- Exact requested UI change: removed only the two summary display lines from **My Kharcha**:
  - **Kul Aamdani • Kul Kharch • Baqi**
  - **Category ke hisaab se**
- Safety boundary: only the single Kharcha summary-rendering block inside `renderMeFeatureList()` was removed. The Kharcha record loading, saved entries, record filtering/search, category filter, entry rendering, and other action paths remain in place. No calculation or saved-data schema outside that display block was edited.
- Diff verification against the Web 773 baseline: exactly **one file** changed in the source commit (`web-source/index.html`), with **1 addition / 7 deletions**; the one addition is the required `if(kind==='udhaar')` branch boundary replacing the old `}else if` boundary. No unrelated source files or native Android files changed.
- Web-only publisher workflow **#1232 / run ID 51791552602** completed **SUCCESS**. It published **Web 774** without rebuilding an APK.
- Live `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **`a1ced599cb83a57c17583869463a0f29487e3ea1`** (826,326 characters each).
- Live `latest.json` advertises **webVersion 774** and web SHA-256 **`1b09116bfc8af2345c0a9125960d5445124742dc73e6e5aab3130b78dfaafc8e`**. Release notes identify the two removed summaries.
- APK remains **My Diary 1.0.237 / versionCode 236**, APK SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, native Android source edit, or APK metadata change was performed.
- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** on **2026-12-25**.
- Pre-change safety backup branch: **`backup/pre-web774-kharcha-summary-removal-2026-12-25`**. Register-update safety backup branch: **`backup/pre-web774-register-pending-phone-test-2026-12-25`**.
- **Current approved PASS baseline: Web 774.** It supersedes Web 773.
- My Diary only; MUAZZIN untouched.


## Web 775 — My Kharcha Complete Saved-Entry Details — 2026-12-25 — USER-CONFIRMED PASS

- Exact requested change: each saved **My Kharcha** entry now displays its own **Raqam**, **Kharcha**, calculated per-entry **Baqi** (Raqam minus Kharcha), **Category**, **Tafseel** (when entered), and **Tareekh**.
- The calculation is per entry only; it does not introduce or change a cumulative account balance.
- Only the single existing Kharcha entry-detail rendering expression in `web-source/index.html` was changed. Existing record fields/storage, save/edit behavior, calculations elsewhere, PDF/report, search/filter, other features, and native Android code were not edited.
- Pre-change backup branch: `backup/pre-web775-kharcha-entry-details-2026-12-25`.
- Web-only publisher workflow **#1234 / run ID 51793114396** completed **SUCCESS**. It published **Web Update 775** without rebuilding an APK.
- Live `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA **`3a711cd297080a238b09e7fc4a47f415c73bcf1c`** (826,584 characters each).
- Live `latest.json` advertises **webVersion 775** and web SHA-256 **`e1880212100d7320a028ebea6c529c06935ace4beb4295599c01afb512de7a6b`**.
- APK remains **My Diary 1.0.237 / versionCode 236**, SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, APK metadata change, or native Android edit was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-25). Phone Test: PASS (user-confirmed 2026-12-25).**
- Register backup branch: `backup/pre-web775-register-pending-test-2026-12-25`.
- My Diary only; MUAZZIN untouched.

## Current Approved Baseline — Web 775 — 2026-12-25

- Latest published web version: **775**.
- **Check for Update: PASS (user-confirmed 2026-12-25). Phone Test: PASS (user-confirmed 2026-12-25).**
- Publisher verification: PASS; source/mirror equality: PASS.
- **Web 775 is now the current approved PASS baseline**, superseding Web 774.
- APK remains **1.0.237 / versionCode 236**; APK artifact and SHA-256 are unchanged. No APK build or native Android change was performed.
- My Diary only; MUAZZIN untouched.

## Web 776 — My Kharcha PDF Report Temporary Entry View + Close Control — 2026-12-25 — USER-CONFIRMED PASS

- Exact requested behavior in **My Kharcha**:
  - Tapping **📄 PDF Report** enters the existing PDF entry-selection mode and temporarily moves the saved-entry list directly below the PDF Report control, like the Search results position.
  - A separate **×** close control appears beside PDF Report while selection mode is active.
  - Tapping **×** exits selection mode, clears the temporary PDF selection, hides the close control, and returns the entries to their normal position (or preserves the Search-results position when a search query is active).
- Safety boundary: only the PDF report control row and the existing Kharcha/Search list-order expression in **`web-source/index.html`** were changed (2 additions / 2 deletions). Search behavior itself, PDF generation/export/save logic, saved data, entry fields, other features, and native Android code were not edited.
- Pre-change source backup branch: `backup/pre-web776-pdf-report-toggle-2026-12-25`.
- Register-update safety backup branch: `backup/pre-web776-register-pass-2026-12-25`.
- Source commit: `7e181aa3d385613a689631a9405dfdb4fbc9296f`. Publisher commit: `fb57c21b6e7c480a8f827140efb598aef241d3eb`.
- Web-only publisher workflow **#1236 / run ID 51796489542** completed **SUCCESS**. It published **Web Update 776** without rebuilding an APK.
- Live `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **`007cfe9a5c03dae2515ddaa635759172018cdb65`** (827,504 characters each).
- Live `latest.json` advertises **webVersion 776** and web SHA-256 **`5c6e453d92b782807ad708b66d411111f907b856fcc3cb640ec1e0fefeeca51d`**.
- APK remains **My Diary 1.0.237 / versionCode 236**, APK SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. APK metadata/artifact are unchanged; no APK build, signing, or native Android edit was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-25). Phone Test: PASS (user-confirmed 2026-12-25).**
- **Web 776 is now the current approved PASS baseline**, superseding Web 775.
- My Diary only; MUAZZIN untouched.

## Web 777 — Private Locker First Keyboard-Focus Fix — 2026-12-25 — NOT APPROVED

- First web-only focus restoration attempt for Private Locker message popups.
- Source commit: `348dd9caafbd33ca256981b29c3c316d0537db7d`; publisher workflow **#1237 / run ID 51802778477** completed **SUCCESS**.
- Live Web 777 source/mirror were byte-identical at Git blob SHA `28c85e1ddf9625cd1cff6974bfa5b6191e6f3c76`; live `latest.json` advertised webVersion **777** and web SHA-256 `c017230fc4da44bb14bdfa9b4c6c21af344254cfbde88fe6389cb8ec56ed37ef`.
- User's phone feedback identified remaining keyboard-focus failures in multiple Private Locker validation steps. Therefore Web 777 is **not an approved PASS baseline** and must not be used as the current approved state.
- APK remains **1.0.237 / versionCode 236**; no APK or native Android change.

## Web 778 — Remaining Private Locker Keyboard-Focus Cases — 2026-12-25 — PUBLISHED / PHONE TEST PENDING

- Exact narrow fix: focus the correct input before the existing Private Locker validation popup opens in these three cases:
  1. Wrong Favourite Name during PIN recovery (clear and refocus the Favourite Name input before opening the error popup).
  2. Favourite Name left blank during Lock ON (refocus that input before opening the error popup).
  3. PIN mismatch in the old-PIN upgrade form (focus the field that needs correction before opening the error popup).
- Only `web-source/index.html` was changed, with exactly **3 targeted replacements**. Popup design, text, close (×) control, other Locker flows, saved data, PIN/recovery data, and all unrelated app features were left unchanged.
- Pre-change source backup branch: `backup/pre-private-locker-keyboard-web777-2026-12-25`.
- Source commit: `20d7c4c83bf6c6a47cb819a415618467e41dc587`.
- Web-only publisher workflow **#1238 / run ID 51804279319** completed **SUCCESS**. No APK build or native Android edit was performed.
- Live `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **`506c2a9e6b8bd8f3efcd0932eb65a16ad4f10274`** (827,683 characters each).
- Live `latest.json` advertises **webVersion 778** and web SHA-256 **`8d478f04ea9ed3f5274d4413f2755f42095516db827f0db4bad3c5411fa6689e`**.
- APK remains **My Diary 1.0.237 / versionCode 236**, SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, metadata change, or native Android source edit.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: awaiting user confirmation on Web 778. Phone Test: awaiting user confirmation on Web 778.**
- Register safety backup branch: `backup/pre-web778-register-update-2026-12-25`.
- **Current approved PASS baseline remains Web 776 until Web 778 passes the user's Check for Update and Phone Test.**
- My Diary only; MUAZZIN untouched.

## Web 779 — Private Locker Wrong-PIN Keyboard Focus (Lock ON + Lock OFF) — 2026-12-25 — APPROVED PASS

- User identified the two remaining cases after Web 778: (1) entering a wrong PIN after Private Locker Lock ON, and (2) entering a wrong PIN when choosing Lock OFF.
- Code inspection confirmed both paths use the same shared `privateLockerPinForm(config)` PIN-verification handler. The wrong-PIN branch was opening the existing message popup while the PIN input was still disabled; the popup therefore did not reliably retain the PIN field as the focus target.
- Exact narrow fix: in that shared wrong-PIN branch, re-enable and focus the PIN input immediately before opening the existing **“PIN galat hai.”** popup. When the popup is dismissed, its existing focus restoration returns focus to the PIN field. This single shared-handler fix covers both Lock ON and Lock OFF wrong-PIN cases.
- Only one exact replacement was made in `web-source/index.html`. No popup design/text/close control, PIN validation logic, saved PIN or recovery data, other Private Locker flows, unrelated features, or native Android code was changed.
- Pre-change source backup branch: `backup/pre-private-locker-wrong-pin-focus-web778-2026-12-25` (verified to contain the exact pre-edit source blob).
- Source commit: `171b5939448626056df85a976b79bd32a4bea502`.
- Web-only publisher workflow **#1239 / run ID 51806064218** completed **SUCCESS**. It published **Web Update 779**; no APK build or native Android edit was performed.
- Live `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **`a458a904aded744152a926b3109d8c40b63d80c9`** (827,714 characters each).
- Live `latest.json` advertises **webVersion 779** and web SHA-256 **`c2210c530962db5b1cbbdf845ec569eee73bdf017a4ba0504f0b1c3e7b60d978`**.
- APK remains **My Diary 1.0.237 / versionCode 236**, SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, metadata change, or native Android source edit.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-25). Phone Test: PASS (user-confirmed 2026-12-25).**
- Register safety backup branch: `backup/pre-web779-register-update-2026-12-25`.
- **Web 779 is now the current approved PASS baseline**, superseding Web 776. The two user-confirmed remaining wrong-PIN cases (Lock ON and Lock OFF) are included in this approved release.
- My Diary only; MUAZZIN untouched.


## Web 780 — Personal Calendar & Smart Reminder Search-Result Delete Button Right-Edge Clipping Fix — 2026-12-25 — PUBLISHED / USER TEST PENDING

- User reported that search-result entries were visible, but the right side of the **Hataayein/Delete** button was clipped in both Personal Calendar and Smart Reminder. This is distinct from the whole-page horizontal shift; Web 764's search/list containment and list-above-search behavior were retained.
- Exact narrow fix: added one scoped CSS block, `web780-calendar-reminder-search-delete-button-fit`, for the existing Calendar/Smart Reminder saved-entry action row. The row can wrap within the available card width, and its Edit/Delete buttons can shrink within that row instead of being clipped at the right edge.
- Only `web-source/index.html` was changed: **16 CSS additions, 0 deletions**. No JavaScript, search/filter logic, list repositioning, entry data, Add/Ringtone controls, alarms, PIN, notes, photos, other Diary sections, native Android code, or APK was changed.
- Pre-change backup branch: `backup/pre-calendar-reminder-delete-button-web779-2026-12-25`.
- Feature branch: `fix/calendar-reminder-delete-button-clipping-web780-2026-12-25`. PR **#1072**, merged successfully. Merge/source commit: `471814fb553099c7a1a97f24ae7dab2707430fcf`.
- Web-only publisher workflow **#1240 / run ID 51816969585** completed **SUCCESS**. It published **Web Update 780** without rebuilding an APK.
- Live `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **`d5623b1f81deb500ee6e17ddff3a5e5cf487d77f`**. The new scoped CSS block appears exactly once in the live source.
- Live `latest.json` advertises **webVersion 780** and web SHA-256 **`d08d3326f65dee79882e7efe5e4e71d1ca483a010738ccc898e26e19fdb68350`**.
- APK remains **My Diary 1.0.237 / versionCode 236**, SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, metadata change, or native Android source edit.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-25). Phone Test: PASS (user-confirmed 2026-12-25).**
- **Web 780 is now the current approved PASS baseline**, superseding Web 779.
- Register safety backup branch: `backup/pre-web780-register-update-2026-12-25`.
- My Diary only; MUAZZIN untouched.

## Web 781 — Personal Calendar & Smart Reminder Search Actions One-Line Layout — 2026-12-25 — SOURCE MERGED / PUBLICATION PENDING

- User authorized a careful attempt to keep **Edit** and **Hataayein** on one line in both Personal Calendar and Smart Reminder search-result cards, without reducing the saved-entry text size.
- Exact scoped CSS change: the existing Web 780 action row now uses `flex-wrap:nowrap` with a 6px gap; only the Edit/Delete buttons use 12px text and 6px × 8px padding, with labels kept on one line. Saved-entry text, card width, search behavior, list positioning, and other controls remain unchanged.
- PR **#1073** merged to Main as commit `822f77b03c64c09278235a4449906178dae313c1`. The PR diff contains only the same scoped CSS block in `web-source/index.html` and its `diary-web/index.html` mirror. The two live Main files were fetched after merge and verified byte-identical at Git blob SHA `3ff6b3fed5cab37a468d8e0c839c3c56dda0841d` (828,572 characters each). The Web 781 CSS block appears exactly once.
- Pre-change backup branch: `backup/pre-calendar-reminder-one-line-actions-web780-2026-12-25`. Register-update backup branch: `backup/pre-web781-register-pending-publish-2026-12-25`.
- **Publication is not yet verified:** live `latest.json` still advertises Web 780 and its prior SHA-256. Therefore Web 781 is not yet available through Check for Update and must not be treated as published or approved. Current approved PASS baseline remains **Web 780** until publication and the user's Check for Update + Phone Test confirmations.
- APK remains **My Diary 1.0.237 / versionCode 236**; no APK build, signing, metadata change, or native Android edit was performed. My Diary only; MUAZZIN untouched.

## Web 781 — Personal Calendar & Smart Reminder Search Actions One-Row Layout — 2026-12-25 — PUBLISHED / USER TEST PENDING

- Exact requested change: in **Personal Calendar** and **Smart Reminder** search-result cards, keep **Edit** and **🗑️ Hataayein** on one line rather than allowing the Delete button to wrap below.
- Only the two action buttons were compacted: **12px** text, **6px × 8px** padding, and **6px** gap. The action row remains within the existing card width. Saved-entry text size, card width, search/filter behavior, entry data, alarms, Add/Ringtone controls, and all unrelated features remain unchanged.
- Only the existing scoped Calendar/Reminder action CSS was changed in **`web-source/index.html`** and its mirror **`diary-web/index.html`**. No JavaScript, native Android source, APK, PIN, notes, photos, or other feature was changed.
- Feature PR **#1073** merged successfully as commit **`822f77b03c64c09278235a4449906178dae313c1`**. Its change is limited to the one scoped CSS block in the two web bundle copies.
- Web-only publisher workflow **#1241 / run ID 51818547793** completed **SUCCESS**. Its log confirmed the published mirror already matched source and repaired the advertised checksum. The feed was then corrected to advertise **Web Update 781** (rather than retaining the old Web 780 number), with web SHA-256 **`f9648a076724ecea4eb96b3089bffa5eb11f06032fa510ad73a6e026b091f7d4`**.
- Live source and mirror are byte-identical at Git blob SHA **`3ff6b3fed5cab37a468d8e0c839c3c56dda0841d`**. APK remains **1.0.237 / versionCode 236**, SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, or native Android edit was performed.
- **Publisher workflow: SUCCESS. Source/mirror equality: PASS. Manifest advertises Web 781 and its verified SHA-256. Check for Update: awaiting user confirmation. Phone Test: awaiting user confirmation.**
- Pre-change safety backup: **`backup/pre-calendar-reminder-one-line-actions-web780-2026-12-25`**. Register-update safety backup: **`backup/pre-web781-register-pending-test-2026-12-25`**.
- **Current approved PASS baseline remains Web 780 until Web 781 passes the user's Check for Update and Phone Test.**
- My Diary only; MUAZZIN untouched.
