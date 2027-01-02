# My Diary — Web 862 — Heading BG Colour: Center Both Instruction Lines — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **862**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact requested adjustment: center both instruction lines within the white Heading BG Colour panel. First line horizontal offset is **-7px** and second line is **+2px**. The gap remains **6px** (first line bottom margin 6px; second line top margin 6px). Existing wording, 11px/10px font sizes, bold weights, dark-purple colours, palette, save behavior, and all other UI remain unchanged.
- Pre-edit source safety backup branch: `backup/pre-heading-center-correction-2027-01-02`. Approval/Register safety backup branch: `backup/pre-web862-register-approval-2027-01-02`; its Register blob SHA **1c98e15e548e81047c804ea4e273233f31e9a0f3** and latest.json blob SHA **f3d15690be1b96fd1b86b5b17f77bd2854e6b4c7** were verified against live Main before approval edits.
- Feature PR **#1313** merged as commit **078630febc9fe3121eb1c76712dec3c2e2df7fc9**. Main `web-source/index.html` and `diary-web/index.html` were re-fetched and verified byte-identical at Git blob SHA **986520462fd1269d2434d89caef81a363228378b**. Published Web 862 SHA-256: **c2e29a9792bbd7f8a5438279dd0905ab9accf153408e7b29f920ad645779f207**.
- Web-only publisher workflow **#1449 / run ID 53297473653** completed **SUCCESS**, verifying and publishing the HTML bundle without rebuilding the APK.
- Approval selectors are **New Update = Web 862 (APPROVED PASS)** and **Pichla Update = Web 860 (previous approved PASS)**. Web 862 is pinned to immutable commit **078630febc9fe3121eb1c76712dec3c2e2df7fc9** and SHA-256 above. Previous-approved Web 860 remains pinned to immutable commit **69c19601e6f2109513625bce8854eaba5a93efc2**, SHA-256 **3c4ed5ab2572a0ae90e2c0733182d0b425cc9ce63d0733ba54d8a2e0869c66eb**. Web 859 remains in release history and is no longer the immediate Pichla selector.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, signing, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN files were changed.
- **Feature merge: PASS. Source/mirror equality: PASS. Publisher workflow: SUCCESS. Web 862 SHA-256/feed match: PASS. Approval selector read-back: PASS. Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02).**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 860 — Heading BG Colour: Instruction Label Wording — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **860**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact requested change: in **Heading BG Colour**, change only the second instruction label from **“Colour Select Karne Par Khud Save Hoga”** to **“Colour Select Kare Khud Save Hoga”**. The first label, 10px text size, bold weight, dark-purple colour, centered alignment, 6px gap, horizontal alignment, colour palette, and save behavior remain unchanged.
- Feature PR **#1307** merged as commit **69c19601e6f2109513625bce8854eaba5a93efc2**. Only web-source/index.html and diary-web/index.html were changed for the feature. Both were verified byte-identical at Git blob SHA **e795fc23ab63eeddf1c845b7e31dd1b4f64d1867**. The old label occurs zero times and the new label occurs once.
- Web-only publisher workflow **#1442** completed **SUCCESS**. Published Web 860 SHA-256: **3c4ed5ab2572a0ae90e2c0733182d0b425cc9ce63d0733ba54d8a2e0869c66eb**. Live candidate latest.json advertised Web 860 with the matching SHA-256.
- Approval/Register safety backup branch: backup/pre-web860-register-approval-2027-01-02. Before approval edits, its Register blob SHA **56c10499e73973f393eeedf5fc9a5b4c4f18401b** and latest.json blob SHA **90a40c0219388b278a95c5a8033aa83999fe9d28** were verified identical to live Main.
- Approval selectors are now **New Update = Web 860 (APPROVED PASS)** and **Pichla Update = Web 859 (previous approved PASS)**. Web 860 is pinned to immutable commit **69c19601e6f2109513625bce8854eaba5a93efc2** and SHA-256 **3c4ed5ab2572a0ae90e2c0733182d0b425cc9ce63d0733ba54d8a2e0869c66eb**. Web 859 remains pinned to immutable commit **5b116644a9a60158566ac783ac4286065805b982**, SHA-256 **e4fc21671dda58669b27af30df0b4f23f5f4f6a3d423d0c3f3bf3f65551c13b1**.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, signing, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN files were changed.
- **Feature merge: PASS. Source/mirror equality: PASS. Publisher workflow: SUCCESS. Web 860 SHA-256/feed match: PASS. Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02).**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 859 — Heading BG Colour: Reduce Gap Between Two Instruction Lines to 6px — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **859**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact requested adjustment: in **Heading BG Colour**, reduce only the gap between the two existing instruction lines from 8px to 6px. The first line bottom margin and second line top margin are both 6px. Both texts, 10px font sizes, bold weights, dark-purple colour, centered alignment, second-line horizontal transform, colour grid, and all other behavior remain unchanged.
- Feature PR **#1305** merged as commit **5b116644a9a60158566ac783ac4286065805b982**. Exactly two files changed: `web-source/index.html` and `diary-web/index.html`. Both were freshly re-fetched and verified byte-identical at Git blob SHA **ccc67b7cbf73fb641258bc5b32be354be04ac7e6**. Both requested margin declarations were verified at 6px.
- Web-only publisher workflow **#1439 / run ID 53292869638** completed **SUCCESS**. It verified the HTML bundle and published mirror/checksum without rebuilding the APK. Published Web 859 SHA-256: **e4fc21671dda58669b27af30df0b4f23f5f4f6a3d423d0c3f3bf3f65551c13b1**. Immutable feature source commit: **5b116644a9a60158566ac783ac4286065805b982**.
- Approval/Register safety backup branch: `backup/pre-web859-register-approval-2027-01-02`. Before edits, its Register blob SHA **0796208edd9a17d9f93d8364fada8f7203622abe** and latest.json blob SHA **cc2377a4f23d682de835dbfa8fd5865dffeb1865** were verified identical to live Main.
- Approval selector target: **New Update = Web 859 (APPROVED PASS)** and **Pichla Update = Web 858 (previous approved PASS)**. Web 858 remains pinned to immutable commit **bfc02e20166e03ffb7381e172051220e67c30749**, SHA-256 **7c9fa622a505ae978ddb28934706cc473fc06e891c90ec3ec8d5522d387f5916**. Web 857 remains in release history and is no longer the immediate Pichla selector.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, signing, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN files were changed.
- **Feature merge: PASS. Source/mirror equality: PASS. Publisher workflow: SUCCESS. Web 859 SHA-256/feed match: PASS. Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02).**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 858 — My Kharcha: Custom Category Options Reopen on Tap — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **858**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact requested fix: in **My Kharcha → Kharche ka Naam**, after selecting **Custom**, tapping the same category box again reopens the existing 9 category options. Custom-name typing remains unchanged. No search/filter was added; the separate Category Filter and all other category behavior remain unchanged.
- Feature PR **#1299** merged as commit **bfc02e20166e03ffb7381e172051220e67c30749**. Only web-source/index.html and diary-web/index.html were changed for the feature, with the same single-line logic change in each. Main source and mirror were freshly re-fetched and verified byte-identical at Git blob SHA **bf168d5b8bcf54b4c070460b39d45b1459d7cd2d**.
- Published Web 858 SHA-256: **7c9fa622a505ae978ddb28934706cc473fc06e891c90ec3ec8d5522d387f5916**. The immutable Web 858 HTML at commit **bfc02e20166e03ffb7381e172051220e67c30749** was re-fetched and its Git blob SHA matched Main and mirror. Web-only publisher workflow **#1434 / run ID 53258598413** completed **SUCCESS**; live latest.json advertised Web 858 with the matching SHA-256 before approval.
- Approval selectors are now **New Update = Web 858 (APPROVED PASS)** and **Pichla Update = Web 857 (previous approved PASS)**. Web 858 is pinned to immutable commit **bfc02e20166e03ffb7381e172051220e67c30749** and the SHA-256 above. Web 857 remains pinned to immutable commit **b60e5cc986af8929a525eae868e71138374c8b59**, SHA-256 **94bcae7b4c128daafb8129e7023ec93e9b5aff9159bb614f29e6416027b33b6d**. Web 856 remains in release history and is no longer the immediate Pichla selector.
- Approval/Register safety backup branch immediately before these approval edits: **backup/pre-web858-approval-register-2027-01-02**. Its Register blob SHA **6cb25ea307c97631841b5099591e0eefc5fba8ff** and latest.json blob SHA **8839db560004e1b78970a8360d6558fb3728bdf2** were verified identical to Main before editing.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, signing, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN files were changed.
- **Publisher verification: PASS. Source/mirror/immutable-source equality: PASS. SHA-256/feed match: PASS. Approval selector read-back: PASS. Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02).**
- My Diary only; MUAZZIN untouched.

---
# My Diary — Web 856 — My Udhaar Hisab: Wapsi ki Tareekh Label — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **856**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact requested change: in My Udhaar Hisab form, label changed from **“Wapsi ki Tareekh (optional)”** to **“Wapsi ki Tareekh”**. Only the displayed label text changed; the return-date field remains optional and its input/validation/record behavior is unchanged.
- Feature PR **#1294** merged as commit **1d2cd9dcc5071b8a70fa5b83a5eb2043b11f1c08**. Publisher-trigger PR **#1295** merged as commit **a00595382caaedaaac0f0fbf2b60676b62eba940**. Candidate Web 856 HTML SHA-256: **c9f24b2fea2ce1b4a5cc7e57cfbc9b835edd87028f352bb295420ad21d4aa873**.
- Main source and mirror were re-fetched and verified byte-identical at Git blob SHA **9b7673ab67ab7adff200544171a2fcc14238db5e**. The exact old label is absent and the new label is present.
- Approval rotates selectors: **New Update = Web 856 (APPROVED PASS)** and **Pichla Update = Web 855 (previous approved PASS)**. Web 855 remains pinned to immutable commit **424a6ce35acda5f4e88445b0bc6325d88f1d0f52**, SHA-256 **1ccce6afe6490c485d58bb446908ea4dc4777796fa346e413f2e42214d0ba1e1**.
- Register/latest safety backup immediately before this approval edit: **backup/pre-web856-approval-2027-01-02**. Register blob SHA **e8e8759ac979fab337aaa58f2a2024a3855bd533** and latest.json blob SHA **be18b3c339aa597f44b4d61263ffa606cd76cfbb** were verified identical to Main before editing.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, native Android code, signing, PIN, notes, photos, alarms, saved data, or MUAZZIN files were changed.

---

# My Diary — Web 855 — My Udhaar Hisab: Saved Entry Separate Lines; All Text Dark Black and Bold — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **855**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact requested change in **My Udhaar Hisab saved entries**: the entry kind, total amount, Jama Hui Raqam, and Baqi Raqam now appear on separate lines instead of sharing lines. Saved-entry text (entry date, last-edited date, kind, amounts, phone, return date, details, and Jama History heading/rows) is dark black **#000** and bold **900**. Existing Edit button is unchanged.
- Only the saved Udhaar entry renderer and its narrowly scoped saved-entry CSS were changed. Payment calculations, stored payment records, dates/amounts, Edit/Save behavior, form labels, other features, buttons, PIN, Android code, APK, notes, photos, alarms, saved data, and MUAZZIN files were not changed.
- Feature PR **#1289** merged as commit **15338b1caf6f0d32d127918b1e5e4a98ee310fff**. Publisher-trigger PR **#1290** merged as commit **aad29ce32d01d4b192efbfb271756f3327c0500a**. Web-only publisher workflow **#1425 / run ID 53234372704** completed **SUCCESS**; immutable published HTML commit **424a6ce35acda5f4e88445b0bc6325d88f1d0f52**. Published Web 855 SHA-256: **1ccce6afe6490c485d58bb446908ea4dc4777796fa346e413f2e42214d0ba1e1**.
- Main source and mirror were re-fetched and verified byte-identical at Git blob SHA **8bde3bf496cd8be641615a1a3cd76fee284f36b8**. The approval metadata pins Web 855 to immutable commit **424a6ce35acda5f4e88445b0bc6325d88f1d0f52** and the SHA-256 above.
- Approval rotates selectors: **New Update = Web 855 (APPROVED PASS)** and **Pichla Update = Web 854 (previous approved PASS)**. Web 854 remains pinned to immutable commit **2279bf69c1d1aa0a233f82ac4c75d4454c6f435a**, SHA-256 **f8b65c92cfc451e33c437d47d123a3bbbdc2c74a590d3837533bbd5f36c77ca9**. Web 853 remains in release history and is no longer the immediate Pichla selector.
- Register safety backup immediately before this approval edit: **backup/pre-web855-approval-2027-01-02**. Its Register blob SHA **3ca4dce65822b0927aa9f9f666a1fedc882db54f** and `latest.json` blob SHA **88ea4ae7cd409d83ce53fce5f34a376a25007743** were verified identical to Main before editing.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, native Android code, signing, PIN, notes, photos, alarms, saved data, or MUAZZIN files were changed.
- **Web 855 publisher verification: PASS. Source/mirror equality: PASS. Approval PR #1292 merged; live latest.json selector read-back: PASS (New Update = Web 855, Pichla Update = Web 854). Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02).**
- My Diary only; MUAZZIN untouched.
---

# My Diary — Web 854 — My Udhaar Hisab: Save Entry Labels Black and Bold; Jama History Separate Lines — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **854**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact changes in **My Udhaar Hisab** only: the existing Save Entry form labels are dark black and bold; each existing **Jama History** repayment is displayed on its own separate line, retaining its saved date and amount.
- Payment calculations, saved repayment records, dates, amounts, Edit/Save behavior, PIN, other features, Android code, APK, and MUAZZIN files were not changed.
- Feature PR **#1284** merged. The exact source and mirror were verified byte-identical at Git blob SHA **0ef7b694d2d223dfffe780ef5fac1d6831d49b9d**. Published Web **854** SHA-256: **f8b65c92cfc451e33c437d47d123a3bbbdc2c74a590d3837533bbd5f36c77ca9**. Web-only publisher workflow run **53230418669** completed **SUCCESS**; publisher commit **2279bf69**.
- Live latest.json before approval confirmed candidate Web **854**, with the matching published SHA-256, and the existing approved baseline Web **853**. Approval rotates selectors to **New Update = Web 854 (APPROVED PASS)** and **Pichla Update = Web 853 (previous approved PASS)**. Web 854 is pinned to immutable commit **2279bf69c1d1aa0a233f82ac4c75d4454c6f435a** and the SHA-256 above. Web 853 remains pinned to immutable commit **31a35da7ac8715580025ec77077d1a8c8e21ce94**, SHA-256 **52ae023c7eb67fe87896f0a0c0349bf4702624e5540d4463d1fcd7e9f86ce7ef**.
- Register safety backup immediately before approval/Register edits: backup/pre-web854-register-approval-2027-01-02; its Register and latest.json files were created from the live Main baseline.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, native Android code, signing, PIN, notes, photos, alarms, saved data, or MUAZZIN project files were changed.
- **Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02). Web 854: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

# My Diary — Web 853 — Interface Colours 20-Colour Palette Full-Width Match — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02** for Web **853**: **Check For Update: PASS** and **Phone Test: PASS**.
- Exact change: the **Interface Colours** 20-colour swatch grid now spans the full panel width, matching the **Heading BG Colour** palette layout. The existing four-column grid, 34px swatch height, rounded gradient buttons, labels, selected border/shadow, Custom Colour Button, Original Colour reset, theme saving, and all other features remain unchanged.
- Feature PR **#1281** merged as commit **31a35da7ac8715580025ec77077d1a8c8e21ce94**. Exactly two files changed: `web-source/index.html` and `diary-web/index.html`, one inline style line in each. The correction adds full-width spanning to the existing palette grid; no other feature logic was changed.
- Main source and mirror were freshly fetched and verified byte-identical at Git blob SHA **34f1ca278c5f6e67759111c07bd7a0bc456c05ee**. Published Web 853 SHA-256: **52ae023c7eb67fe87896f0a0c0349bf4702624e5540d4463d1fcd7e9f86ce7ef**. Web-only publisher workflow **#1418 / run ID 53185056012** completed **SUCCESS**; its verification step confirmed the published mirror and advertised checksum already matched the source, so no APK rebuild or HTML republish was needed.
- Candidate assignment/approval metadata PR **#1282** merged as **a724e149fa1c6568e405ad48edb6b990604dceba**. Web 851 and Web 852 were not user-approved and are not selected as approved baselines. Web 853 is pinned to immutable commit **31a35da7ac8715580025ec77077d1a8c8e21ce94** and the SHA-256 above.
- Live `latest.json` approval selectors are rotated to **New Update = Web 853 (APPROVED PASS)** and **Pichla Update = Web 850 (previous approved PASS)**. Web 850 remains pinned to immutable commit **82764f22adf794564c6f89d10e18ea0b36090b4b**, SHA-256 **707b4d7c274818b1e9824d9d196fb00f16bf03f86a4dd4643b716ef13690343e**. Web 849 remains in release history and is no longer the immediate Pichla selector.
- Register safety backup branch immediately before this approval/Register edit: `backup/pre-web853-register-approval-2027-01-02`. Its Register blob SHA **bba70b0c390c2e1eba79c62ba4eceda11391ab48** and `latest.json` blob SHA **3b637607721c1d9f0f79736432f3a3169e0a10d2** were verified identical to Main before editing.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, native Android code, signing, PINs, notes, photos, alarms, saved data, or MUAZZIN project files were changed.
- **Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02). Web 853: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

# My Diary — Web 850 — Heading Image Size Copy Does Not Open Gallery — APPROVED PASS — 2027-01-02

- User explicitly confirmed on **2027-01-02**: **Check For Update: PASS** and **Phone Test: PASS** for Web **850**.
- Exact change: inside **Heading BG Colour → 📷 Mobile se Image Lagayein**, tapping **📋 Copy** copies `1400 × 900 Pixels` without opening Gallery. Tapping any other part of the existing popup continues to open Gallery exactly as before.
- The only feature-code change is one added `e.stopPropagation();` inside the existing `headingImageSizeCopy` click handler. The popup's Gallery-opening click handler, popup design, image picker, image processing, other UI/features, saved data, and all other application behavior are unchanged.
- Feature PR **#1275** merged as commit **82764f22adf794564c6f89d10e18ea0b36090b4b**. Compared with the pre-change Main baseline, exactly two files changed — `web-source/index.html` and `diary-web/index.html` — with **1 addition and 0 deletions in each file**. Both live files were freshly verified byte-identical at Git blob SHA **a85329a1b1913f565b25a5bfebc2a21afc58f82a**.
- Web-only publisher workflow **#1411 / run ID 53180715079** completed **SUCCESS**. Published Web 850 SHA-256: **707b4d7c274818b1e9824d9d196fb00f16bf03f86a4dd4643b716ef13690343e**. Live `latest.json` confirms candidate Web 850 and matching SHA-256.
- Approval rotates selectors to **New Update = Web 850 (APPROVED PASS)** and **Pichla Update = Web 849 (previous approved PASS)**. Web 850 is pinned to immutable commit **82764f22adf794564c6f89d10e18ea0b36090b4b** and its SHA-256 above. Web 849 remains pinned to immutable commit **aed285b00fbfcb49686465e3edcd5994033ccda4** and SHA-256 **8c151e4bf8ce87bb2a4735ea01864c5d7e0da97eec6ef2d59f94ff61fd54d6b3**. Web 847 remains in release history, not the immediate Pichla selector.
- Approval safety backup branch: `backup/pre-web850-approval-2027-01-02`. Register blob SHA **78206aebb696d859347953ec171c223e0d7e66fe** and latest.json blob SHA **0baf0d36ae84316c174260949ae5dc62215d37a8** were verified identical between Main and the backup branch before this approval edit.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, native Android code, signing, PINs, notes, photos, alarms, saved data, or MUAZZIN project files were changed.
- **Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02). Web 850: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.


# My Diary — Web 849 — My Kharcha Category Dropdown Reopens After Selection — APPROVED PASS — 2027-01-01

- User explicitly confirmed on **2027-01-01**: **Check For Update: PASS** and **Phone Test: PASS** for Web **849**.
- Exact change: after selecting any preset in **My Kharcha → Kharche ka Naam**, tapping the same field again reopens all **9** options so the user can change category. Typing does not filter the options; **Custom** still allows a custom name. The separate saved-entry **Category Filter** remains unchanged.
- Feature PR **#1272** merged as commit **aed285b00fbfcb49686465e3edcd5994033ccda4**. The feature change was limited to web-source/index.html and diary-web/index.html; both live files were verified byte-identical at Git blob SHA **00b3c6c0e4b4943b6c2bf3b1173a4fe6a5374abf**.
- Web 849 publisher workflow **#53127347135** completed **SUCCESS**. Published SHA-256: **8c151e4bf8ce87bb2a4735ea01864c5d7e0da97eec6ef2d59f94ff61fd54d6b3**. Live latest.json candidate checksum matched the published checksum.
- Approval rotates the selectors to **New Update = Web 849 (APPROVED PASS)** and **Pichla Update = Web 847 (previous approved PASS)**. Web 849 is pinned to immutable commit aed285b00fbfcb49686465e3edcd5994033ccda4 and the SHA-256 above. Web 847 remains pinned to its existing approved URL and SHA-256; Web 846 remains in release history, not the immediate Pichla selector.
- Register safety backup branch immediately before this approval update: backup/pre-web849-register-approval-2027-01-01. Its Register blob SHA **fe152b7e4dfa0fd530d1e9bbe869781a569514c0** and latest.json blob SHA **ea5749a5e001d6fc37ad43cf2bac66156f5fb9b1** were verified identical to Main before editing.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, native Android code, saved data, PINs, notes, photos, alarms, or MUAZZIN project files were changed.
- **Check For Update: PASS (user-confirmed 2027-01-01). Phone Test: PASS (user-confirmed 2027-01-01). Web 849: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 847 — My Kharcha PDF Report One-Line Table Values — APPROVED PASS — 2027-01-01

- User explicitly confirmed on **2027-01-01**: **Check For Update: PASS** and **Phone Test: PASS** for Web **847**.
- Exact CSS-only change in the My Kharcha report popup: complete table values (dates, amounts, category names and details) stay on one line rather than breaking words or digits. The preview table can scroll horizontally on narrow screens; printed PDF uses A4 landscape.
- No report rows, values, calculations, data storage, category logic, copy-report text, or other screens were changed.
- Web 847 candidate PR **#1268** merged successfully as **88c55b599c82145cf0ef3c16c2002f1ee73acb3e**.
- Source and mirror `web-source/index.html` and `diary-web/index.html` were freshly verified byte-identical, both Git blob SHA **3e66206cbe0351696739a4830d14b8843add9a28**. Live `latest.json` Web 847 checksum: **dc079492cea01c503e8542c89ba8e024ac58ec758c5fabff86a935c028c3433b**.
- Live approved selectors after this approval: **New Update = Web 847 (APPROVED PASS)**; **Pichla Update = Web 846 (previous approved PASS)**. Web 845 remains withdrawn/skipped.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build or native Android changes.
- Safety backup immediately before this approval update: `backup/pre-web847-approval-register-2027-01-01`.
- **Check For Update: PASS (user-confirmed 2027-01-01). Phone Test: PASS (user-confirmed 2027-01-01). Web 847: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---


# My Diary — Web 846 — My Kharcha Custom Category Suggestions — APPROVED PASS — 2027-01-01

- User explicitly confirmed on **2027-01-01**: **Check For Update: PASS** and **Phone Test: PASS** for Web **846**.
- Exact change: after selecting **Custom** in My Kharcha Category, the Category input no longer shows the eight preset suggestions while the user types a custom name. The eight preset categories remain available for normal selection; the original datalist and placeholder are restored on form reset. The separate Category Filter is unchanged.
- Feature PR **#1264** merged as **4d2c114e80df520dcf7bce8f149509cdb4d03f08**. The feature diff changed exactly one file, one line added and one line deleted. Safety backup before feature edit: `backup/pre-kharcha-custom-no-suggestions-2027-01-01`.
- Metadata-only Web 846 assignment PR **#1265** merged as **193629286222356867669c6cd96ef9200e808b26**; this avoided reusing withdrawn Web 845 and did not alter source content.
- Source and mirror `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA **ae066098b28636fc3849a8bd30c17e92359aae63**. Independently calculated UTF-8 SHA-256 **8494139f9b45c56d07464509125107bbf7b0888c44c9bd3b35b415a6dd9b3837** matches the published Web 846 checksum in `latest.json`.
- Live approved selectors after this approval: **New Update = Web 846 (APPROVED PASS)**; **Pichla Update = Web 844 (previous approved PASS)**. Web 845 remains withdrawn and is skipped; Web 843 remains in history but is no longer the immediately previous approved baseline.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, native Android code, saved data, PINs, notes, photos, alarms, or MUAZZIN files were changed.
- Register safety backup immediately before this approval update: `backup/pre-web846-approval-register-2027-01-01`.
- **Check For Update: PASS (user-confirmed 2027-01-01). Phone Test: PASS (user-confirmed 2027-01-01). Web 846: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 846 — My Kharcha Custom Category Suggestions — CANDIDATE / PHONE TEST PENDING — 2027-01-01

- User requested that after selecting **Custom** in My Kharcha Category, the user can type a custom category name without the eight preset category suggestions appearing. The fix removes the datalist connection from the Category input only after Custom is selected. The original datalist and original placeholder are restored on form reset, so the next entry retains the eight normal suggestions.
- The eight preset categories, their separate Category Filter options, category values, saved records, Edit/Save behavior, and all other My Kharcha logic remain unchanged. The only feature-source change is one line in `web-source/index.html`; PR **#1264** merged as **4d2c114e80df520dcf7bce8f149509cdb4d03f08**. Diff verification: exactly one file changed, one line added and one line deleted.
- Safety backup before feature edit: `backup/pre-kharcha-custom-no-suggestions-2027-01-01`. Source and published mirror were re-fetched after publishing and verified byte-identical at Git blob SHA **ae066098b28636fc3849a8bd30c17e92359aae63**. Independently calculated UTF-8 SHA-256 **8494139f9b45c56d07464509125107bbf7b0888c44c9bd3b35b415a6dd9b3837** matches live `latest.json.webSha256`.
- The web publisher initially assigned the withdrawn Web 845 number when processing the new source. To avoid reusing the withdrawn number, metadata-only PR **#1265** was merged as **193629286222356867669c6cd96ef9200e808b26**, setting the candidate to **Web 846** without changing the source, mirror, or checksum. Live `latest.json` read-back: **webVersion=846; approvedWebVersion=844; previousApprovedWebVersion=843**. Therefore **New Update = Web 846 candidate (pending phone test)**; the latest approved baseline remains **Web 844** and the prior approved baseline remains **Web 843**. Web 845 remains withdrawn/not selected.
- **Check For Update and Phone Test for Web 846 are NOT yet user-confirmed.** Do not mark Web 846 approved PASS until the user applies it and confirms both tests.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, native Android code, saved data, PINs, notes, photos, alarms, or MUAZZIN files were changed.
- Register safety backup immediately before this update: `backup/pre-web846-kharcha-custom-register-2027-01-01`; backup Register blob SHA was verified identical to Main before editing.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 845 — WITHDRAWN — Restore Web 844 / Web 843 Selectors — 2027-01-01

- User requested removal of the untested Web 845 candidate so the app returns to the exact approved selector pair that existed before it: **New Update = Web 844** and **Pichla Update = Web 843**.
- Web 845 was an unapproved candidate only. It had no user-confirmed Check For Update PASS or Phone Test PASS and is not promoted or retained as a selectable release.
- Restored the live Web bundle to the exact approved Web 844 HTML from immutable commit `de32c5a19ad9722543f4ea16efd7f3024ff7f238`. Published SHA-256 remains `728bc758c3504c7ed087cc87916c57640c7b79ceac7b977b7a0acf639cb00206`. Both `web-source/index.html` and `diary-web/index.html` are restored to the Web 844 bytes.
- Restored `latest.json` candidate selector to Web 844, with the main source URL and Web 844 SHA-256. Approved selector remains Web 844; previous-approved selector remains Web 843 with its existing immutable URL and SHA-256. No approval rotation was performed.
- Safety backup branch created before edits from live Main: `backup/pre-withdraw-web845-2027-01-01`. The backup Register and `latest.json` blobs were verified identical to Main before edits. Feature changes are limited to the Web source, published mirror, update metadata, and this Register record.
- No APK build, native Android code, saved user data, PINs, notes, photos, alarms, or MUAZZIN project files were changed. Web 845 remains only in Git history for audit and is no longer the live app bundle or update-feed candidate.
- User explicitly confirmed on **2027-01-01** after the rollback: **Check For Update: PASS** and **Phone Test: PASS**. The phone shows the restored approved pair: **New Update = Web 844** and **Pichla Update = Web 843**.
- **Rollback verification: Check For Update PASS (user-confirmed 2027-01-01). Phone Test PASS (user-confirmed 2027-01-01). Web 845 remains WITHDRAWN and is not selectable.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 844 — My Kharcha Summary Fields on Separate Lines — APPROVED PASS — 2027-01-01

- Exact requested scope: in the saved My Kharcha entry summary immediately above **Kharcha History**, display **Asal Raqam**, **Total Kharcha**, **Baqi**, **Category**, **Tafseel** (when present), and **Asal Tareekh** (when present) on separate lines. Existing values, calculations, Edit/Save behavior, field order, and the complete Kharcha History rendering remain unchanged.
- User explicitly confirmed on **2027-01-01**: **Check For Update: PASS** and **Phone Test: PASS** for Web **844**.
- Pre-change safety backup branch: `backup/before-web844-kharcha-summary-separate-lines-2027-01-01`. Feature PR **#1254** merged as commit `de32c5a19ad9722543f4ea16efd7f3024ff7f238`. The exact feature diff changed only `web-source/index.html` (one line replacement); the Kharcha History markup in that same line and all other application code were left unchanged.
- Candidate publisher workflow **#1393 / run ID 53103462329** completed **SUCCESS**. Published Web **844** SHA-256: `728bc758c3504c7ed087cc87916c57640c7b79ceac7b977b7a0acf639cb00206`.
- Approval PR **#1255** merged as `55dd4045b742c0207b475ef38d13a882fcaa9db8`. Live Main `latest.json` read-back confirms **webVersion=844; approvedWebVersion=844; previousApprovedWebVersion=843**. Therefore **New Update = Web 844 approved PASS** and **Pichla Update = Web 843 previous approved PASS**. Web 844 is pinned to immutable source commit `de32c5a19ad9722543f4ea16efd7f3024ff7f238` and the SHA-256 above; Web 843 remains pinned to commit `e4019e580c7a3da7f246dcaf8ba94924f16921e2`, SHA-256 `f7941b413ae5737bb97c0f99b79f8774cbb0f32f88f834ab9f0800200d60074c`.
- Approval-triggered publisher workflow **#1394 / run ID 53104212995** ended **FAILURE** because its verification script found the published mirror and advertised checksum already matched the source and there was nothing to commit. This was a no-op publisher failure, not an HTML publish failure. A metadata-only follow-up PR **#1256** merged as `0003a32bb07ee17338103221f6b4bfbb3c77d87f`; the resulting live Main `latest.json` was re-read and confirms the approved selectors above. Live `web-source/index.html` and `diary-web/index.html` were re-fetched and verified byte-identical at Git blob SHA `a6ebd92442c83cc5689feebe438bb5bae638b5d1`. The advertised Web 844 checksum matches the candidate publisher's published SHA-256.
- Register safety backup immediately before this Register edit: `backup/pre-web844-register-pass-2027-01-01`; its Register blob SHA `49d039c7df26c73011267692f7911f7f172ea5ea` was verified identical to Main before editing.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK rebuild, native Android, PIN, notes, photos, alarms, saved data, or MUAZZIN changes were made.
- **Feature PR: PASS. Candidate publisher workflow #1393: SUCCESS. Source/mirror byte parity: PASS. Published Web 844 SHA-256/read-back: PASS. Approval selector read-back: PASS. Check For Update: PASS (user-confirmed 2027-01-01). Phone Test: PASS (user-confirmed 2027-01-01). Web 844: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 843 — My Kharcha: Add Custom Category in Same Box — APPROVED PASS — 2027-01-01

- User requested a **Custom** option in the existing My Kharcha Category field. Selecting Custom clears the suggestion in that same input so the user can type their own category there; no separate input box opens. The existing eight category suggestions and category filter options remain unchanged. Roman, English, and Hindi labels/placeholders were added. No native Android, APK, saved data, PIN, alarms, notes, photos, or MUAZZIN changes were made.
- Pre-edit safety backup branch: `backup/before-web843-kharcha-custom-category-2027-01-01`. Feature PR **#1252** merged as commit `e4019e580c7a3da7f246dcaf8ba94924f16921e2`. PR diff confirms only `web-source/index.html` was modified (4 additions, 4 deletions).
- Normal web-only publisher workflow **#1391 / run ID 53101699871** completed **SUCCESS** and published Web **843**. Published SHA-256: `f7941b413ae5737bb97c0f99b79f8774cbb0f32f88f834ab9f0800200d60074c`. Publisher commit: `d90d3880`. Main `web-source/index.html`, `diary-web/index.html`, and immutable Web 843 source at commit `e4019e580c7a3da7f246dcaf8ba94924f16921e2` were re-fetched and verified identical at Git blob SHA `52df1695a8aaf0ef35acbb02e8947a0e02dfb2ac`.
- User explicitly confirmed on **2027-01-01**: **Check For Update: PASS** and **Phone Test: PASS** for Web **843**.
- Approval PR **#1253** merged as commit `f69563895466787dc357953b5aa2a70a1df74749`. Approval publisher workflow **#1392 / run ID 53102408564** completed **SUCCESS**.
- Live Main `latest.json` read-back confirms **webVersion=843; approvedWebVersion=843; previousApprovedWebVersion=842**. Therefore **New Update = Web 843 approved PASS** and **Pichla Update = Web 842 previous approved PASS**. Web 843 is pinned to immutable source commit `e4019e580c7a3da7f246dcaf8ba94924f16921e2` and SHA-256 above. Web 842 remains pinned to immutable commit `603fbd02933eaeee37be4294c194e9179816231e`, SHA-256 `7f8a3e836d4967edd5ef9643742b8787e57ea7542accffa1838c1d58f514bab6`.
- Register safety backup branch immediately before this Register edit: `backup/pre-web843-register-pass-2027-01-01`. Its Register blob SHA `656f304510f238e5eef270587cb5b78dfa65bf05` and `latest.json` blob SHA `3e3bffe3dcc0bcfae664e71346801ec2fdcc9d65` were verified identical to Main before editing.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, PIN, notes, photos, alarms, saved-data, or MUAZZIN changes were made.
- **Feature PR: PASS. Candidate publisher workflow: SUCCESS. Approval PR: MERGED. Approval publisher workflow: SUCCESS. Source/mirror/immutable-source byte parity: PASS. SHA-256/read-back: PASS. Check For Update: PASS (user-confirmed 2027-01-01). Phone Test: PASS (user-confirmed 2027-01-01). Web 843: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

# My Diary — Web 842 — My Kharcha: Move Naam Field Above Tareekh — APPROVED PASS — 2027-01-01

- Exact scope: move the existing **My Kharcha** `Naam` field to the first position in the form, above `Tareekh`. The field remains hidden in New Entry as before and remains available in Edit Entry as before. Existing name fill/save behavior and all other form fields remain unchanged.
- User explicitly confirmed on **2027-01-01**: **Check for Update: PASS** and **Phone Test: PASS** for Web **842**.
- Safety backup before Register approval update: `backup/pre-web842-register-pass-2027-01-01`. Safety backup before code work: `backup/before-web842-kharcha-name-top-2027-01-01`.
- Feature PR **#1251** merged as `603fbd02933eaeee37be4294c194e9179816231e`. The PR changed only the My Kharcha form field creation order in `web-source/index.html` (2 additions, 2 deletions); no other feature or source file was changed by the feature PR.
- Live Main `web-source/index.html` and `diary-web/index.html` were re-fetched and verified byte-identical at Git blob SHA **68dbf5001112bb53914f91ac50b5666259ebcbcb**. Published Web 842 SHA-256: **7f8a3e836d4967edd5ef9643742b8787e57ea7542accffa1838c1d58f514bab6**. Immutable source URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/603fbd02933eaeee37be4294c194e9179816231e/web-source/index.html.
- Before approval, live `latest.json` showed **webVersion=842**, **approvedWebVersion=841**. After approval, selectors are **New Update = Web 842 approved PASS** and **Pichla Update = Web 841 previous approved PASS**. Web 842 is pinned to the immutable source URL and SHA-256 above; previous-approved Web 841 remains pinned to commit `6ff909e53bfe68e2e2f9cbcd4e38fab46927533f`, SHA-256 `3d6d0f5210c00f24e6d0cf35e9b9f3b895d690f352423075be7062794789811a`.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN project changes.
- **Feature PR #1251 merged: PASS. Source/mirror byte parity: PASS. Web 842 SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2027-01-01). Phone Test: PASS (user-confirmed 2027-01-01). Web 842: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 841 — My Kharcha: Edit Button Scope Fix and Entry Name/Date Editing — APPROVED PASS — 2027-01-01

- Exact scope: continue the Web 840 My Kharcha dated-expense-history behavior. In Edit Entry, the user can edit the entry name and original date while preserving the original amount and all existing dated expense-history items. A new expense entered during Edit continues to append as a separate history item dated today. New Save Entry behavior remains unchanged.
- User explicitly confirmed on **2027-01-01**: **Check for Update: PASS** and **Phone Test: PASS** for Web **841**.
- The Edit Button failure was traced to the click handler referencing `kharchaName` outside the function scope where it was declared. The handler now finds the existing form field using `form.querySelector('[name="kharchaName"]')`. This is a one-line targeted correction; no other feature was intentionally changed.
- Safety backup before the Edit Button correction: `backup/before-web841-edit-button-fix-2027-01-01`. Fix PR **#1250** merged as `6ff909e53bfe68e2e2f9cbcd4e38fab46927533f` (feature commit `ad1155b9cdfd1f06492f08de184ec963226f1da8`). The fix changed only the Edit handler line in `web-source/index.html`.
- Live Main `web-source/index.html` and `diary-web/index.html` were re-fetched and verified byte-identical at Git blob SHA **0d21b55345a915f26a966815bd0c9fb1b4190bc2**. Published Web 841 SHA-256: **3d6d0f5210c00f24e6d0cf35e9b9f3b895d690f352423075be7062794789811a**. Immutable source URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/6ff909e53bfe68e2e2f9cbcd4e38fab46927533f/web-source/index.html.
- Before approval, live `latest.json` showed **webVersion=841**, **approvedWebVersion=840**, **previousApprovedWebVersion=837**. After approval, selectors are **New Update = Web 841 approved PASS** and **Pichla Update = Web 840 previous approved PASS**. Web 841 is pinned to the immutable source URL and SHA-256 above; previous-approved Web 840 remains pinned to commit `d70c1b59579ee830c5dafed5dce9e893a5aa91f3`, SHA-256 `21fda745a7daeb01ed4deec80ec95858030f4ac8bbcfe71beb69a3efa870e458`.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN project changes were made.
- **Edit Button scope correction: PASS. PR #1250 merged: PASS. Source/mirror byte parity: PASS. Web 841 SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2027-01-01). Phone Test: PASS (user-confirmed 2027-01-01). Web 841: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 840 — My Kharcha: Dated Expense History Within One Entry — APPROVED PASS — 2026-12-31

- Exact scope: update only **My Kharcha** so repeated edits add separately dated expense-history items inside the same original entry. The original entry date and original amount remain preserved; each edit appends only the newly entered expense with its date. Total Kharcha and Baqi are calculated from the complete history. No separate main record is created for each edit. Existing legacy entries remain compatible.
- User explicitly confirmed on **2026-12-31**: **Check for Update: PASS** and **Phone Test: PASS** for Web **840**.
- Safety backup before Register approval update: `backup/pre-web840-register-pass-2026-12-31`, created from Main before the Register edit.
- Feature PR **#1246** merged as `7ef0f0c33f594e313053a3d2e93e9649b03b7c07`. The feature change was limited to the synchronized web bundle files `web-source/index.html` and `diary-web/index.html`; no APK, native Android code, My Udhaar Hisaab, or MUAZZIN project changes were made.
- Live Main source and mirror were re-fetched and verified byte-identical at Git blob SHA **c8587fa451b2b7442eb09c6bb3f2c0155c0fb211**. Published Web 840 SHA-256: **21fda745a7daeb01ed4deec80ec95858030f4ac8bbcfe71beb69a3efa870e458**. Immutable source commit: `d70c1b59579ee830c5dafed5dce9e893a5aa91f3`; URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/d70c1b59579ee830c5dafed5dce9e893a5aa91f3/web-source/index.html.
- Before approval, live `latest.json` showed **webVersion=840**, **approvedWebVersion=837**, **previousApprovedWebVersion=834**. After approval, selectors are **New Update = Web 840 approved PASS** and **Pichla Update = Web 837 previous approved PASS**. Web 840 is pinned to the immutable source URL and SHA-256 above; previous-approved Web 837 remains pinned to commit `46b76cd000092dbad64c70a27a9bf1299c3b239a`, SHA-256 `c4861cd9389d0a9bd0f8f09f758a685100fd128c25cce6b96e827e8aa822f3f5`.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, PIN, notes, photos, alarms, saved-data, or MUAZZIN changes.
- **Feature PR #1246 merged: PASS. Source/mirror byte parity: PASS. Published Web 840 checksum/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Web 840: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 837 — My Udhaar Hisaab: Isolate Existing Jama History Snapshot During Edit — APPROVED PASS — 2026-12-31

- Exact scope: fix only **My Udhaar Hisaab** Edit Entry. When the user opens Edit, the app now captures an independent copy of the existing payment history, including each payment's amount and date, and uses that snapshot as the edit baseline. A new payment typed into **Aaj Nayi Jama Raqam (₹)** is appended to the captured history as a separate payment dated today. This prevents the Edit form from depending on the mutable record object displayed in the live list. No other feature or behavior is intentionally changed.
- User's phone-test result (2026-12-31): **Original Borrowing Date 31-12-2026; Edit date 31-12-2026; Total Compensation Amount ₹2000.00; Amount ₹500.00; Rest ₹1500.00.** Jama History displayed the separate items **25-12-2026 ₹200.00** and **31-12-2026 ₹300.00**; Kul Jama is **₹500.00** and Rest is **₹1500.00**. The old ₹200 payment did not change to ₹500.
- Safety backup before code work: `backup/before-web837-udhaar-payment-snapshot-2026-12-31`. Feature PR **#1242** merged as **46b76cd000092dbad64c70a27a9bf1299c3b239a**. The final PR diff changed only the Udhaar Edit handler in `web-source/index.html` (**1 addition, 1 deletion**); other edit handlers were checked unchanged.
- Publisher workflow **#1377 / run ID 52975535693** completed **SUCCESS**. Publisher synchronized `diary-web/index.html`; live source and mirror were re-fetched and verified byte-identical at Git blob SHA **5b4a4e03d7be5fca6e2102ce4a00bc58a0b6fbd8**.
- Live `latest.json` after approval publisher workflow **#1378 / run ID 52977135710** completed **SUCCESS**: **webVersion=837; approvedWebVersion=837; previousApprovedWebVersion=834**. Therefore **New Update = Web 837 approved PASS** and **Pichla Update = Web 834 previous approved PASS**. Approved Web 837 is pinned to immutable source commit **46b76cd000092dbad64c70a27a9bf1299c3b239a**, SHA-256 **c4861cd9389d0a9bd0f8f09f758a685100fd128c25cce6b96e827e8aa822f3f5**.
- Approval safety backup branch: `backup/pre-web837-approval-2026-12-31` (created from Main commit `a1a642441df5246b40d82d26698a86063d651b90`). Register-update safety backup branch immediately before this PASS entry: `backup/pre-web837-register-pass-2026-12-31` (created from Main commit `dec8c7d16108afdd7319a8f065ed70cff535a3bd`). Previous pending Register backup remains `backup/pre-web837-register-update-2026-12-31`.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android code, PIN, notes, photos, alarms, saved user data, or MUAZZIN project changes.
- **Targeted edit-handler change: PASS. Feature PR #1242 merged: PASS. Candidate publisher workflow #1377 / run ID 52975535693: SUCCESS. Approval PR #1243 merged as `763024cab7cc441da5bedcf3c149943964a1f911`: PASS. Approval publisher workflow #1378 / run ID 52977135710: SUCCESS. Source/mirror/immutable-source byte parity: PASS (Git blob SHA `5b4a4e03d7be5fca6e2102ce4a00bc58a0b6fbd8`). Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Web 837: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 836 — My Udhaar Hisaab: Each Edit Payment Gets Its Own Jama History Entry — FAILED USER TEST — 2026-12-31

- Exact scope: correct only **My Udhaar Hisaab** payment entry behavior. New Entry continues to save any initial Jama amount as a separate payment dated on the entry date. In Edit Entry, the Jama field is now a blank **Aaj Nayi Jama Raqam (₹)** field (translated in Roman Hindi, Hindi, and English), rather than showing the cumulative paid total. Each amount entered during an Edit is appended as a separate payment with today's date; earlier payment records and their dates are preserved unchanged. Editing other fields with the new-payment field left blank does not create a payment.
- Validation: previous payment total + the newly entered payment must not exceed the Udhaar total. The saved card continues to calculate total Jama and Baaki from the complete payment history. The original New Entry field label is restored after Edit Save or Cancel.
- Safety backup before code work: `backup/before-web836-udhaar-payment-each-edit-2026-12-31`. Feature PR **#1241** merged as **e2af9f7905f83e927e92719b33eefca1ec8e7d5e**. The PR changed only `web-source/index.html` (**7 additions, 7 deletions**); no other source file was changed by the feature PR.
- Publisher workflow **#1376 / run ID 52971703586** completed **SUCCESS**. Publisher synchronized `diary-web/index.html`; live source and mirror were re-fetched and verified byte-identical at Git blob SHA **b16f11866f527f0fe0f0652f403f237e4ce188c4**.
- Live `latest.json`: **webVersion=836**, candidate SHA-256 **f0426e3f8928206bbf8af8dd3f2765b9e336a8227ccff428dfde526b949e9281**, **approvedWebVersion=834**, **previousApprovedWebVersion=833**. Therefore **New Update = Web 836 candidate**, **Pichla Update = Web 834 approved PASS**. Web 836 is NOT approved PASS until user confirms Check for Update and Phone Test.
- Immediately-before-Register-update backup branch: `backup/pre-web836-register-update-2026-12-31`. Register blob SHA **1ffbfe1bbe4a736fb15157a8c134bdfba0219ef8** and `latest.json` blob SHA **708cd2dea1a669cd7167d8b7b78e1bcd9b5be88b** were fetched before this Register update.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android code, PIN, notes, photos, alarms, saved user data, or MUAZZIN project changes.
- **Targeted source logic review: PASS. PR #1241 merged: PASS. Publisher workflow #1376: SUCCESS. Source/mirror byte parity: PASS. Web 836 candidate published/read-back: PASS. Check for Update: PENDING USER TEST. Phone Test: PENDING USER TEST. Web 836 is NOT approved PASS.**
- **User test result (2026-12-31): FAIL.** User reported that the pre-existing Jama History item `26-12-2026 ₹200.00` became `26-12-2026 ₹500.00` after entering a new payment of ₹300 on 31-12-2026, while another `31-12-2026 ₹300.00` item was also shown. Expected history: 26-12-2026 ₹200.00 and 31-12-2026 ₹300.00 (Kul Jama ₹500; Baaki ₹1500). Web 836 must not be treated as approved or reintroduced as a PASS baseline.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 835 — My Udhaar Hisaab New Entry and Edit Entry Date Clarity — PENDING USER TEST — 2026-12-31

- Exact scope: improve only **My Udhaar Hisaab** New Entry and Edit Entry date handling/display. New Entry date label is now **Udhaar ki Asal Tareekh** (translated in Roman Hindi, Hindi, and English). Saved entry cards display this original transaction date.
- On Edit Entry, the original transaction date is shown read-only and is preserved. A separate **Edit ki Tareekh** field is shown with today's date; the value is saved as `lastEditedDate` only when the edit is saved. Saved cards display the last edit date separately. Existing older entries remain compatible: they show their original date and show an edit date only after the next successful edit.
- Existing total amount, paid amount, remaining balance, and Jama History/payment-array calculation are unchanged. No payment is added just by opening Edit; the existing payment difference logic remains as before.
- Safety backup before code work: `backup/before-web835-udhaar-entry-edit-dates-2026-12-31`. Feature PR **#1240** merged as **a90248cfa906addd9f1954c5f5ce8c666b5b74f1**. Only `web-source/index.html` was changed by the feature PR (**9 additions, 8 deletions**); publisher-synchronized `diary-web/index.html` was verified byte-identical.
- Web **835** candidate SHA-256: `9ab344aaf8c226299e59fdb5c247c1f31a1012042e95d64bde09474a89b54cfe`. Source/mirror Git blob SHA: `723d0cd8708211101f02f6ae9c0c43f669b12877` (verified identical); immutable source URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/a90248cfa906addd9f1954c5f5ce8c666b5b74f1/web-source/index.html.
- Live `latest.json` verified: **webVersion=835**, **approvedWebVersion=834**, **previousApprovedWebVersion=833**. Thus **New Update = 835 candidate**, **Pichla Update = 834 approved PASS**. Web 835 is not approved PASS until user confirms Check for Update and Phone Test.
- Immediately-before-Register-update backup branch: `backup/pre-web835-register-update-2026-12-31`. Register blob SHA `b5f084e9ecc682a8f642098926d7c98a22372750` and `latest.json` blob SHA `87b9758cd7764ad4bc6a1dbe87f7258b7254827f` were verified identical to Main before this Register edit.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android code, PIN, notes, photos, alarms, saved user data, or MUAZZIN project changes.
- **Targeted source checks: PASS. PR #1240 merged: PASS. Source/mirror byte parity: PASS. Independently calculated SHA-256/feed match: PASS. Check for Update: PENDING USER TEST. Phone Test: PENDING USER TEST. Web 835 is NOT approved PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Gallery Tap Indicator and Image Size Popup Spacing — Web Update 834 — APPROVED PASS — 2026-12-31

- User confirmed on **2026-12-31** for Web **834**: **Check for Update: PASS** and **Phone Test: PASS**.
- Exact requested scope: keep the existing **“Gallery kholne Tap Karein”** text and existing tap-to-open-Gallery behavior unchanged; add a centered **👆** tap indicator immediately below it; move **“Image ka perfect size”** slightly lower; reduce **“1400 × 900 Pixels”** from **16px to 14px** and move it slightly lower. Existing Copy button text/design and Copy handler remain unchanged.
- Only the existing popup text layout in `web-source/index.html` changed: **3 additions and 2 deletions** in the targeted code block. The publisher-generated `diary-web/index.html` mirror was synchronized. Existing Gallery tap handler and Copy handler were verified unchanged. No other app feature or code region was intentionally changed.
- Pre-code safety backup branch: `backup/before-web834-gallery-hint-indicator-2026-12-31`. Feature PR **#1238** merged as `936dd89131017b0ce930df07c4a345912c8edc16`. Publisher workflow **#1373 / run ID 52956522961** completed **SUCCESS**; all publish job steps completed successfully.
- Published Web **834** SHA-256: `d234fe599df553a109565be1fe0a212563543362b41c1fcd63d1df23b54e758b`. Publisher commit: `30e60684826e5804d6c57b8ddb812ed5eae97410`; immutable source URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/30e60684826e5804d6c57b8ddb812ed5eae97410/web-source/index.html. Main source and mirror were re-fetched and verified byte-identical at Git blob SHA `9553d35b9d8b3f2dc255bca8bb57ae49bc4a42a1`.
- Live `latest.json` before approval confirmed **webVersion=834**, candidate SHA-256 above, **approvedWebVersion=833**, and **previousApprovedWebVersion=832**. After this approval, selectors are **New Update = 834** and **Pichla Update = 833**. Approved Web 834 is pinned to the immutable source URL and SHA-256 above. Previous-approved Web 833 remains pinned to commit `adf29c3b194a1d810db62f89549aa3a52748875f`, SHA-256 `c50d43ff3f2b10c4e28a2ad19c52313d7af2a85671ef099a8a0347582afc097a`.
- Register safety backup branch immediately before this approval/Register update: `backup/pre-web834-register-update-2026-12-31`; its Register blob SHA `39e86f240ea389d7bdc6db167c0bf8ee4d20c23d` and `latest.json` blob SHA `e8051e98e8331d846c177d3a86ef4b47a0a71b53` were verified identical to Main before the Register edit.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, PIN, notes, photos, alarms, saved-data, or MUAZZIN project changes were made.
- **Code scope/diff: PASS. Publisher workflow #1373: SUCCESS. Source/mirror byte parity: PASS. Published candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Web 834 approved PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Web 832 — Heading Image Size Popup Text Layout — APPROVED PASS — 2026-12-31

- Exact requested scope: in the existing “📷 Mobile se Image Lagayein” size popup, move “Image ka perfect size” slightly lower while keeping it on one line; reduce “1400 × 900 Pixels” from 22px to 16px and keep it on one line; place the size text close above the existing Copy button. Preserve the popup/card overall dimensions, Copy button dimensions and behavior, close-to-image-picker flow, and all unrelated features.
- Final popup styles: heading margin `11px 0 5px`; size text margin `0 0 4px`, font size **16px**, `white-space:nowrap`; card bottom padding **27px** to compensate for the smaller text and retain the original overall card height. Copy button style and all event handlers remain unchanged.
- Safety backup branch created before the first edit: `backup/before-web831-heading-image-size-popup-2026-12-31`.
- Initial text layout PR **#1233** merged as **81eef193e7dfadc8ed6efb5e6c7d940d3d2a204f**. Popup-height compensation PR **#1234** merged as **4effa2febd9310376572306053cf97f9df72d957**. Changes limited to existing popup inline styles in `web-source/index.html`; no APK build, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN project changed.
- Publisher workflow **#1369 / run ID 52951645149** completed **SUCCESS**; all publish job steps passed. Live `latest.json`: **webVersion=832; approvedWebVersion=830; previousApprovedWebVersion=825**. Web832 is a candidate only and is NOT approved PASS yet.
- Post-publish source/mirror read-back: `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA **54280ab45f88792e94622d82bee9df139b2e21fa**. Live `latest.json` advertises Web832 SHA-256 **ec0ea270cda0c174133e42f5a6af26aa3527acdaf5f1671a65fa26e9db10d3bd**. APK remains **1.0.243 / versionCode 242**, bundled Web **817**.
- User explicitly confirmed on **2026-12-31** for Web **832**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 832 approval: **APPROVED PASS**. `latest.json` selector is promoted to **approvedWebVersion=832**, and previous approved Web becomes **830**. Approved Web 832 is pinned to source commit `4effa2febd9310376572306053cf97f9df72d957`, SHA-256 `ec0ea270cda0c174133e42f5a6af26aa3527acdaf5f1671a65fa26e9db10d3bd`.
- **Code scope/read-back: PASS. Publisher workflow #1369: SUCCESS. Source/mirror parity: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Web 832 approved PASS.**

---

# My Diary — Web 830 — Heading Image Moves Live; Band Karein Restores Saved Position — PASS — 2026-12-31

- User clarified that the Heading image **must visibly move on the actual Heading while editing**, just like Clock, Me Button, and My Diary title positions move live. The requirement is not to freeze the image on the Heading.
- Web 830: while Heading BG Colour is open, Zoom −, Zoom +, Beech Mein, and finger-drag update the image live on the Heading and editor preview. These adjustments do not write saved position settings. Pressing **Band Karein** or toggling Heading BG Colour closed restores the previously saved zoom/position, matching the existing header-button Cancel behavior. Pressing **Set Karein** saves the current zoom/position and keeps it applied.
- Original finger-drag X/Y formulas and direction are unchanged. Existing controls remain. Only eight additions and six deletions in the heading-image code region of `web-source/index.html`; no unrelated feature code changed.
- Feature PR **#1230** merged as **5ea88e8bdc4694f967c9e5317d74beca29b52aae**. Safety backup before Web830 code: `backup/before-web830-heading-image-cancel-restore-2026-12-31`. Register backup: `backup/before-web830-register-2026-12-31`. Additional pre-PASS Register backup: `backup/before-web830-register-pass-2026-12-31`.
- Publisher workflow **#1365 / run ID 52947594074** completed **SUCCESS**. Live source and mirror are byte-identical at Git blob SHA **c17f183728cd2539225a929ef7c89b81c00bfe53**. Advertised Web830 SHA-256: **af9b77be0918ad529b544b450aec4777fd3533a485d1c998fce45ac64aacdac9**.
- Live `latest.json` after approval: **webVersion=830; approvedWebVersion=830; previousApprovedWebVersion=825**. Web830 is now the latest approved PASS; Web825 is the previous approved PASS. Web823 remains in history. Web829's heading-image behavior is superseded by Web830.
- APK remains **My Diary 1.0.243 / versionCode 242**, bundled Web **817**. No APK build, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN project was changed.
- **Web825-based live-move/cancel-restore code merge: PASS. Publisher workflow #1365: SUCCESS. Source/mirror parity: PASS. Candidate checksum/read-back: PASS. User-confirmed Check for Update: PASS. User-confirmed Phone Test: PASS. Web830 approved PASS.**

---

# My Diary — Web 829 — Existing Heading Image Position Applies Only on Set Karein — PENDING USER TEST — 2026-12-31

- User clarified the exact target: start again from the approved Web 825 source. The issue is the **already-saved image on the Heading**: when the user opens Heading BG Colour and adjusts the image using Zoom −, Zoom +, Beech Mein, or finger movement, the adjustment must remain only in the editor preview. The actual Heading must retain its old saved image position until **Set Karein** is pressed.
- Web 829 implements this exact behavior from the immutable approved Web 825 source commit **3b89816aa3e47051fc12b6dd0572ae8c1aed0839**. Preview adjustments no longer save or paint onto the actual Heading. **Set Karein** saves the adjusted zoom/position and applies it to the Heading. The original finger-drag X/Y formulas and direction are unchanged.
- The original Web 825 image picker/upload flow, size popup, Zoom −, Zoom +, Beech Mein, and finger-drag controls remain; no unrelated feature code was changed. Web 826–828 heading-image implementation changes were not carried forward. Only `web-source/index.html` was changed by the feature PR; publisher generated the mirror.
- Feature PR **#1227** merged as **19cc6b070040d34986fc0c2b6557493bc9d528c5**. Safety backup of the pre-work Main state: `backup/before-web829-web825-heading-set-only-2026-12-31`. Register-update safety backup: `backup/before-web829-register-latest-main-2026-12-31`.
- Publisher workflow **#1363 / run ID 52946439268** completed **SUCCESS**. Live `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA **6eb9923d2d665c32371ead01f9145551aa9c14f7**. Live `latest.json`: **webVersion=829; approvedWebVersion=825; previousApprovedWebVersion=823**. Advertised Web 829 SHA-256: **3c17499d838e2bd9a6a26ae7da011051badfe33791fa93f3d834b9cea47e6d02**.
- APK remains **My Diary 1.0.243 / versionCode 242**, bundled Web **817**. No APK build, Android/native code, PIN, notes, photos, alarms, saved user data, or MUAZZIN project was changed.
- **Web825-based exact-scope code merge: PASS. Publisher workflow #1363: SUCCESS. Source/mirror parity: PASS. Candidate checksum/read-back: PASS. Check for Update: PENDING USER TEST. Phone Test: PENDING USER TEST. Web 829 is NOT approved PASS.**

---

# My Diary — Web 828 — Keep Existing Heading Until Set Karein — PENDING USER TEST — 2026-12-31

- User reported that Web 827 still showed the newly selected image on the actual Heading before pressing **Set Karein**. Inspection found the cause: localStorage writes were deferred, but `renderHeadingImage()` still painted the pending image onto the actual Heading immediately.
- Corrected this exact issue: while a newly selected image is pending, rendering now updates only the editor preview and does not paint over the currently saved Heading. The previously saved Heading image/colour therefore remains visible until **Set Karein**. After Set Karein commits successfully, pending state is cleared and the same render applies the new image to the Heading. The image-load fallback also targets the preview while pending.
- Only **two lines** in `renderHeadingImage()` and the image-load error fallback were changed in `web-source/index.html`; no picker, size popup, zoom, center, finger-drag math/direction, or unrelated feature code was changed. Original Web 825 drag calculations remain untouched. Feature PR **#1224** merged as **651175d9845a97e0a76b244dbffaaa7785383286**. Safety backup branch: `backup/before-web828-heading-image-visual-commit-fix-2026-12-31`, created from Main commit **0ac6911f821603ee0ec6ae5aaad9a80b57724cf1**.
- Publisher workflow **#1361 / run ID 52945137776** completed **SUCCESS**. It published **Web 828**. Source and mirror are byte-identical at Git blob SHA **8e84a4066cb0938901774b2582e16074f1a85c58**. Advertised Web 828 SHA-256: **d7540489ca5d5ce74afabe573cc0503c5092fe4914771ae1d58e672cf7c7da13**.
- Live `latest.json`: **webVersion=828; approvedWebVersion=825; previousApprovedWebVersion=823**. New Update is Web 828; approved PASS remains Web 825; Pichla Update remains Web 823. Web 827 is superseded and not approved. APK remains **My Diary 1.0.243 / versionCode 242**, bundled Web 817.
- No APK build, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN project was changed.
- **Root cause identified: PASS. Pending image no longer paints the saved Heading before Set Karein: source inspection PASS. Original picker/zoom/center/drag handlers untouched: source diff PASS. Feature PR #1224: MERGED. Publisher workflow #1361: SUCCESS. Source/mirror parity and SHA read-back: PASS. Check for Update: PENDING USER TEST. Phone Test: PENDING USER TEST. Web 828 is NOT approved PASS.**

---

# My Diary — Web 827 — Original Heading Image Controls Restored; Save Only on Set Karein — PENDING USER TEST — 2026-12-31

- User clarified that the existing Web 825 image-selection, zoom, center, and finger-drag interaction must remain unchanged; only permanent saving must wait for **Set Karein**. The separate preview-only rendering model from the superseded Web 826 candidate was removed.
- Restored the approved Web 825 shared heading/preview rendering and original image metrics and finger-drag calculations, including the exact original X/Y direction formulas. The original image picker/size popup, Zoom −, Zoom +, Beech Mein, and finger-drag controls remain in place. Selecting an image and adjusting it now changes only the in-memory working image/settings; no image/settings localStorage write occurs until **Set Karein**. Set Karein saves the image and its current settings together. A storage failure restores the previous saved image/settings/colour.
- Only the heading-image code block in `web-source/index.html` was changed relative to approved Web 825; no other code region was changed. Feature PR **#1222** merged as **da9b0b84c84a0f1619160f4c231777633da7bf2c**. Safety backup branch before the code correction: `backup/before-web827-heading-image-interaction-fix-2026-12-31`, created from Main commit **e1659c6b704266c88175d0162f16223484bfaf4c**.
- Web publisher workflow **#1359 / run ID 52944094718** completed **SUCCESS**. It generated the synchronized `diary-web/index.html` mirror and advanced the active candidate to **Web 827**. Source and mirror were re-fetched and verified byte-identical at Git blob SHA **d837a4f7b4ad8bc01c682f2fc51587a9d8768ce6** (842,996 characters). Advertised Web 827 SHA-256: **0d6547156223b706cb7467ddacda9eff6784fc7dee0f565f709c59db30b701c5**.
- Live `latest.json`: **webVersion=827; approvedWebVersion=825; previousApprovedWebVersion=823**. Therefore **New Update = Web 827 candidate**, **approved PASS remains Web 825**, and **Pichla Update = Web 823**. Web 826 remains an unapproved, superseded candidate and is not reactivated. APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**.
- No APK build, native Android code, PIN, notes, photos, alarms, saved user data, or MUAZZIN project was changed. Only My Diary web source and its publisher-generated mirror/update feed were involved.
- **Original interaction/direction formula restored: source inspection PASS. Only Set Karein persists image/settings: source inspection PASS. Feature PR #1222 merge: PASS. Publisher workflow #1359: SUCCESS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PENDING USER TEST. Phone Test: PENDING USER TEST. Web 827 is NOT approved PASS.**

---

# My Diary — Fresh Web 826 Candidate from Approved Web 825 — PENDING USER TEST — 2026-12-31

- This is a **new, separate Web 826 candidate**, freshly based on the exact approved Web 825 source commit `3b89816aa3e47051fc12b6dd0572ae8c1aed0839`. It does **not** reuse the withdrawn historical Web 826 code or its implementation.
- Exact requested scope: preserve the existing **📷 Mobile se Image Lagayein** flow, size popup, Zoom −, Zoom +, Beech Mein, and finger-drag controls. Only the commit timing changes: selecting a new image creates a temporary preview; the image already applied to the Heading remains unchanged. Zoom/center/drag update only the preview and do not save. Only **Set Karein** saves the selected image and its current zoom/position and applies it to the Heading. If storage fails, the previously saved image/settings/colour values are restored.
- Only `web-source/index.html` and its mirror `diary-web/index.html` were changed. They were re-fetched and verified byte-identical at Git blob SHA **51890113d33119bbfc6f3b7b8b0fefc4a1076031**. Web 826 candidate SHA-256: **26388bf299c8544322765be09a1cf6a9cc19bb86c4d87200057a5addee2ef329**.
- Feature PR **#1221** merged as commit **03af1be095c9cdb73071a8eecf0a17a5c15faf28**. Web publisher workflow **#1357 / run ID 52942098942** completed **SUCCESS** and repaired the published source checksum. The feed was then explicitly advanced to the fresh candidate version **826** (the withdrawn historical Web 826 is not reactivated). Publisher workflow **#1358 / run ID 52942249477** completed **SUCCESS**; it verified the source, mirror, and advertised checksum already match.
- Live `latest.json` read-back: **webVersion=826; approvedWebVersion=825; previousApprovedWebVersion=823**. Therefore **New Update = fresh Web 826 candidate**, **approved PASS remains Web 825**, and **Pichla Update = Web 823**. APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, native Android code, PIN, notes, photos, alarms, saved data, or MUAZZIN project was changed.
- Safety backup branch immediately before this Register entry: `backup/before-fresh-web826-register-pending-2026-12-31`, created from Main commit **92aedfde4f6018db5ff4b925f4889cce2f925c4b**.
- **Code merge: PASS. Web publisher workflow #1357: SUCCESS. Candidate metadata #1358: SUCCESS. Source/mirror parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PENDING USER TEST. Phone Test: PENDING USER TEST. This candidate is NOT yet approved PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Withdraw Web Update 826 — Candidate Removed; Web 825 Retained — 2026-12-31

- User requested that Web 826 be removed because its heading-image selection behavior was not correct. Web 826 is withdrawn from the active update selector and is **not** recorded as PASS.
- The live Master Register records **Web 825 as APPROVED PASS**, with user-confirmed **Check for Update: PASS** and **Phone Test: PASS**. The Register does not record Web 824 as an approved PASS. The previous-approved selector therefore remains **Web 823**, exactly as recorded in the approved-version history; no Web 824 approval is invented.
- Before this rollback, the exact Main state was backed up at branch `backup-before-remove-web-826-20261231`, created from commit `e1dfdee10fd6e675e323b1b4ed3a143cc187fdf2`.
- Restored `web-source/index.html` and `diary-web/index.html` to the exact approved Web 825 source from commit `3b89816aa3e47051fc12b6dd0572ae8c1aed0839`. The two restored files are byte-identical at Git blob SHA `fc1757d293f31aef771a7e8389d26addde213795`; Web 825 SHA-256 is `11a556c2c76fd5908e34929a4638e1ee157cba49030a288fac01cea2b51e6554`.
- Reset `latest.json` active Web selector to **webVersion 825** with the Web 825 SHA-256. **approvedWebVersion remains 825** and **previousApprovedWebVersion remains 823**. Thus **New Update = Web 825** and **Pichla Update = Web 823**.
- Web 826's historical commits remain preserved in Git history and in the safety backup branch, but Web 826 is no longer the active source or selectable update. No APK, Android/native code, APK version, PIN, notes, photos, alarms, saved data, or MUAZZIN project was changed.
- After Web 826 was withdrawn and Web 825 restored, the user explicitly confirmed on **2026-12-31**: **Check for Update: PASS** and **Phone Test: PASS**. These are the user's post-restoration test results; no new code change or APK build was made for this confirmation.

---

# My Diary — Heading Background Colour Auto-Save Status Fine Center Adjustment — Web Update 825 — APPROVED PASS — 2026-12-31

- User requested a small leftward correction to the lower line **“Colour Select Karne Par Khud Save Hoga”** after the earlier Web 824 shift looked too far left. Web 825 reduced the horizontal shift from **12px to 6px left** (CSS transform translateX(-6px)). The upper line **“Heading ka background colour chunein”** was left unchanged.
- Only the lower status line's horizontal transform value was changed in this final adjustment. Both exact texts, font sizes, font weights, colours, padding, panel layout, colour picker, auto-save behaviour, buttons, saved data, and unrelated features remain unchanged.
- Pre-edit source safety backup branch: backup/pre-heading-status-adjust-web825-2026-12-31. Web 825 source commit: **3b89816aa3e47051fc12b6dd0572ae8c1aed0839**. Exact tested source URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/3b89816aa3e47051fc12b6dd0572ae8c1aed0839/web-source/index.html; SHA-256 **11a556c2c76fd5908e34929a4638e1ee157cba49030a288fac01cea2b51e6554**.
- Web-only publisher workflow **#1350 / run ID 52932433714** completed **SUCCESS**. Main web-source/index.html and diary-web/index.html were re-fetched and verified byte-identical at Git blob SHA **fc1757d293f31aef771a7e8389d26addde213795**. No APK build was performed.
- User explicitly confirmed on **2026-12-31** for Web **825**: **Check for Update: PASS** and **Phone Test: PASS**.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, or MUAZZIN project change was performed.
- Register safety backup branch immediately before this approval/Register update: backup/pre-web825-register-approval-2026-12-31. Its Register blob SHA **ac6b0280c0c14c48bbda4e798664ed874c40c487** and latest.json blob SHA **f1e2c7cc92aa5ad75a59e901e8f1a79c90ae37b7** were verified identical to Main before this edit.
- **Exact -6px adjustment: PASS. Upper line unchanged: PASS. Web-only publication: SUCCESS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Web 825 approval selector update: recorded in this change.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Heading Background Colour Label Center Alignment — Web Update 823 — APPROVED PASS — 2026-12-31

- User requested that the two existing lines in the Heading Background Colour panel have matching left/right spacing. Inspection confirmed both were already **10px**, but the heading label was left-aligned while the auto-save status was centered. The exact fix changed only the heading label's CSS `text-align:left` to `text-align:center`, matching the status line. Both now use 10px and centered alignment.
- Exact wording remains **“Heading ka background colour chunein”** and **“Colour Select Karne Par Khud Save Hoga”**. Font sizes, font weights, colours, padding, panel layout, colour picker, auto-save behavior, buttons, saved data, and unrelated features were not changed.
- Pre-edit source safety backup branch: `backup/pre-heading-colour-label-center-web823-2026-12-31`. It was verified identical to Main before the edit. Feature PR **#1205** merged as commit **ad018f7da750066e745878dfb5001ec549e802a0**. Exact tested Web 823 source is pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/ad018f7da750066e745878dfb5001ec549e802a0/web-source/index.html`, SHA-256 **512d72421445a6234f6ce4876446687d6dfb27fa7a6e5836e228bc5ff5ac4343**.
- Web-only publisher workflow **#1342 / run ID 52924913138** completed **SUCCESS**. Main `web-source/index.html` and `diary-web/index.html` were re-fetched and verified byte-identical at Git blob SHA **60653a31ddf2c5118173bdac3a93cbeaee74daf5**. No APK build was performed.
- User explicitly confirmed on **2026-12-31** for Web **823**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 823 approval PR **#1209** merged as commit **2edca72a603f655ba682c63ecf023a0dc57ab6e2**. The earlier approval attempt PR **#1206** and workflow **#1343** did not complete successfully because the previous-approved fields were pre-rotated before the publisher ran. The selector was restored to the pre-approval state by metadata-only PR **#1208**; publisher workflow **#1345 / run ID 52926005250** completed **SUCCESS**. Final approval publisher workflow **#1346 / run ID 52926098859** completed **SUCCESS** and rotated the former approved Web 821 into previous-approved history.
- Final live Main `latest.json` read-back confirms **webVersion=823; approvedWebVersion=823; previousApprovedWebVersion=821; apkBundledWebVersion=817**. Therefore **New Update = 823** and **Pichla Update = 821**. Approved Web 823 is pinned to the immutable URL and SHA-256 above; previous-approved Web 821 remains pinned to `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/4c4ab96a855a434706997bf231ec34d907f4161b/web-source/index.html`, SHA-256 **bb461ff85238990839dd174aca25c1f2f6ced98560fb770d3bfe1164b0cc4401**.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, or MUAZZIN project change was performed.
- Register safety backup branch immediately before this Register edit: `backup/pre-web823-register-update-2026-12-31`; its Register blob SHA **0aa3e3bc4f7c4f3601a8d20e6ade01d240270f95** and `latest.json` blob SHA **319426f104a57c37033fb362039fc2d44601eb82** were verified identical to Main immediately before editing.
- **Exact center-alignment change: PASS. Font sizes and wording preserved: PASS. Feature PR #1205 merge: PASS. Web-only publication #1342: SUCCESS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Final approval PR #1209 merge: PASS. Approval publisher #1346: SUCCESS. Live approved selector read-back: PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Heading Colour Auto-Save Status Horizontal Fit — Web Update 821 — APPROVED PASS — 2026-12-31

- User requested only a left-right layout adjustment for the existing status message **“Colour Select Karne Par Khud Save Hoga”**. The exact text and **10px** font size from Web 820 were preserved. The status element now uses full width with border-box sizing, 2px horizontal padding, no wrapping, and visible overflow so the complete text stays on one line without clipping at either side. No text wording, font size, colour selection, auto-save logic, buttons, saved data, or unrelated feature was changed.
- Safety backup branch created before the Web 821 source edit: **backup/pre-heading-status-horizontal-fit-web821-2026-12-31**. Its Register blob SHA was verified as **186a2f4e7590a0fe3cf6ea508bd3f9751f1ad699**, matching the live Register before this update.
- Feature PR **#1200** merged as commit **4c4ab96a855a434706997bf231ec34d907f4161b**. The exact Web 821 source is pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/4c4ab96a855a434706997bf231ec34d907f4161b/web-source/index.html`, SHA-256 **bb461ff85238990839dd174aca25c1f2f6ced98560fb770d3bfe1164b0cc4401**.
- Web-only publisher workflow **#1339 / run ID 52921975604** completed **SUCCESS**. Main `web-source/index.html` and `diary-web/index.html` were re-fetched and verified byte-identical at Git blob SHA **3a32810ec0f9e99a3ea4d206138e534c1a5988b4**. The exact status text and 10px font size were verified in the published source. No APK build was performed.
- User explicitly confirmed on **2026-12-31** for Web **821**: **Check for Update: PASS** and **Phone Test: PASS**.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, or MUAZZIN project change was performed.
- Web 821 approval PR **#1202** merged as commit **25c942f167134869aec69e3f16c306d4881effd0** after the user's Check for Update PASS and Phone Test PASS. Final live `latest.json` read-back confirms **webVersion=821; approvedWebVersion=821; previousApprovedWebVersion=820; apkBundledWebVersion=817**. Therefore **New Update = 821** and **Pichla Update = 820**. Approved Web 821 is pinned to the immutable URL and SHA-256 above; previous-approved Web 820 is pinned to `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/ab280ad54afc9f6ee4ee524492e6a8fdb3579b43/web-source/index.html`, SHA-256 **55bcd3786500f08a1e1a9f5dec211b599866ffb4686dc054fc1f8a4a4f325cf9**.
- **Exact one-line horizontal fit adjustment: PASS. Text unchanged: PASS. Font size 10px unchanged: PASS. Feature PR #1200 merge: PASS. Web-only publication #1339: SUCCESS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31).**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Heading Colour Auto-Save Message Text and Font Size — Web Update 820 — APPROVED PASS — 2026-12-31

- User requested one exact UI text adjustment in the Heading Background Colour panel: change **“Colour select karne par khud save ho jayega.”** to **“Colour Select Karne Par Khud Save Hoga”**, and reduce its font size from **11px to 10px**. Only this message text and its font-size value were changed. The colour selection and automatic-save behaviour, colour picker, other labels/styles, buttons, saved data, and unrelated app features were left unchanged.
- Feature PR **#1195** merged as commit **ab280ad54afc9f6ee4ee524492e6a8fdb3579b43**. The exact tested Web 820 source is pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/ab280ad54afc9f6ee4ee524492e6a8fdb3579b43/web-source/index.html`, SHA-256 **55bcd3786500f08a1e1a9f5dec211b599866ffb4686dc054fc1f8a4a4f325cf9**. The new wording is present; the old wording is absent; the requested message CSS is 10px.
- Web-only publisher workflow **#1337 / run ID 52916900960** completed **SUCCESS** and published Web **820**. Main `web-source/index.html` and `diary-web/index.html` were re-fetched and verified byte-identical at Git blob SHA **7acd18439bb886de10740da463475fb49f799f0f**. No APK build was performed.
- User explicitly confirmed on **2026-12-31** for Web **820**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 820 approval PR **#1198** merged as commit **444afe120c8c88e8f6b8868ae92af15c1d2bf397**. Approval/rotation publisher workflow **#1338 / run ID 52917563806** completed **SUCCESS**.
- Final live Main `latest.json` read-back confirms **webVersion=820; approvedWebVersion=820; previousApprovedWebVersion=819; apkBundledWebVersion=817**. Therefore **New Update = 820** and **Pichla Update = 819**. Approved Web 820 is pinned to the immutable URL and SHA-256 above. Previous-approved Web 819 is pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/ee26bbbde06900fafad4a47ac302f38e9778df72/web-source/index.html`, SHA-256 **b7aecf80947ffe90e87d6d9bda994e1190a1788fc89365eef6de905a75787260**.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, or MUAZZIN project change was performed.
- Register safety backup branch immediately before this Register edit: `backup/pre-web820-register-update-2026-12-31`; its Register blob SHA **3fc32b61e1949704e70f72530378216a3bed38a8** was verified identical to Main immediately before editing.
- **Exact text and 10px change: PASS. Feature PR #1195 merge: PASS. Web-only publication #1337: SUCCESS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Approval PR #1198 merge: PASS. Approval publisher #1338: SUCCESS. Web 820 approval and selector rotation/read-back: PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Heading Background Colour Label Font Size — Web Update 819 — APPROVED PASS — 2026-12-31

- User requested exactly one UI text-size adjustment: **“Heading ka background colour chunein”** changed from **12px to 10px**. Only that label's existing CSS font-size value changed; its font weight, colour, alignment, no-wrap behaviour, letter spacing, surrounding panel, and colour-picker function remain unchanged.
- Feature PR **#1191** merged as commit **ee26bbbde06900fafad4a47ac302f38e9778df72**. The exact tested source is pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/ee26bbbde06900fafad4a47ac302f38e9778df72/web-source/index.html`, SHA-256 **b7aecf80947ffe90e87d6d9bda994e1190a1788fc89365eef6de905a75787260**. Publisher handoff PR **#1192** merged as **9350d1182a5b8362fb9c6d6b744d65a98b72976b**.
- Web-only publisher workflow **#1334 / run ID 52909020150** completed **SUCCESS**. Main `web-source/index.html` and `diary-web/index.html` were re-fetched after publication and verified byte-identical at Git blob SHA **c7d96716ca3574d724813a21b976a019a7037fd4** (841,120 characters). The published source contains the requested **10px** label.
- User explicitly confirmed on **2026-12-31** for Web **819**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 819 approval PR **#1193** merged as commit **fa715411a99db6a2c1e7efa19b80cb06305fff96**. Approval/rotation publisher workflow **#1335 / run ID 52909796253** completed **SUCCESS**.
- Final live Main `latest.json` read-back confirms **webVersion=819; approvedWebVersion=819; previousApprovedWebVersion=817; apkBundledWebVersion=817**. Therefore **New Update = 819** and **Pichla Update = 817**. Approved Web 819 is pinned to the immutable URL and SHA-256 above. Previous-approved Web 817 remains pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/08cb59245048c4708b66279ad1b088482b3023dc/web-source/index.html`, SHA-256 **2bebc6d2b1b5567d50e268e6d9b578e6655b4ee0dec3b1a8f02b6dabf79c50ff**.
- APK remains **My Diary 1.0.243 / versionCode 242**, SHA-256 **1e6dab0dfdd081d8eef3591b7008fd68d9d97323524ca1a5f5b7ed0e892a7708**. APK-bundled Web remains **817**. No APK build, signing, native Android, or MUAZZIN project change was performed.
- Register safety backup branch immediately before this Register edit: `backup/pre-web819-register-final-2026-12-31`; its Register blob SHA **a3b596135d85da37de014af4f45121eb68a9291d** was verified identical to Main immediately before editing.
- **Exact 10px label change: PASS. Feature PR #1191 merge: PASS. Web-only publication #1334: SUCCESS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31). Approval PR #1193 merge: PASS. Approval publisher #1335: SUCCESS. Web 819 approval and selector rotation/read-back: PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — APK 1.0.243 — Android Notification then Exact Alarm Permission — BUILD/PUBLISH PASS — 2026-12-30

- User explicitly authorized building and publishing APK **1.0.243 / versionCode 242**, using current approved Web **817**, while preserving APK **1.0.242 / versionCode 241** as the previous known-good baseline.
- Exact native task: after Android notification permission is granted on first app open, immediately open Android exact-alarm permission settings. Notification permission callback uses the Kotlin signature validated by the successful build; notification request code **7322** remains separate from existing sound-file picker request code **7321**. Existing reminder scheduling and alarm repeat logic were not rewritten.
- Workflow **#729 / run ID 52786140524** completed **SUCCESS** on commit **36a0f74d537f4f96d4cce08b9b93ad978a544402**. Approved Web 817 inclusion/hash check, native bridge patch validation, debug build, signed APK upload, APK upload, and workflow publication step all completed successfully.
- Live Main `latest.json` read-back confirms **versionName=1.0.243; versionCode=242; webVersion=817; approvedWebVersion=817; previousApprovedWebVersion=816; apkBundledWebVersion=817**. APK SHA-256: **1e6dab0dfdd081d8eef3591b7008fd68d9d97323524ca1a5f5b7ed0e892a7708**. Bundled Web 817 SHA-256: **2bebc6d2b1b5567d50e268e6d9b578e6655b4ee0dec3b1a8f02b6dabf79c50ff**.
- APK URL: `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.243.apk`. Previous approved Web 816 remains pinned in `latest.json` at its existing immutable URL and SHA-256.
- Run artifacts include **My-Diary-1.0.243-signed-APK** and **My-Diary-1.0.243-debug-APK**. Workflow reports signed APK upload and publication step successful. APK 1.0.242 was not overwritten as the previous known-good baseline.
- **Build: PASS. APK signing/upload step: PASS. APK publication workflow step: PASS. latest.json read-back: PASS.** **APK 1.0.242 → APK 1.0.243 Update: PASS (user-confirmed 2026-12-31). Check for Update: APK 1.0.243 and Web 817 PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31).**
- Safety backup branch immediately before this Register edit: `backup/pre-apk-1.0.243-register-2026-12-30`, created from Main commit **fd4ebdec9ee96fefb4f8b0a74991e0449765a4aa**. No MUAZZIN project changes.
- My Diary only.

---

# My Diary — Save Karein Ke Baad Notes Full-Screen — Web Update 817 — APPROVED PASS — 2026-12-30

- User requested that after successfully tapping **💾 Save Karein**, the Notes list should open in the same full-screen view already used by **📚 Sab Notes**. The existing **📚 Sab Notes** button behavior and full-screen design remain unchanged.
- Exact implementation: after a successful save, the existing Notes list is opened by invoking the existing **📚 Sab Notes** button handler. The newly saved Note remains expanded as before. The full-screen layout, close control, scrolling behavior, Notes content, search/filter behavior, and all unrelated functions were not otherwise changed.
- Only **web-source/index.html** was changed in the feature PR. Feature safety backup branch: `backup/pre-save-notes-fullscreen-web816-2026-12-30`. Feature PR **#1183** merged as source commit **08cb59245048c4708b66279ad1b088482b3023dc**. The exact source and published mirror are byte-identical at Git blob SHA **80fb7371b3cf8e551657039fa458661232a05359** (841,094 characters).
- Web-only publisher workflow **#1330 / run ID 52769631331** completed **SUCCESS** and published candidate Web **817** with SHA-256 **2bebc6d2b1b5567d50e268e6d9b578e6655b4ee0dec3b1a8f02b6dabf79c50ff**. No APK rebuild was performed.
- User explicitly confirmed on **2026-12-30** for Web **817**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 817 approval PR **#1184** merged as commit **df1cf6b6a41462bdb4c3710ea38c16f3e00e13c0**. Approval/rotation publisher workflow **#1331 / run ID 52771434121** completed **SUCCESS**.
- Final live Main `latest.json` read-back confirms **webVersion=817; approvedWebVersion=817; previousApprovedWebVersion=816**. Therefore **New Update = 817** and **Pichla Update = 816**. Approved Web 817 is pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/08cb59245048c4708b66279ad1b088482b3023dc/web-source/index.html`, SHA-256 **2bebc6d2b1b5567d50e268e6d9b578e6655b4ee0dec3b1a8f02b6dabf79c50ff**. Previous-approved Web 816 remains pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/0e6db949dbe21265789d41447437437ae947046b/web-source/index.html`, SHA-256 **67a9bcdd460ed8ce29905f7679a52c4b89ea14fe88b5798de8fc07753696e6d6**.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build, signing, native Android, saved-data, or MUAZZIN project change was made.
- Register safety backup branch immediately before this Register edit: `backup/pre-web817-register-final-2026-12-30`; its Register blob SHA **c5872c76e1a45f30056120bf6076a9a177345d8c** was verified identical to Main immediately before editing.
- **Exact Save Karein full-screen behavior: PASS. Existing Sab Notes full-screen handler unchanged: PASS. Feature PR #1183 merge: PASS. Web-only publication #1330: SUCCESS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-30). Phone Test: PASS (user-confirmed 2026-12-30). Approval PR #1184 merge: PASS. Approval publisher #1331: SUCCESS. Web 817 approval and selector rotation/read-back: PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Interface Colours: Custom Colour Button Label — Web Update 816 — APPROVED PASS — 2026-12-30

- User requested replacing the existing custom colour picker label **“Apna rang chunein”** with **“Custom Colour Button”** in Roman English and the equivalent localized wording in each supported language. The exact label values are: Roman/English **Custom Colour Button**; Hindi **कस्टम कलर बटन**; Urdu **کسٹم کلر بٹن**; Arabic **زر اللون المخصص**; Bengali **কাস্টম কালার বাটন**; Gujarati **કસ્ટમ કલર બટન**; Marathi **कस्टम कलर बटण**; Tamil **தனிப்பயன் நிற பொத்தான்**; Telugu **కస్టమ్ కలర్ బటన్**.
- Only the existing localized `customColourLabel` strings were changed in `web-source/index.html`. The native colour input, event handler, colour-picker function, preset colour controls, reset control, layout, and all unrelated features remain unchanged. No APK/native or MUAZZIN project changes were made.
- Feature safety backup branch: `backup/pre-custom-colour-button-label-web816-2026-12-30`. Feature PR **#1180** merged as immutable source commit **0e6db949dbe21265789d41447437437ae947046b**. The PR changed only the localized custom-colour label strings.
- Web-only publisher workflow **#1328 / run ID 52756137818** completed **SUCCESS** and published candidate Web **816**. Candidate SHA-256: **67a9bcdd460ed8ce29905f7679a52c4b89ea14fe88b5798de8fc07753696e6d6**. Main `web-source/index.html`, `diary-web/index.html`, and the immutable Web 816 source were re-fetched and verified byte-identical at Git blob SHA **739da81a3418f32f661b806106ce8715c006a2ac** (841,066 characters).
- User explicitly confirmed on **2026-12-30** for Web **816**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 816 approval PR **#1181** merged as commit **0fa155eb4ed2f9efb55ce9dc12b1dde9182ad5bb**. Approval/rotation publisher workflow **#1329 / run ID 52758089327** completed **SUCCESS**.
- Final live Main `latest.json` read-back confirms **webVersion=816; approvedWebVersion=816; previousApprovedWebVersion=815**. Therefore **New Update = 816** and **Pichla Update = 815**. Approved Web 816 is pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/0e6db949dbe21265789d41447437437ae947046b/web-source/index.html`, SHA-256 **67a9bcdd460ed8ce29905f7679a52c4b89ea14fe88b5798de8fc07753696e6d6**. Previous-approved Web 815 remains pinned to immutable URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/b53d93bb230fb7e25ebe4a7bac2f8e83b1492a75/web-source/index.html`, SHA-256 **a78fb5eeacdf3d58855d1f9b424d39cd1ed51e9accdc446d233daff927ae0965**.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build, signing, or native Android change was performed.
- Register safety backup branch immediately before this Register edit: `backup/pre-web816-register-final-update-2026-12-30`; its Register blob SHA **aae982032e4f410304d84f00facbb87ff76c7c5c** was verified identical to Main immediately before editing.
- **Exact label/localization change: PASS. Feature PR #1180 merge: PASS. Web-only publication #1328: SUCCESS. Source/mirror/immutable-source byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-30). Phone Test: PASS (user-confirmed 2026-12-30). Approval PR #1181 merge: PASS. Approval publisher #1329: SUCCESS. Web 816 approval and selector rotation/read-back: PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Interface Colours: Custom Colour Picker Label — Web Update 815 — APPROVED PASS — 2026-12-30

- User authorized one exact UI adjustment: remove the separate “Apna rang chunein” label/button above and place that same localized label on the existing lower native colour-picker control. Tapping the visible labeled control continues to open the same native system colour picker.
- Only the existing label/input DOM placement and scoped presentation CSS were changed. The existing `diaryCustomColourInput` remains the same single native `input type="color"`; its existing input event handler and `applyDiaryInterfaceTheme('custom', ...)` behaviour remain unchanged. Preset colour buttons, Original Colour/reset control, saved custom colour/theme logic, and unrelated features are untouched.
- Feature safety backup branch: `backup/pre-custom-colour-picker-label-web815-2026-12-30`. Register safety backup immediately before this candidate entry: `backup/pre-web815-register-candidate-2026-12-30`; Register blob SHA before edit: `8e044d4383db8d6bc0dedbe5f6cec7369329420c`.
- Feature PR **#1175** merged as commit **b53d93bb230fb7e25ebe4a7bac2f8e83b1492a75**. PR diff changed only `web-source/index.html` (7 additions, 1 deletion); no APK/native or MUAZZIN project changes.
- Web-only publisher workflow **#1326 / run ID 52733458726** completed **SUCCESS**. Live Main `latest.json` read-back confirms **webVersion=815**, **approvedWebVersion=814**, and **previousApprovedWebVersion=813**. Candidate Web 815 SHA-256: **a78fb5eeacdf3d58855d1f9b424d39cd1ed51e9accdc446d233daff927ae0965**. Main `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **a96cda84fce6d9055d0b359968b747417b7807d0** (841,088 characters).
- User explicitly confirmed on **2026-12-30** for Web **815**: **Check for Update: PASS** and **Phone Test: PASS**. Web 815 is promoted to **APPROVED PASS** and is now the latest approved Web. New Update = **815**; Pichla Update = **814** after the publisher rotates the former approved Web 814 into the previous-approved slot.
- Approval metadata pins Web 815 to immutable source commit **b53d93bb230fb7e25ebe4a7bac2f8e83b1492a75**, URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/b53d93bb230fb7e25ebe4a7bac2f8e83b1492a75/web-source/index.html`, SHA-256 **a78fb5eeacdf3d58855d1f9b424d39cd1ed51e9accdc446d233daff927ae0965**. Approval publisher workflow **#1327 / run ID 52734953131** completed **SUCCESS**. Final live `latest.json` read-back confirms **webVersion=815, approvedWebVersion=815, previousApprovedWebVersion=814**. Web 814 is pinned to immutable commit **439eafb17e0af7b7d6592a8832889a6b657fcbde**, SHA-256 **cfd26ee738dfacca9be7288d92dee75e67074911308076819630772cabaf6119**.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**; no APK build/native change was performed.
- **Exact feature change: PASS. PR #1175 merge: PASS. Web-only publication: PASS. Source/mirror byte parity: PASS. Candidate SHA-256/read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-30). Phone Test: PASS (user-confirmed 2026-12-30). Approval publisher #1327: SUCCESS. Web 815 approval and selector rotation/read-back: PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Interface Colours: Two Buttons Per Row — Web Update 814 — APPROVED PASS — 2026-12-30

- User explicitly confirmed: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **814**. These are user-confirmed real-device results.
- The exact authorized change is limited to the existing expanded **🎨 Interface Colours** panel: its existing separate theme buttons display in **two columns (two buttons per row)**. Only the scoped CSS layout rule changed to `display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:6px`. Original Colour/reset and Custom Colour controls retain their existing full-width styling. Theme names, buttons, click handlers, colour values, saved preferences, and apply logic are unchanged.
- No other app feature, button, data, PIN, notes, photos, alarms, APK/native source, or MUAZZIN project was changed for this task.
- Feature PR **#1173** merged as commit **578a1e492cfbfad1a995d7b51ba5dd4d489b1dbb**; the PR diff changed only `web-source/index.html` (one CSS line replaced).
- Web-only publisher workflow **#1324 / run ID 52665296540** completed **SUCCESS**. Candidate Web **814** SHA-256: **cfd26ee738dfacca9be7288d92dee75e67074911308076819630772cabaf6119**. Published `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA **6e8ead65e88abdab26a0f56133fe1f70ed254e86**. Immutable approved URL is pinned to publisher commit **439eafb17e0af7b7d6592a8832889a6b657fcbde**.
- User-confirmed **Check for Update PASS** and **Phone Test PASS** received on **2026-12-30**. Web 814 is promoted to **APPROVED PASS**; Web 813 becomes the previous approved PASS. Approval metadata update is made in `latest.json` with the immutable Web 814 URL and checksum; the normal web-only publisher workflow performs the previous-approved rotation and read-back.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build or native change was performed.
- Code safety backup branch: `backup/pre-interface-colours-2-column-web814-2026-12-30`. Register safety backup branch immediately before this approval/Register update: `backup/pre-web814-phone-pass-approval-2026-12-30`; its Register blob SHA **656f4d0b0c5cec14b781b07931db4b43ceaeae18** was verified identical to Main before this update.
- **Feature change: PASS. Web-only publication: PASS. Source/mirror parity: PASS. Check for Update: PASS (user-confirmed). Phone Test: PASS (user-confirmed). Web 814: APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Interface Colours: Two Buttons Per Row — Web Update 814 — PUBLISHED CANDIDATE; PHONE TEST PENDING — 2026-12-30

- User authorized changing only the expanded **🎨 Interface Colours** panel layout: show the existing theme buttons in **two columns (two buttons per row)** instead of a vertical one-button-per-row list. Only the final scoped CSS display rule for `#diaryMyNotesPanel #diaryDiaryMePanel #diaryInterfaceColoursPanel:not([hidden])` changed from a vertical flex column to a two-column CSS grid using `repeat(2,minmax(0,1fr))` and the existing 6px gap.
- The existing individual colour buttons, their labels, theme values, click handlers, saved theme preferences, and colour application logic remain unchanged. Existing full-width rules for the Original Colour/reset option and Custom Colour label/input remain in place. No other feature, button, data, PIN, notes, photos, alarms, APK/native files, or MUAZZIN project was intentionally changed.
- Pre-change code safety backup branch: `backup/pre-interface-colours-2-column-web814-2026-12-30`; its source blob SHA was verified identical to Main before editing: `e1938f20e3187c23e2d7774e518c1f2980b489d1`.
- Feature PR **#1173** merged as commit `578a1e492cfbfad1a995d7b51ba5dd4d489b1dbb`. The PR diff verified exactly one file changed (`web-source/index.html`) with one line added and one line removed.
- Web-only publisher workflow **#1324 / run ID 52665296540** completed **SUCCESS**. It published candidate **Web 814** with SHA-256 `cfd26ee738dfacca9be7288d92dee75e67074911308076819630772cabaf6119`. Main `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA `6e8ead65e88abdab26a0f56133fe1f70ed254e86`. The published source contains the two-column rule.
- Live Main `latest.json` read-back confirms **webVersion=814**, **approvedWebVersion=813**, and **previousApprovedWebVersion=812**. Therefore **New Update = 814** and **Pichla Update = 813** while Web 814 awaits user testing/approval. Approved Web 813 remains pinned to its existing immutable URL and SHA-256; no approved selector metadata was changed.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build, signing, or native Android change was performed.
- Register safety backup branch immediately before this Register edit: `backup/pre-web814-register-update-2026-12-30`; its Register blob SHA `724b5ce6ee457c132d6a97b4b50e075d1fa5d0c8` was verified identical to Main immediately before this edit.
- **Feature PR merge: PASS. Web-only publisher: PASS. Source/mirror equality: PASS. Candidate Web 814 and checksum read-back: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation. Approval: PENDING.**
- My Diary only; MUAZZIN untouched.

---

# My Diary — Set Diary Lock Text Left Alignment — Web Update 808 — Check for Update PASS / Phone Test PASS — 2026-12-28

- User requested the existing **🔐 Set Diary Lock** button label be aligned to the left, matching the text alignment used for **🔐 Diary PIN Tala**. The change is limited to the existing button's text alignment and internal padding; its location, dimensions, visual styling, text, click handler, and functionality are preserved.
- Implementation is one scoped CSS rule for `#diaryDiaryMePanel #diaryLockSettingsBtn`, using flex alignment, left justification, border-box sizing, 44px minimum height, 9px 11px padding, and left text alignment. No JavaScript or other feature code was changed.
- Pre-change code safety backup branch: `backup/pre-set-diary-lock-left-align-web808-2026-12-28`. Feature changes were merged and duplicate CSS was cleaned up; the final live source contains exactly one Web 808 marker/rule: `set-diary-lock-left-align-with-diary-pin-tala-web808`.
- Web-only publisher workflow **#1300 / run ID 52347161190 / job 161905114005** completed **SUCCESS**. Live Main `latest.json` advertises Web Update **808**, with web SHA-256 `23ad572bf29dfd0860b9e9a4cf3ce8fd54866aed1b41aee18b09310543f315c9`.
- Main `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA `284ce651f2e209353465c374e739183bbe3ffb4e` (837,004 characters). Both contain exactly one instance of the Web 808 CSS marker.
- APK remains **My Diary 1.0.242 / versionCode 241**, package `com.personal.diaryapp`, SHA-256 `653ee4f8327332928173b52b10709408c1732aab5ea587a96a32c65dd341ab49`. No APK build, signing, native Android, or APK-bundled Web change was performed.
- Live Main `latest.json` retains `approvedWebVersion=806`, `previousApprovedWebVersion=805`, and `apkBundledWebVersion=806`. Web 808 is a published candidate; it is not marked approved by this Register entry.
- User explicitly confirmed on **2026-12-28**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **808**. These are user-confirmed device test results.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28).**
- Register safety backup branch `backup/pre-web808-register-update-2026-12-28` was created immediately before this edit; its Register blob SHA `0cd995bac54142d015fa77188f8d614c66649d9e` was verified identical to Main immediately before this Register update.
- My Diary only; MUAZZIN untouched.

---

# My Diary — APK 1.0.242 / Web 806 — TWO LATEST PASS WEB CHOICES — BUILD AND PUBLICATION PASS; PHONE TEST PENDING — 2026-12-28

- User's required permanent selector rule is implemented: **New Update** selects the newest published candidate (which is the latest PASS Web once approved); **Pichla Update** selects the latest approved PASS while a newer candidate is pending, then automatically rotates to `previousApprovedWebVersion` once candidate and approved versions match. Both buttons stay enabled. Each selection retains its own immutable URL/checksum validation and separate cache file.
- Example logic verified by build-time tests: candidate/approved/previous **801/801/800** → New 801, Pichla 800; pending **802/801/800** → New 802, Pichla 801; next candidate **803/801/800** after 802 is withdrawn → New 803, Pichla 801; after 803 is approved **803/803/801** → New 803, Pichla 801; pending **804/803/801** → New 804, Pichla 803; current metadata **806/806/805** → New 806, Pichla 805. Failed/withdrawn candidates are never placed in approved metadata and are therefore skipped.
- **APK continuity audit from 1.0.236 through 1.0.241:** the release workflow rebuilds from the current Android project archive and re-applies the existing My Diary native bridge, Web selector, and Safe Version recovery patches. The approved APK history confirms app-level Notification/Exact Alarm permission and restore scheduling for both Personal Calendar and Smart Reminder (APK 1.0.237), Web selector and cumulative Web bundle integration (APK 1.0.238 onward), and subsequent candidate/active-button corrections (APK 1.0.239–1.0.241). This release changes the selector rule only; existing alarm flows, Safe Version recovery, 10-option Home Screen Widget, app identity, PINs, notes, photos, backups, and saved data are preserved. Build-time project, alarm, recovery, Web integrity, and selector checks passed.
- **Approved Web inclusion audit:** APK 1.0.241 already embedded cumulative approved Web **806**. APK 1.0.242 embeds the same exact approved Web **806**, SHA-256 **b7ff883185dfb520eaf87acb046c99a1bda215d8564fb0e7fb9987e80a79401f**. The current candidate and approved Web are both 806; previous approved PASS is Web **805**, SHA-256 **1fef9807ce57fe1696a93c00864c6eab76f4d223f2de558cd883926373954f9a**. Web 802 remains withdrawn and Web 804 remains superseded; neither is reintroduced. Current source and mirror remain byte-identical at Git blob SHA **cec4500ad19f5f84c76a8afc0cf4b3e796c357b4**.
- APK **1.0.242 / versionCode 241**, package `com.personal.diaryapp`, built over installed APK **1.0.241 / versionCode 240**. Published APK SHA-256 **653ee4f8327332928173b52b10709408c1732aab5ea587a96a32c65dd341ab49**. URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.242.apk. Live Main `latest.json` read-back confirms APK 1.0.242, Web 806 bundled, and matching approved Web SHA-256.
- APK build workflow **#721 / run ID 52311751191: SUCCESS**. Project verification, approved Web fetch/checksum/HTML checks, source/mirror parity, selector source guards and six scenario tests, debug APK build, signed Release build, APK v2 signature verification, existing signing certificate identity (**23A4E93F3C7911DCE18389EA583548700C6AD6A3759707F1CD222D07E2408B5A**), publication/latest.json read-back, signed APK artifact upload, debug APK upload, and translation audit upload completed **SUCCESS**.
- Main `My-Diary.apk` and `My-Diary-1.0.242.apk` were fetched after publication and verified to have the same Git blob SHA **46344c6e6276f224ffc4a00a8b2da4790f9c4e61**. Live metadata APK SHA-256 matches the published APK hash above.
- **Build: PASS. Signed Release: PASS. Signing certificate identity: PASS. Publication/latest.json read-back: PASS. APK alias blob parity: PASS. Web 806 embedded: PASS. Selector source and scenario tests: PASS.** **User-confirmed old APK → APK 1.0.242 update: PASS. User-confirmed Check for Update: APK 1.0.242, New Update Web 806 PASS, Pichla Update Web 805 PASS. User-confirmed Phone Test: PASS.** APK 1.0.242 is now the user-confirmed Master APK PASS baseline.
- Implementation PR **#1134** merged as **e935a915dc232c9af86aeedb4d512f771deb18d1**. Code safety backup branch: `backup/pre-apk1242-two-pass-selector-2026-12-28`. Register safety backup branch: `backup/pre-apk1242-register-update-2026-12-28`; its Register blob SHA **631e5292531f711b14630482d47218e766966a58** matched Main immediately before this update. My Diary only; MUAZZIN untouched.

---

# My Diary — APK 1.0.241 / Web 806 — BOTH WEB CHOICES ACTIVE; USER UPDATE, CHECK FOR UPDATE AND PHONE TEST PASS — 2026-12-28

- User requested a full audit from APK **1.0.236 through 1.0.240**, inclusion of all approved Web PASS changes still missing from the APK, and verification of automatic alarm scheduling after Backup Restore for both **📅 Personal Calendar** and **⏰ Smart Reminder**.
- **Approved Web inclusion audit:** APK 1.0.240 embedded approved Web **800**. After Web 800, the approved PASS Web updates are **801, 803, 805, and 806**. The latest approved Web **806** is cumulative and is now embedded in APK 1.0.241, so all these approved Web changes are included. Web **802** was withdrawn and Web **804** was superseded; neither is used or reintroduced.
- **New/Pichla selector correction:** the native selector now keeps **New Update** enabled even when candidate Web version equals approved Web version. The existing candidate/approved URL validation and SHA-256 verification remain mandatory; if versions are equal, their hashes must match. Current candidate and approved are both Web **806** with the same SHA-256, so both buttons are active and both currently select the identical Web 806 content. When a newer candidate is published, New Update selects that candidate and Pichla Update continues to select the latest approved PASS Web.
- **Alarm restore audit:** the app-level first-open Notification + Exact Alarm permission checks and automatic scheduling for both sections were delivered with APK **1.0.237 / Web 759**. The Smart Reminder Backup/Restore fix is recorded in Web **758**. The live approved Web **800** and current Web **806** both contain direct Backup Restore scheduling for newly restored Personal Calendar records (calendarScheduleAlarms) and Smart Reminder records (mfScheduleSavedReminder), as well as app-launch permission/retry scheduling for both sections. The native Android AlarmManager scheduler, boot/package-replacement restore receiver, and configured repeat-count/interval logic are preserved. No alarm UI, stored data schema, timing, repeat settings, or native alarm behavior was changed in this APK task because the required runtime code was already present. A new build-time guard now blocks a build if the backup-restore path no longer schedules both sections.
- APK **1.0.241 / versionCode 240**, package com.personal.diaryapp, built over installed APK **1.0.240 / versionCode 239**. Published APK SHA-256: **d3b99a762012908a0b09c37bb502140f4776495430977b95fb5ee88b49a2e09f**. URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.241.apk.
- Embedded approved Web: **806**, SHA-256 **b7ff883185dfb520eaf87acb046c99a1bda215d8564fb0e7fb9987e80a79401f**. Live Main latest.json read-back confirms APK 1.0.241/versionCode 240 and apkBundledWebVersion=806, with candidate, approved, and bundled Web SHA-256 values matching. Main web-source/index.html and diary-web/index.html remain byte-identical at Git blob SHA **cec4500ad19f5f84c76a8afc0cf4b3e796c357b4**.
- APK build workflow **#720 / run ID 52296184595: SUCCESS**. Project/source checks, approved Web 806 fetch and checksum verification, app-level alarm restore checks, explicit Backup Restore checks for both sections, debug APK build, signed Release build, APK v2 signature verification, existing signing certificate fingerprint verification (**23A4E93F3C7911DCE18389EA583548700C6AD6A3759707F1CD222D07E2408B5A**), publication/latest.json read-back, signed APK artifact upload, debug APK upload, and translation audit upload all completed **SUCCESS**.
- Main My-Diary.apk and My-Diary-1.0.241.apk were fetched after publication and verified to have the same Git blob SHA **2a3ed6c7db1e31a9b31fff60fffe1df60c705fed**.
- **Build: PASS. Signed Release: PASS. Signing certificate identity: PASS. Publication/latest.json read-back: PASS. APK alias blob parity: PASS. Web 806 embedded: PASS. Both Web selector buttons enabled in source: PASS. App-level permission/restore scheduling source checks: PASS. Backup Restore scheduling checks for Personal Calendar and Smart Reminder: PASS.**
- **User-confirmed real-device results (2026-12-28): PASS.** User installed APK **1.0.241 over the previous APK** successfully; **Check for Update showed APK 1.0.241 and Web 806 — PASS**; **Phone Test — PASS**. APK 1.0.241 is now the user-confirmed Master APK PASS. The user explicitly confirmed the overall phone test after the build/source audit of Backup Restore scheduling for both Personal Calendar and Smart Reminder. (No more specific alarm-by-alarm observations were supplied, so do not claim separate timed/repeat test results beyond the user's overall Phone Test PASS.)
- Code safety backup branch before implementation: backup/pre-apk1241-selector-web806-2026-12-28. Register safety backup branch before this documentation update: backup/pre-apk1241-register-update-2026-12-28. Implementation PR **#1131** merged as **f3b07c3083fa362652d22e43c5ab2278ea846fe3**. My Diary only; MUAZZIN untouched.

---

# Web 806 — Sab Notes ✕ Band Karein Button Matches Recently Deleted — 2026-12-28 — APPROVED PASS

- User authorized changing only the existing **✕ Band Karein** button shown after opening **📚 Sab Notes**. Its CSS now matches the approved Web 805 Recently Deleted button finish: purple 2px border, 11px radius, white-to-lavender gradient, dark purple text, bold centered **16px** label, **44px** height, matching raised purple 3D shadow, and matching pressed/active state.
- Only the existing CSS selector `#diaryMyNotesPanel.diary-all-notes-fullscreen #diaryMyNotesAllNotesClose` and its `:active` rule were changed. Existing button ID, text, position/order, creation, click handler, open/close behavior, and all other buttons remain unchanged. No JavaScript, notes/data/storage, PIN, APK/native source, or MUAZZIN project changes.
- Feature PR **#1125** merged to Main as commit **cec2492189036bbcad58a0bfeee3ad2cf3ee5d06**. Publisher follow-up PRs **#1126** and **#1127** restored the pre-change mirror and triggered the normal web-only publisher so it could synchronize the new source and increment the candidate version. The initial publisher run **#1293 / 52287366104** only repaired the Web 805 checksum because source and mirror had initially both been updated; it did not publish a new version. The corrected web-only publisher run **#1294 / 52287552378** completed **SUCCESS** and prepared **Web 806**.
- User explicitly confirmed on **2026-12-28**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **806**. These are user-confirmed phone results.
- Approval PR promotes `approvedWebVersion` to **806**, with approved URL pinned to immutable publisher commit `5b2bbeb2edbf88ef19b687f50c8bf8512de74929` and approved SHA-256 **b7ff883185dfb520eaf87acb046c99a1bda215d8564fb0e7fb9987e80a79401f**. The web-only publisher automatically rotates previous approved PASS to Web **805**, with its exact SHA-256 **1fef9807ce57fe1696a93c00864c6eab76f4d223f2de558cd883926373954f9a** and immutable approved URL pinned to Web 805 publisher commit `643a5e5c7ebe52576d3bfd55082416a51e35bfe2`.
- **Source/mirror parity: PASS. Publisher workflow #1294: PASS; approval/rotation workflow #1295: PASS. Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28). Web 806: APPROVED PASS; latest approved baseline. Web 805 is previous approved PASS with immutable commit-pinned URL.**
- After publication, `web-source/index.html` and `diary-web/index.html` were fetched from Main and verified byte-identical at Git blob SHA **cec4500ad19f5f84c76a8afc0cf4b3e796c357b4** (835,991 characters). The new CSS selector and pressed-state rule are present. Publisher workflow: **SUCCESS**; source/mirror parity: **PASS**; candidate version/hash read-back: **PASS**.
- APK remains **My Diary 1.0.240 / versionCode 239**, bundled Web **800**; no APK build or native change. **Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28). Web 806 is APPROVED PASS.**
- Code safety backup branch: `backup/pre-web806-sab-notes-close-style-2026-12-28`. Register safety backup branch: `backup/pre-web806-register-update-2026-12-28`. My Diary only; MUAZZIN untouched.

---

# Web 805 — Fix Final CSS Cascade for Centered Recently Deleted Button Text — 2026-12-28 — APPROVED PASS

- User reported that Web 804 updated but the **✕ Band Karein** text was still not centered. Live-source inspection found the exact cause: a later Web 803 CSS block, appearing after the Web 804 rule, still applied `justify-content:flex-start!important` and `text-align:left!important`, overriding the earlier centering.
- Corrected only those two values in that final, later existing CSS rule to `justify-content:center!important` and `text-align:center!important`. This preserves the same existing button, position, dimensions, styling, label, DOM, click handler, and behavior. No JavaScript, note/trash logic, data/storage, PIN, APK/native code, or MUAZZIN project changes.
- Feature PR **#1120** merged as **aad7c93b38e792593b3ebcae160e5faa8637bfac**. Web-only publisher workflow **#1290 / run ID 52274933423** completed **SUCCESS**.
- Live Main `latest.json` advertises **Web 805**, SHA-256 **1fef9807ce57fe1696a93c00864c6eab76f4d223f2de558cd883926373954f9a**. `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **22c4673a185739552ae7f279302c3c8f41ad3d45**.
- User confirmed on **2026-12-28**: **Check for Update: PASS** and **Phone Test: PASS** for Web 805. Web 805 is now approved PASS; Web 803 becomes previous approved PASS after publisher rotation. APK remains **My Diary 1.0.240 / versionCode 239**, bundled Web remains **800**; no APK build or native changes.
- **Source/mirror parity: PASS. Publisher workflow: PASS. Candidate metadata: PASS. Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28). Approval: PASS.**
- Approval-feed audit: workflow run **#1291 / 52275694404** failed during the metadata-only approval push. The live `latest.json` was independently re-fetched and verified with **approvedWebVersion=805**, **previousApprovedWebVersion=803**, and matching current/previous SHA-256 values; source and mirror remain byte-identical. The feed values were corrected and verified on Main; no web bundle or APK rebuild was needed.
- Register safety backup branch: `backup/pre-web805-register-update-2026-12-28`. My Diary only; MUAZZIN untouched.

---

# Web 804 — Center Existing Recently Deleted Button Text — 2026-12-28 — SUPERSEDED / CASCADE OVERRIDE FOUND

- User requested that the existing **✕ Band Karein** label be centered within its existing button.
- Changed only the existing Web 803 CSS rule for `#diaryMyNotesPanel.diary-trash-fullscreen #diaryMyNotesTrash` by adding `text-align:center!important`. Existing flex centering, button dimensions, position, colors, styling, text, DOM element, click handler, and open/close behavior remain unchanged.
- No new button, JavaScript, note/trash logic, saved data, storage, PIN, APK/native code, or MUAZZIN project changes.
- Pre-edit safety backup branch: `backup/pre-web804-center-trash-button-text-2026-12-28`. Feature branch: `fix/web804-center-trash-button-label-2026-12-28`.
- Feature PR **#1118** merged as **3b1f6d3f97579ee8dff663ff7cfd4fb28c1a4075**. Web-only publisher workflow **#1289 / run ID 52273361195** completed **SUCCESS**.
- Live Main `latest.json` advertises Web Update **804**, SHA-256 **c8c2dbecf0614859f543288f826985a79670de1f4d4162355ed2a499078f0676**. `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA **283ae581cfc532dd0f8f08129968ce59631c5018**.
- Approved Web remains **803**; Web 804 is a testing candidate only. APK remains **My Diary 1.0.240 / versionCode 239**, bundled Web remains **800**; no APK build or native changes.
- Web 804 did not visibly achieve the requested centering because the later Web 803 rule overrode it. It is superseded by Web 805 and must not be treated as a successful visual result.
- My Diary only; MUAZZIN untouched.

---

# Web 803 — Existing Recently Deleted Button Matches My Kharcha — 2026-12-28 — APPROVED PASS

- Corrected the exact target after identifying the mistake: the existing button is `#diaryMyNotesTrash`; it is created once, appended to the existing Me menu, and its existing click handler changes its text to **✕ Band Karein** while opening the Recently Deleted list. Web 803 changes only the visual CSS of that same existing button so it matches the existing **💰 My Kharcha** / `.diary-me-feature-btn` purple raised style. Same DOM element, parent, click handler, close/open behavior, and position. No extra button, new markup, JavaScript, data/storage, PIN, note logic, APK/native code, or MUAZZIN changes.
- Removed the incorrect Web 802 CSS targeting `#diaryMyNotesClose`. The existing Recently Deleted button remains the only button; Web 802 is separately marked withdrawn below and must not be tested or reused.
- Feature correction PR **#1114** merged as **93c6324b48ff5eda36b60fe5cfea879f46b0a490**. Web-only publisher run **#1286** / run ID **52270313069** completed **successfully**. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA **5db3614b0874851a78312f08a9fc2297ef579e39**.
- Web checksum from the publisher: **c18acbae29c23dde257192055f79a6d2bad5db43f79111a7cd3ea27b8f58b0b7**. Live Main `latest.json` now confirms Web **803** is approved; previous approved Web is **801**.
- APK remains **My Diary 1.0.240 / versionCode 239**, bundled Web remains **800**. No APK build is needed for this CSS-only web correction.
- User explicitly confirmed on **2026-12-28**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **803**. These are user-confirmed device test results.
- **Source/mirror parity: PASS. Web-only publish workflow: PASS. Candidate metadata: PASS. Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28). Web 803 is APPROVED PASS and is now the latest approved baseline.**
- Safety backup branch: `backup/pre-web803-correct-button-register-2026-12-28`. Prior feature backup branch: `backup/pre-web803-correct-trash-button-target-2026-12-28`. My Diary only; MUAZZIN untouched.

---

# Web 802 — WITHDRAWN / INCORRECT BUTTON TARGET — NOT USER TESTED — 2026-12-28

- User requested that the **✕ Band Karein** control shown after opening **🗑️ Delete Ki Huwi Note** use the same appearance as the existing **💰 My Kharcha** Me-menu button. Changed only one isolated CSS rule targeting `#diaryMyNotesPanel.diary-trash-fullscreen #diaryMyNotesClose`: matching purple border, rounded shape, lavender gradient, bold 16px text, full-width 44px minimum height, and raised 3D shadow/pressed appearance. The existing button text, click handler, close action, note/trash logic, layout of other controls, data/storage, PINs, APK/native source, and MUAZZIN project were not changed.
- **WITHDRAWN:** This attempt incorrectly targeted the unrelated Notes overlay close icon `#diaryMyNotesClose`, not the existing Recently Deleted button `#diaryMyNotesTrash`. User correctly reported that the requested button did not change. This attempt was never phone-tested and is not approved. Its incorrect CSS was removed from Web 803. Do not use Web 802 as a baseline or reintroduce this selector.
- Feature PR **#1111** merged to Main as commit **1c7897fa522361c67ab384112c8915d6e4433840**. The publisher commit **5e19cc080ad2428ede49a7b244f61aaf4542b66a** refreshed the candidate SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA **df66d6ba473b99ff65d70914a3eaf6f4e107b073**.
- Live Main `latest.json` now advertises candidate **Web 802**, SHA-256 **456ff4fd0cc3b0c31274e9b075b133779112384edd47558b0c6dd5883a1cf568**. Metadata PR **#1112** merged as commit **5a2008195f10ed8c50b3d55b6f56a3532d35db2d**. Latest read-back confirms `webVersion=802`, `approvedWebVersion=801`, and `previousApprovedWebVersion=800`. Approved Web 801 URL/SHA and previous approved Web 800 URL/SHA remain unchanged.
- APK remains **My Diary 1.0.240 / versionCode 239**; embedded Web remains **800**. No APK/native build was required for this Web-only CSS change.
- **Source/mirror parity: PASS. Candidate metadata read-back: PASS. Web 802 publication: PASS. Check for Update: PENDING. Phone Test: PENDING.** Do not promote Web 802 to approved until the user confirms the update and phone test.
- Pre-edit backup branch: `backup/pre-trash-close-button-style-web802-2026-12-28`. Register safety backup branch: `backup/pre-web802-trash-close-register-2026-12-28`. My Diary only; MUAZZIN untouched.

---

# My Diary — APK 1.0.240 + Web 801 / Pichla Web 800 — USER-CONFIRMED PASS — 2026-12-28

- User explicitly confirmed on **2026-12-28**: installing **APK 1.0.240 over APK 1.0.239: PASS**. On **Check for Update**, the app displayed **APK 1.0.240**, **New Update Web 801**, and **Pichla Update Web 800**: **PASS**. User also confirmed **Phone Test: PASS**. These are user-confirmed device results.
- The New/Pichla selector behavior is now confirmed on the user's phone: **New Update** selects published Web **801**; **Pichla Update** selects the latest previously approved Web **800**. Web 801 is now approved only after this explicit confirmation.
- Live Main `latest.json` was updated: `approvedWebVersion` = **801**, pinned to immutable commit **2bb36eea9a8162428b29ff1312669f1b309c3090**, with SHA-256 **078828eb196ae4b1ef0d15dcb080061a6fdbcac12b4792e5b5cde63baf4724bd**. `previousApprovedWebVersion` = **800**, retaining its immutable URL and SHA-256 **09ed1195865980ce93726061999712f434c9629145af95ce6b5180d0156cc656**.
- APK remains **My Diary 1.0.240 / versionCode 239**, SHA-256 **32bac48f182116cf736080e4a48d058c91ee4bf3a68eecf555fc5e8a9903d945**. Its embedded Web remains **800**; `apkBundledWebVersion` and `apkBundledWebSha256` were intentionally left unchanged. No new APK build or source change was needed for this approval.
- Web 801's immutable-commit file, current Main `web-source/index.html`, and `diary-web/index.html` were verified to have the same Git blob SHA **879b254590d935a1ee899bcb9c29aeb017d4597c**. Candidate Web checksum remains **078828eb196ae4b1ef0d15dcb080061a6fdbcac12b4792e5b5cde63baf4724bd**.
- **APK 1.0.240 over 1.0.239: PASS (user-confirmed). Check for Update APK 1.0.240 + New Web 801 + Pichla Web 800: PASS (user-confirmed). Phone Test: PASS (user-confirmed). Web 801: APPROVED PASS. Previous approved baseline: Web 800.**
- Register-update safety backup branch: `backup/pre-web801-phone-pass-register-update-2026-12-28`. My Diary only; MUAZZIN untouched.

---

# APK 1.0.240 — New Update Web 801 / Pichla Update Web 800 — 2026-12-28 — PUBLISHED; PHONE PASS RECORDED IN APPROVAL ENTRY ABOVE

- User authorized correcting the New Update / Pichla Update selector and building the next APK. Root cause in APK 1.0.239: its selector incorrectly read `approvedWebVersion` for New Update and `previousApprovedWebVersion` for Pichla Update, so it displayed Web 800 / Web 799 while published candidate Web 801 was ignored.
- Corrected only the native selector generator `scripts/add_online_diary_updates.py` and the APK build workflow. **New Update** now reads candidate `webVersion/webUrl/webSha256` (Web **801**, trusted main URL, SHA-256 verified); it is labelled as a new candidate with phone test pending. **Pichla Update** now reads latest approved `approvedWebVersion/approvedWebUrl/approvedWebSha256` (Web **800**, immutable commit URL, SHA-256 verified). Historical `previousApprovedWebVersion` 799 is not used as Pichla. If no newer candidate exists, New Update is disabled.
- Candidate and approved HTML remain in separate cache files (`index-new.html` and `index-approved.html`); each selection retains its separate confirmation, only one Web page is active, and the existing Safe Version recovery and active-file switching safeguards remain unchanged. The selector never changes approval metadata.
- Implementation PR **#1108** merged to Main as commit **12ee23040a05741fd99467366d7704da60512c8a**. The build workflow now targets **My Diary 1.0.240 / versionCode 239** over installed **1.0.239 / versionCode 238**, and fails closed unless candidate Web is newer than the latest approved PASS baseline.
- APK build workflow **#719 / run ID 52258764833: SUCCESS**. Project verification, candidate/approved Web checksum and HTML checks, selector source guard, native source guard, JavaScript validation, debug APK build, signed Release build, signer certificate fingerprint verification, release publication, and artifact uploads all completed successfully. Existing signing certificate SHA-256 fingerprint **23A4E93F3C7911DCE18389EA583548700C6AD6A3759707F1CD222D07E2408B5A** matched.
- Published APK: **My Diary 1.0.240 / versionCode 239**, package `com.personal.diaryapp`, URL **https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.240.apk**, SHA-256 **32bac48f182116cf736080e4a48d058c91ee4bf3a68eecf555fc5e8a9903d945**. `My-Diary-1.0.240.apk` and `My-Diary.apk` were fetched from Main and verified to share Git blob SHA **04f529d9383d5fdb1f1ac25ce17b91aa1a2f1d4c**.
- Live Main `latest.json` was read back after publication: APK versionName **1.0.240**, versionCode **239**, APK SHA-256 matches above; candidate `webVersion` **801** and SHA-256 **078828eb196ae4b1ef0d15dcb080061a6fdbcac12b4792e5b5cde63baf4724bd**; `approvedWebVersion` **800** and SHA-256 **09ed1195865980ce93726061999712f434c9629145af95ce6b5180d0156cc656**; APK-embedded Web remains approved Web **800** with the same checksum; historical previous approved Web remains **799**. Approval metadata was not promoted.
- Main `web-source/index.html` and `diary-web/index.html` remain byte-identical at Git blob SHA **879b254590d935a1ee899bcb9c29aeb017d4597c** (834,451 characters). No Web HTML change was made for this APK task.
- **Build: PASS. Signed Release: PASS. Certificate identity: PASS. Publish/latest.json read-back: PASS. APK and alias blob parity: PASS. New Update Web 801 selector source guard: PASS. Pichla Update Web 800 selector source guard: PASS. Check for Update on user's phone: PENDING. Phone Test: PENDING.** Do not mark Web 801 approved or change `approvedWebVersion` until the user confirms both Check for Update PASS and Phone Test PASS.
- Code safety backup branch before implementation: `backup/pre-apk1240-selector-candidate-fix-2026-12-28`. Register safety backup branch before this entry: `backup/pre-apk1240-selector-register-update-2026-12-28`; backup Register blob SHA **7a1a98fe79e097de672b4da20e63675c6d123e8e** matches the pre-edit Main Register exactly. My Diary only; MUAZZIN untouched.

---

# Web 801 — Sab Notes Label Text 17px — 2026-12-28 — PUBLISHED CANDIDATE / PHONE TEST PENDING

- User requested changing only the **Sab Notes** (“Sab Notes / All Notes”) label text size from **15px to 17px**. Feature commit **6f32dd384e700dd9ed8db70e8b6df83d3580565d** changes only the `font-size` value for `#diaryMyNotesAllNotes` in both `web-source/index.html` and `diary-web/index.html`; no other CSS properties or behavior changed.
- Main source and mirror were fetched after publication and are byte-identical at Git blob SHA **879b254590d935a1ee899bcb9c29aeb017d4597c** (834,451 characters).
- Web-only publisher workflow **#1282 / run ID 52254509355: SUCCESS**. Its log confirms **Prepared web-only update 801** and pushed publish commit **2bb36eea9a8162428b29ff1312669f1b309c3090**. Live Main `latest.json` was read back: candidate `webVersion` **801**, Web SHA-256 **078828eb196ae4b1ef0d15dcb080061a6fdbcac12b4792e5b5cde63baf4724bd**. APK remains **1.0.239 / versionCode 238**; no APK build or native code change was made.
- **Important selector boundary:** current APK 1.0.239 deliberately reads only `approvedWebVersion` for New Update and ignores the unapproved `webVersion` candidate. Therefore it still shows approved Web **800** as New Update and Web **799** as Pichla Update. Do not change `approvedWebVersion` or `previousApprovedWebVersion` until the user has a valid way to test Web 801 and explicitly confirms Check for Update PASS and Phone Test PASS. Web 801 is **published but not approved**; phone test is **PENDING**, not PASS.
- First publisher run **#1281 / run ID 52254330519** repaired the stale candidate checksum while retaining version 800; the subsequent publisher run **#1282** correctly incremented and published candidate 801. No APK or MUAZZIN project changes.
- Register safety backup branch created immediately before this documentation edit: `backup/pre-web801-pending-register-2026-12-28`; its Register blob SHA **e19d87e421ed2eda94ffd260ab7bd06084cc68b2** matches the pre-edit Main Register exactly. My Diary only; MUAZZIN untouched.

---

# My Diary — APK 1.0.239 + New/Pichla Web Selector — 2026-12-28 — APPROVED PASS

- User explicitly confirmed on **2026-12-28**: **APK 1.0.239 over APK 1.0.238: PASS**. In **Check for Update**, APK **1.0.239**, **New Update Web 800**, and **Pichla Update Web 799** all displayed/worked as expected: **PASS**. This is the user's device-test confirmation.
- Requested selector behavior is now verified by the user: **New Update** selects the latest approved PASS Web **800**; **Pichla Update** selects the previous approved PASS Web **799**. Both choices are active and independently use their matching immutable URL and SHA-256. Unapproved/pending candidates are not promoted into either selectable approved slot.
- Implementation PR **#1100** merged to Main as commit **929da6345ce267483adf4249e7741ed870b97b48**. Follow-up PR **#1101** merged the publisher rotation persistence and transient-download retry correction. Follow-up PR **#1102** aligned the build QA guard with the approved Web 800 Diary PIN Tala font size of **15.33px**.
- APK build workflow **#718 / run ID 52156903185: SUCCESS**. Debug build, signed Release configuration, signed APK upload, translation audit upload, and APK upload completed successfully. The release publication step completed **SUCCESS** only after release verification.
- Published APK: **My Diary 1.0.239 / versionCode 238**, package `com.personal.diaryapp`, based on APK **1.0.238 / versionCode 237**. Live Main `latest.json` was read back and advertises the 1.0.239 APK URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.239.apk` and SHA-256 **`8e6e5d2feff13fbafadf7f115550e22fc6a5b642748487095dd49dad10505200`**.
- The APK embeds approved Web **800**, SHA-256 **`09ed1195865980ce93726061999712f434c9629145af95ce6b5180d0156cc656`**. Live Main `latest.json` independently records **approvedWebVersion 800** and **previousApprovedWebVersion 799**, with Web 799 SHA-256 **`7aa7bc5225fe8b031fc3372a242e14d41b0b0fa779a81bac48d170346aec0e51`**. Both Web URLs are pinned to their immutable feature commits.
- **Build: PASS. Signed Release: PASS. Release verification: PASS. Publication/latest.json read-back: PASS. APK artifact upload: PASS. New Update Web 800: PASS (user-confirmed 2026-12-28). Pichla Update Web 799: PASS (user-confirmed 2026-12-28). APK 1.0.239 over 1.0.238: PASS (user-confirmed 2026-12-28). Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28).**
- Register-update safety backup branch: `backup/pre-apk1239-selector-pass-register-update-2026-12-28`, created from Main commit `48d8da425f857049ff7dc2c257abe273798ace03` immediately before this Register edit. Register update branch: `docs/register-apk1239-selector-pass-2026-12-28`. My Diary only; MUAZZIN untouched.

---

# Web 800 — Diary PIN Tala Label 15.33px — 2026-12-27 — APPROVED PASS

- User explicitly confirmed on **2026-12-27**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **800**. This is the user's device-test confirmation.
- Requested change: change only the **🔐 Diary PIN Tala** label font size from **14.33px** to **15.33px**. Its button dimensions, other styling, and behavior remain unchanged. The separate **🔐 Set Diary Lock** label remains **15.33px**.
- Feature PR **#1099** merged to Main as commit **d61f4ceb55214f69cb299f72b0daf2dea7cd4bbd**. The approved Web 800 bytes are pinned to this immutable commit.
- Web-only publisher workflow **#1278 / run ID 52145945817: SUCCESS**. Published Web 800 SHA-256: **09ed1195865980ce93726061999712f434c9629145af95ce6b5180d0156cc656**. Main `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA **f1f6dcee2ef8134515fb4d706592042a3b190d63**.
- Live Main `latest.json` now advertises candidate **Web 800** and approved PASS **Web 800**. `approvedWebUrl` is pinned to the immutable feature commit above and `approvedWebSha256` matches the published Web 800 SHA-256.
- APK remains **1.0.238 / versionCode 237**, unchanged; APK SHA-256 remains **82dfbbff112570be69691169665649085bfc8b167cb7ee06c71c098df8015059**. No APK rebuild was run. Separate MUAZZIN project was not touched.
- Pre-update safety backup branch: `backup/pre-web800-phone-pass-register-update-2026-12-27`.

---

# Web 799 — Set Diary Lock Label 15.33px — 2026-12-27 — APPROVED PASS

- User explicitly confirmed on **2026-12-27**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **799**. This is the user's device-test confirmation.
- Requested change: change only the **🔐 Set Diary Lock** label font size from **14.33px** to **15.33px**. Button dimensions, styling other than the label font size, and all button behavior remain unchanged.
- Feature PR **#1098** merged to Main as commit **2022a72425e786b5a024e88cac10680a52c6bc7f**. The exact approved Web 799 bytes are pinned to this immutable commit.
- Web-only publisher workflow **#1276 / run ID 52144677071: SUCCESS**. Published Web 799 SHA-256: **7aa7bc5225fe8b031fc3372a242e14d41b0b0fa779a81bac48d170346aec0e51**. Main `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA **3c77c6718f401ec97960b5f5516eed4d5003e247**.
- Live Main `latest.json` now advertises candidate **Web 799** and approved PASS **Web 799**. `approvedWebUrl` is pinned to the immutable feature commit above and `approvedWebSha256` matches the publisher-verified Web 799 checksum. Read-back verification is required after this Register update.
- APK remains **My Diary 1.0.238 / versionCode 237**, SHA-256 **82dfbbff112570be69691169665649085bfc8b167cb7ee06c71c098df8015059**; unchanged. No APK build, signing, or native Android changes were made.
- **Publisher: PASS. Source/mirror parity: PASS. Web 799 checksum: PASS. Check for Update: PASS (user-confirmed 2026-12-27). Phone Test: PASS (user-confirmed 2026-12-27). Web 799 is now the latest approved PASS baseline.**
- Register-update safety backup branch: `backup/pre-web799-phone-pass-register-update-2026-12-27`, created from Main immediately before the approval-record update. My Diary only; MUAZZIN untouched.

---

# MY DIARY — CURRENT MASTER STATUS (verified 2026-12-27)

# APK 1.0.238 — New Update / Pichla Update Selector — 2026-12-27 — APPROVED PASS

- User authorized the complete New Update / Pichla Update implementation and requested that work continue through publication and APK readiness without repeated prompts.
- Feature PR **#1096** merged to Main as commit **53e7174576e2df0e005a00fa859056f25939a276**. The release publisher commit is **4e0a77032a050679959e23f60df4b62cbba6c5fc**.
- New native **Check for Update** dialog provides **New Update** and **Pichla Update**, followed by a separate confirmation before applying the chosen Web. Only one Web page is active at a time.
- **New Update** means the newest available candidate from `webVersion`, `webUrl`, and `webSha256`. It is available only when its version is greater than the approved version. **Pichla Update** means the latest user-approved PASS baseline from `approvedWebVersion`, `approvedWebUrl`, and `approvedWebSha256`. Pending, failed, rejected, removed, or rolled-back candidates must never be promoted to Pichla.
- The approved Web URL is pinned to an immutable Git commit so a later change to `main/web-source/index.html` cannot overwrite the Pichla copy. New and approved files are stored separately under `filesDir/diary-web/versions/` as `index-new.html` and `index-approved.html`; the selected bytes are copied to the single active `index.html`. Switching versions does not delete or overwrite the other saved copy.
- Selector state uses the separate `diary_web_version_selection` preferences. The existing Safe Version recovery helpers and `index.html.previous` backup remain independent; the selector does not replace or delete that backup or rewrite Safe Version recovery state. The path handler continues to honor the existing Safe Version fallback flags.
- APK now embeds **approved Web 797** (publisher-verified SHA-256 `3f5ac0527962ff6190ca32d57c83705f5f9673b436454b64b74ace8375d57fd4`). This brings all approved Web changes after the old APK's embedded Web 759 into the APK. The source and mirror remain byte-identical at Git blob SHA **`2414c0ac01c2d818ef84f98acd1396b8d1527ba4`**.
- Live `latest.json` schema now separates candidate, approved baseline, and APK-embedded Web: `webVersion/webUrl/webSha256` = newest candidate; `approvedWebVersion/approvedWebUrl/approvedWebSha256` = latest user-approved PASS; `apkBundledWebVersion/apkBundledWebSha256` = Web embedded in the current APK. Update the approved fields only after the user confirms the required Check for Update and Phone Test PASS. For a new approval, pin the approved URL to the immutable commit containing those exact bytes. A failed or pending candidate must leave the approved fields unchanged.
- Current candidate and approved baseline are both **Web 797**. Therefore **New Update is currently unavailable/disabled** until a newer candidate is published; **Pichla Update** points to approved Web 797. When a future candidate (for example Web 798) is published, New Update will point to that candidate while Pichla remains Web 797 until the user confirms PASS.
- New APK: **My Diary 1.0.238 / versionCode 237**, package `com.personal.diaryapp`. APK SHA-256: **`82dfbbff112570be69691169665649085bfc8b167cb7ee06c71c098df8015059`**. Download URL: `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.238.apk`. Both `My-Diary-1.0.238.apk` and `My-Diary.apk` exist and point to the same Git blob SHA **`7681c9e7b54b441c4d12ffc8428a23394737ddce`** (2,155,574 bytes).
- APK build/release workflow **#715 / run ID 52102191609: SUCCESS**. Approved Web checksum verification, native source checks, Android debug build, signed Release build, existing release-certificate fingerprint verification, publication, and artifact upload all passed. Isolated branch validation workflow **#714 / run ID 52101776413: SUCCESS**. The release artifact was produced only after the isolated build passed.
- Existing 10-option Home Screen Widget baseline, alarms, PINs, notes, photos, saved data, signing identity, and MUAZZIN separation were preserved. No additional widget experiments or unrelated features were introduced.
- User explicitly confirmed on 2026-12-27: **APK 1.0.237 ke upar APK 1.0.238 update PASS; Check for Update displayed APK 1.0.238 and Web 797 PASS; Phone Test PASS.** This is the user's phone-test confirmation; do not infer additional test cases beyond this confirmation.
- **Build: PASS. Signing/certificate: PASS. Publish/latest.json: PASS. APK file and alias: PASS. Approved Web 797 embedded: PASS. Source/mirror parity: PASS. User-confirmed APK update PASS: PASS. Check for Update APK 1.0.238 + Web 797: PASS. Phone Test: PASS (user-confirmed 2026-12-27).**
- Code safety backup branch before implementation: `backup/pre-new-pichla-update-apk-2026-12-27`. Register-update safety backup branch: `backup/pre-new-pichla-apk-register-update-2026-12-27`. My Diary only; MUAZZIN untouched.

---


# Web 798 — My Documents Optional Tafseel Field — 2026-12-27 — APPROVED PASS

- User identified that **My Documents** lacked the optional **Tafseel** field already present in **My Memories**, and requested the Documents field be added while checking and preserving the existing Memories behavior.
- Added an optional `Tafseel` text field to My Documents after Tareekh and before File Chunein. Document details are saved with the record, displayed with the saved document entry, and restored into the field when editing. The existing file remains required for a new document entry and optional when editing an existing entry.
- **My Memories is unchanged:** its existing Naam, Tareekh, Tafseel (optional), Photo Chunein form and its saved-entry actions remain as before. No change to its save/edit, photo, Share, Download, Favourite, Delete, or Open behavior.
- Feature PR **#1097** merged to Main as commit **690d042fe2fbe0f040bbc2a5e4c92cd8db42403b**. Only `web-source/index.html` changed in the feature PR. Pre-edit code safety backup: `backup/pre-documents-details-web797-2026-12-27`.
- Web-only publisher workflow **#1273 / run ID 52112022888: SUCCESS**. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA **`7c1a8402d76d8eaf2cb198ebb1d0743138acb48b` (834,439 characters). Publisher-verified Web 798 SHA-256: **`78b333066312c962e4a3d5ba649983bf2a96b6c3863057eea8f173c636ec15df`.
- Live `latest.json` advertises and approves **Web 798** and **APK remains My Diary 1.0.238 / versionCode 237**, with APK metadata and artifact unchanged. No APK build, signing, native Android, PIN, notes, photos, alarms, backup/restore, or MUAZZIN changes.
- **Publisher: PASS. Source/mirror parity: PASS. Web 798 checksum: PASS. Check for Update: PASS (user-confirmed 2026-12-27). Phone Test: PASS (user-confirmed 2026-12-27). Web 798 is APPROVED PASS and is now the latest approved Web baseline.**
- User explicitly confirmed on **2026-12-27**: **Check for Update: PASS** and **Phone Test: PASS** for Web 798. This records the user's device-test confirmation; it is not represented as an independently witnessed phone session.
- Main `latest.json` was updated after both confirmations: `approvedWebVersion` **798**, `approvedWebUrl` points to immutable feature commit `690d042fe2fbe0f040bbc2a5e4c92cd8db42403b`, and `approvedWebSha256` is **`78b333066312c962e4a3d5ba649983bf2a96b6c3863057eea8f173c636ec15df`**. Candidate `webVersion` remains 798. APK remains 1.0.238 / versionCode 237; APK and bundled Web 797 are unchanged.
- Register safety backup immediately before this approval update: `backup/pre-web798-phone-pass-register-2026-12-27`. My Diary only; MUAZZIN untouched.


# Web 797 — My Documents & My Memories Edit Save Confirmation Text — 2026-12-27 — APPROVED PASS

- User requested changing only the successful save popup text when editing an existing entry in **📁 My Documents** or **📒 My Memories** to exactly **Edit Entry Save ho gai**.
- The shared save handler now checks whether the record is an existing edit in either of these two sections before selecting the success message. New photo/file saves still show **Photo Save Ho Gaya My Diary Me**; new entries without a selected file retain the existing localized **Save ho gaya.** message.
- Only the success-message selection changed (one line in each HTML copy). Save/storage logic, file handling, popup style/duration/close control, existing records/data, other sections, PINs, notes, photos, native Android code, APK artifacts, and MUAZZIN were not changed.
- Safety backup branch before feature edit: `backup/pre-documents-memories-edit-save-text-web796-2026-12-27`. Feature PR **#1095** merged to Main as `b941555dfae0c5fe3be854bfe11218ba629ae203`. Only `web-source/index.html` and `diary-web/index.html` changed; both were verified byte-identical at Git blob SHA `2414c0ac01c2d818ef84f98acd1396b8d1527ba4`.
- Web-only publisher workflow **#1270 / run ID 52094304181: SUCCESS**. Main `latest.json` now advertises **Web 797** with publisher-verified web SHA-256 `3f5ac0527962ff6190ca32d57c83705f5f9673b436454b64b74ace8375d57fd4`. Main source and mirror remain byte-identical; the exact edit confirmation text and existing new-photo confirmation text are both present.
- APK remains **My Diary 1.0.237 / versionCode 236**, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`; unchanged. No APK build, signing, or native Android change was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Manifest Web 797/version/checksum: PASS. Check for Update: PASS (user-confirmed 2026-12-27). Phone Test: PASS (user-confirmed 2026-12-27). Web 797 is APPROVED PASS and is now the latest approved PASS baseline.**
- **User device confirmation received 2026-12-27:** Check for Update PASS; Phone Test PASS. Web 797 is approved for future work as the current PASS baseline.
- Register-update safety backup branch: `backup/pre-web797-register-update-2026-12-27`. My Diary only; MUAZZIN untouched.

---

# Web 796 — Remove Private Locker Notes Filter Dropdown — 2026-12-27 — APPROVED PASS

- User authorized removing only the dropdown directly below the **Private Locker Search** bar: **📚 Sabhi Notes / ⭐ Favourite**. The dropdown UI and its filter-only event/logic were removed. Search continues to search all saved entries by name and entry text. Each entry's **⭐ Favourite** button and saved Favourite state remain unchanged.
- No saved notes/entries, PIN, lock, encryption, recovery, save/edit/delete behavior, photos, bulk actions, other Diary sections, native Android code, APK artifacts, or MUAZZIN project were changed.
- Approved base: Web **795**. Pre-edit code safety backup branch: `backup/pre-private-locker-filter-removal-web795-2026-12-27`. Feature PR **#1094** merged to Main as `0466bf515b56fd0e674b95fe3c9a0ec3f95676b0`. The PR changed only `web-source/index.html` and its mirror `diary-web/index.html`, with 3 additions and 8 deletions in each file. No `viewFilter` or `filterWrap` references remain in the Private Locker entry-rendering section; the Search input handler and per-entry Favourite control remain present.
- Web-only publisher workflow **#1268 / run ID 52092775376: SUCCESS**. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `5814959175561bb423f993d2f3ab507a8dda23af`. Independently computed UTF-8 SHA-256 is `33477f1b4aff3e5b859e0a11098519f1833a01080eef0a6953898028f163bef7`; Main `latest.json` advertises **Web 796** with this exact checksum. Release metadata commit: `7fa7c884a1621d4bc729db609e2c74b663ebc786`.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. No APK build, signing, or native Android change was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Manifest version/checksum: PASS. Check for Update: PASS (user-confirmed 2026-12-27). Phone Test: PASS (user-confirmed 2026-12-27). Web 796 is APPROVED PASS and is now the latest approved baseline.**
- Register-update safety backup branch: `backup/pre-web796-register-update-final-2026-12-27`. My Diary only; MUAZZIN untouched.

---

# Web 795 — Selected Formatting Target Indicator — 2026-12-27 — APPROVED PASS

- User requested a visible indication of which formatting target is selected, so they do not have to remember whether they selected **Naam Ka Design** or **Likhai Ka Design**. User explicitly confirmed on **2026-12-27**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **795**.
- When a target is selected, the shared formatting button displays that target's heading plus a checkmark and selected styling; the indicator remains visible after the panel closes. Selecting the other target updates the indicator accordingly.
- The change is limited to selected-target indication inside `selectDiaryFormatTarget(kind)`. Formatting behavior, B/I/U, size, font, colour, independent formatting state and persistence, photos/image controls, saved data, PINs, notes, other sections, native Android code, and APK artifacts were not changed.
- Approved base: Web **794**. Pre-change code safety backup branch: `backup/pre-format-selection-indicator-web794-2026-12-27`. Feature PR **#1093** merged as commit `2e998c1cdb4bd0433ce3cb1c81e914fa736520ac`; only `web-source/index.html` changed in the feature PR. The release metadata commit is `5e59d23713382d3821a77327760e396f26a6ee02`.
- Web-only publisher workflow **#1267 / run ID 52071959587: SUCCESS**. Main `latest.json` advertises **Web 795** with SHA-256 `aa210872091615ccd1f193a19504ac4016431da1bbcfa525cb8803c1b0ae42b0`. Main `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA `3eefd383f061b5614c699ddd4f98bec5c45b9280` (both 834,892 bytes).
- APK remains **My Diary 1.0.237 / versionCode 236**, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`; unchanged. No APK build, signing, or native Android change was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Manifest version/checksum: PASS. Check for Update: PASS (user-confirmed 2026-12-27). Phone Test: PASS (user-confirmed 2026-12-27). Web 795 is APPROVED PASS and is now the latest approved baseline.**
- Register-update safety backup branch created immediately before this documentation update: `backup/pre-web795-register-update-2026-12-27`. My Diary only; MUAZZIN untouched.

---

- **Latest advertised Web Update: 797 — APPROVED PASS (2026-12-27).** Main latest.json advertises Web 797 with publisher-verified web SHA-256 `3f5ac0527962ff6190ca32d57c83705f5f9673b436454b64b74ace8375d57fd4`. Check for Update: PASS and Phone Test: PASS, both user-confirmed on 2026-12-27.
- **Latest approved PASS baseline: Web 797.** Web 796 and earlier versions remain historical approved PASS entries.
- **Current APK unchanged:** My Diary 1.0.237 / versionCode 236, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. No APK build, signing, or native Android changes.
- **Web 794 scope:** New Note's two formatting toolbars are now accessed through one `✍️ Likhai Design` button and one panel. Inside are separate Cover/Name and Details/Text choices. The original independent formatting controls, cover/detail formatting state, and saved `coverTextFormat` / `detailTextFormat` fields remain intact. The existing **🖼️ Note Cover Photo** and **🖼️ Tafseel ki Photo** controls and image handling remain unchanged.
- Feature PR **#1092** merged as commit **d8528df201fddeaae27e8208bc3e7f47cf9e77fb**. Only `web-source/index.html` changed in the feature PR. Web-only publisher workflow **#1265 / run ID 52067869784: SUCCESS**; publisher commit **ac5dd06fe8fffedfeb7d0f811f32c97d061cbb84** advanced the feed to Web 794 and synchronized the mirror. Source/mirror Git blob SHA: **4d0ebeb62ff54d64ef3d0b9f2c5090646bf84c36** (byte-identical). Published SHA-256 verification: **f128b1d422db13c41d1823dbb18a9b2aa74415bbca5c650603b06ba9b31608a7**.
- Pre-change code safety backup branch: `backup/pre-single-format-panel-web793-2026-12-27`. Register-update safety backup branch: `backup/pre-web794-register-update-2026-12-27`.
- **User device testing: PASS.** User confirmed Check for Update PASS and Phone Test PASS for Web 794 on 2026-12-27.
- My Diary only; MUAZZIN untouched.

- **Web 790 popup-style correction:** In My Documents and My Memories, retain the successful image-download confirmation inside the same existing download-status area. Match the existing green success-toast appearance: dark green gradient, white bold 16px text, 2px light-green border, 14px rounded corners, and shadow; retain the × close control. Keep the slight 4px upward offset. No page overlay, centered popup, or movement outside the status area.
- Feature PR **#1085** merged as commit **0b2e94d5a938a05df4279cef0114cf685c83592c**. Only web-source/index.html and diary-web/index.html changed; both are byte-identical at Git blob SHA **a86c52edffda56e2741e488493f88cb79a9c731a**. One shared helper is used by both Documents and Memories successful-download handlers. Download/save logic, message text, failure messages, and close behavior remain unchanged.
- Pre-change code safety backup branch: `backup/pre-download-popup-style-web789-2026-12-26`. Register safety backup branch: `backup/pre-web790-approved-register-update-2026-12-26`.
- **Web-only publisher workflow #1259 / run ID 51929957286: SUCCESS.** The HTML-bundle publication step completed successfully. Source/mirror equality: PASS. Manifest: Web 790 and SHA-256 verified. APK metadata remains **My Diary 1.0.237 / versionCode 236**, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`, unchanged. No APK build, signing, or native Android changes.
- **Publication and source/mirror/checksum verification: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). Web 790 is APPROVED PASS and is now the latest approved baseline.**
- My Diary only; MUAZZIN untouched.



# Web 793 — My Documents & My Memories Share Status Text Removal — 2026-12-26 — APPROVED PASS

- User requested removing the status text shown after pressing **Share** in **My Documents** and **My Memories** only. The Share button remains and continues to use the existing `DiaryAppActions.shareFile` bridge call with the selected file's data, name, and MIME type. Only the displayed status/error messages from this Share action were suppressed; the existing file-read flow and button disable/re-enable lifecycle remain.
- No other section, button, download/save behavior, storage/data, PIN, notes, photos, Personal Calendar, Smart Reminder, native Android code, APK, or MUAZZIN project was changed.
- Feature PR **#1091** merged as commit **cb8a0f6f5840b15ab4e1f0171f6d215e451121fd**. Only `web-source/index.html` was changed in the feature commit. Live source and mirror are byte-identical at Git blob SHA **8ff21cbf3135905f63afe832b527eab762200dd9**.
- The five Share-action status messages (APK-related fallback, loading, share-menu success, share failure, and file-read failure) have zero occurrences in the published source. The existing `bridge.shareFile(base64,shareName,shareType)` call remains exactly once.
- Pre-change Web 792 safety backup: `backup/web792-before-share-text-change-2026-12-26`. Register-update safety backup branch: `backup/pre-web793-approved-register-update-2026-12-26`.
- Live Main `latest.json` advertises **Web 793** with verified web SHA-256 **0b4096918f225d1558dd8fffcd5cce05299e34c4582364c7774e1c8eb4050e41**. Source/mirror equality: PASS. Advertised checksum verification: PASS.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`; unchanged. No APK build, signing, or native Android changes.
- **Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). Web 793 is APPROVED PASS and is now the latest approved baseline.**
- My Diary only; MUAZZIN untouched.

---

# Web 791 — My Documents & My Memories Choose File Photo Save Confirmation Text — 2026-12-26 — APPROVED PASS

- User requested one exact text change in **My Documents** and **My Memories**: when a photo/file is selected from the mobile device using **Choose File** and the entry is saved, replace the existing success message `Save ho gaya.` with exactly **`Photo Save Ho Gaya My Diary Me`**.
- Scope is limited to the successful save path in those two sections when a file is selected (`kind==='documents'` or `kind==='memories'`, and `f` is present). Entries saved without a selected file continue to use the existing localized `Save ho gaya.` message. Other sections and reminder/calendar messages are unchanged.
- Popup layout, style, duration, buttons, file handling, save/storage logic, saved data, PINs, notes, other sections, native Android code, and APK were not changed.
- Feature PR **#1086** merged as commit **27a37ca796a24d44c8d04abdc0d9a1d2caf75459**. Only `web-source/index.html` and `diary-web/index.html` were changed; after publication they are byte-identical at Git blob SHA **f31838dadf1e1f1fde236dba4f308577dda0c427**. The exact new text occurs once in the shared targeted condition.
- Code safety backup branch: `backup/pre-photo-save-success-text-web790-2026-12-26`. Register safety backup branch created immediately before this Register update: `backup/pre-web791-approved-register-update-2026-12-26`.
- Web-only publisher workflow **#1261 / run ID 51932594332** completed **SUCCESS**. The HTML-bundle publication step completed successfully. Live Main `latest.json` advertises **Web 791** with web SHA-256 **478a7cc6b9e76c7b2e5d3b874cb676869c6dd6b91601dcf6bf2cda423a928844**. Source/mirror equality: PASS.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`; unchanged. No APK build, signing, or native Android changes.
- User explicitly confirmed on **2026-12-26**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **791**. These are user-confirmed device test results.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). Web 791 is APPROVED PASS and is now the latest approved baseline.**
- My Diary only; MUAZZIN untouched.


# Web 790 — My Documents & My Memories Download Popup Style Match — 2026-12-26 — APPROVED PASS

- User asked that the download-success popup use the same polished style as the other success popups. Live source comparison identified the existing green success-toast treatment; the download confirmation now uses a dark green gradient, white bold 16px text, a 2px light-green border, 14px rounded corners, and a visible shadow.
- The popup remains **inside the existing download-status area** in both **My Documents** and **My Memories**. It is not a page overlay or centered popup. The × close control remains; the slight 4px upward offset is retained.
- The shared helper changes only popup/message/close-control presentation. Download/save bridge calls, file handling, message text, failure/error messages, saved files/data, and other functionality remain unchanged.
- Feature PR **#1085** merged as commit **0b2e94d5a938a05df4279cef0114cf685c83592c**. Only web-source/index.html and diary-web/index.html changed; both are byte-identical at Git blob SHA **a86c52edffda56e2741e488493f88cb79a9c731a**.
- Pre-change code safety backup branch: `backup/pre-download-popup-style-web789-2026-12-26`. Register safety backup branch: `backup/pre-web790-approved-register-update-2026-12-26`.
- Web-only publisher workflow **#1259 / run ID 51929957286: SUCCESS**. Live latest.json advertises Web 790 with SHA-256 `aaa706c82c2f1924900e60e353984f0678adb3afe3ebd830b48a0a1e02860d19`. Source/mirror equality and publication checksum verification: PASS. APK remains **1.0.237 / versionCode 236**, unchanged; no APK build or native changes.
- **Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). APPROVED PASS.**
- My Diary only; MUAZZIN untouched.

---

# Web 788 — My Documents & My Memories Inline Download Success Popup — 2026-12-26 — APPROVED PASS

- User authorized showing the successful image-download confirmation in **My Documents** and **My Memories** as a small popup **inside the same existing download-status area**. It must not appear as a page overlay, fixed-position popup, or elsewhere. The popup contains “Photo Downloads/Mobile Mein Save Ho Gayi.” and an **×** close control.
- The implementation uses one shared inline helper, called only on successful image saves in the Documents and Memories download handlers. The close control clears that same status area. Download/save bridge calls, file handling, saved files/data, and all failure/error messages remain unchanged.
- Feature PR **#1083** merged as commit **8ce78c278dd264ad0a318c5d6a978e218d4ebeaf**. Only web-source/index.html and diary-web/index.html changed; both are byte-identical at Git blob SHA **af5e628bb06ac444a9bf9d4e6eb498d2b2549351**.
- Pre-change safety backup branch: **backup/pre-inline-download-popup-web787-2026-12-26**. Register-update safety backup branch: **backup/pre-web788-pending-register-update-2026-12-26**.
- Web-only publisher workflow **#1255 / run ID 51920013970: SUCCESS**. The final live feed was set to **Web 788** and verified with SHA-256 **1041d5ef0b58de4da85bca2d98ac1376361cc41fdb69cf92aa5c1e428d7d13e7**. Live source and mirror are byte-identical. APK metadata remains **1.0.237 / versionCode 236**, unchanged. No APK build, signing, or native Android changes.
- **Publication and source/mirror/checksum verification: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). Web 788 is APPROVED PASS and is now the latest approved baseline.**
- My Diary only; MUAZZIN untouched.


# Web 787 — My Documents & My Memories Download Success Message — 2026-12-26 — APPROVED PASS

- User requested changing only the successful image-download message in **My Documents** and **My Memories** from `Photo Downloads/My Diary mein save ho gayi.` to `Photo Downloads/Mobile Mein Save Ho Gayi.`.
- Exactly the four matching source/mirror string occurrences (two in each HTML file, covering both sections) were replaced. Download/save behavior, native bridge, file names, stored files/data, PINs, notes, photos, alarms, other sections, APK, and MUAZZIN were not changed.
- Pre-edit safety backup branch: `backup/pre-mobile-download-success-text-web786-2026-12-26`. Feature PR **#1082** merged as commit `3938af67ea466c31debf9fbb9b362dd4ec4b91cb`.
- Live `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `59c444a38b51f2b8a47e095e4bd610c6e6948f4e`. Old message occurrence count: 0. New message occurrence count: 2 in each file.
- Web-only publisher workflow **#1253 / run ID 51919004486** completed **SUCCESS**. The publisher verified the HTML bundle and repaired the manifest checksum; the final live feed was then set to Web **787** with SHA-256 `3ca895cc6f6c3197ea21dc1489c8b6d354605884d6dbec705f48ed24248a814a`. APK metadata remains **1.0.237 / versionCode 236**, unchanged. No APK build, signing, or native Android changes.
- **Publication and source/mirror/checksum verification: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). Web 787 is the latest approved PASS baseline and supersedes Web 786.**
- Register-update safety backup branch: `backup/pre-web787-register-update-2026-12-26`. My Diary only; MUAZZIN untouched.

---

# Web 786 — Restore Selected Filename & Match Choose File Button to Edit/Hatayein — 2026-12-26 — APPROVED PASS

- User requested that the Choose File button in My Documents and My Memories match the existing Edit / Hatayein buttons, and that the selected filename reappear after choosing a file. Only the empty native file-input status text remains hidden.
- Exact implementation: the native file input remains in place. Its empty-state text stays hidden; a narrowly scoped change listener reveals the browser-provided selected filename after a file is chosen, and a form-reset listener hides it again. The Choose File pseudo-button now matches the existing action buttons: 13px bold text, 6px × 11px padding, 36px minimum height, 1px #c77 border, 9px radius, and the same pale red gradient.
- No file picker mechanism, save logic, storage, existing saved files/data, PINs, notes, photos, other Diary sections, native Android code, APK, or MUAZZIN project was changed.
- Pre-change code safety backup branch: `backup/pre-web786-file-picker-name-style-2026-12-26`. Feature PR #1081 merged as commit `5911372b8ab0726464e504cda8dab9035186fb76`. Only web-source/index.html and diary-web/index.html changed; live Main copies are byte-identical at Git blob SHA `e3e1e1d93990d0df9d2bfdbff83c5889b747ec58`.
- Live latest.json advertises Web 786 with SHA-256 `74b230f4c0225b5e324ef056c5d40c04bc3241d02a9d19744abcb6e8c44ec51e`. APK metadata remains 1.0.237 / versionCode 236, unchanged.
- **Publisher workflow #1252 / run ID 51912740172: SUCCESS. Source/mirror equality: PASS. Manifest version/hash: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation.**
- Register/feed safety backup branch: `backup/pre-web786-feed-register-update-2026-12-26`. My Diary only; MUAZZIN untouched.

---
# Web 784 — HISTORICAL APPROVED PASS (SUPERSEDED BY WEB 786)

- **Web Update 784 — APPROVED PASS at the time of user confirmation; it remains the latest approved PASS baseline while Web 785 is pending.**
- **Web 784 publisher: SUCCESS.** Workflow #1247 / run ID 51907855919 completed successfully; live source and mirror are byte-identical at Git blob SHA `e0d7da8fc30e75668edeb82dff092714af26d378`; published bundle SHA-256 is `f28e00e85cb54ebbd80a7615bd233b9e71631e7ae1c558b0a72471cc01adf350`.
- **Web 784 change:** removed only the displayed Diya Baaki / Liya Baaki outstanding totals line from My Udhaar Hisab. No entries, amounts, payment records, Save Entry flow, or other calculations/features were changed.
- **Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26).** Web 784 is approved and is the current baseline; it supersedes Web 783.
- **Current APK:** My Diary 1.0.237 / versionCode 236, unchanged; no APK build, signing, or native Android change.
- **Manifest at the time of Web 784 approval:** `latest.json` advertised Web 784 and APK 1.0.237. It has since advanced to Web 785, which is pending user tests.
- **How to read this Register:** entries are arranged newest-to-oldest. A `PASS` written on an older Web means only that version passed at that time; it does **not** mean it is today's active version or may be reused as the starting point. Only the single current approved baseline stated at the top is active.
- **Removed / rejected / failed / rolled-back / quarantined work:** never classify it as PASS or approved merely because an earlier publisher run succeeded, a historical note contains the word PASS, or a previous version once passed. Its final disposition controls: `FAILED`, `NOT APPROVED`, `REJECTED`, `ROLLED BACK`, `REMOVED`, or `QUARANTINED` means **NOT APPROVED / DO NOT USE** unless the user explicitly approves that exact item again.
- **Superseded PASS:** it may remain recorded as a true historical PASS, but it is not the current baseline and must not be copied, restored, or reused automatically.
- **PENDING:** not approved until the user confirms the required tests. Publisher success and source/mirror equality alone are not user approval.
- **Current status authority:** use only the current approved baseline at the top, verify it against live `latest.json`, source and mirror, and ignore stale baseline instructions in historical records. If an item's final disposition is unclear or contradictory, stop and verify it; do not assume PASS.

---

# Web 784 — Remove My Udhaar Hisab Outstanding Totals Line — 2026-12-26 — APPROVED PASS

- User authorized removing only the displayed totals line: `Diya Baaki: ₹[amount] • Liya Baaki: ₹[amount]` from **My Udhaar Hisab**.
- Exact code change: removed the conditional block that calculated and appended the `diary-me-feature-totals` display. The saved entry records, amount values, payment records, payment calculations, Save Entry form/flow, search/filter, and all other features remain unchanged.
- Feature PR **#1079** merged as commit `d056c74673c74abf2c859e4b881e0e82d4573caf`. The PR patch shows only the same five-line display block removed from each of the two mirrored HTML files; no additions.
- Pre-edit safety backup branch: `backup/pre-udhaar-hide-outstanding-text-web783-2026-12-26`. Register-update safety backup branch: `backup/pre-web784-register-update-2026-12-26`.
- Web publisher workflow **#1247 / run ID 51907855919** completed **SUCCESS**. Publisher repaired the stale bundle checksum; the final published source and mirror are byte-identical at Git blob SHA `e0d7da8fc30e75668edeb82dff092714af26d378`, SHA-256 `f28e00e85cb54ebbd80a7615bd233b9e71631e7ae1c558b0a72471cc01adf350`. The manifest was corrected to advertise Web 784 with these verified bytes; APK metadata remains unchanged.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). Web 784 is the current approved PASS baseline and supersedes Web 783.** No APK build, native Android change, or MUAZZIN change.
- My Diary only; MUAZZIN untouched.


---

# Web 783 — Set Diary Lock Text Size Match — 2026-12-26 — APPROVED PASS

- Based on approved Web 782. User requested that **🔐 Set Diary Lock** use the same label size as **🔐 Diary PIN Tala**.
- Added one scoped CSS rule only: `#diaryDiaryMePanel #diaryLockSettingsBtn{font-size:14.33px!important}`. The existing Diary PIN Tala rule remains 14.33px. No button dimensions, styling, lock/PIN behavior, saved data, other features, native Android code, APK, or MUAZZIN project changes.
- Safety backup branch: `backup/pre-set-diary-lock-text-14-33px-web782-2026-12-26`. Feature PR **#1078** merged as commit `20554e1982b75cf57226154db1729e9366b23851`.
- Web publisher workflow **#1245 / run ID 51885278354** completed **SUCCESS**. Source and mirror are byte-identical at Git blob SHA `867f0eaee52396244ce6584ad1ab687aa6a029dd`. Feed advertises Web **783**, SHA-256 `f82ad10da646cd94a4458632d6aff7541b4433dab66a2de4643582dea6df04ce`. APK remains **1.0.237 / versionCode 236**, unchanged.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26).** Web 783 is the current approved PASS baseline and supersedes Web 782.
- My Diary only; MUAZZIN untouched.


# Web 782 — Personal Calendar & Smart Reminder Buttons Match My Kharcha Size — 2026-12-26 — APPROVED PASS

- Exact user-authorized change: make the search-result action buttons in **Personal Calendar** and **Smart Reminder** match the existing **My Kharcha** button sizing: **13px** text, **6px × 11px** padding, and **8px** gap.
- The existing one-line layout and width protection remain: `flex-wrap:nowrap`, `min-width:0`, `max-width:100%`, `box-sizing:border-box`, `flex:0 1 auto`, and `white-space:nowrap`.
- Only the existing scoped CSS block was adjusted in **`web-source/index.html`** and its **`diary-web/index.html`** mirror. No JavaScript, alarm behavior, saved-entry text, card width, search behavior, data, PIN, notes, photos, native Android code, APK, or MUAZZIN project was changed.
- PR **#1077** merged as commit **`1a2507cdcb11e40a1df0e1ef337ea533a01ecca5`**. The change contains only the scoped CSS sizing adjustment in the two web bundle copies.
- Web-only publisher workflow **#1243 / run ID 51882378389** completed **SUCCESS**. Live source and mirror are byte-identical at Git blob SHA **`73f191ab8e4a83790a5211cd15e92308ebc6a315`**. The advertised web SHA-256 is **`9cb4134231e2721fa549db9004619732787d756f09d84934d83063c57bd3b1b1`**.
- Manifest now advertises **Web 782**. APK remains **1.0.237 / versionCode 236**; no APK was built.
- **Publisher workflow: SUCCESS (workflows #1243 and #1244). Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26).**
- **Web 782 is now the current approved PASS baseline and supersedes Web 781.**
- Pre-change safety backup: **`backup/pre-calendar-reminder-kharcha-button-size-2026-12-26`**.
- My Diary only; MUAZZIN untouched.

---

# Web 781 — Personal Calendar & Smart Reminder Search Actions One-Row Layout — 2026-12-25 — APPROVED PASS

- Exact requested change: in **Personal Calendar** and **Smart Reminder** search-result cards, keep **Edit** and **🗑️ Hataayein** on one line rather than allowing the Delete button to wrap below.
- Only the two action buttons were compacted: **12px** text, **6px × 8px** padding, and **6px** gap. The action row remains within the existing card width. Saved-entry text size, card width, search/filter behavior, entry data, alarms, Add/Ringtone controls, and all unrelated features remain unchanged.
- Only the existing scoped Calendar/Reminder action CSS was changed in **`web-source/index.html`** and its mirror **`diary-web/index.html`**. No JavaScript, native Android source, APK, PIN, notes, photos, or other feature was changed.
- Feature PR **#1073** merged successfully as commit **`822f77b03c64c09278235a4449906178dae313c1`**. Its change is limited to the one scoped CSS block in the two web bundle copies.
- Web-only publisher workflow **#1241 / run ID 51818547793** completed **SUCCESS**. Its log confirmed the published mirror already matched source and repaired the advertised checksum. The feed was then corrected to advertise **Web Update 781** (rather than retaining the old Web 780 number), with web SHA-256 **`f9648a076724ecea4eb96b3089bffa5eb11f06032fa510ad73a6e026b091f7d4`**.
- Live source and mirror are byte-identical at Git blob SHA **`3ff6b3fed5cab37a468d8e0c839c3c56dda0841d`**. APK remains **1.0.237 / versionCode 236**, SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**. No APK build, signing, or native Android edit was performed.
- **Publisher workflow: SUCCESS. Source/mirror equality: PASS. Manifest advertises Web 781 and its verified SHA-256. User-confirmed Check for Update: PASS. User-confirmed Phone Test: PASS.**
- Pre-change safety backup: **`backup/pre-calendar-reminder-one-line-actions-web780-2026-12-25`**. Register-update safety backup: **`backup/pre-web781-register-pending-test-2026-12-25`**.
- **Web 781 is now the current approved PASS baseline and supersedes Web 780.**
- My Diary only; MUAZZIN untouched.

---

# Web 781 — Personal Calendar & Smart Reminder Search Actions One-Line Layout — 2026-12-25 — EARLIER PENDING STATE (SUPERSEDED)

- **Status clarification:** This entry records the earlier state before publication. It was superseded by the final Web 781 publication and user-confirmed PASS entry immediately below. It is retained as history, not as the current status.

- User authorized a careful attempt to keep **Edit** and **Hataayein** on one line in both Personal Calendar and Smart Reminder search-result cards, without reducing the saved-entry text size.
- Exact scoped CSS change: the existing Web 780 action row now uses `flex-wrap:nowrap` with a 6px gap; only the Edit/Delete buttons use 12px text and 6px × 8px padding, with labels kept on one line. Saved-entry text, card width, search behavior, list positioning, and other controls remain unchanged.
- PR **#1073** merged to Main as commit `822f77b03c64c09278235a4449906178dae313c1`. The PR diff contains only the same scoped CSS block in `web-source/index.html` and its `diary-web/index.html` mirror. The two live Main files were fetched after merge and verified byte-identical at Git blob SHA `3ff6b3fed5cab37a468d8e0c839c3c56dda0841d` (828,572 characters each). The Web 781 CSS block appears exactly once.
- Pre-change backup branch: `backup/pre-calendar-reminder-one-line-actions-web780-2026-12-25`. Register-update backup branch: `backup/pre-web781-register-pending-publish-2026-12-25`.
- **Publication is not yet verified:** live `latest.json` still advertises Web 780 and its prior SHA-256. Therefore Web 781 is not yet available through Check for Update and must not be treated as published or approved. Current approved PASS baseline remains **Web 780** until publication and the user's Check for Update + Phone Test confirmations.
- APK remains **My Diary 1.0.237 / versionCode 236**; no APK build, signing, metadata change, or native Android edit was performed. My Diary only; MUAZZIN untouched.

---

# Web 780 — Personal Calendar & Smart Reminder Search-Result Delete Button Right-Edge Clipping Fix — 2026-12-25 — APPROVED PASS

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

---

# Web 779 — Private Locker Wrong-PIN Keyboard Focus (Lock ON + Lock OFF) — 2026-12-25 — APPROVED PASS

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

---

# Web 778 — Remaining Private Locker Keyboard-Focus Cases — 2026-12-25 — PUBLISHED / PHONE TEST PENDING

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

---

# Web 777 — Private Locker First Keyboard-Focus Fix — 2026-12-25 — NOT APPROVED

- First web-only focus restoration attempt for Private Locker message popups.
- Source commit: `348dd9caafbd33ca256981b29c3c316d0537db7d`; publisher workflow **#1237 / run ID 51802778477** completed **SUCCESS**.
- Live Web 777 source/mirror were byte-identical at Git blob SHA `28c85e1ddf9625cd1cff6974bfa5b6191e6f3c76`; live `latest.json` advertised webVersion **777** and web SHA-256 `c017230fc4da44bb14bdfa9b4c6c21af344254cfbde88fe6389cb8ec56ed37ef`.
- User's phone feedback identified remaining keyboard-focus failures in multiple Private Locker validation steps. Therefore Web 777 is **not an approved PASS baseline** and must not be used as the current approved state.
- APK remains **1.0.237 / versionCode 236**; no APK or native Android change.

---

# Web 776 — My Kharcha PDF Report Temporary Entry View + Close Control — 2026-12-25 — USER-CONFIRMED PASS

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

---

# Current Approved Baseline — Web 775 — 2026-12-25

- Latest published web version: **775**.
- **Check for Update: PASS (user-confirmed 2026-12-25). Phone Test: PASS (user-confirmed 2026-12-25).**
- Publisher verification: PASS; source/mirror equality: PASS.
- **Web 775 is now the current approved PASS baseline**, superseding Web 774.
- APK remains **1.0.237 / versionCode 236**; APK artifact and SHA-256 are unchanged. No APK build or native Android change was performed.
- My Diary only; MUAZZIN untouched.

---

# Web 775 — My Kharcha Complete Saved-Entry Details — 2026-12-25 — USER-CONFIRMED PASS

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

---

# Web 774 — Kharcha Summary Lines Removed — 2026-12-25 — USER-CONFIRMED PASS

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

---

# Current Approved Baseline — Web 773 — 2026-12-25

- **Last approved version:** Web 773.
- **User-confirmed results:** Check for Update PASS; Phone Test PASS.
- **Current APK:** 1.0.237 / versionCode 236 (unchanged).

---

# Web 773 — Private Locker Save Button Labels — 2026-12-25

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

---

# Web 772 — User Test Confirmation After Live Restore — 2026-12-25

- User explicitly confirmed after the live Web 772 restoration: **Check for Update: PASS** and **Phone Test: PASS**.
- Current live `latest.json` was rechecked: **webVersion 772**, web SHA-256 **dd6c400fe29b97df5b8b853c88e0a7aab4012a6a715b2130d08a9027b934a39a**.
- The Web 772 source and published mirror were verified byte-identical at Git blob SHA **6f1d0cb406cfa01349c974828152d3bb904bf327**. Publisher workflow **#1224 / run ID 51644540393** completed **SUCCESS**.
- APK metadata/artifact remain unchanged: **1.0.237 / versionCode 236**. No APK build or native Android code change was made.
- Register backup branch created before this entry: **backup/pre-web772-phone-pass-register-2026-12-25**.
- This entry records the user's fresh post-restore Check for Update and Phone Test confirmation and supersedes the earlier pending-confirmation note above.
- My Diary only; MUAZZIN untouched.

---

# Web 772 — Live Web Version 772 — 2026-12-25

- Main was restored to the exact previously approved **Web Update 772** bundle. Current live manifest advertises **webVersion 772** and SHA-256 **dd6c400fe29b97df5b8b853c88e0a7aab4012a6a715b2130d08a9027b934a39a**.
- Live `web-source/index.html` and `diary-web/index.html` are byte-identical; both Git blob SHA values are **6f1d0cb406cfa01349c974828152d3bb904bf327** (827,323 characters each).
- Main update commit: `deee9053e1bdeb8888f899e064c8da7d354b29f4`. Previous Main version safely preserved in a backup branch.
- Web publisher workflow **#1224 / run ID 51644540393** completed **SUCCESS**. Its log explicitly confirms: **“SKIP: published mirror and advertised checksum already match source”**; no new web version was generated.
- APK metadata/artifact were left unchanged: **1.0.237 / versionCode 236**. No APK build or native Android edit was performed.
- After the live Web 772 version was restored, the user confirmed: **Check for Update: PASS** and **Phone Test: PASS**.

---

# My Diary — Private Locker Unlock PIN Hint Text — Web Update 772 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for **Web Update 772**.
- Exact requested change, and no other UI change: in the **Private Locker unlock PIN** input, replace the placeholder **`4 digit PIN (purana 6 digit PIN bhi chalega)`** with **`4 digit PIN Dale`**. The other occurrence of the old wording elsewhere was intentionally left unchanged.
- Only the exact Private Locker unlock input was edited in **`web-source/index.html`** and mirrored **`diary-web/index.html`**. Both files were verified identical at Git blob SHA **`6f1d0cb406cfa01349c974828152d3bb904bf327`**. The new placeholder occurs exactly once in the source.
- Main **`latest.json`** advertises **Web Update 772** with web SHA-256 **`dd6c400fe29b97df5b8b853c88e0a7aab4012a6a715b2130d08a9027b934a39a`**. Publisher workflow run **#1216** completed **SUCCESS**; its final verification reported the published mirror and advertised checksum already match the source.
- APK metadata and APK artifact were not changed: **versionCode 236 / versionName 1.0.237**, APK SHA-256 **`ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`**.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed). Phone Test: PASS (user-confirmed).**
- Register safety backup branch created before this update: **`backup/pre-web772-register-update-2026-12-24`**.
- My Diary only; MUAZZIN untouched.

---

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

# My Diary — Private Locker Removal Controls Stay Open — Web Update 770 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for My Diary **Web Update 770**.
- Exact requested corrections in **🔐 Private Locker**:
  - **Pattern Hataayein** is now shown only while a Pattern lock is configured; after successful removal, that control disappears from the settings.
  - **Fingerprint Hataayein** is now shown only while a Fingerprint lock is configured; after successful removal, that control disappears from the settings.
  - After either successful removal, the Private Locker stays open and refreshes its settings in place. It no longer closes and returns the user to the **Me** section.
- The change was limited to `web-source/index.html`. PR **#1062** was merged to Main as commit `740f53f4fedbac3de826579fc5c1014cb9104b65`; the PR changed only that one file (12 additions, 5 deletions). The existing generic external-action completion behavior for unrelated actions was retained.
- Pre-edit safety backup branch: `backup/pre-private-locker-removal-ui-2026-12-24`. Feature branch: `fix/private-locker-removal-stays-open-2026-12-24`.
- Web-only publisher workflow **run ID 51577103720** completed **SUCCESS**. Live Main `latest.json` advertises **Web Update 770**, Web SHA-256 `ecef6e70c84d853a0be61ffb76cf0e37b09596640b237e29cc8c1ef967ad830a`.
- Live Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `e81ce7d81e1e55d699b3a10007c13586f4394033` (both 827,183 characters). The conditional removal controls and in-place removal completion handlers are present in the published source.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. APK metadata and artifact are unchanged. No APK build, signing, or native Android source change was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-24). Phone Test: PASS (user-confirmed 2026-12-24).**
- Fingerprint native-key deletion error reporting remains outside this web-only change; the Android native method was not modified, so this update does not claim to improve native keystore error reporting.
- Register-update safety backup branch created immediately before this Register edit: `backup/pre-web770-register-update-2026-12-24`; its pre-edit Register blob SHA was `652270f98aff5b670840ff80b481a378b9b3cfe1`, verified identical to Main before editing.
- This Register update promotes **Web Update 770** as the current approved Web baseline while retaining APK **1.0.237 / versionCode 236**. My Diary only; MUAZZIN untouched.

---
# My Diary — Alarm Action Buttons Text-Fit Correction — Web Update 769 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for My Diary **Web Update 769**.
- Exact correction in both **📅 Personal Calendar** and **⏰ Smart Reminder**: keep **＋ Add Karein** and **🔔 Ringtone Chunein** side by side while restoring each button wrapper's natural text-based width. The buttons are not forced into equal-width halves.
- The final CSS override `web769-calendar-reminder-text-fit-final` was appended at the absolute end of `web-source/index.html`, after the competing Web 767 CSS, so it wins the final cascade. It applies only to the alarm action row and the Add/ringtone button wrappers.
- The edit-mode **×** button was not targeted or changed. Existing click/cancel behavior, alarm scheduling, ringtone selection, JavaScript, native Android source, saved data, and all other app features were not changed.
- Pre-edit safety backup branch: `backup/pre-web769-cascade-correction-2026-12-24`. Feature branch: `fix/web769-alarm-text-fit-final-cascade-2026-12-24`. Feature PR **#1061** merged to Main as commit `edc00ab690d7234222a2851be693bfa649236571`; the feature change was a CSS-only addition to `web-source/index.html`.
- Web-only publisher workflow **#1204 / run ID 51559403971** completed **SUCCESS**. Live Main `latest.json` advertises **Web Update 769**, Web SHA-256 `480c9b499b2fd09c37952d382801ca05bf800379e339c8f58faefdeb343a9977`.
- Live Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `0f3160fe3b7aaf5405931ff079fb9eb3f93f7e48` (both 826,838 characters). The Web 769 final-cascade CSS block is present.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. APK metadata and artifact are unchanged. **No APK build, signing, or native Android change was performed.**
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-24). Phone Test: PASS (user-confirmed 2026-12-24).**
- Register-update safety backup branch created immediately before this Register edit: `backup/pre-web769-register-update-2026-12-24`, from Main commit `cf266fd24da5446819f4ef4c62aa5eff6645203d`; pre-edit Register blob SHA `38408cdc5388265bacd88fc4a53a4215346d4667`.
- This Register update promotes **Web Update 769** as the current approved Web baseline while retaining APK **1.0.237 / versionCode 236**. My Diary only; MUAZZIN untouched.

---

# My Diary — Alarm Action Buttons Side-by-Side — Web Update 767 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for My Diary **Web Update 767**.
- Exact requested correction in both **📅 Personal Calendar** and **⏰ Smart Reminder**: keep **＋ Add Karein** and **🔔 Ringtone Chunein** side by side on mobile, with their labels allowed to fit/wrap inside the buttons.
- The final CSS override was placed after the existing mobile CSS so the final cascade enforces the side-by-side row. It targets only the alarm action row and its Add/ringtone button wrappers.
- The edit-mode **×** button was not changed: its existing size, position, visibility, and cancel behavior remain unchanged. Ringtone selection, alarm scheduling, saved data, JavaScript, native Android source, and all other app features were not changed.
- Pre-edit safety backup branch: `backup/pre-web766-correction-2026-12-24`. Feature branch: `fix/web767-alarm-buttons-final-css-2026-12-24`. Feature PR **#1059** merged to Main as commit `079c0c08fa30ff7f04f9d0d7e6e950adbd8fa134`; only `web-source/index.html` was changed for the feature.
- Web-only publisher workflow **#1201 / run ID 51548081566** completed **SUCCESS**. Live Main `latest.json` advertises **Web Update 767**, Web SHA-256 `0001e0e46f1b917be24be5880c720658071d1ff83901d03206f799dc61b7c295`.
- Live Main `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA `ad738013f8edefccf630690473b9d882449f9cea` (both 825,024 characters). The Web 767 final CSS override is present at the end of the source.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. APK metadata and artifact are unchanged. **No APK build, signing, or native Android change was performed.**
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-24). Phone Test: PASS (user-confirmed 2026-12-24).**
- Register-update safety backup branch: `backup/pre-web767-register-update-2026-12-24`; its Register blob SHA `eb1fcc97cf8f8119113fb1d843e382965d1c734e` was verified identical to Main immediately before this Register update.
- This Register update promotes **Web Update 767** as the current approved Web baseline while retaining APK **1.0.237 / versionCode 236**. My Diary only; MUAZZIN untouched.

---

# MY DIARY — PERMANENT QUARANTINE BOUNDARY RULE — HISTORICAL / SUPERSEDED — 2026-12-23

**Historical rule only. Its Web 759/770-era baseline and boundary are superseded by the current Master Status block at the top of this Register and the later user-confirmed PASS entries.**

- Any APK, Web Update, source-code change, branch, build artifact, or release attempt that is rejected, failed, rolled back, removed, deleted from the active channel, or explicitly declared wrong by the user is **QUARANTINED**. It is not an approved source, base, candidate, or reference for future implementation.
- Quarantined work must be kept strictly separate from the active My Diary working line. Never cherry-pick, merge, copy, restore, reuse, bundle, or derive code/features from it during ordinary work.
- **Do not inspect or browse quarantined records, branches, commits, APKs, Web bundles, or code during ordinary tasks.** Treat the quarantine boundary as a hard stop: if a path, branch, commit, or artifact is identified as quarantined, stop there and return to the current approved Master PASS.
- Quarantined material may be inspected only when the user explicitly asks to investigate a named historical item, or when the user explicitly authorizes a narrowly defined regression investigation. Inspection is read-only by default and never authorizes reuse or restoration.
- If an unexpected or unapproved change is discovered during a task, stop immediately. Do not continue from that code. Restore the last approved Master PASS and verify it before proceeding.
- The only permitted implementation starting point is the latest user-confirmed Master PASS identified at the top of this Register and verified against live `latest.json`, source, and mirror. If any of those disagree, do not build or publish until reconciled.
- A quarantined item can leave quarantine only if the user explicitly names it and approves its reuse; even then, obtain a fresh scope confirmation and verify it against the current Master PASS before any change. Never infer permission from its presence in GitHub history or backups.
- Keep quarantine records for audit and recovery, but do not surface their names or details in normal task reports. Do not delete Git history merely to enforce this boundary; enforce it by isolation and the no-inspection/no-reuse rule.
- This rule applies to My Diary APKs, Web Updates, source code, mirrors, manifests, workflows, branches, and release artifacts. It does not authorize any MUAZZIN work.

## Historical quarantined rollback point — Smart Reminder investigation — 2026-12-23

- The rollback snapshot branch `rollback/web757-apk-1.0.237-2026-12-23` is retained inside this quarantine boundary. It was created during the rejected Smart Reminder investigation and is not an approved source, base, candidate, or active rollback target.
- Do not inspect, reuse, merge, cherry-pick, restore, or derive any implementation from this branch during ordinary work. It may be inspected only if the user explicitly asks about this named rollback point or authorizes a narrowly defined investigation.
- This is a quarantine record only. It does not alter or supersede the approved **APK 1.0.237 / Web Update 759 Master PASS** and does not change the app source, web source/mirror, or `latest.json`.

**Operational check before every task:** identify the current approved Master PASS; verify its live source/mirror and manifest; create a fresh safety backup; then work only from that approved state. If the active state is uncertain, stop and ask rather than looking through quarantined work.

---

# MY DIARY — CLEAN MASTER PASS RULE — HISTORICAL / SUPERSEDED — 2026-12-23

**Historical baseline at the time this note was written: APK 1.0.237 / versionCode 236 + Web Update 770. This is not the current baseline; later user-confirmed PASS entries supersede it.**

- Treat this current baseline as clean, working, and user-approved. Preserve all its working features and behavior.
- For every new task, implement only the exact new change the user requests. Do not reopen, reuse, reintroduce, or bundle unrelated earlier work.
- Only a new APK/Web Update that the user explicitly confirms PASS may become the next active Master PASS. Until then, retain the previous approved Master PASS as the active baseline.
- The active/current status shown or reported to the user must contain only the latest user-approved Master APK PASS and Master Web PASS, plus any currently requested work and its pending status. Do not present non-approved, superseded, rejected, rolled-back, removed, or deleted attempts as active work or as candidates for future work.
- Do not bring up or refer to superseded/rejected/rolled-back/removed attempts during ordinary My Diary work. Consult archival records only if technically essential to verify a regression or if the user explicitly asks about them; do not restore them.
- Before any edit or build, re-read this rule and verify the live approved APK/Web baseline, `latest.json`, source and mirror, and a fresh safety backup. Compare the proposed change against the approved baseline and confirm that only the requested target is changing.
- Before release, verify build, version, APK/Web checksums, source/mirror consistency, and regression checks. If any unexpected or previously unapproved behavior appears, stop and restore the last approved Master PASS. Never claim Check for Update PASS or Phone Test PASS until the user confirms.
- Keep the Register's active summary current: after the user confirms a new PASS, promote only that exact APK/Web result to Master PASS. Keep any required audit material separate from the active summary and never let it influence future implementation.
- My Diary only. Never touch MUAZZIN unless the user explicitly requests a separate task.

**User's goal:** the already-approved app and web update must remain correct; future work must add only the newly requested change, with no accidental reintroduction or discussion of old removed work.

---

# My Diary — APK 1.0.237 + Web Update 765 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**:
  - **Check for Update: PASS** for My Diary **Web Update 765**.
  - **Phone Test: PASS** for My Diary **Web Update 765**.
- Exact requested UI change completed in both **📅 Personal Calendar** and **⏰ Smart Reminder**:
  - Removed the visible helper text immediately above the **🔔 Ringtone Chunein** button.
  - Hid the visible helper text immediately below the button.
  - Kept both ringtone buttons unchanged.
  - Retained the hidden `diary-me-feature-sound-label` nodes, inputs, ringtone selection callbacks, and stored ringtone-label handling so the existing ringtone selection/state system remains intact.
- Only `web-source/index.html` was changed. PR **#1057** was merged to Main as commit `0c4774c64b312051faf9392a62a976f029a90b6c`; the PR file comparison confirms exactly one file changed, with **4 additions and 4 deletions**.
- Pre-edit safety backup branch: `backup/pre-ringtone-helper-text-2026-12-24`. Register-update safety backup branch: `backup/pre-web765-register-update-2026-12-24`; its Register blob SHA was verified identical to Main immediately before this Register update.
- Web-only publisher workflow **#1197 / run ID 51545440427** completed **SUCCESS** and published Web Update **765**. Release metadata workflow **#1198 / run ID 51545583420** completed **SUCCESS**.
- Live Main `latest.json` advertises Web Update **765**, Web SHA-256: `40cc2102846a3533d585f8d377c345558641e85bef9c769cbbb5c0773ff47a06`.
- Live Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `df788f996776a4ba76bdc931e90a573cb08079f1`.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`; APK URL, APK SHA-256, native Android source, and signing artifacts were not changed. **No APK build or APK update was made.**
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-24). Phone Test: PASS (user-confirmed 2026-12-24).**
- My Diary only; MUAZZIN untouched.

---

# My Diary — APK 1.0.237 + Web Update 759 — Check for Update PASS / Phone Test PASS — 2026-12-22

- User explicitly confirmed on **2026-12-22**:
  - **APK 1.0.236 → APK 1.0.237: PASS.**
  - **Check for Update:** APK **1.0.237** and Web Update **759** delivered successfully over APK **1.0.236** — **PASS**.
  - **Phone Test: PASS.**
- Signed APK **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, was built and published successfully by GitHub Actions run **#705 / run ID 51071799915**. Build job and signed Release configuration, signing-certificate verification, publication, and APK artifact upload completed **SUCCESS**.
- Active Main `latest.json` was re-read after publication and verified to advertise:
  - APK **1.0.237 / versionCode 236**
  - APK URL: `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.237.apk`
  - APK SHA-256: `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`
  - Web Update **759**, Web SHA-256: `b7fc330ff4b87cdaf0867c4bbf6e7c513b89e021ecf43dff692d6c972ee07f8e`
- APK 1.0.237 includes the app-level first-open Android Notification and Exact Alarm permission request and automatic scheduling of saved/restored alarms for **📅 Personal Calendar** and **⏰ Smart Reminder**. The existing permission/scheduling flows inside both sections and saved alarm definitions were retained. User's Phone Test PASS is recorded as user-confirmed; it is not represented as an independently witnessed phone session.
- The APK bundles the exact approved Web Update **759**. The existing Home Screen Widget's original **10 options** were preserved; no additional Widget options or unrelated Widget changes were included. My Diary only; MUAZZIN untouched.
- Pre-edit Register safety backup branch: `backup/pre-apk237-phone-pass-register-2026-12-22`; its Register blob SHA was verified identical to Main immediately before this Register update.
- This is a **Register-only** update after user confirmation. APK, Web source/mirror, and `latest.json` were not modified in this step.

---

# My Diary — NEXT APPROVED PENDING WORK — App-Level Alarm Restore Permissions — 2026-12-22

**This is the exact start instruction for the next My Diary task. When the user sends the SMS below, start from this Register entry directly. Do not ask the user to explain the task again. Before implementation, re-read this Register and verify live Main, latest.json, source/mirror, APK, and create a fresh safety backup.**

## The one approved feature task

### App-level first-open alarm permission request and restore scheduling (Web + APK/native as required)
- After reinstall/restore, on the app's first open, request Android **Notification Permission** and **Exact Alarm Permission** at app level, without requiring the user to open Personal Calendar or Smart Reminder first.
- After the required permissions are granted, automatically re-schedule all previously saved alarms from **both** 📅 Personal Calendar and ⏰ Smart Reminder so they can ring.
- If permission is denied, handle it safely and retry when appropriate; never claim exact alarms can be delivered without the required Android permission.
- Keep the existing permission request and scheduling behavior **inside Personal Calendar and Smart Reminder exactly as it currently works**. Do not replace, weaken, duplicate destructively, or otherwise alter their existing in-section permission systems.
- Preserve backup/restore data and saved alarm definitions. Do not change alarm UI, repeat rules, timing, labels, or unrelated storage.
- Verify whether web code alone can satisfy first-open app-level Android permission prompting. If native Android changes are required, make the minimum native change and bundle the matching approved web bundle into the APK. Do not claim a web-only update can request Android permissions unless verified.
- Include in the same delivery only those already-approved web changes that the live Register explicitly identifies as still needing inclusion in the APK. Do not invent or add any unrelated feature/task.
- Test both sections' existing permission flows and alarm scheduling, including restored alarms, before publishing.

## Strict boundaries
- **Only the app-level alarm permission and restored-alarm scheduling task above is authorized by this pending-work entry.**
- No Home Screen Widget work is included or authorized by this entry.
- Preserve all other existing app functions and UI exactly as they are. No refactoring or cleanup outside this target and any already-approved web changes explicitly recorded as still needing APK inclusion.
- Work only on **My Diary**. Never touch MUAZZIN.
- Web and APK delivery may both be needed: publish the web update and build/update the APK only if native first-open Android permission handling is required. Keep the APK and web bundle versions/checksums consistent. Do not make an APK merely for convenience if the native change is not needed.
- Make a verified backup before edits; use the latest live source, not old Library copies. Run syntax/build/static/regression checks. If any check fails, stop and restore the last verified state. Do not mark Check for Update or Phone Test PASS until the user confirms.

## One-message start command
When the user sends the following SMS, treat it as complete authorization to begin this exact task from this Register entry; no further explanation should be needed:

**"My Diary Register ke NEXT APPROVED PENDING WORK se App-Level Alarm Permission ka kaam shuru karo: App open par Notification + Exact Alarm permission maang kar Personal Calendar aur Smart Reminder ke restored alarms auto-schedule karo. Dono sections ke andar ka existing system aur baaki poori app jaisi hai waisi hi rakhna—sirf ye alarm kaam karo. Register mein jo pehle se approved web changes APK mein shamil karne baqi hain, unko bhi isi delivery mein shamil karo. Web aur zaroorat ke mutabiq APK dono mein shamil karo."**

**Status: COMPLETED — delivered as My Diary APK 1.0.237 / versionCode 236 with Web Update 759. User-confirmed Check for Update PASS and Phone Test PASS on 2026-12-22.** The completed delivery is documented in the Register entry immediately above this pending-work record. Safety backup branch before this Register correction: `backup/pre-apk237-phone-pass-register-2026-12-22`.

---

# My Diary — Smart Reminder Backup/Restore Alarm Fix — Web Update 758 — Check for Update PASS / Phone Test PASS — 2026-12-22

- User clarified the exact difference: Personal Calendar asks for Android notification and exact-alarm permissions when opened; Smart Reminder did not. Smart Reminder normally rings, but its alarms could fail after backup restore or uninstall/reinstall.
- The incomplete Web 757 permission-only change is superseded. The approved Web 756 source was used as the starting state for the Smart Reminder correction; unrelated changes from the Web 757 attempt were not carried forward.
- Corrected only `web-source/index.html`:
  - Smart Reminder opening now retries scheduling of saved reminders through the existing native bridge, allowing its existing permission checks to request notification and exact-alarm access.
  - Scheduling is retried when the app returns from Android permission/settings screens while Smart Reminder remains open.
  - Daily repeating reminders whose stored first timestamp has passed calculate the next future daily occurrence before scheduling.
- Personal Calendar, native Android source, APK, UI styling, storage schema, notes, photos, PIN, and other app features were not changed by this correction.
- Safety backup branch preserving the pre-Web-758 Main state: `backup/pre-web757-restore-to-756-2026-12-21`. Register-update safety backup: `backup/pre-web758-smart-reminder-register-2026-12-21`.
- Feature PR **#1043** merged to Main as commit `2bfdc8a57dbe1f16b98ad96fd806f98228fe6a3e`. Web-only publisher workflow **#1186 / run ID 50798434627** completed **SUCCESS**; publisher reports Web Update **758**, SHA-256 `0e8930c25f3459b92d1ef213b41dec2538c84b70f9251ae3cdbf41925e3cb413`.
- Live Main `latest.json` advertises **webVersion: 758** and the same Web SHA-256. Live Main `web-source/index.html` and `diary-web/index.html` were re-read and verified byte-identical (815,502 characters; Git blob SHA `48b60b805bda9c281c65ce580c73dcb519e5b1c1`). The daily-repeat future-time correction, Smart Reminder open-time rescheduling, and permission-return retry are present in the live source.
- **Web publication and source/mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-22). Phone Test: PASS (user-confirmed 2026-12-22).** The user has confirmed both checks; this records their device test result and does not imply an independently witnessed phone session. Smart Reminder alarm ringing after restore/reinstall is covered by the user's overall Phone Test confirmation.
- APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`. **No APK build, native Android change, signing, or APK publication** was performed.
- My Diary only; MUAZZIN untouched.
# My Diary — Header Hide / Show Outer Trigger Text Size 14px — Web Update 756 — Check for Update PASS / Phone Test PASS — 2026-12-20

- User explicitly confirmed on 2026-12-20: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **756**. This records the user's phone confirmation; it is not represented as an independently witnessed phone session.
- Requested correction: restore only the outer **Header Hide / Show** trigger label to **14px**. The two inner options, **Clock Button** and **Meri Diary Button**, remain **12px**. The inner option sizes were not changed by this correction.
- Corrected source was published by the existing web-only publisher workflow run **#1184 / run ID 50653322255**, completed **SUCCESS**. Trigger commit: `988eb4434e563a7a644cdf005fe0805c3cab2416`.
- Live Main `latest.json` advertises **webVersion: 756** and Web SHA-256 `2ca5d8140e72488de11120a7d0accc5ccc4f48e8132e5ed8038d36f48e038ba3`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical (814,907 characters) at Git blob SHA `dc429e9c414e3b07085edb898085954ef878ebcb`. The corrected outer 14px label and inner 12px options were verified in the published source/mirror.
- **Publication/source-mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-20). Phone Test: PASS (user-confirmed 2026-12-20).**
- APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`, APK SHA-256 `33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9`. **No APK build, native Android change, signing, or APK publication** was performed for Web 756.
- Safety backup branch for this Register-only update: `backup/pre-web756-phone-pass-register-2026-12-20`, created from Main before the Register edit. This step changes only the Master Register; web source, mirror, `latest.json`, APK, and user data are untouched.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Home Screen Widget Dialog Title Text Size 13px — Web Update 753 — Check for Update PASS / Phone Test PASS — 2026-12-20

- User explicitly confirmed on 2026-12-20: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **753**. This records the user's phone confirmation; it is not represented as an independently witnessed phone session.
- Requested change: increase only the **🏠 Home Screen Widget** dialog title text size from **12px to 13px**. The title's other CSS properties, colour, weight, layout, buttons, settings, and functions remain unchanged.
- Feature PR **#1030** merged. The only source CSS value changed by that feature is `font-size:12px` to `font-size:13px` in `.diary-home-widget-head strong`.
- Publisher follow-up PR **#1031** merged to trigger the repository's existing web-only publisher. Workflow run **#1177 / run ID 50609698747** completed **SUCCESS**.
- Live Main `latest.json` advertises **webVersion: 753** and Web SHA-256 `147e795926eaf2313f3b0a30d656988fd98a0adb3c83ac9d6c0c483bb3ef5297`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `9dbfaec1b81703bf7b1840e2f9854e5c4948aa45`; both contain the verified **13px** title rule.
- **Publication/source-mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-20). Phone Test: PASS (user-confirmed 2026-12-20).**
- APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`. **No APK build, native Android change, signing, or APK publication** was performed for Web 753.
- Safety backup branch for this Register update: `backup/pre-web753-phone-pass-register-2026-12-20`, created from Main before the Register edit. This step changes only the Master Register; web source, mirror, `latest.json`, APK, and user data are untouched.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Home Screen Widget Dialog Title — Web Update 752 — Check for Update PASS / Phone Test PASS — 2026-12-20

- User explicitly confirmed on 2026-12-20: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **752**. This records the user's phone confirmation; it is not represented as an independently witnessed phone session.
- Requested change: change only the dialog title opened from the existing **🏠 Home Screen Widget** button in the **Me** panel from **🏠 Home Screen Widget Settings** to exactly **🏠 Home Screen Widget**. The existing button label, styling, colour, layout, buttons, widget settings, and functions remain unchanged.
- Feature PR **#1026** merged; follow-up PRs **#1027** and **#1028** restored the publisher's intended source/mirror difference and triggered the existing web-only publisher path without a visible behavior change.
- Web-only publisher workflow run **#1175 / run ID 50608926656** completed **SUCCESS**. Live Main `latest.json` advertises **webVersion: 752** and Web SHA-256 `4c0c24a2eb4f2de309fb184bc26d377e9ec01a5f1ec521b5297e18e1f3eab983`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `7df62bed136c96128d1c92503391fa4571e1315f`. The new dialog title **🏠 Home Screen Widget** is present; the previous dialog title is no longer used for this dialog.
- **Publication/source-mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-20). Phone Test: PASS (user-confirmed 2026-12-20).**
- APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`, APK SHA-256 `33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9`. **No APK build, native Android change, signing, or APK publication** was performed for Web 752.
- Safety backup branch for this Register-only update: `backup/pre-web752-phone-pass-register-2026-12-20`, created from Main before the Register edit. This step changes only the Master Register; web source, mirror, `latest.json`, APK, and user data are untouched.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Home Screen Widget Button Label — Web Update 751 — Check for Update PASS / Phone Test PASS — 2026-12-20

- User explicitly confirmed on 2026-12-20: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **751**. This records the user's phone confirmation; it is not represented as an independently witnessed phone session.
- Requested change: rename only the **Me** panel button from **🏠 Home Screen Widget Settings** to **🏠 Home Screen Widget**. The existing button position, styling/design, click handler, dialog title, and widget settings behavior remain unchanged; the remaining phrase in the dialog title was intentionally not altered.
- Feature PR **#1022** merged as `d4526dc8ac06d9006de8943fa21219373d9b6ab5`. Publisher-trigger PR **#1023** merged as `d5a5ddba9b913348eed74f54ff8dadce6b7d8aa8`; web publisher commit `6935a8cee6933027f19a522139b665054aeb2d8f` published Web Update **751**.
- Live Main `latest.json` was verified to advertise **webVersion: 751** and Web SHA-256 `eb294d7dcfb95dc4345042c32a46d30635e008a4cb7e65449c8c91aaab6e6850`. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `e3d2102acc370a33d3c38706d749eee079e2ac26`.
- **Publication/source-mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-20). Phone Test: PASS (user-confirmed 2026-12-20).**
- No APK build, native Android change, signing, or APK publication. APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`, APK SHA-256 `33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9`.
- Safety backup branch for this Register-only update: `backup/pre-web751-phone-pass-register-2026-12-20`, created from Main before the Register edit. This step changes only the Master Register; web source, mirror, `latest.json`, APK, and user data are untouched.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Restore Approved Web Update 750 — Check for Update PASS / Phone Test PASS — 2026-12-20

- User explicitly confirmed on 2026-12-20: **Check for Update: PASS** and **Phone Test: PASS** after the direct restoration of **Web Update 750**. This records the user's phone confirmation; it is not represented as an independently witnessed phone session.
- Restored the exact approved Web 750 snapshots in `web-source/index.html` and `diary-web/index.html`; both are byte-identical at Git blob SHA `7fef120d76e444d25e4a0db64456257ddf7bfd37`.
- Main `latest.json` was re-read and verified to advertise **webVersion: 750** and Web SHA-256 `2db843b647c82d49cf4d4379ba4bd5ed13ebc7e27d395f7a9bfb615d7d1a74e0`. The restored bundle includes the approved Language Select Kare card/dropdown styling; no further source change was made during this PASS/register step.
- Restoration PR **#1021** merged as `dee10bd3e67c2889864692eab789e56f235c5fce`.
- APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`, APK SHA-256 `33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9`. **No APK build, native Android change, signing, or APK publication** was performed.
- **Source/mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-20). Phone Test: PASS (user-confirmed 2026-12-20).** No additional phone test is claimed beyond the user's confirmation.
- Safety backup branch before this Register-only cleanup: `backup/pre-web750-rollback-phone-pass-register-2026-12-20`. This step changes only the Master Register; web source, mirror, `latest.json`, APK, and user data are untouched.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Me Panel Language Label — Web Update 747 — Check for Update PASS / Phone Test PASS — 2026-12-19

- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** for Web Update **747** on 2026-12-19. This records the user's phone confirmation; it is not represented as an independently witnessed session.
- Requested change: in **My Diary → Me panel**, change only the Roman-language visible language-selector label to **Language Select Kare**. The actual runtime label is supplied by the Roman language copy object; its value was changed from `Zaban / Language` to `Language Select Kare`. This corrects the earlier static-markup-only attempt, whose label was overwritten by JavaScript at runtime.
- The exact dynamic text change was committed as `b2714bf053339949078c1376944ccb1e824dbebe`. Main `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA `12d7eaa9ee277b8f94add1770f9cc4f5cf860bd3`; the new Roman-language value occurs once in the runtime copy and the old runtime value is absent.
- Web-only publisher workflow run **50511933606** completed **SUCCESS**. Live Main `latest.json` was verified to advertise **webVersion: 747** and Web SHA-256 `ac0641746ea9ac4f97427c8877b034a37be286c160a98893bd6f6f7c5eb668d8`.
- APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`, APK SHA-256 `33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9`. **No APK build, native Android change, signing, or APK publication** was performed for this label change.
- The language selector's options/selection behavior and all other functions were not intentionally changed. My Diary only; MUAZZIN untouched.
- **Web publication/source-mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-19). Phone Test: PASS (user-confirmed 2026-12-19).**
- Safety backup branch before this Register-only update: `backup/pre-language-select-kare-phone-pass-register-2026-12-19`, created from Main before the Register edit.

---

# My Diary — APK 1.0.236 / Web Update 745 — Check for Update PASS / Phone Test PASS — 2026-12-19

- Signed APK **My Diary 1.0.236 / versionCode 235**, package `com.personal.diaryapp`, was built and published successfully by GitHub Actions run **50481805114**. All workflow jobs/steps completed with **success**.
- The APK includes the exact approved live **Web Update 745** bundle. Build guard checked Web SHA-256 `6627aa18137665324077e7eec54621b43a91366bba07affc38fee9064a4aeba0` and the Diary PIN Tala 14.33px CSS rule.
- Live Main `latest.json` now advertises APK version 1.0.236 / code 235 and Web 745. APK SHA-256: `33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9`.
- Signed APK artifact `My-Diary-1.0.236-signed-APK` was downloaded and its contained APK SHA-256 independently recomputed; it matches `latest.json`. GitHub artifact ZIP SHA-256: `737d94bdb5b9d0fa13c0427d1a73c01cf326b4fbaaf59f81c9e17445c92b635c`.
- Web 745 and APK 1.0.236 publication/build verification: **PASS**. User-side update and phone testing: **PASS (user-confirmed 2026-12-19)**. User explicitly confirmed: **APK 1.0.235 se APK 1.0.236 update PASS**; **Check for Update mein APK 1.0.236 aur Web Update 745 PASS**; **Phone Test PASS** (2026-12-19). This records the user's phone confirmation, not an independently witnessed session.
- No web source edits were made for this APK bundling. Main web source and mirror remain the already-approved Web 745 content. Native version bump only as required for this APK release.
- Safety backup branch before this Register-only update: `backup/pre-apk-1.0.236-register-2026-12-19`, based on Main commit `5694ed9b45cacfa7e0328cb5a71b4d2cfd4cb7cb`.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Diary PIN Tala Text Size 14.33px — Web Update 745 — Check for Update PASS / Phone Test PASS — 2026-12-19

# My Diary — Release Number Clarification — Register Cleanup — 2026-12-19

- The **active approved Web Update 745** is the later **Diary PIN Tala button text-size 14.33px** change, confirmed by the user as Check for Update PASS and Phone Test PASS.
- The earlier, withdrawn **PDF experiment also temporarily used the number Web 745**; its follow-up CSS correction was called **Web 746**. Those two old attempts are historical/withdrawn only and are not the active release or part of the live update feed.
- **Do not confuse the two Web 745 records.** The current live `latest.json` advertises the approved PIN-button Web 745. Web 744's separate My Kharcha PDF 16px-bold change remains an earlier user-approved PASS.
- This cleanup clarifies the historical rollback wording only. It does not change application source, mirror, `latest.json`, web version, APK, or any user data. No APK build or web publication.

---


- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** for Web Update **745** on 2026-12-19. This records the user's phone confirmation; it is not represented as an independently witnessed phone session.
- Requested change: set only the **Diary PIN Tala** button text inside the **Me** panel to **14.33px**. The CSS rule is `#diaryDiaryMePanel #diaryDiaryMasterPinBtn{font-size:14.33px!important}`. Button height, colours, padding, position, handlers, PIN behavior, other controls, notes/photos/saved data, and unrelated Diary features were not intentionally changed.
- Feature PR **#1014** merged as `070067d3573906c708aa0bdbfcb2cc34a43cd90a`. The source and published mirror were verified byte-identical after publication; both have Git blob SHA `72e8efd73168136a8b8eed4b45fa35b2c4fd8c61`.
- Live Main `latest.json` advertises **webVersion: 745** and Web SHA-256 `6627aa18137665324077e7eec54621b43a91366bba07affc38fee9064a4aeba0`. The `14.33px!important` rule is present in the live source/mirror.
- This Web 745 publication is the later approved release after the preceding Web 744 restoration entry. **Web 745 is now the active approved web release**; the earlier note that Web 745 was superseded described the intermediate rollback state and is superseded by this entry.
- APK remains My Diary **1.0.235 / versionCode 234**, package `com.personal.diaryapp`. **No APK build, native Android change, signing, or APK publication** was performed.
- **Publication/source-mirror verification: PASS. Check for Update: PASS (user-confirmed 2026-12-19). Phone Test: PASS (user-confirmed 2026-12-19).**
- Register-only documentation update. Safety backup branch for this Register edit: `backup/pre-web745-phone-pass-register-2026-12-19`, created from Main before the edit. Pre-edit Register blob SHA: `a28ab8577bd072721d86f4c646c59c48241b9680`.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Restore Web Update 744 as Active Version — 2026-12-19

- **Historical state at the time of this rollback only:** the then-existing PDF experiment labeled Web 745 and its CSS correction labeled Web 746 were withdrawn from the live update feed. They were not approved releases. This statement does **not** refer to the later, separately published Diary PIN button Web 745 now approved in the entry at the top of this Register.
- Restored the exact Web 744 `web-source/index.html` and `diary-web/index.html` from the verified Web 744 commit. Both use Git blob SHA `01ef2f73e8e1ba6ec34f7293f8af85f21d6ad5d0` and are byte-identical. The recorded Web 744 SHA-256 is `427c3593a492b133f8bd7ee41432d483096aebcc65696272ddeb43eb48677010`.
- Restored `latest.json` to advertise **webVersion 744** and the matching Web 744 SHA-256. Native app identity and APK metadata are unchanged: My Diary `com.personal.diaryapp`, version `1.0.235`, versionCode `234`, APK SHA-256 `378a587a8c054116cc5d1f01aafb17ac4bb752acf6031e9fb33d44b7f983d953`.
- Safety backup branch `backup/pre-rollback-web744-2026-12-19` preserves the complete pre-rollback Main head `d4299b93e6a3ea39fc5275fb7ac4507d8bccbb47` (including Web 745/746 files and records). No history was force-deleted. No APK build, signing, or native changes.
- This rollback restores the update feed and web files only. User must run **Check for Update** and phone-test Web 744 again; no new phone PASS is claimed by this entry.
- My Diary only; MUAZZIN untouched.

---

# My Diary — My Kharcha PDF All Text 16px + Bold — Web Update 744 — Check for Update PASS / Phone Test PASS — 2026-12-19

- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** for Web Update **744** on 2026-12-19. This records the user's device confirmation; it is not represented as an independently witnessed phone session.
- Requested formatting: all text in the **My Kharcha PDF report** is now **16px and bold**. Text that was already bold (including headings, column headings, totals, and important amounts) was left with its existing bold styling; the remaining normal report text was also made bold. The change is scoped to the My Kharcha report preview/print/PDF styles.
- Feature PR **#1010** merged as `423efb1459465234fdb2f8fcbaf0fd9d390d1026`. Only `web-source/index.html` changed in the feature PR; no unrelated application files were changed.
- Safety backup branch: `backup/pre-kharcha-pdf-all16-bold-web743-2026-12-19` preserves the pre-edit Web 743 source/mirror. Its source and mirror were verified against the original Web 743 blob SHA `5420368fcceb9d75b79dbd2424683b97cf02ef30`.
- Web-only publisher workflow **#1150 / run ID `50456227127`** completed **SUCCESS**. Live Main `latest.json` advertises **webVersion: 744** and Web SHA-256 `427c3593a492b133f8bd7ee41432d483096aebcc65696272ddeb43eb48677010`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `01ef2f73e8e1ba6ec34f7293f8af85f21d6ad5d0`. The live manifest, source/mirror equality, and successful publisher job were verified after publication.
- APK remains My Diary **1.0.235 / versionCode 234**, package `com.personal.diaryapp`, APK SHA-256 `378a587a8c054116cc5d1f01aafb17ac4bb752acf6031e9fb33d44b7f983d953`. **No APK build, native Android change, signing, or APK publication** was performed.
- **Publication: PASS. Check for Update: PASS (user-confirmed 2026-12-19). Phone Test: PASS (user-confirmed 2026-12-19).** This entry records the user's explicit phone confirmation.
- Register-only documentation update. Safety backup branch for this Register edit: `backup/pre-web744-phone-pass-register-2026-12-19`, created from Main before the edit. Pre-edit Register blob SHA: `393b67d2b169660fe2558a5812fdf8a7ece6ae79`.
- My Diary only; MUAZZIN untouched.

---

# My Diary — My Kharcha PDF Save — User Phone Test PASS — 2026-12-19

- User re-tested **My Kharcha PDF Save** on the phone after the Web 741 rollback and explicitly reported that it now saves correctly; the earlier **0 B** result seen in the morning is no longer occurring in the user's latest test.
- Record this as **PDF Save: PASS (user-confirmed 2026-12-19)**. This is the user's reported phone result, not an independently witnessed test. No new source change, APK build, or publication was performed for this confirmation.
- The preceding Web 741 rollback entry's note that the 0 B issue remained unresolved is superseded by this later user-confirmed successful save test. Web 741 remains the active web version; APK 1.0.235 remains unchanged.
- Register-only documentation update. My Diary only; MUAZZIN untouched.
- Safety backup branch: `backup/pre-kharcha-pdf-save-pass-register-2026-12-19`, created from Main before this Register edit. Pre-edit Register blob SHA: `133a2c769c9969b47e6077c138aec4f05a103c7f`.

---

# My Diary — Restore Web Update 741 / Roll Back Web 742 — Check for Update PASS / Phone Test PASS — 2026-12-19

- User explicitly confirmed on 2026-12-19: **Check for Update PASS** and **Phone Test PASS** after restoring Web Update **741**. This records the user's device confirmation; it is not represented as an independently witnessed phone session.
- User requested a direct rollback from Web 742 to Web 741 because the My Kharcha PDF still saved as a 0 B file. Web 742's web-only Save PDF loading guard did not resolve the user's reported issue.
- Restored the exact pre-Web742 Web 741 HTML snapshot in both `web-source/index.html` and `diary-web/index.html`. Both paths have Git blob SHA `9f1f1525664b89703506647e8ab0e3e59df2e604`; they are byte-identical.
- Live Main `latest.json` was re-read and verified: `webVersion: 741`, Web 741 SHA-256 `5a621953ca7ac1c584cd0b95c3f7989da5d20ecf35aadc448e4fa0796f0092bd`.
- Rollback commit: `1a8e0ae90edf291567fa112eaf6afcc2ebdcdd10`. Web-only publisher workflow **#1146 / run ID `50436508478`** completed **SUCCESS**. Web742 is removed from the active update feed; its commit remains in Git history for audit and recovery, not destructively deleted.
- Android APK remains **My Diary 1.0.235 / versionCode 234**, package `com.personal.diaryapp`, SHA-256 `378a587a8c054116cc5d1f01aafb17ac4bb752acf6031e9fb33d44b7f983d953`. The APK and its URL are unchanged. **No APK build, native Android change, signing, or APK publication** was performed during this rollback.
- **Rollback publication: PASS. Source/mirror identity: PASS. Check for Update: PASS (user-confirmed 2026-12-19). Phone Test: PASS (user-confirmed 2026-12-19).** The PDF 0 B issue remains unresolved and is deferred for later investigation; no claim is made that the PDF problem is fixed.
- Safety backup branch for this Register update: `backup/pre-web741-rollback-phone-pass-register-2026-12-19`. Pre-edit Register blob SHA: `dab8d09e829229ba2e64ddbf35af11d6e31395c9`.
- Register-only documentation update. My Diary only; MUAZZIN untouched.

---

# My Diary — APK 1.0.235 / Web Update 741 — Check for Update PASS / Phone Test PASS — 2026-12-19

- User explicitly confirmed on 2026-12-19: **APK 1.0.234 se APK 1.0.235 update PASS**, the phone's **Check for Update** delivered **APK 1.0.235** and **Web Update 741**, and **Phone Test PASS**. This records the user's device confirmation; it is not represented as an independently witnessed phone session.
- Approved Android release: **My Diary 1.0.235 / versionCode 234**, package `com.personal.diaryapp`. Previous installed APK: **1.0.234 / versionCode 233**. Release APK SHA-256: `378a587a8c054116cc5d1f01aafb17ac4bb752acf6031e9fb33d44b7f983d953`. APK URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk
- APK release workflow **#695 / run ID `50431992196`** completed SUCCESS; signed release artifact was verified. The APK bundles Web Update **740** at build time.
- The separately delivered live web update is **Web 741**, SHA-256 `5a621953ca7ac1c584cd0b95c3f7989da5d20ecf35aadc448e4fa0796f0092bd`. The Web 741 correction places the file actions in two rows: **Open | Share | Download**, then **Edit | Favourite | Delete**, in both My Memories and My Documents. The Share handler/native bridge remains unchanged. Source and mirror were verified identical; publisher workflow run `50433395902` completed successfully.
- The live Main `latest.json` was re-read before this Register update and advertises `versionName: 1.0.235`, `versionCode: 234`, `webVersion: 741`, package `com.personal.diaryapp`, APK SHA-256 above, and Web 741 SHA-256 above.
- **APK update: PASS (user-confirmed). Check for Update / Web 741: PASS (user-confirmed). Phone Test: PASS (user-confirmed).** This Register entry records the user's confirmation; no further phone test is claimed.
- Register-only documentation update. No application source, APK, web bundle, notes, photos, PINs, saved data, or MUAZZIN project changed in this step. My Diary only.
- Safety backup branch for this Register update: `backup/pre-web741-apk1235-phone-pass-register-2026-12-19`, created from pre-edit Main commit `4c5fe2e0e54fb2f4bca87279e15a1c9ce4c6bfdb`. Pre-edit Register blob SHA: `c7141d9a9c14428bc559704833e92acbd11de55b`.

---

# My Diary — APK 1.0.234 / Web Update 739 — Check for Update PASS / Phone Test PASS — 2026-12-18

- User explicitly confirmed on 2026-12-18: **Check for Update PASS**; the phone found both **APK 1.0.234** and **Web Update 739**, installed the update successfully; **Phone Test PASS**. The user also confirmed APK **1.0.234 updated over APK 1.0.233**. This records the user's device confirmation, not an independently witnessed phone session.
- Approved release: **My Diary 1.0.234 / versionCode 233**, package `com.personal.diaryapp`, with exact approved Web Update **739** embedded. The previous installed APK was **1.0.233 / versionCode 232**.
- Release build workflow **#690 / run ID `50271669337`** completed **SUCCESS**: https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/50271669337
- The APK source check confirmed the Android asset is the exact published Web 739 HTML; Web 739 SHA-256 is `43c468ddf84ce4a185a31eeb75ce595bab2779f6b93355be167a0ee7b09ea5de`. The release signing verification passed and matched the previously approved signing certificate. The signed Release APK artifact and Debug APK artifact were uploaded successfully.
- Live Main `latest.json` was verified after publication: `versionName: 1.0.234`, `versionCode: 233`, `webVersion: 739`, package `com.personal.diaryapp`, APK SHA-256 `dd6c5508cc875a225d68f69efdcd2d03b194f658c8064a056ee85f8cb3910593`, and the Web 739 SHA-256 above. APK download URL: https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk
- APK artifact: `My-Diary-1.0.234-signed-APK` (Actions artifact ID `17216325402`). Build run also uploaded `My-Diary-1.0.234-debug-APK` and the Diary interface text audit.
- Release publish commit: `ed72e0564f6a5f3b45656daf90361a27a5fcd3ea`. The release workflow and source HTML passed; no user data, notes, photos, PINs, package identity, or MUAZZIN project was intentionally changed.
- **Build: PASS. Signing certificate: PASS. Publication: PASS. Check for Update: PASS (user-confirmed). Phone Test: PASS (user-confirmed).** This is a release/register update; no new web feature was introduced. Web 739 remains the current approved web version.
- Safety backup branch for this register-only update: `backup/pre-apk-1.0.234-phone-pass-register-2026-12-18`, created from pre-edit Main commit `ed72e0564f6a5f3b45656daf90361a27a5fcd3ea`. Pre-edit Register blob SHA: `c0a173d6834745bdeff43a66b60d8f858295951d`.
- My Diary only; MUAZZIN untouched.

---

# My Diary — Diary Lock Off PIN Prompt Text — Web Update 739 — Check for Update PASS / Phone Test PASS — 2026-12-18

- User explicitly confirmed on 2026-12-18: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **739**. This records the user's phone confirmation; it is not represented as an independently witnessed phone session.
- Web 739 changes only the prompt shown after tapping **🔓 Diary Lock Band Karein**: `Diary kholne ke liye PIN daalein` is now `Diary Lock Band Karne Ke Liye PIN Daalein`. PIN verification, lock removal, storage, popup styling, other PIN flows, notes/photos/data, and native Android code were not changed.
- Feature PR **#994** merged as `025e8bda7fdaa2e192a84162effe0dcecaa88692`. The single source text expression was changed in `web-source/index.html`; the published mirror is synchronized.
- Web-only publisher workflow **#1141 / run ID `50210237942`** completed **SUCCESS**. Main `latest.json` advertises `webVersion: 739` and web SHA-256 `43c468ddf84ce4a185a31eeb75ce595bab2779f6b93355be167a0ee7b09ea5de`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `82e4230050aff8025d41f38528655a519a97541b`. The expected new prompt text is present in the source.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android change, signing, or release was performed.
- **Publication: PASS. Check for Update: PASS (user-confirmed 2026-12-18). Phone Test: PASS (user-confirmed 2026-12-18).** Register-only update; My Diary only; MUAZZIN untouched.
- Safety backup branch: `backup/pre-web739-phone-pass-register-2026-12-18`; created from pre-edit Main commit `cedc79ab06851b12e7641f97a08e7837848af3fa`. The Register file was fetched from Main before editing (blob SHA `bfd6c0ec43888c1682b8f0771daebb7ec173bd6a`).

---

# My Diary — Web Update 738 — Check for Update PASS / Phone Test PASS — 2026-12-17

- User explicitly confirmed on 2026-12-17: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **738**. This is the user's device confirmation; it is not represented as an independently witnessed phone session.
- Current live Main `latest.json` was verified after the confirmation: `webVersion: 738`, `webSha256: c43b11aa71852020fcc2ac89ead9176205d959b10bf5501db8cc797ec85ba363`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `eba2a50b4a2980bc6dbf21e588956291a79f3eeb` (both 809,973 characters).
- Web-only publisher workflow **#1140 / run ID `50090582903`** completed **SUCCESS**. PR **#991** was merged as `1b8e6778b9fcc31e790d8b2aeb379ff2d4eb5b14`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android change, signing, or release was performed.
- **Current active approved web release: Web 738.** This entry supersedes the earlier Web 737-only active-baseline note below, which described the state before this Web 738 phone confirmation. Future changes must still follow the user's instruction to use Web 737 as the code starting point unless the user explicitly changes that baseline; do not infer that Web 738 is the next development base.
- Register-only update. Pre-edit backup branch: `backup/pre-web738-phone-pass-register-2026-12-17`; the backup Register blob was verified identical to Main before editing. My Diary only; MUAZZIN untouched.

---


# My Diary — Heading Opening Jump Fix — Web Update 738 — 2026-12-17

- User reported that the **Meri Diary heading itself** visibly jumped when opening the Diary, then settled into its saved position. User confirmed the symptom remained when the Clock was hidden; Clock visibility was not the cause.
- Root cause verified in Web 737 source: `setupDiaryHeaderButtonLayout()` called `applyAll()` before the header was attached to `document.body`. For the title, `apply('title')` calculated saved x/y using `head.clientWidth/clientHeight` while those dimensions were zero. After the overlay opened, `refreshDiaryClockSpacerAfterOpen()` re-applied the saved title transform two animation frames later using real dimensions, visibly moving the heading.
- Fixed only the opening-time title visibility/measurement sequence in `web-source/index.html`: if the saved Heading visibility preference is Show, temporarily keep the heading invisible while the overlay gets real dimensions; apply the existing saved title transform after the two-frame layout measurement; then reveal it. If the overlay closes before measurement, restore the user's saved visibility preference. If the user preference is Hide, it remains hidden. Existing saved position/size values are not rewritten.
- Feature PR **#983** merged as `7488529c6a0cc83c842540720cbb5025188b53fe`. Diff review: exactly one file (`web-source/index.html`), 9 additions / 2 deletions. Backup branch: `backup/pre-heading-opening-jump-web737-2026-12-17`. Register backup branch: `backup/register-before-heading-opening-jump-web738-2026-12-17`.
- Static validation: both inline JavaScript blocks parse successfully. All four intended patch assertions passed. The feature does not modify Clock layout logic, Button Set Karein, Header Hide/Show behavior, heading saved-position storage, Heading BG Colour, notes/photos/PIN/data, native Android code, or MUAZZIN.
- Web-only publisher workflow **#1134 / run ID `50060172962`** completed **SUCCESS**. Publisher log confirms Web Update **738**, SHA-256 `1352fd8e233ac398a765a8cf5a3b91f62da16bea5f0097088c19989125870686`; it pushed commit `dd76d24` to Main. Main `latest.json` advertises `webVersion: 738` and the same SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `8827e3f6876ceb2154da5f9ef5d973dc5bca85c4`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK/native build or APK publication. Existing APK SHA remains `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`.
- **Feature merge: PASS. JavaScript syntax: PASS. Publication: PASS (Web 738 live). Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation.** After installing Web 738 through Check for Update, verify the heading does not visibly jump on open; saved heading position/size remains exact after close/reopen; Heading Hide/Show preference still works; Clock visible/hidden and its saved position remain unchanged; Button Set Karein still works for Me/Close/Clock/Heading; Heading BG Colour image zoom/drag/save remains unchanged; ordinary notes/photos and other Diary functions remain intact. Do not mark phone PASS until user confirms.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Heading Image Adjuster Button Fit / Horizontal Drag Fix — Web Update 737 — Feature Merged / Publication PENDING / Check for Update PENDING / Phone Test PENDING — 2026-12-17

- User reported that the four image-adjustment controls overflowed their button widths / wrapped onto two lines, and that horizontal image repositioning did not work.
- Merged feature PR **#982** as `04eb66e43400f0198cb4000afdc91db827fa2d66`. Only `web-source/index.html` changed in the feature PR.
- The four controls (Zoom −, Zoom +, Beech Mein, Set Karein) now use a two-column grid, full-width buttons, and single-line labels with enough room. Image dragging now uses a stable pointer-down origin; when the cover-fit image has no overflow on an axis, dragging automatically increases zoom to 1.15 so horizontal and vertical movement become possible.
- Safety backup branch: `backup/pre-image-drag-button-fit-web736-2026-12-17`. Register backup branch before this status entry: `backup/register-before-image-adjuster-fit-web737-2026-12-17`.
- Both inline JavaScript blocks parse successfully. Reviewed PR diff confirms only the image adjuster controls and drag handler changed.
- **Publication:** Web-only publisher workflow **#1133 / run ID `50048825784`** completed **SUCCESS**. It published Web Update **737**, SHA-256 `b0004e8e0e2190eaaa035de14a6439670d12651cd3de60269a0b985b0d8c62bd`. Main `latest.json` advertises `webVersion: 737` and the same SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `dff404b8dec4fba3f828d0ccc44be65c1b2cac8d`. Publisher log confirms it prepared Web 737 and pushed the mirror and manifest. APK identity and SHA remain unchanged.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK/native code, PINs, notes, photos, other tools, or MUAZZIN changes. No changes to Button Set Karein, Header Hide/Show, Clock, or heading positioning.
- **Feature merge: PASS. JavaScript syntax: PASS. Publication: PASS (Web 737 live). Check for Update: PASS (user-confirmed 2026-12-17). Phone Test: PASS (user-confirmed 2026-12-17).** After Web 737 is properly published, verify all four labels remain on one line, horizontal and vertical drag both work (including at initial zoom), saved position remains after closing/reopening, and previously working Diary functions remain intact.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Heading BG Image Zoom / Position Controls — Web Update 736 — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-17

- User requested that an image added through **🎨 Heading BG Colour → 📷 Mobile se Image Lagayein** can be zoomed in/out and moved left/right/up/down, with the chosen crop retained after closing and reopening Diary. Only this image-setting feature was changed.
- Added a separate image preview/adjuster inside the existing Heading BG Colour panel: **Zoom −**, **Zoom +**, drag the preview to reposition, **Beech Mein**, and **Set Karein**. Zoom and normalized x/y background position are saved in the dedicated localStorage key `diaryHeadingBackgroundImageSettingsV1`; existing image bytes remain in the existing image key. The saved position is reapplied on reopening. Choosing a solid heading colour or **Original Colour** clears the image-specific settings and image background styles.
- No edits to Button Set Karein, Header Hide/Show, Clock, heading text positioning, Diary PIN, notes, photos, entries, saved data, other tools, or native Android code. Only `web-source/index.html` was changed in feature PR #981; the published mirror was deliberately left untouched in the PR so the existing publisher could increment the Web Update and regenerate the mirror/checksum.
- Safety backup branch: `backup/pre-heading-image-position-web735-2026-12-17`. Register backup branch: `backup/register-before-heading-image-position-web736-2026-12-17`. Feature branch: `feature/heading-image-zoom-position-web735-2026-12-17`. PR **#981** merged as `aff4b763a52eb5b6ce1fd4f248dc1175c36857c5`; reviewed diff changed only the intended image feature in the web source.
- Static checks: both inline JavaScript blocks compile successfully. Before publication, feature diff was exactly one file (`web-source/index.html`); after publisher run, Main source and mirror are byte-identical at Git blob SHA `e4932f787aed5d4238be8126f2415c69d79c18e9`.
- Web-only publisher workflow **#1132 / run ID `50045201605`** completed **SUCCESS**. Publisher log reports Web Update **736**, SHA-256 `308e57d877f3885abadf27d5cc62637c8fc17267ccf6d132889fb9a7c741d9d6`. Main `latest.json` advertises `webVersion: 736` and the same SHA-256.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 unchanged `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- **Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation.** On the phone, verify: image upload; zoom in/out; drag left/right/up/down; Set Karein; close/reopen Diary and confirm the exact crop remains; choose a solid colour and Original Colour to confirm the background resets correctly. Also re-check the previously working Button Set Karein positions, Clock and heading hide/show, Me/Close controls, and ordinary Diary notes/photos so this isolated change does not break existing behavior. Do not record device PASS until the user confirms.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Clock Hide / Show Layout Space Fix — Web Update 735 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- User confirmed **Check for Update: PASS** and **Phone Test: PASS** for Web Update 735.
- Web 735 changes only the Clock Hide / Show visibility behavior in `web-source/index.html`: hiding the Clock uses `visibility:hidden` instead of `display:none`, preserving the Clock's original layout space and the Diary heading height; showing it removes the visibility override. This keeps the surrounding layout from shifting when the Clock is hidden.
- Main `latest.json` advertises `webVersion: 735` and SHA-256 `f1f48ed5b8dea3a26d73ffd0c78b5c9282e4e1a78ca532ff48310c0abe7f282e`. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `06367f7196020be616480d697ba5a02f26b22793`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- **Publication: PASS (Web 735 is live in Main `latest.json`). Check for Update: PASS (user-confirmed). Phone Test: PASS (user-confirmed).**
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Note Lock PIN Confirmation Retry — Web Update 734 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- User reported that ordinary Note Lock setup had the same mismatch-confirmation problem previously fixed in Note → Forgot PIN. If the second PIN does not match, closing the `PIN match nahi hai` popup must reopen the same second-PIN prompt and retain the first PIN.
- Fixed only the default Note Lock setup path in `web-source/index.html`: changed the existing retry-helper condition from truthy-only to `retryConfirmationOnMismatch!==false`. Ordinary Note Lock calls (which omit the optional flag) now use the already-existing confirmation retry helper; the Forgot PIN path (explicit `true`) continues using it. Explicit `false`, if ever supplied, retains the original one-attempt behavior.
- The helper retains the first PIN, reopens the same confirmation prompt after `Band Karein`, and saves only after matching confirmation. Closing the confirmation prompt still cancels. Existing PIN digest/salt/hash storage and the one-tap re-lock behavior for an already unlocked note remain unchanged.
- Safety backup branch: `backup/note-lock-confirm-retry-web733-2026-12-17` (created from exact pre-change Web 733 Main). Feature branch: `fix/note-lock-confirm-retry-web733-2026-12-17`. PR **#979** merged as `d31d2b0f638a74bacff6f86543855a70bf460348`; reviewed diff was exactly one condition replacement in `web-source/index.html` (1 addition / 1 deletion). No other file changed in the feature PR.
- Static scope checks confirmed the new default condition is present once, the old condition is absent, ordinary Note Lock calls omit the optional flag and therefore retry, and Forgot PIN continues to pass `true`. The retry helper itself was reused unchanged. The publisher's HTML identity, JSON, size, mirror, and checksum validations passed; this is not a separate full interactive browser or phone test.
- Web-only publisher workflow **#1130 / run ID `50022838069`** completed **SUCCESS**. It published Web Update **734**, SHA-256 `238bd520d05a3e9d581cdb90f633f5cfa11b181d54bd2a41e630662fcf8b94cb`. Main `latest.json` advertises `webVersion: 734` and the same SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `357d1f93b54ffed55e0c296152c51f5f97676e02`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- **Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation.** On the phone, test Note Lock setup: enter one PIN, enter a mismatched confirmation, close `PIN match nahi hai`, confirm the same second-PIN prompt reopens, then enter the matching PIN and verify the note locks/unlocks normally. Also confirm cancel still cancels and the already-working Note → Forgot PIN retry still works.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Note Forgot PIN Confirmation Retry — Web Update 733 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- User reported one issue only in the Note Lock **Forgot PIN** flow: after the temporary recovery PIN is verified and a fresh Note PIN is entered, a mismatched second confirmation showed `PIN match nahi hai`; tapping `Band Karein` ended the process instead of allowing another confirmation attempt.
- Fixed only this Forgot PIN confirmation path in `web-source/index.html`. After a mismatch popup is closed with `Band Karein`, the same confirmation PIN prompt opens again and retains the original first PIN. A matching retry continues through the existing salt/hash storage and completion flow. Closing the confirmation PIN prompt still cancels.
- Ordinary Note Lock setup/re-lock calls continue through the original non-retry behavior. The other Note Forgot PIN verification step, Main Diary PIN, Private Locker, Me-section PIN flows, Smart Reminder, saved notes/photos/data, other UI, and native Android code were not changed. The sole source edit was `web-source/index.html` (25 additions / 11 deletions in the reviewed PR).
- Safety backup branch: `backup/note-forgot-pin-confirm-retry-web732-2026-12-17`. Feature branch: `fix/note-forgot-pin-confirm-retry-web732-2026-12-17`. PR **#978** merged successfully as `c12bf42b49abb1ae3197c5c0cfe93fbe4be7e635`.
- Static JavaScript syntax check: both inline script blocks parse successfully. Static scope checks confirmed exactly one Forgot PIN call uses the retry flag and ordinary Note Lock call sites retain the default path. This is a source/syntax check, not a full interactive browser or phone test.
- Web-only publisher workflow **#1129 / run ID `50014091926`** completed **SUCCESS**. It published Web Update **733**, SHA-256 `5e1616cfe7a05861636668ccc3b5e44d07287b0fa8438cc2ab233a75aec908ab`. Main `latest.json` advertises `webVersion: 733` and the same SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `d87196be7f9c659df01695c5f85931c6fa1b5f0c`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; APK SHA-256 remains `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- **Publication: PASS. Check for Update: PASS. Phone Test: PASS.** User confirmed on 2026-12-17 that Check for Update and phone testing both passed for Web Update 733. This confirms the Note → Forgot PIN mismatch retry behavior on the user's phone.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Me Section PIN Confirmation Retry / Blank Page Fix — Web Update 732 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- User reported that when creating or changing a PIN in the five PIN-protected Me sections, entering a different second PIN caused the section page to become blank/empty. The exact five are **Personal Calendar, My Kharcha, My Udhaar Hisab, My Documents, and My Memories**. Smart Reminder is not PIN-protected by this Me-section mechanism.
- Root cause: the shared Me-section PIN setup helper wrote the mismatch text to the underlying page status and returned immediately after the second-entry dialog closed. The user was left on the empty PIN setup shell with no retry prompt.
- Fixed only the Me-section PIN dialog/setup flow in `web-source/index.html`: the confirmation dialog now displays the exact `PIN match nahi hai` message inside the dialog and reopens for another confirmation attempt. The first PIN remains held for the retry; when the matching second PIN is entered, the existing hash/storage and success callback run unchanged. Closing the confirmation dialog retains the existing cancel behavior.
- Scope verified: `meFeatureProtected(kind)` protects exactly the five sections listed above. No Main Diary PIN, Note Lock, Private Locker, Smart Reminder, PIN hashing/digest iterations, salt generation, localStorage keys/data, recovery, lock/unlock logic, saved entries/photos, other UI, or native Android code was changed. Feature PR **#976** merged as `9b3bd7fc5cd9155d6bd5098422549fbfe6741889`; its diff changes only `web-source/index.html` (10 additions, 4 deletions).
- Safety backup branch: `backup/pre-me-section-pin-confirm-retry-web731-2026-12-17`. Pre-change source and mirror were byte-identical at blob SHA `7b737dae8728856e61160d17269627e26fe67e58`; backup branch preserves the exact pre-change source, mirror, and Web 731 manifest.
- Logic simulation PASS for all five kinds: first PIN `1234`, mismatched confirmation `1235`, then matching retry `1234`. Each flow presented the mismatch message on the retry dialog, stored the original PIN only after the matching retry, and invoked the existing success callback. This is a logic simulation, not a phone/UI test.
- Web-only publisher workflow **#1128 / run ID `50010766349`** completed **SUCCESS**. It published Web Update **732**, SHA-256 `380d365849ced5b47f665aa0dd658d4e2fd3f4073808ca72e14b093849c5529f`. Main `latest.json` advertises `webVersion: 732` and the same SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `a5a7e7c95983c1d516d722fa707a193c417ac944`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, advertised APK SHA-256 unchanged: `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication. Main `latest.json` retained the APK identity and metadata.
- **Publication: PASS. Check for Update: PASS (user-confirmed 2026-12-17). Phone Test: PASS (user-confirmed 2026-12-17).** User confirmed that Check for Update completed successfully and the phone test passed. This closes the pending verification for Web Update 732; retain the tested scope and regression checks documented above.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Exact PIN Confirmation Text (No Full Stop) — Web Update 731 — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-17

- User specified the exact message as `PIN match nahi hai` with no trailing full stop. All six shared Roman-Hindi PIN-confirmation text entries now match exactly, without punctuation.
- Applies to Main Diary PIN setup/recovery and Note Lock PIN setup/recovery; the shared Me-menu section PIN setup/recovery message for Personal Calendar, My Kharcha, My Udhaar Hisab, My Documents, and My Memories; and Private Locker new setup, legacy 4-digit upgrade, Forgot PIN recovery, and Lock ON confirmation.
- No PIN validation, hashing, storage, recovery logic, lock/unlock behavior, UI, input behavior, PIN length, buttons, saved data, other messages, or other features changed. Other language translations remain unchanged.
- Pre-change Web 730 source/mirror blob SHA: `a5d77f0fd9e256b0519e1261d5f74e7c0adcb866`. Safety backup branch: `backup/pre-exact-pin-message-no-period-web730-2026-12-17`. Feature PR #975 merged as `838962b16a33bbaffa392d7ca3a8da366347beb6`.
- Static checks: both JavaScript blocks parse; source and mirror are byte-identical at blob SHA `7b737dae8728856e61160d17269627e26fe67e58`; exactly six exact message entries are present; no full stop and no previous Roman mismatch strings remain. Web-only publisher workflow #1127 / run `49987753263` completed SUCCESS and published Web Update 731 with SHA-256 `5f48b8e99eb98e4b94c883d28ab05e6dbf24763745697b0040f64e8ab21a2d59`. Main `latest.json` advertises Web 731 and this SHA.
- APK remains My Diary 1.0.233 / versionCode 232 / package `com.personal.diaryapp`, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation. Test all PIN setup/Forgot PIN confirmation flows and existing Diary functions before recording device PASS.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---


# My Diary — All PIN Confirmation Messages Unified — Web Update 730 — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-17

- User requested that whenever a PIN is set or recovered and the second PIN entry does not match, every Roman Hindi PIN Lock option show exactly: `PIN match nahi hai.`.
- Updated only the Roman-Hindi mismatch text used by Main Diary PIN setup/recovery and Note Lock PIN setup/recovery; the shared Me-menu section PIN setup/recovery message for Personal Calendar, My Kharcha, My Udhaar Hisab, My Documents, and My Memories; and all four Private Locker confirmation cases (new setup, legacy 4-digit upgrade, Forgot PIN recovery, and Lock ON). The six source text entries cover all these flows; no old Roman mismatch wording remains.
- No PIN validation, hashing, storage, recovery logic, lock/unlock behavior, input behavior, PIN length, UI layout, buttons, saved notes/photos/data, other messages, or other features were changed. Other language translations remain unchanged.
- Pre-change Web 729 source and mirror were byte-identical at blob SHA `bee4b03a99905dde7b594f143325d72df6084ae8`. Safety backup branch: `backup/pre-pin-confirmation-message-unification-web729-2026-12-17`. Feature PR #974 merged as `b4ecc8eb074cd0a7e892bbb676db088ffe8085f2`.
- Static checks: both JavaScript blocks parse; source and mirror are byte-identical at blob SHA `a5d77f0fd9e256b0519e1261d5f74e7c0adcb866`; exactly six unified confirmation-text entries are present; all previous Roman mismatch strings are absent. Web-only publisher workflow #1125 / run `49987321049` completed SUCCESS and published Web Update 730 with SHA-256 `cb09f0e2b5d287896b6fc3e03a3bf60a33ade7bb9dda4baaa4db5894e38e3403`. Main `latest.json` advertises Web 730 and that SHA.
- APK remains My Diary 1.0.233 / versionCode 232 / package `com.personal.diaryapp`, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation. Verify all PIN setup/Forgot PIN confirmation flows and ensure existing Diary functions still work before recording device PASS.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Heading Image Size Popup × Button Separation Fix — Web Update 729 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- User reported that Web 728 still did not look like the expected earlier popup and that the × control appeared against/over the “Image ka perfect size” title. The prior shadow-only restoration did not resolve the visible overlap; do not treat Web 728 as user-approved.
- Compared exact Web 726 and Web 728 source. The popup remains intentionally inline inside the existing 🎨 Heading BG Colour panel, immediately below 📷 Mobile se Image Lagayein; it must not return to the Welcome Screen or a full-screen overlay. The title started too close to the absolutely positioned × control because the inline card retained only 20px top padding.
- In Web 729, changed only two inline style declarations in web-source/index.html: reserve 42px of card top padding so the title begins below the close control; explicitly make the × control a centered, fixed 30×30px flex circle at the card’s top-right with z-index 2. The original gold gradient card, border, radius, and shadow (0 12px 36px #0005) remain. Popup position, Copy behavior, × close/gallery handoff, image picker, image processing, colour controls, and unrelated Diary features are unchanged.
- Pre-change source and mirror were byte-identical at Git blob SHA 397f08cafa2892fd4574315996cbcf3380f62515. Safety backup branch: backup/pre-fix-heading-size-popup-overlap-web728-2026-12-17. Register backup branch: backup/register-before-web729-popup-close-fix-2026-12-17. Feature PR #971 merged as bf11a994b200a29bd864b976053db89ada566b68; its diff contains only the two intended style-line replacements in web-source/index.html.
- Web-only publisher workflow #1123 / run 49961739832 completed SUCCESS. Publisher log reports Web Update 729, SHA-256 e283089510cc4332c93693596e4f61009147b5f42acf13636d6fce6302c3f9ae. Main latest.json advertises webVersion 729 and that exact SHA. Main web-source/index.html and diary-web/index.html are byte-identical at Git blob SHA bee4b03a99905dde7b594f143325d72df6084ae8. Verified the inline panel placement, reserved title space, and explicit × sizing in published source.
- APK remains My Diary 1.0.233 / versionCode 232, package com.personal.diaryapp, APK SHA-256 unchanged: 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, native Android change, signing, or APK release. My Diary only; MUAZZIN untouched.
- User confirmed **Check for Update: PASS** and **Phone Test: PASS** for Web Update 729, including the popup correction. Publication: PASS. All three statuses are now PASS based on the user's phone confirmation.
- Permanent regression reminder: after every new change or fix, re-check previously working Diary features and controls so the new work does not break old working behavior.

---

# My Diary — Button Set Karein Editor Isolation — New Web Update 724 — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-17

- User clarified that tapping ↔ Button Set Karein must open only its own editor; ☷ Header Hide / Show and 🎨 Heading BG Colour are independent controls and must not appear as part of that editor.
- Root cause in verified Web 723: the two independent buttons and their panels were inserted immediately before the Button Set Karein editor. Although their click handlers were independent, their visual placement made them appear grouped with the editor.
- Changed only four DOM insertion anchors in web-source/index.html: moved the Header Hide / Show button/panel and Heading BG Colour button/panel to after the Button Set Karein editor (before the existing Check for Update button). The resulting order is: Button Set Karein → its editor → Header Hide / Show → Heading BG Colour → Check for Update. The editor opener/handler, editor controls, both independent control handlers, and each panel's hidden/expanded behavior remain unchanged.
- This new Web Update 724 was built exclusively from the exact verified Web 723 source; no code or files from the previously removed/problematic Web 724 were used. The pre-edit Web 723 source and mirror were byte-identical at blob SHA a7b2fe11fd5911e8aadbfd1081bef26559fa51aa.
- Safety backup branch: backup/pre-button-set-editor-isolation-web723-2026-12-17 (preserves the exact pre-edit Web 723 source and mirror). Feature branch: fix/button-set-editor-isolation-web723-2026-12-17. Feature PR #960 merged as 86cc05d41af443bbe312fb0f836a8c336d22c2b9; only web-source/index.html changed in the feature merge (4 additions, 4 deletions).
- Static checks PASS: both inline JavaScript blocks parse; expected DOM insertion order is present; the old insertion anchors are absent; the three separate click handlers and hidden-panel CSS remain present. No APK, native Android, PIN, notes, photos, or saved Diary data changed.
- Web-only publisher workflow #1118 / run ID 49896821079 completed SUCCESS and published new Web Update 724 with SHA-256 bd06f89f3183c9bc98fc9082525ebdff2e442ad539a45d8e8f2abedbf68f1888. Post-publish Main latest.json advertises webVersion: 724 and that SHA-256. Main web-source/index.html and diary-web/index.html are byte-identical at Git blob SHA b3dae9449ef165ec76b0b87c807a2086fc9c2f9d. Publisher log confirms the SHA-256 and web-only publication.
- APK remains My Diary 1.0.233 / versionCode 232, package com.personal.diaryapp, APK SHA-256 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, signing, native Android change, or APK publication. My Diary only; MUAZZIN untouched.
- Publication: PASS. Check for Update: PENDING. Phone Test: PENDING. Do not record user-side PASS until the user explicitly confirms the update and tests the Button Set Karein editor plus both independent controls on the phone.

---
# My Diary — Restore Verified Web Update 723 and Remove Web 724 — Check for Update PASS / Phone Test PASS — 2026-12-17

- User requested removal of problematic Web Update 724 and restoration of Web Update 723 only.
- Audited Web 723 against approved Web 722. The exact previously published Web 723 commit `6d355e14596cdf8fada0406a4ef8ceb3deb6522d` differs from Web 722 by exactly one intended line: button label changed from “🎨 Heading Background Colour” to “🎨 Heading BG Colour”. No other source line changed; the Web 723 one-line button label fits the existing button.
- Important archive correction: `web-archive/web-723.html` previously contained an unrelated Header Hide/Show CSS nowrap/overflow change and was NOT the exact published Web 723. Did not activate that archive copy. Replaced it with exact verified bytes from the original published Web 723 commit. Source, mirror, and corrected archive all now share Git blob SHA `a7b2fe11fd5911e8aadbfd1081bef26559fa51aa`.
- Removed `web-archive/web-724.html` from Main. The pre-change state, including the removed Web 724 archive, is preserved on backup branch `backup/pre-restore-web723-remove724-2026-12-17`.
- PR #957 merged to Main as `9b7f8ce65edde88b2052fc670346c2409e92fcb3`. Main `latest.json` now advertises `webVersion: 723` and the previously published Web 723 SHA-256 `675c8852dacf74d92456eb65b65d8c686761d2557682d609d46abc4b7d899f5a`. Post-merge checks: source/mirror byte identity PASS; corrected Web 723 archive matches source PASS; Web 724 archive absent from Main PASS; APK identity/version/hash unchanged.
- APK remains My Diary 1.0.233 / versionCode 232 / package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, PIN, notes, photos, or saved Diary data changed. My Diary only; MUAZZIN untouched.
- This is a restoration of the exact previously published Web 723, not a newly built Web version. User confirmed on 2026-12-17: Check for Update PASS and Phone Test PASS. Register status updated based on the user's phone-test confirmation.
- Rollback/safety branch: `backup/pre-restore-web723-remove724-2026-12-17`.

---

# My Diary — Restore Web Update 722 and Keep Web 723/724 Archived — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-17

- User explicitly requested to make Web Update 722 active again and keep Web Updates 723 and 724 available rather than deleting them. Restored the exact Web 722 HTML from verified PASS commit `d289694ad5790fd39f41288b88259908ba6e85d5` (source/mirror blob SHA `d37f61e5dd856236fed08af680ab97bba4edaad0`; exact Web 722 SHA-256 from its recorded release is `394bce4ff9846842564ddbc7f9a1996f4c8c4dad235b26925381211b0246fcda`).
- PR #955 merged to Main as `020baecc433e723cd3034f05a27bc7f8090590ca`. Post-merge verification confirms Main `latest.json` advertises Web 722 and the recorded matching SHA-256; Main `web-source/index.html` and `diary-web/index.html` are byte-identical at blob SHA `d37f61e5dd856236fed08af680ab97bba4edaad0`. Exact Web 723 and 724 archive blobs remain present and match their pre-rollback versions. This is a direct feed/source restoration, not a new numbered Web release. Check for Update and Phone Test are still pending user confirmation.
- Web 723 and Web 724 are preserved as separate HTML archives at `web-archive/web-723.html` and `web-archive/web-724.html`; they are not deleted. The active `web-source/index.html` and `diary-web/index.html` are both restored to exact Web 722 bytes.
- `latest.json` retains the existing APK identity/version/SHA (`1.0.233`, versionCode `232`, package `com.personal.diaryapp`, APK SHA-256 unchanged) and now advertises Web Update 722 with its matching SHA-256. No APK build, native Android edit, PIN, notes, photos, or saved data was changed. My Diary only; MUAZZIN untouched.
- Pre-change safety branch: `backup/pre-restore-web722-2026-12-17`. Change branch: `restore-web722-keep-723-724-2026-12-17`.
- Publication/Check for Update/Phone Test remain PENDING until merged/published and user confirms the phone result. This is a feed rollback to known Web 722, not a new feature release.

---

# My Diary — Move Header Hide/Show and Heading BG Colour to Bottom of Me Menu — Web Update 724 — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-17

- User requested that “☷ Header Hide / Show” and “🎨 Heading BG Colour” should appear together at the bottom with the other Me-menu buttons, rather than beside/before the “↔ Button Set Karein” editor. Moved both buttons and their existing option panels to the bottom of the Me menu, after the existing “Recently Deleted” button.
- “↔ Button Set Karein” and its editor remain in their original position. Its click handler, controls, save/reset/cancel behavior, and layout logic are unchanged. Both moved controls retain their original labels, styles, event handlers, settings, saved values, hide/show behavior, colour palette, and reset/close behavior. Placement-only change.
- Before editing, read this Master Register and verified Main latest.json: Web Update 723; My Diary APK 1.0.233 / versionCode 232, package com.personal.diaryapp. Main web-source/index.html and diary-web/index.html were byte-identical at Git blob SHA a7b2fe11fd5911e8aadbfd1081bef26559fa51aa.
- Pre-edit safety backup branch: `backup/pre-move-header-controls-to-me-menu-bottom-web723-2026-12-17`. Feature PR #951 merged as `95f397573a2be2e45ace54a1365127f5fc8ce789`. Publisher run #1114 / 49889767403 completed SUCCESS but only repaired the Web 723 checksum; it did not publish Web 724 because source and mirror had both already been updated together. Not counted as publication.
- Publication correction PR #952 restored `diary-web/index.html` to the exact Web 723 safety-backup bytes. Publisher-trigger PR #953 added only an inert HTML comment to the source. Web-only publisher workflow run #1115 / 49890171261 completed SUCCESS and reported Web Update 724, SHA-256 `f480628872b0bb5657a9001ef2dc82236040af432e48ec313638e6d9c4ad04fe`.
- Live Main latest.json advertises `webVersion: 724` and the same SHA-256. Main web-source/index.html and diary-web/index.html are byte-identical at Git blob SHA `014db0f6e83dfa69a5c4c4b875e282e93a15705f`. Verified both controls and their panels are appended after Recently Deleted; old before-editor insertions are absent; Button Set Karein editor insertion remains unchanged.
- APK remains My Diary 1.0.233 / versionCode 232, package com.personal.diaryapp, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- **Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation.** Do not mark device tests PASS until the user confirms Web 724 installs and both controls appear together at the bottom of the Me menu while Button Set Karein and existing functions continue working.
---

# My Diary — Heading BG Colour Button — Web Update 723 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- User requested that the new standalone heading background colour button label fit on **one line** and remain within the existing button width.
- Changed only the visible label from “🎨 Heading Background Colour” to “🎨 Heading BG Colour”. The existing button width, dimensions, placement, palette, colour choices, reset/close actions, event handlers, and colour target remain unchanged.
- Scope audit caught an unrelated Header Hide / Show button CSS addition in the first Web 723 PR. That unrelated CSS was restored to its exact Web 722 state before publication. No other feature, PIN, note, photo, saved data, native Android code, or APK file was changed.
- Pre-edit source backup: `backup/pre-heading-button-one-line-web722-2026-12-17`. Pre-publication register backup: `backup/register-before-web723-publication-2026-12-17`.
- Feature PR **#947** merged as `ef7215ef270199c5fb2042d05a612cdecda061b6`. Its publisher run **1112 / 49884623496** completed SUCCESS but did **not** publish Web 723; its log only repaired the Web 722 checksum. This was not counted as publication.
- Exact-scope publication correction PR **#948** merged as `6d355e14596cdf8fada0406a4ef8ceb3deb6522d`. The corrected Web 723 source was verified to equal the Web 722 safety backup except for the requested button-label replacement. The publisher then detected the source/mirror difference and published the corrected bundle.
- Web-only publisher workflow run **1113 / 49887659617** completed **SUCCESS**. Its log reports **Web Update 723**, SHA-256 `675c8852dacf74d92456eb65b65d8c686761d2557682d609d46abc4b7d899f5a`.
- Live Main `latest.json` now advertises `webVersion: 723` and the same SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `a7b2fe11fd5911e8aadbfd1081bef26559fa51aa`. Verified the new label is present, the old label is absent, and the unrelated Header Hide / Show CSS addition is absent.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, signing, or APK publication.
- **Publication: PASS. Check for Update: PASS — user confirmed 2026-12-17. Phone Test: PASS — user confirmed 2026-12-17.** User confirmed both tests passed for Web Update 723: the update installed through Check for Update, and the new button label stays on one line within its existing width. This records the user's on-device confirmation; the phone session was not independently witnessed here.
- My Diary only; MUAZZIN untouched.
---

# My Diary — Independent Heading Background Colour Button — Web Update 722 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- User requested a **separate standalone button** for changing only the background colour of the existing Meri Diary heading border (Meri Diary heading, Clock, Me, and ×). The new button is labelled “🎨 Heading Background Colour” and is a sibling control in the Me menu, placed after the existing Header Hide / Show section. It is not nested inside any existing button or panel.
- Added 20 selectable named colour gradients. Selecting a colour saves it locally and reapplies it on reload. “Original Colour” restores the original stylesheet background; “Band Karein” closes the palette. The selected colour applies only to the existing `#diaryMyNotesHead` element.
- No changes to the Diary page background, heading text, Clock, Me, ×, heading size/position, Button Set Karein, Header Hide / Show, PINs, notes, photos, saved data, native Android code, or unrelated Diary functions. No APK build or APK publication.
- Before editing, read this Master Register and verified Main `latest.json`: Web Update **721**, My Diary APK **1.0.233 / versionCode 232**, package `com.personal.diaryapp`. Created pre-edit application backup branch `backup/pre-heading-background-colour-web721-2026-12-17`; feature branch `feature/heading-background-colour-web722`.
- Feature PR **#946** merged as `0d4fdf75a90a4c801d3e5dd4a902be850a8a3583`. Web-only publisher workflow run **1111 / 49879453214** completed **SUCCESS** and published Web Update **722**. No APK build was run.
- Live Main `latest.json` advertises `webVersion: 722` and web SHA-256 `394bce4ff9846842564ddbc7f9a1996f4c8c4dad235b26925381211b0246fcda`. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `d37f61e5dd856236fed08af680ab97bba4edaad0`. The published source contains exactly one new standalone button and 20 palette choices.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. My Diary only; MUAZZIN untouched.
- Static scope checks: one independent button; 20 palette choices; colour setter targets only the existing heading element; existing Header Hide / Show and Button Set Karein handlers remain present; no Diary body/page background mutation; source/mirror equality PASS.
- **Check for Update: PASS — user confirmed 2026-12-17. Phone Test: PASS — user confirmed 2026-12-17.** These are the user's device confirmations for Web Update 722; no claim is made that the phone session was independently witnessed here.

---

# My Diary — New Note Save Confirmation Text — Web Update 721 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-17

- Feature PR **#944** (“Show Note Save Ho Gaya for new notes only”) and publisher PR **#945** are merged; web-only publisher workflow run **1110 / 49875552899** completed **SUCCESS**, advancing the feed from Web 720 to Web 721.
- The change shows “Note Save Ho Gaya:” for newly saved Notes only; existing Note edit confirmation remains “Note Badla gaya:”.
- **Check for Update: PASS — user confirmed 2026-12-17. Phone Test: PASS — user confirmed 2026-12-17.** The user clarified that Web 721's PASS confirmation had been overlooked because of a chat limit problem. This is the user's on-device confirmation; the phone session was not independently witnessed here.
- Register backup before this status update: `backup/register-before-web721-phone-pass-2026-12-17`.

---

# My Diary — Meri Diary Heading Hide/Show Size Preservation — Web Update 720 — Publication PASS / Check for Update PASS / Phone Test PASS — 2026-12-16

- User reported that hiding/showing the Meri Diary heading changed its apparent size. Root cause: the Web 719 visibility handler removed the heading from layout with `display:none`, then restored it, allowing layout geometry to be recalculated.
- Changed only the Meri Diary heading visibility behavior: hide now uses `visibility:hidden!important`; show removes only that visibility override. The heading retains its layout box, saved transform/scale, size, position, and existing CSS while hidden. Clock visibility behavior is unchanged.
- Before editing, read the Master Register, verified live Main Web 719 in `latest.json`, and confirmed Main `web-source/index.html` and `diary-web/index.html` were byte-identical at blob SHA `741ddfed2b792b2c7d0f7a88eca148f6ac540efd`. Safety backup branch: `backup/pre-heading-hide-show-size-fix-web719-2026-12-16`.
- Feature PR #941 merged as `0ebf5e361c58bad7f86308b764903fbe07534bc0`. Web-only publisher workflow run **1108 / 49866102562** completed **SUCCESS**.
- Live Main `latest.json` advertises Web Update **720** with SHA-256 `d7495388297350d1370f7b4e88964aac541f4a87eb1dcd1c7b60b4f8b74944c5`. Main source and mirror are byte-identical at Git blob SHA `0bd293985c4cd8fa7057c0a0625fe886cc4726ca`. Verified the live source contains the visibility-only fix and no longer contains the old `display:none` heading hide rule.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android edit, or APK publication. Button Set Karein, Me, × Close, Clock, and unrelated functions were not edited. My Diary only; MUAZZIN untouched.
- Static scope checks: exactly one intended visibility block changed; old display-hide rule removed; visibility hide/show rules present; existing heading transform/scale and CSS preserved; source/mirror equality PASS.
- Publication: PASS. User confirmed **Check for Update PASS** and **Phone Test PASS** on 2026-12-16. User-confirmed device test covers the requested Hide/Show behavior: heading hides/shows without changing size; no additional changes were requested. Clock, Me, × Close, Button Set Karein, and existing Diary functions remain unchanged.
- Rollback: `backup/pre-heading-hide-show-size-fix-web719-2026-12-16`. Register pre-edit backup for this PASS-status update: `backup/register-before-web720-phone-pass-2026-12-16`.

---

# My Diary — Separate Header Hide/Show Button — Web Update 719 — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-16

- User clarified that the Header Hide/Show controls must be in a **separate button directly below** the existing “↔ Button Set Karein” button, not inside its editor. Web Update 718 did not meet that placement requirement and is superseded by this correction.
- Added a separate “☷ Header Hide / Show” button immediately below “↔ Button Set Karein” in the Me menu. Clicking it opens its own panel containing two independent saved switches: Clock Button and Meri Diary Button. Both default to Show.
- Runtime element order is Button Set Karein → separate Header Hide / Show button → its initially hidden options panel → existing Button Set Karein editor. The existing Button Set Karein button, editor, click handler, and layout behavior are unchanged.
- Me and × Close remain permanently visible. Clock and Meri Diary visibility preferences remain independent and persistent. Hiding the Clock also hides its saved-position spacer; showing it reapplies the existing saved Clock layout.
- Before correction, read the Master Register and verified Web 718 Main. Pre-edit safety backup: backup/pre-separate-header-visibility-button-web718-2026-12-16. Register backup: backup/register-before-web719-separate-button-2026-12-16.
- Feature PR #939 merged as e9602cc001c5dd27bcfaa147f508cdc42ffd8dc2. Web-only publisher workflow run 49864528828 completed SUCCESS. No APK build or native Android edit.
- Final Main source and mirror are byte-identical at Git blob SHA 741ddfed2b792b2c7d0f7a88eca148f6ac540efd. Independently calculated UTF-8 SHA-256 is 9b564df826f21d6dd05feaba1409961bf74a997a281741f1461b55b4211164c0, matching live latest.json. Live webVersion is 719.
- APK remains My Diary 1.0.233 / versionCode 232, package com.personal.diaryapp, APK SHA-256 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, native Android change, signing, or APK publication. My Diary only; MUAZZIN untouched.
- Static verification: JavaScript main module parse PASS; source/mirror equality PASS; feed SHA-256 PASS; separate button and panel placement PASS; panel starts hidden and toggles correctly PASS; existing Button Set Karein click handler unchanged PASS; Me and × remain excluded from hide controls.
- Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation. Do not mark device PASS until the user confirms the new separate button appears directly under Button Set Karein, the two switches work independently, Show restores each item, Me and × remain usable, and existing Diary functions remain intact.
- Rollback: restore the pre-correction source/mirror/feed from backup/pre-separate-header-visibility-button-web718-2026-12-16. Pre-register state is preserved in backup/register-before-web719-separate-button-2026-12-16.

---

# My Diary — Clock and Meri Diary Header Hide/Show — Web Update 718 — Publication PASS / Check for Update PENDING / Phone Test PENDING — 2026-12-16

- User requested two separate Hide/Show switches directly below the existing Me → ↔ Button Set Karein control: Clock Button and Meri Diary heading. Both default to Show and each preference is saved independently in local storage. No new page or separate settings button was added.
- Me and × Close remain permanently visible; no hide controls or code changes were added for them. Hiding the Clock also hides its saved-position layout spacer; showing it reapplies the existing saved Clock layout. The Meri Diary heading's existing saved position and size are preserved.
- Before editing, read this Master Register and verified live Main latest.json: Web Update 714, My Diary APK 1.0.233 / versionCode 232, package com.personal.diaryapp. Main web-source/index.html and diary-web/index.html were byte-identical at blob SHA 6f8e7075555bbbf173dc838add023bc83c8b3972.
- Pre-edit safety backup branch: backup/pre-header-hide-show-web714-2026-12-16. Separate pre-register backup branch: backup/register-before-web718-header-visibility-2026-12-16.
- Application diff is limited to 59 added lines in each of the two mirrored HTML files. A direct baseline comparison after removing only the two new insertion blocks reproduces the exact Web 714 source; no existing application code was modified or removed. The feed changes only webVersion, webSha256, and webReleaseNotes.
- Feature PR #937 merged as ecc7d447c8fdee18667305f79cb84eec32edf938. Web-only publisher workflow run 49862655826 completed SUCCESS; no APK build or native Android change was performed.
- Post-publication Main verification: source and mirror are byte-identical at Git blob SHA 931ddc37f6c2d85c64bb635c3ff2de9cab665eea. Independently calculated UTF-8 SHA-256 for both is 5546c1eebd791526422680ded5fe8f646cfd03b373794b910409f2e19ebc5d43, matching live latest.json webSha256. Live feed advertises Web Update 718. Web Updates 715–717 were previously rolled back, so this feature uses the next unused number rather than reusing a withdrawn version number.
- APK remains 1.0.233 / versionCode 232, package com.personal.diaryapp, APK SHA-256 unchanged at 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, native Android edit, signing, or APK publication. My Diary only; MUAZZIN untouched.
- Static checks: main JavaScript module parses successfully; source/mirror equality PASS; exact two-insertion baseline comparison PASS; independent saved preferences PASS; default Show PASS; Me and × excluded from hiding PASS. No automated phone/emulator workflow was available for this web-only change.
- Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation. Do not mark device PASS until the user confirms the update installed and both switches work independently, the hidden items return when set to Show, Me and × remain usable, and existing Diary features remain intact.
- Rollback: restore the exact pre-edit repository state from backup/pre-header-hide-show-web714-2026-12-16; pre-register state is preserved in backup/register-before-web718-header-visibility-2026-12-16.

---

# My Diary — Note Cover Photo Label Rename — Web Update 714 — Check for Update PASS / Phone Test PASS — 2026-12-16

- User requested only this exact visible Roman Urdu label change: “🖼️ Note ka Cover Photo” → “🖼️ Note Cover Photo”.
- Rechecked live Web 713 Main before editing: APK feed was My Diary 1.0.233 / versionCode 232, webVersion 713; web-source/index.html and diary-web/index.html were byte-identical at blob SHA aa49c59e7d121f45dafaabdeaee6405ab923e6ba.
- Created pre-edit safety backup branch: backup/pre-note-cover-label-web713-2026-12-16. Feature PR #927 merged as 0a5a2c5301c0081e90dd18fa710363a63637a952.
- Exact code diff: one label string replaced in each mirrored HTML file; final source and mirror are byte-identical at blob SHA 6f8e7075555bbbf173dc838add023bc83c8b3972. The old label occurs zero times and the new label occurs once in the live Roman Urdu label dictionary. The coverImage key and all photo selection, image processing, editor, save, zoom/position, Share, PIN, notes, and unrelated functions were left unchanged.
- Main latest.json now advertises Web Update 714, web SHA-256 1bad91b07353a830a9b417a57604eae75f1a78ffb2c68cab7e3ee794d7353d6d. Manifest-only publication PR #928 merged as 473094ed40c1456824bd804e51b4a3e561e699e4. Publisher workflow run 1097 / 49806545903 completed SUCCESS; its final verification correctly reported the already-published source, mirror, and checksum were current.
- APK remains My Diary 1.0.233 / versionCode 232, package com.personal.diaryapp, APK SHA-256 unchanged at 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, native Android edit, or MUAZZIN change.
- User explicitly confirmed on 2026-12-16: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **714**. This records the user's on-device confirmation; the phone session was not independently witnessed here. The new “🖼️ Note Cover Photo” label was received and tested by the user.
- **Check for Update: PASS — user confirmed 2026-12-16. Phone Test: PASS — user confirmed 2026-12-16.** Register-only update; no application source, mirror, APK, native Android files, notes/photos, PINs, or saved data changed.
- Register backup before this edit: `backup/register-before-web714-phone-pass-2026-12-16` (backup register blob SHA verified identical to Main before editing).
- Publication: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation. Do not mark device PASS until the user confirms that Web 714 installs and the new label appears while the cover photo function and other Note functions continue working.
- Register backup before this entry: backup/register-before-web714-note-cover-2026-12-16.

---
# My Diary — Welcome Screen Legacy Heading/Logo Flash Fix — Web Update 713 — Check for Update PASS / Phone Test PASS — 2026-12-16

- User explicitly confirmed on 2026-12-16: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **713**. This records the user's on-device confirmation; the phone session was not independently witnessed here.
- User clarified that Web Update 712 did not resolve the issue and Web Update 713 was created as the follow-up. The tested item is the Welcome Screen legacy heading/logo flash fix; the current Welcome screen must remain, and the existing Me → Language Select must remain unchanged.
- Live Main `latest.json` was fetched and verified to advertise `webVersion: 713`. APK feed remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build or release was performed for this register update.
- Main `web-source/index.html` and `diary-web/index.html` were fetched and their Git blob SHAs match: `aa49c59e7d121f45dafaabdeaee6405ab923e6ba`. Live feed `webSha256`: `de1f2b3361c9d80074d619fcd6863c3f584f8096100baecdcd8bd6f1bc30e277`.
- Register-only update after the user's PASS confirmation. Pre-edit backup branch: `backup/register-before-web713-phone-pass-2026-12-16`; the backup copy was fetched and its register blob SHA matched the pre-edit Main file.
- **Check for Update: PASS — user confirmed 2026-12-16. Phone Test: PASS — user confirmed 2026-12-16.** No application source, mirror, APK, native Android files, PINs, notes, photos, or saved data were edited by this register update. My Diary only; MUAZZIN untouched.

---

# My Diary — Welcome Screen First-Paint Flash Fix — Web Update 712 — Publication PASS / Phone Test Pending — 2026-12-16

- User asked to fix the brief flash of the legacy Welcome heading/logo while keeping the current Welcome screen and the Language Select inside the Me button unchanged.
- Confirmed the cause in Web 711: the existing hide selector `.diary-home>.diary-mark,.diary-home>h1,.diary-home>p{display:none!important}` was only in a stylesheet near the end of the HTML, after the Welcome body markup. Added the same selector to the first stylesheet in `<head>`, before the body can paint. The old late rule remains in place; no existing code was deleted.
- The existing Diary entry button, the single `.diary-language` element moved into Me, its select control, `applyDiaryHomeLanguage()`, and all JavaScript are unchanged. The change is exactly 2 added lines in `web-source/index.html`; no other application source or native Android files changed.
- Safety backup branch: `backup/pre-welcome-flash-web711-2026-12-16`. Feature PR **#925** merged to Main as `79a7346320faad592db8529c7eccb5c739f598f0`. Register backup before this entry: `backup/register-before-welcome-flash-web712-2026-12-16`.
- Web-only publisher workflow **#1094 / run ID `49785431012`** completed **SUCCESS**. Published Web Update **712**; publisher SHA-256: `3914e978f2c2e5e0cc09515452e87d17e09bbb4e4747b8c96c552f06c03fe719`. Main `latest.json` advertises `webVersion: 712` and the same checksum. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `9fca1210ac3aa5b8662795450b631ce14a78df73`.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build, native Android change, signing, or release. My Diary only; MUAZZIN untouched.
- **Source diff/static placement check: PASS. Source/mirror/feed/checksum/publisher: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation.** User must verify that reopening Diary no longer flashes the old heading/logo and that the current Welcome button and Me → Language Select still work. Do not record device PASS until the user confirms.

---

# My Diary — Web Update 711 — Clock Date/Time Immediate First Display — Check for Update PASS / Phone Test PASS — 2026-12-15

- User explicitly confirmed on 2026-12-15: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **711**.
- Exact Clock issue fixed: the initial `updateDiaryHeaderClock()` call previously ran while the Diary header was still detached from the document. Its `document.body.contains()` guard returned before filling the time/date, so the first visible update waited for the next one-second interval. The immediate initial call now populates the detached Clock nodes synchronously; the interval retains the document-attachment check and clears itself after the overlay is removed.
- Scope: only the Clock first-update timing in `web-source/index.html`. Clock time/date formatting, timezone, one-second refresh, layout, existing interval cleanup, all other buttons/features, PINs, notes, photos, saved data, and native Android code were preserved. My Diary only; MUAZZIN untouched.
- Safety backup branch: `backup/pre-clock-detached-first-update-web710-2026-12-15`. Feature branch: `fix/clock-initial-update-before-dom-attach-web711-2026-12-15`. PR **#924** merged to Main as `95466515bcb122b5062091d26d2551df2d372d9d`.
- Web-only publisher workflow **#1093 / run ID `49611277784`** completed **SUCCESS**. Publisher commit: `75b6f13`. Publisher log reports Web Update **711** and SHA-256 `0ae10cc0d47871250ef7a15166fb5021a7b8dcddd687be9fe1d75b82881da073`.
- Live Main `latest.json` was verified to advertise `webVersion: 711` and the same `webSha256`. Main `web-source/index.html` and `diary-web/index.html` are byte-for-byte identical at Git blob SHA `f4569f2fb0f5653fb98e062c77bbff4e1b46268b`. Publisher log confirms it copied the source to the mirror, updated the feed, and pushed successfully.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native Android change, signing, or release was performed.**
- **Check for Update: PASS — user confirmed 2026-12-15. Phone Test: PASS — user confirmed 2026-12-15.** Register-only documentation update after user confirmation.
- Register safety backup before this edit: `backup/register-before-web711-phone-pass-2026-12-15`.

---

# My Diary — Web Update 708 — Clock First-Paint Height Reserve — Phone Test Pending — 2026-12-15

- Correction to the earlier Web 707 entry: the Clock fix itself was merged in PR **#916** as commit `417b6161a0279a89a4b0700c931331d2c752df28`. That merge triggered the normal web publisher. I then unnecessarily merged a second publisher-trigger PR **#917** (`a2c7b1eae61bd8ffbae6968519dd025f22d3892f`), which triggered the publisher again and incremented the manifest from Web 707 to **Web 708**. This duplicate trigger was unnecessary and was my process error.
- Publisher commit `adb54d83274319ee976cd9fd9da31980583a44a0` changed the feed from Web 707 to Web 708 and synchronized the mirror. It did not add another app feature or a second Clock code change. Current live Main `latest.json` advertises `webVersion: 708` and `webSha256: a1e4bd7b6c763183e7ae8836606b62a3894dfdf5ef3dcd8209d5b1d80459cbf7`.
- Current `web-source/index.html` and `diary-web/index.html` are byte-for-byte identical (blob `9dbaf3684eb7376ba246817e791660b69c95ecbd`). Both contain the single Clock wrapper height reservation `min-height:48px;flex-shrink:0`; there is no second functional Clock edit in Web 708.
- The original scoped fix remains exactly one CSS declaration change in the existing `diaryClockWrap.style.cssText`: reserve 48px minimum height and prevent flex shrinking. No Clock content/design/settings, other buttons/features, PINs, notes, photos, saved data, native Android, APK, or MUAZZIN changes.
- Backup branch: `backup/pre-clock-height-reserve-web706-2026-12-15`. No further publisher trigger or version increment should be created for this same change.
- **Current release to test is Web 708, not Web 707.** Check for Update and Phone Test remain **PENDING user confirmation**. Do not record PASS until user confirms the phone behavior.
- APK remains **1.0.233 / versionCode 232**. My Diary only; MUAZZIN untouched.


# My Diary — Web Update 706 — Check for Update PASS / Phone Test PASS — 2026-12-15

- User explicitly confirmed on 2026-12-15: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **706**. User reported that after checking again, the update appeared, installed, and the requested Private Locker entry-card layout worked correctly.
- This records the user's on-device confirmation; it does not claim an independently witnessed phone session.
- Live Main `latest.json` was fetched and verified: `webVersion: 706`, `webSha256: 57813387a8f6cb1c2d9af3b970c323c1470f883289ba631ca3a9d26d5328dee5`, app version **1.0.233 / versionCode 232**, package `com.personal.diaryapp`.
- Web 706 source and mirror remain byte-identical at Git blob SHA `684d2d9f88729cb06b853b33f3e23b94b61f5178`. Publisher workflow **#1087 / run 49534073354** completed **SUCCESS**.
- APK remains unchanged; **no APK build, native Android change, signing, or release** was performed. My Diary only; MUAZZIN untouched.
- **Check for Update: PASS — user confirmed 2026-12-15. Phone Test: PASS — user confirmed 2026-12-15.** Register-only documentation update.

---

# My Diary — Web 706 Reactivated After Web 705 Device Check — Publisher PASS / Phone Confirmation Pending — 2026-12-15

- User reported that returning to Web 705 did not resolve the observed Private Locker layout problem and asked to restore the Web 706 solution. Reactivated the exact Web 706 source that was already in Main before the controlled Web 705 test; no new layout redesign was introduced.
- Restored the Web 706 version of `privateLockerShowEntries()`: full-width responsive action row with three equal flex buttons (`flex:1 1 0`), wrapping labels, and the established row spacing. Existing order **Edit Karein → Favourite → Hataayein**, labels, colors, handlers, long-press menu, entry data, encryption, PINs, and all other features remain as they were in Web 706.
- Updated only `web-source/index.html`, `diary-web/index.html`, and `latest.json`. Feed now advertises `webVersion:706` with the previously verified Web 706 checksum `57813387a8f6cb1c2d9af3b970c323c1470f883289ba631ca3a9d26d5328dee5`.
- Web 705 preserved in backup branch: `backup/pre-reactivate-web706-after-web705-test-2026-12-15`. Web 706 restore PR **#913** merged as `9ec46fca6b3eb1196edc5ba8cc4e54abbe2bca6c`. Publisher run **#1087 / 49534073354** completed **SUCCESS**. Live `latest.json` confirms Web 706; source and mirror are byte-identical at Git blob SHA `684d2d9f88729cb06b853b33f3e23b94b61f5178`.
- APK unchanged: **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build/native changes. My Diary only; MUAZZIN untouched.
- **Web 706 source/mirror/feed/publisher: PASS.** Check for Update and phone confirmation of the restored layout remain pending user confirmation. Do not claim device test PASS until user confirms.

---

# My Diary — Restored Exact Web 705 After Web 706 Comparison — Publisher PASS / Device Test Pending — 2026-12-15

- User requested one controlled return to Web 705 to confirm whether the Private Locker layout issue was caused by Web 706. The live manifest had said Web 705 while Main source had already contained Web 706's responsive entry-card change; this mismatch was identified before the restore.
- Compared the exact Web 705 source at commit `afdd5da09fc01698c4fa4063c7a5ba61c607ad79` with Web 706's Main source. Web 706 had changed only the Private Locker entry action row/button sizing in `privateLockerShowEntries()`: from three equal responsive buttons to intrinsic-width buttons with nowrap labels and changed row gap/margins. This was the specific difference to test.
- Restored the exact three Web 705 files from commit `afdd5da09fc01698c4fa4063c7a5ba61c607ad79`: `web-source/index.html`, `diary-web/index.html`, and `latest.json`. No other application source, data, PIN, encryption, APK, or native Android file was changed.
- Before restore, backup branch: `backup/pre-restore-web705-after-web706-2026-12-15`. Web 706 remains in Git history at commit `7435847b6d1804edf5f18e0ddd7cd45e28ffb767`; it has not been deleted.
- Restore PR **#911** merged as `476af479a44fbb8d30ab233c6272de0674844ab5`. Publisher run **#1086 / 49533480633** completed **SUCCESS**. Live manifest again advertises `webVersion: 705` and `webSha256: 92899edb70860eddf3ff203ab58380a94305aa5a7ac01939e385075ff89dd56c`. Main source and mirror are byte-identical at Git blob SHA `8c59badd88514a77bd06d110a0473dafa3f5af01`.
- APK unchanged: **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build or native change. My Diary only; MUAZZIN untouched.
- **Web 705 source/mirror/manifest/publisher: PASS. Check for Update and Phone Test: PENDING user confirmation.** After the user checks the app, compare the actual Private Locker card position against the earlier state. If Web 705 is confirmed stable and Web 706 was the cause, only then decide whether to restore 706 or revise its scoped layout change. Do not mark device test PASS until user confirms.

---

# My Diary — Private Locker Button Width Reverted to Original Intrinsic Sizing — Web Update 705 — Device Test Pending — 2026-12-15

- User reported that after Web 704, Private Locker's right edge appeared clipped and the entry card shifted left/right. Review of the exact Web 701 backup versus Web 704 source found the only intervening code change in the three Private Locker action button styles: explicit `width:max-content` and `max-width:100%` had been added.
- Corrected only those three Private Locker action-button style strings by restoring their pre-Web-704 sizing declarations: removed explicit `width:max-content` and restored `max-width:none`; retained the original `inline-flex`, `flex:0 0 auto`, `min-width:0`, label text, order, height, padding, colours, borders, and handlers. This returns each button to its original intrinsic label-based width. No entry-card layout, position, width, saved data, PIN/encryption, or other feature code was edited.
- Pre-correction backup branch: `backup/pre-private-locker-width-revert-web704-2026-12-15`. Feature branch: `fix/private-locker-label-width-safe-web704-2026-12-15`. PR **#906** merged as `20650775cf4c531003ab700c620237ec194dde25`.
- Publisher run **#1083 / 49514638782** completed **SUCCESS**; feed-only version bump PR **#908** merged as `afdd5da09fc01698c4fa4063c7a5ba61c607ad79` set `webVersion: 705`. Publisher run **#1084 / 49514945644** completed **SUCCESS** and confirmed the already-correct source/mirror/checksum, with no redundant republish. It kept the existing Web Update number **704** and repaired the published checksum to match the corrected source (mirror was already byte-identical). New `latest.json.webSha256`: `92899edb70860eddf3ff203ab58380a94305aa5a7ac01939e385075ff89dd56c`. Source and mirror are byte-identical at blob SHA `8c59badd88514a77bd06d110a0473dafa3f5af01`.
- APK unchanged: **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build. My Diary only; MUAZZIN untouched.
- **Targeted source diff: exactly three Private Locker button style declarations. Source/mirror/checksum/feed/publisher: PASS. Check for Update and Phone Test: PENDING user confirmation.** Do not mark phone test PASS until the user verifies on-device.

---

# My Diary — Private Locker Buttons Auto-Size to Label — Web Update 704 — Device Test Pending — 2026-12-15

- Follow-up requested: each Private Locker action button must automatically adjust its width to its own displayed name.
- Changed only the three Private Locker visible action button style strings: explicit `width:max-content`, `max-width:100%`, and intrinsic content width; retained the existing order **Edit Karein → Favourite → Hataayein**, 36px minimum height, 13px bold font, 6px 11px padding, borders, colours, spacing, and click handlers.
- The three target buttons were verified to contain the label-based width rule. Personal Calendar source/rendering, Private Locker encryption, PIN flows, saved data, action handlers, long-press menu, and unrelated functions were not changed.
- Pre-change backup: `backup/pre-private-locker-label-width-web701-2026-12-15`. Feature branch: `fix/private-locker-label-auto-width-web701-2026-12-15`. Feature PR **#901** merged as `e3d65bf8b819448142018d3b2d92e148a053fe94`.
- Publisher trigger PRs **#902**, **#903**, and **#904** were used to avoid Main-ref push races; final publisher run **#1082 / 49513330224** completed **SUCCESS**. Publish commit is the workflow's Web Update 704 commit.
- Live `latest.json` advertises **Web Update 704** with SHA-256 `f4f6d84c543f5e177e8d4e57d75b7c65a0cccf813898adec305be62ac1998636`. `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `deb56a2881a059a1b4ab9ef7d71e2357f4020d91`.
- APK unchanged: **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build. My Diary only; MUAZZIN untouched.
- **Scoped source verification: PASS. Source/mirror/checksum/feed: PASS. Publisher workflow: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation.** Do not mark phone test PASS until user confirms.

---

# My Diary — Private Locker Buttons Match Personal Calendar — Web Update 701 — Device Test Pending — 2026-12-15

- User requested that only the visible action buttons on **Private Locker** match **Personal Calendar** in order and appearance.
- Updated Private Locker visible action row to **✏️ Edit Karein → ⭐ Favourite → 🗑️ Hataayein**, matching Personal Calendar's 36px minimum button height, 13px bold typography, 6px 11px padding, 1px border, 9px radius, spacing, row alignment, and active Favourite appearance.
- Scope is limited to the Private Locker visible entry action row. Personal Calendar's original rendering code is unchanged. Private Locker button handlers, encrypted storage/encryption, editing/deletion/favourite logic, long-press menu, PIN flows, and all unrelated functions were left unchanged.
- Pre-change safety backup branch: `backup/pre-private-locker-calendar-buttons-web700-2026-12-15`. Feature branch: `fix/private-locker-calendar-action-buttons-web700-2026-12-15`. Feature PR **#898** merged as `51f1e5cf4c34c17efcd10eee6efd967986689709`.
- Publisher-trigger PR **#899** merged as `03688bef3ae5a7a25b7e2ba262d20de0dcf87121`. The first publisher attempt failed because it tried to push against an older Main ref while the trigger PR was merging; the subsequent publisher run **#1078 / 49512499843** completed **SUCCESS** and published **Web Update 701**. Publish commit: `836a371`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `3c1cb3fc7e8eaeeb5f7b4710e5a8679faa14bafc`. Publisher-calculated SHA-256: `6ca861caee762c0a91d73bd228274a67b8230d6843e0c7773791cf5cdc6d68e1`. Live `latest.json` advertises `webVersion: 701` and the same checksum.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, SHA-256 unchanged: `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build or native change.** My Diary only; MUAZZIN untouched.
- **Source/feature-scope/mirror/feed/checksum/publisher verification: PASS. Check for Update: PENDING user confirmation. Phone Test: PENDING user confirmation.** Do not mark device tests PASS until the user verifies Web 701 on the phone.

---

# My Diary — Current Verified State — Web Update 700 — Check for Update PASS / Phone Test PASS — 2026-12-15

- Current published web release: **Web Update 700**. User confirmed **Check for Update: PASS** and **Phone Test: PASS** on 2026-12-15.
- Live `latest.json` advertises `webVersion: 700` and SHA-256 `64276dac53f5f320cc8532100227e8a4e7fc9f61b78ea25eb364f328498cf5dc`.
- `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `61326b0b4c8b37eddfdf904ee62cffe595032ca9`; publisher log independently calculated the UTF-8 SHA-256 above and wrote it to `latest.json`.
- Exact requested change: only when using a Note's **Tala Band Karein** action and entering a wrong PIN, the PIN-entry dialog closes and a centered Note-style popup displays exactly **“Note PIN Galat Hai”** with the existing **“Band Karein”** close control. Closing the message reopens the PIN prompt; the Note lock remains active until the correct PIN is entered.
- The shared PIN prompt helper gained an optional invalid-PIN callback; only this Note lock-off call supplies it. Existing callers retain their prior inline wrong-PIN behavior. Diary master PIN, ordinary Note unlock, Note Forgot PIN/recovery, Favourite Name, other Note popups, and unrelated functions were not changed.
- Feature PR **#896** merged as `86711bbcdfff02831e0de16ae4d22984a1106125`. Publisher-trigger PR **#897** merged as `d07b6462e03f2c19191af45afea3ef3a0496edbf`. Web-only publisher run **49474197492** completed **SUCCESS**; publish commit `46f277f`.
- Safety backup branch for the pre-change source/mirror: `backup/pre-note-lockoff-popup-web699-2026-12-15`. Register backup before this update: `backup/register-before-web700-phone-pass-2026-12-15`.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; APK SHA-256 remains `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build or change.** My Diary only; MUAZZIN untouched.
- **Repository/source/mirror/feed verification: PASS. Publisher workflow: PASS. Check for Update: PASS. Phone Test: PASS.** User confirmed Web 700 and phone test on 2026-12-15.
- Previous verified release history is retained below for continuity; this is the current handover/release state.

---



- Current published web release: **Web Update 699**. User confirmed **Check for Update: PASS** and **Phone Test: PASS** on 2026-12-15.
- Previous Web Update 698 remains user-confirmed **Check for Update: PASS / Phone Test: PASS** on 2026-12-15.
- Live `latest.json` advertises `webVersion: 699` and SHA-256 `3dc2603d8b662b8702b4a938a98d2204d80ca16ac8c3b96a7e2c4ad81ec3e0fe`.
- `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `17328ddd1aaa0bd34b5a053ee8aecc7a73fa5db5`; the independently calculated UTF-8 SHA-256 matches `latest.json.webSha256`.
- Exact requested change: only the wrong-temporary-PIN message call inside Note `forgotPin(n)` now displays **“Note PIN galat hai.”** The Diary master-PIN `diaryPinWrong` translation and its other call sites remain unchanged. No other Note popup, Favourite Name flow, or feature was changed.
- Feature PR **#894** merged as `05c308f117953395d02808da1d27dddaa4086b10`. Standard publisher-trigger PR **#895** merged as `4d8c514e2bcffc3c8241aa3af7f288d20584b96c`. Safety backup branch: `backup/pre-note-pin-error-wording-web698-2026-12-15`.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; APK SHA-256 remains `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build or change.** My Diary only; MUAZZIN untouched.
- **Repository/source/mirror/feed verification: PASS. Check for Update: PASS. Phone Test: PASS.** User confirmed the Web 699 update and phone test on 2026-12-15.
- Older verified feature history is retained below for continuity; this is the current handover/release state.

---

# My Diary — Meri Diary Position Persistence and Yellow Selection Outline — Web Update 696 — Check for Update PASS / Phone Test PASS — 2026-12-14

- User explicitly confirmed on 2026-12-14: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **696**. User verified that the Meri Diary heading can be selected in Button Set Karein with the yellow dashed outline, its saved position remains after closing and reopening Diary, and the existing controls continue to work as expected.
- The targeted fix reapplies the saved Meri Diary heading layout after the Diary panel has opened and the header has measurable dimensions. The selected-heading CSS rule has higher specificity so the yellow dashed editor outline is visible over the heading's decorative 3D styling. The existing Me, ×, and Clock logic, layout storage key/schema, and saved settings were left unchanged.
- Safety backup branch: `backup/pre-web696-phone-pass-register-2026-12-14`. Feature branch: `fix/meri-diary-layout-persistence-outline-2026-12-14`. PR #862 merged to Main as `ee8a3326ea5570693b103fd740675f33211fac30`. Publisher-trigger PR #864 merged as `256a0224f518c9292df0345f025f0ff7e0d70ed8`.
- Standard web publisher workflow #1045 / run ID `49293931500` completed **SUCCESS**. Publisher log reports **Web Update 696** and SHA-256 `fec4aeb59bfc754991afe3da2b0796084253d9355e91da090240749433dee84b`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `e3c97557a77cb02d33a83aad2020683fd3f259da`. Both inline JavaScript blocks passed syntax compilation. Live Main `latest.json` is valid JSON and advertises Web 696 with the same SHA-256.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native Android change, or release.** My Diary only; MUAZZIN untouched.
- **Publication/source/mirror/checksum verification: PASS. Check for Update: PASS — user confirmed. Phone Test: PASS — user confirmed on 2026-12-14.** Register updated after the user's confirmation.

---

# My Diary — Web Update 695 — Check for Update PASS / Phone Test PASS — 2026-12-14

- User explicitly confirmed on 2026-12-14: **Check for Update: PASS** and **Phone Test: PASS** for the latest published **Web Update 695** (Meri Diary heading selectable in Button Set Karein; startup rollback correction).
- This records the user's device-test confirmation. Publication/source/mirror/checksum verification and the startup root-cause fix remain as documented in the immediately following Web 695 entry below.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build or native Android change. My Diary only; MUAZZIN untouched.

---

# My Diary — Web 694 Immediate Rollback Root Cause Fixed — Web Update 695 Published — Device Tests Pending — 2026-12-14

- User reported that Web 694 installed and then immediately rolled back during startup.
- **Root cause confirmed from the actual JavaScript execution order:** `makeOverlay()` builds the Diary panel and its `head` while detached from the document. The Meri Diary heading was appended to that detached `head`, but the new Button Set Karein setup then called `document.getElementById('diaryMyNotesHeading')` before the panel was attached. A detached element is not returned by `document.getElementById`; the result was `null`. Initial `applyAll()` then attempted `n.style.transform`, throwing a startup TypeError and causing Android's startup recovery to roll the update back.
- Minimal correction in PR #860: retain the heading as `var diaryMyNotesHeading=el(...)` and use that direct element reference in the title apply, selection, touch-action and pointer-list code. Applied identically to `web-source/index.html` and `diary-web/index.html`. No changes to Me, ×, Clock behavior, storage key/schema, native Android, APK, notes, photos, saved data, or MUAZZIN.
- Safety backup branch: `backup/pre-web694-startup-null-fix-2026-12-14`. Fix branch: `fix/web694-heading-detached-node-2026-12-14`. PR #860 merged to Main as `12c13e657909837d727dda86687dbe3e2f4ebb0d`.
- Verification on the fix branch: source and mirror byte-identical, shared Git blob SHA `01ebc38ea1690fbfb90dcd7d9d4ce4ba47f676a4`; both inline JavaScript blocks pass syntax compilation; no detached `document.getElementById('diaryMyNotesHeading')` lookups remain.
- Standard publisher workflow #1043 / run ID `49286963889` completed **SUCCESS**. Published **Web Update 695** with SHA-256 `9ae7dadc2bc1f5d6558c0489433661ef676febd8f7ba5b4a267110b5e4f093f9`. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `a27ca4cd5b1605aba06ebc98c90b818badc2f4e8`; live `latest.json` advertises Web 695 and the same publisher checksum. APK feed fields remain 1.0.233 / versionCode 232 / SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`.
- **Publication/source/mirror/manifest verification: PASS. Check for Update: PENDING. Phone Test: PENDING.** Do not claim device PASS until the user confirms Check for Update and Meri Diary size/position/save/reopen plus existing Me, ×, Clock controls.
- APK remains My Diary 1.0.233 / versionCode 232, package `com.personal.diaryapp`. **No APK build or native Android change.** My Diary only; MUAZZIN untouched.

---

- User requested that the existing **Meri Diary** heading be added as a selectable target inside the existing **Button Set Karein** control, so its size and position can be adjusted using the same editor already used for Me, ×, and Clock.
- Implemented the heading as an independent fourth target, with its own saved size and x/y position under the existing `diaryHeaderButtonLayoutV1` storage key. Existing Me, ×, and Clock options and saved settings remain backward-compatible. Negative title offsets are preserved on reload. No unrelated feature or UI was intentionally changed.
- Safety backup branch: `backup/pre-meri-diary-button-set-web694-2026-12-14` (pre-feature Main baseline). Additional publisher-recovery backup: `backup/pre-web694-publisher-version-fix-2026-12-14`.
- Feature branch: `fix/meri-diary-button-set-web694-2026-12-14`. PR #858 merged to Main as `72ac45ad046b46d4e2828f57950edde95c2e396e`.
- The first publisher run #1040 / run ID `49282338410` succeeded but only repaired the checksum because both source and mirror had already been changed together; it correctly did **not** increment Web Version 693. A publisher-only follow-up PR #859 was merged as `b04558659fc53515e241b0f3c23ee920dde85975`, allowing the established publisher to detect the source/mirror difference and publish the new version.
- Standard web publisher workflow #1041 / run ID `49282624876` completed **SUCCESS**. Main `latest.json` now advertises **Web Update 694**, SHA-256 `c239959f585e9b4c37f3d82da32126aa6278b0d000ad0d57e771b90978076f08`. Publisher log independently reports the same checksum and “Prepared web-only update 694”.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `1bc6c57638f63aaf9a28f4a2d0266051283f5b96`; both contain the Meri Diary target. Live `latest.json` is valid JSON and advertises Web 694 with the publisher-calculated checksum.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 unchanged: `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native Android change, signing, or release.** My Diary only; MUAZZIN untouched.
- **Publication/source/mirror/checksum verification: PASS. Check for Update: PENDING. Phone Test: PENDING.** User must confirm that Meri Diary appears as a fourth target, can be resized/moved/saved and remains set after closing/reopening; also confirm Me, ×, Clock controls still work normally and existing heading/Clock appearance is preserved. Do not mark user-side tests PASS until confirmed.

---

# My Diary — Meri Diary Clock-Matched 3D Button — Web Update 693 — Check for Update PASS / Phone Test PASS — 2026-12-14

- User confirmed on 2026-12-14: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **693**. The “Meri Diary” heading retains its original text colour and now has the raised 3D button finish matching the existing Clock. User gave positive feedback: “Good 👍 👍 👍”.
- This confirmation applies only to Web 693's heading appearance. No further feature change is recorded.
- Publication/source/mirror/manifest verification remains as documented below: live Main latest.json advertises Web 693 with SHA-256 1afa814f060c7b13199b9aeb31a188ff57d4ecbb1eb7ff9930d61c63d81b1d30; web-source/index.html and diary-web/index.html are byte-identical at blob SHA 93bb52cf0c5f6a8e51e1007c8d82ab33afd2983c.
- APK remains My Diary 1.0.233 / versionCode 232, package com.personal.diaryapp; APK SHA-256 unchanged: 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build/change. My Diary only; MUAZZIN untouched.

- User requested a more beautiful **Meri Diary** heading directly above the digital clock. Applied only a gold-gradient, raised 3D lettering finish to `#diaryMyNotesHeading` in the existing Diary panel.
- Preserved the heading's existing font size, alignment, header layout, and the digital clock's position, size, styling, and behavior. The new CSS selector targets only `#diaryMyNotesPanel #diaryMyNotesHeading`.
- Safety backup branch: `backup/pre-meri-diary-golden-title-web692-2026-12-14`. Feature branch: `fix/meri-diary-golden-title-web692-2026-12-14`. PR #855 merged to Main as `9ee995c586d33e087032d5b6e79e94b1aa473b79`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at blob SHA `d2a63e65d6b935f82a9fb51fdcf48063b4ec5c49`. The change adds 12 lines to each mirrored file and does not alter the clock creation/styling code.
- **Release is not yet published:** Main `latest.json` still advertises Web Update **691** and its previous checksum. No publisher workflow run was returned for merge commit `9ee995c586d33e087032d5b6e79e94b1aa473b79`. Do not claim Web 692 Check for Update PASS or Phone Test PASS until publication and user confirmation.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`. No APK build/change. PINs, notes, photos, saved data, native Android code, unrelated features, and MUAZZIN were not changed.
- Next required steps: complete the no-APK web publisher workflow, verify source/mirror/manifest SHA-256 and version 692, then request user phone Check for Update and Phone Test confirmation.

---

# My Diary — Home Screen Widget Settings Heading Fits on One Line — Web Update 691 — Check for Update PASS / Phone Test PASS — 2026-12-13

- User confirmed on 2026-12-13: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **691**.
- User requested that the **🏠 Home Screen Widget Settings** heading remain on **one line** and become slightly smaller so the ending “ing” in **Settings** is not clipped. Set only the heading text to **12px** and retained `white-space:nowrap`; the full heading remains left-aligned after the existing Wapas button.
- Existing **← Wapas** button, widget settings/options, save actions, Add to Home Screen, handlers, storage, and all unrelated Diary features are unchanged. Only the heading typography/one-line fit was adjusted.
- Safety backup branch: `backup/pre-widget-title-fit-web691-2026-12-13`. Feature branch: `fix/widget-settings-title-fit-web691-2026-12-13`. PR #853 merged. Main publisher workflow run **49137935408** / run #1034: **SUCCESS**; job #151155936218 completed successfully, including “Verify and publish HTML bundle without rebuilding APK”.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `0b3edf5a6d7adc7c5b8bab508b8544aa5f0c3c98`. Exact CSS verified in both: `.diary-home-widget-head strong{flex:1 1 0;min-width:0;margin-left:4px;text-align:left;white-space:nowrap;font-size:12px;line-height:1.2;font-weight:1000;color:#4b267c}`.
- Independently calculated SHA-256 from the exact UTF-8 source bytes: `eda3c56a06b6e92d44d1a51103498aa8f22921abf4abc91e87e4210117c5828d`. Main `latest.json` advertises **Web Update 691** with this exact checksum and matching release notes. Metadata update commit: `0187ff91dde54395b10d48c416914de9f6706be5`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; APK fields in `latest.json` were preserved. **No APK built or changed.** Native Android, PINs, notes, photos, saved data, and MUAZZIN untouched.
- **Check for Update: PASS — user confirmed 2026-12-13. Phone Test: PASS — user confirmed 2026-12-13.**

---

- User requested that the **🏠 Home Screen Widget Settings** heading remain on **one line** and become slightly smaller so the ending “ing” in **Settings** is not clipped. Set only the heading text to **12px** and retained `white-space:nowrap`; the full heading remains left-aligned after the existing Wapas button.
- Existing **← Wapas** button, widget settings/options, save actions, Add to Home Screen, handlers, storage, and all unrelated Diary features are unchanged. Only the heading typography/one-line fit was adjusted.
- Safety backup branch: `backup/pre-widget-title-fit-web691-2026-12-13`. Feature branch: `fix/widget-settings-title-fit-web691-2026-12-13`. PR #853 merged. Main publisher workflow run **49137935408** / run #1034: **SUCCESS**; job #151155936218 completed successfully, including “Verify and publish HTML bundle without rebuilding APK”.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `0b3edf5a6d7adc7c5b8bab508b8544aa5f0c3c98`. Exact CSS verified in both: `.diary-home-widget-head strong{flex:1 1 0;min-width:0;margin-left:4px;text-align:left;white-space:nowrap;font-size:12px;line-height:1.2;font-weight:1000;color:#4b267c}`.
- Independently calculated SHA-256 from the exact UTF-8 source bytes: `eda3c56a06b6e92d44d1a51103498aa8f22921abf4abc91e87e4210117c5828d`. Main `latest.json` now advertises **Web Update 691** with this exact checksum and matching release notes. Metadata update commit: `0187ff91dde54395b10d48c416914de9f6706be5`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; APK fields in `latest.json` were preserved. **No APK built or changed.** Native Android, PINs, notes, photos, saved data, and MUAZZIN untouched.
- **Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Do not mark PASS until the user confirms on the phone.

---

# My Diary — Home Screen Widget Settings Wapas Button — Web Update 690 — Device Test Pending — 2026-12-13

- User requested that the **🏠 Home Screen Widget Settings** heading row remove the right-side **✕** and instead show a left-side **Wapas** button matching the existing **🤝 My Udhaar Hisab** back-button styling, with the heading shifted slightly to the right.
- Implemented only this header change: left-side **← Wapas** uses the existing Diary back-button class and matching purple border/gradient, dimensions and typography; the heading follows it with a small left gap. Wapas hides the Widget Settings modal and returns to the existing Me menu, preserving the former close action.
- Widget option checkboxes, text-size choices, Save Settings, Add to Home Screen, settings storage/handlers, other Diary features, native Android, APK, PINs, notes/photos/data, and MUAZZIN were not changed.
- Safety backup branch: `backup/pre-widget-settings-back-button-web690-2026-12-13`. Feature branch: `fix/widget-settings-back-button-web690-2026-12-13`. PR #852 merged to Main as `d54810cc74078f3c77cd4c4a59a91a833d455e23`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `f1d97fe76477f10d1627bf51d2fb90c11fadbdb8`. **Checksum correction:** the first Web 690 checksum was calculated with an incorrect Unicode-to-UTF-8 conversion and caused the user's phone to reject the download. Recalculated SHA-256 from the exact UTF-8 bytes using the verified algorithm (validated against Web 689's known checksum and the standard `abc` test): `e40b640024a78060590391f2206d266c3a9a518fe5bb7160b74ae13b3f13ade1`. Main `latest.json` now advertises Web Update **690** with this corrected checksum. Source/mirror and header wiring re-verified; no source changes were made for the checksum repair.
- No publisher workflow run was returned for the merge commit; publisher-workflow PASS is not claimed. No separate JavaScript/Android build or APK build was run.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`. **Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Do not mark PASS until the user confirms both on the phone.

---

# My Diary — My Memories Edit/Favourite/Hataayein Button Text Colour Restored — Web Update 689 — Check for Update PASS — Phone Test PASS — 2026-12-13

- User reported that the **Edit, Favourite, and Hataayein** button labels in **📒 My Memories** had turned black; requested their previous colours back. Root cause: the My Memories saved-card rule applies black text to every descendant, including action buttons.
- Added a narrowly scoped exception for the three action buttons only: Edit and Hataayein, plus unselected Favourite, return to the original red-brown label colour `#7d2424`; selected Favourite retains its original dark-gold label colour `#382700`.
- Saved image/card text remains black and bold. My Documents, button sizes/layout, Open/Download, actions, favourites logic, saved images/data, PINs, native Android, other Diary features, and MUAZZIN are unchanged.
- Safety backup branch: `backup/pre-web689-mymemories-button-text-colour-2026-12-13`. Feature branch: `fix/mymemories-action-button-text-colour-web689-2026-12-13`.
- PR #851 merged to Main as `c8a51f31c1777d781d3eecdf5bcfc55a2ca323da`. Post-merge verification confirms the Main source and mirror remain byte-identical at blob SHA `6a0a7a372207e9db160e382f008064a83ec97b5f`, and Main `latest.json` advertises Web Update 689 with the matching SHA-256. No push workflow run was returned for the merge commit; publisher-workflow PASS is not claimed.
- Web Update 688 is the starting baseline. Web 689 changes only the My Memories action-button label colour exception in both mirrored web files. Source and mirror are byte-identical at Git blob SHA `6a0a7a372207e9db160e382f008064a83ec97b5f`; independently computed UTF-8 SHA-256 is `e00d04aac40921b98d1a8a62ff335e85bc0418b7537cfef28ac43991b99a095c`. Main `latest.json` advertises Web 689 with this exact checksum. No APK build or native change.
- **User-confirmed: Check for Update PASS and Phone Test PASS (2026-12-13).**

---

# My Diary — Restore Original Edit/Favourite/Hataayein Button Sizes — Web Update 688 — Device Test Pending — 2026-12-13

- User pointed out that Web 687 had unintentionally changed the original button dimensions. Corrected immediately in Web 688.
- In both **📁 My Documents** and **📒 My Memories**, the original **Edit, Favourite, and Hataayein** sizes/spacing are preserved/restored; the layout remains **Kholein above Edit**, **Download above Hataayein**, and **Favourite centered**.
- Only **Kholein/Open** and **Download** are explicitly sized to match the existing record-action buttons (36px minimum height, 6px 11px padding, 13px text, matching border/background). No width/height/padding/font-size overrides are applied to the existing Edit/Favourite/Hataayein controls by the Web 688 CSS.
- Existing open/download handlers and action availability remain unchanged. No new Download action added for non-image files.
- PR #850 merged to Main as `e108b2de09bc1941895fab609f94a43abffd7507`. Backup branch: `backup/pre-web688-restore-original-action-button-sizes-2026-12-13`. Feature branch: `fix/restore-original-documents-memories-button-sizes-web688-2026-12-13`.
- `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `a17c5c78d7aef638ff2c57a49b791f5a94209847`. UTF-8 SHA-256: `bff1c865c5deeedf6d4cb5fe050c6af2f22230ed7d73edfa88496ad903338156`; Main `latest.json` advertises Web Update **688** and this checksum.
- Static verification confirms the requested two-row placement is preserved, only Open/Download receive size styling, and source/mirror match. No publisher workflow or physical phone test is claimed here.
- APK remains My Diary **1.0.233 / versionCode 232**; no APK built or changed. Native Android, PINs, saved notes/photos/documents/memories/data, unrelated Diary features, and MUAZZIN untouched.
- **Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Ask user to verify both sections and test Open/Download.

---

# My Diary — My Documents & My Memories Open/Download Buttons Match Edit/Favourite/Delete — Web Update 687 — Device Test Pending — 2026-12-13

- User approved the exact layout in both **📁 My Documents** and **📒 My Memories**: **Kholein/Open** sits directly above **Edit**; **Download** (where the existing saved-image Download action is available) sits directly above **Hataayein**; **Favourite** remains centered between the two columns.
- Reused the existing Edit/Favourite/Hataayein button styling and moved the existing Open/Download controls into the same action grid. Existing open handlers, document/image viewer behavior, Download/save handlers, status messages, and image preview click behavior are preserved. No new Download action was added for non-image files.
- Only the mirrored web UI files were changed: `web-source/index.html` and `diary-web/index.html`. Both were re-fetched from Main and are byte-identical at Git blob SHA `004e3d422afe4269c3a6222d892aa15e6bba7ade`.
- Web bundle UTF-8 SHA-256 independently calculated and rechecked: `a8d43bb1b4eba150ed85d75e96cb8e37bfd27c2aa07fe9ef5b7f11e37d6509ab`. Main `latest.json` now advertises **Web Update 687** with the same checksum and matching release notes.
- Safety backup branch: `backup/pre-documents-memories-action-layout-web687-2026-12-13`. Feature branch: `fix/documents-memories-open-download-layout-web687-2026-12-13`. PR #849 merged to Main as `b21b562061c0ee1e3d8f8fe1d44c0ab8242d0dd2`.
- Static source checks confirmed the Open and Download controls are placed in the shared action container in the intended order, the old separate action rows are removed, and the source/mirror/feed checksum match. No GitHub Actions workflow run was returned for the merge commit in this check; do not claim publisher-workflow PASS.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK built or changed. PINs, saved notes, photos, documents, memories, user data, native Android code, and unrelated Diary features were not intentionally changed. MUAZZIN untouched.
- **Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Ask the user to check both sections on the phone, confirm the Open/Edit and Download/Delete vertical alignment, then test Open and Download actions.

---

# My Diary — Private Locker Wapas Button Matches My Udhaar Hisab — Web Update 686 — Check for Update PASS / Phone Test PASS — 2026-12-13

- User confirmed on 2026-12-13: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **686**.
- User-requested change: the **🔐 Private Locker** Wapas button matches the existing **🤝 My Udhaar Hisab** Wapas button.
- Changed only the Private Locker Wapas button's appearance to match the approved purple style: purple border, pale purple gradient background, rounded corners, 54px minimum width, 40px minimum height, matching padding and typography. Kept the existing Private Locker header position/transform.
- Private Locker PIN setup/change/verification, lock state, encrypted storage, content, other controls, My Udhaar Hisab, other Diary features, saved notes/photos/data, native Android code, and MUAZZIN are unchanged.
- Safety backup branch: `backup/pre-private-locker-back-button-match-web686-2026-12-13`.
- Feature branch: `fix/private-locker-back-button-match-udhaar-web686-2026-12-13`. Source and mirror are byte-identical at Git blob SHA `3866fc93b40865736193d6bb842ebf1cedf34501`.
- Web bundle SHA-256: `0147c3895716d890deff0d9b61c417760dc21ff62d3eff092de2f8f492ada051`. Main `latest.json` advertises Web Update **686**; APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`.
- Publisher workflow run `49112227263` / run #1027: **SUCCESS**. Verification log confirms the source bundle, published mirror, and advertised SHA-256 match; no mirror rewrite was needed.
- **Check for Update: PASS — user confirmed 2026-12-13. Phone Test: PASS — user confirmed 2026-12-13.**
- No APK built or changed. Register-only update; MUAZZIN untouched.

---

# My Diary — World Clock Wapas Button Matches My Udhaar Hisab — Web Update 685 — Check for Update PASS + Phone Test PASS — 2026-12-13

- User approved matching the **🌍 World Clock** Wapas button to the existing **🤝 My Udhaar Hisab** Wapas button.
- Changed only the World Clock Wapas button appearance: purple border, pale purple gradient background, rounded corners, compact 54px minimum width, 40px minimum height, matching padding and typography. Kept its existing header-grid position. Added a specific purple text-color exception so the World Clock modal's black-text rule does not override the button.
- No changes to My Udhaar Hisab, other buttons, World Clock search/city/time logic, PIN, notes, photos, saved data, native Android code, or MUAZZIN.
- Safety backup branch created before the edit: `backup/pre-world-clock-back-button-match-2026-12-13`.
- Feature PR #843 merged to Main as `51cffbe2255e64c3e18c59af09b84f14adb85ff9`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `1b69cc53c4d7403448ca1e9405bde338e6f487f9`. Old gold button style is absent; matching purple style and purple text exception are present in both.
- Web bundle SHA-256: `ea97efdd2d8f2791b3e2956bd4f3f15820e2ab517ebb51ff6de08b37d8d6ef52`. Main `latest.json` is advanced to Web Update **685**; APK identity remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`.
- Publisher workflow run `49111105658` / run #1026: **SUCCESS**; bundle verification/publish job PASS. User confirmed on 2026-12-13: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **685**.
- No APK built or changed. MUAZZIN untouched.

---

# My Diary — World Clock Search Hint Removed — Web Update 684 — Check for Update PASS + Phone Test PASS — 2026-12-13

- User requested removal of exactly this Roman Hindi World Clock search hint: **“Shehar, country ya uske doosre naam se search karein”**.
- Removed only the value of the Roman hint translation (now empty); the World Clock search input, search behavior, other translations, labels, country comparison, and all unrelated features remain unchanged.
- Safety backup branch: `backup/pre-world-clock-hint-removal-web684-2026-12-13`, created from pre-edit Main commit `4ded783089057e81f92794a722ca8292378c1a9d`.
- Feature PR #839 merged as `52439c286c3aafab0286c3230f6a287e2e3a11b3`. Source and mirror are byte-identical at blob SHA `ff19c2ef085976c534b4b277bbdebeaad8180e2c`; exact old text count is 0 in both.
- Web bundle SHA-256: `0c919baf5dc6d6c9a70ddbf03b33d1e56caea51495340b4e224c02ace350cb4e`. Publisher workflow run `49104517803` completed SUCCESS and repaired the manifest checksum. Manifest version is separately advanced to Web 684 in this release record.
- APK remains My Diary `1.0.233` / versionCode `232`, package `com.personal.diaryapp`; no APK build or native changes. No notes, photos, PINs, or saved data changed. MUAZZIN untouched.
- **Check for Update: PASS (user-confirmed). Phone Test: PASS (user-confirmed). Publisher/source/mirror/checksum: PASS.**
# My Diary — Web 683 Re-applied from Web 682 — Deleted Notes Button Label — Publisher PASS / Phone Test Pending — 2026-12-13

- User clarified the intended sequence: restore the exact user-confirmed Web 682 baseline first, then apply only the requested button-label change as Web 683.
- With safety backup branch `backup/pre-trash-button-label-web683-2026-12-13` retained, PR #837 temporarily withdrew the prior Web 683 feed and restored the exact Web 682 files/feed. Merge commit: `e144be09554104360ada322758f7653c1f030451`. The diff restored the original Web 682 button wording and Web 682 checksum/feed.
- Starting from that restored Web 682 Main state, reapplied the exact wording-only change in PR #838: old **Chune hue hamesha ke liye mitaayein** → new **Hamesha Ke Liye Hataayein**. PR #838 merged as `1827401966ef517714125f680e06d2582b5e9519`.
- Final Main `web-source/index.html` and `diary-web/index.html` are identical at Git blob SHA `46197effc516a44f7c179fcc0bee2b89c17854bc`. Old wording count is 0; new wording count is 1. Only the intended button label differs from Web 682.
- Main `latest.json` advertises Web Update **683** with web SHA-256 `4a8613864de61c84a1e59fba172343361a366b2746ec61fcff47ec6f4d029d61`. Publisher workflow #1022 / run `49097548993` completed **SUCCESS**.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build/change. Web-only wording change; selection/deletion logic, PIN, notes, photos, saved data, native Android code, unrelated Diary features, and MUAZZIN are untouched.
- **Check for Update / Phone Test: PENDING user confirmation.** Do not mark PASS until user tests and confirms.

---

# My Diary — Deleted Notes Long-Press Multi-Select — Web Update 682 — Check for Update PASS + Phone Test PASS — 2026-12-13

- User approved adding multi-select to **🗑️ Delete Ki Huwi Note**. A 550ms long-press anywhere on a deleted-note card (excluding its individual Restore/Delete action buttons) enters selection mode and selects the held note. Pointer movement cancels the hold so normal scrolling remains usable.
- In selection mode, tapping another deleted-note card toggles its selection. A sticky toolbar shows the selected count, **Chune hue hamesha ke liye mitaayein**, and **Radd Karein**. Bulk deletion asks for confirmation and filters only the selected IDs from the trash store; it does not modify active Diary notes. Individual Restore and Delete Forever remain available.
- Normal tap on the note title still expands/collapses the note preview. The existing 30-day expiry display and PIN-locked note preview behavior remain.
- Safety backup branch: `backup/pre-trash-multiselect-web682-2026-12-13`. Feature branch: `fix/trash-longpress-multiselect-web682-2026-12-13`. PR #835 merged to Main as `d4fd841651605964008369097bec0c0eb48238e4`.
- Only `web-source/index.html`, `diary-web/index.html`, and `latest.json` changed in the PR. Source and mirror re-fetched from Main are byte-identical at Git blob SHA `93bae972ec11b9967e571757d280bbd44e90fbb1`.
- Main `latest.json` advertises Web Update **682**, web SHA-256 `7dd2c50e37b2ca3b0ad1eea2d4cee6f56537147f5f54812fdfeaf87b37052efa`, with release notes for deleted-note multi-select. Manifest retains APK My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`.
- Static checks: both HTML mirrors identical; inline JavaScript syntax parse passed; checked that long-press selection, tap-to-toggle, confirmed bulk deletion, individual Restore, individual Delete Forever, and exclusion of action buttons are present. No push workflow run was returned for the merge commit; do not claim publisher-workflow PASS.
- Web-only. No APK build/change, native Android code, PIN, active notes, photos, unrelated Diary features, or MUAZZIN changes.
- User confirmed on 2026-12-13: **Check for Update: PASS** and **Phone Test: PASS**. Web Update 682 is now user-confirmed PASS.

---

# My Diary — Web 681 Rollback — Check for Update PASS + Phone Test PASS — 2026-12-13

- User confirmed after restoring the approved Web 681 bundle: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 681 remains the only active web update in `latest.json`; no later web version was created.
- Re-verified live update feed: `webVersion: 681`; advertised web SHA-256: `d1a83ba57d8ba4ce27bc37b6b607d0522995901e1ef4d3a6f2e8172e17e5a3e5`.
- Re-verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `f7ea3f73b48203e94c3b882aee7e95a0594aec59`).
- Web-only publisher workflow run `49088198756` completed successfully.
- Safety backup remains `backup/pre-rollback-web681-2026-12-13`; Web 682–684 commits remain in recovery history but are withdrawn from the active update feed.
- APK remains My Diary `1.0.233`, versionCode `232`; no APK build or change. No PIN, notes, photos, saved data, native code, or MUAZZIN changes.
- **Final status for restored Web 681: Check for Update PASS; Phone Test PASS (user-confirmed).**

---

# My Diary — Rollback to Web Update 681 — Web 682–684 Withdrawn from Active Feed — 2026-12-13

- User approved restoring **Web Update 681** as the only active/final web bundle because Web 681 is the last user-confirmed Check for Update PASS + Phone Test PASS. Web 681 is the selected-only yellow dashed outline in Button Set Karein.
- Safety backup created before rollback: branch `backup/pre-rollback-web681-2026-12-13`, verified at pre-rollback Main commit `31c2d3abe43a97c9c154a360f0ad5c46b134c6d7`. This preserves the complete pre-rollback state, including the Web 682–684 files and history, for recovery/audit.
- Restored `web-source/index.html` and `diary-web/index.html` to the exact Web 681 published bytes (Git blob SHA `f7ea3f73b48203e94c3b882aee7e95a0594aec59`); the two mirrors are byte-identical.
- Restored `latest.json` to the Web 681 manifest: `webVersion: 681`, SHA-256 `d1a83ba57d8ba4ce27bc37b6b607d0522995901e1ef4d3a6f2e8172e17e5a3e5`, and the Web 681 release notes. APK identity remains My Diary `1.0.233`, versionCode `232`, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`.
- Web Updates **682, 683 and 684 are withdrawn from the active update feed**. Their commits and feature/backup branches are retained as audit/recovery history; they are not deleted destructively. The pre-rollback backup branch remains available.
- The installed native updater checks the advertised web checksum against the installed HTML and downloads when they differ; restoring Web 681's checksum/content therefore requests the exact Web 681 bundle without changing the APK. This rollback does not claim a new phone test; the restored bytes are the same Web 681 build the user previously confirmed PASS.
- No APK build, APK change, PIN/note/photo/data change, native code change, or MUAZZIN change. After rollback, verify Main `latest.json`, both HTML mirrors, checksum, and this register entry before declaring repository rollback complete.

---

# My Diary — Web 684 Update Delivery Failed on Phone — Native Updater Repair Required — 2026-12-13

- Web Update **684** is present in live `latest.json` (web SHA-256 `eac3d563dc0dc7c04f22a26abd04bdcce5e4eecf2727d41d8c84b70e51d6c354`) and the publisher workflow #1017 / run `49086072389` completed successfully. This confirms repository publication only; it does **not** confirm phone installation.
- User tested **Check for Update** and reported the exact failure: `Diary update nahi ho saka`; reason: `/data/user/0/com.personal.diaryapp/files/diary-web/index.html.part: open failed: ENOENT (No such file or directory)`. The dialog stated notes, photos and PIN data were not touched.
- **Check for Update / phone installation: FAIL. Phone Test for Web 684: NOT PASS.** Do not describe Web 684 as installed or working on the phone.
- Audited current `scripts/add_online_diary_updates.py`: its generated native Kotlin updater checks `if (!dir.exists() && !dir.mkdirs())`, then opens `diary-web/index.html.part`. This does not validate that an already-existing `diary-web` path is actually a directory, and there is no visible serialization guard around concurrent update attempts. The observed ENOENT is consistent with a missing/non-directory parent at file-open time; exact on-device filesystem state is not available, so do not claim that sub-cause is proven.
- The repair belongs in the native updater generator and requires a newly signed APK; a web-only update cannot change the installed APK's Kotlin updater. Current `.github/workflows/build-diary-from-zip.yml` has the build job explicitly disabled with `if: ${{ false }}` (recorded user instruction: APK builds intentionally disabled). Do not silently enable/build/publish an APK. Preserve package `com.personal.diaryapp`, signing identity, existing user data and all current app features. Before any APK build, obtain explicit user approval to enable the required native repair build, then follow the existing release guards.
- Keep the current Web 684 feed and payload unchanged while diagnosing/fixing the native delivery path. No Web 685 version bump as a workaround. My Diary only; MUAZZIN untouched.
- Master Register correction: this failure record supersedes the prior Web 683 “latest” heading for current status. APK baseline remains **1.0.233 / versionCode 232**; Web 684 is published but not successfully installed on the phone.

---

# My Diary — Deleted Notes Full-Card Long-Press Select — Web Update 683 — Publisher PASS / Phone Test Pending — 2026-12-13

- User requested multi-select in 🗑️ **Delete Ki Huwi Note**. Root cause: the 550ms long-press handlers were attached only to the note-title toggle, not the full deleted-note card.
- Fix: move the existing long-press gesture to the entire deleted-note card. Long-press anywhere on the card opens the existing action menu; the note is selected only after tapping **Select Karein**. Subsequent taps toggle selection. The Restore/Delete Forever action area is excluded from long-press handling.
- Preserved normal title tap/expand, the existing Select menu, selection toggling, bulk delete, individual Restore, and individual Delete Forever. No unrelated Diary features or native Android code changed.
- Verified backup branch: `backup/pre-trash-card-longpress-web682-2026-12-13`; its source blob SHA matched the pre-edit Main source `4862923209987c741ce28af4bb83f4f4a54082a8`.
- Feature branch: `fix/trash-card-longpress-select-web683-2026-12-13`. PR #833 merged to Main as `062592a7c0df857590efe880591be1be40e7961f`.
- Only `web-source/index.html` and `diary-web/index.html` changed for the feature; both re-fetch identically at Git blob SHA `68420e33e069a2df3dc4f6d1fe5ada5cd3ec8543`.
- Main `latest.json` advertises Web Update **683**, with web SHA-256 `d815905e6a4a94bce7faafcd673f88f99c234cdd24b55dc6af67c0aae2089cd5`. Feed and both mirrored files were re-fetched and verified.
- Publisher workflow #1014 / run `49084658382` completed **SUCCESS**. Manifest publish/verification workflow #1015 / run `49084716623` completed **SUCCESS**; its log confirms the source, mirror, and advertised checksum match, so no extra mirror rewrite was needed.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. Web-only; no APK build or native changes. My Diary only; MUAZZIN untouched.
- **Publisher/source/mirror/feed verification: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Test on phone: open Delete Ki Huwi Note, long-press different areas of a deleted-note card, confirm Select menu appears; tap Select and verify selection; tap another note to toggle it; verify Restore and Delete Forever still work individually.

---

# My Diary — Button Set Karein Selected-Only Position Outline — Web Update 681 — Check for Update PASS / Phone Test PASS — 2026-12-13

- User explicitly confirmed on 2026-12-13: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **681**.
- Fix: in **Button Set Karein → Position badalne ke liye**, the yellow dashed outline now appears only around the currently selected control. Selecting **Me** outlines only Me; selecting **×** outlines only ×; selecting **Clock** outlines only Clock. The other two controls do not show the outline.
- Minimal implementation: replaced the shared all-three outline selector with a selected-control CSS class and update that class when Position mode is entered/changed. Existing selected-target drag/touch-action handling, size controls, Save/Reset behavior, Clock behavior, and other Me/× controls remain unchanged.
- Safety backup branch: `backup/pre-selected-only-button-outline-web680-2026-12-13`. Feature branch: `fix/selected-only-button-outline-web681-2026-12-13`. PR #828 merged to Main as `cb68c826e5dbabb851a54e0e4fbef7f1d23ae111`.
- Only mirrored files `web-source/index.html` and `diary-web/index.html` changed for the feature. They are byte-identical at Git blob SHA `f7ea3f73b48203e94c3b882aee7e95a0594aec59`. Verified selected-only CSS and class logic are present, and the old all-three outline selector is absent.
- Main `latest.json` advertises Web Update **681**, web SHA-256 `d1a83ba57d8ba4ce27bc37b6b607d0522995901e1ef4d3a6f2e8172e17e5a3e5`. Post-publish re-fetch verified the advertised version/checksum and identical source/mirror.
- Web publisher workflow #1008 / run `49075198386` completed **SUCCESS**. No APK build or native Android changes were made.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No notes, photos, PINs, saved data, unrelated Diary features, or MUAZZIN files were changed.
- **Check for Update: PASS — user confirmed 2026-12-13. Phone Test: PASS — user confirmed 2026-12-13.** My Diary only; MUAZZIN untouched.

---

# My Diary — Button Set Karein Clock Position Dashed Outline — Web Update 680 — Check for Update PASS / Phone Test PASS — 2026-12-13

- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** for Web Update **680** on 2026-12-13.
- Fix: while **Position badalne ke liye** mode is active, the Clock now displays the same yellow dashed movement outline already shown on the Me and × controls. The Clock's inline default outline is overridden only during Position mode; outside that mode its normal outline remains.
- Minimal scope: only the narrowly scoped Clock outline CSS override was added to `web-source/index.html` and `diary-web/index.html`. No position/size logic, heading layout, Me/× behavior, notes, photos, PINs, native APK, or unrelated Diary functions were changed.
- Safety backup branch: `backup/pre-clock-position-outline-fix-web679-2026-12-13`. Feature branch: `fix/clock-position-outline-inline-style-web680-2026-12-13`. PR #827 merged to Main as `00e297e5dbfd48ff81089f9ed75c9c8fbafb490c`.
- Source and mirror are byte-identical at Git blob SHA `45b3f24ad0c324a8c3642d3e29a9e6dcf7a0814b`. Main `latest.json` advertises Web Update **680**, web SHA-256 `3220dfbaa51d128d97b09e1f1d583dca7c39fc2fc10216d48ebef36e0fe1ead4`.
- Web publisher workflow #1006 / run `49074555817` completed **SUCCESS**. Post-publish verification confirmed Web 680, the Clock override in source, and identical source/mirror files.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, signing, native Android change, or APK release was performed. My Diary only; MUAZZIN untouched.
- **Check for Update: PASS — user confirmed 2026-12-13. Phone Test: PASS — user confirmed 2026-12-13.**

---

# My Diary — Button Set Karein Clock Spacer Live-Size Correction — Web Update 679 — Phone Test Pending — 2026-12-12

- User reported that the Notes-page Clock still caused the full Diary heading background/border to shrink and the Clock to drop below its saved position after closing and reopening Diary. Web 678's one-time next-frame remeasurement had not solved the real-device issue; do not mark Web 678 as phone PASS.
- Corrective root cause addressed: the saved Clock spacer could be measured while the detached/just-opened header was still settling, and a single frame was not reliable on mobile. The spacer now re-synchronizes its width and height with the actual Clock using `ResizeObserver` on the live header and Clock, and opening Diary waits two animation frames before remeasurement. Spacer style writes are skipped when dimensions have not changed.
- Scope is only the Notes-page Clock layout preservation. Saved Clock coordinates and size, Button Set Karein selector/drag/Save/Reset, Me and × controls, heading design, notes, photos, PINs, and all unrelated Diary features remain unchanged.
- Safety backup branch: `backup/pre-clock-spacer-live-resize-web679-2026-12-12`. Feature branch: `fix/clock-spacer-live-resize-web679-2026-12-12`. PR #826 merged to Main as `d34efd82c9ca7b3b76709fa6f4889dfe02af7a19`.
- Source and mirror are byte-identical at Git blob SHA `3697841c76096c294a9bba05a121bf6061ff3af0`. Independently computed UTF-8 SHA-256: `8b8ea0ff512fefa9810f655956972f0de21901333aad6261159632329b02e7b4`; Main `latest.json` advertises Web Update **679** with this exact checksum.
- Publisher workflow: no GitHub Actions run was returned for the connector-created Main commit, so no publisher workflow SUCCESS is claimed. The source, mirror, and feed were synchronized directly; post-commit re-fetch verification is still recorded separately below.
- APK remains My Diary **1.0.233 / versionCode 232**, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`; no APK build, signing, native Android change, or APK release. My Diary only; MUAZZIN untouched.
- **Check for Update: pending user confirmation. Phone Test: pending user confirmation.** After applying Web 679, test: move Clock with Button Set Karein, Save, fully close Diary, reopen it, and confirm the full heading background/border retains its height and the Clock remains at the saved position.

---

# My Diary — Button Set Karein Option Tap Keeps Menu Open — Web Update 675 — Check for Update PASS — Phone Test PASS — 2026-12-12

- User reported that tapping an option inside **Button Set Karein** caused the whole Me settings page to close. The Button Set Karein opening button itself had previously worked correctly and must remain unchanged.
- Root cause: after Web 674 moved `#diaryDiaryMePanel` out of `meWrap` and anchored it directly below the full Diary heading, the overlay outside-tap handler still treated only `meWrap` as inside. Taps on the Button Set Karein selector and controls bubbled to the overlay and closed the Me page.
- Minimal fix: the outside-tap guard now also checks `!mePanel.contains(e.target)`. This keeps the entire Me settings page open when tapping Button Set Karein's target selector, size slider, Position, Save, Reset, and Band controls. The existing Button Set Karein opening button, editor UI, selected-target logic, size/position behavior, and Me/×/Clock controls remain unchanged.
- Safety backup branch: `backup/pre-button-set-option-tap-menu-close-web675-2026-12-12`. Feature branch: `fix/button-set-option-tap-keeps-menu-open-web675-2026-12-12`. PR #820 merged to Main as `a38976425694cb864b4c832353c52a4dd0f03a9c`.
- Only `web-source/index.html` and `diary-web/index.html` changed for the feature. They are byte-identical at Git blob SHA `a0d29e7d32946aa207b91827ead004890f79adea`; the corrected outside-tap guard occurs exactly once. No other feature files changed.
- Web publisher workflow #995 / run `48973800290` completed SUCCESS. Because the PR included both mirrored HTML files, the publisher first repaired the stale checksum; the feed was then explicitly advanced to Web Update **675**. Publisher workflow #996 / run `48973894070` completed SUCCESS. Main `latest.json` advertises Web Update **675**, web SHA-256 `411dfab123b06399b2abb20018d7b7e947b984a47f5652fc74b496193b093e1b`, matching the publisher-computed checksum.
- APK remains My Diary **1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`; no APK build, signing, native Android change, or APK release. No notes, photos, PINs, saved data, unrelated Diary features, or MUAZZIN files changed.
- **Check for Update: PASS — user confirmed on 2026-12-12. Phone Test: PASS — user confirmed on 2026-12-12**, including the Web 675 Button Set Karein menu-tap fix. The menu remains open for option selection; recorded as user-confirmed PASS. APK remains unchanged. My Diary only; MUAZZIN untouched.

---

# My Diary — Button Set Karein Clock Selection Fix — Web Update 671 — Phone Test Pending — 2026-12-12

- User reported that selecting **Clock** in the existing **Button Set Karein** editor still left **Me** selected. Root cause: the target change handler explicitly mapped only `close` to × and mapped every other value (including `clock`) back to `me`.
- Minimal fix: the handler now accepts all three valid values (`me`, `close`, `clock`) and preserves the selected target. The existing Clock size range (75%–120%), Save/Reset persistence, Clock fixed-position behavior, and Me/× controls are unchanged.
- Safety backup branch: `backup/pre-clock-selection-fix-web670-2026-12-12`. Feature branch: `fix/clock-target-selection-web670-2026-12-12`. PR #812 merged as `96111abfd2710aea5deb859b09c2b945106bbfc2`.
- Only `web-source/index.html` and `diary-web/index.html` changed; both are byte-identical at Git blob SHA `ec5940443e5d5169e8ce5a226791c9bc176a005b`. Diff is exactly one target-handler line in each mirrored file (1 addition, 1 deletion per file). The old faulty handler is absent and the corrected handler occurs once.
- Web publisher workflow #987 / run `48969055477` completed **SUCCESS**. Main `latest.json` now advertises Web Update **671** with web SHA-256 `b6f20db612e0d453e454a371a75f456b6716ec370fa7bcdcde1df3ff0fec2127`; this independently matches the publisher-computed SHA-256. APK remains My Diary **1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`; no APK build or native Android change.
- **Check for Update: PENDING — user confirmation required. Phone Test: PENDING — user must confirm Clock can be selected, the slider resizes Clock (not Me), Save persists after reopening, Reset restores 100%, and Me/× controls remain correct. Do not mark PASS until user confirms.** My Diary only; MUAZZIN untouched.

---

# My Diary — Note Share 3D Text Enhancement — Web Update 667 — Check for Update PASS + Phone Test PASS — 2026-12-12

- User requested that Note Share receive a further visual improvement and specifically clarified that the scope is **Note Share only**, not the whole Diary.
- Added restrained, crisp 3D depth and a light highlight to the composed Note Share PNG's note title, note body text, masthead and footer. The final text pass preserves the user's selected text colour, font, size, alignment, underline, line wrapping and saved image geometry. Existing parchment/plum/gold artwork and purple 3D borders remain.
- No editor UI, note content/data, save/edit logic, PIN, native Android code, APK, other Diary features, or MUAZZIN files were changed. APK remains My Diary **1.0.233 / versionCode 232**; no APK build or release.
- Safety backup branch: `backup/pre-note-share-3d-text-web666-2026-12-12`. Feature branch: `design/note-share-3d-text-web667-2026-12-12`. PR #807 merged to Main as `b2639f258d319a1f5574925f3571b9da0ea5a500`.
- Source and mirror are byte-identical at Git blob SHA `6ce99b62c65127d99ee3080415f83a11a2493905`. Both inline JavaScript blocks passed syntax parsing. Diff review confirmed exactly the two mirrored HTML files changed, each with 18 additions and 4 deletions.
- Web publisher workflow #977 / run `48942634648` completed **SUCCESS**. Main `latest.json` was advanced to Web Update **667**, with web SHA-256 `7790845bbac1234ac5837b4a351161e696fb765beb41ab4bf6f23cf086c18a50`. APK version and checksum remain unchanged.
- **User-confirmed result: PASS.** User confirmed on 2026-12-12 that Check for Update and Phone Test both passed for Web Update 667. My Diary only; MUAZZIN untouched.

---

# My Diary — Premium Note Share Artwork — Web Update 665 — Check for Update PASS + Phone Test PASS — 2026-12-12

- Web Update **665** contains the premium Note Share artwork: warm parchment background, plum masthead/footer and subtle gold detailing.
- PR #805 merged as `d513df13cbb4764be8b16c661f2f3d4c5f84d30b`. Source/mirror Git blob SHA: `517cd63c9b10105625c683c7c85b8ae2c354a673`.
- Web publisher workflow #973 / run `48939551679` completed **SUCCESS**; follow-up publisher workflow #974 / run `48939595324` also completed **SUCCESS**. Main `latest.json` was verified at Web Update **665**, web SHA-256 `19b631db321008d41014c713d4118b99b450cf6015800211f31cc13f04fa835e`.
- **User-confirmed result: PASS.** User clarified on 2026-12-12 that the Web 665 premium design work was received through Check for Update and passed the phone test. Therefore **Check for Update: PASS; Phone Test: PASS** for Web 665. Web Update 666 is the further-improved purple 3D border version and is separately recorded below, also with both PASS confirmations.
- APK remains **My Diary 1.0.233 / versionCode 232**; no APK build/release. My Diary only; MUAZZIN untouched.

---

# My Diary — Purple 3D Borders Only for Note Share — Web Update 666 — Check for Update PASS + Phone Test PASS — 2026-12-12

- User explicitly confirmed **Check for Update PASS** and **Phone Test PASS** for Web Update **666** on 2026-12-12.
- This confirms the purple-coloured 3D border treatment for the Note Share artwork: empty note boxes, title/body panels, attached-photo frame, outer page outline, masthead outline and footer outline. The effect changes **borders only**.
- Existing panel/frame fills, note text, font and formatting, saved image crops/positions, panel dimensions, content colours, PNG filename `Diary-Diary-Note.png`, Android `DiaryNativeShare` bridge, Web Share and download fallback remain unchanged.
- Release details: PR #806 merged as `0da3411e48e6e43a72be1edd1a3372705fb06045`; backup branch `backup/pre-purple-3d-share-borders-web665-2026-12-12`; source and mirror byte-identical at Git blob SHA `1068acefe6e6f26f74cd45d69211ebd53d64d54c`; Web publisher workflow #976 / run `48940072590` completed SUCCESS.
- Main `latest.json` was rechecked and advertises Web Update **666**, web SHA-256 `358a7b8bf39fec04feb909db302f8f5b4f8ed34b93b1497a5905a3607b7c08a2`. APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`; no APK build or release was performed.
- **Check for Update: PASS — user confirmed on 2026-12-12. Phone Test: PASS — user confirmed on 2026-12-12.** This records the user's explicit confirmation; no additional device observations are inferred. My Diary only; MUAZZIN untouched.

---

# My Diary — Purple 3D Borders Only for Note Share — Web Update 666 — 2026-12-12

- User requested purple-coloured 3D effect on all borders around empty note boxes and photo frames, **borders only**.
- Updated only the composed Note Share artwork in `shareNote()`: purple gradient border with a subtle dark lower shadow and light inner highlight. Applied to title/body panels (including empty panels), attached-photo frame, outer page outline, masthead outline and footer outline.
- Panel/frame fills, note text, font/formatting, saved image crop and positions, panel dimensions, content colours, PNG filename, Android `DiaryNativeShare` bridge, Web Share and download fallback remain unchanged. No editor UI, note save/data logic, PIN, native APK or MUAZZIN files changed.
- Safety backup branch: `backup/pre-purple-3d-share-borders-web665-2026-12-12`. Feature branch: `design/purple-3d-share-borders-web666-2026-12-12`. PR #806 merged to Main as `0da3411e48e6e43a72be1edd1a3372705fb06045`.
- Source and mirror are byte-identical at Git blob SHA `1068acefe6e6f26f74cd45d69211ebd53d64d54c`. Both inline JavaScript blocks pass syntax parsing. Diff inspection confirms only the two mirrored HTML files changed.
- Main `latest.json` advertises **Web Update 666**; verified web SHA-256 is `358a7b8bf39fec04feb909db302f8f5b4f8ed34b93b1497a5905a3607b7c08a2`. APK remains **1.0.233 / Code 232**, APK SHA-256 unchanged; no APK build/release.
- Web publisher workflow #976 / run `48940072590` completed **SUCCESS**. Main feed Web Update 666 and its SHA-256 were re-fetched and verified after publishing. **Later user confirmation (2026-12-12): Check for Update PASS and Phone Test PASS.** The explicit confirmation is recorded in the current top entry for Web 666; this older implementation note is updated to avoid a contradictory pending status.

---

# My Diary — Premium Note Share Artwork — Web Update 665 Advertised — 2026-12-12

- User approved a refreshed premium diary-style design for the composed Note Share PNG. The change is limited to the artwork styling inside `shareNote()`: warm parchment background, subtle plum outer edge, dark plum masthead and footer, and restrained gold detailing.
- Preserved the saved note title/body text, editor font and formatting, image crops/positions, saved panel geometry, optional attached photo, combined PNG output, filename `Diary-Diary-Note.png`, Android `DiaryNativeShare` bridge, Web Share, and download fallback. No note editor UI, save/edit logic, note data, PIN, native code, APK, or MUAZZIN files were changed.
- Safety backup branch: `backup/pre-premium-note-share-web664-2026-12-12`, created from the pre-change Main baseline. Feature branch: `design/premium-note-share-web665-2026-12-12`. PR #805 merged to Main as `d513df13cbb4764be8b16c661f2f3d4c5f84d30b`.
- Source and mirror are byte-identical at Git blob SHA `517cd63c9b10105625c683c7c85b8ae2c354a673`. Static diff inspection confirms only the share artwork block changed in each mirrored HTML file.
- Web-only publisher workflow #973 / run `48939551679` completed **SUCCESS**. The publish workflow initially retained Web 664 because the feature branch already contained the exact source/mirror pair; the feed was therefore explicitly advanced to Web Update **665** in a separate `latest.json` commit. Main `latest.json` advertises Web 665 with web SHA-256 `19b631db321008d41014c713d4118b99b450cf6015800211f31cc13f04fa835e`; APK identity remains 1.0.233 / Code 232 and APK SHA-256 is unchanged. Source and mirror remain identical at blob SHA `517cd63c9b10105625c683c7c85b8ae2c354a673`. Follow-up publisher workflow #974 / run `48939595324` also completed **SUCCESS**. Inline JavaScript syntax checks passed for both script blocks. User later explicitly confirmed on 2026-12-12 that Web Update 665 passed Check for Update and the phone test. See the top Web 665 PASS entry.
- APK remains My Diary **1.0.233 / versionCode 232**; no APK build or release was performed. **Check for Update: PASS — user confirmed on 2026-12-12. Phone Test: PASS — user confirmed on 2026-12-12.**

---

# My Diary — New Note Save Verification Popup Wording — Web Update 664 — Check for Update PASS + Phone Test PASS — 2026-12-12

- User explicitly confirmed **Check for Update PASS** and **Phone Test PASS** for Web Update **664** on 2026-12-12.
- User requested a clearer success report for creating a **new note**. The new-note branch now displays: `Note Save Ho Gaya.`, `Save Karne Se Pehle Notes : N The`, `Storage Mein Ab Notes: N Ho Gaye`, and `Screen Par Ab Notes: N Hain`, followed by the existing `Report Copy Karein` action.
- The existing **old-note edit** wording remains unchanged: `Note Edit Save Ho Gaya.`, `Edit Karne Se Pehle Notes: N The`, `Storage Mein Ab Notes: N Hi Hain`, and `Screen Par Ab Notes: N Hain`. The report-copy action and save-failure behavior remain unchanged.
- Safety backup branch: `backup/pre-new-note-save-wording-web663-2026-12-12`. Feature branch: `fix/new-note-save-wording-web664-2026-12-12`. PR #803 merged to Main as `3804a52360dd19827a7a2129475ec09752b90e20`; feature change was limited to `web-source/index.html` (1 addition, 1 deletion).
- Web-only publisher workflow #972 / run `48920290606` completed **SUCCESS**. Post-publish verification confirmed `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `871998d11d1dac95fdb2bd6a0518dd4cbabdbcb4`. Live `latest.json` advertises **Web Update 664** with web SHA-256 `cf0f8befd455f304d7d65332f4afcd4a2b9e731787e0694ab9f2a32fa9e319db`.
- APK remains My Diary **1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`; no APK build, signing, or release was performed. No native code, saved data, PINs, unrelated Diary features, or MUAZZIN files were changed.
- **Check for Update: PASS — user confirmed on 2026-12-12. Phone Test: PASS — user confirmed on 2026-12-12.** This records the user's explicit confirmation; no additional device observations are inferred.

---

# My Diary — Backup Success Popup Wording — Web Update 662 — Check for Update PASS + Phone Test PASS — 2026-12-12

- User requested changing the existing Roman Hindi backup success popup from **“Backup taiyar hai.”** to **“Backup Mobile Me Save Ho Gaya”**.
- Minimal change: exactly one string in `web-source/index.html` was changed. The Android `saveBackup` success callback still displays the success message only when `saved` is true; the failure message, exception handling, browser-download fallback, and cancel/failure behavior were not changed. English and Hindi translations remain unchanged.
- Safety backup branch: `backup/pre-backup-success-popup-text-web661-2026-12-12`. Feature branch: `fix/backup-saved-popup-wording-web662-2026-12-12`. PR #801 merged to Main as `ab5e4406626cb785d5219cdb5779e2df2e2b361d`; PR changed exactly one source file with 1 addition and 1 deletion.
- Static verification: Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `942f8af3c7ea8d744c1dda8f870e4820243de50b`. Independently calculated UTF-8 SHA-256 is `dd268ec8689cd986be157e85a7cb84eca1ba86c7a395344da629cb91a8462ee4`, matching `latest.json`. The feed advertises **Web Update 662** and describes the new popup wording. Source inspection confirms the native success/failure callback remains unchanged apart from the localized success string.
- APK remains My Diary **1.0.233 / versionCode 232**; no APK build, signing, or release was performed. No native code, saved data, PIN, other Diary features, or MUAZZIN files were changed.
- **User-confirmed result: PASS.** On 2026-12-12, the user explicitly confirmed **Check for Update PASS** and **Phone Test PASS** for Web Update 662. The user confirmed the update was received and tested on the phone; this records the user's confirmation.

---

# My Diary — Keep APK 1.0.233 / Code 232 / Web 659; Disable Future APK Builds — 2026-12-11

- User requested that APK 1.0.233 / versionCode 232 / Web Update 659 remain the last APK and that no newer APK be built.
- Confirmed Main already contains only the canonical APK files `My-Diary.apk` and `My-Diary-1.0.233.apk` at the 1.0.233 baseline; no newer APK file is present in the repository root. The Releases API returned no releases/assets.
- Created safety branch `backup/pre-stop-apk-builds-2026-12-11` from pre-change Main commit `fb4d59d19de6853d1dc82cac75228761b6a1a685`.
- Disabled the only APK build workflow by adding a job-level unconditional false guard to `.github/workflows/build-diary-from-zip.yml`. Web publisher workflows were not changed. This prevents automatic or manually dispatched runs of this workflow from executing the APK build job.
- GitHub Actions artifact inventory showed later APK artifacts for 1.0.234 and 1.0.235 (including debug/signed and unsigned release artifacts). The connected GitHub actions exposed read/download but no artifact-delete operation, so those historical artifacts could not be deleted in this session. No claim of deletion is made.
- Kept APK 1.0.233 / Code 232 and Web Updates 660–661 unchanged. No MUAZZIN files touched. Future APK build requests should remain blocked unless the user explicitly reverses this instruction.

---

# My Diary — Edited Note Timestamp Label + Dark Bold Styling — Web Update 661 — Check for Update + Phone Test PASS — 2026-12-11

- User requested the existing note-edit timestamp to read **“Note Badla gaya: [date and time]”** and appear dark black and bold. The existing timestamp value and save/update behavior remain unchanged; only its Roman Hindi label and scoped display styling were changed.
- Minimal change in `web-source/index.html`: changed the localized label from `Badla gaya` to `Note Badla gaya`, applied the `diary-note-updated` class to the existing expanded-note timestamp, and added scoped styling for bold black text on a white backing. No note data, save logic, buttons, PIN, Private Locker, other Diary features, native Android code, APK, or MUAZZIN files were changed.
- Safety backup branch: `backup/pre-note-updated-label-web661-2026-12-11`. Feature branch: `fix/note-updated-label-dark-bold-web661-2026-12-11`. PR #799 merged to Main as `58990229919e2bd3a05565e92034d0f25a3771bb`; exactly one source file was changed (`web-source/index.html`, 3 additions and 2 deletions).
- Web publisher workflow #968 / run `48762244934` completed **SUCCESS** and published **Web Update 661**. Post-publish verification: `web-source/index.html` and `diary-web/index.html` are identical at Git blob SHA `97cc85037497373149bae7a4f928813113d0ff9c`. Live `latest.json` advertises Web Update **661** with web SHA-256 `44633f1e33bc47a454b584834256a3c56837dbdeb8b7acc49f06165e37f0b591`.
- APK remains My Diary **1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`; no APK build, signing, or release was performed.
- **User-confirmed result: PASS.** User explicitly confirmed **Check for Update PASS** and **Phone Test PASS** for Web Update 661 on 2026-12-11. This records the user's confirmation; no additional device observations are inferred. My Diary only; MUAZZIN untouched.

---

# My Diary — My Udhaar Hisaab Backup + Restore — Web Update 660 — Check for Update + Phone Test PASS — 2026-12-11

- User required My Udhaar Hisaab to be included in **Backup Banayein** and restored from the selected backup, while leaving every other function and code unchanged.
- Inspected the live Web 659 source and confirmed that My Udhaar Hisaab records use the existing `diary_me_features_v1` IndexedDB `records` store with `kind: 'udhaar'`. Its saved record contains the person/title, phone, direction, total amount, due date, details, and `payments` history. The old backup path omitted this record kind.
- Minimal change: extended only the existing backup/restore path in `web-source/index.html` to export the `udhaar` records as `myUdhaar`, validate them, and merge them back into the same existing records store. The restore retains record IDs and all fields including payment history; existing duplicate-ID protection remains. Older backup files without `myUdhaar` remain valid and restore as before.
- **Scope verified:** PR #798 changed exactly one source file, `web-source/index.html` (10 additions, 9 deletions). No UI, other feature logic, PIN, Private Locker, native Android code, APK, or MUAZZIN project was changed. Safety backup branch: `backup/pre-udhaar-backup-restore-web659-2026-12-11`.
- PR #798 merged to Main as `6d95d595bc86ab0209993136d70ebe12550de9f4`. JavaScript syntax parsing passed for both inline script blocks. A focused restore simulation passed: one Udhaar record and its payment history were restored into the shared records store, with the Udhaar count reported as 1.
- Web publisher workflow #966 / run `48746945490` completed **SUCCESS** and published **Web Update 660**. Its verified source SHA-256 is `b060d3a70a71d77bdc84db566911c4d79ca1b994da4fc748a2094174e9bc2264`. `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `3624f6b8090d65f248505e62b1896f7173a985c8`. `latest.json` advertises Web Update 660 and describes the Udhaar backup/restore change.
- APK remains My Diary **1.0.233 / versionCode 232**; no APK build, signing, or release was performed.
- **User-confirmed result: PASS.** User explicitly confirmed **Check for Update PASS** and **Phone Test PASS** for Web Update 660 / My Udhaar Hisaab Backup + Restore on 2026-12-11. This records the user's confirmation; no additional device observations are inferred. My Diary only; MUAZZIN untouched.

---

# My Diary — Web Update 659 — Check for Update + Phone Test PASS — 2026-12-11

- **User-confirmed status: PASS.** User confirmed that **Me → Check for Update** delivered Web Update **659** and that the phone test passed for the Lock Hataayein current-PIN keyboard auto-focus behavior.
- Scope remains exactly the six Me sections: Personal Calendar, Smart Reminder, My Kharcha, My Udhaar Hisab, My Documents, and My Memories. Tapping **Lock Hataayein** focuses the current-PIN input immediately so the mobile keyboard can open without a second tap.
- **PIN Badlein and all other PIN-entry flows remain unchanged.** No saved data or APK was changed for this web update.
- Verified current `latest.json` still advertises My Diary **1.0.233 / versionCode 232 / Web Update 659**, with the release note matching the behavior above.
- This entry records the user's explicit Check for Update and Phone Test PASS confirmation; no additional device observations are inferred. My Diary only; MUAZZIN untouched.

---

# My Diary — Restore APK 1.0.233 / Web Update 659 Feed — PUBLISHED TO MAIN — 2026-12-11

- User explicitly requested that the original APK **1.0.233 / versionCode 232** and **Web Update 659** be available again through the Check for Update feed.
- Main was restored to the exact user-confirmed baseline commit `2a7e6bec81611a8238f6082f042b9d1aca61947a` from 2026-12-09. This restores the matching historical `My-Diary.apk`, `My-Diary-1.0.233.apk`, `latest.json`, and Web 659 source/mirror together; it does not rebuild or modify the separately retained original APK.
- Re-read Main `latest.json`: package `com.personal.diaryapp`, versionName **1.0.233**, versionCode **232**, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`, Web Update **659**, web SHA-256 `19c3fcbd281489c5fb1ed1460e03e79fb5d85411ffb7636b4a29664b91bc7046`.
- Verified `web-source/index.html` and `diary-web/index.html` are identical at Git blob SHA `29a67f3819c0f34ec3c92efb12c39c1f5fb9cffa`. Their bytes correspond to the Web 659 bundle recorded above.
- No phone-side Check for Update confirmation is claimed yet. Ask the user to check on the phone and report the exact message/version shown. My Diary only; MUAZZIN untouched.

---

# My Diary — Lock Hataayein PIN Keyboard Auto-Focus — Web Update 659 — Phone Test Pending — 2026-12-09

- User reported that in the six Me sections — 📅 Personal Calendar, ⏰ Smart Reminder, 💰 My Kharcha, 🤝 My Udhaar Hisab, 📁 My Documents, and 📒 My Memories — tapping **Lock Hataayein** opens the PIN box, but the mobile keyboard does not open until the user taps inside the already-open PIN box.
- Confirmed the exact cause in the current Main source: the current-PIN verification form in `meFeatureVerifyCurrent` was appended to the visible modal without focusing its input. The existing PIN box itself already opened correctly.
- Minimal fix: add an optional autofocus parameter to `meFeatureVerifyCurrent`; only the **Lock Hataayein** button passes it, and the current PIN input is focused immediately after the form is inserted. The **PIN Badlein** button does not pass autofocus. The ordinary section PIN entry, Diary master PIN, Private Locker, and all unrelated flows are unchanged.
- Safety backup branch: `backup/pre-lock-remove-keyboard-web658-2026-12-09`, created from pre-change Main commit `e14cf2c3ff0418314d6a03528950fbc8bc6f90f2`. Feature branch: `fix/lock-remove-pin-autofocus-web659-2026-12-09`.
- PR #791 merged to Main as `c6a24def9b8751299a399a64eee0b7c8643ac95d`. Diff verification: exactly one file, `web-source/index.html`, with 3 additions and 3 deletions; no other source paths changed.
- Web publisher workflow #961 / run `48293992470` completed **SUCCESS** and published **Web Update 659**. Post-publish verification: `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `29a67f3819c0f34ec3c92efb12c39c1f5fb9cffa`). `latest.json` advertises Web Update 659 with bundle SHA-256 `19c3fcbd281489c5fb1ed1460e03e79fb5d85411ffb7636b4a29664b91bc7046`; release notes specify the six sections and the Lock Hataayein-only behavior.
- APK remains My Diary **1.0.232 / versionCode 231**; no APK build, signing, or release was performed. Saved data, PIN values, notes, photos, and MUAZZIN were not changed.
- **Phone Test: PASS — user confirmed on 2026-12-09.** After receiving Web Update 659 through Me → Check for Update, the user explicitly confirmed: “Very nice very good 💯👍” and instructed “Phone Test Pass register update karo”. This is the user's PASS confirmation for Web Update 659. No additional device observations beyond the user's confirmation are inferred.

---

# My Diary — Show Live Size Percentage in Button Set Karein — Web Update 658 — Phone Test PASS — 2026-12-09

- User asked whether the number appears while changing the button size, then authorized the fix and required it to arrive through **Me → Check for Update**.
- Rechecked live Main source and identified the cause: the Size slider already updates its adjacent `<strong>` value (100%, 105%, etc.), but the broad CSS rule `#diaryDiaryMePanel strong{display:none!important}` hid it.
- Minimal fix: added exactly one scoped CSS override, `#diaryDiaryMePanel #diaryHeaderButtonLayoutEditor strong{display:inline!important}`. The general rule remains unchanged, so other hidden `strong` elements in the Me panel stay hidden. No JavaScript or saved-data format was changed.
- Safety backup branch: `backup/pre-button-size-number-web657-2026-12-09`. Feature branch: `fix/show-button-size-number-web658-2026-12-09`. PR #789 merged to Main as `1debd61ef7a095dc7d599e5e35ba602a24f28b1d`; PR diff confirms exactly one file and one CSS-line addition in `web-source/index.html`.
- Publisher workflow #959 / run `48258878747` completed **SUCCESS**. It published **Web Update 658**. Post-publish verification: `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `66e5d6813e61fe78ecd259dc42a85a95936854be`). `latest.json` advertises Web Update 658 with bundle SHA-256 `039a3db0e947c5bed22a21cbe08fcd03909d19062629a39b0d23cc36a20b98d2`; release notes specifically describe the percentage display. No APK build, signing, or release; APK remains My Diary 1.0.232 / versionCode 231. No MUAZZIN files touched.
- **Phone Test: PASS — user confirmed on 2026-12-09.** User instructed: “Good 👍👍👍 phone test pass register update karo”, confirming Web Update 658 passed the phone test after receiving it through Me → Check for Update. The register now records the user's confirmation; no additional device observations are inferred.

---

# My Diary — Home Screen Widget Settings Save Confirmation Popup — Web Update 657 — Phone Test PASS — 2026-12-09

- User requested the Home Screen Widget Settings save confirmation to use a popup like the World Clock popup, in the same location and contained inside the Widget Settings modal.
- PR #786 merged the narrowly scoped code change. Only `web-source/index.html` and its `diary-web/index.html` mirror were changed for the popup. The popup is attached to `widgetSettingsModal`, centered with safe-area padding, and retains the existing “Widget Settings save ho gayi.” message and close control. Save logic and widget actions remain unchanged.
- Safety backup branch: `backup/pre-widget-save-popup-web657-2026-12-09`. Feature branch: `fix/home-widget-settings-save-popup-web657-2026-12-09`. Code PR #786 merged as `ead1646dd3d11842f70323eafec966abe6836645`.
- Verification: source and mirror are byte-identical (Git blob SHA `012c8c4864a4779c72ddc335438401143d303e31`); JavaScript syntax check passed. Publisher workflow #957 / run `48213684805` completed SUCCESS, but its log showed it only repaired the stale checksum for Web 656 because the mirror had already been synchronized; it did not increment the web version. To make the already-merged Web 657 bundle available to Check for Update, this follow-up advances only `latest.json` to Web Version 657 and records the verified bundle SHA-256 `3d73353d16ed624d46526dd2960fcaa4f8b50756cd46a1990ecbb58fd4b041ec`.
- APK remains My Diary 1.0.232 / versionCode 231; no APK build, signing, or release. No MUAZZIN files touched.
- **Phone Test: PASS — user confirmed on 2026-12-09.** User instructed: “Phone Test Pass Register Update Karo”, confirming Web Update 657 passed the phone test. No additional device observations beyond this confirmation are inferred.

---

# My Diary — World Clock Country Time Difference Popup Centered on Full Mobile Screen — Web Update 656 — Phone Test PASS — 2026-12-09

- **Phone Test: PASS — user confirmed on 2026-12-09.** User instructed: “Phone Test Pass register update karo”, confirming the Web Update 656 phone test passed. No additional device observations beyond this confirmation are inferred.
- User tested Web Update 655 and reported that the result popup still appeared too high on the phone. Reinspection found the previous CSS centered the popup only within the relatively small `#diaryWorldClockCard`, not the full mobile viewport. The previous placement did not meet the user's explicit requirement.
- Corrected only the popup's overlay positioning: moved `#diaryWorldClockCountryPopup` from being a child of `#diaryWorldClockCard` to a sibling overlay inside the full-screen `#diaryWorldClockModal`. The World Clock modal itself is fixed to the viewport, so the popup can now center across the full mobile screen. Kept safe-area top/bottom padding for phone insets.
- The popup remains scoped to the open World Clock modal, not the Welcome Screen. Copy, × close, in-popup copy feedback, country selection, and dismissal behavior are unchanged. No other World Clock controls or Diary features were intentionally changed.
- Safety backup branch: `backup/pre-world-clock-screen-center-web655-2026-12-09`. Feature branch: `fix/world-clock-popup-screen-center-web656-2026-12-09`. Source commit on feature branch: `3f38fb126597fc8dad1630f9f50794145446aa75`.
- **Scope:** feature PR #785 changed only `web-source/index.html` (popup CSS/sibling placement) plus this Register entry. PR #785 merged to Main as `d5d1f4c4d599c1c4a0ac511d799e2c74f0cadf70`. Web publisher workflow #955 / run `48212009614` completed SUCCESS and published Web Update **656**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `23d63db78c577f0450e2d8ac8e57491242b1ad13`); `latest.json` advertises Web Update 656 with SHA-256 `4cab9d7d07e7043ca638e5197c639d941760ca0d049505fa4ddb714b20eacfc9`. The release note explicitly describes full-mobile-screen centering. APK remains 1.0.232 / versionCode 231; no APK build/sign/release. No MUAZZIN files touched.

---
# My Diary — World Clock Country Time Difference Popup Centering — Web Update 655 — Phone Test Pending — 2026-12-09

- User tested Web Update 654 and reported that the Country Time Difference popup appeared too high on mobile. User requested it be positioned in the middle.
- Adjusted only the popup overlay alignment in `web-source/index.html`: vertical alignment changed from `flex-start` with top padding to `center` with even 12px padding. Popup remains vertically centered inside the existing World Clock card (not the Welcome Screen).
- Copy, × close, copy feedback inside popup, and popup dismissal behaviour are unchanged.
- **Scope:** PR #784 merged to Main as `9e0fb58bf59ca766f9cf78a23feaac4418df594d`; exactly one file changed, one CSS line replaced (1 addition, 1 deletion). No other Diary features/data, native APK, or MUAZZIN files changed.
- Safety backup branch: `backup/pre-world-clock-popup-center-web654-2026-12-09`; feature branch: `fix/world-clock-popup-vertical-center-web655-2026-12-09`.
- Web publisher workflow #953 / run `48210659379` was triggered. Main source and mirror currently match (Git blob SHA `8e8d0d8dba29327cffc1dd9c7a56f9ea59cb13e4`); `latest.json` advertises Web Update 655 with SHA-256 `6c3b64dff40684346fed4af99bcafa72e7dd490f63787f8c8c852930ab6acf7f`. Confirm workflow #953 success before telling user update is available.
- APK remains My Diary **1.0.232 / versionCode 231**; no APK build/sign/release. No MUAZZIN files touched.
- **Phone Test: PENDING.** Do not mark PASS until user confirms popup is vertically centered on their phone and Copy/× still work.

---

# My Diary — World Clock Country Time Difference Popup — Web Update 654 — Phone Test Pending — 2026-12-09

- User requested a clean result popup for **World Clock → Country Time Difference**, located inside the existing World Clock section (not the Welcome Screen), positioned toward the upper part of the World Clock card, with Copy and × close controls inside it. The user explicitly required that copying must not create a separate bottom popup.
- Implemented a narrow web-only change in `web-source/index.html`: the two-country difference message now appears in an overlay nested inside `#diaryWorldClockCard`; the popup includes Copy and × controls; copy success/failure feedback stays inside the popup; closing dismisses it until a country selection changes. The previous inline difference result was removed from the bottom of the Country Time Difference panel.
- **Scope verified:** PR #783 changed only `web-source/index.html` (33 additions, 6 deletions). Existing country search, country time cards, World Clock city list, other Diary features, saved records, PIN, native Android app, and MUAZZIN project were not changed.
- Safety backup branch: `backup/pre-world-clock-result-popup-web653-2026-12-09`. Feature branch: `fix/world-clock-country-difference-popup-web654-2026-12-09`. PR #783 merged to Main as `7c682421f0c60f8b4582b792ee9568272c7e044d`.
- Web publisher workflow **#951 / run 48210148305 completed SUCCESS**. It published **Web Update 654**. Post-publish verification confirms `web-source/index.html` and `diary-web/index.html` are identical (Git blob SHA `3077fa94e234e8bb063e79c04ef9e37e628b8033`). `latest.json` advertises Web Update 654 with web SHA-256 `11bd3d186060ee320c281b2e24a1cfc742e42f4cb044a794fa96e1b845c06f28`.
- APK remains My Diary **1.0.232 / versionCode 231**. No APK build, signing, or release was performed. No MUAZZIN project files were touched.
- **Phone Test: PENDING.** User must receive Web Update 654 through Me → Check for Update and test India + Kuwait comparison, popup position, Copy, and × close. Do not mark PASS until the user confirms.

---

# My Diary — Restore Web Update 650 Baseline — Web Update 653 — Phone Test PASS — 2026-12-09

- User rejected Web Updates 651 and 652 and explicitly confirmed Web Update 650 as the correct baseline. Restoring the exact Web 650 web source from the verified Web 650 Main state (PR #779 merge commit `6c90f48ed0e8c42092c0004e61f03d2ad1e9f434`).
- Web 651 and 652 are removed from the active website by restoring the Web 650 source into both `web-source/index.html` and `diary-web/index.html`. Their Git commits/history are retained; no historical commits or branches are deleted.
- Forward update number: **Web Update 653** (not a feed downgrade), with the Web 650 bundle SHA-256 `9b1e5312bac06f55ed5de3f175ae7f083b15ee88790b489895755d6f99c7891f`.
- Safety backup branch: `backup/pre-rollback-web650-2026-12-09`, created from the pre-rollback Main state. Feature branch: `fix/restore-web650-rollback-web653`.
- APK remains My Diary **1.0.232 / versionCode 231**. No APK build, signing, or release is part of this rollback. No MUAZZIN project files are touched.
- Web publisher workflow **#950 / run 48138666791 completed SUCCESS**. The workflow verified the source/mirror/checksum and confirmed the restored Web 650 bundle is already synchronized. `web-source/index.html` and `diary-web/index.html` have identical Git blob SHA `abf4db00af1accc73b19c297e73b14f83c510406`; `latest.json` advertises Web Update **653** with the Web 650 SHA-256 `9b1e5312bac06f55ed5de3f175ae7f083b15ee88790b489895755d6f99c7891f`.
- **Phone Test: PASS — user confirmed on phone on 2026-12-09.** Web Update 653 received and tested on the phone; user confirmed the restored Web 650 behaviour.

---

# My Diary — Fix Blue Large Detail Image Preview — Web Update 652 — Phone Test Pending — 2026-12-09

- User tested Web Update 651 and reported that after Save the large Detail-box image displayed blue, while Share showed the selected zoom. Web 651's new saved-preview geometry calculation contained an incorrect height conversion: it multiplied the height percentage by the preview/editor width ratio, producing an excessively large background height and hiding the photo behind the blue/background area.
- Narrow correction in `web-source/index.html`: convert both editor width and height image percentages independently using the saved editor dimensions and the actual saved-preview dimensions. This retains the editor's chosen zoom and pan without distorting the background size.
- **Untouched:** Note Title/Name box; large Detail editor itself; Share renderer; image controls; save/data format; attached Photo; PIN, notes and unrelated features. Only one line in `web-source/index.html` changed in PR #781 (one addition, one deletion).
- Safety backup branch: `backup/web651-detail-blue-preview-2026-12-09`. PR #781 merged to Main as `f14df8f236741a60f7670bd7ccd90bd264373696`. Both inline JavaScript blocks passed syntax parsing.
- Publisher workflow run `48136196468` completed **SUCCESS**. Published **Web Update 652**. `web-source/index.html` and `diary-web/index.html` have matching Git blob SHA `56bb553f57ca50a3f906ec341647ca1d854d3f19`. `latest.json` advertises Web Update 652 with SHA-256 `91d66726b733e9009c0560795e1dab3ffd3d79660c54121c4233e4b529250914`.
- APK remains My Diary **1.0.232 / versionCode 231**. No APK build, signing or release was performed. No MUAZZIN files were accessed or changed.
- **Phone Test: PENDING.** User must receive Web Update 652 through Me → Check for Update and confirm the large Detail image appears normally after Save, and matches the chosen zoom in Share. Do not mark PASS until user confirmation.

---

# My Diary — Match Saved Large Detail Image Preview Zoom — Web Update 651 — Phone Test Pending — 2026-12-09

- User reported that the large Detail image looked slightly more zoomed after Save, while Share retained the selected zoom. The Note Title/Name box was already correct and was explicitly not to be changed.
- Rechecked Main source and confirmed the editor saves the Detail field's actual viewport dimensions in `detailTextLayout.fieldWidth` and `fieldHeight`. The saved-note Detail preview was recalculating its background image size from the preview box's different dimensions, causing the slight crop/zoom difference.
- Narrow web-only correction: the saved-note large Detail image preview now uses the saved editor viewport geometry when calculating image scale. Older notes without saved dimensions retain the existing fallback.
- The large Detail editor itself, Share canvas rendering, Note Title/Name box, image position controls, save format/data, attached Photo, and unrelated Diary features were not changed. Only `web-source/index.html` changed in PR #780 (3 additions, 3 deletions); the safety backup branch is `backup/pre-detail-preview-zoom-web650-2026-12-09`.
- PR #780 merged to Main as `b323894dc84012412d01837d61c4dff74f017467`. Both inline JavaScript blocks passed syntax parsing. PR diff confirmed only `web-source/index.html` changed.
- Web publisher workflow run `48134727908` completed **SUCCESS**. Published **Web Update 651**. `web-source/index.html` and `diary-web/index.html` have the same Git blob SHA `775b3413375f76f16242c188141557f46bc3a5b4`. `latest.json` advertises Web Update 651 with SHA-256 `fba6223ff55d94252a49e246e164bd538c7eff5d1b1913103765b785720b7c43`.
- APK remains My Diary **1.0.232 / versionCode 231**. No APK build, signing, or release was performed. No MUAZZIN files were accessed or changed.
- **Phone Test: PENDING.** User must receive Web Update 651 through Me → Check for Update and compare the saved large Detail image preview against the editor and Share. Do not mark PASS until the user confirms.
 
---

# My Diary — Share Note Title Box Uses Saved Editor Size — Web Update 650 — Phone Test Pending — 2026-12-09

- User authorized a narrow correction after confirming that the Name/Note Title box appeared larger in Share than in the editor, leaving an unwanted gap below.
- Rechecked the current Main source and confirmed the Share title panel had a 430px minimum height while the editor's actual Note Title viewport dimensions were already saved in `coverTextLayout.fieldWidth` and `fieldHeight`. The title image renderer also applied an extra cover-scale pass that could enlarge the image beyond the saved editor zoom.
- Web-only correction in `web-source/index.html`:
  - Share title panel height is now scaled from the saved editor width/height, preserving the same viewport aspect ratio. Older notes without saved dimensions retain the prior fallback.
  - Removed only the extra second scaling pass from the dedicated Title image renderer so the selected zoom is retained.
  - The large Detail text box renderer/call, generic `drawImageCover`, attached Photo renderer, save format, and all other features remain unchanged.
- Safety backup branch: `backup/pre-title-box-share-height-web649-2026-12-09`. Superseded initial PR #778 was closed without merging because Main had advanced; final feature branch was based on current Main. PR #779 merged as `6c90f48ed0e8c42092c0004e61f03d2ad1e9f434`.
- PR diff: only `web-source/index.html` changed (10 additions, 4 deletions). Both inline JavaScript blocks passed syntax parsing. Static compare confirms only one file changed; this is not a visual or device test.
- Published Web Update 650 by synchronizing `diary-web/index.html` with `web-source/index.html` and updating `latest.json`. Web bundle SHA-256: `9b1e5312bac06f55ed5de3f175ae7f083b15ee88790b489895755d6f99c7891f`. APK remains 1.0.232 / versionCode 231; no APK build, signing, or release was performed. No MUAZZIN files were changed.
- Phone Test: PENDING. User must receive Web Update 650 through Me → Check for Update and test the Note Title image and box height in Share. Do not mark PASS until the user confirms.

---

# My Diary — Fix Share Image Zoom in Note Title Box Only — Web Update 649 — Phone Test Pending — 2026-12-08

- User reported that the image in the Note Title/Cover box did not retain the zoom/position chosen in the editor when shared. User explicitly instructed: fix only the Note Title box and do not touch the large Detail text box.
- Root cause confirmed in Web 648: Share reused the generic Cover/Detail image renderer using the Share card's dimensions. The editor's actual Note Title viewport dimensions (coverTextLayout.fieldWidth and fieldHeight) were already saved with the note, but the Share crop calculation ignored those saved dimensions. Thus the same zoom value could produce a different crop when the Share card had a different aspect ratio.
- Web-only targeted correction in web-source/index.html:
  - Added a dedicated drawTitleImageCover renderer that uses the saved Note Title editor width/height to calculate the selected zoom and pan before composing Share.
  - Routed only the Cover/Title panel through that renderer.
  - Kept the generic drawImageCover renderer and the large Detail text panel call unchanged. The attached Photo renderer and all save/data formats are unchanged.
  - Only web-source/index.html changed in PR #777 (18 additions, 3 deletions). No native Android source, APK, PIN, notes, photos, other Diary features, or MUAZZIN files were changed.
- Safety backup branch: backup/pre-title-image-share-web648-2026-12-08, created from pre-change Main commit 2c0b9f8684c81e39de5ea45f87d8b48029d4f915. Feature branch: fix/title-box-image-share-web649-2026-12-08.
- PR #777 merged to Main as 1f5b54dc7e984bb126a7ab972d51880863c03651.
- Static JavaScript syntax validation: both inline script blocks parsed successfully. Diff inspection confirms only the Title/Cover image renderer was added/routed; Detail continues to use its existing drawImageCover path. This is static validation, not a visual/device test.
- Web publisher workflow #943 / run ID 48129004842 completed SUCCESS. Published Web Update 649. web-source/index.html and diary-web/index.html are byte-identical (Git blob SHA b4f07332c0f533bb61cbcb1b09e7581b709141d1). latest.json advertises Web Update 649 with SHA-256 52f23fefad256f66ef60b9b229fc2acc8ed81517e24cbd0961ace1ef9f8d25ac.
- APK remains My Diary 1.0.232 / versionCode 231. No APK build, signing, or release was performed.
- Phone Test: PENDING. User must receive Web Update 649 through Me → Check for Update and verify the Note Title image zoom/position in Share. Do not mark PASS until the user confirms.

---

# My Diary — Keep Note Text and Image Positions Consistent in Save and Share — Web Update 648 — Phone Test PASS — 2026-12-08

- User asked for Cover image, Detail image, attached Photo, and written text to remain in the exact position set by the user, with no unintended left/right/up/down movement after Save, reopen, or Share. The user explicitly instructed that unrelated working features must not be damaged.
- Rechecked the live Web 647 source and found that the Share crop for Cover/Detail clamped saved background-position percentages to 0–100%, even though the editor allows positions outside that range. This could move an image after Share. The attached-photo Share panel also estimated the image frame using a fixed height instead of the actual editor preview geometry. Share text wrapping split at arbitrary characters rather than preferring the editor's normal word-break opportunities.
- Web-only correction in `web-source/index.html`:
  - Cover/Detail Share rendering now uses the same CSS percentage-position geometry as the editor, including negative and greater-than-100% positions, without clamping.
  - Save records the attached Photo's actual untransformed preview width/height, padding, and border after the image has loaded. Share uses those saved measurements to reproduce the image's contain/pan/zoom frame; older notes without these measurements use a calculated fallback.
  - Share text wrapping retains spaces and explicit line breaks, respects the saved tab size, prefers word breaks, and only breaks long words when needed. Share continues to use the saved Cover/Detail text layout rather than reading live editor styles.
- Safety backup branch: `backup/pre-position-consistency-web647-2026-12-08`. Feature branch: `fix/strict-note-position-consistency-web648-2026-12-08`. PR #774 merged to Main as `f246bebc33df9c4be6887f0af75b5df146da1108`. PR changed only `web-source/index.html` (50 additions, 28 deletions).
- Static JavaScript syntax validation: both inline script blocks parsed successfully. Static regression checks confirmed the unbounded CSS crop-position path, attached-photo geometry capture/use, saved text-layout use, and that only `web-source/index.html` changed.
- Web publisher workflow #941 / run ID `48103509404` completed **SUCCESS**. Published **Web Update 648**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `829179346bb27ec3211c2a74d435553644e84724`). `latest.json` advertises Web Update 648 with SHA-256 `5f0bfb76a51152bb970c9acf8f285bf031b3d4657b7bd9febcbe51575e6dd490`.
- APK remains My Diary **1.0.232 / versionCode 231**. No APK build, signing, or release was performed. No native Android source, saved user records, PIN, unrelated Diary features, or MUAZZIN project files were changed.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User explicitly confirmed “Good 👍👍👍” and instructed “Phone Test Pass Register Update Karo” after testing Web Update 648 on the phone. Record the Web 648 text/image position consistency fix as user-confirmed PASS. No additional device diagnostics or unreported test details are inferred.

---

# My Diary — Keep Note Text and Image Positions After Save and Share — Web Update 647 — Phone Test PASS — 2026-12-08

- User requested that note text remain exactly where typed and each image remain exactly where positioned, including zoom and left/right/up/down adjustments, both after saving/reopening and in the composed Share image. All unrelated working Diary features must remain untouched.
- Confirmed source causes: saved-note display skipped the editor's stored four-side text padding; Share composition read live editor styles instead of the saved note's text layout; Share image crop used a different background-image scale from the editor; the attached photo Share panel did not reproduce the saved preview's contain/translate/scale transform.
- Targeted web-only correction in `web-source/index.html`: saved text padding is reapplied to the saved display; editor field dimensions are stored with the note's text layout; Share composition uses the saved text layout and formatting rather than current live editor styles; Cover/Detail image zoom matches the editor's 1.6x sizing; attached-photo Share rendering uses the saved preview width and the same pan/zoom transform. No unrelated feature code, existing saved records, PIN, native Android source, APK, or MUAZZIN project was changed.
- Safety backup branch of the pre-change Web 646 Main: `backup/pre-note-image-text-position-web646-2026-12-08`. Feature branch: `fix/diary-image-text-position-save-share-web647-2026-12-08`. PR #771 merged to Main as `b386af5292ce66a359fb9473ba5a7d58bba9b28f`; PR changed only `web-source/index.html`.
- Static JavaScript syntax validation: both inline script blocks parsed successfully. This confirms syntax only; it is not a visual browser/device test.
- Web publisher workflow #939 / run ID `48099485353` completed **SUCCESS**. Published **Web Update 647** with UTF-8 SHA-256 `eac19a092854faf2c5de320351beb9ce12d36aef0308bc7a23cd5356f3337c58`. Post-publish verification confirms `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `0196f132ae1d63245bdcf296b361f80e`); `latest.json` advertises Web Update 647 with the same checksum.
- APK remains My Diary **1.0.232 / versionCode 231**. No APK build, signing, or release was performed.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User explicitly reported “Phone Test Pass” after receiving Web Update 647. Record the requested text/image position fix as user-confirmed PASS. No additional device diagnostics or unreported test details are inferred.

---

# My Diary — Roll Back Voice Diary and Restore Web Update 644 — Web Update 646 — Phone Test PASS — 2026-12-08

- User explicitly rejected the Voice Diary feature introduced in Web Update 645 and requested that its entire web change be removed, returning to the immediately preceding Web Update 644 behavior.
- Restored `web-source/index.html` and `diary-web/index.html` byte-for-byte from the verified safety backup branch `backup/pre-voice-diary-web644-2026-12-08`. Both restored files have Git blob SHA `cbf4b150499293bfde88c819ffcfa56cf27a9bbc`; the restored web SHA-256 is `c2782c676f618a033ce7285c39c7af7ebeb509aaa88fcb35591766cf4f5b9d89`, matching the pre-645 Web 644 baseline recorded in the backup `latest.json`.
- Published as forward-only **Web Update 646** so devices already on Web 645 can receive the rollback through Check for Update. Web Update 645 history and its backup branch are retained; no history or branches are deleted.
- This rollback removes the Voice Diary UI/recording implementation and restores the exact Web 644 web files. APK remains My Diary 1.0.232 / versionCode 231; no APK build, signing, or release was performed. No MUAZZIN files or project were accessed or changed.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User confirms Web Update 646 was received through Me → Check for Update on the phone. Record this as user-reported PASS; no additional device diagnostics or test details are inferred.

---

# My Diary — Add Voice Diary Recording Beside the Existing Photo Option — Web Update 645 — Phone Test Pending — 2026-12-08

- User approved adding a separate **🎙️ Voice Diary** option inside the existing Diary Entry editor, beside the existing Photo option. The original title/text writing fields and Photo button remain in place.
- Added browser-based audio recording with explicit microphone permission, Record/Stop controls, playback, remove-before-save, cancellation of pending microphone permission requests when leaving an entry, a 2-minute recording limit, and an 8 MB per-recording limit. Voice-only notes are accepted and identified in the saved-note list.
- Voice audio is stored as Blob records in a separate IndexedDB database (`myDiaryVoiceClips`), not in the existing localStorage note JSON, to avoid filling the existing text/photo storage quota. The existing note record stores only a small `voiceClip` flag.
- The existing automatic local safety snapshot retains the note metadata/voice-clip reference. Actual audio Blobs are kept in the separate IndexedDB database and included in the existing JSON Backup/Restore flow (backup schema version 5). Import validates the audio data and stores it separately; export stops if a note marked as having audio cannot be read, rather than silently omitting it. Permanent deletion removes its audio, with a restore attempt if the Trash update fails. Existing notes without audio continue through the old save path.
- No existing text, Photo, PIN, favourites, notes, documents, memories, calendar, reminders, saved records, app identity, native Android source, APK, or MUAZZIN files were intentionally changed. This is a web-only implementation; no APK build/sign/release has been performed.
- Safety backup branch: `backup/pre-voice-diary-web644-2026-12-08` (verified against pre-change Main Web 644). Feature branch: `feature/voice-diary-web645-2026-12-08`. Published source Git blob SHA: `e64a82acbc3cca82eab0b5e9d6d9face932cf554`.
- Static JavaScript syntax compilation: **PASS** for the main Diary script. This is source-level validation only; microphone access, recording playback, save/reopen, Backup/Restore, and installed-Android-WebView permission behavior still require a real phone test.
- Published as **Web Update 645**. `latest.json` advertises SHA-256 `32cf6ec804dc3d4319e60224965782c0407a68b604d198c46b09c69e5bc37cd4`; `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `e64a82acbc3cca82eab0b5e9d6d9face932cf554`). PR #769 merged to Main as `fcdb275aafdf92c1d8eadae9f03a8eb206f84187`. Web publisher workflow run `48075675677` completed **SUCCESS**; metadata-only verification run `48075812722` also completed **SUCCESS** without rebuilding the mirror or APK.
- APK remains My Diary **1.0.232 / versionCode 231**. No APK build, signing, or release was performed.
- **Phone Test: PENDING.** Specifically verify that the installed My Diary app grants microphone permission, records and plays audio, saves it with the text/photo entry (or as a voice-only note), reopens it, and includes the recording in Backup/Restore. If the installed Android WebView denies microphone access, native Android microphone permission handling may need a separate APK update; no such APK change has been made yet.

---

# My Diary — Restore Today’s Date After Cancelling Edits in My Documents and My Memories — Web Update 644 — Phone Test PASS — 2026-12-08

- User reported that editing an entry in My Documents or My Memories works, but tapping × to cancel clears the form and leaves the Date field blank. Re-entering the section shows today’s date again.
- Root cause confirmed in the live Web 643 source: the cancel handler calls `form.reset()`, then explicitly restores today’s date for Calendar, Smart Reminder, My Kharcha, and My Udhaar, but omitted Documents and Memories.
- Minimal fix: added one conditional line to the existing cancel handler in `web-source/index.html`: for `kind==='documents'` or `kind==='memories'`, restore `date.value=meFeatureToday()`. No edit/save logic, records, search, favourite, file/photo, PIN, notes, reminder scheduling, other sections, native Android source, APK, or MUAZZIN files were changed.
- Safety backup branch: `backup/pre-documents-memories-date-reset-web643-2026-12-08`. Feature branch: `fix/documents-memories-cancel-date-today-web644-2026-12-08`.
- Source UTF-8 SHA-256: `c2782c676f618a033ce7285c39c7af7ebeb509aaa88fcb35591766cf4f5b9d89`. Source and mirror Git blob SHA both verify as `cbf4b150499293bfde88c819ffcfa56cf27a9bbc`; `latest.json` advertises Web Update 644 with the matching SHA-256. PR #768 merged to Main as `e8909a8c0744e78c23878ad351926f4d926c9dae`.
- Web-only publisher workflow #935 / run ID `48069702436` completed **SUCCESS**. Its verification step confirmed the source, mirror, and advertised checksum already match and correctly skipped a redundant mirror rewrite. This was a web-only publication check; no APK build or release occurred.
- **Phone Test: PASS — user confirmed on 2026-12-08.** User reports successful phone test for this Web Update 644 fix. The Register now records PASS based on the user's confirmation.
- Web-only change. APK remains My Diary 1.0.232 / versionCode 231; no APK build, signing, or release. No MUAZZIN project was accessed or changed.

---

# My Diary — Restore Personal Calendar and Smart Reminder Search Result Position — Web Update 643 — Phone Test PASS — 2026-12-08

- User reported that after Web Update 642, search results in Personal Calendar and Smart Reminder no longer appeared directly below their respective search bars. My Kharcha and My Udhaar Hisaab Favourite-scroll behavior was reported as correct and is not to be disturbed.
- Source inspection found that the Calendar/Reminder search input handler relied on `meFeatureSearchPanel`, but `meFeatureTools(kind)` did not assign those two sections' own search-tools wrapper to that variable. It could therefore refer to a stale panel from a different section or no panel at all.
- Changed only the single search-panel assignment in `web-source/index.html` to include `kind==='calendar'` and `kind==='reminders'`. The existing logic now places each section's result list immediately after its own search panel while searching. No Favourite logic, Kharcha/Udhaar behaviour, records, alarms, reminders, PIN, APK, native source, or MUAZZIN files were changed.
- Feature branch: `fix/calendar-reminder-search-panel-position-web643-2026-12-08`. PR #767 merged to Main as `b1176c509543dbb9d51fa368f2d31135e6921111`.
- Both inline JavaScript blocks parsed successfully; static check confirmed the Calendar and Reminder search-panel assignment. This is source-level validation, not a real phone/browser test.
- Web-only publisher workflow #934 / run ID `48057093589` completed **SUCCESS**. Published **Web Update 643**. `web-source/index.html` and `diary-web/index.html` are byte-for-byte identical (Git blob SHA `610a1161b592675ce9e0f1884ff2965ac4138d0a`). Published SHA-256: `ec03e36d96f1dbe98c563e5f9b887674d6ac6522cb770e46204bff9b09a8feaf`. `latest.json` advertises Web Update 643 with the same checksum.
- APK remains My Diary **1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release was performed.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User instructed that the Phone Test PASS register be updated after Web Update 643. Record the result as user-confirmed; no additional device diagnostics or detailed test observations were supplied in this message.

---

# My Diary — Preserve Scroll Position on Favourite Toggles in Four Me Sections — Web Update 642 — Phone Test Pending — 2026-12-08

- User reported that after repeatedly favouriting/unfavouriting entries, the screen unexpectedly jumps and exposes the New Entry form. The affected sections are My Kharcha, My Udhaar Hisaab, Personal Calendar, and Smart Reminder.
- Changed only `web-source/index.html`: the four sections' inline Favourite buttons and long-press/context-menu Favourite action now preserve the Me feature modal's current scroll position during the asynchronous list refresh. The old list remains present until the refreshed records are ready; after the rebuild and search filtering, the prior modal `scrollTop` is restored. Ordinary rendering paths without this optional Favourite flag remain unchanged.
- My Documents and My Memories regular Favourite behavior remains unchanged. No edits were made to totals, outstanding balances, payment handling, edit/delete logic, PDF selection, search matching, calendar alarm scheduling/cancellation, Smart Reminder scheduling/ringtone, PIN, saved records, notes, photos, native Android source, APK, or MUAZZIN.
- Pre-change Web 641 safety backup branch: `backup/pre-favourite-scroll-preserve-web641-2026-12-08`. Feature branch: `fix/favourite-scroll-preserve-four-sections-web642-2026-12-08`. PR #766 merged to Main as `e7e051dd202f8e05599d6487469121067bbfd006`.
- JavaScript syntax check: both inline script blocks parsed successfully. Static checks confirmed the Favourite-only optional scroll-preservation path, deferred list rebuild, scroll restoration after success/failure, and unchanged bulk-select path. This is source-level validation, not a browser/device test.
- Web-only publisher workflow #933 / run ID `48055077959` completed **SUCCESS**. Published **Web Update 642**. `web-source/index.html` and `diary-web/index.html` are byte-for-byte identical (Git blob SHA `60171ea32155eb3d086b0c127dfad98f2cb097e4`). Published UTF-8 SHA-256: `59257a964a765501263b455fdfca337d26a53837bbac2bc3cadc518afa256e63`. `latest.json` advertises Web Update 642 with the same checksum.
- APK remains My Diary **1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release was performed.
- **Phone Test: PENDING.** Do not mark PASS until the user installs Web Update 642 through Me → Check for Update and confirms repeated Favourite/Unfavourite in all four sections no longer jumps to the New Entry form, and their other functions still work. If the test fails, restore the saved Web 641 baseline from the backup branch as a new forward web update.

---

# My Diary — My Kharcha Favourite Status Matches My Udhaar Hisab — Web Update 641 — Phone Test PASS — 2026-12-08

- User requested that My Kharcha Favourite behave like My Udhaar Hisab. Changed only the two Favourite-success status handlers (the inline ⭐ Favourite button and the card action-menu Favourite item): both now suppress the “Save ho gaya” status text for `kind==='kharcha'`, matching the existing Udhaar behavior.
- Favourite/unfavourite saving, the Favourite state and ordering, error feedback, and all other My Kharcha/My Udhaar functions remain unchanged. No unrelated Diary feature, saved data, PIN, notes, photos, native Android source, APK, or MUAZZIN file was changed.
- Synchronized `web-source/index.html` and `diary-web/index.html` byte-for-byte. Advanced `latest.json` to Web Update 641 with UTF-8 SHA-256 `19d3c40b4a8892c699d3b678b8d6396df1b6e7d34121abc32adea51ddc1df4a0`.
- Safety backup branch: `backup/pre-kharcha-favourite-no-toast-web640-2026-12-08`. Feature branch: `fix/kharcha-favourite-no-success-text-web641-2026-12-08`. APK remains My Diary 1.0.232 / versionCode 231; no APK build, signing, or release.
- **Phone Test: PASS — 2026-12-08.** User explicitly confirmed the phone test passed after receiving Web Update 641. This confirmation is recorded as user-reported; no independent device inspection is claimed.

---

# My Diary — Roman Country Time Difference Full-Word Format — Web Update 640 — Phone Test Pending — 2026-12-08

- User approved the exact Roman result format, for example: `India 2 Hours 30 Min Aage Hai Saudi Arabia Se`.
- Changed only the Roman World Clock country time-difference result formatting: full `Hour`/`Hours`, `Min`, and capitalized `Aage Hai`; the trailing `Se` remains. Singular hour is displayed as `1 Hour`; zero-hour differences show minutes only. English and Hindi formatting remain unchanged.
- Preserved the comparison calculation, both country searches, country matching/suggestions/selection, live country cards, and all unrelated Diary features. `web-source/index.html` and `diary-web/index.html` are synchronized byte-for-byte. `latest.json` advanced to Web Update 640 with web SHA-256 `872cbc2d900c99ce1df3cc2686fe37f845722aac725cfa07afccb719dade8df8`.
- Safety backup branch: `backup/pre-roman-country-time-format-web640-2026-12-08`. Feature branch: `fix/roman-country-time-format-web640-2026-12-08`. APK remains My Diary 1.0.232 / versionCode 231; no APK build, signing, or release. No native Android source, saved data, PIN, notes, photos, unrelated Diary features, or MUAZZIN files changed.
- **Phone Test: PENDING.** Do not mark PASS until the user receives Web Update 640 and confirms the exact result format and both country searches work.

---

# My Diary — Clarify Country Time Difference Direction with “se” — Web Update 639 — Phone Test Pending — 2026-12-08

- User requested that the country time-difference result explicitly end with “se”, so it is clear which country's time the comparison refers to. Roman result now reads, for example, `India 2h 30m aage hai Saudi Arabia se`. Hindi mode uses `से`; English retains its existing grammatically complete `ahead of` wording.
- Changed only the World Clock country comparison result suffix and its Roman/English/Hindi text keys in `web-source/index.html`. The two lower country searches, search matching, suggestions, selection, country cards, live times, calculations, and all unrelated Diary features remain unchanged.
- Synchronized `diary-web/index.html` byte-for-byte with `web-source/index.html`. Advanced `latest.json` to Web Update 639 with UTF-8 SHA-256 `e66e783b73235523a989b2eca8373df4a66abe1ead74007a0de703d3c612dbd8`.
- Safety backup branch: `backup/pre-add-country-from-word-world-clock-web639-2026-12-08`. Feature branch: `fix/add-country-from-word-world-clock-web639-2026-12-08`. APK remains My Diary 1.0.232 / versionCode 231; no APK build, signing, or release. No native Android source, saved data, PIN, notes, photos, unrelated Diary features, or MUAZZIN files changed.
- **Phone Test: PENDING.** Do not mark PASS until the user receives Web Update 639 and confirms the result wording is clear and both country searches still work.

---

# My Diary — Remove Duplicate Empty-Card Prompts Below World Clock Country Searches — Web Update 638 — Phone Test PASS — 2026-12-08

- User confirmed the exact target: remove only the repeated first/second-country instruction text rendered again in the empty comparison cards below the two lower World Clock Country Time Difference search boxes.
- In `web-source/index.html`, removed the empty-selection prompt branch from `renderCountryTimeComparison()`. Empty comparison cards are no longer rendered until a country is selected; this prevents blank bordered cards as well as duplicate text. Both in-box placeholders remain unchanged. Country search input handlers, suggestions, no-match feedback, country selection, selected-country live time cards, and the time-difference calculation remain intact.
- Synchronized `diary-web/index.html` byte-for-byte with `web-source/index.html`. Live `latest.json` advertises Web Update 638 with web SHA-256 `99ca3e650fe47ddd74d40b20631ba74bc083ff7ca4e892e8f454dfaeec87886b`.
- Safety backup branch: `backup/pre-remove-world-clock-empty-card-prompts-web637-2026-12-08`. Feature branch: `fix/remove-duplicate-world-clock-card-prompts-web638-2026-12-08`. APK remains My Diary 1.0.232 / versionCode 231; no APK build, signing, or release. No native Android source, saved data, PIN, notes, photos, unrelated Diary features, or MUAZZIN files changed.
- Post-merge verification on 2026-12-08: `web-source/index.html` and `diary-web/index.html` are byte-for-byte identical (Git blob SHA `ed5234c107c34cb000699e23c6f9620caaff2a95`); live `latest.json` advertises Web Update 638 and the SHA-256 recorded above.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User explicitly confirmed that Web Update 638 passed the phone test. This records the user's confirmation; no additional test details are inferred.

---

# My Diary — Remove Only the Two Hints Below World Clock Search Boxes — Web Update 637 — Phone Test PASS — 2026-12-08

- Correction to Web Update 636: the user meant the repeated helper instruction shown **below** each of the two lower World Clock Country Time Difference search boxes, not the placeholder text inside the boxes.
- Restored both original in-box placeholders (`Pehla country search karein` / `Doosra country search karein`, language-aware via existing text keys).
- Removed only the helper hint row shown below each search input before a query is entered. Country suggestion list still appears after the user types at least two characters; no-match feedback, country selection, comparison cards, live time display, and time-difference calculation remain unchanged.
- Synchronized `diary-web/index.html` byte-for-byte with `web-source/index.html`; advanced `latest.json` to Web Update 637 with UTF-8 SHA-256 `92dfff57de0e4116c857889b4ee482f5d1f87bbeaec2e67cd13a972b4edbfddd`.
- Web Update 636 was published with the wrong target and is superseded by this correction; history is retained. Safety backup: `backup/pre-correct-world-clock-hints-web636-2026-12-08`. Feature branch: `fix/remove-two-lower-world-clock-hints-web637-2026-12-08`. APK remains My Diary 1.0.232 / versionCode 231; no APK build. No other Diary features/data or MUAZZIN files changed.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User explicitly confirmed Web Update 637 passed on the phone. This records the user's confirmation; no additional test details are inferred.

---

# My Diary — Remove Only Two World Clock Search Placeholders — Web Update 636 — Phone Test Pending — 2026-12-08

- User clarified that the only requested change is to remove the two instruction strings shown inside the lower World Clock Country Time Difference search boxes.
- In `web-source/index.html`, removed only the `placeholder` property from the input element created by `createCountryTimeControl(index)`. Both input elements remain; their accessible labels, country data, search suggestions, selection, live local-time display, and time-difference calculation remain unchanged. The separate comparison-card prompts and all language text data remain unchanged.
- Synchronized `diary-web/index.html` to the exact same edited source bytes. Advanced `latest.json` to Web Update 636 with UTF-8 SHA-256 `4420266f8d2cdb7bb6d709de6b8318d58a8dbbb7dbcfe888d2d3f176e8f671de`.
- Safety backup branch: `backup/pre-remove-two-world-clock-placeholders-web635-2026-12-08`. Feature branch: `fix/remove-only-two-world-clock-placeholders-web636-2026-12-08`. APK remains My Diary 1.0.232 / versionCode 231; no APK build or release. No other Diary features, saved data, PIN, notes, photos, native Android source, or MUAZZIN files are changed.
- **Phone Test: PENDING.** Do not mark PASS until the user confirms the two placeholders are gone and both country search boxes still work.

---

# My Diary — Restore Verified Web 630 Bundle — Web Update 635 — Phone Test PASS — 2026-12-08

- User approved restoring the last user-confirmed Phone Test PASS bundle, Web Update 630, as a new forward-only release **Web Update 635**. Web Updates 631–634 are superseded in the active web bundle; Git history is retained and no commits or branches are deleted.
- Restored `web-source/index.html` byte-for-byte from the verified Web 630 source at commit `7dd2677ca9375d1fc330ffc4a76ecdebba155105` (Git blob SHA `bd84fb1e567fa8c5233d094c74ea699b60623c4e`). Synchronized `diary-web/index.html` to the exact same bytes.
- Advanced `latest.json` from webVersion 634 to **635**, with the Web 630 bundle SHA-256 `cc7f52a087087f03cbd1cd6b69179ba45ae4b96d16579c3a5b115dbde398f43b`. This is a forward version number; it is not a downgrade of the release feed.
- Web 630 retains both lower Country Time Difference country search boxes, all 194 country records, aliases, typo/multiword matching, and the upper World Clock search. No unrelated Diary feature, UI, saved data, PIN, notes, photos, native Android source, APK, or MUAZZIN file is changed.
- APK remains My Diary **1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release was performed.
- Safety backup branch of the pre-change Main: `backup/pre-restore-web630-web635-2026-12-08`. Feature branch: `revert/restore-web630-as-web635-2026-12-08`. The proposed PR changes only `web-source/index.html`, `diary-web/index.html`, `latest.json`, and this Master Register entry.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User explicitly confirmed the Web Update 635 phone test passed. This records the user's confirmation; no additional test details are inferred.

---

# My Diary — World Clock Country Controls Re-delivery — Web Update 634 — Phone Test Pending — 2026-12-08

- Root cause: Web Update 633 restored the exact same HTML bytes as Web Update 630. The published UTF-8 SHA-256 therefore remained `cc7f52a087087f03cbd1cd6b69179ba45ae4b96d16579c3a5b115dbde398f43b`. Phones already containing Web 630 correctly compared equal to the Web 633 target and displayed “Diary pehle se update hai,” so they did not download it again.
- Minimal correction: added one non-rendering HTML comment to `web-source/index.html` only, producing a distinct bundle checksum while preserving the restored Web 630/633 behavior. No visible UI, JavaScript behavior, data, native Android source, APK, PIN, notes, photos, other Diary feature, or MUAZZIN file was changed.
- Safety backup branch: `backup/pre-redelivery-web633-2026-12-08`. Feature branch: `fix/force-redelivery-web633-as-web634-2026-12-08`. PR #756 merged to Main as `1e13c758ddbf016e3850e9188589a5a56068e840`.
- Web-only publisher workflow #925 / run ID `47967267453` completed **SUCCESS**. It published **Web Update 634**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `e6b27d9a0adafd012123a60b1e0d9d7ba5517a4a`). Independently verified UTF-8 SHA-256: `98fd8f54c59a51efbc58165b81cb91f28c0b2b5676d692dd0efdadefb673eafc`; `latest.json` advertises Web Update 634 with the same checksum.
- APK remains My Diary **1.0.232 / versionCode 231**; no APK build, signing, or release was performed.
- **Phone Test: PENDING.** Ask the user to tap Me → Check for Update and confirm the update downloads/applies, then verify both lower World Clock country searches work. Do not mark PASS until explicit user confirmation.

---

# My Diary — Restore Original World Clock Country Controls — Web Update 633 — Phone Test Pending — 2026-12-08

- Corrected the Web 632 mistake by restoring both original Country Time Difference country-search controls: `createCountryTimeControl(0)` and `createCountryTimeControl(1)`. Their search suggestions, country selection, local-time display, and time-difference calculation are restored.
- The upper/main World Clock city-and-country search remains unchanged. The Country Time Difference panel remains visible. Only `web-source/index.html` was changed in the corrective PR; no other Diary feature, saved data, native Android source, APK, or MUAZZIN file was changed.
- Safety backup branch: `backup/pre-restore-country-controls-web632-2026-12-08`. Fix branch: `fix/restore-country-controls-original-web632-2026-12-08`. PR #755 merged to Main as `a58a45958550fda9109eebd6d3a66ecda1817931` (1 insertion, 1 deletion).
- Web-only publisher workflow #924 completed SUCCESS. It published Web Update 633. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `bd84fb1e567fa8c5233d094c74ea699b60623c4e`). Published UTF-8 SHA-256 is `cc7f52a087087f03cbd1cd6b69179ba45ae4b96d16579c3a5b115dbde398f43b`; this matches the original Web 630 bundle because the corrective change restores that original code.
- `latest.json` advertises Web Update 633 with the same SHA-256. APK remains My Diary 1.0.232 / versionCode 231, unchanged.
- **Phone Test: PENDING.** Do not mark PASS until the user receives Web Update 633 and confirms both lower country searches work again and the main World Clock search remains unchanged.

---

# My Diary — World Clock Search Preserved; Remove Only Two Lower Country Controls — Web Update 632 — Phone Test Pending — 2026-12-08

- Corrected the previous Web 631 scope mistake. Restored the Country Time Difference panel insertion into World Clock controls; removed only the two lower country-search control invocations (the controls labelled “Pehla country search karein” and “Doosra country search karein”). The main/upper World Clock search input and its city/country matching code were not changed.
- The Web 631 change had hidden the whole Country Time Difference panel. Web 632 restores that panel while leaving the two lower search controls out. All unrelated Diary features and UI remain untouched.
- Safety backup branch: backup/pre-correct-world-clock-lower-buttons-web632-2026-12-08. Fix branch: fix/restore-world-clock-panel-remove-only-two-lower-controls-web632-2026-12-08. PR #754 merged to Main as 7a3a44ebfe1974438ee0e4837ebe7ea63df91615. PR changed only web-source/index.html (2 additions, 2 deletions).
- Published web source SHA-256: d0157a5b406fa7ebe520ca05012270b4e6f56ca53e098ff5f802912d31c6cded. The mirror is synchronized to the exact Main source; release feed advanced to Web Update 632 with the same checksum. APK remains 1.0.232 / versionCode 231, unchanged.
- Phone Test: PENDING. Do not mark PASS until the user checks for Web Update 632 on the phone and confirms the upper World Clock search still works and only the two lower controls are gone.

---

# My Diary — Remove Two Lower World Clock Country Search Controls — Web Update 631 — Phone Test Pending — 2026-12-08

- User asked to remove the two lower World Clock Country Time Difference search controls: “Pehla country search karein” and “Doosra country search karein”. The containing lower comparison panel is no longer appended to the visible World Clock.
- Changed only the single panel insertion point in web-source/index.html, replacing it with a Web 631 comment. This removes the two lower controls and their lower comparison panel from view; the first/upper World Clock city-and-country search, saved clocks, favourites, and all other Diary features remain untouched.
- Safety backup branch: backup/pre-remove-two-world-clock-country-searches-web630-2026-12-08. Feature branch: fix/remove-two-lower-world-clock-country-searches-web631-2026-12-08. PR #753 merged to Main as e7292d9a46a314e612176cd75c83686da4e6f51c. The PR changed only web-source/index.html (one line replaced).
- Published Web Update 631. UTF-8 SHA-256: 2888cbcf84bc535e74441f36d07b21ad9a7bcce8abcfb35c6ff08b504b3dd291. The release feed was advanced to webVersion 631 with this checksum. The web mirror is synchronized to the exact Main source; independently re-fetch both files for final equality verification.
- APK remains My Diary 1.0.232 / versionCode 231, unchanged. No APK build, signing, release, native Android code, saved data, PIN, notes, photos, or MUAZZIN files were changed.
- Phone Test: PENDING. Do not mark PASS until the user receives Web Update 631 through Me → Check for Update and confirms the two lower controls are gone while the upper World Clock search and other features still work.

---

# My Diary — Both Lower World Clock Country Search Fix — Web Update 630 — Phone Test PASS — 2026-12-08

- User asked to fix both lower Country Time Difference search boxes using the same matching quality as the first World Clock search.
- Root causes confirmed in Web Update 629: the lower boxes still used the old double-escaped Unicode/whitespace regex normalizer and old matcher. They searched only country display name, capital and the mostly-empty `country.aliases` field; the separate 194-entry `worldClockCountrySearchAliases` map was not being used by those two boxes.
- Changed only `refreshCountryTimeOptions()`: both lower inputs now use the corrected `worldClockNormalizeMainSearch()` and `worldClockMainSearchScore()`, and each country lookup includes its full 194-entry alias-map variants, country name, capital, and ISO alpha-2 code. The minimum two-character query threshold is retained.
- Preserved both lower search inputs, suggestion/result UI, country selection, live local-time display, time-difference calculation, and the first/upper World Clock search. No other Diary feature or UI was changed.
- Static validation: all 194/194 canonical country names, all 194/194 ISO codes, and every alias variant in the 194-record alias map returned the intended country as the top result. Typo/multiword tests passed: `Kuwet`, `Inda`, `Saudia`, `south afrca`, `united arab emirats`, `Bharat`, `Great Britain`, `Congo Kinshasa`, `Ivory Coast`, `Burma`, `USA`, `UAE`, and `UK`. Both inline JavaScript scripts compile without syntax errors.
- Safety backup branch: `backup/pre-world-clock-lower-search-fix-web629-2026-12-08`, created before editing from the verified Web 629 Main baseline. Feature branch: `fix/world-clock-two-lower-country-searches-web630b-2026-12-08`. Superseded draft PR #751 was closed; PR #752 merged to Main as `7dd2677ca9375d1fc330ffc4a76ecdebba155105`. PR changed only `web-source/index.html` (2 additions, 2 deletions).
- Published Web Update 630 by synchronizing the exact verified source to `diary-web/index.html` and updating `latest.json`. UTF-8 SHA-256: `cc7f52a087087f03cbd1cd6b69179ba45ae4b96d16579c3a5b115dbde398f43b`. Source/mirror equality and feed checksum must be independently re-fetched and confirmed after these writes.
- APK remains My Diary 1.0.232 / versionCode 231. No APK build, signing, release, native Android code, saved data, PIN, notes, photos, or MUAZZIN files changed.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User explicitly confirmed the phone tests for both lower Country Time Difference search boxes passed after Web Update 630. This records the user's confirmation; no extra unreported test details are inferred.

---

# My Diary — World Clock First Search Country Matching Regex Fix — Web Update 629 — Phone Test PASS — 2026-12-08

- User reported that many country names did not appear in the first/upper World Clock search after Web Update 628.
- Inspected the live Web 628 source and found the root cause: the normalizer used double-escaped regex character ranges (/[\\u0300-\\u036f]/g and /\\s+/g) in the main search path. The first expression removed ordinary ASCII letters as well as failing to strip combining accents correctly; this corrupted country names, aliases, and short codes during matching.
- Added a dedicated, correctly escaped worldClockNormalizeMainSearch() and worldClockMainSearchScore() for the first/upper World Clock search only. The normalizer now correctly removes Unicode combining marks, lowercases, normalizes punctuation, and collapses whitespace. Matching also accepts two-character prefixes and retains typo-tolerant multi-word matching.
- The two lower Country Time Difference search boxes continue using their existing worldClockNormalizeSearch() and worldClockSearchScore() functions unchanged. Country dataset (194 records), alias map (194 records), result UI, city/time-zone search, saved clocks, favourites, and all unrelated Diary features remain unchanged.
- Static validation on the proposed source: all 194/194 canonical country names return an exact match; all 194 country alias records remain present. Checks passed for US, USA, UAE, UK, South Africa, south afrca, United Arab Emirates, united arab emirats, Kuwet, Inda, Saudia, Bharat, Great Britain, Congo Kinshasa, Ivory Coast, Burma, Côte d'Ivoire, and São Tomé and Príncipe. The first search calls only the new normalizer/matcher; the lower comparison searches still call their original matcher.
- Safety backup branch: backup/pre-world-clock-first-search-regex-fix-web628-2026-12-08, created from Main commit 5e74a035cd1fa5fd8084d3aa5017c1b746119cca. Feature branch: fix/world-clock-first-search-regex-fix-web629-2026-12-08.
- PR #750 merged to Main as 52c7a5f524524caed2e83c8e7723bcbcf28708de. The web-only publisher workflow did not create a run for the connector-generated merge, so no workflow success is claimed. Published the exact verified source manually to diary-web/index.html and advanced latest.json to Web Update 629. Independently re-fetched both HTML files: byte-identical, Git blob SHA 72eebb1ab8fc6619b1bbd6b7b8240ebfbd519ef8. UTF-8 SHA-256 verified as 6e5cf035f556fedc42a088f1287077685247fe80138b139cb80a8ba51dd1fed8; latest.json advertises the same version and checksum.
- APK remains My Diary 1.0.232 / versionCode 231. No APK build, signing, release, native Android code, saved data, PIN, notes, photos, or MUAZZIN files are changed.
- **Phone Test: PASS — user-confirmed on 2026-12-08.** User explicitly confirmed the phone test for the first/upper World Clock country search passed after Web Update 629. This records the user's confirmation; no extra unreported test details are inferred.

---

# My Diary — World Clock First Search Country Names and Typo-Tolerant Matching — Web Update 628 — Phone Test Pending — 2026-12-08

- User clarified the target is only the first/upper World Clock search bar (the main city search), not either of the two lower Country Time Difference search boxes.
- Inspected the active Web Update 627 source. The first search searched available IANA city/time-zone names only; it did not include country names or aliases. The separate country data's alias fields were blank in the Web 627 baseline.
- Added a separate, isolated country-search alias map for all 194/194 country records. Each search entry includes the canonical displayed country name, official/long name and common/alternative/local/transliterated names where available, plus the ISO alpha-2 code. Examples include India/Bharat/Hindustan, Saudi Arabia/Saudia/KSA, UAE/Emirates, UK/Britain/Great Britain, USA/America, Myanmar/Burma, Türkiye/Turkey, Ivory Coast/Côte d'Ivoire, and the two Congo variants.
- The first search now searches cities and country capitals. Country results display the capital and full country name. Matching normalizes case, accents, punctuation and extra spaces; supports partial words, typo-tolerant word matching, and two-/three-word queries. Tested examples: Kuwet → Kuwait, Inda → India, Saudia → Saudi Arabia, united arab emirats → United Arab Emirates, south afrca → South Africa, Congo Kinshasa → DR Congo, Bharat → India, Great Britain → United Kingdom, UAE, USA, UK, Ivory Coast, and Burma → Myanmar.
- Preserved the existing city/time-zone options, saved-clock and favourite code, and result UI. The shared worldClockCountryData array and the two lower Country Time Difference search functions are unchanged from Web Update 627; their code was compared directly against Main before publishing.
- Static validation: all 194/194 canonical country names return an exact match; 194/194 alias records are present; all listed typo/alias test cases return the intended country as the top match. Both inline JavaScript scripts compile without syntax errors.
- Safety backup branch: backup/pre-world-clock-first-search-country-alias-fix-web627-2026-12-08, created from the verified Web Update 627 Main baseline. Feature branch: fix/world-clock-first-search-country-aliases-web628-2026-12-08.
- PR #749 merged to Main. Merge commit: 43a97e0eabbae0c786a865c43e110bbd75fffea2. The PR diff changed only web-source/index.html; no unrelated Diary files were changed.
- Published Web Update 628. Verified web-source/index.html and diary-web/index.html are byte-identical (Git blob SHA fca73befa77f341534a0956efb338567cf7002f2). Independently verified UTF-8 SHA-256: 98476494066e835b659324be31c13b55c679696307acd47575b1930cd5000f77. latest.json advertises webVersion 628 with this exact checksum.
- No new GitHub Actions publisher run appeared in the Actions run list after the connector-based Main commits; therefore no workflow success is claimed. The web mirror and feed were synchronized directly and independently re-fetched and verified.
- APK remains My Diary 1.0.232 / versionCode 231, unchanged. No APK build/sign/release, native Android, saved data, PIN, notes, photos, or MUAZZIN files were changed.
- Phone Test: PENDING — NOT marked PASS. User must receive Web Update 628 through Me → Check for Update, then test the first World Clock search with canonical country names, alternate names/codes, misspelled names, and two-/three-word searches. Do not mark PASS until the user explicitly confirms.

---


- User explicitly requested removal of both Web Updates 625 and 626 because the changes were incorrect. Web 625 caused the app's safe-rollback error on the user's phone; Web 626 attempted to fix the startup error but had not been phone-tested.
- Restored `web-source/index.html` and `diary-web/index.html` byte-for-byte from the verified pre-Web-625 backup branch `backup/pre-world-clock-all-three-search-aliases-web624-2026-12-07`, which contains the user-confirmed Web Update 624 baseline. Both restored files have Git blob SHA `0b289afe670ee5098eff86ea306266a37e240c58` and are byte-identical.
- This removes the Web 625 country-search alias/matching changes and the Web 626 declaration-order change from the active published web code. The verified Web 624 Country Time Difference feature remains intact. Web 625 and 626 commits remain in Git history/backups for audit and recovery; they are not part of the active web bundle.
- Safety backup branch of the exact pre-rollback Main: `backup/pre-rollback-web625-626-web626-2026-12-08`. Feature branch: `revert/remove-web-updates-625-626-restore-web624-web627-2026-12-08`.
- Advanced `latest.json` to **Web Update 627** (not downgraded to 624), with the restored Web 624 source checksum `fe0dc325d93a1d5508c01764925103c05291934214ce5ea8d9e745c8985be6f7`. This lets devices currently on Web 625/626 receive the rollback through **Me → Check for Update**.
- APK remains **My Diary 1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release. No native Android or MUAZZIN files changed.
- Static verification: restored source and mirror are byte-identical (Git blob SHA `0b289afe670ee5098eff86ea306266a37e240c58`), `latest.json` advertises Web Update 627 with the restored Web 624 checksum, and the GitHub web publisher workflow completed successfully.
- **Phone Test PASS — user-confirmed on 2026-12-08.** The user explicitly reported the phone test passed after the Web 627 rollback update. This is the user's confirmation; no additional unreported test details are inferred.

---

# My Diary — World Clock Initialization Order Fix — Web Update 626 — Phone Test Pending — 2026-12-08

- User reported that after receiving Web Update 625 through **Me → Check for Update**, My Diary displayed its safe-rollback error and then opened normally after rollback.
- Root cause confirmed in the live Web 625 source: `worldClockCountryCityOptions` called `worldClockCountryData.map(...)` before the `worldClockCountryData` array had been initialized. This caused World Clock startup initialization to fail and triggered the app's safety rollback.
- Corrected only the declaration order: moved the existing, unchanged 194-country `worldClockCountryData` declaration above the `worldClockCountryCityOptions` map call. No country records, aliases, time zones, matching functions, UI/design, saved Diary data, PIN, notes, photos, other Diary features, native Android code, APK, or MUAZZIN files were changed.
- Safety backup branch: `backup/pre-world-clock-country-data-order-fix-web625-2026-12-08`, created from the exact Web 625 Main baseline. Verified before editing that Register, `latest.json`, `web-source/index.html`, and `diary-web/index.html` matched Main; source and mirror were byte-identical (Git blob SHA `31acf7b9bc9436e49fb01e1d9e4aae50e2a19618`).
- Feature branch: `fix/world-clock-country-data-before-map-web626-2026-12-08`. PR [#747](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/747) merged to Main as `46005c60d47c4fb80f29de63fcb08aa3876916a5`. PR changed only `web-source/index.html` and `diary-web/index.html`; the existing country-data line was moved above its first use. Post-merge, both files are byte-identical (Git blob SHA `0bd98f7baf2e221456df4208a7befc0d9e01346e`).
- Static verification: exactly one country-data declaration remains; its position is before the map call; source and mirror contents are byte-for-byte identical; source line count is unchanged. This verifies the targeted initialization-order correction, not a full device/browser test.
- Feed metadata: `latest.json` advanced from Web Update 625 to **Web Update 626**. Published UTF-8 SHA-256: `00e708835afda5fa03e17f66d1ce549ecbe8bb20e4c393c39bf4186a0ff6b1f5`. Release notes state this is a web-only initialization fix.
- Register/feed metadata backup branch: `backup/pre-web626-feed-register-update-2026-12-08`.
- APK remains **My Diary 1.0.232 / versionCode 231**. No APK build, signing, or release. No native Android or MUAZZIN files changed.
- **Phone Test: PENDING — NOT marked PASS.** User must receive Web Update 626 through **Me → Check for Update**, confirm My Diary opens without the safe-rollback error, and test all three World Clock search boxes (city/country lookup and both country time-difference selectors). Record PASS only after the user explicitly confirms.

---

# My Diary — World Clock Country Name Search Improvements Across All Three Boxes — Web Update 625 — Phone Test Pending — 2026-12-07

- User asked to inspect all three World Clock search boxes, fill missing country-name variants, and make full country names and slightly misspelled two- or three-word searches return the correct country.
- Kept the existing city/time-zone search and added country matching to it: searching a country name or one of its known alternate names can now return that country's capital-city clock entry. The two Country Time Difference search boxes continue to compare country capital times and now use the same improved matching engine.
- Enriched all **194 country records**. Every record now has a non-empty search-alias list including its displayed country name, ISO alpha-2 code, official long name where available, and curated common, historical, local/transliterated, abbreviated, or alternative names where applicable. Examples include **India / Bharat / Hindustan**, **Saudi Arabia / KSA / Saudia**, **United Arab Emirates / UAE / Emirates**, **United Kingdom / UK / Britain / Great Britain**, **United States / USA / America**, **Myanmar / Burma**, **Türkiye / Turkey**, **Côte d'Ivoire / Ivory Coast**, and both Congo variants.
- Improved the shared search matching: case-insensitive, accent-insensitive, punctuation/extra-space normalization; full phrase and partial multi-word matching; typo-tolerant token matching with limited edit distance; exact short country codes and abbreviations are prioritized to avoid unrelated substring matches.
- Static validation: all **194/194** canonical country names match; all **194/194** country records have aliases; typo/multi-word checks passed for `Kuwet → Kuwait`, `Inda → India`, `Saudia → Saudi Arabia`, `united arab emirats → United Arab Emirates`, `south afrca → South Africa`, `Congo Kinshasa → DR Congo`, `Bharat → India`, `Great Britain → United Kingdom`, `UAE`, `USA`, and `UK`. Two inline scripts compile without syntax errors; all 194 time-zone identifiers are accepted by Intl.DateTimeFormat.
- Safety backup branch: `backup/pre-world-clock-all-three-search-aliases-web624-2026-12-07`, created from Main commit `f8ac8c3dbbec761ac0da184c59445d8fa6707dad`. The Register, latest.json, web-source/index.html, and diary-web/index.html were checked against Main before changes; the two web HTML files were byte-identical.
- Feature branch: `fix/world-clock-country-name-aliases-all-searches-web625-2026-12-07`. Corrected capital time zones for Kuwait (`Asia/Kuwait`), Republic of the Congo (`Africa/Brazzaville`), and DR Congo (`Africa/Kinshasa`). Source and mirror are byte-identical after publication; UTF-8 SHA-256: `4168c384d98531896aafe3ddcd90862d5fedbc2ca854e6edbf612e6d03cc09ba`. latest.json advertises Web Update **625** with this exact web SHA-256.
- Country-name reference sources: FCDO Geographical Names Index (common and official names; updated September 2026) https://www.gov.uk/government/publications/geographical-names-and-information ; ISO/UN country naming reference https://committee.iso.org/iso-3166-country-codes.html and https://unstats.un.org/unsd/methods/m49/m49regin.htm .
- APK remains **My Diary 1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release. No native Android or MUAZZIN files were changed.
- **Phone Test: PENDING.** After receiving Web Update 625 through **Me → Check for Update**, test the main city search with `India` and `Kuwet`; then test both country comparison boxes with `Inda`, `Saudia`, and a multi-word name such as `United Arab Emirats`. Confirm the suggestions show the correct full country/capital names and the selected times compare correctly. Do not mark PASS until the user confirms.

---

# My Diary — World Clock Country Time Difference — Web Update 624 — Phone Test PASS — 2026-12-07

- Added a separate **🌍 Country Time Difference** section at the bottom of the existing World Clock, directly below the existing city search and results. The existing city search, saved city list, favourites, sunrise/sunset display, and other Diary features remain in place.
- Added two independent country search boxes. Suggestions display the real country name and capital; typo-tolerant matching checks passed for **Kuwet → Kuwait**, **Inda → India**, and **Saudia → Saudi Arabia**. The offline country list contains 194 independent countries. For countries with multiple time zones, the comparison uses the capital's local time.
- Selected countries show live local time and date. The lower country's time is compared with the upper country's time, including exact hours/minutes. Time-zone offsets are calculated by the device's IANA/Intl time-zone data, so daylight-saving changes are applied automatically where relevant; no paid service or network API is required.
- Static validation: 194 country records loaded; every IANA zone identifier was accepted by Intl.DateTimeFormat; typo-match checks passed. Existing World Clock city controls remain in their original order; the country comparison is appended below them.
- Safety backup branch: `backup/pre-country-time-difference-web624-2026-12-07`, created from Main commit `1a616314e8f60a9c2129361dde846fc9d7027980` and verified at that exact head before editing.
- Feature branch: `feat/world-clock-country-time-difference-web624`; PR [#744](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/744) merged to Main as `e205db348735c87f0a4112528147aaf4ca85a377`. Verified on Main after merge: `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `0b289afe670ee5098eff86ea306266a37e240c58`); independently calculated UTF-8 SHA-256 for both is `fe0dc325d93a1d5508c01764925103c05291934214ce5ea8d9e745c8985be6f7`. Live `latest.json` advertises Web Update 624 with the same SHA-256.
- APK remains **My Diary 1.0.232 / versionCode 231**; no APK build, signing, or release. No native Android source or MUAZZIN files are changed.
- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed that Web Update 624 passed on the phone. This records the user's confirmation of the Country Time Difference feature; no additional device diagnostics or unreported test cases are implied.
- This is a **register-only phone-test confirmation**. No source-code change, Web Update increment, APK build, signing, or release was performed. APK remains **My Diary 1.0.232 / versionCode 231**. No MUAZZIN files were changed.

---

# My Diary — My Udhaar Hisab Favourite No “Save ho gaya” Message — Web Update 623 — Phone Test PASS — 2026-12-07

- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed that the corrected visible ⭐ Favourite button directly on a My Udhaar Hisab entry card now works as expected: Favourite toggles correctly and the unwanted “Save ho gaya” message does not appear.
- This confirms the published Web Update 623 phone test for the corrected entry-card tap path. The earlier Web Update 622 change had modified a separate long-press/action-menu handler; Web Update 623 corrected the actual visible card button handler.
- This is a **register-only phone-test confirmation**. No source-code change, Web Update increment, APK build, signing, or release was performed for this confirmation.
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`. No native Android code or MUAZZIN files were changed.
- Safety backup branch: `backup/pre-phone-pass-udhaar-favourite-web623-register-2026-12-07`; the backed-up Register, latest.json, web-source/index.html, and diary-web/index.html were verified against Main before this register-only update. The two web HTML files were byte-identical (Git blob SHA `cdabc3945c7bcd34c1ab61d6ab61af25d611c915`); latest.json advertised Web Update 623 and web SHA-256 `7f7d55c737be85a1a944586e5038e786c0930f4d2d2aa67dbcb137d147731a4f`.
- Record branch: `docs/record-udhaar-favourite-phone-pass-web623-2026-12-07`.

---

# My Diary — Correct My Udhaar Hisab Entry-Card Favourite Status — Web Update 623 — Phone Test Pending — 2026-12-07

- Correction to the previous Web Update 622 fix: the earlier change modified the long-press/action-menu Favourite handler, but the visible ⭐ Favourite button directly on each My Udhaar Hisab entry card had a separate handler that still displayed “Save ho gaya”. This is why the user's phone test still showed the message. The earlier fix was incomplete; the wrong handler was changed for the user's visible tap path.
- Rechecked the actual Main source and identified the exact entry-card handler at the record-actions block (the shared handler for My Kharcha and My Udhaar Hisab).
- Corrected only that handler's success callback: when `kind==='udhaar'`, it now clears `meFeatureStatus`; for `kind==='kharcha'`, the existing `mf('saved')` message remains. Favourite persistence, state toggle, list refresh, disabled-button handling, and failure rollback/message remain unchanged. The separate long-press/action-menu handler also retains its Web Update 622 Udhaar-specific status suppression.
- Safety backup branch: `backup/pre-record-correct-udhaar-card-favourite-web623-register-2026-12-07`; verified Main baseline source, mirror, Register, and latest.json blob SHAs before the register-only update. Source and mirror were byte-identical.
- Feature safety backup branch: `backup/pre-correct-udhaar-card-favourite-status-web622-2026-12-07`.
- Feature branch: `fix/udhaar-card-favourite-no-save-message-web623-2026-12-07`. PR [#741](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/741) merged to Main as `447c365c9f9f686e5bf5fbb4422e860fa3c7d5c3`; exactly one file changed, one insertion and one deletion in `web-source/index.html`.
- Web-only publisher workflow [#906](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47872054500) completed **SUCCESS**. Published **Web Update 623** with manifest web SHA-256 `7f7d55c737be85a1a944586e5038e786c0930f4d2d2aa67dbcb137d147731a4f`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `cdabc3945c7bcd34c1ab61d6ab61af25d611c915`).
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK build, signing, or release. No native Android code or MUAZZIN files were changed.
- **Phone Test: PENDING.** User must receive Web Update 623 through **Me → Check for Update**, then tap the visible ⭐ Favourite button on a My Udhaar Hisab entry and confirm that “Save ho gaya” no longer appears and Favourite still toggles correctly. Also check that My Kharcha's existing Favourite status message remains unchanged. Do not mark PASS until the user confirms.

---

# My Diary — My Udhaar Hisab Favourite: Hide “Save ho gaya” Status — Web Update 622 — Phone Test Pending — 2026-12-07

- User reported that toggling Favourite on any entry in **🤝 My Udhaar Hisab** displayed the “Save ho gaya” success text, which should not appear for this action.
- Checked the live Main source and identified the shared Favourite handler as the cause: after a successful storage write it unconditionally assigned the generic saved-status text for all supported sections.
- Changed only that handler's success callback: when `kind==='udhaar'`, it now clears `meFeatureStatus` instead of displaying the saved text. Other sections retain their existing saved-status message. Favourite storage, toggle state, list refresh, and failure status remain unchanged.
- Safety backup branch: `backup/pre-udhaar-favourite-status-web621-2026-12-07`, created from the pre-change Main baseline; verified source, mirror, Register, and latest.json backup blob SHAs. Register-publication backup branch: `backup/pre-record-udhaar-favourite-web622-register-2026-12-07`; verified Register and live source/mirror/latest.json SHAs before this register-only update.
- Feature branch: `fix/udhaar-favourite-no-save-message-web622-2026-12-07`. PR [#739](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/739) merged to Main as `9e0b5f78b114730c7341f7ba7d32934fe0fa2947`. PR diff was exactly one file, one insertion and one deletion in `web-source/index.html`.
- Web-only publisher workflow [#905](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47870942709) completed **SUCCESS**. Published **Web Update 622** with manifest web SHA-256 `0dccec48a0642bc43ec36bd9d5bfa430995529ef53ebcf8efc05cc36cfb3c6a0`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `001bf0047a466e43a5b27b498f3ef58a42979287`).
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK build, signing, or release. No native Android code or MUAZZIN files were changed.
- **Phone Test: PENDING.** User must receive Web Update 622 through **Me → Check for Update**, favourite and unfavourite a My Udhaar Hisab entry, and confirm that the “Save ho gaya” text does not appear while the Favourite state still changes correctly. Do not mark PASS until the user confirms.

---

# My Diary — Diary Status Popup Click Isolation — Web Update 621 — Phone Test PASS — 2026-12-07

- User tested Web Update 620 and reported the Me menu still closed after the Diary Lock-off confirmation popup was dismissed. User suspected the popup's position outside the Me menu was involved.
- Rechecked the actual Main source and found the exact cause: setupDiaryStatusPopup() appends the status popup under the Diary overlay, whose outside-click handler hides the Me panel. Clicks inside the popup (including its Close control) bubbled to the overlay and were treated as outside clicks. The prior Web Update 620 helper restored the menu before the popup was dismissed but did not stop this later bubbling click.
- Changed only setupDiaryStatusPopup(): added one click handler on the existing popup that stops propagation. Popup position/design, Close and Copy behavior, PIN/lock logic, other menus, saved data, other Diary features, native Android/APK, and MUAZZIN remain unchanged.
- Backup branch: backup/pre-status-popup-click-isolation-web621-register-2026-12-07. Feature branch: fix/status-popup-does-not-close-me-menu-web621-2026-12-07. PR [#736](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/736) merged as f4dc791f69926005083f6be178b6855ed5b2bcf2 (one insertion, one deletion in web-source/index.html).
- Web-only publish workflow [#904](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47848092926) completed **SUCCESS**. Published **Web Update 621**; latest.json webSha256 is 5169ac8a24958dbcc8ba876ab6f9ee59ab8960aeedb178e74d4c5dab04e60947. Verified web-source/index.html and diary-web/index.html are byte-identical (Git blob SHA 6f58483a65c3b7988c1b55b08e73bfe1bd208ff4).
- APK remains **My Diary 1.0.232 / versionCode 231**, unchanged. No APK build/sign/release. No MUAZZIN files touched.
- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed that Web Update 621 passed on the phone. The Diary Lock-off confirmation popup can be dismissed without the Me menu closing. This records the user's phone-test confirmation only; no additional device diagnostics or test cases are implied.
- This is a register-only confirmation. No source-code change, Web Update increment, APK build, signing, or release was performed. APK remains **My Diary 1.0.232 / versionCode 231**. No MUAZZIN files were touched.

---

# My Diary — Keep Me Menu Open After Diary Lock Off — Web Update 620 — Phone Test Pending — 2026-12-07

- User reported that when they are inside the **Me** menu and tap **🔓 Diary Lock Band Karein**, the successful lock-off flow returns them to the main Diary screen. User clarified that after entering the correct PIN, they should remain in the **Me** menu.
- Changed only the successful turnDiaryLockOff() path in web-source/index.html: after removing the PIN shade and showing the existing lock-removed status, it now calls the existing keepDiaryMeMenuOpen() helper to explicitly restore the Me panel as visible, set **Me** expanded, and retain the open-menu styling.
- PIN validation, PIN/recovery data removal, wrong-PIN popup, lock settings, other menu actions, saved data, all other Diary sections, and native Android/APK code were not changed.
- Safety backup branch: backup/pre-me-menu-lock-off-web620-register-2026-12-07; source, mirror, Register, and latest.json blob SHAs were checked against Main before editing. Feature branch: fix/me-menu-stays-open-after-diary-lock-off-web620-2026-12-07.
- PR [#734](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/734) merged to Main as 1453d61516dc1c34d12fe6659f69225a64fdd79c. The PR changed only web-source/index.html (one insertion, one deletion).
- Web-only publisher workflow [#903](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47846533480) completed **SUCCESS**. Published **Web Update 620**; latest.json advertises web SHA-256 270ca4bd3e466a98136134def250b44b42e4a484ca2cabd1e872c6b1eb7f16a3. Verified web-source/index.html and diary-web/index.html are byte-identical (Git blob SHA d83ff269c8795c898f7227181d5d310d089fd69d).
- APK remains **My Diary 1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release was performed. No MUAZZIN files were touched.
- **Phone Test: PENDING.** After receiving Web Update 620 through **Check for Update**, test that turning Diary Lock off from inside the Me menu leaves the Me menu open after the correct PIN is entered. Do not mark PASS until the user confirms.

---

# My Diary — My Udhaar Hisab Save Confirmation Popup — Web Update 619 — Phone Test PASS — 2026-12-07

- User reported that after saving an entry in **🤝 My Udhaar Hisab**, the success message appeared in the form's status text instead of a popup.
- Checked the actual Main source: the shared save handler already routes **💰 My Kharcha** to the existing persistent Save popup (with Copy and × close), but **🤝 My Udhaar Hisab** fell through to the inline status text branch.
- Changed only the success-message routing so both `kind==='kharcha'` and `kind==='udhaar'` clear the inline status and call the existing Save popup. The popup's Copy action and × close behavior are reused unchanged.
- No changes to Udhaar entry fields, payment calculations/history, saved records, Edit, Search, Favourite, Delete, PIN, other Diary sections, native Android/APK, or MUAZZIN. Web-only change; no APK build, signing, or release.
- Safety backup branch: `backup/pre-udhaar-save-popup-web619-2026-12-07`; source, mirror, and Register blob SHAs were verified identical to Main before editing.
- Feature branch: `fix/udhaar-save-popup-web619-2026-12-07`.
- PR [#730](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/730) merged to Main as `c46dc5911f26f90a5b516cb73f12394e0bfcc47d`.
- Web-only publisher workflow [#902](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47834686994) completed **SUCCESS**. Published **Web Update 619** with manifest web SHA-256 `39da1e268f80393f8649f9c2e4cff12f2a833f064fe8248bea5f0ad0c0a9b71e`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `e7b8f317121ca6bfb7ae6a6ee5ae90f45be1bc2e`).
- APK remains **My Diary 1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release was performed.
- Register publication-verification backup branch: `backup/register-udhaar-save-popup-publish-619-2026-12-07`; Register and source backup SHAs were verified against Main before this register-only update.
- Register verification branch: `docs/record-udhaar-save-popup-publish-619-2026-12-07`.
- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed that the My Udhaar Hisab Save confirmation popup in Web Update 619 works on the phone. This records the user's phone-test confirmation only; no additional device diagnostics or test cases are implied.
- This is a register-only confirmation. No source-code change, web-version increment, APK build, signing, or release was performed. APK remains **My Diary 1.0.232 / versionCode 231**. No MUAZZIN files were touched.

---

# My Diary — My Udhaar Hisab Heading Font Size 14px — Web Update 618 — Phone Test PASS — 2026-12-07

- User requested that the **🤝 My Udhaar Hisab** heading between the Back and PIN buttons be increased from **12px to 14px**.
- Changed only the heading's scoped CSS `font-size` from `12px` to `14px`. Kept `line-height:1.2`, flex layout, wrapping, alignment, Back button, PIN button, and all other styles unchanged.
- No form fields, payment controls/history, saved entries, data, PIN logic, other Diary sections, native Android source, or MUAZZIN files changed.
- Web-only update. No APK build, signing, or release; APK remains **My Diary 1.0.232 / versionCode 231**.
- Safety backup branch: `backup/udhaar-heading-14px-web618-2026-12-07`; source, register, and mirror were verified against Main before editing.
- Feature branch: `fix/udhaar-heading-14px-web618-2026-12-07`.
- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed both recent My Udhaar Hisab changes (Web Update 617 removal of the separate lower ＋ Jama Karein button, and Web Update 618 heading font size increased to 14px) passed the phone test.

---

# My Diary — My Udhaar Hisab Remove Separate Lower Jama Karein Button — Web Update 617 — Phone Test PASS — 2026-12-07

- User requested that the separate lower **＋ Jama Karein** button on each saved My Udhaar Hisab entry be removed, while keeping the upper **Ab Tak Jama Hui Raqam (₹)** field in the Edit form.
- Removed only the saved-entry card's separate lower payment button and its click handler. The upper paid-amount field remains available through **Edit**. Saving that field continues to update payment totals and payment history using the existing logic.
- Preserved total amount, paid and remaining calculations, payment history display/storage, existing saved entries, Edit, Search, Favourite, Delete, PIN protection, other Diary sections, native Android source, and all user data. Only the one lower-button block in `web-source/index.html` was changed. The unused translation labels were intentionally left untouched.
- This is a web-only change. No APK build, signing, or release; APK remains **My Diary 1.0.232 / versionCode 231**. No MUAZZIN files touched.
- Safety backup branch: `backup/remove-udhaar-separate-payment-button-web617-2026-12-07`; source and Master Register blob SHAs were verified identical to Main before editing.
- Feature branch: `fix/remove-udhaar-separate-payment-button-web617-2026-12-07`.
- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed both recent My Udhaar Hisab changes (Web Update 617 removal of the separate lower ＋ Jama Karein button, and Web Update 618 heading font size increased to 14px) passed the phone test.

---

# My Diary — My Udhaar Hisab PIN Button Size — Web Update 616 — Phone Test PASS — 2026-12-07

- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed that Web Update 616 was received on the phone and the My Udhaar Hisab PIN button size now matches the My Kharcha PIN button.
- The PIN button uses the shared sizing (70px minimum width, 38px minimum height, and matching padding). The My Udhaar Hisab heading remains 12px; its wrapping and header layout are unchanged.
- This is a register-only confirmation. No source-code change, web-version increment, APK build, signing, or release was performed. No MUAZZIN files were touched.
- Safety backup branch: `backup/phone-pass-udhaar-pin-web616-2026-12-07`; verified the backed-up register blob SHA matches Main before this update.
- Record branch: `docs/record-udhaar-pin-phone-pass-web616-2026-12-07`.

---

# My Diary — My Udhaar Hisab PIN Button Matches My Kharcha — Web Update 616 — Phone Test Pending — 2026-12-07

- User requested that the **PIN** button in 🤝 My Udhaar Hisab match the size of the PIN button in 💰 My Kharcha.
- Removed only the My Udhaar Hisab-specific compact sizing override from its PIN button. It now uses the same shared button sizing as My Kharcha: **70px minimum width, 38px minimum height, and the same padding**. The Back button styling is unchanged.
- The **My Udhaar Hisab** heading remains **12px**; its wrapping and header layout are unchanged.
- Only the scoped CSS rule in `web-source/index.html` was changed. No saved data, PIN logic, payment history, other Diary sections, native Android code, APK, or MUAZZIN files were changed.
- Safety backup branch: `backup/pre-udhaar-pin-match-kharcha-web615-2026-12-07`. Feature branch: `fix/udhaar-pin-size-match-kharcha-web616-2026-12-07`.
- **Phone Test: PENDING.** After Web Update 616 is available, user should confirm that the My Udhaar Hisab PIN button matches My Kharcha in size and remains fully visible. Do not mark PASS until user confirms.

---

# My Diary — My Udhaar Hisab Paid Amount Edit + Header Fit — Web Update 615 — Phone Test PASS — 2026-12-07

- User requested a separate **Ab Tak Jama Hui Raqam** field below the total amount, editable through the entry's **Edit** action. Added the field in My Udhaar Hisab; opening Edit pre-fills the current paid total. Saving an increased amount appends only the additional payment to the existing payment history; reducing the paid total adjusts the newest payment records first, preserving earlier history where possible. Paid amount cannot be negative or exceed the total udhaar amount. The displayed remaining amount continues to calculate automatically.
- Fixed only the My Udhaar Hisab header layout: its long heading can wrap within the space between Back and PIN, while those controls remain fully visible. The style is scoped to My Udhaar Hisab, including its PIN screen.
- Preserved the existing separate **＋ Jama Karein** payment action, payment history, saved entries, search, favourite, edit/delete, PIN protection, and all other Diary sections. Web-only change; no APK build, signing, or release. No MUAZZIN files touched.
- Safety backup branch: `backup/pre-udhaar-paid-edit-header-web614-2026-12-07`. Feature branch: `fix/udhaar-paid-amount-edit-header-web615-2026-12-07`.
- **Phone Test: PASS — user-confirmed on 2026-12-07.** User confirmed that Web Update 615 was received on the phone and the phone test passed. This records the user's confirmation only; no additional individual test cases or device diagnostics are implied. No source-code change, web-version increment, APK build, signing, or release was performed for this confirmation.

---

# PENDING — My Kharcha Save PDF Native File Picker — Next APK Build — 2026-12-07

- User asked to defer the **💰 My Kharcha → 📄 PDF Report → 📄 Save PDF** native Save As improvement until the next time an APK build is required. Do **not** create a separate APK build just for this pending task.
- Current behavior was checked in the live Main source: the Save PDF button still updates the report status and calls `window.print()`, so the user must choose the browser/Android print menu's “Save as PDF” option. The report popup, selected-entry report content, Copy action, and close control are already working and must remain unchanged.
- The Android native integration script already adds the `DiaryAppActions` JavaScript bridge and has a native `ACTION_CREATE_DOCUMENT` picker flow for JSON backups (`saveBackup`), but no corresponding PDF-save bridge/function was found. Existing `openDocument` and `saveMemoryImage` functions serve different purposes and must not be repurposed.
- **Pending implementation for the next APK build:** add a dedicated native PDF save method using Android Storage Access Framework `ACTION_CREATE_DOCUMENT` with MIME type `application/pdf`, a sensible suggested filename, and the selected destination URI; write the generated PDF bytes to that URI and report success/cancel/failure back to the web UI. Connect only the My Kharcha Save PDF button to this native method when available, retaining the existing print-to-PDF fallback for web/browser use.
- Preserve the existing report popup, entry selection, report rows/totals/date formatting, Copy, close control, all saved Kharcha data, other Diary features, PIN/security, native identity/signing, and MUAZZIN. Make no unrelated changes. Verify the native save picker on the phone after the APK is built; do not mark Phone Test PASS before the user confirms.
- **Status: PENDING — deferred until the next otherwise-needed APK build.** Current APK remains **My Diary 1.0.232 / versionCode 231**; no APK build, signing, or release was performed for this deferred request.
- Register-only safety backup branch: `backup/pre-kharcha-pdf-native-save-pending-register-2026-12-07` (created from Main commit `654c8372320f5dc2455cb3360c4be558df28d67e`; register blob SHA verified identical to Main before editing). Working branch: `docs/record-kharcha-pdf-native-save-apk-pending-2026-12-07`.

# My Diary — My Udhaar Hisab — Web Update 614 — Phone Test PASS — 2026-12-07

- Added a separate **🤝 My Udhaar Hisab** button in the Me menu immediately after **💰 My Kharcha**.
- The new section supports entries for **Diya** or **Liya**, person name, optional mobile number, date, total amount, optional return date, and details. It displays total, paid, and remaining amounts, with a separate payment-history list.
- Each payment is recorded against that entry with its date. Payments greater than the remaining balance are rejected. Editing the total amount below already-recorded payments is also rejected. The section shows separate outstanding totals for money given and borrowed.
- Added Search (name, mobile, date, amount), Favourite, Edit, Delete, long-press actions, edit-cancel control, and the existing per-section PIN protection. Roman, English, and Hindi labels were added.
- Uses the existing `diary_me_features_v1` IndexedDB records store with a separate `kind: "udhaar"` discriminator; no database version/schema upgrade or changes to existing record kinds. No existing Kharcha, Calendar, Reminder, Documents, Memories, Private Locker, notes, saved files, or native Android code was intentionally changed.
- Only `web-source/index.html` was changed for the feature; the Master Register was also updated. Both inline JavaScript blocks passed syntax compilation. PR [#721](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/721) merged to Main as `b867198415ae505f1a74436ace51ffc387f78059`.
- Web-only publisher workflow [#897](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47818847600) completed **SUCCESS**. Published **Web Update 614** with web SHA-256 `9e5e0162cdf7823346d66eb2df636ad765bfaf4f07d8cd2fee6b0417975800b8`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `ef3a14d1a64bbca7540fcf28f3e9d98c223fb1cc`).
- APK remains **My Diary 1.0.232 / versionCode 231**, unchanged. No APK build, signing, or release was performed. No MUAZZIN files were touched.
- Safety backup branch: `backup/pre-my-udhaar-hisab-web613-2026-12-07`, created from Main commit `074de5f9740bcf2e05836e5cbd348efafbb2cef0`; the backup source blob was verified identical to Main before editing.
- Feature branch: `feat/my-udhaar-hisab-web614-2026-12-07`.
- **Phone Test: PASS — user-confirmed on 2026-12-07.** The user has confirmed that My Udhaar Hisab Web Update 614 passed on their phone. This records the user's phone-test confirmation; no additional device checks or individual test cases are implied.

---

# My Diary — Private Locker Select + Multi-Select Bulk Delete — Web Update 613 — Phone Test PASS — 2026-12-06

- User asked to add the missing **Select** action to the 🔐 Private Locker long-press menu after comparing its behavior with 📅 Personal Calendar.
- Checked the actual Personal Calendar implementation: long-press **Select** starts bulk-selection mode, the first record is selected immediately, other records can be checked individually, a selected-count bar appears, **Delete Selected** asks for confirmation and removes only selected records, and **Done** exits selection mode.
- Implemented the same flow in Private Locker: **Select** appears in the long-press menu; entering the mode selects the pressed entry; checkboxes allow selecting/deselecting multiple entries; selected count updates; confirmed bulk delete removes selected encrypted records using the existing Private Locker delete routine; **Ho Gaya** exits and clears selection.
- Selection is transient UI state only. Existing encrypted storage format, encryption/decryption, PIN/recovery, saved records, single-entry Delete/Copy/Favourite/Edit actions, and inline controls remain unchanged.
- Only `web-source/index.html` changed (34 insertions, 1 deletion). No other Diary sections, APK/native Android, or MUAZZIN changes. No APK rebuild/sign/release.
- Safety backup branch: `backup/pre-private-locker-select-web612-2026-12-06`, verified source blob matched Main before editing. Feature branch: `fix/private-locker-select-bulk-delete-web613-2026-12-06`.
- PR [#719](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/719) merged to Main as `3d7156a6f37a440f682fa635628c00ac64ea8b20`.
- Web-only publisher workflow [#896](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47684106408), run ID `47684106408`, completed **SUCCESS**. Published **Web Update 613**; live `latest.json` advertises web SHA-256 `811fed92976ebbd0f644eaaa807f1958583349690097cc1adad05ddf8b028e4b`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `3de93e97889ce83c0a46c95bc846655d07073d25`).
- APK remains **My Diary 1.0.232 / versionCode 231**, unchanged.
- **Phone Test: PASS — user-confirmed on 2026-12-06.** User confirmed that Web Update 613 passed on the phone. This records the user's test confirmation only; no additional device checks are implied. No source-code change, web-version increment, APK build, signing, or release was performed for this confirmation.

---

# My Diary — Private Locker Long-Press Actions Match Personal Calendar — Web Update 612 — Phone Test Pending — 2026-12-06

- User requested that long-pressing an entry in **🔐 Private Locker** show the same kind of action menu as long-pressing an entry in **📅 Personal Calendar**.
- Added a 550 ms long-press/context-menu action menu to each Private Locker entry with **🗑️ Hataayein, Copy Karein, ⭐ Favourite, and ✏️ Edit Karein**, using the same compact floating menu presentation and placement behavior as Personal Calendar.
- Copy creates a separate encrypted Private Locker record with a fresh ID and timestamp; Favourite updates the existing encrypted record; Edit and Delete reuse the existing entry actions. Existing inline Favourite/Edit/Delete buttons remain unchanged.
- The Calendar/Reminder-only **Select** bulk action is not included because Private Locker has no existing bulk-selection flow; no new bulk-delete feature was added.
- Only `web-source/index.html` changed for this feature (47 insertions, 1 deletion). Private Locker encryption, IndexedDB schema, PIN/recovery, saved entries, all other Diary sections, native Android/APK, and MUAZZIN remain untouched. No APK rebuild, signing, or release.
- Safety backup branch: `backup/pre-private-locker-longpress-menu-web611-2026-12-06` (verified its source blob exactly matched Main before editing). Feature branch: `fix/private-locker-calendar-style-longpress-menu-web612-2026-12-06`.
- PR [#718](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/718) merged to Main as `f2d0e14baebfbe6a8c76b515af78819ce72912be`.
- Web-only publisher workflow [#895](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47683460208), run ID `47683460208`, completed **SUCCESS**. Published **Web Update 612**; live `latest.json` advertises web SHA-256 `e3e587c6a0bc2283d7aac4d16d7868e3c8ce3f052e54aa64de6e92e80ba60e1b`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `7b62815557b666e5d61fc091c65fdff59ec41c01`).
- APK remains **My Diary 1.0.232 / versionCode 231**; unchanged.
- **Phone Test: Pending.** Do not mark PASS until the user confirms the latest Web Update 612 has been tested on the phone.

---

# My Diary — My Memories Smooth Favourite Reordering — Web Update 611 — Phone Test PASS — 2026-12-06

- User reported that after Web Update 610, the whole 📒 My Memories page moved/jumped when toggling Favourite, unlike the smooth 📁 My Documents experience.
- Cause: Web Update 610 called `renderMeFeatureList('memories')` after Favourite changes, clearing and rebuilding the entire Memories list. This caused scroll/layout movement.
- Fix: only 📒 My Memories uses the existing targeted DOM reordering approach already used by 📁 My Documents. Capture each record's original order before favourite sorting, then reorder the existing card elements in place when Favourite changes; do not re-render/recreate the list. Enable normal scroll anchoring for Memories as in Documents. Removing Favourite restores the original record position while preserving the existing card and page scroll.
- Only `web-source/index.html` changed for this feature (5 insertions, 5 deletions). Documents behavior remains unchanged; no other Diary section, saved records/photos, favourite persistence, PIN, reminders, design, or native Android source changed. No APK rebuild/sign/release. No MUAZZIN files touched.
- Safety backup branch: `backup/pre-memories-smooth-favourite-web610-2026-12-06`. Feature branch: `fix/memories-smooth-favourite-reorder-web611-2026-12-06`.
- PR [#715](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/715) merged to Main as `10f381cb5399cb33e6efcf640093a721faaa9f13`.
- Web-only publisher workflow [#894](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47679704180), run ID `47679704180`, completed **SUCCESS**. Published **Web Update 611**, manifest web SHA-256 `10b9eb7a43271b6f39e2cb0dcde5908528c14ccd52327eed49e52063afca592a`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `e39ea0736639171d4f2b2caa0986e63fd6135a1a`).
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; unchanged.
- **Phone Test: PASS — user-confirmed on 2026-12-06.** User confirmed Web Update 611 passed on the phone: in 📒 My Memories, Favourite moves the entry to the top, removing Favourite restores its original position, and the page/scroll remains smooth without the whole page jumping, matching the 📁 My Documents experience. This records the user's confirmation only; no additional device tests are implied. No source-code change, web-version increment, APK build, signing, or release was performed for this confirmation.

---

# My Diary — My Memories Favourite Removal Restores Original Entry Position — Web Update 610 — Phone Test Pending — 2026-12-06

- User reported that in **📒 My Memories only**, favouriting an image correctly moves it to the top, but removing Favourite leaves it near the top instead of restoring its normal list position until the section is reopened.
- Root cause: the Memories toggle handler manually inserted an un-favourited card at the beginning of the non-favourite group, rather than reapplying the section's canonical list ordering.
- Changed only the Memories branch of the existing Favourite handler: after the existing favourite state is saved successfully, call `renderMeFeatureList('memories')` to rebuild the Memories list using its existing ordering. The Documents branch retains its existing search behavior; no other section or favourite implementation changed.
- Preserved Memories records, image blobs, titles/details, favourite persistence, search, existing action controls, Documents, other Diary sections, native Android source, APK, and MUAZZIN. Only `web-source/index.html` changed for the feature (1 insertion, 1 deletion); no native APK build, signing, or release.
- Safety backup branch: `backup/pre-memories-unfavourite-position-web609-2026-12-06`. Feature branch: `fix/memories-unfavourite-restore-position-web610-2026-12-06`.
- PR [#713](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/713) merged to Main as `d0304b4a365be40983f19d577d125e6f515a0d44` (squash merge commit).
- Web-only publisher workflow [#893](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47679103908), run ID `47679103908`, completed **SUCCESS**. Published **Web Update 610**, manifest web SHA-256 `3eff0e1b1b0b271d3bf05c4035d510ea547dba9a2594b08d350123b55c543130`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `002611e47253b0bac4ae62a662b9cef93808df32`).
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK rebuild, signing, or release.
- **Superseded by Web Update 611 before phone testing.** Web Update 611 replaces the full-list Memories re-render with targeted in-place reordering to prevent page movement; test the latest Web Update 611 instead.

---

# My Diary — My Documents + My Memories Centered Open/Download Buttons — Web Update 609 — Phone Test PASS — 2026-12-06

- User requested that the existing **Kholein/Open + Download** button pair in both 📁 My Documents and 🧠 My Memories be centered instead of left-aligned.
- Changed only the shared `.diary-file-action-row` CSS alignment from `justify-content:flex-start` to `justify-content:center`. Existing one-line layout, 3D button styling, sizing, labels, click/download handlers, and status placement are unchanged.
- Preserved saved files and records, previews, Edit/Favourite/Delete controls, all other Diary sections, native Android source, APK, and MUAZZIN. Web-only CSS change; no APK build, signing, or release.
- Safety backup branch: `backup/pre-center-documents-memories-buttons-web608-2026-12-06`. Feature branch: `fix/center-documents-memories-open-download-web609-2026-12-06`.
- PR [#712](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/712) merged to Main as `e3d025c90f3546646d2bc45297106c2044ae43f0`; compare verified exactly one file changed (`web-source/index.html`), with 1 insertion and 1 deletion.
- Web-only publisher workflow [#892](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47678114727), run ID `47678114727`, completed **SUCCESS**. Published **Web Update 609**, manifest web SHA-256 `d4ea62b09871b25748747364e89de54ca53251c9774e895fbd9261c0ef0f7b95`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `7000e0a4803384599da07e765c5f732f2a7c04b3`).
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK rebuild, signing, or release.
- **Phone Test: PASS — user confirmed on 2026-12-06.** User applied Web Update 609 through Me → Check for Update and confirmed the centered button layout in both My Documents and My Memories. This PASS records the user's confirmation only; no additional device tests are implied.

---
# My Diary — My Documents + My Memories Open/Download Buttons Side by Side — Web Update 608 — Phone Test PASS — 2026-12-06

- User requested that the existing 3D **Kholein/Open** and **Download** buttons in both 📁 My Documents and 🧠 My Memories appear side by side on one line instead of vertically stacked.
- Added a small action-row wrapper only around the existing image Open/Kholein and Download controls in each section. Both controls retain their existing 3D appearance, intrinsic text sizing, and original click/download handlers. Download status messages remain below the button row.
- Preserved saved files and records, previews, Edit/Favourite/Delete controls, all other Diary sections, native Android source, APK, and MUAZZIN. Web-only change; no APK build, signing, or release.
- Safety backup branch: `backup/pre-documents-memories-buttons-one-row-web607-2026-12-06` (verified source blob matches the Web 607 main source before editing). Feature branch: `fix/documents-memories-open-download-one-row-web608-2026-12-06`.
- PR [#711](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/711) merged to Main as `e4e3c1aae9455caa46535ccbcc921763d8cdabf3`; only `web-source/index.html` changed (27 insertions, 3 deletions).
- Web-only publisher workflow [#891](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47677167290), run ID `47677167290`, completed **SUCCESS**. Published **Web Update 608**, manifest web SHA-256 `c4afc7ad25eb6fca3fadda54a61f718a49f860b12ec5f27a35960d140c24cf52`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `dd5e2c004d9e311b3b44c76b099ad3dc0d565975`).
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK rebuild, signing, or release.
- **Phone Test: PASS — user-confirmed 2026-12-06.** User explicitly confirmed that Web Update 608 passed the phone test. Recorded as user-confirmed; no additional device checks beyond the user's confirmation are implied. No source-code change, web-version increment, APK build, signing, or release was performed for this test confirmation.

---

# My Diary — My Documents + My Memories Open/Download 3D Auto-Fit Buttons — Web Update 607 — Phone Test PASS — 2026-12-06

- User confirmed **Phone Test: PASS** for Web Update 607 on 2026-12-06. Recorded as user-confirmed; no additional device tests are implied.
- The tested change is the Documents and Memories **Kholein / Download** controls styled as 3D buttons that automatically fit their text.
- Web Update 607 is published in live `latest.json` (webVersion **607**; web SHA-256: `ac00fdbe95dda95e27c03ac77aa3963e98e4f0c9b2b7228b23c0f92fb8fc2c00`). Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `1e504fdd9a6a527148e7e1e82e410cae2b89aa49`).
- Feature PR #710 merged as `145c2a9a652c1606bfabf4cbf205e2924938d810`; publisher commits: `b4296f16e0fcc51d6dcf3ebf999c41eaf2dc6b2d` and mirror sync `3c71a0cae8632fd38cf2a8e07c269a3f8c14083b`.
- APK remains **1.0.232 / versionCode 231**; this was a web-only update, with no APK rebuild or release. No MUAZZIN project was touched.

---

# My Diary — My Kharcha Inline + Long-Press Favourite — Web Update 602 — Phone Test PASS — 2026-12-06

- User requested My Kharcha to match the My Documents Favourite controls and asked for the same Favourite option from the entry press/long-press menu.
- Added the visible **✏️ Edit + ⭐ Favourite + 🗑️ Delete** row to each Kharcha entry. Favourite toggles the existing `isFavourite` field through `meFeaturePut`; favourite entries sort above non-favourites while retaining their relative order.
- Enabled the existing entry long-press menu for Kharcha with **Delete, Copy, ⭐ Favourite, and Edit**. The Calendar/Reminder-only bulk Select action is intentionally not shown for Kharcha. The long-press Edit action opens the existing Kharcha edit form.
- Preserved existing Kharcha records and storage, income/expense amounts, totals, category totals, Edit/Delete handlers, search and category filtering, and other Diary sections. Only `web-source/index.html` was changed in feature PR #703; no native Android/APK source, build, signing, or release was changed. No MUAZZIN files were touched.
- Safety backup branch: `backup/pre-kharcha-favourite-actions-web601-2026-12-06`. Feature branch: `fix/kharcha-inline-and-longpress-favourite-web602-2026-12-06`. Feature PR [#703](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/703) merged as `79ff59cfd1996b50982551a572daaef96b08cfd5`.
- Web-only publisher workflow [#884](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47639902737) completed **SUCCESS**. It advanced the manifest to **Web Update 602**; `latest.json` advertises web SHA-256 `348ef939977636c6889ba700ca4e3d3823362388e73d38074f87cb1e53548b6c`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `2510a4a0cef11a8c7f12b1d7006469b3883cdd7c`). APK remains versionName **1.0.232**, versionCode **231**; no APK rebuild or new APK release.
- **Phone Test: PASS — user-confirmed 2026-12-06.** User applied Web Update 602 and explicitly confirmed the phone test passed. Confirmed checks: inline Edit + Favourite + Delete row, long-press Favourite menu, and the requested My Kharcha Favourite behavior. This PASS is user-reported; no additional unreported tests are implied.

---

# Android APK Release — My Diary 1.0.232 / versionCode 231 — Web Update 601 — Phone Test PASS — 2026-12-06

- **Release status: SUCCESS.** GitHub Actions workflow run [#47635306731](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47635306731) completed successfully. Project/source checks, signing-keystore and alias validation, signed Release build, APK signature verification, publication to Main, and artifact upload all passed.
- **APK:** [My-Diary.apk](https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk). Package remains `com.personal.diaryapp`; versionName **1.0.232**, versionCode **231**. Update is from 1.0.231 / versionCode 230. Install as an in-place update; do not uninstall the existing app.
- **Published APK SHA-256:** `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`, matching the value written by the successful release workflow into live `latest.json`.
- **Embedded web bundle:** exact published **Web Update 601**, SHA-256 `7629f2249fc71890f6e4aacbef50c2b0c4f9ddd9a05c3b203e898d628f602a26`. Includes the complete cumulative published Diary web bundle through Web 601, including Web Updates 570–601.
- **Source/mirror verification:** `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `bf5515ee274015e3decf50ff8e256dcdede09223`). APK feed reports versionCode 231, versionName 1.0.232, and webVersion 601.
- **Preservation:** package identity remains `com.personal.diaryapp`; the workflow validated the existing supplied signing keystore and alias and completed signed Release publication. Release notes retain existing Smart Reminder schedules, PINs, notes, photos, widgets, and saved data. No MUAZZIN project was touched.
- **Workflow correction:** PR #699 set the approved release target to 1.0.232 / 231 and Web 601; PR #700 corrected the stale Web 568 Memories layout build guard to the current Web 601 shared Memories/Documents/Kharcha layout. Both were merged before the successful run. The old workflow step display label still says 1.0.231/230, but the checked-in script sets and verifies 1.0.232/231; the successful release feed confirms 1.0.232/231.
- **Artifacts:** signed APK artifact `My-Diary-1.0.232-signed-APK` (2,061,485 bytes), debug APK artifact, original Android source backup, and translation audit were uploaded by the successful workflow.
- **Phone Test: PASS — user-confirmed on 2026-12-06.** User confirmed that **Check for Update** successfully delivered APK **1.0.232** from the installed APK **1.0.231**; APK 1.0.232 and its bundled **Web Update 601** passed the phone test. This confirms the in-app APK update route and the Web 601 bundle. No separate manual APK download was needed. Existing app was updated in place; no uninstall.

---

# My Diary — Private Locker Responsive One-Line Buttons — Web 601 — Phone Test Pending — 2026-12-06

- User reported the Private Locker row's rightmost button was clipped on a phone after Web 600. Root cause: the three buttons used `flex:0 0 auto`, preventing them from shrinking to fit the available card width.
- Updated only the Private Locker action row: reduced the gap, set each of the three buttons to `flex:1 1 0` with `min-width:0`, border-box sizing, responsive font sizing, and internal text wrapping. This keeps Favourite, Edit Karein, and Hataayein on one line while allowing each label to fit within its button instead of overflowing off-screen.
- Preserved all button event handlers and actions, encrypted entries/data, favourite state, sorting, search/filter, edit/save/delete flows, all other Diary sections, and native Android/APK. No APK build, signing, or release.
- Safety backup branch: `backup/pre-private-locker-responsive-actions-web600-2026-12-06`. Feature branch: `fix/private-locker-responsive-action-buttons-web601-2026-12-06`. PR [#697](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/697) merged to main as `93a65857e6bb3f54dab060fff5283ff58ee86c40`.
- Source and mirror are byte-identical (Git blob SHA `bf5515ee274015e3decf50ff8e256dcdede09223`). Web bundle SHA-256: `7629f2249fc71890f6e4aacbef50c2b0c4f9ddd9a05c3b203e898d628f602a26`.
- Web release manifest advanced to **Web Update 601**. APK remains 1.0.231 / versionCode 230.
- **Phone Test: PASS — user-confirmed on 2026-12-06.** User confirmed that Web Update 601 passed on the phone. The three Private Locker buttons remain on one line and fit within the available phone width. No source-code change, web-version increment, APK build, signing, or release was performed for this test confirmation.

---

# My Diary — Private Locker Edit, Favourite, Hatayein One Line — Web 600 — Phone Test Pending — 2026-12-06

- User requested the three Private Locker saved-entry buttons — ✏️ Edit Karein, ⭐ Favourite, and 🗑️ Hataayein — to appear on one line, matching Smart Reminder.
- Root cause: the Private Locker action-row used `flex-wrap:wrap`; each button could also shrink/wrap. Changed only that row to `flex-wrap:nowrap` and made the three buttons label-sized, non-wrapping flex items.
- Preserved all three existing button handlers and behavior, Private Locker encrypted database/data, favourite state and sorting, search/filter, edit/save/delete flows, all other Diary sections, and native Android/APK. No APK build, signing, or release.
- Safety backup branch: `backup/pre-private-locker-actions-one-row-web599-2026-12-06`. Feature branch: `fix/private-locker-edit-favourite-delete-one-row-web600-2026-12-06`. PR [#695](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/695) merged to main as `8d258fc8f0762e242e65770f2fb2d907d37593f0`.
- Only `web-source/index.html` and `diary-web/index.html` changed for the feature; each has the same Git blob SHA `80f381f1cee378ebc60427787773ba50bc259e37`, confirming byte-identical source and mirror. The web-only publisher workflow [#880](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47628230724) completed SUCCESS and refreshed the verified bundle SHA-256 to `3b59474f2ee0174bcc6524b2162046dc48f72c5a792249e12c95525b9c6dc9ca`.
- Web release manifest advanced to **Web Update 600**. APK remains 1.0.231 / versionCode 230; no native APK build or release.
- **Phone Test: PENDING.** User must apply Web Update 600 and confirm the three Private Locker buttons appear on one line and each still works.

---

# My Diary — Personal Calendar + Smart Reminder Long-Press Favourite — Web 599 — Phone Test PASS — 2026-12-06

- User requested that pressing/long-pressing an entry in both Personal Calendar and Smart Reminder show ⭐ Favourite instead of 📌 Pin/Unpin. Changed only the shared long-press action menu to toggle the existing `isFavourite` field and save it through `meFeaturePut`; existing inline Edit + Favourite + Hataye buttons remain untouched.
- Preserved long-press menu Delete, Copy, Edit, Select; existing `pinned` data and sorting; reminder/calendar scheduling; saved records; all other sections and features. No APK/native Android source, build, signing, or release was touched.
- Safety backup branch: `backup/pre-long-press-favourite-menu-web598-2026-12-06`. Feature branch: `fix/calendar-reminder-long-press-favourite-web599-2026-12-06`. PR [#693](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/693) merged to main as `6823b0a2959856e1d61d839947667ff49d967b96`.
- Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `8084110c7a0287b088668534d008a79475362efd`). The shared long-press menu contains Favourite and no Pin/Unpin action; Delete, Copy, Edit, Select and the existing inline Favourite button are present.
- Web-only manifest advanced to **Web Update 599** with SHA-256 `6a9bc7207ac20d6624d6cb783b3bf9aab8b4b23d1ce8eef452c571a52b3f7ec4`. APK remains 1.0.231 / versionCode 230; no APK build or native release.
- **Phone Test: PASS — user confirmed on 2026-12-06.** User installed Web Update 599 and confirmed the phone test passed for the Personal Calendar and Smart Reminder long-press Favourite change. The previous inline Favourite buttons were retained.

---

# My Diary — Personal Calendar + Smart Reminder: Edit, Favourite, Hataye One Line — Web 598 — Phone Test PASS — 2026-12-06

- User compared My Documents (where Edit, Favourite, and Hataye already fit on one row) and asked for the same one-row layout in Personal Calendar and Smart Reminder. Root cause in Web 597 was the Calendar/Reminder-only `flex-wrap:wrap` rule and shrinkable button flex settings.
- Changed only the Calendar/Reminder action-row CSS: `flex-wrap:nowrap`, text-sized `width:auto`, `flex:0 0 auto`, and no forced max-width. This keeps Edit, Favourite, and Hataye together on one line like My Documents. No JavaScript, event handlers, saved data, favourite sorting, Edit, Pin/Unpin, Delete, reminder scheduling, or other section CSS was changed.
- Safety backup branch: `backup/pre-calendar-reminder-nowrap-web597-2026-12-06`. Feature branch: `fix/calendar-reminder-all-actions-one-row-web598-2026-12-06`.
- Web-only change: `web-source/index.html` and `diary-web/index.html` receive the same CSS-only change. PR [#692](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/692) merged to main as `c1947f5f88c4ddbd3d53d680321668889e0b0d5d`. Web-only publisher completed successfully and published **Web Update 598**; manifest SHA-256: `744894ded93a4066d6b9ed4184c9f98001cde0c339f9229b7422ea09c25e3e11`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `0f62af36e7eebc55946fb9671caa79c2380215de`). APK/native source, build, signing, and release were not touched; APK remains 1.0.231 / versionCode 230.
- **Phone Test: PASS — user confirmed on 2026-12-06.** User confirmed Web 598 passed on the phone; the Personal Calendar and Smart Reminder Edit + Favourite + Hataye buttons appear on one line.

---

# My Diary — Personal Calendar + Smart Reminder Edit/Favourite Buttons — Web 597 — Phone Test Pending — 2026-12-06

- User requested the Calendar and Smart Reminder cards to match My Documents: remove the standalone Edit placement and show **✏️ Edit** and **⭐ Favourite** together in one action row. Button widths follow their labels and may wrap on narrow screens without clipping.
- Added persistent isFavourite toggling for Calendar and Smart Reminder. Favourite entries sort before non-favourites; existing Pin/Unpin ordering remains the secondary sort. Existing Edit handlers, Delete, long-press action menu, Pin/Unpin, reminder scheduling, and saved record fields are retained.
- Safety backup branch: backup/pre-calendar-reminder-favourite-buttons-web596-2026-12-06. Feature branch: fix/calendar-reminder-edit-favourite-row-web597-2026-12-06.
- Web-only change: web-source/index.html plus this register entry. No APK/native Android source, APK build, signing, or release change. APK remains My Diary 1.0.231 / versionCode 230.
- PR [#691](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/691) merged to main as `7f8b51f5fb9a0e9219b271cf2f2996dac1469dd1`. Web-only publisher workflow [#875](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47624586817) completed SUCCESS and published **Web Update 597**. Verified source/mirror Git blob SHA `3967f5491c98865d7bc01197b5aea2847842be94` (byte-identical); advertised web SHA-256 `0b656124bd93272f3434189442e8869f6456baa6ea10d51a58a8417c6f1fd972`.
- **Phone Test: PENDING.** User must confirm both sections show Edit + Favourite side by side; favourite toggles persist and move the entry to the top; Edit still opens the existing form; Pin/Unpin and Delete still work. Do not mark PASS until user confirms.

---

# My Diary — Remove Only Private Locker “Locker band hai.” Popup — Web 596 — Phone Test PASS — 2026-12-06

- User requested removal of only the Private Locker `Locker band hai.` popup. Removed only its single `privateLockerMessage('Locker band hai.',false);` call; no other Private Locker popup/message, button, lock behavior, saved data, or Diary feature was changed.
- Safety backup branch: `backup/pre-remove-private-locker-closed-message-web595-2026-12-06`. PR [#690](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/690) merged to main as `4955f666a13ae8c1912702ee38e2ac03f99e2b2d`.
- Only `web-source/index.html` and `diary-web/index.html` changed, each by exactly 1 deletion / 1 insertion; verified both files are byte-identical and the target message call no longer exists. Web source SHA-256: `4fbeecd0035a860558af608ecb26518ece2e08269a8cfebca28f8f927316079c`.
- Manifest advertises **Web Update 596**. APK remains My Diary 1.0.231 / versionCode 230 and was not changed or rebuilt.
- **Phone Test: PASS — user confirmed on 2026-12-06.** Web 596 update installed/tested; the requested `Locker band hai.` message is gone. Other Private Locker popups and behavior passed the user's phone test.

---

# My Diary — Remove Me Menu Writing Size Control, Keep Note Formatting — Web 595 — Phone Test PASS — 2026-12-06

- User authorized removal of only the **Me → Likhai ka size** button and slider. Removed that Me-menu control and its slider event handlers from `web-source/index.html`; set the shared note-list font-size getter to a fixed **14 px** default so old saved Me-slider values cannot keep enlarging/shrinking the notes.
- Preserved the shared `applyDiaryFont()` function and its other callers. Preserved the independent note-editor formatting controls created by `makeDiaryTextFormatControls()` for the title and note body (the size/font/style controls beside the note editor). No note content, saved data, PIN, photos, calculations, or other Diary features were intentionally changed.
- Source and mirror were updated with identical content. Verified source/mirror Git blob SHA: `59801ffb4bb29b1a56b585bfbc39087b00f35954`; UTF-8 SHA-256: `10ea92e3fc2e5496614db014ffa42484be19b21df7058a20c79d9123e2a4dfbe`.
- Safety backup branch: `backup/pre-remove-me-font-size-control-web594-2026-12-06`. Feature branch: `fix/remove-me-font-size-control-keep-note-format-web595-2026-12-06`.
- APK remains My Diary 1.0.231 / versionCode 230; APK SHA-256 remains `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK/native source/build/signing/release changes.
- **Phone Test: PASS — user-confirmed on 2026-12-06.** User confirmed Web 595 passed on the phone.

---

# My Kharcha — PDF Entry Ticks Hidden Until Report Is Tapped — Web 594 Published — Phone Test PASS — 2026-12-05

- User reported that the per-entry PDF tick controls were always visible. Corrected the flow so the ticks are hidden by default and appear only after the user taps **Report** in My Kharcha. The user then ticks the required entries and taps **PDF banayein** to generate a report containing only the selected entries. Reopening My Kharcha resets selection mode and hides the ticks again.
- Safety backup branch: `backup/my-kharcha-pdf-ticks-hidden-until-report-2026-12-05`. Feature branch: `fix/my-kharcha-show-ticks-after-report-click-2026-12-05`. PR [#688](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/688) merged to main as `251fee0f25df45e2531e1525e0ad3029ea6adba8`.
- Only `web-source/index.html` changed (5 additions, 4 deletions in the final PR diff). The existing Entry Save Popup (confirmation + Copy + ×), saved records/schema, calculations, other Diary sections, native Android source, APK, signing, and APK build were not changed.
- Web-only publisher workflow [#871](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47538603504) completed **SUCCESS**. Published **Web Update 594** with SHA-256 `b2662d1a8af72567a865bcd88dd9cc849d55fd240ae6e719c3bf499065882fa3`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `965efa6277f875193840e88b0e61cdfb09f99934`).
- **APK unchanged:** My Diary 1.0.231 / versionCode 230; APK SHA-256 remains `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK build or native release was run.
- **Phone Test: PASS — user confirmed on 2026-12-05.** Web 594 passed the phone test. The PDF selection flow and the existing Entry Save Popup Copy and × were confirmed working.

---

# My Kharcha — Inline PDF Entry Ticks, No Selection Popup — Web 593 Published — Phone Test PASS — 2026-12-05

- User confirmed the Entry Save Popup is now correct, but reported the PDF entry-selection chooser was appearing as a popup over the Welcome screen. User explicitly wants no separate PDF selection popup; only a tick/checkbox directly on each saved My Kharcha entry.
- Rechecked current Web 592 source and identified the cause: `exportMeFeatureReport('kharcha')` created `#diaryKharchaReportSelect` and appended it to `document.body`, making it a full-screen overlay over the Welcome screen. The report preview itself is separately appended inside the opened My Kharcha content.
- Safety backup branch: `backup/my-kharcha-inline-pdf-select-before-fix-2026-12-05`. Feature branch: `fix/my-kharcha-inline-pdf-checkbox-no-chooser-2026-12-05`. PR [#687](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/687) merged to main as `932a2737ea09d05505a50362caa2d17b8826724a`.
- Only `web-source/index.html` changed (15 additions, 20 deletions). Removed the separate selection popup and its `document.body.appendChild(shade)` behavior. Added a checkbox inside each My Kharcha entry. PDF Report now uses only checked entry IDs; if none are checked, it asks the user to tick an entry. The report preview remains inside My Kharcha for the actual Save PDF action. Ticks are retained through search/filter rerenders and reset when My Kharcha is freshly opened.
- The already-correct Entry Save Popup (confirmation + Copy + ×) was not changed. No other Diary sections, saved data/schema, calculations, native Android source, APK, signing, or APK build were changed.
- Web-only publisher workflow [#870](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47537576419) completed **SUCCESS**. Published **Web Update 593**, SHA-256 `41925d6be51e9970080c6e9599360ae96fd713c889732aedd941ebbf6b2966d5`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `00ba4fef613ddca1ff5ddc59e036110ca0406df1`).
- **APK unchanged:** My Diary 1.0.231 / versionCode 230; APK SHA-256 remains `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK build or native release was run.
- **Phone Test: PASS — user confirmed on 2026-12-05.** User confirmed the Web 593 phone test passed: inline entry ticks and PDF selection work without a separate Welcome Screen chooser; the Entry Save Popup Copy and × remain correct.

---

# My Kharcha — Force Re-apply Web 591 as Web 592 — Published — Phone Test Pending — 2026-12-05

- User reported that Check for Update said the Diary was already updated, but the latest visible work was not appearing on the phone. Rechecked the live updater behavior: when the installed HTML SHA-256 equals the manifest SHA-256, APK 1.0.231 intentionally skips downloading and only clears WebView cache/reloads. Web 591 was advertised with SHA-256 `3355c6ce2f037994a5583e92eb266948444746eab134b9571ec3a3eb58ef58e0`.
- To force a fresh verified download without changing any visible feature or native code, created safety branch `backup/pre-force-web592-reapply-2026-12-05` and feature branch `fix/force-web592-reapply-web591-bundle`. Added only one trailing harmless HTML comment to `web-source/index.html`; the existing Web 591 HTML/JavaScript/features/data logic are otherwise unchanged.
- PR [#686](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/686) merged to main as `dbc3dbf99f502ff0f76812ad37a1ebd21a479ef7`. The PR diff changed only `web-source/index.html`, adding the marker comment (no deletions).
- Web-only publisher workflow [#869](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47536988786) completed **SUCCESS**. Published **Web Update 592** with SHA-256 `4e47bccae6c5ccf9dc5779b6c293dfb702a8739fea65713d19c6229143ef3a4d`. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `8598f0c27e40e287f111f07da725f87230258ec2`).
- **APK unchanged:** My Diary 1.0.231 / versionCode 230; feed APK SHA-256 remains `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK build, native source edit, signing, or release was run.
- **Phone Test: PENDING.** On the phone, use Me → Check for Update. Because Web 592 has a different SHA-256 from Web 591, the existing updater should download and verify the bundle instead of taking the equal-hash refresh-only path. Then test the two saved My Kharcha entries separately in Save PDF and verify the save popup Copy and × controls. Do not mark PASS until the user confirms.

---

# My Kharcha — Individual Entry PDF Selection + Save Popup — Web 591 Published — Phone Test Pending — 2026-12-05

- User requested two changes limited to **My Kharcha**: Save PDF should list saved entries and generate a report only for the selected entry; after saving an entry, show a popup with the save confirmation text, Copy, and × (stays open until × is tapped).
- Inspected live Master Register, latest.json, and Web 590 source. The previous report used all records; the save confirmation appeared only as inline status text.
- Safety backup branch: `backup/my-kharcha-entry-pdf-popup-before-web591-2026-12-05`. Feature branch: `fix/my-kharcha-individual-pdf-save-popup-web591`.
- Implemented only in `web-source/index.html`: per-entry selection and single-record report; persistent My Kharcha saved popup with Copy and ×. Other Diary sections retain their prior behavior. One HTML-only publish marker was added to trigger the web publisher. JavaScript syntax passed; no saved data/schema, calculations, APK/native files, or unrelated modules changed.
- PR [#685](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/685) merged as `83dfba5194dc7d4aed53c9ecde82035edb762ae5`. Web-only workflow [#868](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47535663475) completed **SUCCESS** and published **Web Update 591**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `ece3938f2cc48790da97c26b1a849909b45faa54`). Live `latest.json` web SHA-256: `3355c6ce2f037994a5583e92eb266948444746eab134b9571ec3a3eb58ef58e0`.
- **APK unchanged:** My Diary 1.0.231 / versionCode 230; feed APK SHA-256 remains `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK build or native release was run.
- **Phone Test: PENDING.** User should apply Web Update 591 and verify both separate-entry PDF selection and saved popup Copy/× behavior. Do not mark PASS until user confirms.

---

- User requested two changes limited to **💰 My Kharcha**: (1) Save PDF must first show a list of separately saved entries and generate the report for only the selected entry, not combine all entries; (2) after saving an entry, show a popup with the save confirmation text, a Copy option, and an × button that closes it only when tapped.
- Inspected live Master Register, latest.json, and Web 590 web-source/index.html. Confirmed the previous PDF report used all records from meFeatureAll(kind) and the Save PDF button immediately called window.print(). The My Kharcha save confirmation was inline status text; other modules used a separate toast.
- Created safety backup branch: backup/my-kharcha-entry-pdf-popup-before-web591-2026-12-05. Feature branch: fix/my-kharcha-individual-pdf-save-popup-web591.
- Implemented in only web-source/index.html: Save PDF now opens a selectable list showing each saved entry's date/category/income/expense; choosing one sends only that record into the existing report builder, so its totals and table are for that entry alone. My Kharcha save success now opens a persistent modal with the confirmation text, Copy, and × close. Other modules retain their existing save toast/status behavior.
- PR [#685](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/685) merged to main as 83dfba5194dc7d4aed53c9ecde82035edb762ae5. PR diff: one file only, 40 insertions / 2 deletions. Both executable inline JavaScript blocks passed V8 syntax parsing. No storage schema, saved data, calculations, APK/native code, or unrelated sections changed.
- **Publishing is still pending:** no web-only publishing workflow run was available from the connected GitHub actions, and no Web Update number has been assigned. Do not tell the user to test or claim this is live until diary-web/index.html, live latest.json, and release SHA are verified after the web-only publisher succeeds.
- **Phone Test: PENDING.** After publishing, user must test: two saved Kharcha entries appear separately in the Save PDF selection; selecting either one generates only that entry's report; save confirmation popup stays open until ×; Copy works. No APK build or release.

---

# My Kharcha — Force Re-apply Verified Rollback — Web 590 Published — Phone Test PASS — 2026-12-05

- User reported that Web Update 589 appeared in the update report but the actual app update was not visibly applying. User explicitly instructed: do not make an APK. Investigated the live updater and confirmed it skips downloading when the installed HTML SHA-256 already equals the manifest hash; that path only refreshes the WebView.
- To force a real web-bundle download without changing any visible feature or report behavior, PR [#684](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/684) appended exactly one harmless HTML comment to the already-verified rollback HTML. The report heading remains restored to `Aamdani`; all calculations, amounts, dates, 3D layout, controls, saved records, and other modules are unchanged.
- Safety backup branch: `backup/pre-force-web590-reapply-2026-12-05`. Feature branch: `fix/force-web590-reapply-rollback-bundle`. PR #684 merged to Main as `4ed46c2f7b80e969e53ef94d5cd589332f3cebb7`.
- Web-only publisher workflow [#866](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47521952592) completed **SUCCESS**. Published **Web Update 590**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `ae4af8316f4613d940288aa459fa2bb3f654f0ab`). Live `latest.json` web SHA-256: `29fdd76c7b67d5aefe2f38450efaf16e1a1dcd4c61d44240f39fcf5f2e9b4ddd`.
- **APK untouched:** My Diary 1.0.231 / versionCode 230 remains unchanged. No Android project ZIP, Kotlin/native source, APK, signing, build, or release was touched. Only the web-only publisher workflow ran.
- **Phone Test: PASS — user confirmed on 2026-12-05.** The user confirmed the Web 590 phone test passed after the web-only rollback re-application. No APK build or native change was made.

---

# My Kharcha — Rollback Web 588 — Web 589 Published — Phone Test Pending — 2026-12-05

- User requested rollback of Web Update 588. PR [#683](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/683) restored the previous My Kharcha report row heading `Aamdani`, reversing the only code change from Web 588. The report calculations, values, totals, dates, 3D layout, controls, saved records, and all other modules remain unchanged.
- Safety backup branch: `backup/before-rollback-web588-2026-12-05`. Rollback branch: `revert/kharcha-row-label-web588-2026-12-05`. Merged to Main as `13afe59c0c1288ac761048e29bc3dada00304427`.
- Web-only publisher workflow [#865](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47519268414) completed **SUCCESS**. The rollback is published as **Web Update 589**. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `5de58a55597b3f1c6a7c58521357b538c01fead8`). Advertised web SHA-256 restored to the Web 587 value: `3fd8ca949c402070d9dadbc2d88504c11abd8cbf908ca5d50df76e5d68842938`.
- `latest.json` now advertises **Web Update 589**. Web 588 remains in repository history for audit purposes, but its code is no longer the current published version; published rollback restores the prior 587 content.
- APK remains **My Diary 1.0.231 / versionCode 230**, APK SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK/native code, build, signing, or release was touched.
- **Phone Test: PENDING.** Apply Web Update 589 through Me → Check for Update. Confirm the old report row heading and the unchanged report totals, dates, 3D preview, × close, Copy, and Save PDF. Do not mark PASS until the user explicitly confirms.

---

# My Kharcha — Report Row Label Only — Web 588 — Phone Test Pending — 2026-12-05

- User clarified that the complete My Kharcha report, calculations, amounts, category totals, 3D preview, dates, print layout, Copy/Save controls, and saved records are already correct. The only requested change was to remove the word `Aamdani` from the report table row heading.
- Changed exactly one text occurrence in `web-source/index.html`: the report table header `<th>Aamdani</th>` is now `<th>Raqam</th>`. No row values, calculations, totals, record schema, stored data, or other UI/features were changed.
- Safety backup branch: `backup/kharcha-row-label-before-web588-2026-12-05`. Feature branch: `fix/kharcha-report-row-label-web588`. PR [#682](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/682) merged to Main as `39f3c07aa2cc7aae1922a165ad07e89ca710bd35`.
- Diff verification: PR changed only `web-source/index.html`, exactly 1 insertion / 1 deletion. Compared with the pre-change source, the only difference is the single report-header text replacement.
- Web-only publisher workflow [#864](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47519000137) completed **SUCCESS**. Published **Web Update 588**. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `c9328b886930290862480b1bd20f601b9fcaa16d`). Advertised web SHA-256: `2e0f33131f5efbca435d671d3b6946bf98344433692c32e7a5c193ad05d26830`.
- APK remains **My Diary 1.0.231 / versionCode 230**, APK SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK/native code, build, signing, or release was touched.
- **Phone Test: PENDING.** Apply Web Update 588 through Me → Check for Update. Confirm only the report row heading now says `Raqam`, and that ₹20,000, ₹1,000 Kharcha, ₹19,000 Baqi, all report totals, dates, 3D preview, × close, Copy, and Save PDF remain correct. Do not mark PASS until the user explicitly confirms.

---

# My Kharcha — Keep 3D Report, Correct Placement + Date — Web 587 — Phone Test Pending — 2026-12-05

- User clarified that the existing **3D report style is already correct** and must remain unchanged. The report must open inside **💰 My Kharcha**, not on the Welcome Screen. Only the requested report placement/date/print-layout correction was made.
- Minimal diff in PR [#681](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/681): exactly one file, `web-source/index.html`, 3 insertions / 3 deletions. It moves the existing report overlay from `document.body` into `meFeatureContent`, fixes the ISO date regex used by the report formatter so dates render DD/MM/YYYY, and updates print visibility rules for the nested report. Existing 3D styles, × close, Copy Report, report data, and saved records were not redesigned or migrated.
- Safety backup branch: `backup/kharcha-report-before-web587-2026-12-05`. Feature branch: `fix/kharcha-report-location-date-web587`. PR #681 merged to Main as `06b9029000103e1f278c388df0da264e75b74ac1`.
- Web-only publisher workflow [#862](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47515101062) completed **SUCCESS**. Published **Web Update 587**. Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `5de58a55597b3f1c6a7c58521357b538c01fead8`). Advertised web SHA-256: `3fd8ca949c402070d9dadbc2d88504c11abd8cbf908ca5d50df76e5d68842938`.
- APK remains **My Diary 1.0.231 / versionCode 230**, APK SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK/native code, build, signing, or release was touched.
- **PDF Save limitation:** the existing Save PDF button still calls `window.print()`; the print stylesheet was corrected, but a web-only page cannot guarantee that Android WebView exposes a working PDF-save/print handler. No fake PDF download or APK bridge was added. Mobile Save PDF remains unverified and needs a phone test; if the Android host does not expose print/save, a genuine fix would require a supported native bridge, which the user has explicitly forbidden us to change.
- **Phone Test: PENDING.** Do not mark PASS until the user confirms the report opens in My Kharcha, 3D style remains unchanged, × and Copy work, dates display DD/MM/YYYY, and Save PDF works on the phone.

---

# My Kharcha — 3D Report Preview, Copy, Mobile PDF Save + DD/MM Date — Web 586 — Phone Test Pending — 2026-12-05

- User requested a more visual (3D-style) My Kharcha PDF report, a close × control, a Copy option, a mobile-friendly PDF save path, and dates displayed as DD/MM/YYYY (example: 5/12/2026 rather than 12/5/2026).
- Inspected the live Web 585 source and confirmed the old report opened a separate popup with window.print(). This could be blocked or unsupported in the mobile/PWA context. Replaced only the My Kharcha report function with an in-app raised 3D-style preview, close control, Copy Report action, and Save PDF action using the current page's print-to-PDF flow (choose "Save as PDF" in the Android/browser print menu).
- Set only the My Kharcha date input language to en-GB and formatted report dates as DD/MM/YYYY. Existing saved dates remain in their original ISO format; no record data migration or storage changes.
- Safety backup branch: `backup/kharcha-pdf-report-before-web586-2026-12-05`. Feature branch: `fix/kharcha-pdf-preview-mobile-date-web586`. PR [#680](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/680) merged to Main as `540f4a8211da69420f5b35c5febe11f6c0845ce8`.
- Diff review: only `web-source/index.html` changed in the PR (50 insertions / 5 deletions); comparison confirmed the only source changes are the My Kharcha report function and the My Kharcha date input locale. Both inline JavaScript blocks and the report function passed syntax parsing.
- Published **Web Update 586** by syncing `diary-web/index.html` to the source and updating `latest.json`. Source and mirror are byte-identical (Git blob SHA `9f4afb914835b64561dbcbefaa0f7c0018ac8696`). Live `latest.json` web SHA-256: `02ab8c0579212908c92c35f5f8a780bf3c18f407bc808b779b56b0f1bb2757a4`.
- APK remains **My Diary 1.0.231 / versionCode 230**, unchanged. No APK build, signing, or release.
- **Phone Test: PENDING.** Apply Web Update 586 through Me → Check for Update. Test report preview, × close, Copy, Save PDF on mobile (choose "Save as PDF" in the print menu), and confirm the date appears DD/MM/YYYY. Do not mark PASS until the user explicitly confirms.

---

# My Kharcha — Search Bar + Stable Entry Filtering — Web 585 — Phone Test PASS — 2026-12-05

- User requested a search bar in **💰 My Kharcha**, matching the search experience in My Memories and My Documents. Before editing, inspected the Master Register, live `latest.json`, current Web 584 source, and source/mirror baseline.
- Confirmed current Web 584 already created the search input inside My Kharcha tools, but the tools panel was below the entry form and the input handler rebuilt the full list on every keystroke. The requested fix makes the search panel visible at the top and uses stable in-place filtering instead.
- Added the My Kharcha search heading/input with the same 52px field styling as My Memories/My Documents. While searching, matching results appear above the form; clearing search restores the normal list position. Search matches all typed words across entry title/category/details/date/time/file/type/amount fields.
- Existing entry cards are filtered in place after their initial render; they are not rebuilt per typed character. Existing totals/category totals, category filter, report, record structure, IndexedDB storage, edit/delete actions, and saved Kharcha records are retained.
- Safety backup branch: `backup/my-kharcha-search-before-web585-2026-12-05`. Feature branch: `fix/my-kharcha-search-stable-cards-web585`. PR [#679](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/679) merged to Main as `8869d3c641c77310a2aa8a8a6fe9440b8c9f2528`.
- Diff review: exactly one file changed, `web-source/index.html`, with 9 insertions / 9 deletions. Both executable inline JavaScript blocks passed syntax parsing. No other Diary module or native APK code changed.
- Web-only publisher workflow [#859](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47506638033) completed **SUCCESS**. Published **Web Update 585**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `88f2ee0bbdad84001eb6c3f97d15b91b1a907e0f`). Live `latest.json` web SHA-256: `38776b2db93abe8b762ca098dcb1ef25f7ae27aafd1880cde88aa32b286a7910`.
- APK remains **My Diary 1.0.231 / versionCode 230**, SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. Web-only update; no APK build, signing, or release.
- **Phone Test: PASS — user explicitly confirmed on 2026-12-05.** Web Update 585 is phone-tested and passed. No APK changes were made.

---

# Personal Calendar + Smart Reminder — Search Entry No-Jump Fix — Web 584 — Phone Test PASS — 2026-12-05

- User authorized correcting only the entry movement while searching in **📅 Personal Calendar** and **⏰ Smart Reminder**, using the stable-card approach already working in My Documents and My Memories. Work started from the verified Web 583 / Web 581 HTML baseline; no rejected Web 582 behavior was reused.
- Root cause: Calendar/Reminder input previously called `renderMeFeatureList(kind)` for every character, rebuilding cards. The existing renderer also relocated the list repeatedly. My Documents/My Memories instead retain the rendered cards and filter them in place.
- Minimal fix: Calendar and Reminder cards now receive precomputed searchable text during their normal initial render. Typing/clearing filters the existing card nodes in place; the list is repositioned only when the query changes between empty and non-empty, not on each character. Existing Calendar/Reminder substring matching, pinned/date/created sorting, result placement, form, and card actions are retained.
- Only `web-source/index.html` changed in feature PR [#678](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/678), merged to Main as `767d7a60abe9c6d6a03a8450ca9db02b5cb9017e`. Feature branch: `fix/calendar-reminder-search-stable-cards-web584`. Verified pre-edit safety backup branch: `backup/calendar-reminder-no-jump-before-web584-2026-12-05`.
- Diff review: exactly one file changed, 8 insertions / 6 deletions. Both executable inline JavaScript blocks passed V8 syntax parsing. No record schema, IndexedDB/storage path, saved data, edit/delete handlers, alarm scheduling, ringtone, other Diary sections, or native APK code changed.
- Web-only publisher workflow [#858](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47505545875) completed **SUCCESS**. It published **Web Update 584**; `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `baa30eddd5dee32ee53613a124ed3b6ab2fee365`). Live `latest.json` web SHA-256: `e98b4f4ff4668e3b5831af66aa4daa12b4fca2821a2e7683ba5867c52d19d327`.
- APK remains **My Diary 1.0.231 / versionCode 230**, SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. Web-only update; no APK build, signing, or release.
- **Phone Test: PASS — user explicitly confirmed on 2026-12-05** after applying/testing Web Update 584. Calendar and Smart Reminder search no-jump fix confirmed by the user. This is the user's phone-test confirmation; no claim of independently observing the device.

---

# Personal Calendar + Smart Reminder — Roll Back Web 582 to Verified Web 581 Baseline — Web 583 — Phone Test PASS — User Confirmed 2026-12-05

- User approved rolling back the Web 582 search-entry movement because it was not acceptable. The active web bundle now restores the exact verified Web 581 baseline; this is a rollback release, not deletion of GitHub history.
- Restored only `web-source/index.html` from the safety branch `backup/pre-calendar-reminder-search-jump-web581-2026-12-05`. Verified Git blob SHA: `9a7751d9d08725792136bbe2883a4fdd3c121979`, identical to the Web 581 source/mirror blob. The Web 582 change was 10 insertions / 10 deletions in this one file; no other feature file was changed in the rollback PR.
- Before rollback, created and verified current-state backup branch `backup/pre-rollback-web582-2026-12-05` at commit `6d9ed6bddbc29eb164550c3cd16eb9e666a32a48`.
- Rollback PR [#677](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/677) merged to Main as `1c5b65f60117c8833a5d8c343c7899a15a04b853`.
- Web-only publisher workflow [#856](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47492901795) completed **SUCCESS**. It synchronized `diary-web/index.html` with `web-source/index.html` and advanced the feed to **Web Update 583** so clients do not receive a lower web version. Both HTML files are byte-identical (Git blob SHA `9a7751d9d08725792136bbe2883a4fdd3c121979`). Live feed SHA-256: `1334a7caf689e9179811098f6f2418697076ecc34ab23d2c93fd36e162bd0718`.
- APK remains **My Diary 1.0.231 / versionCode 230**, SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK build, signing, release, or native code change. No saved data or user records were touched.
- The Web 582 commit and its PR/register history remain in GitHub; only its change is reverted from the active web HTML.
- **Phone Test: PASS — user explicitly confirmed on 2026-12-05.** The user applied Web Update 583 through Check for Update and confirmed the phone test passed for Personal Calendar and Smart Reminder search.

---

# PERMANENT SAFETY RULE — CHECK FOR REGRESSIONS BEFORE AND AFTER EVERY CHANGE

- This rule applies to **every new feature, correction, improvement, refactor, and update** in My Diary.
- **Before editing:** inspect the exact existing code and trace the affected feature's dependencies, shared functions, UI elements, storage/data paths, native bridges, and related workflows. Identify what already works and record the expected behaviour that must remain unchanged.
- **Before making the change:** create and verify a recoverable backup of the current working baseline. Make only the smallest change required for the user's request.
- **Regression check is mandatory:** explicitly compare the before/after behaviour and inspect whether the new code or change has damaged, hidden, disabled, overwritten, or altered any previously working feature, button, setting, layout, notification, ringtone, saved data, PIN/lock, image, backup/restore flow, or other unrelated function. Check shared code paths and interactions—not just the newly requested feature.
- **After editing:** run targeted checks for the requested change **and regression checks for the existing features that could be affected**. Verify source/mirror consistency, version/feed metadata, and build/release artifacts where applicable. Do not claim a check passed unless it was actually performed and its result was verified.
- **If any old feature fails, changes unexpectedly, or cannot be checked reliably:** do not publish or release. Stop, investigate, and restore/fix from the verified backup before proceeding. Report clearly what was checked, what passed, and anything still pending.
- A new feature is **not complete** merely because the new part works; it is complete only when the requested change works and the relevant old functionality is verified to remain intact. Phone Test remains pending until the user explicitly confirms it.
- This permanent rule does not authorize unrelated edits. Preserve all existing work and user data; never make assumptions about acceptable breakage.


# Personal Calendar + Smart Reminder — Search Entry No-Jump Fix — Web 582 — Phone Test Pending — 2026-12-05

- User requested only the search-time entry movement be corrected in **📅 Personal Calendar** and **⏰ Smart Reminder**. No unrelated changes were authorized.
- Root cause in Web 581: every search keystroke called `renderMeFeatureList(kind)`, rebuilding the cards; the same render path also moved the list depending on whether the query was empty. Both caused visible movement.
- Minimal web-only correction: the existing list is placed once directly after the search field; all records are rendered once in their original order, then existing cards are filtered in place as the query changes. No card reordering or per-keystroke rebuild. Clearing search shows all cards again.
- Search retains the prior full-substring matching fields (title, category, details, date, time, file name, type and amounts). Existing pinned/date/created sorting is unchanged. Bulk-edit mode still moves the list into its established bulk area and returns it below the search field when closed.
- No record schema, IndexedDB/storage path, saved data, entry form, edit/delete handlers, calendar alarm logic, reminder scheduling, ringtone, UI styling, other Diary modules, or native APK code changed.
- Safety backup branch: `backup/pre-calendar-reminder-search-jump-web581-2026-12-05`. Feature branch: `fix/calendar-reminder-search-no-jump-web582`. Feature PR [#675](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/675) merged to Main as `34063d31f1e81c1ee84169cc6b65cd6073ec7fce`.
- Static checks: JavaScript syntax parsing passed for both executable inline script blocks; the only changed feature file in PR #675 was `web-source/index.html` (10 insertions, 10 deletions). Existing Calendar/Reminder pinned/date/created sort, `mfScheduleSavedReminder`, `calendarScheduleAlarms`, and IndexedDB read helpers were verified unchanged.
- Web-only publisher workflow [#854](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47492111731) completed **SUCCESS**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `bed3ae9e6d90abd9edd0e67205ea735026c8dc1b`). Live `latest.json` advertises **Web Update 582**, Web SHA-256 `7631d9e76f984978be236bccdd4762b421c2ec1e0328e8e684aa5ab5fa5727b8`.
- APK remains **My Diary 1.0.231 / versionCode 230**, SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. No APK build, signing, or release.
- **Phone Test: PENDING.** User must update through Me → Check for Update and test both Calendar and Smart Reminder: search an existing entry, type more characters, clear the query, and confirm the search field/list stay in place, matching entries appear without jumping, original order returns after clearing, and existing edit/delete and reminder actions still work. Do not mark PASS until the user explicitly confirms.

---

# Private Locker — Match My Documents Edit Cancel × — Web 581 — Phone Test Pending — 2026-12-05

- User requested removal of the old `✖ Edit Radd Karein` button and replacement with the same compact `×` control used by **📁 My Documents**, including matching design, 36×36 px size, placement beside the save button, and cancel behavior.
- Implemented only in the Private Locker entry form: the old text button is gone; the My Documents-style `×` is shown only while editing. Tapping it resets unsaved form values, exits edit mode, and restores `💾 Mehfooz Save Karein`. It does not call the encrypted entry write path, so the previously saved entry remains unchanged. The control is hidden again after save or deletion of the edited entry.
- Preserved the existing Private Locker PIN, encryption/decryption, record structure, storage path, saved entries, and other sections. Static diff review shows the change is confined to the Private Locker form/cancel visibility and its edit/reset handlers.
- Safety backup branch: `backup/pre-private-locker-cancel-x-web580-2026-12-05`. Feature branch: `fix/private-locker-edit-cancel-x-web581`. Feature PR [#673](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/673) merged to Main; release marker PR [#674](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/674) merged to Main.
- Source and mirror: `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `9a7751d9d08725792136bbe2883a4fdd3c121979`). Old label absent; new `×` style and show/hide/reset behavior verified in source. Web-only publisher workflow [#852](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47489811759) completed **SUCCESS**.
- `latest.json` advertises **Web Update 581**, web SHA-256 `1334a7caf689e9179811098f6f2418697076ecc34ab23d2c93fd36e162bd0718`. APK remains **1.0.231 / versionCode 230**, SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`; no APK build, signing, or release.
- **Phone Test: PASS — user-confirmed 2026-12-05.** User confirmed the Private Locker edit-cancel `×` phone test passed.

---
---

# Personal Calendar + Smart Reminder — Restore Entries Directly Below Search Bar — Web 578 — Phone Test Pending — 2026-12-04

- Root cause: Web 577 removed the old conditional list relocation but did not replace it with a fixed placement below the search panel. As a result, Calendar and Reminder entries remained after the form instead of directly below the search bar.
- Minimal correction: place the existing results list immediately after the search panel inside the Calendar/Reminder form, and keep it there whether the search query is empty or non-empty. The status message remains outside the form/list.
- Web 577's in-place filtering remains intact: typing and clearing search toggle existing cards without rebuilding or moving the list. Search metadata, multi-word matching, existing sort order, entry actions, edit/delete, reminder scheduling, and saved records are unchanged.
- Only `web-source/index.html` and `diary-web/index.html` changed. Each file has exactly one insertion and one deletion; source and mirror are byte-identical (Git blob SHA `d5fb88bf05f5bba11aac407f446324708f8776e3`).
- Safety backup branch: `backup/pre-calendar-reminder-search-results-below-search-web577-2026-12-04`. Feature branch: `fix/calendar-reminder-results-below-search-web578`.
- PR [#670](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/670) merged to Main as `4f2a3285aee01da1613975894ab03a832cf70eed`.
- `latest.json` now advertises **Web Update 578**, SHA-256 `d6a8f89fa55d9a4d3d297d50f98d6110d7f7f10eace8dc4bd843e1445106d111`. This is web-only; APK remains **My Diary 1.0.231 / versionCode 230**, unchanged. No APK build, signing, or release.
- **Phone Test: PENDING.** User must update through Me → Check for Update and confirm in both Calendar and Smart Reminder that saved entries are directly below the search bar before typing, remain there while searching, and stay there after clearing the search. Do not mark PASS until the user confirms.

---

# Personal Calendar + Smart Reminder — Matching Search Results at Top — Web 579 — Phone Test Pending — 2026-12-04

- Correct intended behaviour: when search is empty, all entries remain in their normal/original order. When a query is entered, matching entries move to the top of the existing list, with title matches ranked before matches found only in other fields. Clearing the query restores the original order.
- Search input/form remains fixed. The existing cards are filtered and reordered in place after the list is ready; no repeated list rebuild while typing.
- Only `web-source/index.html` and `diary-web/index.html` changed. Source and mirror are byte-identical, Git blob SHA `d4523ef8b43900be57dd6f86140a2b3928f47548`. Diff: 14 insertions and 1 deletion per file.
- Backup branch: `backup/pre-calendar-reminder-search-result-top-web578-2026-12-04`. Feature branch: `fix/calendar-reminder-search-match-to-top-web579`.
- PR [#671](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/671) merged to Main as `cd929464fa4b36d1a618ec0c2523e24c4d36b26f`.
- `latest.json` advertises **Web Update 579**, SHA-256 `3484e029a6695ad4a1bc77560d5053c6e5bb4378dcb8c3f05df918a27fd3abdb`. Web-only; APK remains **1.0.231 / versionCode 230**, unchanged.
- **Phone Test: PENDING.** User must update via Me → Check for Update and confirm Calendar and Smart Reminder both put the searched matching entry at the top, keep the search bar steady, and restore original order when search is cleared. Do not mark PASS until user confirms.

---

# My Diary Backup Button — Restore Visible Backup / Restore Status — Web 574 — Phone Test PASS — 2026-12-04

- Root cause: Web 571 changed `privateLockerSetStatus()` so it intentionally suppresses neutral/success messages. The Backup and Backup Restore flows were still routing their progress/success messages through that helper. Because the shared status element is visually hidden and observed by the Diary status-popup component, clearing it without writing a new message made the Backup button appear to do nothing.
- Minimal fix: in the local `show(message)` functions inside only `exportNotes()` and `importNotes()`, write the message directly to `diaryMyNotesStatus.textContent`. The existing status-popup observer then displays progress, completion, and error messages again. The Private Locker helper and its popup behavior remain unchanged.
- Only `web-source/index.html` and its identical mirror `diary-web/index.html` are changed. Backup JSON format, included data groups (notes, Documents, Memories, Calendar, Smart Reminder, My Kharcha, Private Locker), IndexedDB reads, image preparation, native `DiaryAppActions.saveBackup` bridge, restore logic, PIN, encryption, saved entries, and photos are unchanged.
- Safety backup branch: `backup/backup-button-status-before-web574-2026-12-04`. Feature branch: `fix/backup-button-status-visible-web574-2026-12-04`.
- Static checks: exactly two local status helpers changed (export + import); export button and click listener remain; native save bridge and browser download fallback remain; backup payload and all data groups remain; source and mirror are synchronized. No APK build, signing, or release; APK remains 1.0.231 / versionCode 230.
- Web-only publisher workflow [#835](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47355770885) completed **SUCCESS**. `latest.json` now advertises **Web Update 574**, SHA-256 `342401ee93c4fb6dab34e2159c4b6b828c916b2112e1e11b428ee79783de646d`.
- `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `90eaa43f07805656aad984faf52d64abcf9c8fd7`). The publisher updated the mirror and incremented Web Update 573 → 574.
- APK remains **My Diary 1.0.231 / versionCode 230**, SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`; no APK build, signing, or release.
- **Phone Test: PASS — user-confirmed on 2026-12-04.** User confirmed the Web Update 574 Backup Button fix works on the phone. The Backup action now visibly responds as expected. Record this as the user's phone-test confirmation; no additional code change, APK build, signing, or release was performed for this confirmation.

---

# My Documents + My Memories — Search Image Stability — Web 573 — Phone Test PASS — 2026-12-04

- User reported that searching in My Documents and My Memories correctly brings the matching entry into view, but the image inside the entry shifts/reloads on each typed character.
- Root cause confirmed in `renderMeFeatureList`: every search input rebuilt the complete card list, revoked image object URLs, and recreated image elements.
- Changed search behavior for only `documents` and `memories`: after initial card render, subsequent typing filters existing cards in place using precomputed searchable text. The image DOM nodes remain mounted, so typing does not recreate/reload their images. My Documents relevance ordering and original order when clearing search are retained; Favourite-first ordering and multi-word matching remain.
- No entry records, image blobs, IndexedDB storage, upload/download, save/edit/delete, or other Diary sections changed.
- Backup branch: `backup/documents-memories-search-image-stability-before-web573-2026-12-04`. Feature branch: `fix/documents-memories-search-image-stability-web573-2026-12-04`.
- Source: `web-source/index.html`; mirror synchronized to `diary-web/index.html`.
- Static verification: search-ready filter path, card search metadata, multi-word matching, document relevance ordering, and reset-to-original ordering checked. Source and mirror are byte-identical (Git blob SHA `2ad3f3db85b29268c40467b135346c7ef9b6e30e`).
- Web-only publisher workflow [#832](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47251598831) completed **SUCCESS**. `latest.json` now advertises **Web Update 573**, SHA-256 `479b90aa765f7b60ab65c936fb4da5df76ef6a4bdf9e303724fc114bba4a2b5d`.
- No APK build or release. APK remains **1.0.231 / versionCode 230**.
- **Phone Test: PASS — user-confirmed on 2026-12-04.** User confirmed the fix works after updating: searching in both My Documents and My Memories no longer makes the image inside the matching entry jump/reload.

---

# Private Locker — Center Save Button — Web 572 — Phone Test PASS — 2026-12-04

- User requested the `💾 Mehfooz Save Karein` button be horizontally centered instead of left-aligned.
- Changed only the Private Locker save/edit button alignment: added `margin-inline:auto` and `justify-self:center`. Kept content-fit width, max-width, safe wrapping, height, padding, colors, border, shadow, and both button labels unchanged. The same style applies in normal save and edit-save mode.
- Changed `web-source/index.html` and synchronized `diary-web/index.html` from the feature branch. No PIN, popup, encryption, validation, storage, or saved-entry logic changed.
- Backup branch: `backup/private-locker-center-save-button-before-web572-2026-12-04`. Feature branch: `fix/private-locker-center-save-button-web572-2026-12-04`.
- Static checks confirm centered alignment declarations are present and prior left-alignment declaration for this button is removed. Text-fit and both labels are preserved.
- No APK build or release. APK remains 1.0.231 / versionCode 230.
- Live `latest.json` advertises **Web Update 572**, SHA-256 `e706f2a4ad9d40d489c9648a7bbf1cc78139b4510fab7f90b138f65256fede89`. Source and mirror are byte-identical (Git blob SHA `309dcc01c14ccb82308cfea842a6dab34450785c`). Web-only publisher workflow [#831](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47249999363) completed **SUCCESS**.
- APK remains **1.0.231 / versionCode 230**, SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`; no APK build or release.
- **Phone Test: PASS — user-confirmed on 2026-12-04.** User confirmed the centered save button works after updating through Me → Check for Update.

---

# Private Locker — Remove Unnecessary Success Popups + Text-Fit Save Button — Web 571 — Phone Test Pending — 2026-12-04

- Scope: Corrected the Web 570 over-triggering of Private Locker popups. A successful PIN unlock now opens the Locker without the extra “Private Locker khul gaya” popup. Status/progress text routed through `privateLockerSetStatus` now opens a popup only for error-colored messages; successful/neutral progress text (including a correct Favourite Name verification step) does not interrupt the user. Wrong PIN / wrong Favourite Name and other error messages remain popups. The dedicated successful entry-save popup remains.
- Save button now sizes to its text using content-fit width, remains within the available screen width, and wraps safely on narrow screens. Edit mode label is `💾 Tabdeeli Mehfooz Karein`; normal mode remains `💾 Mehfooz Save Karein`.
- Only `web-source/index.html` and its required identical mirror `diary-web/index.html` are changed. Encryption/decryption, validation, saved-entry structure, and data logic are unchanged. No APK build or release; APK remains 1.0.231 / versionCode 230.
- Safety backup branch: `backup/pre-locker-popup-no-success-and-save-button-fit-2026-12-04`. Feature branch: `fix/locker-popup-no-extra-success-button-fit-2026-12-04`.
- Static source checks: unlock-success popup removed; neutral/success status text no longer triggers popups through the status helper; error status still routes to popup; save-success popup remains; encryption/decryption functions remain; text-fit save button and edit label present.
- Live `latest.json` now advertises **Web Update 571** with Web SHA-256 `d656183baec6da7b4e369eb2c073b2522aee884090a2d3f819dfeb1d4b50cdcb`. Source and mirror are byte-identical (Git blob SHA `94300907b967de82b8b82e4d3f95311ee94a502d`). Web-only publisher workflow [#829](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47249256978) completed **SUCCESS**; preceding source/mirror sync run #828 also completed SUCCESS.
- APK remains **My Diary 1.0.231 / versionCode 230**, APK SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`; no APK build, signing, or release.
- **Phone Test: PENDING.** After Me → Check for Update, verify correct PIN opens without popup, correct Favourite Name proceeds without popup, wrong PIN/name still show popup, saving a new entry still shows its success popup, and save/edit buttons fit their text without clipping. Do not mark PASS until user confirms.

---

# Private Locker — All Messages Popup — Web 570 — Phone Test Pending — 2026-12-04

- Scope: In **🔐 Private Locker**, all status/message text is now shown in a centered, dismissible popup instead of inline status text. This includes entry save/edit success and errors; PIN setup/change/mismatch/invalid PIN; Favourite Name missing/incorrect/verification and recovery messages; lock ON/OFF; Pattern setup/validation; Fingerprint; and storage/backup/restore and other error/status messages.
- Existing message wording, validation flow, PIN/recovery logic, encryption/decryption, saved-entry format, IndexedDB data, and dedicated successful-entry-save popup are retained. The change is confined to Private Locker message presentation in `web-source/index.html`; no other Diary module or MUAZZIN project was changed.
- Safety backup branch: `backup/pre-private-locker-all-messages-popup-2026-12-04`. Register backup branch: `backup/register-before-private-locker-web570-2026-12-04`. Feature branch: `fix/private-locker-all-messages-popup-2026-12-04`.
- Feature PR [#659](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/659) merged to Main as `1dedaf245ea978cafb22ca3ee7ecef62d0d7c12f`. Web-only publisher workflow run [#47247720731](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47247720731) completed **SUCCESS**.
- Live `latest.json` advertises **Web Update 570** with Web SHA-256 `f521e045ff2e393769b2a7a0cc1f72d13247a98973414e0b69d3f40a69208d47`. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `b0fbfc2d54fc5b3618eff1a92e8076594c37a46e`).
- APK remains **My Diary 1.0.231 / versionCode 230**; APK SHA-256 unchanged `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. **No APK build, signing, or release.**
- Static source checks: all non-empty `status` and `patternStatus` text assignments in the Private Locker message flow route through the popup helper; the wrong-PIN message uses the same popup; the dedicated save-success popup and encryption/decryption functions remain present.
- **Phone Test: PENDING.** After **Me → Check for Update**, test successful new entry save, edit-save, wrong PIN, wrong Favourite Name, PIN change, Pattern/Fingerprint if enabled, and error feedback. Confirm every message appears in a popup and the underlying Locker operations/data still work. Do not mark PASS until the user confirms.

---

# Smart Reminder Weekly / Monthly / Yearly — Web 569 + APK 1.0.231 — Phone Test PASS — 2026-12-03

- **Phone Test: PASS — user confirmed on 2026-12-03.** Record the installed My Diary 1.0.231 / versionCode 230 phone test as PASS.
- Scope: Smart Reminder Weekly, Monthly, and Yearly recurrence options, saved/edit-restored scheduling, Repeat Limit total-ring counting, and preservation of existing app data as confirmed by the user. No ringtone behaviour change was requested or made in this task.
- Feature PR #658 merged to `main` as `48f6af783be0a66f4df6858f0e58b81a81e5ff07`. Source and mirror changes include Weekly, Monthly, and Yearly choices for the installed Android app, persisted `repeatInterval`, edit restoration, native scheduling, and recurring reminder restore/reschedule.
- Build run [#47138470323](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47138470323) completed successfully. APK: [My-Diary.apk](https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk). Package `com.personal.diaryapp`, versionName **1.0.231**, versionCode **230**, embedded Web Update **569**.
- APK SHA-256: `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. Live `latest.json` records the same versionCode, versionName, APK SHA-256, Web 569 and Web SHA-256.
- Backup branch: `backup/pre-smart-reminder-repeat-options-2026-12-03`. Feature branch: `fix/smart-reminder-weekly-monthly-yearly-2026-12-03`.
- No MUAZZIN project changes. Preserve all unrelated Diary features and user data.


# Planned Next APK — bundle current Web 568 + requested native repeat changes — 2026-12-03

- **User-authorized scope only; implementation status: NOT STARTED.** This is a scope record, not a claim that code/build changes have been made.
- Starting release baseline: My Diary **1.0.228 / versionCode 227**, current published Web Update **568**. Existing APK embeds Web 549; next APK must embed the current published Web 568 bundle (not an older web snapshot).
- Requested work, and only this work:
  1. Bundle current Web Update 568 into the next APK (thereby including the cumulative live Web changes after the APK's embedded Web 549).
  2. Fix **Personal Calendar** Repeat Limit semantics so the selected limit counts total alarm rings, including the first ring (e.g. 3 means 3 total).
  3. Fix **Smart Reminder** Repeat Limit semantics with the same total-ring interpretation.
  4. Add native recurring schedule option **Weekly (Har hafta)** to Smart Reminder.
  5. Add native recurring schedule option **Monthly (Har mahina)** to Smart Reminder.
  6. Add native recurring schedule option **Yearly (Har saal)** to Smart Reminder.
- Strict preservation constraint: do not modify unrelated modules/functions or redesign existing UI. Preserve existing daily/custom recurrence, ringtone, ring duration/volume, notifications, Snooze/Done, saved reminders, persistence/restore, package identity, signing identity, notes/photos, PIN/locks, widgets, and user data. Touch only code necessary for these six requested items.
- Safety workflow: inspect the Master Register, latest.json, current source archive and relevant native scheduler/UI paths; create/verify a recoverable source backup before edits; confirm Web source/mirror are byte-identical and match latest.json SHA-256; build only with the established signed release workflow; verify APK package/versionCode/signature/SHA-256 and bundled Web version; run targeted static/build checks and regression checks. Do not publish if signing or validation cannot be confirmed.
- Phone Test is **not PASS** until the user tests and explicitly confirms it. No source edit, APK build, or release is represented by this planning entry.

---

# Web Update 568 — Home Screen Widget Settings explanatory text removal — Phone Test PASS — 2026-12-03

- **Phone Test: PASS — user confirmed on 2026-12-03.** After Check for Update, the explanatory paragraph is removed and the remaining Widget Settings functions are confirmed working.
- Change was limited to removing that paragraph; widget text-size selection, shortcut selection, and launcher resize behaviour remain intact.
- Safety backup branch: `backup/pre-widget-settings-hint-removal-2026-12-03`. Register backup branch: `backup/register-before-web568-2026-12-03`.
- PR #654 merged as `3b313b5c305a6141f0dd6ac351bc4ce11b69d09b`. Live Web Update 568 SHA-256: `0ee9cb08525fb2ec456c7e972b25797283756b0db192a0dead9fefefe024cb3e`; source/mirror blob SHA `8a64727869dffaca136b1e3c5b982ead9f8bdbb0`.
- APK remains My Diary 1.0.228 / versionCode 227; no APK build or release.

---

# Web Update 567 — My Documents Search Page No-Jump Fix — Phone Test PASS — 2026-12-03

- Corrected only **📁 My Documents search movement**. While a new search read is pending, the existing results remain visible; the list is cleared/rebuilt only after the latest IndexedDB read returns. Stale async results remain blocked by the existing render token.
- Enabled normal browser scroll anchoring for **My Documents** so list-height changes do not unnecessarily move the page. **My Memories keeps its previous behaviour**. Search Box position, result ordering, Date, Favourite, Edit, Cancel ×, buttons, file selection/save, open, image preview, download, and all other modules remain unchanged.
- Safety backup branch: `backup/pre-documents-search-no-jump-2026-12-03`. Feature branch: `fix/documents-search-no-jump-2026-12-03`. Feature PR [#652](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/652) merged as `96a4aa9f73b1b1d936bdfe366eb7e663e17b4496`. Publishing PR [#653](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/653) merged as `54532b39dd45cbdde1d6d7b065202ad54726c93a`.
- Web-only publisher workflow run [47026764888](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47026764888) completed **SUCCESS**. Live `latest.json` advertises **Web Update 567** with Web SHA-256 `a22342a1b26451be2a9fa4d8e55982fe47fda1d9643a281c282ae408afa45223`. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `4d791e8f3855f3a36254faf1e7a314e3a1bb6cf3`).
- APK remains **My Diary 1.0.228 / versionCode 227**, APK SHA-256 unchanged `611ed009ab75689bbab1ca9ee1ba23f545e1f87c47afb46a02b0b9a75711c347`. No APK build, signing, or release.
- Static/source/feed verification: PASS. **Phone Test: PASS** — user confirmed on 2026-12-03. My Documents search no longer makes the page jump while typing; other features remain working as before.

---

# Web Update 566 — My Documents Edit Cancel × + Search Results Position — Phone Test PASS — 2026-12-03

- Added the **× Cancel** button to **📁 My Documents** edit mode, matching the existing My Memories control. Cancel clears the edit form, exits edit mode, restores Add mode, and restores the required file-selection state; it does not save or alter the original record.
- Stabilized **My Documents** search layout: matching entries appear directly below the Search Box while a query is active; clearing the query restores the original form/list order. The search box no longer shifts because of per-keystroke DOM reparenting.
- Scope limited to My Documents edit Cancel and search-result placement. Existing document records, Date, Favourite, file selection/save, open, image preview, download, and My Memories behaviour are retained. No other modules, PINs/locks, saved data, or native APK code changed.
- Safety backup branch: `backup/pre-documents-edit-cancel-search-position-2026-12-03`. Feature branch: `fix/documents-edit-cancel-search-position-2026-12-03`.
- PR [#651](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/651) merged to Main as `a93ee96848d1e207ab3eb178b4f1489f19a5619d`. Live `latest.json` advertises **Web Update 566** with Web SHA-256 `2869409281b4258021322095be51db6928129d88c8f1e81831d0fb0bfc61a534`. Source and mirror are byte-identical (Git blob SHA `9e5fcd5fa6e08c212cf801c6bf9caf3a19e46985`). Publisher workflow run #819 completed SUCCESS.
- APK remains **My Diary 1.0.228 / versionCode 227**, APK SHA-256 unchanged `611ed009ab75689bbab1ca9ee1ba23f545e1f87c47afb46a02b0b9a75711c347`; no APK build, signing, or release.
- Static/source/feed verification: PASS. **Phone Test: PASS — user confirmed on 2026-12-03.** User confirmed both the My Documents edit-mode × Cancel button and search results directly below the Search Box work correctly.
 
---

# Web Update 565 — My Documents Date + Favourite + Text-Fit Buttons — Phone Test PASS — 2026-12-03

- In **📁 My Documents**, added a selectable **Date** field matching My Memories. Existing documents can be edited to change their date; existing records without a date continue to fall back to today's date.
- Added **⭐ Favourite** to each My Documents record. Favourite status is saved on the existing record, favourited documents move to the top, and remain first while search results are shown. Existing My Memories Favourite behaviour is retained.
- My Documents record-action row now uses the same content-sized button layout as My Memories: **Edit, Favourite, Delete** widths follow their text. No forced equal-width buttons.
- Scope is limited to My Documents date input/editing, Favourite state/sorting, and record-action sizing. Existing file selection/save, open, image preview, download, search, save popup, file blobs and other record fields remain intact. No changes to My Memories, other modules, PINs/locks, native APK code, or saved file data.
- Safety backup branch: `backup/pre-documents-date-favourite-buttons-2026-12-03`. Feature branch: `feat/documents-date-favourite-buttons-2026-12-03`.
- Feature PR [#650](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/650) merged to Main as `48bca129164ad6c746ffd228216d29cd6a47b921`. Web-only publisher workflow [47021377896](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47021377896) completed **SUCCESS**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `a046162f0c98294663e722a398f52bbba982b7ec`). Live `latest.json` advertises **Web Update 565** with Web SHA-256 `70c96d7a7a52d95eaf0d9590698b767b417e997a109a7ae19d6d0b43729232cf`. APK remains **My Diary 1.0.228 / versionCode 227**, APK SHA-256 unchanged `611ed009ab75689bbab1ca9ee1ba23f545e1f87c47afb46a02b0b9a75711c347`; no APK build, signing, or release.
- Static checks: Date field and edit-date wiring present; Favourite persistence and top sorting present (including search); text-fit CSS applied to the three My Documents action buttons; existing document open/download handlers and successful-save popup retained.
- **Phone Test: PASS** — user confirmed on 2026-12-03. Date selection/edit, Favourite toggle and top ordering, text-fit buttons, and existing document open/download/save tested successfully.

---

# Web Update 564 — My Documents + My Memories Save Success Popup — Phone Test Pending — 2026-12-03

- In **📁 My Documents** and **📒 My Memories**, a successful Save now uses the same existing centered success popup used by Personal Calendar. The displayed message remains language-dependent exactly as before (Roman Hindi: **Save ho gaya.**); only its presentation changes from inline status text to the existing popup.
- Change limited to the successful Save feedback routing for `documents` and `memories`. Existing save handlers, record format, form reset/edit flow, validation and failure messages, Favourite behaviour, other modules, PINs/locks, saved data, and native APK code are unchanged.
- Safety backup branch: `backup/pre-documents-memories-save-popup-2026-12-03`. Feature branch: `fix/documents-memories-save-popup-2026-12-03`.
- Source and mirror are byte-identical (Git blob SHA: `dacf7cd33e9f0568ec8367685bdea6007c1c5699`). Publisher workflow [47019083403](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47019083403) completed **SUCCESS**. Live `latest.json` advertises **Web Update 564** with matching Web SHA-256 `fe5a6d0678e5a042edac467ac62ba44bfe3295d5f393b99f16d21445570b79a`.
- APK remains **My Diary 1.0.228 / versionCode 227**. No APK build, signing, or release.
- Static verification: save-success routing for both modules points to the existing popup helper; all other message branches are retained. **Phone Test: PASS** — user confirmed on 2026-12-03 that both My Documents and My Memories show the same Save success popup after Check for Update.

---

# Web Update 563 — Home Screen Widget Settings Popup Inside Settings Panel — Phone Test Pending — 2026-12-03

- Corrected the popup placement from Web Update 562. Existing save, validation, failure, and Add Widget messages now appear **inside the 🏠 Home Screen Widget Settings panel itself**; no full-screen overlay and no Welcome Screen popup. The × closes only the message popup and leaves Settings open.
- Existing message text, Save action, Add Widget action, shortcut selection, and settings data are preserved. Change limited to status-popup display and clearing a stale popup when Settings opens. No other modules, PINs/locks, saved data, or native APK code changed.
- Web 562's full-screen popup was incorrect and is superseded; it was not phone-tested. Safety backup branch: `backup/pre-widget-popup-location-fix-2026-12-03`. Feature branch: `fix/widget-settings-popup-in-panel-2026-12-03`.
- Source and mirror are synchronized byte-for-byte. Web SHA-256: `39dd07fe6ff4bd36cf90885e22f685b2bbb8d209083145ad2f609bd4a86ad851`. Live `latest.json` advertises **Web Update 563** with this exact SHA-256.
- APK remains **My Diary 1.0.228 / versionCode 227**; APK SHA-256 unchanged. No APK build, signing, or release.
- Static verification: old fixed full-screen overlay removed; popup is appended within `diaryHomeWidgetSettingsModal`; × removes only that popup; original Save/Add Widget handlers remain.
- **Phone Test: PASS — user confirmed 2026-12-03.** User tested after Check for Update: status popup appears inside 🏠 Home Screen Widget Settings, × closes only the popup, and the Settings panel remains open. Save/Add Widget actions remain working.

---

# Web Update 562 — Home Screen Widget Settings Status Popup — Phone Test Pending — 2026-12-03

- Changed only **🏠 Home Screen Widget Settings status messages**: all existing save, validation, failure, and Add Widget messages now appear in a centered popup with an **×** close control. Closing × dismisses only the popup and leaves Widget Settings open.
- Existing message text and Save/Add Widget actions are preserved. The inline status element is hidden; messages are routed through the popup. No other widget settings, shortcuts, modules, saved data, PINs/locks, or native APK code were changed.
- Safety backup branch: `backup/pre-widget-settings-popup-2026-12-03`. Feature branch: `fix/widget-settings-status-popup-2026-12-03`. Feature PR [#644](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/644) merged to Main as `5d9354f8262e37c03176656b8de91cbb93e90188`.
- Source and mirror are byte-identical (Git blob SHA `0acb8c80c81aca237061cda32c93e9d00ac20200`). Verified UTF-8 Web SHA-256: `dbed77e68fd0004c4c5ef7b67ec347f0e6f6251a26198559c904ba67ed52e41d`.
- Feed PR [#645](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/645) merged as `5874f948025b1688a3046fcc715e45f0b3a88736`. Live `latest.json` advertises **Web Update 562** with the matching Web SHA-256. APK remains **My Diary 1.0.228 / versionCode 227**, APK SHA-256 unchanged; no APK build, signing, or release.
- Static verification: popup uses `role=alertdialog`, × click removes the popup, every former status message path now calls the popup, Save button handler and Add Widget handler remain, and source/mirror/feed metadata match.
- **Phone Test: PENDING** — after Me → Check for Update, test a successful Settings Save, the validation message (no shortcut selected), and an Add Widget status; verify each appears in the popup, × closes it, and Widget Settings remains open. Do not mark PASS until user confirms.

---

# Web Update 561 — My Memories Cancel × Exact Centering — Phone Test PASS — 2026-12-02

- Corrected only the **📒 My Memories edit-mode × cancel button** after the prior 40×40px adjustment did not visually center the × glyph. The button is now **36×36px** and uses `display:inline-flex` with `align-items:center` and `justify-content:center` plus `line-height:1` so the × is centered horizontally and vertically inside its own button.
- **Save button remains untouched**: no changes to its size, flex sizing, position, or the row layout. Cancel action, saved entries, Favourite behaviour, other modules, PINs/locks, and native APK code are unchanged.
- Safety backup branch: `backup/pre-memories-x-glyph-flex-center-2026-12-02`. Feature branch: `fix/memories-x-glyph-flex-center-2026-12-02`.
- Feature PR [#643](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/643) merged to Main as `dcf6fce9926815a19e745eafa646176d9f6ecd70`.
- Source and mirror are byte-identical (Git blob SHA `0ea2267a82e7dcccca4e4bda704b8a5d1c14bedc`). Live `latest.json` advertises **Web Update 561** with Web SHA-256 `5f2e8be8a097ba77d008ebe405c99cda51fd0575280922f5d0f0aa6aded72899`.
- APK remains **My Diary 1.0.228 / versionCode 227**. No APK build, signing, or release.
- Source/mirror/feed verification: PASS. **Phone Test: PENDING** — after Check for Update, verify the × is centered inside its smaller button and Save remains unchanged.

---

# Web Update 560 — My Memories Cancel × button size and centering — Phone Test Pending — 2026-12-02

- Corrected only the **📒 My Memories edit-mode × cancel button**: reduced its fixed size from 48×44px to 40×40px, removed internal padding, centered the × text, and adjusted its line-height so the glyph sits in the middle of its own button.
- **Save button is unchanged**: its size, flex sizing, position, and the existing button-row layout were not modified. Cancel behaviour, saved records, Favourite behaviour, other modules, PINs/locks, and native APK code are unchanged.
- Safety backup branch: `backup/pre-memories-cancel-x-centering-2026-12-02`. Feature branch: `fix/memories-cancel-x-size-center-2026-12-02`.
- Feature PR [#642](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/642) merged to Main as `f1b83cc9dfd07703ff40d3e66467aa6732f7d829`.
- Source and mirror are byte-identical (Git blob SHA `67ad77acf34a107d3a2d8bace6454391563a5a9a`). Live `latest.json` advertises **Web Update 560** with Web SHA-256 `804a250d13504b534061112b362c489236e0f8c93ca103b8fc636d40c8d59ca9`.
- APK remains **My Diary 1.0.228 / versionCode 227**. No APK build, signing, or release.
- Static/source/feed verification: PASS. **Phone Test: PENDING** — after Me → Check for Update, verify × is smaller and centered inside its button; Save remains unchanged.

---

# Web Update 559 — My Memories Cancel Edit (×) — Phone Test Pending — 2026-12-02

- Added one **×** control beside Save in **📒 My Memories**. It appears only after tapping Edit. Tapping × clears the edit form, exits edit mode, and restores Add mode; it does not save, alter, or delete the original entry. The × hides again after a successful save.
- Scope limited to My Memories edit-form controls. No changes to other modules, Favourite behaviour, saved-record format, PINs/locks, native APK code, or existing data.
- Safety backup branch: `backup/memories-cancel-edit-x-2026-12-02`.
- Feature PR [#640](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/640) merged as `809a590472f66d871af83e9c0a06276e2a30653d`. Publisher-trigger PR [#641](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/641) merged as `fa5bd8b0bb25c51f70336d41c40572d98d3f856c`.
- Web publisher workflow [46923142011](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/46923142011) completed **SUCCESS**. Live `latest.json` advertises **Web Update 559** with SHA-256 `4dcffb4946951afa9cc111f88517ff5379a49077b5b7a4ee53cb42d885478ec8`. Source and published mirror are byte-identical (Git blob SHA `9c852596ac00fe1ccb97871dd277b3abdef6a9ae`).
- APK remains **1.0.228 / versionCode 227**. No APK build, signing, or release.
- Static/feed verification: PASS. **Phone Test: PENDING** — test Edit → × and confirm the form clears, Add mode returns, and the original saved entry remains unchanged.

---

# Web Update 558 — My Memories Search Position + No-Jump Fix — Phone Test PASS — 2026-12-02

- Corrected only **📒 My Memories search layout**. When a search term is entered, matching entries appear directly below the Search Bar; with an empty search, the existing form/status/list order is retained.
- The list remains in a stable DOM location. Flex visual ordering replaces per-keystroke DOM reparenting, and existing results remain visible until the asynchronous filtered result set is ready. This avoids the prior blank-and-rebuild shift.
- Existing multi-word filtering, Favourite-first sorting, saved records, image handling, and all other modules remain unchanged. No native APK code, PINs, locks, backup/restore, or saved data changed.
- Safety backup branch: `backup/pre-memories-search-position-stability-2026-12-02`.
- Feature PR [#639](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/639) merged to Main as `a2d68835877b7a47a3030b704c0ecbefed927bad`. Duplicate draft PR #638 was closed.
- Web publisher workflow run [46920211408](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/46920211408) completed **SUCCESS**. It verified the HTML bundle and repaired the checksum; because the mirror had already been synced, the workflow did not increment the version automatically, so `latest.json` was explicitly updated to **Web Update 558**.
- Live Web SHA-256: `e9b60be20274d4443f0ecf046857afe7cf6a6ca2a001390237f1f2000512d6cb`. Source and mirror are byte-identical (Git blob SHA `5ecee277a344d79ec4d6eae5cb3e68a1295ce936`).
- APK remains **My Diary 1.0.228 / versionCode 227**; APK SHA-256 remains `611ed009ab75689bbab1ca9ee1ba23f545e1f87c47afb46a02b0b9a75711c347`. No APK build, signing, or release.
- Static/source/feed verification: PASS. **Phone Test: PASS** — user confirmed on 2026-12-02 that matching search entries appear immediately below the Search Bar and the page no longer moves. Existing Favourite and other working features retained.

---

# Web Update 557 — My Memories Search Page Jump Fix — Phone Test Pending — 2026-12-02

- Corrected only the **My Memories** search layout. The results list now stays in one fixed position directly below the Search Bar instead of being moved between the search panel and form on each keystroke; this removes the DOM reparenting that caused the page to jump.
- Existing search input filtering, multi-word matching, Favourite-first sorting, saved records, and other modules remain unchanged.
- Feature PR [#637](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/637) merged to Main as `6b24ed5822be9593193570d23377c4601938c176`.
- Safety backup branch: `backup/pre-memories-search-stable-layout-2026-12-02`.
- Web-only publisher workflow completed **SUCCESS**. Live `latest.json` advertises **Web Update 557** with Web SHA-256 `f2582980075830c7a8efd73cd3cafa421fe746f3df22d5f83e923d6fb8f46dc0`.
- `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `d847b57b283e3dffe65606dff18d8091a01612a0`). APK metadata remains **My Diary 1.0.228 / versionCode 227**; no APK build, signing, or release was performed.
- Static verification: PASS. **Phone Test: PENDING** — user must use Me → Check for Update and confirm typing/search no longer moves the page. Do not mark phone test PASS until user confirms.

---

# Web Update 556 — My Memories Favourite sorting — Phone Test PASS — 2026-12-02

- Live `latest.json` advertises **Web Update 556** with Web SHA-256 `1eaf86d8115ed3eaabece78cf31deeeaef8ee48bce383644ef384f41451be5f5`.
- In My Memories, Favourite entries move to the top immediately when favourited and remain above non-favourites after reopening; unfavourited entries return below the Favourite group. The no-page-jump save behaviour from Web 555 is preserved.
- **Phone Test: PASS — user confirmed 2026-12-02.**
- APK remains **My Diary 1.0.228 / versionCode 227** according to live `latest.json`; this was a Web Update only. No APK build, signing, or release is recorded here.

---

# My Memories “Kholein” image-open link fix — 2026-12-02

- Corrected only **📒 My Memories → saved image → “Kholein” text link**. Tapping the text now prevents the default blob-URL tab navigation and calls the same `openMemoryImage()` handler already used by the image thumbnail.
- The shared handler preserves the existing Android native image-opening bridge, Web Message fallback, and browser fallback. The image thumbnail click/keyboard action and Download button are unchanged.
- Scope: only image records in My Memories; non-image links and My Documents are unchanged. No saved blobs, names, MIME values, records, PINs, locks, backup/restore logic, or native APK code changed.
- Safety backup branch: `backup/pre-memories-open-link-fix-2026-12-02`. Feature PR [#632](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/632) merged to Main as `84eeea986a93207f9ef6ae880c4d9cb30fa3d9c9`.
- Published **Web Update 552** in `latest.json`; verified SHA-256 `7d1eed774637d8ee4bb95f408df756fa3c57aa437e42022db1e9854c873fe436`. Source and mirror are byte-identical (Git blob SHA `f4728fc7706bb781fc879adc20aa3a3f6992cbb1`).
- Static verification PASS: `web-source/index.html` and `diary-web/index.html` are byte-identical (same Git blob SHA); the “Kholein” image link calls the existing `openMemoryImage()` handler; thumbnail click/keyboard handler and `saveMemoryImage` Download handler remain present.
- **Phone Test: PASS — user confirmed 2026-12-02** after Check for Update 552; tapping “Kholein” on a saved 📒 My Memories image opens the image successfully.
- APK remains **My Diary 1.0.228 / versionCode 227**; no APK build, signing, or release.

---

# Web Update 549 restored — Phone Test PASS — 2026-12-02

- User confirmed **Phone Test PASS** after restoring the live Web 549 bundle through **Me → Check for Update**.
- Restored baseline remains **My Diary 1.0.228 / versionCode 227 + Web Update 549**.
- Web source and mirror remain byte-identical; `latest.json` advertises Web 549 with SHA-256 `1391c7c75e625e955f975beeb162f8629baf5653bfa4328a4a9857b7e3d8781a`.
- APK SHA-256 remains unchanged: `611ed009ab75689bbab1ca9ee1ba23f545e1f87c47afb46a02b0b9a75711c347`. No APK build, signing, or release.
- Web Updates 550 and 551 remain rolled back from live source; their GitHub history is preserved. Safety backup: `backup/pre-rollback-web549-2026-12-02`.
- **Phone Test: PASS — user confirmed 2026-12-02.**

---

# Rollback to Web Update 549 — 2026-12-02

- User approved restoring the exact known-good **Web Update 549** state. Web Updates 550 and 551 have been rolled back from the live Web source and mirror.
- Restored `web-source/index.html` and `diary-web/index.html` from the verified Web 549 commit `7d87e40654d05b63af75b519c957ca1389549333`. Both files are byte-identical; previously verified SHA-256: `1391c7c75e625e955f975beeb162f8629baf5653bfa4328a4a9857b7e3d8781a`.
- `latest.json` now advertises Web Update **549** and the matching SHA-256. APK metadata remains **My Diary 1.0.228 / versionCode 227** with its existing APK URL and SHA-256 unchanged. No APK build, signing, or release was performed.
- GitHub history, PRs #625–#630, and their commits are preserved for audit/recovery; they were not erased. Safety backup branch: `backup/pre-rollback-web549-2026-12-02`.
- Static verification: Web 549 source/mirror equality PASS; feed metadata matches the verified Web 549 SHA-256; APK metadata unchanged.
- **Phone Test pending** — user must run Me → Check for Update and confirm the Diary works on the restored Web 549 state. Do not mark phone test PASS until confirmed.

---

# Web Update 551 — Correct My Documents “Kholein” button class collision — 2026-12-02

- Corrected only **My Documents → saved file → 📄 Kholein**. The button had both its dedicated `diary-me-feature-open-document` class and the generic `diary-me-feature-edit` class. The generic class is explicitly hidden by the bulk-edit CSS rule; removing that conflicting class prevents the Open button from inheriting Edit-button hiding behavior.
- Kept the dedicated 48px full-width button styling and existing open handler/native bridge. The image-preview action and Download button are unchanged. No document blobs, filenames, MIME values, saved data, other modules, PINs, locks, or security logic were changed.
- Feature PR [#628](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/628) merged to Main as `70302042ece65ff04948bd4b057e69c4c62387d3`. Only `web-source/index.html` and `diary-web/index.html` changed for the feature; both are byte-identical.
- Web-only publication marker PR [#629](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/629) and publisher-trigger PR [#630](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/630) merged. Live `latest.json` advertises **Web Update 551**, SHA-256 `e6146dd6dcc72f234f60c0e1295827a78fe3e4a4`; source and mirror are byte-identical.
- APK remains **My Diary 1.0.228 / versionCode 227**, unchanged. No APK build, signing, or release.
- Static verification PASS: conflicting generic class absent; dedicated class and CSS present; original click handler, image-preview action, and Download handler remain.
- **ROLLED BACK before phone verification** — Web Update 551 is no longer live; its original PR/commit history is retained below.
- Safety backup branch: `backup/pre-web551-register-update-2026-12-02`. Register working branch: `docs/web551-register-update-2026-12-02`.

---

# Web Update 550 — My Documents “Kholein” button fix — 2026-12-02

- Fixed only the **My Documents → saved file → 📄 Kholein** button.
- Added a dedicated full-width 48px minimum touch target, explicit pointer/touch handling, and click default/bubbling prevention.
- The button now prefers the existing synchronous Android `DiaryAppActions.openDocument` bridge (already injected by `scripts/add_diary_app_actions.py`); the Web Message bridge remains as fallback. This avoids relying first on the asynchronous message route that had no response callback.
- The existing image-preview click action and Download button are unchanged. No saved file/blob, filename, MIME type, data schema, other module, PIN, lock, or security logic was changed.
- Safety backup branch: `backup/pre-documents-open-button-fix-2026-12-02`; publication/register backup branch: `backup/pre-web550-register-update-2026-12-02`. Working branches: `fix/documents-open-button-2026-12-02` and `release/web550-documents-open-2026-12-02`.
- PR [#625](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/625) merged to main as `0654fdd9ba039a3234211c44aed7b381ebfbfbb9`. PR [#626](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/626) merged as `c8f6b49c0254e4fd58999c4d60a509cb3126ccba`.
- Web-only publisher run [#46890477264](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/46890477264) completed **SUCCESS**. Live `latest.json` advertises **Web Update 550**. Source and mirror are byte-identical; verified Web SHA-256: `60afdedba9bcdf8ed3fc128ab828d01a3cdb4d9156adb18ab9ae60e5962071f0`.
- APK remains **My Diary 1.0.228 / versionCode 227**, unchanged. No APK build, signing, or release.
- Static verification PASS: dedicated button class and 48px touch target present; click bubbling is stopped; direct native bridge is preferred; image-preview and Download handlers remain; only the two web HTML files changed for the feature.
- **ROLLED BACK before phone verification** — Web Update 550 is no longer live; its original PR/commit history is retained below.

---

# PENDING — Personal Calendar + Smart Reminder Repeat Limit counting — 2026-12-02

- **Status: PENDING — not implemented, not tested, and not PASS.**
- In both **Personal Calendar** and **Smart Reminder**, change the Repeat Limit meaning so the selected number is the total number of alarm rings, including the initial ring: **3 = 3 total rings, 5 = 5 total rings, 10 = 10 total rings**. The current native implementation appears to count repeats after the initial ring, so this requires a native-side fix; do not assume a Web-only change is sufficient.
- Preserve the configured snooze interval and existing alarm behavior. Verify ordinary Calendar reminders, Smart Reminder daily/custom schedules, manual Snooze/Done interactions, persistence, reboot/restore, and both modules for regressions.
- **Do not change code or build an APK now.** When a separate future task genuinely requires an APK and the user authorizes that APK work, bundle this fix into the same APK.
- Until then, keep the current **My Diary 1.0.228 / versionCode 227 with Web Update 549** as the known-good baseline. Do not mark this pending fix PASS before implementation and user phone testing.

---

## APK 1.0.228 — widget direct-launch rollback fix phone verification — 2026-12-02

- User installed **My Diary 1.0.228 / versionCode 227** over **My Diary 1.0.227 / versionCode 226** and confirmed **APK update PASS**.
- User confirmed **Check for Update PASS**.
- User confirmed **Phone Test PASS**.
- User opened Diary repeatedly and confirmed **Diary Baar Baar Khol Kar Test PASS**.
- User opened Diary directly from the Home Screen widget twice and confirmed **Widget Se Do Baar Direct Ja Kar Test PASS**. This verifies the previously reproduced widget-launch rollback issue is no longer observed on the installed APK 1.0.228.
- The 1.0.228 build contains the native startup recovery fix from PR #622 and the cumulative published Web Update **549** bundle. No further APK build is required for this verification.

---

# Widget direct-launch rollback fix released in APK 1.0.228 — 2026-12-02

- User confirmed **50 consecutive normal Diary openings did not roll back Web Update 549**. Opening Diary directly from a Home Screen widget reproduced a one-Web-Update rollback. Keep widget launches paused until APK 1.0.228 is installed and the widget direct-launch test passes.
- Widget launch uses a separate Android intent with `diary_widget_launch=1`. Root cause was native startup recovery re-arming `webStartupPending` on ordinary cold starts whenever downloaded HTML existed. The native fix now arms rollback only for a newly staged Web bundle; ordinary cold starts no longer re-arm it. New-bundle startup health-check and one-time rollback protection remain.
- PR [#622](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/622) merged as commit `9cf42443b4743259b77508cacf66109ad4959567`.
- GitHub Actions build run [#645](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/46723432950) completed **SUCCESS**. Debug and signed Release APK builds passed; signed APK upload and publication steps passed.
- Released APK: **My Diary 1.0.228 / versionCode 227**, upgrading from 1.0.227 / code 226. Exact published Web Update **549** was embedded. The build log verified source Web HTML SHA-256 `1391c7c75e625e955f975beeb162f8629baf5653bfa4328a4a9857b7e3d8781a`, matching the published Web source. Workflow checked the signing certificate against the previously approved fingerprint and passed.
- Live `latest.json` reports APK 1.0.228 / code 227, Web 549, APK URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk`, and APK SHA-256 `611ed009ab75689bbab1ca9ee1ba23f545e1f87c47afb46a02b0b9a75711c347`.
- Downloaded the signed Release APK artifact and independently calculated its SHA-256; it exactly matches live `latest.json`. APK artifact file size is 2,114,505 bytes. APK is published; user still needs to install it and test normal launch plus widget direct-launch to confirm rollback is fixed on-device.
- No phone test is claimed yet. Preserve app identity, notes, photos, PINs, locks, widgets, reminders, and saved data.
# Web Update 549 — My Memories saved-box text dark black and bold — 2026-12-01

- Made text inside **My Memories saved-entry boxes** dark black and bold. Styling is scoped only to saved-memory cards; the My Memories heading, search area, forms, image previews, and other modules are unchanged.
- Added a dedicated My Memories modal class and remove it on close. No saved records, image blobs, file names, open/download actions, PIN, or security logic changed.
- PR [#623](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/623) merged to `main` as squash commit `7d87e40654d05b63af75b519c957ca1389549333`.
- Only `web-source/index.html` and exact mirror `diary-web/index.html` changed; both are byte-identical with Git blob SHA `1596cfbd0ff285eef133b0411afda2d76277652f`. Verified Web SHA-256: `1391c7c75e625e955f975beeb162f8629baf5653bfa4328a4a9857b7e3d8781a`.
- Live feed updated to **Web Update 549**. APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build, signing, or release.
- Static verification PASS: source/mirror identical; dedicated My Memories class is set on entry and removed on close; dark-black and bold styles apply only to saved-memory cards.
- **Phone Test: PASS — 2026-12-02. Check for Update: PASS — user confirmed Web Update 549 installed and working.**

---

# Startup recovery loop — root cause found; native fix staged — 2026-12-01

- Diagnosed the repeated “Pichhla safe Diary version restore kiya ja raha hai” cycle in `scripts/add_diary_emergency_recovery.py`: `prepareDiaryWebStartupRecovery()` was re-arming `webStartupPending` on every cold app start whenever a downloaded HTML file existed. This caused ordinary restarts to be treated as a fresh pending update and could repeatedly trigger rollback when startup health verification did not complete.
- Prepared a minimal native fix in PR [#622](https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/622): remove the unconditional cold-start re-arm; retain pending validation and automatic rollback only for newly staged Web bundles. Added a fail-closed assertion to the patch script.
- Static checks on the PR branch PASS: old cold-start re-arm absent; normal startup does not set `webStartupPending`; new staged bundles still set the pending flag; previous-bundle restore and health-check functions remain.
- Safety backup branch: `backup/pre-startup-recovery-pending-fix-2026-12-01`. Working branch: `fix/startup-recovery-only-after-web-update-2026-12-01`.
- **Not merged or deployed.** Merging a change under `scripts/**` automatically triggers the APK build workflow. To respect the standing instruction not to build an APK unless explicitly requested, PR #622 remains open pending approval for the required native APK rebuild. No APK, Web source, or live feed was changed; current live Web feed remains **548**, APK feed remains **1.0.227 / versionCode 226**.

---

# Web Update 548 — Remove Private Locker “＋ Private Likhai” heading — 2026-12-01

- Removed only the visible **“＋ Private Likhai”** heading from the Private Locker entry form. The form itself remains: name field, writing field, Save, Edit, and Cancel actions are retained.
- No changes to saved entries, entry encryption/decryption, search, Favourite, PIN verification, Lock ON/OFF, recovery, or other modules.
- PR #617 merged to `main` as squash commit `c13a162c5f2948822be0074a3fab8469050434a6`. Only `web-source/index.html` and exact mirror `diary-web/index.html` changed; identical Git blob SHA `452a1398c0a9a8b04cf02b69fed927cef0716c53`. Verified UTF-8 Web SHA-256: `09c80a7188a5dc8eb8e9ece444ee0fb07a4ff1a9d02af9a8607152a1e4cdcfa5`.
- Live `latest.json` advertises **Web Update 548**. SHA-256 metadata was independently corrected and merged in PR #618 (commit `ef17b494b5a9806afb9869d9e45f6d79532a4c24`).
- Safety backup branch: `backup/pre-private-locker-heading-removal-2026-12-01`. Separate feed-hash correction backup: `backup/pre-web548-feed-sha256-correction-2026-12-01`.
- APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build, signing, or release.
- Static verification PASS: old heading absent; source and mirror byte-identical; form fields and Save/Edit/Cancel actions retained.
- **Phone Test PASS — user confirmed 2026-12-01.** User confirmed Web Update 548 works on the phone; the “＋ Private Likhai” heading is no longer displayed.

---

# Web Update 547 — Remove Private Locker encrypted-storage notice — 2026-12-01

- Removed only the opening status text **“Aapki private likhai alag encrypted storage mein rahegi.”** from Private Locker. The status line is left blank.
- No changes to encrypted storage implementation, PIN verification, Lock ON/OFF, master-key import, recovery, saved entries, or other modules.
- PR #614 merged to `main` as squash commit `7acd8832656229826a0220d5b74ddd5b57bc532e`. Only `web-source/index.html` and exact mirror `diary-web/index.html` changed; identical Git blob SHA `5ba643e3a2453db964343d6d423de4e294af0f26`. Web SHA-256: `40aa1a6d8d226e82b2a52eea0b4e707fa338255889be817b58f96a0366b0ba6d`.
- Safety backup branch: `backup/pre-private-locker-encrypted-storage-notice-2026-12-01`.
- APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build, signing, or release.
- Static verification PASS: old notice absent; source and mirror identical; the Private Locker open/unlock path remains intact.
- **Phone Test PASS — user confirmed 2026-12-01.** User confirmed Web Update 547 works on the phone; the removed encrypted-storage reassurance sentence no longer appears.

---

# Web Update 546 — Remove Lock OFF opening notice — 2026-12-01

- Removed only the Private Locker opening notice **“Lock OFF hai. Private Locker bina PIN khul gaya.”** when Lock is OFF. Opening with Lock enabled continues to show the normal **“Private Locker khul gaya.”** message.
- No changes to PIN verification, Lock ON/OFF setting, master-key import, encryption, recovery, saved entries, or unrelated modules.
- PR #611 merged to `main` as squash commit `423741ebca7a48207624166a2ee1f23b1b58f359`. Only `web-source/index.html` and exact mirror `diary-web/index.html` changed; identical Git blob SHA `f033fbedeee37f8a0fbf4dd104fbfa6dea51cfeb`. Web SHA-256: `6ab4b2c608dad996be9da7327f07b8feec28fc10f2a2e120ec6ac5aaebb23910`.
- Safety backup branch: `backup/pre-private-locker-lockoff-message-2026-12-01`. Working branch: `fix/private-locker-lockoff-message-2026-12-01`.
- APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build, signing, or release.
- Static verification PASS: old Lock OFF opening notice absent from both files; source and mirror identical; PIN/key import and entry rendering paths retained.
- **Phone Test PASS — user confirmed 2026-12-01** after Me → Check for Update. Private Locker opened with Lock OFF without the removed notice; user confirmed the phone test passed. The user subsequently confirmed both Web Update 546 and Web Update 547 phone tests PASS.

---

# Web Update 545 — Private Locker search layout stability — 2026-12-01

- Fixed the Private Locker search layout after diagnosing the Web Update 544 DOM reordering. Search results now render in a dedicated container immediately below the search bar; the original filter → entry form → full saved-entry list order remains in place and is restored automatically when search is cleared.
- Removed dynamic `insertBefore` movement of the original list/filter/form. Search rendering no longer clears the original list before asynchronous encrypted-record loading completes, reducing visible layout collapse while results refresh.
- PR #609 merged to `main` as squash commit `3df4c483d8d21499df1b4e210aaff7c02b2e613c`. Only `web-source/index.html` and `diary-web/index.html` changed; both are byte-identical with Git blob SHA `3e3d925f39bb562b32102daf289d2b383ca883d4`. Verified Web SHA-256: `ce096cf8d1455008dfe22c9e5a6232a2bd1e2f0753b67d97c14121f02e960e0b`.
- Safety backup branches: `backup/pre-private-locker-search-stability-2026-12-01` (pre-code) and `backup/pre-web545-release-metadata-2026-12-01` (pre-feed/Register update). APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build, signing, or release.
- Static verification PASS: old DOM reordering absent; dedicated search result container present below search; original no-search layout order retained; Favourite filter, encrypted decrypt path, and existing entry actions remain. Source/mirror match.
- **Phone Test PASS — user confirmed 2026-12-01** after Me → Check for Update. Search by entry name and text inside an entry works; results appear below the search bar without the page jumping; clearing search restores the original layout. User confirmed the phone test passed.

---

# Web Update 544 — Private Locker search results below search bar — 2026-12-01

- User confirmed **Phone Test PASS — 2026-12-01** after Check for Update. Searching by entry name or text inside an entry displays matching Private Locker entries directly below the search bar; clearing search restores the original layout.
- Live `latest.json` advertises Web Update **544** with Web SHA-256 `c0a5578bc25bb5a97dde14d4cd300cb17fb6d9da6d0ba962b534765d10c118aa`. Source and mirror `web-source/index.html` and `diary-web/index.html` have identical Git blob SHA `ba9a87d5613e820cef196a1e1ecf7f475e0ec0ff`.
- APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build or signing. Favourite, saved entries, encryption, PIN/lock/recovery, and unrelated modules remain unchanged.
- Safety backup branch before this Register update: `backup/pre-register-web544-phone-pass-2026-12-01`.
- **Phone Test PASS — user confirmed 2026-12-01.**

---

# Web Update 543 — Remove redundant Private Locker entry Pin button — 2026-12-01

- User confirmed that Private Locker already has a **Favourite** button and does not need a separate per-entry **Pin** button.
- Removed the per-entry **Pin** button, the **Important Pin** filter option, pinned-first sorting, and the 📌 title marker from Private Locker entries. Favourite, search, edit, delete, save, and entry display remain.
- Existing encrypted entry records and any previously saved `pinned` values are preserved; this is a UI-only removal and does not erase or rewrite saved Private Locker entries.
- The separate 🔑 **PIN** control in the Private Locker header remains because it opens security PIN/lock settings. The Private Locker PIN gate, recovery, encryption, and security lock are unchanged.
- Safety backup branch: `backup/pre-private-locker-entry-pin-removal-2026-12-01`. Working branch: `fix/private-locker-remove-entry-pin-button-2026-12-01`.
- Updated `web-source/index.html` and `diary-web/index.html`; both files are identical. Verified Web SHA-256: `2ef1e08224f7d16566c21f228c91abdd628dbefd821b65c66aa046873ff0bf5b`.
- Live feed staged as **Web Update 543**. APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build or signing.
- Static verification: source/mirror identical; redundant entry Pin control and Important Pin filter removed; Favourite action/filter retained; security PIN control and encrypted storage paths retained.
- **Phone Test pending.**

---

# Web Update 542 — Diary PIN and Favourite Name errors shown in popup — 2026-12-01

- User requested that incorrect answers inside **Diary PIN Tala** appear in a popup instead of inline text.
- Wrong Diary PIN and wrong Favourite Name now use the existing centered Diary error popup, with the existing Roman Hindi messages: **“Diary PIN galat hai.”** and **“Favourite Name galat hai. Dobara likhein.”**
- Applied to the Diary PIN change/setup flow, Diary Lock-off PIN confirmation, and Diary unlock/recovery flow. The popup close action returns focus to the relevant input so the user can retry.
- Existing popup helper and its styling are reused. PIN/Favourite Name verification, lock/recovery logic, saved PINs, encrypted recovery-name data, and unrelated modules remain unchanged.
- Safety backup branch: `backup/pre-diary-pin-error-popup-2026-12-01`. Working branch: `fix/diary-pin-wrong-answer-popup-2026-12-01`.
- Updated `web-source/index.html` and `diary-web/index.html`; both have identical Git blob SHA `41c84edd4d2efc3cab4e875f6f524f77a3476ee7`. Verified Web SHA-256: `06b524c6a8e70b20be78cb702b2b32d2166775fad0eb2eda5d4682c6a508f7b0`.
- Live feed staged as **Web Update 542**. APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build or signing.
- Static verification PASS: all affected wrong-PIN and wrong-Favourite-Name paths call the popup helper; old inline wrong-answer assignments are absent; source and mirror match.
- **Phone Test PASS — 2026-12-01:** User confirmed the Web Update 542 phone test passed after Check for Update. Wrong PIN and wrong Favourite Name popup behavior tested successfully.

---

# Web Update 541 — Startup placeholder-aware Favourite Notes widget launch — 2026-12-01

- Completed the Web 540 startup health-check compatibility fix for the Home Screen Favourite Notes widget path.
- The widget's lazy-initialization guard now treats the marked hidden startup placeholder as not-yet-initialized, so it removes the placeholder and creates the real Diary overlay before opening Favourite Notes. Existing real overlays remain untouched.
- Updated both web source and mirror; identical Git blob SHA `8272b55bd30d549e9f7cf1335b2800305ffc7d5c`.
- Live feed advanced to Web Update **541**. Web SHA-256: `19382e874a1c281ddf16fa33ed2cf7983f4747b8a5385c0697e6664c155e2947`. APK remains **My Diary 1.0.227 / versionCode 226**, unchanged; no APK build or signing.
- Static verification PASS: widget launch guard handles missing and marked-placeholder states; normal overlay path and Web 540 startup health-check placeholder remain present.
- **Phone Test PASS — user confirmed 2026-12-01.** After Me → Check for Update, the app started without the Emergency Recovery false rollback; Diary opened normally; Favourite Notes widget launch worked. This confirms the Web 540 + Web 541 startup compatibility path on the phone.

---

# Web Update 540 — Web-only startup health-check compatibility fix — 2026-12-01

- Fixed the APK 1.0.227 Emergency Recovery false rollback without changing native code or making a new APK.
- Added one hidden startup placeholder with the existing `diaryMyNotesOverlay` ID so the native startup health check recognizes the valid home page. When the user opens Diary, `makeOverlay()` removes only this marked placeholder and creates the real Diary overlay normally; normal existing overlays are left untouched.
- Updated both `web-source/index.html` and `diary-web/index.html`; source and mirror have identical Git blob SHA `a0befff6d2cb1acdf6affef5ba0c822152275d67`.
- Live feed advanced to Web Update **540**. Web SHA-256: `bf72ab5e83f818b411610b4f432731f51a5d0b48807ef3cb371c5a65dc039549`. APK remains **My Diary 1.0.227 / versionCode 226**, unchanged. No APK was built, signed, or modified.
- Static verification PASS: exactly one marked placeholder; native health-check ID is present; placeholder is removed before real overlay creation; existing overlay guard remains; Web 539 Private Locker popup text remains present.
- **Phone Test PASS — covered by the user's 2026-12-01 Web Update 541 test above.** Emergency Recovery no longer falsely rolls back on valid startup; Diary opens normally. Native APK code was not changed.

---

# Web Update 539 — Private Locker popup heading Roman Hindi + Copy full popup — 2026-12-01

- User reported that the Private Locker save popup still had a Devanagari heading and that Copy omitted the heading. Updated the heading to **“🔐 Private Entry surakshit save ho gayi”** and changed Copy to include both the heading and the full save message, separated by a newline.
- Both Clipboard API and fallback copy now use the complete popup text. Popup layout, close control, encrypted saving, saved entries, PIN/lock/recovery, and unrelated modules remain unchanged.
- Pre-edit safety backup branch: `backup/pre-web539-popup-heading-copy-2026-12-01`. Feed/Register backup branch: `backup/pre-web539-feed-register-2026-12-01`. Working branch: `fix/web539-private-locker-heading-copy-2026-12-01`.
- PR #601 merged to main as squash commit `4b204f051128b41c1f1dec7fd129eb3341847d93`. Only `web-source/index.html` and its exact mirror `diary-web/index.html` changed. Both files have identical Git blob SHA `82d5dc6058097a139ae5bfe7625bb47a59b19768`.
- Static verification PASS: Roman Hindi heading present; old Devanagari heading absent; Clipboard API and fallback both copy heading + full message. Published `latest.json` now advertises Web Update **539** with web SHA-256 `89fcd534de6f575b60ec4897788863e9cf515b8118815ae5f3218c72b8d9945c`. APK remains **My Diary 1.0.227 / versionCode 226**, APK SHA-256 unchanged; no APK was built, signed, or modified.
- **Phone Test pending** — after Me → Check for Update, save a Private Locker entry and verify the Roman Hindi heading, full-message Copy, and × close control.

---

# Web Update 538 — Private Locker save popup Roman Hindi message — 2026-12-01

- User requested that the Private Locker save-confirmation popup message be shown in **Roman Hindi** instead of Devanagari Hindi. Approved wording: **“🔐 Aapki Private Entry surakshit save ho gayi hai. Aapki likhai Encryption ke saath surakshit rakhi gayi hai.”**
- Changed only the popup message string in `web-source/index.html` and its exact mirror `diary-web/index.html`. Popup layout, Copy button, × close control, clipboard fallback, save confirmation timing, encrypted storage, saved entries, PIN/lock/recovery, and unrelated modules remain unchanged.
- Pre-edit safety backup branch: `backup/pre-web537-roman-popup-message-2026-12-01`. Register/feed backup branch: `backup/pre-web538-release-register-2026-12-01`. Register backup branch before this entry: `backup/pre-register-web538-roman-popup-2026-12-01`. Working branch: `fix/private-locker-popup-roman-message-2026-12-01`.
- PR #600 merged successfully to main as `57139695ddc015f6fcf25e0fc013869efd76cf96`. The web-only publisher workflow run **46557671234** completed successfully. Source and mirror are byte-identical (Git blob SHA `b67a5a8c7191e7f92dd0f467c5b62cda8e1e440b`); published Web SHA-256 is `b0f44d1b7ea64d6709f29fa865b4f801fed3a40dab5fe4079df89a0bdfb407b0`.
- Live `latest.json` now advertises **Web Update 538** with that SHA-256. APK remains **My Diary 1.0.227 / versionCode 226**, APK SHA-256 unchanged; no APK was built, signed, or modified.
- Static verification PASS: Roman Hindi message exists in both source and mirror; old Devanagari message is absent; Copy, ×, popup function, and clipboard fallback remain. **Phone Test pending** — user must run Me → Check for Update and verify popup text, Copy, and × on the phone.

---

# Web Update 537 — Private Locker save confirmation popup — 2026-12-01

- User requested that the Private Locker save-success confirmation no longer appear as inline text. It now appears in a centered popup with the message: **“🔐 आपकी Private Entry सुरक्षित सेव हो गई है। आपकी लिखाई Encryption के साथ सुरक्षित रखी गई है।”**
- Popup controls: **Copy** copies the complete message (Clipboard API with fallback); **×** closes the popup. The inline status area is hidden while this save popup is shown. Other Private Locker status/error messages remain available normally.
- Only `web-source/index.html` and its exact mirror `diary-web/index.html` changed. Encrypted record format, save/edit behavior, existing entries/data, PIN, lock, recovery, and unrelated modules are unchanged.
- Pre-edit safety backup branch: `backup/pre-private-locker-save-popup-2026-12-01`. Register/feed backup branch before release metadata changes: `backup/pre-web537-release-register-2026-12-01`. Working branch: `fix/private-locker-save-confirmation-popup-2026-12-01`.
- PR #599 merged to main as squash commit `846eff12a89191c1f61ee7bf02617ceca7fca2a4`. Only the web source and mirror changed in the PR. Source and mirror are byte-identical (Git blob SHA `ccdf02cff0e28e6214349130b3e223db94a721c9`); verified UTF-8 SHA-256: `285775822e50009603a8637e34e791cb6cd30300f7759e7272b98324ad6fa160`.
- Web bundle publisher automation recorded SHA synchronization in commit `6186f9d44a127449ab3900170eea951232ad5d6a`; `latest.json` was then explicitly advanced to **Web Update 537** in commit `9d64f32b5dfb32c6bacd1f89b6983ef6aa996654`, with matching web SHA-256 and popup release notes. APK remains **My Diary 1.0.227 / versionCode 226**, APK SHA-256 unchanged; no APK was built, signed, or modified.
- Static source verification PASS: old inline save-success string removed from the save path; popup is called once after successful save; Copy and × controls exist; clipboard fallback exists; source/mirror match. **Phone Test pending** — user must confirm the popup appears after saving, Copy works, × closes it, and no old inline success text appears.

---

# Web Update 536 — Private Locker edit refreshes saved date — 2026-12-01

- User reported that editing an older Private Locker entry and saving did not change its displayed date. Root cause: the edit/save payload reused `record.created`, preserving the original timestamp.
- Changed only the Private Locker save payload so both new entries and edited entries receive the current `Date.now()` timestamp. The encrypted record and IndexedDB wrapper store that same timestamp.
- Existing entry name and text, Favourite and Important Pin flags, encrypted storage format, search, all-date listing, delete, PIN/lock/recovery, other modules, and saved data remain unchanged.
- Safety backup branch: `backup/pre-private-locker-edit-refresh-date-2026-12-01`. Register backup branch: `backup/pre-register-web536-edit-date-2026-12-01`. Working branch: `fix/private-locker-edit-refresh-date-2026-12-01`.
- PR #598 merged to main as `d6eed5c0231ccdf88ee2a07e22b7eb1019c528f2`. Source and mirror are byte-identical (Git blob SHA `bbcaa3a51bb96b674b6a50ed60705ad8b658813f`); verified Web SHA-256: `01ce3036871f21dd8db3d0199dd0dedd4fad85b9dea8206ea6b4fa18d7fa94e2`.
- Live `latest.json` advertises Web Update **536** with the matching SHA-256. APK remains **1.0.227 / versionCode 226**; no APK was built or modified.
- Static source verification PASS. **Phone Test PASS — user confirmed 2026-12-01.** User tested Web Update 536 on phone and confirmed PASS. Editing and saving an older Private Locker entry now refreshes its date to the current date; existing entry details and Favourite/Important Pin states remain safe.
 
---

# Web Update — Private Locker entries visible across all dates — 2026-12-01

- User requested: remove the Private Locker **Date Wise Diary** date filter so saved entries remain visible regardless of which date is selected; no date selector is shown in this view.
- Removed only the date picker, its label, date-key helper, date-match condition, and date-change listener. Search plus the existing All/Favourite/Important Pin view selector remain. Each entry's saved date badge, creation timestamp, encrypted record, edit/save/delete, PIN/lock/recovery, and all unrelated modules are preserved.
- Pre-edit safety backup branch: `backup/pre-private-locker-remove-date-filter-2026-12-01`. Working branch: `fix/private-locker-show-entries-all-dates-2026-12-01`.
- Merged to `main` via PR #597 after user explicitly authorized publication. Published as **Web Update 535** by updating `latest.json`; live feed SHA-256 is `455f896cdafb67a79a7eee0dc3adacfa779e6e7e9d038067492ea82d4eb55a70`. Source and mirror have identical Git blob SHA `fc796240f517c1b370c2ad32cfe0f484cf643019`.
- Static verification PASS: no date-filter code/labels/listeners remain; saved date badge, search, Favourite/Important Pin selector, and record sorting remain. APK stays **1.0.227 / versionCode 226**; no APK build, signing, or release. **Phone Test pending**; do not record PASS until user confirms after Check for Update.

---

# Web Update 534 — Remove post-532 work and restore exact Web 532 content — 2026-12-01

- User requested: **remove all work after Web Update 532**.
- Reverted the Web 533 Private Locker date-format changes and restored the exact Web 532 / Web 527 approved web bundle. The restored source and mirror are byte-for-byte identical (Git blob SHA `f34ec763bb3f71c568d5b4eccd0b6cd7dc96a83f`); expected Web SHA-256 is `35cac3281c96a94f12750bcbcd6ec1edff76c49bc8e7644dcb4d46cb5a070d89`.
- Web feed is assigned **534** (same approved Web 532 content) so phones already on Web 533 can receive the rollback through **Me → Check for Update**. This is a rollback delivery version, not a new feature.
- APK remains **My Diary 1.0.227 / versionCode 226**. No APK build, signing, or release. Existing saved data, PIN/lock/recovery, and unrelated modules are not intentionally changed.
- Pre-rollback safety backup branch: `backup/pre-remove-after-web532-2026-12-01`. Working branch: `rollback/remove-after-web532-2026-12-01`.
- **Phone Test PASS — user confirmed 2026-12-01:** Web Update 534 rollback successfully tested after Check for Update. The exact Web 532 / Web 527 content is restored and working on the phone. This remains the latest confirmed PASS.

---

# Web Update 532 — Restore exact Web Update 527 content — 2026-12-01

- User explicitly requested removal of all Web source work after the user-confirmed Web Update 527 checkpoint because the later changes were unwanted.
- Restored `web-source/index.html` and `diary-web/index.html` byte-for-byte to the exact Web 527 checkpoint (Git blob SHA `f34ec763bb3f71c568d5b4eccd0b6cd7dc96a83f`; Web 527 SHA-256 `35cac3281c96a94f12750bcbcd6ec1edff76c49bc8e7644dcb4d46cb5a070d89`). This reverts the post-527 Private Locker Date Wise filter/date-picker source changes from Web 528–531. The Web 527 saved-entry name/date gold 3D badges are retained.
- Published feed is assigned Web Update **532** so devices on later web versions can download the restored 527 content. APK remains **1.0.227 / versionCode 226**; no APK was built or changed.
- Pre-rollback safety backup branch preserving the then-current main state: `backup/pre-web527-rollback-current-2026-12-01`. Working branch: `rollback/restore-web527-2026-12-01`.
- Pre-publish checks: source and mirror are byte-identical and match the exact Web 527 blob; `latest.json` advertises Web 532 with the exact Web 527 SHA-256 and retains APK 1.0.227.
- **Phone Test PASS — user confirmed 2026-12-01:** after Check for Update to Web 532, the user confirmed the restored Web 527 content passed on phone. This confirms the rollback test only; no unrelated modules are implied as retested.

---

# Web Update 531 — Private Locker date picker matches Smart Reminder — 2026-12-01

- User requested removal of manual date typing and asked that **Private Locker → Date Wise Diary** use the same date-control design as **Smart Reminder**.
- Reused the existing `mfField(..., 'date', ...)` date-picker implementation used by Smart Reminder, including its native calendar picker, transparent native date input with overlaid display, and shared `diary-me-feature-field` styling. Added an optional separator parameter to the shared helper; existing Calendar and Smart Reminder controls retain their original **DD/MM/YYYY** display, while Private Locker displays **DD-MM-YYYY**.
- Removed the separate manual text-entry field and its custom overlay implementation. The filter still compares the selected native date value against the existing saved-record date key; encrypted records, PIN/lock/recovery, save/edit/delete, and other modules are untouched.
- Pre-edit safety backup branch: `backup/pre-web531-private-locker-reminder-date-style-2026-12-01`. Working branch: `fix/web531-private-locker-reminder-date-style-2026-12-01`.
- Source and mirror were updated to the same content and must be re-verified after merge/publish. Web-only change; APK remains **1.0.227 / versionCode 226**. No APK build, signing, or release.
- **Phone Test pending** — user must confirm calendar opening, DD-MM-YYYY display, and correct date filtering after Check for Update.

---

# 🚦 START HERE — CURRENT LAST PASS & SAFE WORKFLOW (2026-12-01)

> **Aakhiri confirmed Phone Test PASS:** Web Update **548** — Private Locker entry form se “＋ Private Likhai” heading hatayi gayi; user ne phone par confirm kiya — **PASS, 01-12-2026**. Web Updates 545–548 ke phone tests user-confirmed PASS hain.
>
> **Live versions:** My Diary APK **1.0.227** (versionCode **226**); Web Update **548**. APK unchanged; no APK build/signing. Re-check live `latest.json` before future status answers.

## Before every new task — mandatory order

1. **Read this Master Register from the top** and identify the newest user-confirmed Phone Test PASS. Read the full relevant entry, not just a version number.
2. **Fetch live `latest.json`** and compare APK version/code and Web version/hash with the Register. If anything disagrees, stop and investigate; do not guess.
3. **Inspect the live source and its mirror** (and relevant workflow/build evidence) before editing. Work from the latest verified source only; never use an old library copy as the base.
4. **Create a pre-edit safety backup branch** and preserve the current known-good files.
5. **Make only the minimum requested change** in the My Diary project. Do not touch MUAZZIN. Preserve existing features, buttons, PINs, notes, photos, reminders, widgets, and user data.
6. **Verify the exact diff, source/mirror equality, hashes, version metadata, and relevant build/publish checks.** If a check fails or evidence is incomplete, stop and report it honestly.
7. **Do not publish, merge a release, or build an APK without the user's explicit permission.** Normal updates use Check for Update / Web Update; do not create an APK unless requested.
8. **After the user confirms a phone test PASS**, add the dated PASS to the top of this Register, with a pre-edit backup branch. Never call a publish/build/static check a phone PASS.

### Phone Test PASS darj karne se bilkul pehle — compulsory safety checklist

1. **Master Register + live feed:** Kaam shuru karne se pehle Register, live `latest.json`, current APK/Web versions aur hashes verify karein. Koi mismatch ho to ruk kar jaanch karein.
2. **Live source + mirror:** Latest `web-source/index.html` aur `diary-web/index.html` check karein; purani library copy ko base na banayein.
3. **Safety backup:** Edit se pehle current `main` ka backup branch banayein; uske baad alag working branch par kaam karein.
4. **Minimum change:** Sirf user ka bataya hua kaam karein. Exact diff dekh kar confirm karein ki purane working features, PIN/lock, notes, photos, reminders, widgets aur saved data ko anavashyak chheda nahi.
5. **Source/mirror + hash:** Dono web files byte-for-byte match hon; Git blob SHA aur actual UTF-8 SHA-256 dobara verify karein.
6. **Live update metadata:** `latest.json` ka Web version aur `webSha256` usi verified source se match karein; publisher/workflow ka result bhi check karein. APK tabhi banayein jab user alag se kahe.
7. **Phone PASS ka saboot:** User ke phone par Check for Update ke baad wahi exact badlav test ho aur user khud PASS confirm kare. Static check, merge ya publish ko Phone Test PASS na kahein.
8. **Register entry:** User ki confirmation ke turant baad dated PASS top par likhein; exact Web Update, kya phone par test hua, backup branch aur PR/commit reference darj karein. Koi check pending ho to PASS nahi—pending hi likhein.

**Rule:** Is checklist ka koi bhi zaroori check fail ya unverified ho to PASS darj/publish na karein; pehle ruk kar issue saaf karein.

## Status-answer rule

When asked “last kaam kya tha?”, “last PASS konsa hai?”, or similar: give **one** newest user-confirmed Phone Test PASS with its exact work name, Web/APK version, and date. Explain any safe restore that was part of that same test. Mention a later item as pending only if it truly has no user-confirmed phone PASS. Always re-check this Register and live `latest.json`; if unavailable, say verification could not be completed and do not guess.

---

## Mandatory current-status lookup rule — 2026-12-01

- Whenever the user asks **“last kaam kya tha?”, “kaam kahan tak hua?”, “last PASS konsa hai?”**, or an equivalent status question, do not answer from conversational recollection or an older Register entry.
- First read this Master Register from the top and identify the newest dated **user-confirmed Phone Test PASS** entry. Treat the newest confirmed PASS as the current user-tested checkpoint; do not mistake a later published update, static test, build success, or “phone test pending” entry for a phone-test PASS.
- Then verify the live `latest.json` and compare its APK/Web versions with the Register. If relevant, verify the live source/mirror or workflow result before making a claim about deployment or code state.
- Answer in one clear status: **last confirmed PASS (exact Web Update/APK version + work name + date)**, then separately state **what is newer but still pending**, if anything. Never combine a pending update with the last PASS.
- If the Register and live feed disagree, say so plainly and investigate before giving a definitive answer. Never guess, never promote an old PASS to the latest one, and never make the user correct the same status twice.
- After every user-confirmed Phone Test PASS, add the dated PASS entry at the top of this Register and preserve a pre-edit backup branch.
- Current latest user-confirmed Phone Test PASS: **Web Update 548 — Private Locker entry form se “＋ Private Likhai” heading removed — PASS, user confirmed 2026-12-01.** Web Updates **545, 546, 547, and 548** are user-confirmed Phone Test PASS. Live APK remains **1.0.227 / versionCode 226**; live Web Update is **548**.

---

## Web Update 527 — force Check for Update to download Private Locker badges — 2026-12-01

- User reported that after Check for Update, the phone displayed “Diary pehle se update hai” but the Private Locker saved-entry name/date badges were still not visible.
- Rechecked the full Register, live feed, source, mirror, and publisher workflow. The Register had not recorded Web 526 and its live-version line still said 525; live `latest.json` actually advertised Web 526. Web 526's publisher workflow run **46485030282** completed successfully.
- The Web 526 source already contained the requested separate centered gold 3D name and date badges in `privateLockerShowEntries()`, appended to each saved-entry card. The source and mirror were byte-identical.
- The native updater's current logic treats an installed HTML SHA-256 equal to the feed SHA-256 as already current, refreshes the WebView, and does not download the file. Because the user still did not see the badges, a Web-only refresh was prepared to make the feed hash differ and force the updater down its verified download/apply path.
- The only source change for Web 527 was one inert HTML comment at the end of `web-source/index.html`. No Private Locker rendering logic, CSS, encrypted storage, save/edit/delete actions, PIN, recovery behavior, native Android code, or APK was changed.
- Pre-change source safety backup branch: `backup/pre-web527-private-locker-refresh-2026-12-01`. Pre-Register safety backup branch: `backup/pre-register-web527-reconcile-2026-12-01`.
- Web-only publisher workflow run **46486560758** completed successfully. Live `latest.json` advertises Web Update **527** with SHA-256 `35cac3281c96a94f12750bcbcd6ec1edff76c49bc8e7644dcb4d46cb5a070d89`. Source and mirror are byte-identical (Git blob SHA `f34ec763bb3f71c568d5b4eccd0b6cd7dc96a83f`).
- APK remains My Diary **1.0.227 / versionCode 226**. No APK was built, modified, or published.
- **Phone Test PASS — user confirmed on 2026-12-01:** after Check for Update, the Private Locker saved-entry name and date appeared as separate gold 3D badges, as requested. This PASS is limited to the reported Private Locker phone test; do not infer tests of unrelated features.
- Register update safety backup branch created before recording this phone-test result: `backup/pre-web527-phone-test-pass-register-2026-12-01`.

---


## Web Update 528 — Private Locker Date Wise filter DD-MM-YYYY — 2026-12-01

- User requested correction of the Private Locker date shown as `11 30 2026`. The source inspection identified the Date Wise Diary filter as a native HTML `input type="date"`, whose visible format depends on Android WebView/device locale.
- Replaced only that filter control with a numeric text field using placeholder `DD-MM-YYYY`, and added strict day/month/year validation before converting the selected date to the existing internal `YYYY-MM-DD` comparison key. Invalid dates (for example, `31-02-2026`) are rejected.
- The saved-entry gold date badge was not changed; it already formats using `en-IN`. The encrypted entry save/edit/delete flow, IndexedDB storage, PIN/lock/recovery logic, and all unrelated modules remain unchanged.
- PR #588 merged successfully. Web-only publisher workflow run **46491111739** completed successfully.
- Live `latest.json`: Web Update **528**, web SHA-256 `b44d86db7a6f3a51644ea136cff7c77a10a723b84350ad33f4c4f7c5c9463cb6`. Source and mirror are byte-identical (Git blob SHA `8fb74012d3fb2733bcea6de0cf45076711366f11`).
- APK remains **1.0.227 / versionCode 226**. No APK build, signing, or release was performed.
- Static verification: `30-11-2026` converts to `2026-11-30`; invalid `31-02-2026` is rejected. The user then reported that the original calendar picker had disappeared; this regression was corrected in Web 529. **Web 528 is not marked PASS.**
- Pre-Register safety backup branch: `backup/pre-web528-register-update-2026-12-01`.

---

## Native Emergency Recovery — Web 524 automatic rollback phone test PASS — 2026-11-30

- User confirmed **Phone Test PASS** after the intentional broken Web 524 startup test. The phone displayed the recovery message, **“Diary mein dikkat mili. Pichhla safe version wapas lagaya ja raha hai”**, and the user subsequently confirmed the Diary phone test passed.
- This confirms the native Emergency Recovery path successfully detected the failed Web 524 startup and returned the app to a working Diary state without requiring the user to reinstall the APK or manually trigger Check for Update during recovery.
- To avoid leaving the intentionally broken test bundle live, the exact backed-up Web 523 HTML was restored and republished as **Web Update 525**. Web 525 is intentionally the safe Web 523 content under a new version number so the app can fetch it as the latest update.
- Live verification: `latest.json` advertises Web **525** and APK **1.0.227 / versionCode 226**. The source and mirror (`web-source/index.html` and `diary-web/index.html`) are byte-identical and match the exact Web 523 backup (Git blob SHA `5e18ba8ab9a500202af17ee89c512195a0f7b263`). No intentional Web 524 startup-failure marker remains in the live source.
- Live Web 525 SHA-256: `8a70e40471a807e138e0fe30e5872daa3fbdf53dde24ebde0bdb9751c4ee530f`. APK remains My Diary **1.0.227 / versionCode 226**, SHA-256 `c21bb5e427ecd2488c7e299400ce5d879520d6eef4c732a2a0caf1186c092a14`; no APK rebuild or replacement was made for this test.
- Before the recovery phone test was confirmed, the update report showed **My Diary 1.0.227 / Web Update 525 / Status: Phone test pending**. The user then confirmed **Phone Test PASS** for the Emergency Recovery scenario; the safe Web 525 restore is documented as the successful outcome of that same test.
- Safety backup branch for the pre-entry Register: `backup/pre-emergency-recovery-phone-pass-register-2026-11-30`. Working Register branch: `docs/register-emergency-recovery-phone-pass-2026-11-30`.
- **Emergency Recovery phone test: PASS — user confirmed on 2026-11-30.**

---

## APK 1.0.227 — user phone test PASS — 2026-11-30

- User confirmed **APK 1.0.226 → APK 1.0.227 in-place update: PASS** and **Phone Test: PASS**.
- User also confirmed that **Check for Update** displayed **Web 523** first and **APK 1.0.227** in the update report.
- This confirms the installed app version and update-report display on the user's phone. The user did not separately report exercising the native Emergency Recovery/repair path, so that specific recovery scenario remains unverified by phone test.
- Release identity remains package `com.personal.diaryapp`, versionName **1.0.227**, versionCode **226**, Web Update **523**.
- Register-update safety backup branch: `backup/phone-test-pass-apk-1.0.227-2026-11-30`. Working branch: `docs/register-phone-test-pass-apk-1.0.227-2026-11-30`.

---

## APK 1.0.227 — cumulative Web 523 rebuild with native Emergency Recovery — 2026-11-30

- User approved building a new cumulative APK from the confirmed My Diary 1.0.226 / versionCode 225 baseline. The resulting APK is **My Diary 1.0.227 / versionCode 226**, package `com.personal.diaryapp`.
- The APK embeds the exact published Web Update **523** bundle. It retains the approved Web Updates **487–512** from the 1.0.222 / Web 486 cumulative base and includes the later retained Web Updates **513–523**. Live `latest.json` confirms webVersion 523 and web SHA-256 `8a70e40471a807e138e0fe30e5872daa3fbdf53dde24ebde0bdb9751c4ee530f`.
- Native Emergency Recovery added without changing Diary data or ordinary module behavior:
  - A native startup health check verifies that the Diary home and notes interface have initialized; a failed or timed-out startup triggers recovery.
  - The online updater stages the incoming HTML, verifies SHA-256, preserves the last-known-good bundle (or the APK-bundled HTML when newer), and writes the pending recovery marker before activating the new file.
  - If the new Web bundle does not start correctly, Android restores the saved safe bundle and reloads the Diary. The recovery selector can deliberately prefer the restored known-good bundle even when its version is lower than the APK's embedded Web bundle.
  - A native Android Repair dialog, outside the WebView, can restore the previous bundle or reopen the APK-bundled Diary if the Web UI cannot be used.
  - The APK embeds a Web bundle version marker so an older downloaded Web file does not normally override a newer APK-bundled Web bundle.
- Safety backup branch for the pre-build Register: `backup/pre-apk-1.0.227-emergency-recovery-2026-11-30`. Separate Register backup: `backup/pre-apk-1.0.227-register-2026-11-30`. Working Register branch: `docs/register-apk-1.0.227-web523-emergency-recovery-2026-11-30`.
- Source changes merged through PR #574 and the crash-window hardening in PR #575. Build workflow run **46402739970** completed successfully. Diary project verification, Web 523 source/hash guard, version/package guard, debug compilation, signed Release build, APK signature verification, publication, and artifact uploads all passed.
- Signing certificate SHA-256 fingerprint matched the previously approved release certificate: `23a4e93f3c7911dce18389ea583548700c6ad6a3759707f1cd222d07e2408b5a`.
- Published APK SHA-256: `c21bb5e427ecd2488c7e299400ce5d879520d6eef4c732a2a0caf1186c092a14`. The downloaded signed APK artifact was independently hashed and matched this exact value. Live `latest.json` now advertises versionName **1.0.227**, versionCode **226**, and Web 523. Published APK URL: `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk`.
- Existing package identity, notes, photos, PINs, locks, widgets, reminders, and saved data were preserved by the rebuild workflow. The previous installed APK 1.0.226 remains unchanged on the user's phone until they install the new APK.
- **Phone Test pending** — user must install 1.0.227 over the previous APK and verify Diary opening, existing data/PINs, Check for Update, and the new recovery path before this release is marked phone-test PASS.

---

## Web Update 520 — show saved-entry dates as raised 3D badges in three sections — 2026-11-30

- User requested that the saved-entry date in **My Kharcha**, **My Documents**, and **My Memories** appear as a 3D button/badge after saving.
- Changed only the saved-card date element for those three kinds: it now uses the existing `diary-calendar-badge` class and the existing `📅` date label. This reuses the app's established gold raised badge style (32px minimum height, gold gradient, raised shadow); date value/format is unchanged.
- No form, Save action, storage, edit/delete/download behavior, PINs, locks, calendar/reminder logic, other modules, or APK/native files were changed.
- Safety backup branches: `backup/pre-web520-3d-dates-2026-11-30` and `backup/pre-web520-register-2026-11-30`. Working branch: `fix/web520-three-modules-date-3d-2026-11-30`.
- Source and mirror were verified byte-identical after the isolated change (Git blob SHA `eda9604ce725efb5ce411f41cb0043c41a1a747f`). The existing shared 3D badge CSS rule is reused; no new styling rule was added.
- PR #570 merged to main as `d3c604c0c264dcc1150b5669f0b4eccadcc7be18`. Web-only publisher workflow run `46381126499` completed successfully. Live `latest.json` now advertises Web Update **520** with web SHA-256 `d9b5430d20646a5938bc4435c1acf71f5efe43ad42ff31833c0675e6543ba148`; source and mirror remain byte-identical (Git blob SHA `eda9604ce725efb5ce411f41cb0043c41a1a747f`).
- APK remains **My Diary 1.0.226 / versionCode 225**; no APK build or modification. Phone Test pending user confirmation after Check for Update.

---

## Web Update 519 — restore Diary clear × button to 34×34 px — 2026-11-30

- User requested restoring the previous button size after the 30×30 px test. Changed only the existing visible button CSS dimensions back to `width:34px;height:34px`; retained right alignment, 9px bottom margin, all styling, visibility behavior, DOM placement, click handler, and all other logic.
- No JavaScript, Diary opening/startup code, saved notes/photos, PINs, locks, reminders, widgets, other modules, or APK files changed.
- Safety backup branches: `backup/pre-web519-clear-x-restore-34px-2026-11-30` and `backup/pre-web519-register-2026-11-30`. Working source branch: `fix/web519-clear-x-restore-34px-2026-11-30`.
- PR #565 merged to main as `3ca9807dd7e01fe666f68eba07f9945e3dd07191`. Static verification: source and mirror are byte-identical (Git blob SHA `d61eb168a41964c85e927f72404e45262e5296aa`) and the original 34×34 px rule is present.
- Web Update **519 is published and verified**: live `latest.json` advertises webVersion 519 and SHA-256 `e842630f3934425a7e711c64ba24aa1933a3a315b720601db02c27d304cd2e1d`, matching the exact restored source previously verified for Web 517. Source and mirror remain byte-identical (Git blob SHA `d61eb168a41964c85e927f72404e45262e5296aa`). PR #567 merged as `67f29bce6ac0b73febd9e609895120efa8d6f2a8`.
- APK remains My Diary **1.0.226 / versionCode 225**; no APK was built or changed. Phone Test pending.

---

## Web Update 518 — Diary clear × button 30×30 px — 2026-11-30

- User requested a cautious size-only test to see whether reducing the Diary draft clear (×) button from 34×34 px to 30×30 px resolves the name-field vertical shift.
- Changed only the existing visible button CSS dimensions: `width:30px;height:30px` (previously 34px × 34px). Kept its right alignment (`margin-left:auto`), 9px bottom margin, border, colors, font, shadow, hidden behavior, DOM placement, click handler, and visibility logic unchanged.
- No JavaScript, Diary editor startup/opening code, saved notes/photos, PINs, locks, reminders, widgets, other modules, or APK files were changed.
- Safety backup branch: `backup/pre-web518-clear-x-30px-2026-11-30`. Register backup branch: `backup/pre-web518-register-2026-11-30`. Working branch: `fix/web518-clear-x-30px-2026-11-30`.
- Web-only publish verified: live `latest.json` advertises Web Update **518** with SHA-256 `dfb0b903457f5f8b0ff63760455924067af50d7dd450ca60f8a7da3cfeff9b08`. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `1a9a28d4f7a393ec160bd5b74c53dc53f89c19a8`). PR #563 merged to `main` as `50f78e74e1120e0f851c55e244f351f68ac71139`. APK remains My Diary **1.0.226 / versionCode 225**; no APK was built or changed.
- **Phone Test pending** — user must verify Diary opening, typing/clearing behavior, and button click after Check for Update.

---

## Web Update 517 — restore original Diary clear-button behavior — 2026-11-29

- User reported Web Update 516 caused the hidden clear-button space to remain after text was cleared, so the previous behavior did not return. Rolled back only the Web Update 516 CSS override. Both `web-source/index.html` and `diary-web/index.html` are restored byte-for-byte to the exact Web Update 515 source (Git blob SHA `d61eb168a41964c85e927f72404e45262e5296aa`).
- Original clear-button 34×34px visible style, position, 9px margin, hidden behavior, click handler, and all other source logic are restored. No other code, notes/photos, PINs, locks, reminders, widgets, modules, or APK changes.
- Backup branch: `backup/pre-web517-rollback-516-2026-11-29`. Register backup branch: `backup/pre-web517-register-update-2026-11-29`.
- PR #562 merged: https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/562. Merge commit: `7f6f51eda987e1b2c3c0c3d117f7f1fc0711c7a0`.
- Verification PASS: source and mirror are byte-identical and match the exact Web 515 source. Live `latest.json` advertises Web Update **517**, source SHA-256 `e842630f3934425a7e711c64ba24aa1933a3a315b720601db02c27d304cd2e1d`. APK remains **1.0.226 / versionCode 225**; no APK was built or changed.
- **Phone Test pending** — user must verify after Check for Update.

---

## Web Update 516 — keep Diary clear-button space stable — 2026-11-29

- User reported that when the clear (×) button appears after typing, the Diary name/body fields shift down. Changed only the existing clear-button CSS: while the button has its `hidden` attribute, it now remains `display:block` but uses `visibility:hidden`. This reserves its existing flow slot, so the button can appear without moving the name/body fields.
- Preserved the button's existing visible size (34×34px), location, 9px bottom margin, styling, click handler, visibility logic, and note/edit/save behavior. No JavaScript, stored notes/photos, PINs, locks, reminders, widgets, other modules, or APK were changed.
- Safety backup branch: `backup/pre-web516-clear-x-layout-2026-11-29`. Register backup branch: `backup/pre-web516-register-notes-2026-11-29`. Working branch: `fix/web516-clear-x-stable-space-2026-11-29`.
- PR #561 merged to main: https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/561. Merge commit: `61ba7302e221722fd08ce4bb75710080b43362a7`.
- Static verification PASS: only two CSS lines added to each of `web-source/index.html` and `diary-web/index.html`; source and mirror are byte-identical (Git blob SHA `16360418f50bb927e12789cd29ddcffb35bfbf9d`). Existing visible 34×34px rule, click handler, and visibility function remain unchanged.
- Live `latest.json` now advertises Web Update **516** with Web source SHA-256 `27252a2ce40d5cb8b204097e40ba02ebc9d2aaf5072448e5fce3ffddbdb83ab4`. APK remains My Diary **1.0.226 / versionCode 225**; no APK was built or changed.
- **Phone Test pending** — wait for user confirmation after Check for Update.

---

## Web Update 515 — remove the two Diary formatting headings — 2026-11-29

- User requested removing only the visible **“Naam ka design”** and **“Likhai ka design”** headings from the Diary formatting controls.
- Changed only `makeDiaryTextFormatControls`: removed the heading element; retained the font-size, font-family, bold, italic, underline, and text-colour controls and their existing behavior. No Diary save/edit behavior, stored notes/photos, PINs, locks, reminders, widgets, other modules, or native Android code was changed.
- Safety backup branch before the source change: `backup/pre-web515-remove-design-headings-2026-11-29`. Working branch: `fix/web515-remove-design-headings-2026-11-29`. PR #558 merged to main: https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/558. Merge commit: `5dc7b0594e334e969ca128878f644b9a5ad9317d`.
- Web-only publisher run **46291892810** completed successfully: https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/46291892810. Live `latest.json` advertises **Web Update 515** with SHA-256 `e842630f3934425a7e711c64ba24aa1933a3a315b720601db02c27d304cd2e1d`. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `d61eb168a41964c85e927f72404e45262e5296aa`).
- Static checks PASS: both heading insertions are absent from the formatter builder; font-size/font-family/bold/italic/underline/text-colour controls remain. APK remains My Diary **1.0.226 / versionCode 225**; no APK release was requested. **Phone Test PASS**.
- Register-update safety backup branch: `backup/pre-web515-register-notes-2026-11-29`.

---

## Web Update 514 — Diary Note Search wording and slightly bolder text — 2026-11-29

- User requested changing the main Diary Note Search placeholder to **“Apne notes search karein…”** and making it slightly bold.
- Changed only the Roman Hindi main Diary search dictionary text from “Apne notes mein search karein…” to “Apne notes search karein…”. Added a narrowly scoped CSS rule setting the main search input and its placeholder to font-weight 800. Other language wording, layout, search behavior, note storage/data/photos, PINs, locks, reminders, widgets, other modules, and APK were not changed.
- Safety backup branch: `backup/pre-web514-diary-search-text-2026-11-29`. Working branch: `fix/web514-diary-search-text-bold-2026-11-29`.
- PR #557 merged to main: https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/557. Merge commit: `56020a145f534f518095ba600af758952d12de31`.
- Live `latest.json` advertises Web Update **514** with SHA-256 `689d769387497b446a34a4197c71be2cecd06622ffdfbcce57846ca8f3a0d2ce`. Verified computed source SHA-256 matches the manifest. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `fde4cdfd06c08a021d44ea92dcdb4f58b3697531`).
- Static checks PASS: exact new Roman Hindi placeholder present; previous wording absent; bold rule present; APK remains My Diary **1.0.226 / versionCode 225** and no APK was built or changed.
- User confirmed: **Phone Test PASS** for Web Update 514 on 2026-11-29.

---

## Web Update 513 — Phone Test PASS — 2026-11-29
- User confirmed: **Phone Test PASS** for Web Update 513.
- Verified live feed remains Web Version 513; APK remains My Diary 1.0.226 / versionCode 225 (no APK rebuild).
- Pre-edit safety backup branch: `backup/pre-web513-phone-pass-register-2026-11-29`.

---

## Web Update 513 — Diary hints inside their fields; remove outside labels — 2026-11-29
- Starting from the currently published Web 512 source, changed only the Diary name/body hint presentation and wording.
- The name field now shows **“Note Ka Naam Likhein”** inside its own box; the note body field shows **“Yahan Apni Note Likhein”** inside the large box.
- Removed the two outside label elements completely. Kept the Cover Photo and Detail Photo buttons in their existing rows; neither photo control was removed or moved out of its row.
- Placeholder text is refreshed when the Diary language changes. No save/search/formatting/photo handling, note storage, PIN/locks, reminders, widgets, other modules, or APK changes were made.
- Safety backup branch: `backup/pre-web513-publish-from-web512-2026-11-29`. Working branch: `fix/publish-web513-diary-hints-2026-11-29`.
- Published successfully through the existing web-only publisher. Live `latest.json` advertises **Web 513** with SHA-256 `c1fa013f303e7fea26489963e2e57f29af382ec65ac2bc22bd2ce5858466b6f9`; source and `diary-web/index.html` mirror are byte-identical (Git blob SHA `5b94566e1b445b59bcd8c34c1353c6f73a9131ba`). Static scope checks confirm both exact placeholders, no outside labels, and both photo buttons retained. Publisher workflow run **46262146697** succeeded: https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/46262146697. **Phone Test pending**.
- APK remains My Diary 1.0.226 / versionCode 225; this Web Update does not build or modify an APK.

---

## APK 1.0.226 — cumulative Web Update 512 bundle — 2026-11-29

- Built **My Diary 1.0.226**, **versionCode 225**, package `com.personal.diaryapp`, as a clean in-place upgrade build from the user-confirmed **My Diary 1.0.222 / versionCode 221 / Web 486** baseline.
- The APK embeds the exact published `web-source/index.html` for **Web Update 512**. It therefore includes all retained Web Updates **487–512** on top of the Web 486 baseline. **Web 513 and all later work are excluded.**
- Exact published Web source and mirror are byte-identical: Git blob SHA `4f844f42df5b0d74568b10c0218e5c1c83a767a4`. Verified UTF-8 Web SHA-256: `c94adc53fdda55ec51c9d93de515f1b4fef7953cc894d4ce542201213f2974dd`; `latest.json` advertises Web Update 512 with this same hash.
- APK SHA-256: `eae783d91f73fdaf22184f2ba4352c9ccf169b416e1693c8b745346b6ff9b406`. Published as `My-Diary.apk` and `My-Diary-1.0.226.apk` (same Git blob SHA `7020708cb0a3bb0c1b38ad44fc92f23740eabe6f`). The update feed now advertises versionName `1.0.226`, versionCode `225`, and Web Update `512`.
- Verification: original Android project checks PASS; source/mirror byte identity and exact Web 512 SHA guard PASS; package/version/feed guard PASS; debug build PASS; signed Release build PASS; signing certificate fingerprint PASS; publication and signed APK artifact upload PASS. Verified signing certificate SHA-256 fingerprint: `23A4E93F3C7911DCE18389EA583548700C6AD6A3759707F1CD222D07E2408B5A`.
- GitHub Actions build run **46258231616** completed **success**: https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/46258231616. Signed APK artifact ID: `15309251156` (2,051,160 bytes). Workflow preparation commit: `73cf962581ec150ea1b31b0875c548afa1a2bc13`; APK publication commit: `dadaeb7c7c85b695a6396c0b07b5d2a2b56f1f7f`.
- Safety backup of the prior main state: `backup/pre-clean-web512-apk-build-2026-11-29`. Master Register backup before this entry: `backups/2026-11-29-before-apk-1.0.226-register-update.md`.
- **Phone installation / in-place upgrade test: pending user confirmation.** Do not mark Phone Test PASS until the user confirms installation over the currently installed app and Check for Updates on the phone.

---

## Web Update 512 — reduce camera safe-area gap by about half — 2026-11-29
- User asked to reduce the camera-to-Diary gap to about half after Web Update 511. Changed only the existing mobile-only safe-area CSS values for the normal Diary panel: top padding now uses half of `safe-area-inset-top` (with the existing 10px minimum), and the max-height compensation uses the corresponding half inset so the panel's lower edge and 📚 Sab Notes position are intended to remain unchanged.
- Full-screen All Notes and Recently Deleted remain excluded. No JavaScript, Diary opening/closing logic, button dimensions/style/label/click behavior, stored notes/photos, PINs, locks, reminders, widgets, other modules, or APK were changed.
- Safety backup branch: `backup/pre-web512-half-camera-gap-2026-11-29`. Working branch: `fix/web512-half-camera-gap-2026-11-29`.
- Source and mirror are byte-identical. UTF-8 SHA-256: `c94adc53fdda55ec51c9d93de515f1b4fef7953cc894d4ce542201213f2974dd`; `latest.json` advertises Web Update 512 with the same hash.
- Static scope checks completed. **Phone Test PASS — user confirmed 2026-11-29**: Web Update 512 camera gap adjustment accepted; 📚 Sab Notes position/visibility and normal Diary behavior passed in the user's phone test.
- APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.

---

## Web Update 511 — Camera safe area; preserve Sab Notes lower position — 2026-11-29
- User reported that after Web Update 510, the upper part of the normal Diary panel moved into the phone camera/notch area. User authorized a careful correction, requiring the 📚 Sab Notes button not to move down and the Diary to continue opening normally.
- Added one mobile-only CSS adjustment for the normal Diary overlay: use the device's `safe-area-inset-top` for the top padding and reduce the panel's max-height by only the extra top safe-area amount. This is intended to move the upper edge below the camera while preserving the panel's lower edge and Sab Notes button position.
- The rule excludes full-screen All Notes and Recently Deleted modes. No JavaScript, Diary opening code, button dimensions/style/label/click behavior, stored notes/photos, PINs, locks, reminders, widgets, or APK were changed.
- Safety backup branch: `backup/pre-web511-camera-safe-top-2026-11-29`. Working branch: `fix/web511-camera-safe-top-preserve-sab-notes-2026-11-29`.
- Source/mirror byte identity verified; latest.json advertises Web Update 511 and SHA-256 `93db94423409dad114fc7754c493ddfc0a1a2afb842610cf27b980b30eeecf54`. Static checks only; phone verification pending.
- Phone Test pending — specifically verify camera clearance, unchanged Sab Notes position/visibility, and normal Diary open/close.
- APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.

---

## Web Update 510 — Sab Notes bottom visibility — 2026-11-29
- User authorized a narrowly scoped mobile visibility fix: prevent the lower portion of the 📚 Sab Notes control from being clipped; do not alter the button's size, appearance, label, or click behavior, and do not touch app functions.
- Root cause addressed: the normal Diary panel was shifted down by the existing 8px mobile-only position adjustment. Added one mobile CSS override setting that panel's top offset to 0; full-screen All Notes and Recently Deleted views are excluded and retain their existing positioning.
- Safety backup branch: `backup/pre-web510-sab-notes-bottom-visibility-2026-11-29` (based on pre-change main commit `f628b1b164e0590f61dd98eb086096020f0ca983`). Working branch: `fix/web510-sab-notes-bottom-visibility-2026-11-29`.
- Source and mirror are byte-identical after the isolated CSS addition. UTF-8 SHA-256: `12f4556556ac4317bcee8cac826a53ea55fab0c244382b30c5e35500450477bb`; `latest.json` advertises Web Update 510 with the same hash.
- Static scope check: one CSS override added before the document head closes; no JavaScript, button rule, app function, stored diary data, or APK changed. Phone Test PASS — user confirmed 2026-11-29.
- APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.

---

## Web Update 509 — Rollback to Web Update 505 — 2026-11-29
- User approved restoring the exact Web Update 505 web source after Web Updates 506, 507, and 508.
- Restores the exact source and mirror from the Web 505 release commit; this removes the subsequent Sab Notes height changes (Web 506: 43px, Web 507: 42px, Web 508: 41px) and returns Sab Notes to its Web 505 44px styling.
- Preserves the Web 505 Save Karein and Naya Note button auto-size behavior. No APK, personal notes, photos, PINs, locks, widgets, reminders, or stored diary data are changed by this web-bundle rollback.
- Safety backup branch: `backup/pre-web509-rollback-to-505-2026-11-29` (pre-rollback main commit `b4d40b2e4367872343efd114f555ac8aec2129b0`). Working branch: `rollback/web509-restore-web505-2026-11-29`.
- Source and mirror are restored byte-for-byte from the Web 505 commit. Web Update 509 manifest points to that exact bundle SHA-256: `4aff98e54f704c9c7d50d1df3b436991c65824614d4abdc5ccb08622aef37fe0`.
- Phone Test PASS — user confirmed after installing Web Update 509 through Check for Update on 2026-11-29. APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.

---

## Web Update 508 — Sab Notes button height 41px — 2026-11-29
- User requested changing only the 📚 Sab Notes button height from 42px to exactly 41px.
- Changed only the #diaryMyNotesAllNotes height and min-height values to 41px; box-sizing:border-box, full-width layout, margins, padding, styling, label, and click behavior remain unchanged.
- Safety backup branch: backup/pre-web508-sab-notes-height-41px-2026-11-29. Working branch: fix/web508-sab-notes-height-41px-2026-11-29.
- Source and mirror are byte-identical. UTF-8 SHA-256: 0aea2a66b5de0c73d43f8b97b7f06cd18a6b55d49c37cf4726e37fc1a076e7ee; latest.json advertises Web Update 508 with the same hash.
- Static scope check: only the two height values in the exact Sab Notes CSS rule changed in each copy; no JavaScript or other controls/features changed.
- Phone Test pending — wait for user confirmation. APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.

## Web Update 507 — Sab Notes button height 42px — 2026-11-29
- Safety backup branch: backup/pre-web507-sab-notes-height-42px-2026-11-29. Working branch: fix/web507-sab-notes-height-42px-2026-11-29.
- User reported no visible difference at 43px and requested 42px. Only the exact #diaryMyNotesAllNotes CSS rule changes from 43px to 42px for both height and min-height; box-sizing:border-box retained. Width, styling, label, margins, and click behavior remain unchanged.
- Source and mirror were byte-identical before the edit and are updated identically. UTF-8 SHA-256: 06624e93f64ca55bafbdbd3039ebe92d5669c13eec445bd087a783d6d9465f4d; latest.json advertises Web Update 507 with the same hash.
- Static scope check: only this one CSS declaration changed in each source copy; JavaScript and all other controls/features are untouched. Phone Test pending — wait for user confirmation.

## Web Update 506 — Sab Notes button height 43px — 2026-11-29

- User requested changing only the 📚 Sab Notes button height to exactly 43px.
- Updated only #diaryMyNotesAllNotes: explicit height:43px, min-height:43px, border-box sizing, and adjusted vertical padding so the rendered outer height is exactly 43px. Existing full-width layout, horizontal padding, colors, typography, rounded corners, shadow, margin, label, and click behavior are retained.
- Safety backup branch: backup/pre-web506-sab-notes-height-43px-2026-11-29. Working branch: fix/web506-sab-notes-height-43px-2026-11-29.
- Source and mirror were byte-identical before the change and remain identical after the same one-rule edit. UTF-8 SHA-256: 903d6dd70dc9495e80bbd97aaed11f2760b238de1a1a654a3e9f138a652d42fb; latest.json advertises Web Update 506 with the same hash.
- Static checks: only the exact Sab Notes CSS rule changed; 43px height/min-height and border-box sizing verified. Phone Test pending — wait for user confirmation.
- APK remains My Diary 1.0.222 / versionCode 221. No APK built or modified.

---

## Web Update 505 — Save and Naya Note buttons auto-size — 2026-11-29

- User reported that the Save Karein button wraps onto two lines on the phone. Changed only the two requested controls: Save Karein and Naya Note.
- Both buttons now use content-based width (max-content), no text wrapping, and automatic height with the existing 42px minimum. Their own text and existing padding determine their width; no fixed width is imposed. The mobile flex:1 rule is overridden only for these two IDs.
- All other action buttons, editor behavior, note storage/data/photos, PINs, locks, widgets, reminders, other modules, and APK remain unchanged.
- Safety backup branch: backup/pre-web505-note-action-buttons-2026-11-29. Working branch: fix/web505-note-action-buttons-auto-size-2026-11-29.
- Source and mirror are byte-identical. UTF-8 SHA-256: 4aff98e54f704c9c7d50d1df3b436991c65824614d4abdc5ccb08622aef37fe0; latest.json advertises Web Update 505 with the same hash.
- Static checks: exact two-button selector; no-wrap and content-width rules present; previous 42px minimum retained; source/mirror identity verified. **Phone Test: PASS — user confirmed on 2026-11-29.**
- APK remains My Diary 1.0.222 / versionCode 221. No APK built or modified.

---

## Web Update 504 — Diary header date font size 12px — 2026-11-28

- User requested increasing only the Diary header date text from 11px to 12px after a source-level safety check.
- Changed exactly one CSS value in `diaryClockDate.style.cssText`: `font-size:11px` → `font-size:12px`. The time style (responsive 17–21px), date formatter, one-line nowrap behavior, clock timer, Diary opening flow, and all app functions remain unchanged.
- No changes to notes/data/photos, PINs, locks, buttons, widgets, reminders, other modules, or APK.
- Safety backup branch: `backup/pre-web504-clock-date-12px-2026-11-28` (pre-change main commit `51b97b76a1df5268381684ef8347d3cf67bfcfc3`).
- Working branch: `fix/web504-clock-date-12px-2026-11-28`.
- Source and mirror are updated identically. UTF-8 SHA-256: `c0fbb44c9dd415950d7ded7e1413a0ebdc008898e7d7d0fc933a0c998516236c`; `latest.json` declares Web Update **504** with the same hash.
- Phone Test: **PASS — user confirmed on 2026-11-28**. APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.

# My Diary Project Register (Permanent Handover)

## Temporary note-save diagnostics — isolated investigation branch — 2026-11-28

- Created branch `diagnostic/note-save-visibility-2026-11-28` from live `main` (Web 501). No release branch or production ref was changed.
- Added temporary diagnostics only: capture the note IDs present immediately before Save; read the raw active-note IDs from localStorage after Save; collect IDs attached to the note cards rendered after the list refresh; save these ID-only arrays and timestamp under separate key `diary_note_save_diagnostic_v1`. No note titles, bodies, photos, PINs, or other private content is copied into diagnostics.
- After each Save, the status line shows counts for pre-save notes, storage records, and rendered cards. A **Jaanch Report Copy** control copies the ID-only report (or opens a copy prompt when clipboard access is unavailable).
- Each rendered note card receives a diagnostic-only `data-diary-note-id` attribute. No existing note storage, save/delete behavior, filtering, ordering, UI feature, or APK logic is intentionally changed.
- Source and mirror are byte-identical on this branch (Git blob SHA `dd8ded8ffd63f9f77fd1208bf141bacc3e7eedfd`). Live `main` remains Web 501 with its original source/mirror and manifest SHA-256. Prepared as diagnostic Web Update 502 candidate on this isolated branch; branch `latest.json` records its manifest SHA-256. Source/mirror identity and JavaScript syntax have passed static checks. The branch is not yet live on `main`; Phone Test is pending.
- Automated validation and exact device reproduction remain pending. This diagnostic build is not Phone Test PASS and does not claim the underlying cause is fixed.
- After Web 502 is merged to `main`, the user can use Check for Update to run the diagnostic. No APK is needed. Do not ask the user to clear app data, uninstall, or rebuild the APK.


## Note storage integrity design and full mutation-path audit — 2026-11-28

- Re-read live `latest.json`, `web-source/index.html`, `diary-web/index.html`, and this Register before work. Web 501 remains live; source and mirror are byte-identical; APK remains 1.0.222 / versionCode 221.
- Audited all note-storage mutation call sites. Confirmed that the current `write(a, requiredIds)` protection is conditional: several note metadata paths (including PIN/favourite changes) call it without a durable expected-ID baseline, while delete, bulk-delete, restore, and import flows intentionally add/remove IDs and must be handled explicitly.
- Confirmed that `saveDiarySafetyCopy()` keeps only one IndexedDB record (`latest`), is generally not awaited by callers, and startup can overwrite it from a syntactically valid but incomplete localStorage array. This is a confirmed recovery weakness, not proof of the exact cause of every user-reported missing note.
- Created design-only document: `docs/NOTE_STORAGE_INTEGRITY_DESIGN.md`. It specifies an IndexedDB transaction-backed commit journal, explicit operation types/tombstones, startup conflict preservation, multi-generation retention, quota/failure handling, migration compatibility, and a comprehensive save/edit/delete/restore/import/startup/concurrency/failure-injection test matrix.
- Safety backup branch: `backup/pre-note-storage-design-2026-11-28`. Documentation branch: `docs/note-storage-integrity-design-2026-11-28`.
- **No app source, mirror, `latest.json`, Web Update, or APK was changed.** Web 501 is still not Phone Test PASS and the reported issue is not resolved. Do not ask the user to create more test notes, clear app data, or uninstall.
- Next step: implement only after the design is reviewed against every mutation path, then run automated tests and failure injection before any release. User phone confirmation is still required after an eventual release.
- APK remains My Diary 1.0.222 / versionCode 221; no APK was built or changed.

Last reviewed: 2026-11-28

## Web 501 — user-reported note loss continues; investigation reopened — 2026-11-28

- User confirmed that the same problem continues after Web Update 501: after saving the 17th note, the previously saved 16th note again appeared missing. This follows the user's earlier reports at 8, 10, 15, and 16 notes. **Web 501 is not Phone Test PASS and must not be described as resolved.**
- Re-read the live Master Register, `latest.json`, `web-source/index.html`, and `diary-web/index.html`. Web 501 remains live; source and mirror are byte-identical; APK remains 1.0.222 / versionCode 221 and unchanged.
- Confirmed in the live source: `prepareDiaryStorage()` restores the IndexedDB safety snapshot only when the localStorage note value is invalid. If localStorage contains a valid JSON array that is nevertheless incomplete, the current startup path trusts it and replaces the single `latest` safety snapshot with that incomplete array. This is a confirmed recovery gap, but **not yet proven to be the cause of every missing-note incident**.
- Also confirmed: `write(a, requiredIds)` checks that all notes returned by the current in-memory `read()` remain in the proposed save. It does not compare those IDs against an independent durable baseline. Therefore, if a note has already disappeared from both the current read and the single latest backup, this guard cannot detect it.
- No speculative code change or new Web Update has been published in this investigation. Do not ask the user to create more notes for testing; do not clear app data or uninstall the app. Preserve the current live release while designing and testing a recovery-safe storage change. Do not claim that a missing note has been recovered without evidence.
- Safety backup branch: `backup/pre-web501-note-loss-investigation-2026-11-28`. Documentation work branch: `docs/web501-note-loss-investigation-2026-11-28`.
- Next engineering step: design a durable multi-snapshot / integrity-check strategy that distinguishes intentional deletions from unexplained missing records, then test save, edit, delete, restore, startup recovery, and rapid consecutive saves before any release.
- APK remains **My Diary 1.0.222 / versionCode 221**; no APK was built or changed.


## Current release state — 2026-11-28

- Latest published web version: **501** — after a successful note save, the search and category filters are reset and favourites-only mode is exited so the complete saved-note list is shown. **Phone Test pending**; user must confirm older notes remain visible after further saves. Web Update 500 did not resolve the reported symptom and is not marked PASS. APK remains My Diary 1.0.222 / versionCode 221 and is unchanged. — Restores the original Web 497 Sab Notes opening flow: the original Sab Notes trigger stays in its original position and is hidden (not moved) while the list is open. A separate **✕ Band Karein** button appears at the top, styled like Delete Ki Huwi Notes. Tapping it closes the full-screen list. Source and mirror SHA-256 match. **Web 499 Phone Test PASS — user confirmed on 2026-11-28.** APK remains My Diary 1.0.222 / versionCode 221 and is unchanged.
- Web 494 source and mirror are byte-identical. SHA-256: `4b10341190d61606c81c3aecba97d0d346652cdc4beab2ec1461c88ebe37da1c`; `latest.json` declares `webVersion: 494` with the same SHA-256. Phone Test pending.
- Web 481 source and mirror are byte-identical. SHA-256: `a6dc79b385696dd24cd42767db10cffef7bfd733dfd87a9d0a6f92ddeec443c8`; `latest.json` declares `webVersion: 481` with the same SHA-256.
- Web 479 remains the previous known-good release. Its custom category option, save, and edit behavior are **Phone Test PASS — user confirmed on 2026-11-26**.
- Web 478 remains the previous known-good release. It resets header-button Move Mode to OFF whenever the Me menu closes while preserving saved button positions and sizes. **Phone Test PASS — user confirmed on 2026-11-26 after installing APK 1.0.221 over APK 1.0.220 and confirming Check for Updates PASS.**
- Web 477 remains the previous known-good release and rollback target. **Phone Test PASS — Web Update 477 confirmed by the user on 2026-11-26.** The “Button Set Karein” label is now vertically centered; 16px bold size and left alignment remain correct.
- Web 476 history: increased the label from 15px to 16px, retaining bold weight 950 and left alignment. Phone test pending.
- Web 476 source and mirror were byte-identical. SHA-256: `ef234ad7e8b1182bf2368c332e506b3e87c89571e2d92c5010f0261b7900938e`.
- Web 475 history: the label was 15px, left-aligned, with bold weight 950; phone test pending.
- Web 475 source and mirror were byte-identical. Published Web 475 SHA-256: `070d762968501ae0f3a2fd8a57ef0cd7bee7eedb0fbfc3192e8018b1314a4fb0`; its release metadata was published before Web 476.
- **Phone Test PASS — Web Update 473 confirmed by the user on 2026-11-26.** Web 473 removed only the Move Mode instruction text inside Button Set Karein and changed its inner close button label from “Band Karein” to “Band”.
- Web 472 rollback and its user-confirmed Phone Test PASS remain in release history. Web 472 rolled back the Web 471 saved-position reload change and restored the exact Web 470 source content.
- Web 469 added **Button Set Karein** inside the existing Me menu. Web 470 only shortened its move-button label to “Position badalne ke liye”. Web 471's saved-position reload change was rolled back in Web 472; Web 472 used the exact Web 470 source content.
- Recently Deleted fullscreen layout remains isolated: its × button retains the original top-right position and default 36px size even when a custom heading-button layout is saved.
- Latest APK: **versionName 1.0.222**, **versionCode 221**, SHA-256 `df2a558ce528d51ae93277fd09d90f9772f53787a364b8c36cd40faec7bdc174`. It contains the exact published Web Update **486** bundle. **APK 1.0.221 → 1.0.222 in-place upgrade PASS; Check for Update PASS; Phone Test PASS — user confirmed on 2026-11-27.** APK 1.0.222 is now the latest phone-tested release.



## Web Update 501 — show the complete saved-note list after Save — 2026-11-28

- User reported that after saving the 16th note, one earlier note again appeared to be missing; the same symptom had been reported at 8, 10, and 15 notes. Web Update 500 did not resolve the user's phone-reported symptom and is not marked PASS.
- Re-inspection found that the note-list renderer applies the current search query and category filter on every refresh. The Save flow previously retained those filters, so a successful save could refresh the list while older notes remained hidden by a stale filter. The renderer also supports a favourites-only view. This is a confirmed way for saved notes to appear missing from the visible list; it does not by itself prove that every previously reported missing note was physically deleted from storage.
- Web 501 changes only the successful Save path: after storage write succeeds, it clears the search query, resets the category filter to “all”, and exits favourites-only mode before the list is rendered. The saved category on each note is unchanged. No note records are deleted or rewritten by this view reset. No other modules or APK files are changed.
- Regression checks: exact single save-flow replacement; syntax check of the edited JavaScript block; test that search/category/favourites filters are reset only after a successful write; test that a failed write leaves the current filters untouched. Source and mirror must be byte-identical and manifest SHA-256 must match before publication.
- Safety backup branch: `backup/pre-web501-note-list-visibility-2026-11-28`. Backups: `backups/2026-11-28-before-web501-web-source.html`, `backups/2026-11-28-before-web501-diary-web.html`, `backups/2026-11-28-before-web501-latest.json`, and `backups/2026-11-28-before-web501-register.md`.
- Working branch: `fix/web501-note-list-visibility-2026-11-28`.
- **Phone Test pending. Do not mark PASS unless the user confirms all earlier notes remain visible after saving further notes.**
- APK remains My Diary **1.0.222 / versionCode 221**; no APK was built or modified.

## Web Update 495 — Sab Notes full-screen sizing correction — 2026-11-28

- User reported that Web 494 was received by Check for Updates but Sab Notes still opened in its previous non-full-screen presentation on the phone.
- Corrected only the opening/closing presentation of the existing Sab Notes list: the same Diary panel now receives direct full-viewport inline sizing when Sab Notes opens on mobile, so the result does not depend on the `:has()` selector or a late-appended CSS block in Android WebView. Closing Sab Notes, opening Recently Deleted, or closing the Diary clears only these temporary full-screen sizing properties.
- Existing panel/header/list design, saved-note list and order, search, categories, note actions, Recently Deleted behavior, note storage/data, photos, PINs, locks, widgets, reminders, and all other modules are unchanged. No APK was built or modified.
- Source and mirror are byte-identical (Git blob SHA `467c276daa92feeb388c1fa7b88adf9a4d4f506a`). Independently verified UTF-8 SHA-256: `93ebd9e02ed15dbe8f97ea107a106ca699f7bb8a4ce2042f9b52ad5836b31c9f`; `latest.json` declares Web Update **495** with the same hash.
- Safety backup branch: `backup/pre-web495-sab-notes-fullscreen-fix-2026-11-28`. Backups:
  - `backups/2026-11-28-before-web495-sab-notes-fullscreen-web-source.html`
  - `backups/2026-11-28-before-web495-sab-notes-fullscreen-diary-web.html`
  - `backups/2026-11-28-before-web495-sab-notes-fullscreen-latest.json`
  - `backups/2026-11-28-before-web495-sab-notes-fullscreen-register.md`
- Working branch: `fix/web495-sab-notes-fullscreen-2026-11-28`. Source commit: `e6c5d79dcfa4a0d952fab14aca9c06ba14c448a6`; mirror commit: `c23b856856e6734ae1b1456b50545cf1ee22c6e1`; metadata commit: `01c8cee44b9bbf7dfa15ec229d49ffe79feaf5be`.
- **Phone Test pending — do not mark PASS until the user confirms Sab Notes opens edge-to-edge on the phone and the existing design/list/actions remain correct.**
- APK remains **My Diary 1.0.222 / versionCode 221**. No APK was built or modified.

## Web Update 492 — correction: Sab Notes popup presentation only — 2026-11-28

- User reported that Web 491 incorrectly showed the **Delete Ki Huwi Note** button in the Sab Notes popup and that the normal note names/list did not appear as expected. Corrected this immediately.
- Sab Notes must retain its original normal saved-note list and existing note-open/read/edit behavior. This update changes only the popup presentation to full-screen on mobile; the Recently Deleted button is hidden inside the Sab Notes popup. The close control remains available.
- The normal list renderer remains on the non-trash path (`showingTrash=false`); no note data, save/delete logic, note-card click behavior, storage keys, photos, PINs, locks, widgets, reminders, or other modules were changed. Recently Deleted restore/permanent-delete behavior is unchanged. **No APK was built or modified.**
- Full-screen CSS now applies to the two modes independently, and the trash button hide rule is placed after its shared button styling to prevent it being accidentally displayed in Sab Notes.
- Source and mirror are intended to be byte-identical (verify after merge). Web 492 SHA-256: `6ee8043d781ebcd83cb5c7734d6b75452b9b40afd3464c8df3fbb473a116537c`; `latest.json` advertises Web Update **492** with this hash.
- Safety backup branch: `backup/pre-web492-sab-notes-popup-correction-2026-11-28`. Backups:
  - `backups/2026-11-28-before-web492-web-source.html`
  - `backups/2026-11-28-before-web492-diary-web.html`
  - `backups/2026-11-28-before-web492-latest.json`
  - `backups/2026-11-28-before-web492-register.md`
- Working branch: `fix/web492-sab-notes-popup-correction-2026-11-28`. Source blob: `d22708190406376770a0532a4a95aa7415c8f892`; mirror commit: `dd566a3c0e36f00eba06677bcf4ceb5edd35bdfe`; metadata commit: `fae29bb04321f55cfff165922dbf99bd8058467b`.
- Merged to `main` through PR #527; squash merge commit: `56632485856cbdf05dbf0be7fe5c1cb90c978bcb`. Source, mirror, and `latest.json` were re-fetched and verified after merge.
- **Phone Test pending — do not mark PASS until the user confirms that Sab Notes shows all normal saved-note names, opens notes as before, hides the Recently Deleted button, and closes correctly.**

## Web Update 491 — Sab Notes opens the Recently Deleted-style full-screen panel — 2026-11-28

- At the user's approval, changed only the **Me > Sab Notes** opening/closing presentation so it uses the same mobile full-screen panel layout as **Me > Delete Ki Huwi Note**.
- Sab Notes still renders the normal saved-note list; it does not show deleted notes. The full-screen close control reads **✕ Band Karein**. Tapping it returns to the Me menu and restores the Sab Notes button to its original location. Android Back / Escape / the Diary overlay close continue to close the full Diary overlay.
- The existing Recently Deleted button and its restore/permanent-delete actions were not changed. No note data, save/delete logic, storage keys, photos, PINs, locks, widgets, reminders, or other modules were changed. **No APK was built or modified.**
- `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `ac72a972cc8ce96fcee0ca7af67589c8ead54aa7`). Independently computed UTF-8 SHA-256: `cc230ac4d50df2a11a47105be331761a515d20cc4db1a197f6d56c306c2aad2b`; `latest.json` advertises Web Update **491** with this exact hash.
- Safety backup branch: `backup/pre-web491-all-notes-popup-2026-11-28`. Backups:
  - `backups/2026-11-28-before-web491-all-notes-popup-web-source.html`
  - `backups/2026-11-28-before-web491-all-notes-popup-diary-web.html`
  - `backups/2026-11-28-before-web491-all-notes-popup-latest.json`
  - `backups/2026-11-28-before-web491-all-notes-popup-register.md`
- Working branch: `fix/web491-all-notes-popup-2026-11-28`. Source commit: `fd26703e5f5b5cba892b7b211652afd73ec06b16`; mirror commit: `8753027916840c62d1625a408aee88dce7902dc8`; metadata commit: `9b930279078e31accde4f72782c4253a1a2b1b12`.
- Merged to `main` through PR #526; squash merge commit: `9044ff493e3fc377bf7aa995f8cbec326aa72fe9`. Live source, mirror, `latest.json`, and Register were re-fetched and verified after merge.
- Existing APK metadata remains **My Diary 1.0.222 / versionCode 221**, APK SHA-256 `df2a558ce528d51ae93277fd09d90f9772f53787a364b8c36cd40faec7bdc174`. No APK build or signing change.
- **Phone Test pending — do not mark PASS until the user confirms that Sab Notes opens and closes correctly on the phone and still shows normal saved notes.**

## Web Update 490 — rollback to the exact phone-tested Web Update 486 bundle — 2026-11-28

- At the user's request, restored the exact Web Update 486 HTML rather than trying further changes to the New Note saved-list scrolling issue. Web Updates 487, 488, and 489 are superseded and are no longer part of the active bundle; their historical records and backups remain intact.
- Restored `web-source/index.html` from verified Web 486 source commit `7c455981ddf1fda5d71702f12252561f628d179f` and `diary-web/index.html` from verified Web 486 mirror commit `2b90462da541c25cc04f1c32e81dad6a238445ca`. Both files are byte-identical (Git blob SHA `b1674e673f6ee9a5bb25028a197031a3ed82f6c8`) and have the previously verified SHA-256 `99200a1baaea4241e2231c62650b0a85108006e11c26fe2cf24a9d45bc89885d`.
- Published rollback under monotonically increasing Web Update **490** so Check for Updates can detect it as a new update; `latest.json` points to the restored Web 486 content and matching SHA-256. APK metadata remains My Diary **1.0.222 / versionCode 221**, APK SHA-256 unchanged. No APK was built or modified.
- Safety backup branch: `backup/pre-web490-rollback-2026-11-28`. Working branch: `rollback/web486-as-490-2026-11-28`.
- This is a source/manifest rollback only. **Phone Test PASS — user confirmed on 2026-11-28.** The user confirmed Web Update 490 through Check for Updates and phone testing; this closes the pending device verification. Register-only change; no app source, update bundle, metadata, or APK was changed.

## Web Update 489 — New Note saved-list touch scrolling correction — 2026-11-28

- Re-checked the live source and Master Register after the user reported that Web 488 changed the visible count from seven to eight, but the remaining saved notes still could not be reached.
- Confirmed that `read()` returns all valid saved-note records and `renderList()` iterates every matching note; there is no seven- or eight-note cap, slice, or deletion in the saved-list rendering path.
- Corrected the actual mobile scrolling setup: `#diaryMyNotesList` now has a definite bounded height (`45dvh`), `min-height:0`, and explicit `overflow-y:scroll` / `overflow-x:hidden`. The Diary body's pull-to-refresh touch-start handler now ignores gestures that begin inside the saved-note list, so the list owns its swipe gesture.
- Scoped changes only to the saved New Note list's scroll CSS and the Diary body's pull-to-refresh touch-start guard. No note data, save/delete logic, local-storage keys, photos, PIN/lock behavior, or other modules changed. No APK was built or modified.
- `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `f45cc720b71310d7855127f9fd2994bb4fac1263`). Independently verified UTF-8 SHA-256: `acc1e98874913f134a2cec7f1695794639978934fce9e95d574fe64b617e39de`; `latest.json` declares Web Update **489** with the same hash. SHA implementation checked against the standard `abc` vector and the Web 488 backup hash.
- Safety backup branch: `backup/pre-web489-note-scroll-touch-2026-11-28`. Backups:
  - `backups/2026-11-28-before-web489-note-scroll-touch-web-source.html`
  - `backups/2026-11-28-before-web489-note-scroll-touch-diary-web.html`
  - `backups/2026-11-28-before-web489-note-scroll-touch-latest.json`
  - `backups/2026-11-28-before-web489-note-scroll-touch-register.md`
- Working branch: `fix/web489-note-scroll-touch-2026-11-28`. Source commit: `b909f1f23f2f9fc4e7ad97dfb433c059b3d50131`; mirror commit: `d7683a190dbbc4d635a2ba8ddddd6a1ff5702c8f`.
- Published to `main` through PR #524; squash merge commit `85d225468b9d012e8a47773e2a1c730d849fd295`. Live source, mirror, Web 489 metadata SHA-256, and Master Register were re-fetched and verified after merge.
- **Phone Test pending — do not mark PASS until the user confirms that saved notes beyond the first eight can be reached by swiping inside the saved-note list.**
- APK metadata remains **My Diary 1.0.222 / versionCode 221**; no APK was built or changed.

## Web Update 488 — New Note saved-list independent scrolling — 2026-11-28

- User reported that Web Update 487 did not resolve the phone issue: only seven saved notes appeared and the list would not scroll. Re-inspection confirmed that `renderList()` iterates over all matching saved notes and contains no seven-note cap or truncation.
- Web 487's body-scroll rule was present in the live source, but did not solve the user's actual phone behavior. This update gives `#diaryMyNotesList` its own bounded vertical scroll area with `overflow-y:auto`, touch vertical panning, momentum scrolling, and contained overscroll. The user can swipe directly within the saved-note list.
- CSS-only change to the saved-note list rule in `web-source/index.html` and `diary-web/index.html`. No JavaScript, save/delete logic, local-storage keys, note data, photos, PIN/lock behavior, or other modules changed. No APK created.
- Source and mirror are byte-identical (Git blob SHA `3d4f888bb29f06d7f772ce91026c5bc53191f813`). Independently calculated UTF-8 SHA-256: `1547b3344fa3f26b3382b0b3811ba994873f7b365f693f248b28dc449f8b4ec0`; `latest.json` declares Web 488 with this exact hash. SHA implementation verified against the standard `abc` test vector.
- Backups on `backup/pre-web488-note-list-scroll-2026-11-28`:
  - `backups/2026-11-28-before-web488-note-list-scroll-web-source.html`
  - `backups/2026-11-28-before-web488-note-list-scroll-diary-web.html`
  - `backups/2026-11-28-before-web488-note-list-scroll-latest.json`
  - `backups/2026-11-28-before-web488-note-list-scroll-register.md`
- Working branch: `fix/web488-note-list-scroll-2026-11-28`. Source commit `444e6564703b3ec88b0d3ee873787cac9a29a853`; mirror commit `1d54a1089f06eceed6b084037fb3c925be43e633`.
- Published to `main` through PR #523; squash merge commit `18b78eea3c8b5d7e8bc4d14e196927fc330b4774`. Live source, mirror, metadata SHA-256, Web 488 version, and Master Register were re-fetched and verified after merge.
- **Phone Test pending — do not mark PASS until the user confirms that notes beyond the first seven can be reached by swiping inside the saved-note list.**
- Existing APK metadata remains unchanged: My Diary 1.0.222 / versionCode 221. No APK was built or modified.

## Web Update 487 — saved New Note list scrolling — 2026-11-28

- Fixed only the saved-notes scroll area in My Diary. The scroll body is a flex child inside the height-limited Diary panel; it now has `flex:1 1 auto` and `min-height:0`, allowing it to shrink and scroll instead of being clipped after the first visible notes.
- No JavaScript, note-saving/deleting logic, local-storage keys, note data, PIN/lock logic, photos, buttons, or other modules were changed. No notes are deleted or capped by this fix.
- `web-source/index.html` and `diary-web/index.html` are byte-identical; Git blob SHA: `be6dca993f157a24eabde30226fee26cb4582838`. Independently verified UTF-8 SHA-256: `dabba9033041e6eb78876e388986da7833076bdc5034c0f68da41f3af45b4514`; `latest.json` advertises Web Update **487** with the same hash.
- Safety backup branch: `backup/pre-web487-note-scroll-2026-11-28`. Pre-edit backups: `backups/2026-11-28-before-note-scroll-web-source-index.html`, `backups/2026-11-28-before-note-scroll-diary-web-index.html`, `backups/2026-11-28-before-note-scroll-latest.json`, and `backups/2026-11-28-before-note-scroll-PROJECT_MAP_AND_SECRETS_REGISTER.md`.
- Work branch: `fix/web487-note-scroll-2026-11-28`. Source commit: `fe5bb6fe0f27954c58b939ccad16c9378e8b2909`; mirror commit: `281ec033d9c0ac41592697f3dee630dcf15f82df`. Metadata and Register commits are recorded in the branch history.
- Main publication commits: source `4f85ed44e09a19cfb673e4896a8945ba3e2c30f9`; mirror `94c6c556afba158a3d9933e7df3335ee8c01571f`; `latest.json` `485e8af37dc61958101c8a37e01392fda080bcf6`.
- Web-only update; no APK was built or changed. Delivery is through the app's **Check for Updates**. **Phone Test pending** until the user confirms scrolling works on the phone.

## Restored APK 1.0.222 / Web Update 486 — post-restore phone test — 2026-11-27

- After restoring the previously user-confirmed PASS release state (APK **1.0.222**, versionCode **221**, Web Update **486**), the user performed a fresh device check and confirmed: **Phone Test PASS — user confirmed on 2026-11-27**.
- This confirmation applies to the restored APK 1.0.222 + Web 486 state. Web Update 487 and the later recovery-build changes remain excluded from the active release. The safety backup branch and historical commits are retained.
- No app source, APK, release metadata, or Web bundle was changed for this confirmation; this is a Register-only record.
- Register backup created before editing: `backups/2026-11-27-before-restored-1.0.222-phone-test-pass-register-update.md`.

## APK 1.0.222 — cumulative Web Update 486 bundle — 2026-11-27

- Built **My Diary 1.0.222**, **versionCode 221**, package `com.personal.diaryapp`, as an in-place upgrade target for the phone-tested 1.0.221 / versionCode 220 release.
- The APK embeds the exact currently published `web-source/index.html` for **Web Update 486**, not the older Web 478 bundle. Therefore it includes all retained published Web Updates **479–486** on top of the 1.0.221 baseline. Rolled-back Web 471 behavior remains excluded.
- Exact embedded Web source and mirror are byte-identical: Git blob SHA `b1674e673f6ee9a5bb25028a197031a3ed82f6c8`; verified Web SHA-256 `99200a1baaea4241e2231c62650b0a85108006e11c26fe2cf24a9d45bc89885d`. Build guards specifically verified Web 483's Photo-only Gradient removal and Web 486's Me-button box-size slider implementation.
- APK SHA-256: `df2a558ce528d51ae93277fd09d90f9772f53787a364b8c36cd40faec7bdc174`. Published as both `My-Diary.apk` and `My-Diary-1.0.222.apk` (same Git blob SHA `b66486f2579fe6b8d8607f44d19e7031c91b39f1`; 2,105,922 bytes).
- Signing readiness and keystore validation PASS. The signed APK passed the workflow's exact previously approved signing-certificate SHA-256 fingerprint check: `23:A4:E9:3F:3C:79:11:DC:E1:83:89:EA:58:35:48:70:0C:6A:D6:A3:75:97:07:F1:CD:22:2D:07:E2:40:8B:5A`. This preserves the same signing identity as APK 1.0.221.
- Verification: original Android project verification PASS; exact Web 486 source/hash/mirror guard PASS; version/package/feed guard PASS; debug build PASS; signed Release build PASS; signing fingerprint check PASS; publication PASS; signed APK artifact upload PASS; translation audit upload PASS.
- GitHub Actions build run 582: https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/45968165096 — completed **success**. APK publication commit: `cd984f1b6485b024c1a8687a9468cdb020dcc6cc`. Build workflow preparation commit: `8ed85b8173eafd5603542c936de1c1b55380f5e5`. Safety backup branch: `backup/pre-apk-1.0.222-2026-11-27`.
- **Phone installation / upgrade test: PASS — user confirmed on 2026-11-27.** The user installed APK 1.0.222 over APK 1.0.221; in-place upgrade PASS, Check for Update PASS, and Phone Test PASS. This confirms the user's requested three checks. APK 1.0.222 is now the latest phone-tested release.


## APK 1.0.222 — user phone-test confirmation — 2026-11-27

- **In-place upgrade:** APK **1.0.222 installed over APK 1.0.221 — PASS**.
- **Check for Update:** **PASS**.
- **Phone Test:** **PASS — user confirmed on 2026-11-27**.
- Result: all three user-reported checks passed. The previously pending phone verification for APK 1.0.222 is now closed. Preserve the existing build/source/signing audit details in the release section above; no app source or APK was changed as part of this Register-only update.
- Register safety backup created before editing: `backups/2026-11-27-before-apk-1.0.222-phone-test-pass-register-update.md`.

## Web Update 486 — resize the Me button itself, not its text — 2026-11-26

- Corrected the previous interpretation: the size slider must change the **actual Me button box**, not the text size. The Me label stays at its original 13px; the button width, height, min-width, max-width, min-height, and max-height now scale together from 75% to 160%.
- At 100%, the button remains the original 36×36px. Its existing appearance, label, colour, 3D styling, and action are retained. The × button, position behavior, and all other controls/functions were not changed.
- Updated `web-source/index.html` and `diary-web/index.html`; both are byte-identical with Git blob SHA `b1674e673f6ee9a5bb25028a197031a3ed82f6c8`.
- `latest.json` declares **webVersion 486** and verified Web SHA-256 `99200a1baaea4241e2231c62650b0a85108006e11c26fe2cf24a9d45bc89885d`. This matches the current source and mirror (both Git blob SHA `b1674e673f6ee9a5bb25028a197031a3ed82f6c8`). The earlier Register SHA `964ade81...` was stale and is corrected here. At Web 486 publication, APK was still **1.0.221 / versionCode 220**; APK 1.0.222 subsequently bundled this exact Web 486 source (see the APK 1.0.222 section below).
- Commits: source `7c455981ddf1fda5d71702f12252561f628d179f`; mirror `2b90462da541c25cc04f1c32e81dad6a238445ca`; metadata `7a4348ee858ec94a70083aa9d4c7e450d963b981`.
- Delivery is through Check for Updates. **Phone Test PASS — user confirmed on 2026-11-27.**

## Web Update 485 — preserve Me button's original size and restore slider — 2026-11-26

- Corrected the Web 484 visual regression: the Diary Me button keeps its original **36×36px outer box at 100%**. The six 36px width/height declarations are restored as normal CSS declarations (not `!important`), so they preserve the default box without blocking the existing JavaScript size control.
- The existing Me-button slider code remains unchanged: it still adjusts the Me button's font size and padding from 75% to 160%. No change was made to any other button, control, position behavior, or feature.
- Updated `web-source/index.html` and `diary-web/index.html`; both now have identical Git blob SHA `baedd8d22fb0632866b5c21b78afed080943d8d9` (byte-identical).
- `latest.json` now declares **webVersion 485** and Web SHA-256 `b0a83f776187d4d58a6f0aecc40d093f633da3d3f5307e48770c7eaf6b6a3c36`. APK remains **1.0.221 / versionCode 220**; no APK was built or changed.
- Commits: source `12c82cf8e92f05aeb4b71e8dd69175a700d75326`; mirror `278c6e2a0f122088aab12bbee0ff936533629054`; metadata `406f92a7a222afb8d93701eb06c24ffa0479a079`.
- Repository and metadata updated for Check for Updates. **Phone Test pending**; do not mark PASS until the user confirms.

## Web Update 484 — restore Diary Me button size slider — 2026-11-26

- Confirmed the exact regression in live source: `diary-me-button-36px` CSS applied fixed `width`, `min/max-width`, `height`, `min/max-height`, `padding`, and `font-size` with `!important`. This overrode the existing `setupDiaryHeaderButtonLayout()` JavaScript that scales the Me button's font size and padding when the size slider changes.
- Removed only those fixed sizing declarations from the Me button CSS. Kept flex alignment, box sizing, line height, and nowrap styling. Existing slider logic and its 75%–160% range are unchanged. The × button logic and the **Position badalne ke liye** action are untouched.
- Source and mirror are byte-identical. Git blob SHA: `6da54f114619082b21ec0a905c849d204837848e`. Verified UTF-8 SHA-256: `4d0eb125e0e1314c571fba2949278574f496855939fc9bed86081cd2f99afafc`. `latest.json` declares `webVersion: 484` with the same SHA-256; APK metadata remains version 1.0.221 / versionCode 220, unchanged.
- Backups: `backups/2026-11-26-before-me-size-slider-fix-web-source-index.html`, `backups/2026-11-26-before-me-size-slider-fix-diary-web-index.html`, `backups/2026-11-26-before-me-size-slider-fix-docs-PROJECT_MAP_AND_SECRETS_REGISTER.md`, and `backups/2026-11-26-before-me-size-slider-fix-latest.json`.
- Source commit: `562e67d53de78f15388e5ec843b84bd8f15f925c`; mirror commit: `60346b206d112782b2d3957f6553a0c426a19112` (the source/mirror update is byte-identical); metadata commit: `a5a5a69acc98451fddb5611f37b34e2497ca51f3`.
- No APK created. Delivery is through the app's **Check for Updates**. Repository/metadata verification PASS; **Phone Test pending** until user confirms.

## Web Update 483 — remove Gradient option only from Photo Lagayein — 2026-11-26

- In `attachDiaryColourChooser`, the 🌈 Do Rang (Gradient) button is now appended only when `kind !== 'Photo'`. Therefore it is hidden only in the 🖼️ Photo Lagayein chooser.
- The Note Cover Photo and Details Image chooser paths still show the existing Gradient option. The Photo chooser's image-selection behavior and all other existing options/behavior are unchanged. No other screens, settings, saved data, or app functions were changed.
- Source and mirror are byte-identical; both Git blob SHA values: `cc979a16999f836ca66d54a27a80818c6b43bae5`. Verified Web 483 SHA-256: `ff59e34c068dc0481b594813c39a68a3ef4f0db157e1b9f04d09105126e387ec`. Live `latest.json` now declares `webVersion: 483` and the same SHA-256.
- Backups made before editing: `backups/web-source-before-photo-gradient-removal-2026-11-26.html` and `backups/PROJECT_MAP_AND_SECRETS_REGISTER-before-photo-gradient-removal-2026-11-26.md`.
- Source commit: `038f9ff5beb585e9c6d3b0bf95878ea5a4a59651`; mirror commit: `40eca9660de6e66dc2761f3f12acdc49b5141f17`; metadata commit: `bb3162f7f1f2d13a38109309b4b6e74c2a8af312`.
- No APK created. Delivery is through the app's Check for Updates. **Phone Test PASS — user confirmed on 2026-11-26.**

## APK 1.0.220 to 1.0.221 included-work audit — 2026-11-26

- Compared the exact 1.0.220 publication commit `f8e59e4501` (baseline metadata: Web 466) against the 1.0.221 build/publication. The 1.0.221 workflow embeds the exact current `web-source/index.html` advertised by live `latest.json`: Web 478, not the older Web 466 bundle.
- Therefore the cumulative, retained Web changes after the 1.0.220 baseline are present in 1.0.221: Web 467 Calendar/Smart Reminder saved-entry AM/PM display; Web 468 header-button position/size controls; Web 469 Button Set Karein integration and independent Recently Deleted close-button behavior; Web 470 move-label wording; Web 472's verified rollback to Web 470 behavior; Web 473 move-hint/close-label cleanup; Web 474–477 Button Set Karein label sizing, boldness, alignment and vertical centering; and Web 478 resetting Move Mode OFF when the Me menu closes while preserving saved positions/sizes.
- Important exclusions: the Web 471 saved-position auto-restore behavior was explicitly rolled back by Web 472 and is not included. The temporary My Documents back-arrow alignment experiments before the rollback to Web 467 were also not retained in the final Web 478 source. These are not silently counted as included features.
- Native updater comparison: the only post-1.0.220 Android updater code change in this release is the Web downloader's explicit `Accept-Encoding: identity` header to prevent compressed-transfer bytes from causing SHA-256 mismatch. The existing native updater behavior, including keeping the Me menu open after Update Check refresh, was already present before the 1.0.220 baseline.
- Result: **all retained/published Check for Updates work after APK 1.0.220 is included in APK 1.0.221's Web 478 bundle**, plus the native SHA transport fix. Rolled-back experiments are excluded. **User confirmed Phone Test PASS on 2026-11-26** after installing APK 1.0.221 over 1.0.220 and confirming Check for Updates PASS.

## Handover summary for next task — APK 1.0.221

- **Web Update 478 — Move Mode fix:** whenever the Me menu closes (outside tap or navigation to Calendar notes, Private Locker, Documents/Memories, or another feature page), header-button Move Mode resets to OFF. Saved button positions and sizes remain unchanged. **Phone Test PASS.**
- **Native updater SHA-256 fix:** Web bundle downloader requests `Accept-Encoding: identity` so the downloaded bytes match the published SHA-256. **Phone Test PASS** through successful Check for Updates.
- **APK 1.0.221 / versionCode 220:** installed over APK 1.0.220; Check for Updates PASS; both fixes above are included. **Phone Test PASS — user confirmed 2026-11-26.**
- Next task must be added below this completed release history; do not reopen or alter these PASS items unless a new issue is reported.

## Permanent release safety rule — SHA-256 verification (effective 2026-11-26)

For every future Web Update, complete these checks before publishing. Never type or reuse a guessed or stale checksum:

1. Read the current Master Register, live `latest.json`, actual source HTML, mirror HTML, and latest successful release before editing.
2. Make only the requested change and create a dated backup before risky edits.
3. Calculate SHA-256 directly from the exact final UTF-8 file bytes using a trusted SHA-256 implementation.
4. Confirm source HTML and mirror HTML are byte-identical, then independently calculate and compare both SHA-256 values.
5. Set `latest.json` `webVersion` and `webSha256` to the verified version and exact calculated hash. The metadata hash must equal both source and mirror hashes.
6. After committing, re-fetch the published source, mirror, and `latest.json` from `main`; recalculate/compare hashes and confirm live metadata matches the published files.
7. If any comparison fails, stop. Do not publish or report the update as ready; correct the mismatch first.
8. Record the verified version, hashes, backup, and commit in this register. Keep repository verification and phone testing separate; mark Phone Test PASS only after the user confirms the update on their device.

This is a mandatory release gate for every future web update. APK creation is not required for a web-only update unless the user explicitly asks.

## Web Update 482 — Diary Me button 36 × 36 px — 2026-11-26

- Set only `#diaryDiaryMeBtn` to a fixed 36 × 36 px border-box, matching the Diary heading × button's 36 × 36 px outer dimensions.
- Kept the “Me” label at 13 px, centered with no internal padding; its text is not reduced or hidden. Existing gold/purple 3D styling, position/move controls, and click behavior remain unchanged.
- No other UI, data, or app behavior changed. No APK created; delivery is through Check for Updates.
- Source and mirror are byte-identical. Web 482 SHA-256: `fa46ca5d31ac99632c5da07ebbc884915e86e816be94a12c5d4641aaffdb8453`; `latest.json` declares `webVersion: 482` with the same SHA-256.
- Backup: `backups/web-source-index-before-me-button-36px-2026-11-26.html`.
- **Phone Test PASS — user confirmed on 2026-11-26.**

- **Web 482 SHA-256 correction — 2026-11-26:** Repeated phone SHA mismatch was traced to stale/wrong `latest.json` checksum, not the APK downloader. Independently hashed the exact UTF-8 bytes from `web-source/index.html`; SHA-256 is `fa46ca5d31ac99632c5da07ebbc884915e86e816be94a12c5d4641aaffdb8453`. Confirmed `diary-web/index.html` is byte-identical and has the same hash. The calculated Git blob SHA also matches GitHub's blob SHA, confirming the bytes used for the hash. Updated only `latest.json` `webSha256` to the verified value; APK was not built. **Phone Test PASS — user confirmed on 2026-11-26 after the SHA-256 metadata correction.**

## Web Update 481 — Personal Calendar date/time badges inline fit — 2026-11-26

- Adjusted only the Calendar saved-entry badge spacing: compact padding, font size, and gaps allow a short custom category such as “Dawat”, date, and time to remain together on the same line whenever they fit. Wrapping remains available when the row genuinely has insufficient width.
- No changes to saved entries, category values, date/time data, editing, or reminder behavior. No APK created; delivery is through Check for Updates.
- Source and mirror are byte-identical. Web 481 SHA-256: `a6dc79b385696dd24cd42767db10cffef7bfd733dfd87a9d0a6f92ddeec443c8`.
- Backup: `backups/web-source-index-before-calendar-badge-inline-2026-11-26.html`.
- **Phone Test PASS — user confirmed on 2026-11-26.** The user verified that the compact category/date/time badges now stay together when there is room and wrap when needed.

## Web Update 480 — Personal Calendar category badge wrapping — 2026-11-26

- Changed only the Personal Calendar saved-entry category badge layout: its width follows the category label; when the current line has insufficient room, the whole badge wraps to the next line. If enough room exists, it stays on the same line.
- Existing Birthday, Anniversary, Zaroori Din, and Custom labels, date/time badges, saved entries, editing, and reminder behavior are unchanged. No APK was created; this is delivered through Check for Updates.
- Web source and mirror are byte-identical. Published Web Update metadata: **480**; SHA-256: `876419a6c19ed734663b3c8b9bf651669bb320c73aee9f0a5c5f03b04c5a9355`.
- Backup before editing: `backups/web-source-index-before-calendar-badge-wrap-2026-11-26.html`.
- **Phone Test pending — awaiting user confirmation.**

## Web Update 479 — Personal Calendar custom category — 2026-11-26

- Added **✍️ Apni Kism (Custom)** as a fourth Personal Calendar type. Selecting it reveals a required category-name field; the saved Calendar badge displays the user's own category and editing restores it.
- Existing Birthday, Anniversary, and Zaroori Din options and previously saved Calendar records remain unchanged. Custom category is stored separately as `customType`; existing reminder, repeat, alarm, date, and details fields are preserved.
- Web source and mirror are kept byte-identical. Published Web Update metadata: **479**; SHA-256: `4c3c41e8876c3915210d315fb97b4fef18c19ed81245789e00bb6fb55c34e472`.
- Backup before editing: `backups/web-source-index-before-calendar-custom-category-2026-11-26.html`.
- **Phone Test PASS — user confirmed on 2026-11-26.** Personal Calendar custom category option, saving, and editing were phone-tested and passed.

## Web 478 SHA mismatch investigation — 2026-11-26

- User reported that Web Update 478 repeatedly fails in Check for Updates with a SHA-256 mismatch. **Resolved and Phone Test PASS on 2026-11-26:** user confirmed APK 1.0.221 installed over 1.0.220 and Check for Updates passed.
- Verified current `web-source/index.html` and `diary-web/index.html` are now byte-identical; latest.json advertises Web 478 and the same source SHA-256.
- Found the prior Android build workflow was stale: it still required Web Update 466 and the old APK baseline, and a previous build attempt failed because the source/mirror were temporarily out of sync.
- Backups created before the updater/release-workflow change:
  - `backups/add_online_diary_updates-before-web-identity-1.0.221-2026-11-26.py`
  - `backups/build-diary-from-zip-before-web-identity-1.0.221-2026-11-26.yml`
  - `backups/PROJECT_MAP_AND_SECRETS_REGISTER-before-web-identity-1.0.221-2026-11-26.md`
- Commit `e3b3e13dc82e795ad20896276c5426a155c7df0f` adds an explicit `Accept-Encoding: identity` request header to the Web bundle downloader and updates the guarded signed build pipeline for My Diary 1.0.221 / versionCode 220, based on installed 1.0.220 / code 219 and Web 478. The delivered APK also includes Web 478's Move Mode fix: closing the Me menu (outside tap or navigation) automatically turns Move Mode OFF without changing saved button positions or sizes.
- GitHub Actions build run **45814673042** completed with **SUCCESS**. Signing keystore/alias validation, debug build, signed Release build, release verification/publication, signed APK upload, and APK upload all passed. The run published My Diary **1.0.221 / versionCode 220** to live latest.json with Web Update **478**. APK SHA-256: `20b3529674dc4a3375c480ca454b06113d67314f48f404d30bc6e7747591cf35`; Web HTML SHA-256: `04374ed939422483b0b832f95e442ddba530b90aa5bc7501460c515d11dd7530`. Update is available through the app's **Check for Updates**; no separate APK delivery. **Phone Test PASS confirmed by user on 2026-11-26**; do not leave this release marked pending.
- Delivery preference unchanged: publish only through the app's Check for Updates; do not send a separate APK file. **Phone Test PASS confirmed by user on 2026-11-26.**

## Project boundary — IMPORTANT

- This repository is the single home for **My Diary** project files, release automation, update metadata, and Diary documentation.
- Repository: `amuazzinxyz-ops/My-Diary-Updates`
- Branch: `main`
- Keep MUAZZIN website/app files, workflows, credentials, and deployments separate.
- Never create a second copy of an existing Diary workflow, project archive, signing key, or release setup without first checking this register and the actual repository.
- Before every future Diary task: read this register, then inspect the current files/workflows and latest commits. Update this register when anything moves or changes.

## Where Diary project items live

| Item | Repository location | Purpose / instruction |
|---|---|---|
| Android project archive | `Diary-Android-Project-v13 (6).zip` | Existing Diary Android project source archive. Inspect before creating or replacing a project. |
| Build from project ZIP workflow | `.github/workflows/build-diary-from-zip.yml` | Diary Android build workflow; expects the four signing secrets listed below for signed release builds. |
| Publish/update workflow | `.github/workflows/publish-diary-update.yml` | Diary release/update publishing automation. Inspect before changing release behavior. |
| APK release file (older filename) | `My-Diary.apk` | Existing APK file. Check version/signature before replacing. |
| APK release file (newer upload name) | `My-Diary.apk.apk` | Uploaded candidate for v1.0.90; double extension is accidental/undesirable. Do not delete until latest.json is safely corrected and release file is verified. |
| Update metadata | `latest.json` | App's update-check metadata. Its APK URL, version, and SHA-256 must match the actual published APK. |
| Project assets | `assets/` | Diary-only assets. Inspect before adding duplicates. |
| Build/helper scripts | `scripts/` | Diary-only helper scripts. Inspect before creating duplicates. |
| Project documentation | `docs/` | Audits and handover notes. Add future project maps, test reports, and release notes here. |
| Main repository instructions | `README.md` | Project boundary, release requirements, and links to handover docs. Keep it current. |

## Four Android signing secrets — repository Actions secrets

These are **GitHub repository secrets**, not folders and not files in the repository. Never put their values in a commit, README, issue, log, chat, or plain-text documentation.

Required names:

1. `DIARY_KEYSTORE_BASE64`
2. `DIARY_KEY_ALIAS`
3. `DIARY_KEY_PASSWORD`
4. `DIARY_STORE_PASSWORD`

Required final location:  
`amuazzinxyz-ops/My-Diary-Updates` → Settings → Secrets and variables → Actions.

Migration status at last check (2026-11-06):
- The My-Diary-Updates build workflow reported the signing secrets were missing; signed release steps were skipped.
- The four existing secrets were reported to be present in `Muazzin-New`.
- Therefore, **do not delete the four secrets from Muazzin-New yet**.
- Transfer the exact existing values into the four names above in My-Diary-Updates. Do not generate a new keystore or change alias/passwords.
- Then run a signed release build and verify that the signing certificate fingerprint matches the trusted existing Diary certificate:
  `23A4E93F3C7911DCE18389EA583548700C6AD6A3759707F1CD222D07E2408B5A`
- Only after the Diary repository has a successful signed build and the certificate match is verified may the four old secrets be deleted from Muazzin-New.
- The connected GitHub integration used for this work can inspect repository files/workflows but cannot read or write GitHub Secrets. Never claim the secret transfer is complete unless a verified workflow run proves it.

## Known app identity and release safety

- Android package: `com.personal.diaryapp`
- Last user-confirmed installed app: versionName `1.0.90`, versionCode `90`.
- Trusted signing certificate fingerprint: `23A4E93F3C7911DCE18389EA583548700C6AD6A3759707F1CD222D07E2408B5A`.
- Preserve the same signing certificate for all future in-place app updates. Never ask the user to uninstall the installed app as a routine update step.
- Never publish a release until package, version, signature, checksum, metadata URL, and install/update behavior are checked.

## Known release metadata caution

At the last inspection, `latest.json` pointed to `My-Diary.apk.apk` for version 1.0.90, while the repository also contained `My-Diary.apk` (older v1.0.89 file). The double extension and the metadata/file alignment need a deliberate cleanup. Do not delete either APK or change latest.json casually; first verify which exact APK is published and update the metadata consistently.

## Next actions, in safe order

1. Transfer the same four existing signing secret values into My-Diary-Updates Actions secrets.
2. Run the Diary build workflow and verify successful signed release + trusted certificate fingerprint.
3. Verify the release APK checksum and ensure latest.json points to the correct APK filename/version.
4. Test update detection/install on the user's Android device when a new release is available.
5. Only then remove the four Diary secrets and any Diary-only temporary workflow/branch from Muazzin-New, after confirming no Diary workflow there is still needed.
6. Keep MUAZZIN main website/app repository and deployment untouched.

## Rule for future assistants

The user has repeatedly requested strict separation: **MUAZZIN path separate; My Diary path separate.** Start by reading this register and inspecting the existing Diary repository. Reuse what is already here. Do not ask the user to re-upload or recreate something that already exists. Do not claim an action was completed unless the repository/workflow/device evidence confirms it.


## Web Update 496 — Sab Notes measured mobile viewport sizing — 2026-11-28

- Follow-up to Web 495 after the user confirmed the Sab Notes panel still did not visually reach the top and bottom edges on the phone.
- Changed only the outer sizing helper for the existing Sab Notes view. It now measures the actual device viewport and applies pixel-based width/height to the existing panel and overlay, with mobile detection that also recognizes touch devices and Android WebView. This avoids relying on inconsistent CSS viewport-unit handling.
- Sab Notes keeps its own existing header, list placement, note order, search, categories, note actions, and close behavior. It does not borrow the Recently Deleted inner layout. No note data, photos, PINs, locks, widgets, reminders, other modules, or APK files were changed.
- Source and mirror are byte-identical (verify after merge). UTF-8 SHA-256: `93ebd9e02ed15dbe8f97ea107a106ca699f7bb8a4ce2042f9b52ad5836b31c9f`; `latest.json` declares Web Update **496** with the same hash.
- Safety backup branch: `backup/pre-web496-sab-notes-viewport-fix-2026-11-28`. Backups: `backups/2026-11-28-before-web496-sab-notes-viewport-web-source.html`, `backups/2026-11-28-before-web496-sab-notes-viewport-diary-web.html`, `backups/2026-11-28-before-web496-sab-notes-viewport-latest.json`, and `backups/2026-11-28-before-web496-sab-notes-viewport-register.md`.
- Working branch: `fix/web496-sab-notes-viewport-fix-2026-11-28`.
- **Phone Test pending — do not mark PASS until the user confirms Sab Notes fills the phone screen from top to bottom and the existing design/list/actions remain correct.**
- APK remains **My Diary 1.0.222 / versionCode 221**. No APK was built or modified.


## Web Update 497 — Sab Notes list opens from top — 2026-11-28

- Root cause found after Web 496 phone test failed: the All Notes button was revealing the list at the end of the scrollable Diary body, after the editor, backup controls, and button. Changing only the outer panel dimensions could not move the list upward.
- Corrected only the Sab Notes All Notes open/close flow: on opening, the existing list is moved immediately after the existing search field at the top of the body; the body fills the remaining full-screen panel height. On closing, the list returns to its original position after the All Notes button. The render/search logic now preserves the top position while All Notes is open.
- Existing note card design, note order, search, categories, editor controls, saved data, and other modules are unchanged. No changes to Recently Deleted behaviour, PINs, locks, photos, reminders, widgets, or APK.
- Source and mirror are byte-identical. UTF-8 SHA-256: `2672e86c0be026d332cfa2abbbe499c3e7514203d0b9a942615e78be23834e0d`; `latest.json` declares Web Update **497** with the same hash.
- Safety backup branch: `backup/pre-web497-sab-notes-list-position-2026-11-28`. Backups: `backups/2026-11-28-before-web497-sab-notes-list-web-source.html`, `backups/2026-11-28-before-web497-sab-notes-list-diary-web.html`, `backups/2026-11-28-before-web497-sab-notes-list-latest.json`, and `backups/2026-11-28-before-web497-sab-notes-list-register.md`.
- Working branch: `fix/web497-sab-notes-list-position-2026-11-28`.
- **Phone Test pending — do not mark PASS until the user confirms Sab Notes opens from the top and fills the screen, with the existing design and controls intact.**
- APK remains **My Diary 1.0.222 / versionCode 221**. No APK was built or modified.


## Web Update 498 — Sab Notes close button matches Delete Ki Huwi Notes — 2026-11-28

- Added the same top-positioned **✕ Band Karein** control used by the existing Delete Ki Huwi Notes full-screen view to Sab Notes.
- When Sab Notes opens, its existing button moves to the top of the full-screen body, changes to **✕ Band Karein**, and uses the same gold raised-button styling as the Recently Deleted close control. Tapping it closes the list, restores the original localized Sab Notes label, and returns the button to its original position after the backup controls.
- The Sab Notes list remains immediately below the search field while open. Existing note cards, order, search, categories, editor, save/delete logic, data, photos, PINs, locks, widgets, reminders, Recently Deleted behavior, and other modules are unchanged.
- Safety backup branch: `backup/pre-web498-sab-notes-close-button-2026-11-28`. Backups: `backups/2026-11-28-before-web498-sab-notes-close-web-source.html`, `backups/2026-11-28-before-web498-sab-notes-close-diary-web.html`, `backups/2026-11-28-before-web498-sab-notes-close-latest.json`, and `backups/2026-11-28-before-web498-sab-notes-close-register.md`.
- Working branch: `fix/web498-sab-notes-close-button-2026-11-28`.
- Source and mirror are byte-identical. UTF-8 SHA-256: `f5dadfc51a368991fe9953dee3455379930ea9531792e8eb921fb77b07bce4ca`; `latest.json` declares Web Update **498** with the same hash.
- **Phone Test pending** — do not mark PASS until the user confirms the Sab Notes close button appears at the top, closes the list, and restores the original button position while the list still opens correctly.
- APK remains **My Diary 1.0.222 / versionCode 221**. No APK was built or modified.


## Web Update 499 — Restore Sab Notes opening flow; separate close button — 2026-11-28

- Restored the Web 497 All Notes opening/closing handler and preserved its original list placement immediately below search. The original Sab Notes trigger remains in its original DOM position; it is only hidden while the full-screen list is open, never relocated or relabeled.
- Added a separate **✕ Band Karein** control immediately above search while Sab Notes is open. It uses the same gold raised-button dimensions and styling as the existing Delete Ki Huwi Notes close control. Tapping it hides the list, removes the temporary close control, restores the original Sab Notes trigger, and returns the list to its original body position.
- Backup branch: `backup/pre-web499-restore-sab-notes-opening-2026-11-28`; pre-change backup files: `backups/2026-11-28-before-web499-sab-notes-web-source.html`, `backups/2026-11-28-before-web499-sab-notes-diary-web.html`, `backups/2026-11-28-before-web499-sab-notes-latest.json`, `backups/2026-11-28-before-web499-sab-notes-register.md`.
- Working branch: `fix/web499-restore-sab-notes-opening-2026-11-28`.
- Source/mirror SHA-256: `c4b60cbddfac78620864ebbadf6abdcb4538db26971068e48eda07480391f125`; `latest.json` Web version 499 uses the same hash.
- **Phone Test PASS — user confirmed on 2026-11-28:** Sab Notes opens in the intended full-screen presentation and the separate top **✕ Band Karein** button closes it.
- APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.


## Web Update 500 — My Diary note-save data protection — 2026-11-28

- User reported a repeated data-loss symptom: when increasing the note count (7→8, 9→10, and 14→15), one older note disappeared and was not found in Recently Deleted.
- Investigation of live Web Update 499 source found that `read()` silently filtered out every note record that was not an object with a string `id`. A later save rewrote the filtered array, which is a confirmed data-loss path for any legacy/malformed-ID note. The user’s actual missing record has not been available for direct inspection, so this is a concrete code defect addressed, not a proven identification of the exact lost record.
- Updated only the Diary note storage/save path:
  - Keep every array entry when reading. Existing object notes without a valid string ID (or with duplicate IDs) receive deterministic legacy IDs rather than being silently dropped; unusual non-object legacy entries are retained as a recoverable note record.
  - Before saving from the note editor, require every ID from the pre-save note list to remain present.
  - Re-read the latest stored list before writing; if a concurrent/stale save would omit a note added by another writer, reject the write rather than overwrite that note.
  - Validate unique IDs and the serialized/persisted list before reporting a successful save; if verification fails, restore the previous stored value where possible.
- Regression checks passed against the actual extracted storage functions: 14→15 keeps all 14 prior notes including legacy IDs; a write omitting an old ID is rejected without changing storage; a concurrent note addition is not overwritten; duplicate IDs are rejected.
- Source and mirror are byte-identical. UTF-8 SHA-256: `813a63c9e938d74125c5753f606f1277751781370d1ca2fa0a37201ddf71e51a`. Main `latest.json` now declares Web Update **500** with the same hash.
- Safety backup branch: `backup/pre-note-save-safety-2026-11-28`. Pre-change copies: `backups/2026-11-28-before-note-save-safety-index.html` (web-source), `backups/2026-11-28-before-note-save-safety-diary-web-index.html`, `backups/2026-11-28-before-note-save-safety-latest.json`, and `backups/2026-11-28-before-note-save-safety-PROJECT_MAP_AND_SECRETS_REGISTER.md`.
- Working branch: `fix/note-save-preserve-all-notes-2026-11-28`.
- **Phone Test pending.** Do not mark PASS until the user confirms old notes remain after saving additional notes and existing note edit/delete/photo behavior remains correct.
- APK remains My Diary 1.0.222 / versionCode 221. No APK built or modified.


## Web Update 503 — Clear button starts a genuinely new note — 2026-11-28

- User isolated the repeatable trigger: after saving a note, using the editor's **× Clear** control and then saving again leaves the total note count unchanged; using **Sab Notes → ✕ Band Karein → Naya Note** does not reproduce it.
- Live Web 502 source confirmed the cause in `clearEditedNoteDraft()`: it called `newNote()` (which correctly resets `activeId=null`) and then restored the previous `editingId`. The next Save therefore found and updated the previous note instead of inserting a new one. This matches the user's two diagnostic counts (19→20, then 20→20).
- Minimal fix: keep the `newNote()` reset and preserve the selected category, but do not restore the previous note ID or re-show the Delete button. The cleared editor is now a genuinely new draft; its next Save inserts a new note.
- No changes to storage format, existing saved-note data, photo data, PINs, locks, other modules, or APK. Existing Web 502 ID-only diagnostics remain temporarily available for phone verification.
- Safety backup branch: `backup/pre-web503-clear-x-new-note-2026-11-28` (pre-change main commit `bd9063b9185aa1cc828a539547892c3de9ae71c3`).
- Working branch: `fix/web503-clear-x-starts-new-note-2026-11-28`.
- Source and mirror updated identically. UTF-8 SHA-256: `8490a16c7192c6533c00535ac296df26d9b5dcfc8a725fefb41e8ae684834bab`; `latest.json` declares Web Update **503** with the same hash.
- **Phone Test PASS — user confirmed on 2026-11-28.** Web Update 503 is confirmed by the user as passing the phone test. APK remains My Diary 1.0.222 / versionCode 221; no APK built or modified.
- APK remains My Diary 1.0.222 / versionCode 221. No APK built or modified.


## Web Update 519 — Diary clear × button restored to 34×34 px — 2026-11-30

- User-confirmed **Phone Test PASS on 2026-11-30**. The Diary clear × button restored to its previous **34×34 px** size; the user has confirmed the phone test passed.
- Preserved the existing right alignment, 9px bottom margin, styling, click behavior, and hidden/visible behavior. The only app-source change for this update was restoring the button width and height from 30px to 34px.
- Web Update 519 is published in latest.json; webVersion is **519** and webSha256 is `e842630f3934425a7e711c64ba24aa1933a3a315b720601db02c27d304cd2e1d`. Source and mirror were verified byte-identical; the restored CSS source hash matches the previously verified 34×34 source.
- Source PR #565 merged as `3ca9807dd7e01fe666f68eba07f9945e3dd07191`; manifest PR #567 merged as `67f29bce6ac0b73febd9e609895120efa8d6f2a8`.
- APK remains **My Diary 1.0.226 / versionCode 225**; APK SHA-256 remains `eae783d91f73fdaf22184f2ba4352c9ccf169b416e1693c8b745346b6ff9b406`. No APK was built or modified.
- Safety backup branch: `backup/pre-web519-phone-test-pass-register-2026-11-30`.
- Working branch: `fix/web519-phone-test-pass-register-2026-11-30`.


## Web Update 520 — Saved-entry dates shown as gold 3D badges — 2026-11-30

- In My Kharcha, My Documents, and My Memories, saved-entry dates use the existing gold raised Calendar badge style. Each saved record gets its own date badge; date values/format and save/data behavior are unchanged.
- Source and mirror are identical; `latest.json` declares Web Update **520**. APK remains My Diary 1.0.226 / versionCode 225; no APK built or modified.

## Web Update 521 — Date badges auto-size to date text — 2026-11-30

- In **My Kharcha**, **My Documents**, and **My Memories**, each saved record continues to render its own separate date badge.
- Added a dedicated `diary-entry-date-badge` class to these three modules only. Its width is explicitly `max-content`, with responsive `max-width:100%` and no flex shrinking, so each gold 3D button fits its own date text rather than using a fixed/shared width.
- Existing badge appearance, date value/format, record order, save/edit/delete behavior, stored data, and all other modules remain unchanged. Calendar and Smart Reminder badge sizing is not changed by this dedicated class.
- Source and mirror were byte-compared and are identical. UTF-8 SHA-256: `3be48a15ab31c7e9221c6d436eec78a36f68bd657318ff17c1875697a6234162`; `latest.json` declares Web Update **521** with the same hash.
- Safety backup branch: `backup/pre-web521-auto-date-width-2026-11-30` (pre-change main).
- Working branch: `fix/web521-auto-date-width-2026-11-30`.
- **Phone Test pending** — do not mark PASS until the user confirms each date button fits its own date text in all three modules.
- APK remains **My Diary 1.0.226 / versionCode 225**. No APK was built or modified.


## Web Update 522 — Date badge centered under saved-entry name — 2026-11-30

- In **My Kharcha**, **My Documents**, and **My Memories**, each saved-entry date badge is positioned directly below its own name and centered in the card, rather than appearing at the left edge.
- Retains the Web 521 content-fit width: each badge sizes to its date text (`max-content`), with responsive max-width. One separate badge remains per saved record.
- Reuses the existing gold 3D badge appearance. Date values/format, record order, save/edit/delete behavior, stored data, and all other modules are unchanged. Calendar and Smart Reminder sizing is unchanged.
- Source and mirror are byte-identical. UTF-8 SHA-256: `ce0eed0e3ef4ffeb8059dc48756552c8255961bb42a340e079c52ac026c2e8b1`; `latest.json` declares Web Update **522** with the same hash.
- Safety backup branch: `backup/pre-web522-date-badge-under-name-2026-11-30`.
- Working branch: `fix/web522-date-badge-under-name-2026-11-30`.
- **Phone Test pending** — user confirmation required.
- APK remains **My Diary 1.0.226 / versionCode 225**; no APK build was requested or published.


## Web Update 523 — Center saved-entry date badges beneath names — 2026-11-30

- Corrected only the alignment of the date badge in **My Kharcha**, **My Documents**, and **My Memories**. A higher-specificity rule targets the date badge as a direct child of its saved-entry card and centers it with both flex alignment and automatic side margins, directly beneath the name.
- Retains Web 521 content-fit width, the existing gold 3D badge appearance, one badge per saved entry, and all date values/formats. No save/edit/delete behavior, stored data, other modules, or APK files changed.
- Safety backup branch: `backup/pre-web523-date-badge-center-correction-2026-11-30`.
- Working branch: `fix/web523-date-badge-center-correction-2026-11-30`.
- Web source and mirror are updated identically; `latest.json` advertises Web Update **523** with SHA-256 `8a70e40471a807e138e0fe30e5872daa3fbdf53dde24ebde0bdb9751c4ee530f`.
- **Phone Test PASS — user confirmed on 2026-11-30.** After Check for Update, the user confirmed Web Update 523 works correctly; the saved-entry date badges are centered beneath their names in all three modules.
- APK remains **My Diary 1.0.226 / versionCode 225**; no APK build requested.

## Web Update 526 — Private Locker saved-entry name and date badges — 2026-11-30

- In **Private Locker**, each saved entry now displays its name in a centered gold raised 3D badge, with its date in a separate centered gold raised 3D badge directly underneath, matching the saved-entry presentation in **My Documents**.
- The existing saved name, date value/format, encrypted record schema, record ordering, save/edit/delete/search/filter behavior, PIN, lock, and recovery behavior are unchanged. No other module was modified.
- Safety backup branch: `backup/pre-private-locker-name-date-buttons-2-2026-11-30` (pre-change main state). Working branch: `fix/private-locker-save-name-date-buttons-2026-11-30`.
- PR #585 merged to main as commit `7d3b581f9b384b3d601fda295d1836f0d8f98eef`. Only `web-source/index.html` and its mirror `diary-web/index.html` changed.
- Source and mirror were fetched after merge and verified byte-identical. UTF-8 SHA-256: `08c1218b6835b67703372b9ece9705ad1689b26674d5f2f8506bcee337396c08`. Updating `latest.json` to Web Update **526** with the same verified SHA-256.
- **Phone Test pending** — do not mark PASS until the user confirms the Private Locker saved-entry name and date appear as separate centered gold 3D buttons and that existing save/open/edit/delete/PIN functions continue working.
- APK remains **My Diary 1.0.227 / versionCode 226**; no APK was built or changed. Delivery is through the app's **Check for Update**.


---

## Web Update 529 — Restore Private Locker Date Wise calendar picker — 2026-12-01

- Corrected the Web 528 regression: the **Private Locker → Date Wise Diary** filter again has a visible calendar button that opens the native Android/WebView date picker.
- Selecting a date in the picker fills the adjacent text field in **DD-MM-YYYY** format. Manual DD-MM-YYYY entry and the existing strict date validation/filter comparison remain available.
- The existing encrypted save/edit/delete flow, IndexedDB records, PIN/lock/recovery logic, and all other modules were not changed.
- Safety backup branch: `backup/pre-web529-restore-private-locker-calendar-2026-12-01`. Register-update backup branch: `backup/pre-web529-register-update-2026-12-01`.
- PR #589 merged to main as `229e52e6d07991403647e9cd5732447917b3fda4`. Only `web-source/index.html` and `diary-web/index.html` were changed by the PR; a harmless source publish marker was added to trigger the web-only publisher.
- Web-only publisher workflow run **46492792077** (run #755) completed successfully. Live `latest.json` now advertises Web Update **529**, APK **1.0.227 / versionCode 226**, and web SHA-256 `8a72bfd49613886d0c865e2eaaaefc9118472cf635dd30a724986d93021b26b1`.
- Live source and mirror are byte-identical; both have Git blob SHA `6297c925222178c43e5d6151913ef66b1905b896`. Calendar picker and DD-MM-YYYY format were verified in the published source.
- **Phone Test pending** — user confirmation is required that the calendar opens and selecting a date filters the correct entries while displaying DD-MM-YYYY.
- No APK was built, signed, or released. Delivery remains through **Me → Check for Update**.

---

## Web Update 530 — Private Locker Date Wise filter matches Smart Reminder date field — 2026-12-01

- User asked to remove the manual DD-MM-YYYY text-entry option and make the Private Locker Date Wise Diary filter look and work like the date field in Smart Reminder.
- Removed the separate manual DD-MM-YYYY text box and the extra custom calendar button. Reused the Smart Reminder date-field structure/classes with a native date input and its calendar picker. The selected date is displayed as DD-MM-YYYY; the underlying native value remains ISO YYYY-MM-DD for the existing Date Wise filter comparison.
- Only the Private Locker Date Wise filter UI and its date-value parsing were changed. Private Locker saved entries, encrypted IndexedDB records, save/edit/delete actions, PIN/lock/recovery, and all other modules were left unchanged.
- Source safety backup branch: backup/pre-web530-private-locker-date-design-2026-12-01. Register-update safety backup branch: backup/pre-web530-register-update-2026-12-01.
- PR #590 merged to main; merge commit ddf56a1af30ac3c37f09e9d09877e503270ae4f3. Source and mirror were verified byte-identical after publication (Git blob SHA e342dfea5bda683dc7968c564fe99e2d2a35ecf4).
- Web-only publisher workflow run 46494728015 (run #758) completed successfully. Live latest.json advertises Web Update 530 with SHA-256 c230b33a9cf7b950d3e1e17750d3ad210149876fe5a7248acbc1c74d6ff5bb0e. APK remains My Diary 1.0.227 / versionCode 226.
- Phone Test pending — user must confirm that the calendar opens, the field matches Smart Reminder's layout, the selected date appears as DD-MM-YYYY, and Date Wise Diary filters the correct entries.
- No APK was built, signed, modified, or released. Delivery remains through Me → Check for Update.


---

## Web Update 543 — Remove redundant per-entry Pin from Private Locker — 2026-12-01

- Removed the per-entry **Pin** button, **Important Pin** filter, pinned-first sorting, and 📌 title marker from Private Locker. The existing **Favourite** button/filter remains available.
- User confirmed on 2026-12-01 that Check for Update initially reported the Diary was already updated; after pressing Check for Update again, the update was received and the per-entry Pin button was gone.
- **Phone Test PASS — user confirmed on 2026-12-01.**
- Existing encrypted entries and saved data are preserved; no entry records were rewritten or deleted. Search, Favourite, edit, delete, and save behavior remain. The separate 🔑 security PIN control, Private Locker PIN gate, lock, encryption, and recovery remain unchanged.
- Safety backup branch: `backup/pre-private-locker-entry-pin-removal-2026-12-01`. Feature branch: `fix/private-locker-remove-entry-pin-button-2026-12-01`.
- PR #606 merged to Main as `2b115a089b189e8a01d5230f38d77ffc98e97203`. Source and mirror were verified byte-identical. Web SHA-256: `2ef1e08224f7d16566c21f228c91abdd628dbefd821b65c66aa046873ff0bf5b`; live `latest.json` advertises Web Update **543** with this hash.
- APK remains **My Diary 1.0.227 / versionCode 226**; no APK was built or changed. Delivery is through **Me → Check for Update**.


---

## Web Update 544 — Show Private Locker search matches directly below search bar — 2026-12-01

- Updated only the Private Locker saved-entry list placement while a search term is present. Searching by an entry's **name** or any text in its **entry body** continues to match against both fields; matching entries now appear directly below the search bar (before the filter and writing form), instead of below the writing form.
- When the search is cleared, the original layout returns: search bar, Favourite filter, writing form, then the full saved-entry list. The Favourite filter remains available and continues to apply to search results.
- No saved entry, encrypted record, IndexedDB data, name/body content, Favourite state, PIN, lock, recovery, save/edit/delete behavior, or other module was changed.
- Safety backup branch: `backup/pre-web544-private-locker-search-results-near-bar-2026-12-01`. Working branch: `fix/web544-private-locker-search-results-near-bar-2026-12-01`.
- Web source and mirror were updated identically. UTF-8 SHA-256: `c0a5578bc25bb5a97dde14d4cd300cb17fb6d9da6d0ba962b534765d10c118aa`. `latest.json` advertises Web Update **544** with this hash.
- **Phone Test pending** — user confirmation required that searching by name and by words inside the entry shows the matching entry directly below the search bar, and clearing search restores the original layout.
- APK remains **My Diary 1.0.227 / versionCode 226**; no APK was built, signed, modified, or released. Delivery remains through **Me → Check for Update**.


---

## Web Update 553 — My Memories Favourite button and search-result placement — 2026-12-02

- Added a per-image **Favourite** toggle immediately beside **Edit** in 📒 My Memories. The selected state is stored as an additional `isFavourite` field on that existing memory record; existing image blobs, IDs, titles, dates, and other saved content are retained.
- While a search term is entered, matching saved images move directly beneath the My Memories search box. Clearing the search restores the original layout and returns the full saved-image list to its original position below the form.
- Scope is limited to **My Memories**. My Documents and other modules, image opening (“Kholein”), Download, save/edit/delete, backup/restore, PIN/lock/recovery, and existing stored images are unchanged.
- Safety backup branch: `backup/pre-memories-favourite-search-2026-12-02`. Working branch: `fix/memories-favourite-search-2026-12-02`.
- Web source and mirror are updated identically. UTF-8 SHA-256: `3892e9c4d742b12eb49b8b2871d8be3288446e234ec3b23a19ad6b832fc26b31`. `latest.json` advertises Web Update **553** with this hash.
- **Phone Test pending** — user confirmation required that Favourite toggles and remains saved, search results appear directly below the search box, and clearing search restores the original list position.
- APK remains **My Diary 1.0.228 / versionCode 227**; no APK was built, signed, modified, or released. Delivery remains through **Me → Check for Update**.


---

## Web Update 554 — My Memories Favourite label and text-fit action buttons — 2026-12-02

- Simplified the My Memories Favourite control label to **⭐ Favourite** (the saved on/off state remains indicated by its pressed state).
- The three My Memories action buttons — **Edit**, **Favourite**, and **Delete** — now use content-based width, so each button fits its own text rather than stretching to a fixed/full width. The rule is scoped to My Memories only; Documents and Kharcha action layouts are not changed.
- Web Update 553 Favourite persistence, search-result placement, image opening (“Kholein”), Download, existing saved images/data, and other modules remain unchanged.
- Safety backup branch: `backup/pre-memories-button-sizing-2026-12-02`. Working branch: `fix/memories-button-sizing-2026-12-02`.
- Source and mirror are identical. UTF-8 SHA-256: `7202829498c7087d84b07b453c1eb1b82a8002d77dfd12c1a77e2d7f06211590`. `latest.json` advertises Web Update **554** with this hash.
- **Phone Test pending** — user confirmation required for the short Favourite label and the three text-fitted buttons.
- APK remains **My Diary 1.0.228 / versionCode 227**; no APK was built, signed, modified, or released. Delivery remains through **Me → Check for Update**.


---

## Web Update 555 — My Memories Favourite tap without page jump — 2026-12-02

- Corrected the My Memories Favourite action so it saves the existing record and updates only that button's `aria-pressed` state; it no longer rebuilds the complete saved-image list after every tap. This prevents the list/page from jumping and preserves the user's current scroll position.
- Added a visible selected-state style to the Favourite button. The label remains **⭐ Favourite** and the text-fitted Edit/Favourite/Delete buttons remain unchanged.
- On a storage failure, the previous Favourite state is restored and the existing failure message is shown. Existing image blobs, IDs, titles, dates, search placement, image opening (“Kholein”), Download, save/edit/delete, backup/restore, PIN/lock/recovery, and other modules remain unchanged.
- Safety backup branch: `backup/pre-memories-favourite-scroll-fix-2026-12-02`. Working branch: `fix/memories-favourite-no-page-jump-2026-12-02`.
- Source and mirror updated identically. Live Web Update 555 hash is recorded in `latest.json` after verification.
- **Phone Test pending** — user confirmation required that Favourite saves/unsaves without moving the page and remains correct after leaving and reopening My Memories.
- APK remains **My Diary 1.0.228 / versionCode 227**; no APK was built, signed, modified, or released. Delivery remains through **Me → Check for Update**.


---

## Web Update 556 — My Memories Favourite entries move to top — 2026-12-02

- Corrected the My Memories Favourite behaviour: when an image entry is marked **⭐ Favourite**, its card moves to the top of the current saved-image list immediately after the favourite state is saved.
- On reopening My Memories or refreshing the list, all Favourite entries remain grouped above non-favourite entries. When an entry is unfavourited, it moves below the Favourite group.
- Preserved Web Update 555's no-full-list-rerender behaviour: the tap updates only the existing card's position and button state, avoiding the previous page jump. Existing search placement continues to apply; sorting is within the currently displayed result list.
- Scope is limited to **My Memories**. Image data/blobs, IDs, titles, dates, Edit/Delete, “Kholein”, Download, backup/restore, PIN/lock/recovery, and other modules are unchanged.
- Safety backup branch: `backup/pre-memories-favourite-top-2026-12-02`. Working branch: `fix/memories-favourite-top-2026-12-02`.
- Source and mirror are updated identically. UTF-8 SHA-256: `1eaf86d8115ed3eaabece78cf31deeeaef8ee48bce383644ef384f41451be5f5`. latest.json advertises Web Update **556** with this hash.
- **Phone Test pending** — user confirmation required that favouriting moves the entry to the top, favourite entries remain at the top after reopening, and unfavouriting moves the entry below the favourite group without page jumping.
- APK remains **My Diary 1.0.228 / versionCode 227**; no APK was built, signed, modified, or released. Delivery remains through **Me → Check for Update**.


---

## Web Update 568 — Remove Widget Settings explanatory text — 2026-12-03

- Removed only the explanatory paragraph from **Home Screen Widget Settings**: “Widget ka actual size Home Screen par long-press karke resize karein. Yahan text size aur dikhne wale shortcuts chunein.”
- Widget text-size selection, shortcut selection, launcher-managed home-screen resizing, widget behavior, and all other settings remain unchanged.
- Safety backup branch: `backup/pre-widget-settings-hint-removal-2026-12-03`. Register backup branch: `backup/register-before-web568-2026-12-03`.
- PR #654 merged to Main as `3b313b5c305a6141f0dd6ac351bc4ce11b69d09b`. Source and mirror are byte-identical (Git blob SHA `8a64727869dffaca136b1e3c5b982ead9f8bdbb0`). Live `latest.json` advertises Web Update **568**, SHA-256 `0ee9cb08525fb2ec456c7e972b25797283756b0db192a0dead9fefefe024cb3e`.
- **Phone Test pending** — user confirmation required that the paragraph is gone and widget size/text-size/shortcut options still work.
- APK remains **My Diary 1.0.228 / versionCode 227**; no APK was built, signed, modified, or released. Delivery is through **Me → Check for Update**.


---

## Android APK Update — My Diary 1.0.229 / versionCode 228 — 2026-12-03

- **Release status: SUCCESS.** GitHub Actions build run [#47122570877](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47122570877) completed successfully. The signed Release APK was built, signature-verified, and published to Main.
- **APK:** [My-Diary.apk](https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk) — versioned copy: [My-Diary-1.0.229.apk](https://github.com/amuazzinxyz-ops/My-Diary-Updates/blob/main/My-Diary-1.0.229.apk).
- **Identity/update compatibility:** package remains `com.personal.diaryapp`; versionName **1.0.229**, versionCode **228**, upgrading from the prior feed baseline **1.0.228 / 227**. The existing release signing certificate was retained and verified, so the APK remains signed with the same update identity.
- **APK SHA-256:** `bc01e6041d36c83456430e6bd939f23aacd1b4e1d0167d118e227cda5a6c8125`. The signed APK artifact was downloaded and independently hashed in the build workspace; it exactly matches the live `latest.json` SHA-256.
- **Signing certificate SHA-256 fingerprint:** `23A4E93F3C7911DCE18389EA583548700C6AD6A3759707F1CD222D07E2408B5A`. CI verified APK v1 and v2 signatures and confirmed the certificate matches the previously accepted fingerprint.
- **Embedded Web bundle:** exact published **Web Update 568**, UTF-8 SHA-256 `0ee9cb08525fb2ec456c7e972b25797283756b0db192a0dead9fefefe024cb3e`; the APK includes the cumulative published Web Updates **550–568**. Live web source and mirror were not changed by this APK task.
- **Personal Calendar Repeat Limit:** selected values now count the initial ring as part of the total. `0` means no additional repeat (the first ring still occurs); `3`, `5`, and `10` mean that many total rings, including the first.
- **Smart Reminder:** the same total-ring Repeat Limit behavior is applied. Added native **Weekly**, **Monthly**, and **Yearly** recurrence. Existing Daily and Custom weekday recurrence storage and existing saved reminders are preserved.
- **Preservation scope:** no PIN, notes, photos, saved diary records, app package identity, or MUAZZIN project was modified. APK-only Smart Reminder UI patch is applied after copying the exact Web 568 source into the Android asset, leaving published Web 568 source/mirror untouched.
- **Code PRs:** PR #655 (Smart Reminder recurrence and total-ring logic) merged as `4c0ef1c53f55cd5fecd422976140b697fa76f789`; PR #656 (correct current Web 568 My Memories layout build guard) merged as `d5ab242f6ed47ac94acca8cc57031d7153fd03de`. The first build attempt stopped at the obsolete layout assertion before APK publication; the guard was corrected, then run #47122570877 passed.
- **Safety backup:** `backup/pre-smart-reminder-repeat-limit-week-month-year-web568-2026-12-03` points to the pre-change source baseline.
- **Phone Test: PENDING — NOT marked PASS.** User must install this APK as an in-place update over the existing My Diary app (do not uninstall), confirm existing PIN/notes/photos/data remain, and test Personal Calendar and Smart Reminder total-ring limits plus Weekly/Monthly/Yearly recurrence. Record PASS only after the user's confirmation.


---

## Android APK Update — My Diary 1.0.230 / versionCode 229 — 2026-12-03

- **Release status: SUCCESS.** GitHub Actions run [#47129803742](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47129803742) completed successfully. Build, project verification, signed Release APK creation, publication, and APK upload all passed.
- **APK:** [My-Diary.apk](https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary.apk). Package remains `com.personal.diaryapp`; versionName **1.0.230**, versionCode **229**. Install as an in-place update; do not uninstall the existing app.
- **Published APK SHA-256:** `e15780c0b9e2be614a99f3aea1275af82af531b6c58a83ba19599a7304d62f75` (from the published `latest.json` feed). The release workflow's signing validation and signed APK publication steps passed.
- **Embedded web bundle:** Web Update **568**, SHA-256 `0ee9cb08525fb2ec456c7e972b25797283756b0db192a0dead9fefefe024cb3e`. Web source and mirror were not modified in this APK-only correction.
- **Repeat Limit correction:** Fixed the native automatic-repeat boundary so the configured limit counts the initial ring and does not schedule one additional ring. For a limit of 3, the intended total is 3 rings, not 4. This corrects the native auto-repeat scheduling path used by the reminder receiver.
- **Smart Reminder recurrence:** The Android build patch inserts Weekly, Monthly, and Yearly choices into the actual Smart Reminder repeat selector, saves `record.repeatInterval`, restores the selected interval when editing, and passes the interval to native scheduling. Native next-occurrence logic supports weekly, monthly, and yearly.
- **Preservation:** no published Web 568 source/mirror edits, package identity changes, PIN/notes/photos/data migrations, or MUAZZIN project edits were part of this correction.
- **Safety backup:** `backup/pre-repeat-limit-off-by-one-fix-2026-12-03`. Code PR #657 merged to Main as `41dcfc29a492e516e8b5ac834ffed3a8c7888491`.
- **Phone Test: PENDING — NOT marked PASS.** Install this release over the existing app without uninstalling. Confirm saved data/PIN remain; verify Repeat Limit 3 produces exactly 3 total rings in both Personal Calendar and Smart Reminder; verify Weekly, Monthly, and Yearly appear, save, reopen, and trigger on the next scheduled date. Only user phone confirmation can establish PASS.


---

## Android APK Update — My Diary 1.0.231 / versionCode 230 — 2026-12-03 (metadata correction verified)

- GitHub Actions build run [#652](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47138470323) completed successfully. The build guard verified Gradle package `com.personal.diaryapp`, versionName **1.0.231**, and versionCode **230**; signed Release APK build, signing-certificate verification, publication, and upload all passed.
- Published APK SHA-256: `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`. Embedded Web Update **569**, SHA-256 `46d8b299af8bb93083ef5287596820e36de8f2cd2068adec4a5d0829c2fc4e86`.
- Corrected a release-workflow metadata typo: the APK build used versionCode **230**, but the publish step wrote **229** into `latest.json`. The published APK versionCode and update feed are now aligned at **230**. The workflow's release metadata writer is also corrected to write 230 on future builds.
- Smart Reminder Weekly, Monthly, and Yearly controls passed the APK source guard for display, save, edit, and native scheduling. Web Update 569 is published.
- **Phone Test: PENDING — NOT marked PASS.** User must install as an in-place update over the existing app (do not uninstall), confirm PIN/notes/photos/data remain, and test Weekly/Monthly/Yearly recurrence and Repeat Limit behavior.

---

## Web Update 575 — Restore Note Save popup and manual close — 2026-12-04
- **Phone Test: PASS — user-confirmed on 2026-12-04.** User confirmed the Web Update 575 Note Save popup works on the phone. The restored localized success/error message, diagnostic counts, and Jaanch Report Copy button are visible; the popup remains open until the user taps **×**. This is the user's phone-test confirmation only; no source/code change, APK build, signing, or release was performed for this confirmation.


- Restored the visible Note Save status popup by changing only `updateNoteSaveDiagnostic()` to write the localized saved/error message directly to `diaryMyNotesStatus`, instead of routing it through `privateLockerSetStatus()` (which intentionally suppresses neutral/success status messages).
- Restored the previous popup content: localized save success/error text, diagnostic counts (`pehle`, `storage`, `screen`), and the existing **Jaanch Report Copy** button.
- Existing status popup `×` close button is retained. The popup has no auto-dismiss timer; it remains visible until the user taps `×`. The existing copy-feedback timer only resets the Copy button label and does not close the popup.
- Scope: one-line change in `web-source/index.html` only. `privateLockerSetStatus()`, Private Locker, PIN, notes, photos, backup/restore data, other Diary modules, and native Android code were not changed.
- Safety backup branch: `backup/pre-note-save-popup-fix-2026-12-04`. Feature branch: `fix/note-save-popup-persistent-close-web575-2026-12-04`. PR #664 merged to Main as `89ce6956aa19bc8eb31e090b7e82cea97f6f66da`.
- Static verification passed: direct localized status assignment, diagnostic counts, Jaanch Report Copy, `×` close handler, and absence of popup auto-dismiss timer. PR diff contained exactly one file with one insertion and one deletion.
- Web-only publisher workflow [#47362600311](https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47362600311) completed **SUCCESS**. `latest.json` advertises Web Update **575**, SHA-256 `03a4e3a4ab4421e609b1eeee321fb7edc76b6e45a1f2412634e4c44ee4e41e86`. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `e7637c02451416c9ffd5911cebca4cc2427b4753`).
- APK remains **My Diary 1.0.231 / versionCode 230**, SHA-256 `b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8`; no APK build, signing, modification, or release was performed.
- **Phone Test: PENDING — NOT marked PASS.** User confirmation is required that Note Save shows the popup, displays the diagnostic counts and Copy button, and stays open until `×` is tapped.

---

# My Documents-style Edit Cancel × — Smart Reminder, Personal Calendar, My Kharcha — Web 576 — Phone Test Pending — 2026-12-04

- User instruction: first remove the incorrect implementation, then make the three sections match 📁 My Documents exactly in button design, size, and placement, with unsaved edited values cleared on ×.
- Reverted the earlier incorrect attempt completely to the exact Web Update 575 baseline before beginning this corrected implementation. The pre-correct baseline is preserved on branch backup/pre-correct-edit-cancel-x-web575-2026-12-04.
- Inspected the existing My Documents implementation and the edit handlers for Smart Reminder, Personal Calendar, and My Kharcha. Corrected the earlier scope mistake: each edit handler now finds the × inside its own edit form with querySelector, rather than referencing a form-builder-local variable from the list-rendering scope.
- Reused the exact My Documents Cancel × button markup, inline CSS, shared Save action-row wrapper, dimensions, and side-by-side placement. The × appears only while editing. Tapping × resets unsaved form values, clears _editingRecord, restores Add text, hides ×, and resets each section's transient controls/defaults. The cancellation path does not call the storage write function; the saved record remains unchanged.
- Existing My Documents and My Memories cancel behavior retained. No other feature or unrelated section changed.
- PR #668 merged as 029e47b5e7c90e1ab9a31a4a4d9e943852775810. Only web-source/index.html and diary-web/index.html changed; source and mirror are byte-identical (Git blob SHA 05249e1355136595db90da7269a6df96dcb82f6c).
- Web-only publisher workflow #839 (https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47371736069) completed SUCCESS. latest.json advanced from Web Update 575 to Web Update 576. Source SHA-256: 0a5fdf588fe8c86e9e12b1c2e72680c4f882385a0968b7e48e3294246d6892b3.
- APK remains My Diary 1.0.231 / versionCode 230, SHA-256 unchanged b7a6c9ae19ea90b0ac4c66bb85b6b51c356c3d60f69b279da6ca85f36f034df8. No APK build, signing, or release.
- Phone Test: PENDING. User must install Web Update 576 through Me → Check for Update, then test all three sections: enter Edit, change several fields, tap ×, confirm the form returns to Add and edited values are cleared, then reopen the original entry and confirm all previously saved values remain intact. Also confirm the × is in the same position and has the same appearance as My Documents. Do not mark PASS until user confirmation.


## Web Update 576 — Edit Cancel × — Phone Test PASS — 2026-12-04

- **Phone Test: PASS — user-confirmed on 2026-12-04.** User confirmed that the My Documents-style Edit Cancel × behavior works on the phone in all three sections: ⏰ Smart Reminder, 📅 Personal Calendar, and 💰 My Kharcha.
- This confirms the published Web Update 576 implementation only. The × placement/appearance and cancel behavior were tested by the user; tapping × cancels the edit and clears the unsaved changes while preserving the saved record.
- No additional source change, web version increment, APK build, signing, or release was performed for this phone-test confirmation. APK remains My Diary 1.0.231 / versionCode 230.


# Personal Calendar + Smart Reminder Search Stability — Web 577 — Phone Test Pending — 2026-12-04

- User reported that saved entries shift position while searching in 📅 Personal Calendar and ⏰ Smart Reminder. Inspection of Web Update 576 identified two causes: the results list was moved between positions depending on whether the search query was empty, and each keystroke rebuilt the full results list.
- Corrective change: keep the Calendar and Reminder results list in its fixed content position. Add search haystack metadata to their existing result cards and filter those cards in place by toggling visibility, rather than rebuilding or relocating the list on each keystroke. Search continues to cover the existing title, category, details, date, time, type, and amount fields.
- The existing Calendar/Reminder sort order, entry actions, edit/delete behavior, reminder scheduling, and saved records are not intentionally changed. No data-write operation is added to search.
- Source and mirror are updated together in this branch and must be verified byte-identical before merge. Safety backup branch: `backup/pre-calendar-reminder-search-stability-web576-2026-12-04`. Feature branch: `fix/calendar-reminder-search-stability-web577`.
- Web Update 576 was the starting baseline. APK remains My Diary 1.0.231 / versionCode 230; no APK change or build is part of this web-only correction.
- **Phone Test: PENDING.** After Web Update 577 is published, user must test search in both sections and confirm the Search Bar and entries remain in place while typing, clearing the query, and viewing results. Do not mark PASS before explicit user confirmation.


## Web Update 577 — Search Stability Published — Phone Test Pending — 2026-12-04

- PR #669 merged to Main: https://github.com/amuazzinxyz-ops/My-Diary-Updates/pull/669. Merge commit: `b470533e590bf6931ba6a5979448f4af01b5f440`.
- Web-only publisher workflow #844, run ID `47394049722`, completed successfully: https://github.com/amuazzinxyz-ops/My-Diary-Updates/actions/runs/47394049722.
- `web-source/index.html` and `diary-web/index.html` are byte-identical; Git blob SHA `121fa5ea73829a2c5a045a6779fe05d9738f0697`.
- `latest.json` manually advanced from Web Update 576 to **Web Update 577** after the publisher refreshed the source SHA but did not increment the version. Published web SHA-256: `09ada24865f44ef72831e6f847693351df11005846f18afad640dff111d3caaa`.
- APK remains My Diary **1.0.231 / versionCode 230**. No APK rebuild, signing, or release was performed.
- **Phone Test: PENDING.** User must update to Web 577 and test both Personal Calendar and Smart Reminder searches, including typing multiple words and clearing the search. Confirm that the Search Bar and entries do not jump or move. Do not mark PASS until the user explicitly confirms.


# Personal Calendar + Smart Reminder Search — Rollback Web 577–579 — Web 580 — Phone Test Pending — 2026-12-04

- User authorized rollback of Web Updates 577, 578, and 579 after rejecting those changes.
- Restored `web-source/index.html` and `diary-web/index.html` byte-for-byte from verified pre-Web-577 backup branch `backup/pre-calendar-reminder-search-stability-web576-2026-12-04`, the exact Web Update 576 baseline. Both restored files have Git blob SHA `05249e1355136595db90da7269a6df96dcb82f6c` and are byte-identical.
- Published as **Web Update 580**, not a feed downgrade, so devices already on Web 579 can receive the restored Web 576 behavior through **Me → Check for Update**. Feed web SHA-256: `0a5fdf588fe8c86e9e12b1c2e72680c4f882385a0968b7e48e3294246d6892b3`.
- Only the two web HTML files, `latest.json`, and this Master Register entry are in scope. APK remains **My Diary 1.0.231 / versionCode 230**; no APK build, signing, or release.
- Web Updates 577–579 remain in Git history for recovery/audit; their changes are reverted from active web source rather than deleting historical commits.
- **Phone Test: PASS — user confirmed on 2026-12-05.** Personal Calendar and Smart Reminder search behavior on Web Update 580 passed the user's phone test.


# My Documents Back Button One-Line Fix — Web Update 603 — Phone Test PASS — 2026-12-06

- User requested that the My Documents Back button match My Memories, keeping the `← Wapas` arrow and label together on one line without changing unrelated functions.
- Read the live Master Register, `latest.json`, and current Web Update 602 source before editing. Created safety backup branch `backup/pre-documents-back-button-wrap-web602-2026-12-06` from the exact Web 602 main commit.
- Minimal scoped change in `web-source/index.html`: add a Documents-only modal class while that section is open; apply `flex:0 0 auto` and `white-space:nowrap` only to its Back button; remove the class when closing the feature. No shared Memories styles, stored data, PIN, notes, photos, reminders, document actions, or Android code changed.
- PR #706 merged to Main as `f82ced51edcca66223eb147331a3d3a40f1754a5`. PR diff was exactly one file: `web-source/index.html` (8 insertions, 1 deletion).
- Web-only publisher workflow #885 / run ID `47647893791` completed **SUCCESS**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `b3d35661c4e785c5bca2741f2dc8178b87201428`). `latest.json` now advertises **Web Update 603**, web SHA-256 `a4275e20039a688ea6d5325d78c2b13dd5f00a063917a53b758eff0e5a9ee214`.
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK build, signing, or release was performed.
- **Phone Test: PASS — user confirmed on 2026-12-06.** My Documents `← Wapas` now displays on one line like My Memories; user confirmed the phone test passed.


# My Documents Favourite Restore Original Position — Web Update 604 — Phone Test Pending — 2026-12-06

- User reported that favouriting a My Documents entry correctly moves it to the top, but removing Favourite leaves it in the wrong place until the section is closed and reopened. Inspection of the live Web Update 603 source identified the cause: the unfavourite handler inserted the card at the start of the non-favourite group instead of restoring its original list order; the order metadata was also captured after favourite sorting.
- Created safety backup branch `backup/pre-documents-favourite-restore-order-web603-2026-12-06` from the Web 603 Main baseline. Feature branch: `fix/documents-favourite-restore-original-order-web604`.
- Minimal scoped fix: capture each Documents record's original list order before favourite sorting/filtering; immediately reapply the existing Documents sorting/search routine after the Favourite toggle; use original order as the tie-breaker when search ranking is active. Favourite entries still move to the top. My Memories' existing reorder branch is retained unchanged.
- PR #707 merged to Main as `29f3d24e278c15cf27adb7f0e4cd5216ef2018fd`. PR changed only `web-source/index.html` and `diary-web/index.html` (5 insertions and 4 deletions in each file). No data schema, saved records, PIN, notes, photos, or native Android code changed.
- Verified `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `0c6497d0e37801461c39ddbc988d3b9664bda071`).
- `latest.json` now advertises **Web Update 604** with web SHA-256 `06c757578d9cbd376faaf5639bb744c0bf9dcf37bd92a4c59a36c4c5f1f66f96`; feed update commit `e7311c62359500fb28e3367e8ddc64e7245abfc2`. Published source and mirror match the advertised web checksum as written by the web publisher workflow.
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK build, signing, or release was performed.
- **Phone Test: PENDING — NOT marked PASS.** User must update My Diary through Me → Check for Update to Web Update 604, favourite an entry, confirm it moves to the top, then remove Favourite and confirm it immediately returns to its original position without leaving My Documents. Also confirm the original order of other entries remains intact.


## My Documents Favourite Sorting Follow-up — Web Update 605 — Phone Test PASS — 2026-12-06

- Follow-up verification found that the no-search branch of the Documents sorter also needed to keep Favourite entries above non-favourites while restoring each group by original order. Corrected that one line so both states are preserved: Favourite entries remain at the top; removing Favourite immediately returns the entry to its original position among non-favourites.
- PR #708 merged to Main as `c6376d879efe8ef44860e1d3249bc419c26a666e`. PR changed only `web-source/index.html` (1 insertion, 1 deletion). My Memories and other feature logic were not changed.
- Web-only publisher workflow #888 / run ID `47648834113` completed **SUCCESS**. It synchronized `diary-web/index.html` from the source and published **Web Update 605**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `ad28c75e3c81f67a05916e37b92962bea01f551e`).
- Live `latest.json` advertises Web Update **605**, web SHA-256 `cb99a5ad0e9fdeac9e6420b63417217360d0b27031122c0d9817b00ee35684e2`.
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK build, signing, or release was performed.
- **Phone Test: PASS — user confirmed on 2026-12-06.** User confirmed the Web Update 605 phone test passed: favouriting a My Documents entry moves it to the top, and removing Favourite immediately restores it to its original position without leaving My Documents.


## My Documents + My Memories Open Button Duplicate Name Removal — Web Update 606 — Phone Test PASS — 2026-12-06

- User reported that the entry name appeared twice in both 📁 My Documents and 🧠 My Memories: once in the top name badge and again inside the Open control. The agreed behavior is to keep the name in the top badge and show only the Open label in the lower control.
- Minimal web-only change: My Documents Open label is now `📄 Open`; My Memories Open label is now `Open`. Both Open actions/handlers remain unchanged. Edit, Favourite, Delete, previews, downloads, saved data, other Diary sections, Android native source, APK, and MUAZZIN were not changed.
- Safety backup branch: `backup/pre-remove-duplicate-document-memory-open-name-web605-2026-12-06`. Feature branch: `fix/remove-duplicate-open-name-documents-memories-web606-2026-12-06`.
- PR #709 merged to Main as `37aa6861524df561b293668614dde7ab650beca0`. PR diff was limited to `web-source/index.html` (2 insertions, 2 deletions).
- Web-only publisher workflow #889 / run ID `47672420452` completed **SUCCESS**. `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `7656cbf5393f2f90d690dd5b13b9551187241586`). Published labels were verified: the duplicate entry name is absent from both lower Open controls.
- `latest.json` advertises **Web Update 606**, web SHA-256 `e719e616952ef92c8291a9d4da9fd99346babde322856b6e5dfed3258649b491`.
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`. No APK build, signing, or release was performed.
- **Phone Test: PASS — user confirmed on 2026-12-06.** User confirmed Web Update 606 passed on the phone.


## My Documents + My Memories 3D Auto-Fit Open/Download Buttons — Web Update 607 — Phone Test Pending — 2026-12-06

- User requested the existing Kholein/Open and Download controls in both 📁 My Documents and 🧠 My Memories to have a raised 3D button appearance and to size themselves to their own text without clipping.
- Added a scoped style class to the existing My Documents Open button, My Documents image Download button, My Memories Open link, and My Memories image Download button. The controls use a 3D gradient/shadow, intrinsic text-based width, a 100% maximum width, and wrapping on narrow cards so labels remain visible.
- Existing click handlers, open/download logic, file availability conditions, saved records, Edit/Favourite/Delete actions, other Diary sections, native Android source, APK, and MUAZZIN were not changed.
- Safety backup branch: `backup/pre-3d-open-download-buttons-web606-2026-12-06`. Feature branch: `fix/3d-auto-fit-open-download-documents-memories-web607`.
- PR #710 merged to Main as `145c2a9a652c1606bfabf4cbf205e2924938d810`. PR changed only `web-source/index.html` (39 insertions, 3 deletions).
- Published `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `1e504fdd9a6a527148e7e1e82e410cae2b89aa49`). Live `latest.json` advertises **Web Update 607**, web SHA-256 `ac00fdbe95dda95e27c03ac77aa3963e98e4f0c9b2b7228b23c0f92fb8fc2c00`.
- APK remains **My Diary 1.0.232 / versionCode 231**, SHA-256 `df7ae9b434e017883ca448a78434d76d44294614bdcc4ea539835b35912c7a61`; no APK build, signing, or release was performed.
- **Phone Test: PENDING.** User should use Me → Check for Update to receive Web Update 607 and check the Open/Kholein and Download buttons in both sections. Do not mark PASS until user confirms.

# Update Report vs Check for Update — Diagnostic Rule — 2026-12-09

- User clarified that when a new Web Update is visible in the update report, **Me → Check for Update must give a clear, correct result**. An unexplained “Diary pehle se update hai” message creates confusion and must not be accepted as proof by itself.
- **Permanent incident rule:** If this mismatch happens again, investigate it at that time using the exact live phone state and server state. Do not guess the cause, do not label it a user error, and do not change updater code before collecting evidence.
- Record and compare, with timestamp:
  1. The Web Update number shown in the report and the exact message shown by Check for Update.
  2. The live Main `latest.json` values: `webVersion`, `webSha256`, and `webUrl`.
  3. SHA-256 of the phone's installed `filesDir/diary-web/index.html` at the moment Check for Update runs, compared with the live `webSha256`.
  4. The phone's saved `diary_web_updates.webVersion` preference, separately from the installed-file hash.
  5. Whether the updater took the hash-match/refresh path or download/apply path; if downloading, record HTTP response/final URL, downloaded byte count, calculated SHA-256, validation result, file replacement result, and any error.
  6. APK `versionCode` / `versionName` separately. Do not confuse an APK version with a Web Update number.
- **Interpretation:** If installed HTML SHA-256 exactly equals the live `webSha256`, the current web file is already identical to the published file even if the report shows a newer Web Update label; record that evidence and check whether the newer Web Update changed only metadata or actually changed HTML bytes. If hashes differ, “pehle se update hai” is not a valid conclusion until the updater's branch and result are explained. A saved version preference alone is not proof that the installed file is current.
- After identifying the actual cause, add a dated incident note here with the evidence, root cause, narrowly scoped correction (if needed), verification, and user-confirmed phone-test status. Never invent a root cause in advance. Do not mark Phone Test PASS without the user's confirmation.
- This is a **diagnostic/register rule only**. No updater code, web source, APK, user data, or Diary feature was changed by recording this rule.


# User Retention / Cleanup Decision — Keep APK 1.0.233 + Web 660/661 — 2026-12-11

- User explicitly confirmed the retained state is: original My Diary APK **1.0.233 / versionCode 232**, plus successful **Web Update 660** (My Udhaar Hisaab Backup + Restore) and **Web Update 661** (edited-note timestamp label). Both Web 660 and Web 661 were user-confirmed Check for Update PASS and Phone Test PASS; do not delete, roll back, or overwrite either.
- Main `latest.json` remains APK 1.0.233 / code 232 / Web 661. `web-source/index.html` and `diary-web/index.html` remain byte-identical at Git blob SHA `97cc85037497373149bae7a4f928813113d0ff9c`.
- APK build workflow remains intentionally disabled by its job-level `if: ${{ false }}` guard. Do not re-enable or build a newer APK unless the user explicitly changes this instruction.
- Later unapproved candidate work is not part of the retained app or release. Do not merge or publish it.
- Do not erase Git history or unrelated older Web Update history. Keep the 1.0.233 APK and Web 660/661 as the approved retained state. Any further cleanup must preserve those exact assets and the live Web 661 feed.


# Follow-up Cleanup Verification — APK 1.0.234 / 1.0.235 — 2026-12-11

- Rechecked the complete Actions artifact inventory after the user performed deletion: no artifact named for My-Diary 1.0.234 or 1.0.235 remains. The earlier 1.0.234 signed/debug artifacts and 1.0.235 signed/debug artifacts are no longer present.
- Verified the repository root has no `My-Diary-1.0.234.apk` or `My-Diary-1.0.235.apk` file. Main `latest.json` still advertises only APK **1.0.233 / code 232** and Web Update **661**. Root `My-Diary.apk` and `My-Diary-1.0.233.apk` remain the approved binary files (not modified).
- No GitHub Releases were found. No branch matching 1.0.234 was found. Main continues to retain only the approved APK 1.0.233 and Web Updates 660/661.

- No changes to Main source, `latest.json`, APK 1.0.233, Web 660/661, or MUAZZIN.

# Note Edit Save Verification Popup — Web Update 663 — Phone Test PASS — 2026-12-12

- User requested clearer wording for the existing note-save verification popup while retaining the complete before/storage/screen note-count check and report-copy action.
- When an existing note is edited and saved successfully, the popup now displays: `Note Edit Save Ho Gaya.`, `Edit Karne Se Pehle Notes: N The`, `Storage Mein Ab Notes: N Hi Hain`, and `Screen Par Ab Notes: N Hain`, each on separate lines, followed by the `Report Copy Karein` button. For a newly created note, the success heading is `Note Save Ho Gaya.`. Save-failure wording remains unchanged.
- Safety backup branch: `backup/pre-note-edit-save-popup-web662-2026-12-12`. Feature branch: `fix/note-edit-save-popup-clear-report-web663-2026-12-12`. PR #802 merged to Main as commit `1cc74ec3bb338ee6a38fc66a627df21a89fd7322`.
- Only `web-source/index.html` was changed for the feature. Published `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `cfd6d7ebea736213d1361cb064aeb63fcca7bcfe`). Live `latest.json` advertises Web Update **663**, web SHA-256 `9cb53830176e147ec52df7b0b1e657edfe7c053b638374ec1696d304d87e47c5`.
- Publish workflow run #971 (`48919196801`) completed successfully.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build or native-code change was made.
- **Check for Update: PASS — user confirmed on 2026-12-12. Phone Test: PASS — user confirmed on 2026-12-12.**
- Master Register updated to record this confirmed release. MUAZZIN was not touched.


# Compact 3D Header Digital Clock — Web Update 668 — Phone Test Pending — 2026-12-12

- User requested replacing the plain header time/date presentation with a compact 3D digital clock, while keeping it in exactly the same header space. The display remains two lines: live India time in 12-hour format with seconds, then weekday and full date.
- Minimal scoped change: restyled only the existing `diaryMyNotesDigitalClock` wrapper/time/date. Preserved its existing 230px maximum width, margin, padding, gap, time/date font sizes, line heights, India timezone, and one-second refresh. Added a dark purple/gold 3D clock face, inset highlights, raised lower shadow, and gold outline without adding layout border thickness. No other Diary section, saved data, PIN, updater logic, native Android source, APK, or MUAZZIN was changed.
- Safety backup branch: `backup/pre-3d-header-digital-clock-web667-2026-12-12`. Feature branch: `feature/3d-header-digital-clock-web668-2026-12-12`. PR #808 merged to Main as `3a520edb0e1ca7be5bb2701245b344e1939f1b4b`; PR diff was limited to `web-source/index.html` and `diary-web/index.html`, each 3 insertions / 3 deletions.
- Web publisher workflow #980 / run ID `48961330122` completed **SUCCESS** and published **Web Update 668**. Live `latest.json`: webVersion `668`, web SHA-256 `fa7a0fed0dc4215d6788b884cc09c2752b043e5b5cdd6819b48bfec0d8984819`. Published `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `d5627e42bb5ad502535e4c767094749a239b938c`). A follow-up metadata-only update sets the exact Web 668 release description; it does not change the HTML bytes or version.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, signing, or release was performed.
- **Check for Update: PENDING — user must confirm on phone. Phone Test: PENDING — verify the new clock fits the exact previous header space and seconds/date remain visible. Do not mark PASS until user confirms.**


# Header Digital Clock Date Clipping Fix — Web Update 669 — Phone Retest Pending — 2026-12-12

- User reported that the full date line `Saturday, 12 December 2026` was cut off on the left and right in the phone header. Fixed only the existing header clock sizing: wrapper now flexes within the available header width with a 230px maximum and 8px horizontal padding; date line uses responsive 9–11px text, tighter letter spacing, and centered width-constrained layout. The 3D face, time typography, clock position, margin, live India time, seconds, and date content are retained. No other Diary section or data changed.
- Backup branch: `backup/pre-clock-width-fix-web668-2026-12-12`. Feature branch: `fix/header-clock-date-fit-web669-2026-12-12`. PR #809 merged to Main as `8aee3a33beeab6189589ccbb64ce07cd2bb377a6`. Only `web-source/index.html` and `diary-web/index.html` changed (2 additions / 2 deletions each); verified byte-identical, Git blob SHA `a0262844072fb6162a86e0806eba18d4956519c0`.
- Publisher workflow #982 / run ID `48961915573` completed **SUCCESS**. Main `latest.json` now advertises **Web Update 669**, with web SHA-256 `d4c1069728d692021f78289695ebe4f226ec9702e9d23665a1f2d3fcb93c5548` and release notes describing the clipping correction.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build or native Android change was made.
- **Check for Update: PENDING — user confirmation required. Phone Test: PENDING — user must confirm the full weekday/date line is visible without left/right clipping and the clock remains in its original space. Do not mark PASS before confirmation.**
# Header Digital Clock Size Control — Web Update 670 — Phone Test Pending — 2026-12-12

- Added `Clock` as a third target in the existing `Button Set Karein` editor. The existing size slider controls the clock from 75% to 120%; Save persists the selected size and Reset restores 100%. Clock scaling is visual-only (transform) so the existing header flow/position is not re-laid out. The move control is disabled for Clock; the existing Me and × button size and position controls are retained.
- Backup branch: `backup/pre-clock-size-control-web669-2026-12-12`. Feature branch: `feature/header-clock-size-control-web670-2026-12-12`. PR #810 merged as `f0f41bd7ce1630535e6ee89567122469cd416e43`.
- Only `web-source/index.html` and `diary-web/index.html` were changed for the feature; both are byte-identical (final Git blob SHA `0995b01c5820af972719fc89e2664d4578a6be3c`). PR #811 (`fix/header-clock-size-persistence-web670-2026-12-12`) fixed initial-load restoration by including `clock` in the localStorage load loop and applying its saved size on startup; it merged as `2b76014d3f3dcd36e1e1fb313b603b2fe5a5ac2e`. Publisher workflow #986 / run ID `48968494309` completed SUCCESS. Final `latest.json` advertises Web Update 670 with web SHA-256 `48ee2de105bcbce19583a3fc11e3757234101cd930d99af5b91e745c206d4c26`.
- APK remains My Diary `1.0.233` / versionCode `232`, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build or native Android change was made.
- **Check for Update: PENDING — user must confirm Web Update 670 is received on phone. Phone Test: PENDING — verify Clock appears as third target, size slider changes the clock, Save retains it after reopening, Reset restores default, date remains fully visible, and Me/× controls plus other Diary functions remain unchanged. Do not mark PASS until user confirms.**



# Button Set Karein Clock Target Selection Fix — Web Update 671 — Check for Update PASS / Phone Test PASS — 2026-12-12

- User confirmed **Check for Update: PASS** and **Phone Test: PASS** on 2026-12-12 for Web Update **671**.
- Fix: In the existing `Button Set Karein` editor, selecting `Clock` now selects the Clock target independently instead of falling back to `Me`. The Clock size slider (75%–120%), Save, Reset, and existing Me/× controls are retained.
- Live Main `latest.json` was rechecked: `webVersion` **671**; web SHA-256 `b6f20db612e0d453e454a371a75f456b6716ec370fa7bcdcde1df3ff0fec2127`; release notes identify the Clock target-selection correction.
- Rechecked Main web files: `web-source/index.html` and `diary-web/index.html` are byte-identical, both Git blob SHA `ec5940443e5d5169e8ce5a226791c9bc176a005b`.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native-code change, or APK release was performed.
- Register-only documentation update; no app source, live feed, APK, saved data, or MUAZZIN was changed.


# Button Set Karein — Clock Drag Position Control — Web Update 672 — Phone Test Pending — 2026-12-12

- User identified that Web Update 671 allowed the Clock target to be selected and resized but did not let the Clock be moved like the existing Me and × controls. Confirmed in Main source: Clock's move control was disabled, and the pointer-drag handler covered only Me and ×.
- Implemented the missing Clock position control: selecting Clock now enables **Position badalne ke liye**; the Clock can be dragged by touch/pointer within the Diary header. Its x/y position is stored in the existing `diaryHeaderButtonLayoutV1` settings and restored on load. Save persists the position; Reset returns it to the default centered position. Existing Clock size control (75%–120%) remains.
- Me and × drag/size behavior was not changed. The change is limited to the existing header layout editor and its Clock target handling. No note data, photos, PIN, native Android source, APK, unrelated Diary features, or MUAZZIN files were changed.
- Safety backup branch: `backup/pre-clock-position-web672-register-2026-12-12`. Feature branch: `fix/clock-position-drag-button-set-web672-2026-12-12`. PR #814 merged to Main as `5b66ed9b57f4764addee2e5a8ed875e22effd301`.
- Web publisher workflow #989 / run `48971134272` completed **SUCCESS**. Main `latest.json` advertises Web Update **672**, web SHA-256 `dd30438fca92d15f92955c6fbaafafa1f288e50a008bcea30520628208b081ba`. Main `web-source/index.html` and `diary-web/index.html` are identical at Git blob SHA `d9ef50514518d88791a9d64cc9149e3c80aba49f`.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, signing, or release was performed.
- **Check for Update: PENDING — user confirmation required. Phone Test: PENDING — user must confirm Clock can be dragged to a chosen position, Save retains it after reopening, Reset restores the default position, size adjustment remains functional, and Me/× controls remain unchanged. Do not mark PASS until user confirms.**
- Register records implementation and publishing status only; it does not claim device validation. My Diary only; MUAZZIN untouched.


# Me Menu Dropdown Downshift — Web Update 673 — Phone Test Pending — 2026-12-12

- User clarified that the complete dropdown page opened by tapping the Diary Me button should continue opening exactly as before, with all its existing contents, design, buttons, and settings unchanged; only the dropdown itself should sit a few pixels lower so the Clock is easier to reach and drag.
- Minimal change: moved the complete #diaryDiaryMePanel dropdown 10px lower by changing its offset from 8px to 18px below the Me button. No dropdown contents, dimensions, visual design, scroll behavior, or button actions were changed. No Clock drag/size logic, Me/× controls, note data, photos, PIN, native Android source, APK, unrelated Diary features, or MUAZZIN files were changed.
- Safety backup branch: backup/pre-me-menu-downshift-web673-2026-12-12. Feature branch: fix/me-menu-downshift-clock-clearance-web673-2026-12-12. PR #816 merged to Main as 6c0926b5254b0a1ba5b26d099250fad714deeb28.
- Web publisher workflow #991 / run 48972498038 completed SUCCESS. Main latest.json advertises Web Update 673, web SHA-256 e133bf750b9a60482fb82ecbca562b437bd64955b2e5255f67660f5e69ebfae8. Main web-source/index.html and diary-web/index.html are byte-identical at Git blob SHA 6ca348fefb798e53cb803d06a1a3f44d096d8a09; both contain the 10px dropdown offset.
- APK remains My Diary 1.0.233 / versionCode 232, SHA-256 75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, signing, or release was performed.
- Check for Update: PENDING — user confirmation required. Phone Test: PENDING — user must confirm the Me dropdown still opens normally with all contents intact, is slightly lower, and leaves enough access to select and drag Clock; verify Me/× and other menu buttons remain unchanged. Do not mark PASS until user confirms.
- Register records implementation and publishing status only; it does not claim device validation. My Diary only; MUAZZIN untouched.


# Me Settings Page Below Full Heading Border — Web Update 674 — Phone Test Pending — 2026-12-12

- User clarified the complete page opened by the Me button must begin below the bottom border of the entire Diary heading, including the Clock; not merely be shifted a few pixels relative to the Me button.
- Minimal structural adjustment: the full Me settings panel is now a direct child of the Diary heading instead of a child of the Me-button wrapper. It is positioned 8px below the heading's bottom border. The Me button remains in its original wrapper, so its own saved position/size controls remain intact. All panel contents, design, buttons, and settings remain unchanged. Clock drag/size logic, Me/× behavior, note data, photos, PIN, native Android source, APK, unrelated Diary features, and MUAZZIN were not changed.
- Safety backup branch: backup/pre-me-menu-below-heading-border-web674-2026-12-12. Feature branch: fix/me-menu-below-heading-border-web674-2026-12-12. PR #818 merged to Main as 9a52c39d334cffb32b043242ea690aeb18e0bfc1.
- Web publisher workflow #993 / run 48973178147 completed SUCCESS. Main latest.json advertises Web Update 674, web SHA-256 f5071621e8940c011e3c5c26d3a04faf3e7e539187428632256c1e5ff5fbcc5b. Main web-source/index.html and diary-web/index.html are identical at Git blob SHA 3e9cfd936e5eb895de9bfbcd7cdc65e29fd98eb1.
- APK remains My Diary 1.0.233 / versionCode 232, SHA-256 75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, signing, or release was performed.
- Check for Update: PENDING — user confirmation required. Phone Test: PENDING — user must confirm the complete Me panel opens below the entire heading/Clock border, remains fully visible and usable, and the Clock can be selected and dragged without the panel covering it; confirm Me/× controls and all menu buttons remain unchanged. Do not mark PASS until user confirms.
- Register records implementation and publishing status only; it does not claim device validation. My Diary only; MUAZZIN untouched.

# Button Set Karein — Clock Drag Keeps Diary Heading Fixed — Web Update 676 — Check for Update PASS / Phone Test PASS — 2026-12-12

- User confirmed the Clock drag correction worked with positive feedback and explicitly confirmed **Check for Update: PASS** on 2026-12-12. Record this as **Phone Test: PASS** based on the user's confirmation that the heading remains fixed while the Clock moves independently.
- Root cause: when the Clock was dragged, setting it to `position:absolute` removed it from the header's normal layout flow and collapsed the space it had occupied. This caused the full Diary heading/border layout to shift.
- Minimal fix: preserve the Clock's original flow space using an invisible, non-interactive spacer while the Clock has a saved/moved position; remove the spacer when the Clock is reset to its default position. The Clock itself remains independently movable.
- Scope limited to the Clock's existing drag/layout handling in `web-source/index.html` and `diary-web/index.html`. The two mirrored HTML files are byte-identical (Git blob SHA `971244654ccb6eb5e361d2b6561ea79ce9844c1c`). The source SHA-256 is `5f271bc6cadbe40eebf4729ca18dda690f881d28c630337020770b485c3f4b9f`.
- Safety backup branch: `backup/pre-clock-drag-heading-layout-web676-2026-12-12`. Feature branch: `fix/clock-drag-preserve-diary-heading-web676-2026-12-12`. PR #823 merged to Main as `f57268fe9e9133610897c45e17c84e9c33430cbb`.
- Web publisher workflow #998 / run `48981656522` completed **SUCCESS**. Main `latest.json` advertises Web Update **676** with the same source SHA-256 above. Publisher confirmed the published mirror and checksum already matched the source. No APK build was performed.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No native Android source, saved diary data, photos, PIN, Me/× controls, Clock design/size settings, unrelated Diary features, or MUAZZIN files were changed.
- **Check for Update: PASS — user confirmed. Phone Test: PASS — user gave positive confirmation of the Clock/heading behavior.**
- Register-only documentation update. My Diary only; MUAZZIN untouched.


# Button Set Karein — Saved Clock Reopen Keeps Full Heading Height — Web Update 677 — Phone Test Pending — 2026-12-12

- User reported that after moving the Clock and saving its position, closing and reopening My Diary made the heading background shrink and the Clock sit partly below it. Source inspection confirmed the cause: the initial saved-layout restore ran while the header was detached from the document, so the invisible Clock flow spacer was measured at zero width/height and stayed collapsed after attachment.
- Minimal fix: expose a scoped Clock-layout reapply callback and invoke it on the next animation frame after the Diary overlay is attached to `document.body`. This remeasures the spacer at the Clock's rendered dimensions, preserving the full heading background and keeping the saved Clock aligned. Existing saved x/y/size values are retained; Me and × controls and unrelated Diary features are unchanged.
- Safety backup branch: `backup/pre-clock-reopen-heading-height-web677-2026-12-12`. Feature branch: `fix/clock-reopen-heading-height-web677-2026-12-12`. PR #824 merged to Main as `148b508b55415be9ce1e6f29d6046bc879dfe015`.
- Web publisher workflow #1000 / run `49008408227` completed **SUCCESS**. Main `latest.json` advertises Web Update **677**, SHA-256 `d3c26cfea5ae95949235a9b76eeb5bbfd895d2e03c7f0887819eba5be291a50b`. Publisher verified the source/mirror/checksum already match; no APK build was run.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `2404c77ddff4ca34fa9092030b57e33dcbcb6f3d`).
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No native Android source, APK, saved notes/photos, PIN, Me/× controls, or MUAZZIN files were changed.
- **Check for Update: PENDING — user confirmation required. Phone Test: PENDING — user must confirm that after saving a moved Clock, fully closing and reopening Diary keeps the full heading background at its original height and the Clock fully inside the heading at its saved position; also confirm Clock size and Me/× controls remain normal. Do not mark PASS until confirmed.**
- My Diary only; MUAZZIN untouched.


# Button Set Karein — Clock Spacer Measured Only After Diary Overlay Opens — Web Update 678 — Phone Test Pending — 2026-12-12

- User reported that Web Update 677 did not resolve the reopen issue: after moving/saving the Clock, closing and reopening Diary still caused the heading background to shrink and the Clock to sit partly below it. Rechecked the actual Main source and identified why the previous correction failed: its `requestAnimationFrame` ran in `makeOverlay()` immediately after appending the overlay to the document, while the overlay was still closed/hidden. Layout measurements therefore remained zero.
- Corrected minimal fix: removed the too-early hidden-overlay measurement. Added `refreshDiaryClockSpacerAfterOpen(overlay)`, which remeasures the existing saved Clock spacer on the next animation frame only after the overlay has its `open` class. Called it from the normal Diary open path and the existing favourite-notes overlay open path. This preserves the existing Clock's saved x/y/size and spacer styling while measuring against the visible, rendered heading. No heading CSS/design, Me/× controls, note data, photos, PIN, or unrelated Diary features were changed.
- Safety backup branch: `backup/pre-clock-open-after-visible-remeasure-web678-2026-12-12`. Feature branch: `fix/clock-spacer-measure-after-overlay-visible-web678-2026-12-12`. PR #825 merged to Main as `5faa2a01782c9be154770469288afb1b993f6e85`.
- Web publisher workflow #1002 / run `49008963850` completed **SUCCESS**. Main `latest.json` advertises Web Update **678**, SHA-256 `418d068b77737b87be511351b7caddbb4bb4d53334b38c7fdbe363ab1e79e54c`. Main `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `7e60d97631cb888c8b5be22158c3e2c0ee27f87e`).
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. Web-only change; no APK/native build or release. My Diary only; MUAZZIN untouched.
- **Check for Update: PENDING — user confirmation required. Phone Test: PENDING — user must confirm that after saving a moved Clock and fully closing/reopening Diary, the heading background remains full-size and the Clock stays fully inside it at its saved position. Also confirm Clock size and Me/× controls remain normal. Do not mark PASS until confirmed.**



# Button Set Karein — Saved Clock Keeps Full Diary Heading After Reopen — Web Update 679 — Check for Update PASS / Phone Test PASS — 2026-12-13

- User confirmed on 2026-12-13: **Check for Update: PASS** and **Phone Test: PASS** for the latest Clock correction.
- The correction addresses the saved Clock spacer measurement after Diary opens: the spacer is remeasured after the Diary overlay is visibly open and its layout has settled, preserving the full Diary heading background and the Clock's saved position when Diary is closed and reopened.
- Main `latest.json` was checked live and advertises **Web Update 679**. Web SHA-256: `8b8ea0ff512fefa9810f655956972f0de21901333aad6261159632329b02e7b4`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `3697841c76096c294a9bba05a121bf6061ff3af0`).
- Web-only publisher workflow #1004 / run `49010134265` completed **SUCCESS** on 2026-12-12. The published update is Web 679, titled “Clock spacer correction”.
- APK remains **My Diary 1.0.233 / versionCode 232**, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android change, or release was performed.
- **Check for Update: PASS — user confirmed 2026-12-13. Phone Test: PASS — user confirmed 2026-12-13.**
- Register-only documentation update. My Diary only; MUAZZIN untouched.


## Correction — updater ENOENT diagnosis and no-APK constraint — 2026-12-13

- User explicitly reiterates: **do not build an APK**. Do not request APK approval again or imply that Web 685 can repair installed native Kotlin code.
- Web 684 did not install on the user's phone. Exact reported error: `/data/user/0/com.personal.diaryapp/files/diary-web/index.html.part: open failed: ENOENT (No such file or directory)`. Phone Test remains FAIL / not PASS.
- Source inspection confirms the native updater only creates `diary-web` when `!dir.exists()`, then immediately opens `index.html.part`. It does not verify `dir.isDirectory()` and has no single-flight guard around concurrent downloads. These are source-level weaknesses consistent with the error, **not proof of the exact on-device filesystem condition**.
- A web-only payload cannot modify this already-installed Kotlin updater. With the user's no-APK instruction, do not claim the native ENOENT is fixed, do not bump the web version as a pretend fix, and do not change unrelated code. Keep Web 684 as published-but-not-installed until a genuinely APK-free path is demonstrated.

# My Diary — Web Update 683 — Check for Update PASS / Phone Test PASS — 2026-12-13

- User explicitly confirmed: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **683**.
- Confirmed live Main latest.json advertises Web Update 683; web SHA-256: 4a8613864de61c84a1e59fba172343361a366b2746ec61fcff47ec6f4d029d61.
- APK remains My Diary **1.0.233 / versionCode 232**; no APK build or change.
- This confirmation applies to Web 683's button-label change in **🗑️ Delete Ki Huwi Note**: **Hamesha Ke Liye Hataayein**. No additional feature change is recorded.
- My Diary only; MUAZZIN untouched.


# My Diary — “Meri Diary” Golden 3D Heading — Web Update 692 — Publication SUCCESS — 2026-12-14

- User-requested visual-only change: the “Meri Diary” heading immediately above the existing Clock now has a raised golden gradient, subtle highlight, dimensional shadow, and soft glow. It remains on one line. No font-size, position, spacing, Clock styling/logic, or other feature was intentionally changed.
- Change is limited to CSS for `#diaryMyNotesPanel #diaryMyNotesHeading`; a harmless HTML comment was added only to trigger the publisher after a concurrent-push race. No application logic or native code changed.
- Safety backup branch: `backup/pre-meri-diary-golden-title-web692-2026-12-14`. Feature branch: `fix/meri-diary-golden-title-web692-2026-12-14`. PR #855 merged to Main; merge commit `9ee995c586d33e087032d5b6e79e94b1aa473b79`.
- Publisher workflow #1037 / run `49275703852` completed **SUCCESS**. Published commit: `aeb4474`. Publisher log reports SHA-256 `931f7119a96d48e04a33990a1d4a1290654303fe86f84ca2e765ad7a66101937`; Main `latest.json` advertises Web Update **692** with the same checksum.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical as verified by matching Git blob SHA `5f7618e1559ede0070377007584e95e8d81f7876`. Both contain the heading style. `latest.json` JSON parsed successfully when validated by the publisher.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 unchanged: `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native change, or release.** My Diary only; MUAZZIN untouched.
- **Publication: PASS. Check for Update: PENDING. Phone Test: PENDING.** Do not mark either user-side test PASS until the user confirms. After updating, verify the gold heading looks correct, stays one line/not clipped, and the existing Clock position/size and header controls remain unchanged.


# My Diary — “Meri Diary” Clock-Matched 3D Button — Web Update 693 — Publication Verified / User Tests Pending — 2026-12-14

- User rejected the Web 692 golden-text treatment and clarified: keep the earlier/original heading text colour, but give “Meri Diary” the same raised 3D button finish as the existing Clock. The Web 692 gold-gradient text styling was replaced; the new heading uses the original text colour with a dark raised button surface, gold edge, inset highlight, and dimensional shadow. No heading wording change. No Clock styling, position, size, or behavior change intended.
- Scope: CSS only for `#diaryMyNotesPanel #diaryMyNotesHeading` in `web-source/index.html` and the synchronized `diary-web/index.html`. No application logic, native Android code, notes/photos/PIN/data, unrelated Diary features, or MUAZZIN files changed.
- Safety backup branch: `backup/pre-meri-diary-clock-3d-web693-2026-12-14`. Feature branch: `fix/meri-diary-clock-matched-3d-web693-2026-12-14`. PR #856 merged to Main as `b5824e39b6e4509e1bf45299aba49bffe24e9f75`.
- A follow-up publisher-trigger PR #857 was merged as `b43e17775c0909e8ef8d2265e262cff5c8b6c483`. Publisher run #1038 / run ID `49277218808` completed SUCCESS, but its log only repaired the stale Web 692 checksum for its earlier checkout; it did not by itself prove Web 693 publication. Subsequent live Main verification confirms `latest.json` now advertises Web Update **693** with web SHA-256 `1afa814f060c7b13199b9aeb31a188ff57d4ecbb1eb7ff9930d61c63d81b1d30`.
- Live Main `web-source/index.html` and `diary-web/index.html` are byte-identical (both Git blob SHA `93bb52cf0c5f6a8e51e1007c8d82ab33afd2983c)); both contain the Web 693 clock-matched style. Live `latest.json` is valid JSON and advertises webVersion 693 with the same published bundle checksum.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 unchanged: `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native change, signing, or release.
- **Publication metadata/source/mirror verification: PASS. Check for Update: PENDING. Phone Test: PENDING.** User must confirm the heading retains the original colour, matches the Clock's 3D button appearance, remains on one line/not clipped, and Clock/heading controls behave as before. Do not mark user-side tests PASS until confirmed.
- My Diary only; MUAZZIN untouched.



# Note Lock — Wrong-PIN Inline Feedback — Web Update 697 — Check for Update PASS / Phone Test PASS — 2026-12-15

- User confirmed on 2026-12-15: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **697**.
- The change fixes the wrong-PIN feedback for Note Lock by using the existing inline status element directly. PIN verification behavior and the existing Note Lock UI are preserved; no new popup or visible UI was added.
- Live Main `latest.json` was checked: `webVersion` is **697** and `webSha256` is `76f177ca3a32b9182cda4c9cfb4da16396b3c777e1fc0f2a98a51c1d9954b131`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `7d1926da198bd8797235d36d9efc67025c97eafc`. Both include the existing Web 696 heading-selection correction and the Note Lock update trigger; no mirror mismatch was found.
- The immediately preceding Note Lock change commit is `5f2a0679baf9b2c11cbb6cf68b10b90cdd92d81b`; publication was followed by the Web 697 manifest update. This register records user-side PASS from the user's explicit confirmation; it does not claim an independently witnessed phone session.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native Android change, signing, or release was performed.**
- Safety backup branch for this register-only update: `backup/pre-register-web697-phone-pass-2026-12-15`; its register blob was verified identical to Main before editing.
- Register-only documentation update. My Diary only; MUAZZIN untouched.


# My Diary — Note Wrong-PIN Centered Popup — Web Update 698 — Check for Update PASS / Phone Test PASS — 2026-12-15

- User explicitly confirmed on 2026-12-15: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **698**.
- The Note-only wrong-PIN feedback now appears in the centered purple/gold Note-style popup; the user confirms the update and phone test passed. This records the user's device confirmation and does not imply an independently witnessed phone session.
- Publication verification remains: live Main `latest.json` advertises Web 698 with SHA-256 `a661f0da5de9349cddcfad61526b9ff63aafb818fa8a7c0380bb55892a0920ad`; `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `077a45efabf15fc106f4213ef47882627790018a`.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build or native Android change. My Diary only; MUAZZIN untouched.
- Safety backup branch for this register-only update: `backup/pre-register-web698-phone-pass-2026-12-15`; its register blob was verified identical to Main before editing.
- **Check for Update: PASS — user confirmed 2026-12-15. Phone Test: PASS — user confirmed 2026-12-15.** Register-only documentation update.


- User requested a Note-only correction: the wrong Note Lock PIN feedback now appears in a centered popup matching the existing purple/gold centered error-popup style. The popup uses the existing Close label and restores focus to the Note PIN input after dismissal.
- Checked the Note flow before editing: the Favourite/Secret Name wrong-name flow the user mentioned does not exist inside Note. No Favourite Name or Diary PIN flow was changed.
- Only the Note-scoped `showNotePinInlineError()` helper was changed. PIN comparison/hash verification, unlock state, timers, recovery, saved notes/data, common popup helper, and all non-Note features were left unchanged.
- Safety backup branch: `backup/pre-note-wrong-pin-popup-web697-2026-12-15`; verified the pre-edit source/mirror and Register were backed up before changes. Feature PR #892 merged as `90ac7a97a9c24636a34b0d6d921394a7439d901a`. Publisher-trigger PR #893 merged as `2bce9297fa8e6b08fd20c78d73e75fb96c37028f`.
- Web-only publisher workflow #1072 / run `49448124207` completed **SUCCESS**. Published Web Update **698** with SHA-256 `a661f0da5de9349cddcfad61526b9ff63aafb818fa8a7c0380bb55892a0920ad`.
- Main `latest.json` advertises `webVersion: 698` and the same SHA-256. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `077a45efabf15fc106f4213ef47882627790018a`. JavaScript parse check passed for both inline script blocks.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native change, signing, or release.** My Diary only; MUAZZIN untouched.
- **Publication: PASS. Check for Update: PENDING. Phone Test: PENDING.** User should confirm Web 698 installs and that only the wrong Note PIN message appears centered in the Note-style popup, closes correctly, and returns focus to the PIN field. Do not mark user-side tests PASS until the user confirms.


# My Diary — Private Locker Entry Card Stable Horizontal Layout — Web Update 706 — Phone Test Pending — 2026-12-15

- User reported that Private Locker entry cards appeared to shift left/right after the Web 705 button-width correction. Historical comparison against Web 696 confirmed the earlier responsive action-row sizing: three equal flex buttons with `flex:1 1 0`, `min-width:0`, `max-width:100%`, wrapping labels, and a full-width action row.
- Restored that responsive sizing only inside `privateLockerShowEntries()`: action row uses the historical full-width, equal-width three-button layout; button labels can wrap rather than forcing intrinsic-width overflow. Kept the current requested button order **Edit Karein → Favourite → Hataayein**, current labels, colours, handlers, and long-press menu.
- No entry-card outer layout, card width/margins, content, sorting, search, filters, data/encryption, PIN, other features, or native Android files changed.
- Safety backup branch: `backup/pre-entry-card-stable-web705-2026-12-15` (pre-edit Main snapshot). Feature branch: `fix/private-locker-entry-card-stable-layout-web706-2026-12-15`.
- **Publication: PENDING. Check for Update: PENDING. Phone Test: PENDING.** Do not report success until the Web 706 publisher result and user's phone confirmation are available.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`. No APK build or native Android changes. My Diary only; MUAZZIN untouched.


# My Diary — Clock Date/Time First Paint — Web Update 709 — Phone Test Pending — 2026-12-15

- User reported that the Clock wrapper opens immediately but its date and time text both appear after approximately 1–2 seconds.
- Inspected the actual Clock initializer in `web-source/index.html`. The existing `updateDiaryHeaderClock()` synchronously formats both the India time and date; previously the wrapper was appended to the header before this first update. Changed only the order: run the existing first update before appending the wrapper, so the first rendered Clock box is populated. Existing timezone, date/time formats, text, styles, one-second refresh interval, and removal behavior are unchanged.
- Feature PR #920 merged as `bab71d2a354e83862636fd54e5e7da06520e48ff`. Changed only `web-source/index.html` (2 additions, 1 deletion). Safety backup branch: `backup/pre-clock-first-text-before-append-web708-2026-12-15`, preserving the pre-edit Web 708 source.
- Web-only publisher workflow run #1090 / run ID `49608422530` completed **SUCCESS**. Main `latest.json` advertises Web Update **709**, SHA-256 `d9d368fbefb657ae5bd22388b044b717a8043300e34b457c3d13850a4e57f337`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `14d93bb891d1e9553ce8e280886aec01d1c53c7d`. Manifest and both mirrored files were checked after publication. Workflow publish job completed successfully.
- **Publication: PASS. Check for Update: PENDING. Phone Test: PENDING.** User must test on the phone that the Clock date and time are visible immediately when it opens. Do not mark either user-side test PASS until explicitly confirmed.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`. No APK build, native Android change, signing, or release. My Diary only; MUAZZIN untouched.


---

# My Diary — Restore Web Update 714 / Roll Back Web 715–717 — 2026-12-16

- User reports Web Updates **715, 716, and 717** are faulty and confirms **Web 714** is the last preferred working version; requested a direct return to Web 714.
- Pre-rollback safety backup branch: `backup/pre-rollback-web714-2026-12-16`, created from Main commit `6a528fbd79c5e433c4da62c2f33c7804c0eab75c`. The backup preserves the then-current Web 717 source, mirror, manifest, and register.
- Verified the exact Web 714 snapshot from commit `473094ed40c1456824bd804e51b4a3e561e699e4`: `web-source/index.html` and `diary-web/index.html` are byte-identical (Git blob SHA `6f8e7075555bbbf173dc838add023bc83c8b3972`); the Web 714 manifest advertises webVersion `714` and web SHA-256 `1bad91b07353a830a9b417a57604eae75f1a78ffb2c68cab7e3ee794d7353d6d`.
- The only application-source differences between Web 714 and the current Web 717 bundle are the Note font-family dropdown auto-fit changes: dropdown width CSS, the `fitFamily()` helper, and its call during format sync. The rollback restores the exact Web 714 HTML bytes in both mirrored paths and restores the matching Web 714 `latest.json` metadata; it does not edit unrelated features.
- Web 715–717 commits remain in Git history for audit/rollback safety, but are removed from the active update channel by restoring the Web 714 bundle and manifest. This is a release rollback, not destructive deletion of repository history.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`; APK SHA-256 remains `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android change, signing, or release is included.
- **Rollback preparation: PASS. Publication: PASS. Check for Update: PASS (user-confirmed 2026-12-16). Phone Test: PASS (user-confirmed 2026-12-16).** The rollback PR #936 was merged as `517e6f5d4782f79b03cc4d185e6879e0c8b8704a`; publisher workflow run `49836184466` completed SUCCESS. Post-publication Main verification confirms `latest.json` webVersion `714`, advertised SHA-256 `1bad91b07353a830a9b417a57604eae75f1a78ffb2c68cab7e3ee794d7353d6d`, and byte-identical `web-source/index.html` / `diary-web/index.html` (Git blob SHA `6f8e7075555bbbf173dc838add023bc83c8b3972`). User explicitly confirmed Check for Update PASS and Phone Test PASS on 2026-12-16. Web 714 is the active update; Web 715–717 are rolled back from the active channel. Their commits remain in Git history for audit/backup; no destructive history deletion. APK remains unchanged; no APK build or native Android edit.
- My Diary only; MUAZZIN untouched.


# My Diary — Button Set Karein Editor Isolation — Web Update 724 — Check for Update PASS / Phone Test PASS — 2026-12-17

- User explicitly confirmed on 2026-12-17: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **724**.
- The Button Set Karein opener must open only its own editor. The independent **☷ Header Hide / Show** and **🎨 Heading BG Colour** controls remain separate and retain their own behavior. This records the user's confirmation of the Web 724 result; it does not claim an independently witnessed phone session.
- Live Main `latest.json` was checked: `webVersion` is **724** and `webSha256` is `bd06f89f3183c9bc98fc9082525ebdff2e442ad539a45d8e8f2abedbf68f1888`.
- Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `b3dae9449ef165ec76b0b87c807a2086fc9c2f9d`.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native Android change, signing, or release was performed.
- Safety backup branch: `backup/pre-web724-user-pass-register-2026-12-17`; its register blob was verified identical to the pre-edit Main register before this documentation change.
- **Check for Update: PASS — user confirmed 2026-12-17. Phone Test: PASS — user confirmed 2026-12-17.** Register-only documentation update. My Diary only; MUAZZIN untouched.


# My Diary — Historical Approved Baseline: Web Update 737 — Superseded by Web 738 and Web 739

- This section records the historical Web 737 approval only. It is superseded as the active release by Web Update 738, and then Web Update 739. Do not treat Web 737 as the currently installed/live update.
- Exact active source and mirror: `web-source/index.html` and `diary-web/index.html`; both have Git blob SHA `dff404b8dec4fba3f828d0ccc44be65c1b2cac8d`.
- Web Update 739 is the live update. Web 738 remains the approved preceding release containing the heading-opening jump fix; Web 739 preserves that fix and changes only the Diary Lock off PIN prompt text. Earlier superseded experiments remain historical only.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build or native change was made during this rollback.
- Rollback PR #989 merged as `e255279fe5bd3c08b95e3e2a45bda99f5c94808a`; publisher workflow #1139 / run `50072904548` completed SUCCESS. Source/mirror/feed verification PASS. User-confirmed Check for Update and Phone Test PASS.
- Pre-cleanup Register backup: `backup/pre-web737-register-cleanup-2026-12-17`. Historical archive created in commit `d8b2b1404491d6eed81e73e65b584f97382875ec`.
- **Historical instruction — superseded:** The earlier direction to start future work from Web 737 applied only at that historical point and is no longer active. The current approved/live base is Web Update **754**. For every future change, first re-read this Master Register and verify live `latest.json`, source, mirror, and a fresh safety backup; then make only the requested minimal change and regression-check existing working features. My Diary only; never touch MUAZZIN.



# My Diary — Remove PIN Entry Disclaimer Paragraph — Web Update 754 — Check for Update PASS / Phone Test PASS — 2026-12-20

- Approved base for this change: live Web Update **753** on My Diary only. The only application edit removes the single visible PIN disclaimer paragraph from the shared PIN-entry form used by Personal Calendar, My Kharcha, My Udhaar, My Documents, and My Memories. No PIN verification, setup, recovery, access-control logic, saved data, notes, photos, buttons, or native Android code was changed.
- The source change was reviewed in PR **#1033**, merged to Main as commit `6b2e145d5526d4264274a9525d11457b51096d2e`. Only `web-source/index.html` changed in that merge. Pre-change safety backup branch: `backup/pre-pin-disclaimer-removal-web753-2026-12-20`.
- Publisher workflow **#1178** / run **50623776446** completed **SUCCESS**. The workflow published a web-only update; no APK build was run.
- Main `latest.json` now advertises Web Update **754** with web SHA-256 `930254372976fc19b0cbfc25e416bca2c9cc609d62e28d8485286fe47e3140b6`. Main `web-source/index.html` and `diary-web/index.html` were fetched after publication and are byte-identical (both Git blob SHA `89b1613153c19cb5d900543a634f4dcbc830c02c`; both 814,877 characters).
- User explicitly confirmed on **2026-12-20**: **Check for Update: PASS** and **Phone Test: PASS**.
- APK remains My Diary **1.0.236 / versionCode 235**, package `com.personal.diaryapp`; no APK build, native Android change, signing, or release was performed.
- This Web 754 entry supersedes the earlier historical Web 737 note's instruction to use Web 737 as the future-work base. The live release at this point is Web **754**; any future change must first re-read this Register and verify live `latest.json`, source, mirror, and a fresh safety backup.
- My Diary only; MUAZZIN untouched.

# My Diary — Restore Active APK Update Target to 1.0.236 — Web 754 Preserved — 2026-12-20

- User requested restoring the previously approved APK 1.0.236 as the active update target, without building a new APK and without changing the approved Web Update 754 bundle.
- Before editing this Register, safety backup branch `backup/pre-apk-rollback-1.0.236-web754-2026-12-20` was checked; its Register blob SHA exactly matched the pre-edit Main Register blob SHA `7b0043faa0fad8dc5565e08ac2ceeef4ae4961d1`.
- Verified the existing GitHub file `My-Diary-1.0.236.apk` is a real APK ZIP (not a Git LFS pointer), size **2,150,855 bytes**, SHA-256 **33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9**. This exactly matches the previously approved APK 1.0.236 artifact hash.
- Updated Main `latest.json` to advertise APK **1.0.236 / versionCode 235**, URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.236.apk`, and the verified APK SHA-256 above. The active web fields were preserved unchanged: Web **754**, SHA-256 **930254372976fc19b0cbfc25e416bca2c9cc609d62e28d8485286fe47e3140b6**.
- Post-write Main verification confirms `latest.json` now points to APK 1.0.236 and Web 754. The APK file itself was not rebuilt or modified; no APK build, signing, or native Android change was performed. Web source and mirror were not changed.
- **Manifest pointer restoration: PASS (GitHub read-back verified). Check for Update / Phone Test for this pointer restoration: not yet user-confirmed; do not record as PASS until the user tests.** The earlier user-confirmed Web 754 Check for Update and Phone Test PASS remains valid for Web 754.
- My Diary only; MUAZZIN untouched.


# My Diary — APK 1.0.236 Active Update Target — Check for Update PASS / Phone Test PASS — 2026-12-20

- User explicitly confirmed on **2026-12-20**: **Check for Update: PASS** and **Phone Test: PASS** after restoring the active APK update target to the previously approved My Diary **1.0.236 / versionCode 235**.
- Active Main `latest.json` was verified after the pointer restoration: `versionName` **1.0.236**, `versionCode` **235**, APK URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/main/My-Diary-1.0.236.apk`, and APK SHA-256 **33aca942b6de699ba17f68f4b230c3b006dc0429468cad2165a0b902aa168ef9**.
- Web Update **754** remains active and unchanged; advertised web SHA-256 **930254372976fc19b0cbfc25e416bca2c9cc609d62e28d8485286fe47e3140b6**. Main `web-source/index.html` and `diary-web/index.html` remain byte-identical at Git blob SHA `89b1613153c19cb5d900543a634f4dcbc830c02c`.
- This entry records the user's PASS confirmation for the active update target. No APK was built, signed, or modified. No web source or mirror changes were made. My Diary only; MUAZZIN untouched.
- Pre-edit Register safety backup branch: `backup/pre-apk236-phone-pass-register-2026-12-20`; its Register blob SHA `7a9431fad2304ecd1342faf5e8e5889a953ed4f9` was verified identical to Main immediately before this Register update.


# My Diary — Header Hide / Show Text Size 12px — Web Update 755 — 2026-12-20

- Approved base: live Web Update **754**, APK **1.0.236 / versionCode 235**. User requested reducing the text size within the existing **☷ Header Hide / Show** control to **12px**.
- Requested change: reduce only the text of the two inner options (**Clock Button** and **Meri Diary Button**, including their Show/Hide labels) to 12px. Implementation also unintentionally changed the outer **☷ Header Hide / Show** trigger text to 12px; the user explicitly clarified that this outer trigger was not part of the request. This was an assistant error, not an approved design change. The current Web 755 bundle still contains that unintended outer-trigger size change; correction is to be discussed separately. No visibility behavior, saved preferences, notes, photos, PINs, data, or native Android code changed.
- Pre-edit safety backup branch: `backup/pre-header-hide-show-12px-web754-2026-12-20`. Its Master Register blob SHA `3df6f3167ed923e46e591aa65e97bf17d5734bd6` was verified identical to Main immediately before this Register update.
- Feature PR **#1038** merged to Main as `0a7fbc1d25b5e2b4550313c330378594c9a92569`. Only `web-source/index.html` and `diary-web/index.html` were changed in the feature PR; both were fetched back and verified byte-identical at Git blob SHA `47f210d51fb3441265e96e144f2bed7db434c539`.
- Web-only publisher workflow **#1182** / run **50651256730** completed **SUCCESS**. Main `latest.json` now advertises **Web Update 755** with web SHA-256 `dccfda0009bbeb4fda9720fbd84b0bbbd94a7da1b4c4138ea0990372c02e7614`. Main source and mirror remain byte-identical at the SHA above.
- APK remains **My Diary 1.0.236 / versionCode 235**, package `com.personal.diaryapp`; no APK build, signing, or native Android change was performed. User explicitly confirmed on **2026-12-20**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **755**. These are user-confirmed test results; the accidental outer-trigger text-size change remains separately identified above and is not treated as user-requested.
- My Diary only; MUAZZIN untouched.


# My Diary — Personal Calendar Saved Alarm Details — Web Update 760 — 2026-12-23

- Approved active base verified before change: APK **1.0.237 / versionCode 236**, Web Update **759**, package `com.personal.diaryapp`. The live Main `latest.json` was read before editing; this was a web-only task.
- User requested only that saved **📅 Personal Calendar** entries display the alarm settings that were already saved: selected ringtone name (when present), snooze interval in minutes, snooze limit, ring duration, and volume percentage. The change is limited to the Calendar saved-entry display. It does not alter alarm scheduling, settings persistence, permissions, Backup/Restore, PINs, notes, photos, Smart Reminder, native Android code, or APK files.
- Safety backup branch created before the feature edit: `backup/pre-calendar-alarm-details-web760-2026-12-23`, based on pre-change Main commit `45410ae6fa77b82c8f419653fc83951062a449b3` (the verified active baseline). Feature PR **#1048** changed exactly one line in `web-source/index.html` (one addition, one deletion) and was merged as `cf3bb976fa75fb7c01b4d4b6387fe0153bfae392`.
- Web-only publisher workflow **#1188** / run **51372786915** completed **SUCCESS**. Live Main `latest.json` now advertises Web Update **760**, with web SHA-256 `fa55cd8c68c6c8fb772d7d5508ca93d7ef59b3b1daf8aa62ce262c21136098fc`. Main `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical (both Git blob SHA `10c0e70c1b9c329f657e5d5c37de7269884babbc`; both 818,887 characters).
- APK metadata remains **My Diary 1.0.237 / versionCode 236** in `latest.json`; APK URL and APK SHA-256 remain unchanged. No APK build, signing, or native change was performed.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS — user confirmed 2026-12-23. Phone Test: PASS — user confirmed 2026-12-23.**
- Register safety backup branch created immediately before this Register update: `backup/pre-web760-register-update-2026-12-23`, based on feature-published Main commit `cf3bb976fa75fb7c01b4d4b6387fe0153bfae392`. My Diary only; MUAZZIN untouched.


# My Diary — Restore Original Smart Reminder Alarm Restore Flow — Web Update 761 — Check for Update PASS / Phone Test PASS

- User clarified that the Smart Reminder alarm restore behavior must remain as it was before the unintended changes, while preserving the new Personal Calendar saved-alarm details from Web 760.
- Pre-edit safety backup branch: `backup/pre-smart-reminder-restore-revert-web760-2026-12-23`, created from the Web 760 Main baseline before the source edit.
- PR **#1049** merged as `dab2949d956bf0213c0499e6448c8b318288950c`. It reverses only the four Smart Reminder changes introduced in PR #1043: restores the original notification/exact-alarm permission checks before scheduling; restores the original expired-time condition; removes the added visibility-change rescheduling listener; and removes the added automatic rescheduling when opening Smart Reminder.
- Web 760 Personal Calendar saved-alarm details from PR #1048 remain present. Personal Calendar scheduling code, Backup/Restore implementation, native Android code, APK files, saved data, PINs, notes, photos, and other features were not changed by this correction.
- Web-only publisher workflow **#1189** / run **51384161026** completed **SUCCESS**. Live Main `latest.json` advertises Web Update **761**, web SHA-256 `b19e38d23c083dee0b145ae01d72229a2fea000d4e0ca8f18f20462abe49fdf0`. Main `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `19fd1be0e94f96a8f94174b635432ce9a1eac2b3`.
- APK remains **My Diary 1.0.237 / versionCode 236**, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. No APK build, signing, or native Android edit was performed.
- Source-level checks confirm the original Smart Reminder permission checks and expired-time check are restored, both newly added automatic rescheduling triggers are absent, and the Web 760 Calendar alarm-details display remains present.
- User explicitly confirmed on **2026-12-23**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **761**. This records the user's device test confirmation; it is not represented as an independently witnessed phone session.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-23). Phone Test: PASS (user-confirmed 2026-12-23).**
- Register safety backup branch before this documentation update: `backup/pre-web761-register-update-2026-12-23`; its Register blob SHA was verified identical to the pre-edit Main Register.
- My Diary only; MUAZZIN untouched.


# My Diary — Mobile Alarm Edit Layout Fix — Web Update 763 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **763**. This records the user's phone-test confirmation; it is not represented as an independently witnessed phone session.
- Requested correction: prevent horizontal page movement when editing entries in **📅 Personal Calendar** and **⏰ Smart Reminder**. Keep the **＋ Add Karein**, **Ringtone Chunein**, and edit-mode cancel **×** controls within the mobile screen width.
- Feature PR **#1052** merged as commit `839338a7eb59d1ce0ca4b003f7b76a273c8fe053`. The narrowly scoped CSS override allows the alarm action row to wrap within the available width, constrains the feature form, allows the Add/ringtone controls to shrink, and keeps the cancel control visible at a fixed width. No JavaScript or alarm scheduling/ringtone behavior was changed.
- Pre-edit safety backup branch: `backup/pre-edit-horizontal-overflow-web762-2026-12-24`. Register-update safety backup branch: `backup/pre-web763-register-update-2026-12-24`, created from Main before this Register edit.
- Source and mirror, `web-source/index.html` and `diary-web/index.html`, were verified byte-identical at Git blob SHA `a29406cbb4a68605e8bdf571181a18e4ba846ac7`. Verified feed SHA-256: `584ece06f2b0ee6b6507b7d0ce6d243f16df41c78c9c77e126e18efb58023411`.
- Publisher workflow **#1193 / run ID 51497149664** completed **SUCCESS**. The publisher's source/mirror and manifest verification completed; live Main `latest.json` advertises **Web Update 763** and the matching Web SHA-256 above.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. APK metadata and artifact are unchanged; no APK build, signing, native Android, permission, alarm scheduling, ringtone, storage, PIN, notes, photos, or backup/restore changes were made.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-24). Phone Test: PASS (user-confirmed 2026-12-24).**
- My Diary only; MUAZZIN untouched.



# My Diary — Personal Calendar & Smart Reminder Search Horizontal Movement Fix — Web Update 764 — Check for Update PASS / Phone Test PASS — 2026-12-24

- User requested one narrowly scoped correction: while typing in the Search Bar of **📅 Personal Calendar** or **⏰ Smart Reminder**, prevent the page from shifting to the right. The existing behavior that moves the entry list above the Search Bar while searching must remain exactly as before.
- Implementation: added only a scoped CSS block (21 lines) in `web-source/index.html` to constrain the Calendar/Smart Reminder content, form, tools, list, search input, and cards to the available width. The existing Search JavaScript and the DOM repositioning that brings the list above the Search Bar were preserved unchanged.
- No changes were made to Alarm, Ringtone, Add, Edit, Cancel, search/filter logic, saved data, PINs, notes, photos, Backup/Restore, other Diary sections, native Android code, or APK artifacts.
- Pre-edit safety backup branch: `backup/pre-calendar-reminder-search-shift-2026-12-24`. Feature branch: `fix/calendar-reminder-search-horizontal-shift-2026-12-24`. Feature PR **#1056** merged to Main as commit `d6dfe421bbcd0ae185c8e3180d4ce8eddcd7cd23`. The PR comparison confirms exactly one file changed: `web-source/index.html`, with **21 additions and 0 deletions**.
- Web-only publisher workflow **#1195 / run ID 51501948039** completed **SUCCESS** for the web bundle. Publisher metadata was then updated with the precise Web 764 release description; workflow **#1196 / run ID 51502111518** completed **SUCCESS**. Live Main `latest.json` advertises **Web Update 764**, with web SHA-256 `bce72b6bad39621d0df307fe060ca09dbb38b9abb570684713ebae4d0fe61518`.
- After publication, Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `d310e71132cf628f4973f9a7850c1b74f73febde`. The existing list-above-search JavaScript repositioning statement is still present; Search JavaScript was not changed.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. APK metadata and artifact are unchanged. No APK build, signing, or native Android change was performed.
- User explicitly confirmed on **2026-12-24**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **764**. These are user-confirmed device test results.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-24). Phone Test: PASS (user-confirmed 2026-12-24).**
- Register safety backup branch created immediately before this Register update: `backup/pre-web764-register-update-2026-12-24`; its Register blob SHA `496b7c860b6a3153d92fc39a8b5d610f89c34315` was verified identical to Main immediately before this edit.
- My Diary only; MUAZZIN untouched.



# My Diary — My Documents & My Memories Save Popup Manual Close — Web Update 792 — APPROVED PASS — 2026-12-26

- User requested an × close control on the successful photo-save popup in **My Documents** and **My Memories**. The popup remains visible until the user presses ×; its previous 4-second automatic dismissal is disabled only for these two sections.
- **Personal Calendar** and **Smart Reminder** continue using the previous popup behavior, including the 4-second automatic dismissal. The shared popup function was given an optional manual-close mode, and only the Documents/Memories save call enables it.
- Feature PR **#1090** merged to Main as commit `399823b4bb856825ba530097d1d18b58f43b0e85`. A pre-edit backup branch was created: `backup/pre-documents-memories-save-popup-close-web791-2026-12-26`.
- Main `web-source/index.html` and `diary-web/index.html` were fetched after merge and verified byte-identical at Git blob SHA `9f79a02ffe231bfc42d9924514a599844094bad7`. The Documents/Memories-only call-site and × close control were verified in the live source.
- Web-only publisher workflow **#1263 / run ID 51940666620** completed **SUCCESS**. Live Main `latest.json` advertises **Web Update 792**, with web SHA-256 `3e71f1e90e70d1930319999760661badc210b3d7f213c6c6929ed797e8098141`.
- APK remains **My Diary 1.0.237 / versionCode 236**, package `com.personal.diaryapp`, APK SHA-256 `ce2d100b0904d25ddc897b804511ebd274fdfebc43e5cd9841df9e08f569404c`. No APK build, signing, native Android, alarm, storage, PIN, notes, photos, or backup/restore changes were made.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-26). Phone Test: PASS (user-confirmed 2026-12-26). Web 792 is APPROVED PASS and is now the latest approved baseline.**
- Register safety backup branch immediately before this documentation edit: `backup/pre-web792-register-update-2026-12-26`.
- Register history note: before this entry, the latest dated Web Update entry found in this live Register was Web 764, while live `latest.json` already advertised Web 791. This Web 792 entry records only the presently verified change; it does not reconstruct or reclassify missing intermediate records.
- My Diary only; MUAZZIN untouched.



# My Diary — Diary PIN Tala Text Left Alignment — Web Update 807 — Check for Update PASS / Phone Test PASS — 2026-12-28

- User requested only to align the text inside **🔐 Diary PIN Tala** to the same left starting edge as **📒 My Memories**. The adjustment changes text alignment/padding only; button size, position, font size, color, border, click behavior, and functionality remain unchanged.
- Implementation was limited to the scoped CSS rule `#diaryDiaryMePanel #diaryDiaryMasterPinBtn` in `web-source/index.html`: flex layout, left justification, vertical centering, border-box sizing, 44px minimum height, 9px 11px padding, and left text alignment. No JavaScript or other feature code was changed.
- Pre-edit safety backup branch: `backup/pre-diary-pin-text-left-align-web807-2026-12-28`. Feature PR **#1135** merged to Main as commit `ff0a9608a6beaa669651bb64986959913678e3bc`.
- Web-only publisher workflow **run 52345150080 / job 161898229938** completed **SUCCESS** and published Web Update **807**. Live Main `latest.json` advertises Web 807 with SHA-256 `d3bb7f61f06bd4b06b7a77e7c60b20344431c1ac8c6affb8cda79d901b4e2a66`.
- Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `1e17c0f3c44ca402b708b01657cea6935c63d310`; both contain the scoped Web 807 CSS marker `web807-diary-pin-tala-align-with-my-memories`.
- APK remains **My Diary 1.0.242 / versionCode 241**, package `com.personal.diaryapp`, SHA-256 `653ee4f8327332928173b52b10709408c1732aab5ea587a96a32c65dd341ab49`. No APK build, signing, native Android, or APK-bundled Web change was performed.
- User explicitly confirmed on **2026-12-28**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **807**. These are user-confirmed device test results.
- **Publisher verification: PASS. Source/mirror equality: PASS. Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28).**
- Register safety backup branch immediately before this Register update: `backup/pre-web807-register-update-clean-2026-12-28`.
- My Diary only; MUAZZIN untouched.


# My Diary — Set Diary Lock Text Left Alignment — Web Update 808 — Check for Update PASS / Phone Test PASS — 2026-12-28

- User requested the existing **🔐 Set Diary Lock** button label be left-aligned to match **🔐 Diary PIN Tala**, without changing the button's position, size, visual styling, text, click handler, or function.
- Implementation is limited to one scoped CSS rule for `#diaryDiaryMePanel #diaryLockSettingsBtn`: flex layout, left justification, vertical centering, border-box sizing, 44px minimum height, 9px 11px padding, and left text alignment. No JavaScript or other feature code was changed.
- Web-only publisher workflow **#1300 / run ID 52347161190 / job 161905114005** completed **SUCCESS**. Live Main `latest.json` advertises **Web Update 808** with SHA-256 **23ad572bf29dfd0860b9e9a4cf3ce8fd54866aed1b41aee18b09310543f315c9**.
- Main `web-source/index.html` and `diary-web/index.html` were fetched after publication and verified byte-identical at Git blob SHA **284ce651f2e209353465c374e739183bbe3ffb4e**. The Web 808 CSS marker `set-diary-lock-left-align-with-diary-pin-tala-web808` appears exactly once in the live source.
- APK remains **My Diary 1.0.242 / versionCode 241**, bundled Web **806**. Approved Web remains **806** and previous approved Web remains **805**; Web 808 was a pending candidate at the time of this record. No APK build or native Android change was performed.
- User explicitly confirmed on **2026-12-28**: **Check for Update: PASS** and **Phone Test: PASS** for Web Update **808**. These are user-confirmed device test results.
- **Publisher verification: PASS. Source/mirror parity: PASS. Check for Update: PASS (user-confirmed 2026-12-28). Phone Test: PASS (user-confirmed 2026-12-28).**
- Register safety backup branch created immediately before this documentation update: `backup/pre-web808-register-update-2026-12-28`.
- My Diary only; MUAZZIN untouched.


# My Diary — Web 807 and Web 808 Approval / New-Pichla Rotation — 2026-12-28

- User had already explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** for Web **807** and Web **808**. The two tested releases were published, but their approval metadata had not been advanced. This caused the selector to show an older Pichla version. Corrected in order without changing application HTML, APK, or MUAZZIN.
- **Web 807 approval:** PR **#1144**, merged as `1f9c2de1111479b2a47b6f432fdcb433b521af45`. The exact Web 807 HTML is pinned to publisher commit `acab625fabcc6031e114a311f816b26ba844d9d0`, SHA-256 `d3bb7f61f06bd4b06b7a77e7c60b20344431c1ac8c6affb8cda79d901b4e2a66`. Approval/rotation publisher workflow **#1302 / run 52351434640** completed **SUCCESS** and promoted Web 807; prior approved Web 806 was retained in the previous-approved slot.
- **Web 808 approval:** PR **#1145**, merged as `91d764d125d877a838280b92b7e3bba42f61d5af`. Exact Web 808 HTML is pinned to immutable commit `a2349ceb4907a73c584dba3ded16e3b40ee34803`, SHA-256 `23ad572bf29dfd0860b9e9a4cf3ce8fd54866aed1b41aee18b09310543f315c9`. Source and mirror remain byte-identical at Git blob SHA `284ce651f2e209353465c374e739183bbe3ffb4e). Approval/rotation publisher workflow **#1303 / run 52351621790** completed **SUCCESS**.
- Live Main `latest.json` read-back confirms: **webVersion 808; approvedWebVersion 808; previousApprovedWebVersion 807**. New Update therefore selects Web **808** and Pichla Update selects Web **807**. The exact approved and previous-approved URLs/checksums are pinned independently.
- APK remains **My Diary 1.0.242 / versionCode 241**, with APK-bundled Web **806** and unchanged APK SHA-256 `653ee4f8327332928173b52b10709408c1732aab5ea587a96a32c65dd341ab49`. No APK build, APK/native source change, or MUAZZIN change was made.
- Register safety backup branch immediately before this documentation edit: `backup/pre-web807-808-approval-register-2026-12-28`; its Register blob SHA `2f140e4da02ec67e231354dac26fcf138bb406ff` was verified identical to Main immediately before the edit. My Diary only; MUAZZIN untouched.


# My Diary — Permanent Web Work Order — Follow Every Step — 2026-12-28

This is the mandatory sequence for every future My Diary Web task. Do not skip, reorder, combine, or assume any step. Re-read live Main files at the start of each task; this section is the operating procedure, not a substitute for live verification.

## A. Before changing anything
1. Read this Master Register and live Main `latest.json`.
2. Record the live candidate Web version, approved Web version, previous-approved Web version, and their exact SHA-256 values/immutable URLs. Confirm which versions are currently New Update and Pichla Update.
3. Confirm the latest approved PASS baseline from live metadata and Register history. Never use chat memory or an unapproved candidate as the baseline.
4. Create a pre-edit safety backup branch from the exact Main commit being used. Verify the backup Register/source blob matches Main before editing.
5. Inspect the exact requested target in live source. Make only the requested minimum change; preserve all unrelated features, buttons, data, PINs, notes, photos, and behavior. Do not touch MUAZZIN. Do not build an APK for a Web-only task unless the user explicitly asks.

## B. After the Web change, before user testing
6. Review the diff and confirm only the intended files/lines changed.
7. Verify `web-source/index.html` and `diary-web/index.html` are byte-identical; record their Git blob SHA.
8. Run the Web publisher workflow and wait for SUCCESS. Re-fetch live Main `latest.json`, both source/mirror files, and the published Web bytes. Verify candidate version, SHA-256, immutable URL, source/mirror equality, and actual New Update availability. Do not call it PASS if any check fails or is unverified.
9. Stop at the candidate stage and ask the user to test. Do not approve the candidate or rotate Pichla yet.

## C. Only after the user's two explicit confirmations
10. Wait for BOTH user confirmations for that exact Web version: **Check for Update PASS** AND **Phone Test PASS**. Never infer either result and never mark Phone Test PASS yourself.
11. Approve Web versions strictly in ascending order, one version at a time. If multiple Web candidates have already received both user PASS confirmations, process the oldest unapproved eligible version first, then the next version. Never approve a newer version before an earlier eligible version.
12. For each version separately: pin its exact tested HTML to its immutable commit URL and matching SHA-256; run the normal approval/rotation publisher workflow to SUCCESS; then re-fetch live `latest.json`.
13. Verify after EACH approval that `approvedWebVersion` equals the version just approved, `previousApprovedWebVersion` equals the immediately preceding approved PASS version, and both approved/previous URLs and SHA-256 values match those exact immutable releases. Do not proceed to the next approval until this check passes.
14. This ordering prevents the Web 807/808 mistake: approving 807 first must rotate the previous slot to 807's predecessor; approving 808 next must then set New/approved 808 and Pichla 807. Never jump directly to 808 while 807 remains an unapproved eligible PASS.

## D. Register and final verification
15. After approvals and rotation are verified, update this Master Register with the tested version(s), user-confirmed results, approval workflow results, immutable URLs, SHA-256 values, and the resulting New/Pichla versions. Create and verify a separate Register backup immediately before the Register edit.
16. Re-fetch the live Main Register and `latest.json`. Confirm the new Register entry is present and New Update, Pichla Update, approved version, previous-approved version, immutable URLs, and SHA-256 values all agree.
17. Report only verified results. If any workflow, source, hash, backup, approval, rotation, or read-back cannot be verified, stop and state exactly what remains unverified; never guess or claim PASS.

## Permanent selector rule
- **New Update** is the newest published candidate.
- **Pichla Update** is the latest approved PASS while a newer candidate is pending; once the candidate is approved, it becomes the immediately previous approved PASS.
- Failed, withdrawn, or superseded candidates are never promoted into approved/previous-approved history.
- Keep APK-bundled Web version separate from the Web New/Pichla selector versions; a Web-only update does not imply an APK rebuild.

## Current verified selector state when this procedure was added
- Live Main `latest.json`: candidate/Web **808**, approved Web **808**, previous-approved Web **807**.
- Therefore **New Update = 808** and **Pichla Update = 807**.
- This is a dated snapshot only. At the start of every later task, fetch live metadata again and use the then-current values.
- Register safety backup for this procedure: `backup/pre-web-work-order-register-2026-12-28`.
- My Diary only; MUAZZIN untouched.


# My Diary — Individual Smart Reminder / Personal Calendar Alarm ON-OFF — Web Update 809 — Check for Update PASS / Phone Test PASS — 2026-12-29

- User requested an independent ON/OFF checkbox for each existing **Smart Reminder** alarm and each alarm-enabled **Personal Calendar** entry. Tapping the checkbox changes only that record's alarm state; its saved time, repeat, ringtone, and other settings remain stored. ON reschedules that record; OFF cancels only that record's scheduled alarm. A short **“Alarm ON” / “Alarm OFF”** status is shown for 3 seconds. No APK/native changes were made.
- Implementation adds the per-record control in the existing My Diary feature list, the alarm toggle handler, and scoped CSS. The helper persists `alarmEnabled` with the existing record and uses the existing scheduling/cancel paths. No unrelated features, PINs, notes, photos, backups, or MUAZZIN files were intentionally changed.
- Pre-edit source safety backup branch: `backup/pre-alarm-individual-on-off-web809-2026-12-29`. Feature PR **#1148** merged as commit `da04ad93a27814c294b0d687cb032ad542060d40`; the Web 809 publisher workflow **#1304 / run 52479009418** completed **SUCCESS** and published candidate Web **809** with SHA-256 `589707a2ae86c0ed7822e8db02d450857ed2b380de9c3f24798632a4aa8c4521`. Main source and mirror were verified byte-identical at Git blob SHA `e09f2509bbfb148d57f614a7ce2997a7521ad864`.
- User explicitly confirmed on **2026-12-29**: **Check for Update: PASS** and **Phone Test: PASS** for Web **809**.
- Web 809 approval PR **#1149** merged as `132abe89deab8cf16417df4dc5f479421aa3b50e`. The exact tested HTML is pinned to immutable commit `77297fbc3ff2023493b2171d2747ef0c57d85812`, URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/77297fbc3ff2023493b2171d2747ef0c57d85812/web-source/index.html`, SHA-256 `589707a2ae86c0ed7822e8db02d450857ed2b380de9c3f24798632a4aa8c4521`.
- Live Main `latest.json` read-back confirms **webVersion 809; approvedWebVersion 809; previousApprovedWebVersion 808**. New Update = **809** and Pichla Update = **808**. Previous-approved Web 808 remains pinned to immutable commit `a2349ceb4907a73c584dba3ded16e3b40ee34803`, SHA-256 `23ad572bf29dfd0860b9e9a4cf3ce8fd54866aed1b41aee18b09310543f315c9`.
- Approval publisher workflow **#1307 / run 52480070169** did **not** complete PASS: its first attempt failed because the approval metadata was already committed and the workflow's `git commit` step reported “nothing to commit”; a rerun was initiated and was still in progress at the time of this Register entry. The approval PR merge and live selector metadata read-back above are verified; do not describe workflow #1307 as PASS unless a later live check confirms success.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build or native Android change was performed.
- Register safety backup branch immediately before this Register edit: `backup/pre-web809-register-update-2026-12-29`; its Register blob SHA `f6b38d9bcc467797c1f5932de38e7610d32a6919` was verified identical to Main before editing.
- My Diary only; MUAZZIN untouched.


# My Diary — Smart Reminder / Personal Calendar OFF Alarm Rescheduling Fix — Web Update 810 — Check for Update PASS / Phone Test PASS — 2026-12-29

- User reported that daily alarms in both **Smart Reminder** and **Personal Calendar** could still ring after their individual ON/OFF control showed OFF. Review found that some automatic scheduling entry points did not respect the saved `alarmEnabled === false` state, so an OFF alarm could be re-created during app-open/focus/visibility recovery, Calendar open, Backup Restore, duplicate/copy, or edit/save recovery paths.
- User explicitly required that the existing alarm scheduling system must not be changed: alarm time, daily/custom repeat, interval, ringtone, volume, snooze, and existing scheduler behavior must remain as-is. The fix therefore adds OFF-state guards only at the affected scheduling call sites. The existing `mfScheduleSavedReminder`, `calendarScheduleAlarms`, and `calendarCancelAlarms` function bodies were verified unchanged. No scheduler timing or repeat logic was rewritten.
- Feature PR **#1150** merged as commit `6676d9f88c46d16bd4c0424789fcf3f2d181d827`. Publisher handoff PRs **#1151** and **#1152** were merged to let the repository's normal web-only publisher run. The pre-change safety backup branch is `backup/pre-alarm-off-persistence-web810-2026-12-29`.
- Web-only publisher workflow **#1309 / run ID 52503297889** completed **SUCCESS**. It published Web Update **810** with SHA-256 `e8de91b45ba9c249ef814658faecd259af6cac659fe1f4c5197efa0c1f2b9fef`, immutable HTML commit `84b0a1d05f086ecb15980d3fa5ee02f002e647f0`, and URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/84b0a1d05f086ecb15980d3fa5ee02f002e647f0/web-source/index.html`.
- Live Main `web-source/index.html` and `diary-web/index.html` were verified byte-identical at Git blob SHA `c3989e5a233926abd7cf47e41d21c48802e24ad8`. The source/mirror diff from the Web 809 baseline contained only those two HTML files plus publisher-maintained `latest.json`; no unrelated application files were changed.
- User explicitly confirmed on **2026-12-29** for Web **810**: **Check for Update: PASS** and **Phone Test: PASS**.
- Approval PR **#1153** merged as commit `4946cb60ff7d5159adfc266be27730bf2cd6f827`. Live Main `latest.json` read-back confirms **webVersion 810; approvedWebVersion 810; previousApprovedWebVersion 809**. Therefore **New Update = 810** and **Pichla Update = 809**. Web 810 is pinned to the immutable URL and SHA-256 above; previous-approved Web 809 remains pinned to commit `77297fbc3ff2023493b2171d2747ef0c57d85812`, SHA-256 `589707a2ae86c0ed7822e8db02d450857ed2b380de9c3f24798632a4aa8c4521`.
- Pre-approval safety backup branch: `backup/pre-web810-approval-2026-12-29`. Before this Register edit, a separate Register safety backup branch `backup/pre-web810-register-update-2026-12-29` was created from the exact Main commit; its Register blob SHA `3c0d789f86deca786dde53aed1c6d2128c5955fe` was verified identical to Main immediately before editing. Its `latest.json` blob was also verified identical to Main.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build, signing, native Android, PIN, notes, photos, saved-data, or MUAZZIN changes were made.
- **Publisher verification: PASS. Source/mirror equality: PASS. Web 810 approval and selector read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-29). Phone Test: PASS (user-confirmed 2026-12-29).**
- My Diary only; MUAZZIN untouched.



# My Diary — Remove Duplicate PIN Prompt Label in Five Me Sections — Web Update 811 — APPROVED PASS — 2026-12-29

- User requested keeping the existing **16px PIN prompt** and removing only the duplicate **13px PIN field label**. The shared PIN screen is used by exactly five sections: **Personal Calendar**, **My Kharcha**, **My Udhaar Hisaab**, **My Documents**, and **My Memories**.
- Implementation: retained the existing 16px prompt heading and PIN input size; hid only the duplicate field label and retained an accessible `aria-label` on the PIN input. PIN entry, automatic submit, PIN verification, forgot-PIN, and unlock behavior were not intentionally changed. No other section or unrelated control was changed.
- Pre-edit safety backup branch: `backup/pre-pin-label-16px-web811-2026-12-29`. Feature PR **#1154** merged as commit `3dc3587a9cddf7762f0b28257f7460d0dfeb1700`. The PR diff confirms one source-line change in `web-source/index.html`; the same exact source was synced to `diary-web/index.html`.
- Web-only publisher workflow **#1311 / run ID 52535236758** completed **SUCCESS** and published Web **811**. Live `latest.json` advertises Web 811 with SHA-256 `7f6d4fdfbf0116b93a8cfa9fd275bf3522ab3fcc9b8fe103752106869853a0d6`. The exact tested HTML is pinned to immutable commit `3dc3587a9cddf7762f0b28257f7460d0dfeb1700`, URL `https://raw.githubusercontent.com/amuazzinxyz-ops/My-Diary-Updates/3dc3587a9cddf7762f0b28257f7460d0dfeb1700/web-source/index.html`.
- Main `web-source/index.html` and `diary-web/index.html`, and the immutable Web 811 source, were fetched and verified identical at Git blob SHA `d121de23a8ea37cfea0e26f88a2c0d6edcf41325`.
- User explicitly confirmed on **2026-12-29** for Web **811**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 811 approval PR **#1155** merged as commit `ddcec4f55ba081106cdfad04e09203405b27a8b6`. Approval publisher workflow **#1313 / run ID 52537096020** initially failed because the approval metadata was already committed and the workflow had nothing left to commit; it was not counted as PASS. A metadata-only release-note follow-up PR **#1156** merged as `f94b95feb340763bcaf675de1d97c914b0c07475`; publisher workflow **#1314 / run ID 52537241351** then completed **SUCCESS**.
- Live Main `latest.json` read-back confirms **webVersion 811; approvedWebVersion 811; previousApprovedWebVersion 810**. Therefore **New Update = 811** and **Pichla Update = 810**. Approved Web 811 SHA-256 is `7f6d4fdfbf0116b93a8cfa9fd275bf3522ab3fcc9b8fe103752106869853a0d6`; previous-approved Web 810 remains pinned to immutable commit `84b0a1d05f086ecb15980d3fa5ee02f002e647f0`, SHA-256 `e8de91b45ba9c249ef814658faecd259af6cac659fe1f4c5197efa0c1f2b9fef`.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**, SHA-256 `653ee4f8327332928173b52b10709408c1732aab5ea587a96a32c65dd341ab49`. No APK build, signing, native Android, or MUAZZIN change was made.
- Register safety backup branch immediately before this Register edit: `backup/pre-web811-register-update-2026-12-29`; its Register blob SHA `b64a4e7dd9474c2818ee06927e43a1942fc625b9` and `latest.json` blob SHA `4f55687c68a9c480727c93336b1ac7dea300e496` were verified identical to Main immediately before the edit.
- **Publisher verification: PASS. Source/mirror/immutable-source equality: PASS. Web 811 approval and selector rotation read-back: PASS. Check for Update: PASS (user-confirmed 2026-12-29). Phone Test: PASS (user-confirmed 2026-12-29).**
- My Diary only; MUAZZIN untouched.

# My Diary — Note “PIN Bhool Gaye?” Recovery Prompt Text — Web Update 812 — USER-TESTED PASS — 2026-12-29

- User requested exactly one wording change in **My Diary Notes → PIN Bhool Gaye? → Note recovery**: replace `Upar dikhaya gaya 4 ankon ka PIN daalein` with **`Copy Kiya Huwa Pin Daalein`**. The change was limited to the Roman Note recovery prompt key `recoveryPinPrompt`. The separate Me-feature key `pinRecoveryPinPrompt` and its old wording were verified unchanged. No button, PIN logic, popup design, other text, saved data, alarm behavior, APK, or MUAZZIN project was intentionally changed.
- Pre-Register-edit safety backup branch: `backup/pre-web812-register-update-2026-12-29`. Its Register blob SHA `02ef47c35734ba5a989f6a9825d51206f7dfd685` and `latest.json` blob SHA `ab9d0ee801f5b2b7aeffdcb509f0c29b9224ad1f` were verified identical to Main immediately before this Register edit.
- Feature PR **#1162** merged as commit `a0f943a6fb4ac045f592b162ec2e262fe65302f2`. The normal web-only publisher workflow **#1317 / run ID 52555936462** completed **SUCCESS** and published Web **812** without rebuilding the APK. Publisher SHA-256: `74d0ac8027b0004c6c7215d291e409e7681063bc00b92451409df6c47b9bef53`. Published source commit: `711b368c686429b2107bc58dc89dca5a1bfe89ff`.
- Live Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `c75a5328f1bdd7f97d0e1f41c844dda7d95ef9c6`. The new Note prompt occurs exactly once; the old Note prompt occurs zero times; the separate Me-feature prompt remains unchanged.
- User explicitly confirmed on **2026-12-29** for Web **812**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 812 approval PR **#1164** merged as commit `225db27d1fcd13e63d1b68e669081d61d16fc775`. Live Main `latest.json` read-back confirms **webVersion 812; approvedWebVersion 812; previousApprovedWebVersion 811**. Therefore **New Update = 812** and **Pichla Update = 811**. Approved Web 812 is pinned to immutable commit `711b368c686429b2107bc58dc89dca5a1bfe89ff`, SHA-256 `74d0ac8027b0004c6c7215d291e409e7681063bc00b92451409df6c47b9bef53`. Previous-approved Web 811 remains pinned to immutable commit `3dc3587a9cddf7762f0b28257f7460d0dfeb1700`, SHA-256 `7f6d4fdfbf0116b93a8cfa9fd275bf3522ab3fcc9b8fe103752106869853a0d6`.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build, signing, native Android, or MUAZZIN change was made.
- Approval publisher workflow **#1318 / run ID 52558483397** initially failed because approval metadata was already committed and the workflow had nothing to commit; it was not counted as PASS. Metadata-only follow-up PR **#1165** merged as `2601b51123704b4d6c6d95b1915995cd2840fdf8`; publisher workflow **#1319 / run ID 52558687036** completed **SUCCESS** (published mirror and advertised checksum already matched source). Live `latest.json` read-back confirms approval and selector rotation.
- **Publisher verification: PASS. Source/mirror equality: PASS. Web 812 approval and selector rotation read-back: PASS. Approval publisher follow-up: SUCCESS. Check for Update: PASS (user-confirmed 2026-12-29). Phone Test: PASS (user-confirmed 2026-12-29).**
- My Diary only; MUAZZIN untouched.


# My Diary — Me Sections PIN Recovery Prompt Text — Web Update 813 — APPROVED PASS — 2026-12-29

- User requested exactly one text change in the shared Me-feature PIN recovery flow used by **My Kharcha, My Udhaar Hisaab, My Documents, My Memories, and Personal Calendar**: replace `Upar dikhaya gaya 4 ankon ka PIN daalein` with **`Copy Kiya Huwa PIN Daalein`**. Only the Roman Me-feature key `pinRecoveryPinPrompt` was changed. The shared flow remains common to the five protected sections; the separate My Diary Notes recovery key and wording are not changed. No PIN logic, buttons, other translations, popup design, alarms, saved data, APK, or MUAZZIN project was intentionally changed.
- Pre-edit source safety backup branch: `backup/pre-me-pin-recovery-text-web813-2026-12-29`. Feature PR **#1167** merged; source commit `147f6f7daa767182f1aee335471371e0f8d21d`. The exact old prompt occurs zero times in the published source; the new prompt occurs exactly once.
- Normal web-only publisher workflow **#1321 / run ID 52571616798** completed **SUCCESS** and published candidate Web **813** without rebuilding the APK. Published Web SHA-256: `6ef757dc2ca50e2668cb0ea21d5b4ae490e8653d8bb75596bc120ed9d1e4971b`. Source and mirror were verified byte-identical at Git blob SHA `e1938f20e3187c23e2d7774e518c1f2980b489d1`.
- User explicitly confirmed on **2026-12-29** for Web **813**: **Check for Update: PASS** and **Phone Test: PASS**.
- Web 813 approval PR **#1170** merged as commit `5afa0a514c26c93a06fb9917cd0fc531e3b0f05b`. The first approval-triggered publisher run **#1322 / run ID 52573962083** failed only because the approval metadata had already been rotated and the workflow had no file changes left to commit; it did not change the published HTML or candidate version. Metadata-only follow-up PR **#1171** merged as `ca5f4653062e37ddffcd9856b4077f93789b59cf`; publisher workflow **#1323 / run ID 52574147064** completed **SUCCESS**.
- Live Main `latest.json` read-back confirms **webVersion 813; approvedWebVersion 813; previousApprovedWebVersion 812**. Therefore **New Update = 813** and **Pichla Update = 812**. Approved Web 813 is pinned to immutable commit `147f6f7daa767182f1aee335471371e0f8d21d`, SHA-256 `6ef757dc2ca50e2668cb0ea21d5b4ae490e8653d8bb75596bc120ed9d1e4971b`. Previous-approved Web 812 remains pinned to immutable commit `711b368c686429b2107bc58dc89dca5a1bfe89ff`, SHA-256 `74d0ac8027b0004c6c7215d291e409e7681063bc00b92451409df6c47b9bef53`.
- Register safety backup branch immediately before this Register edit: `backup/pre-web813-register-update-2026-12-29`. Its Register blob SHA `b62c071cc574afbd53814af0c693f56acaad943f` and `latest.json` blob SHA `0e659858b5a4c25cf78de79401a34c71d00da326` were verified identical to Main immediately before the edit.
- APK remains **My Diary 1.0.242 / versionCode 241**, APK-bundled Web **806**. No APK build, signing, native Android, alarms, saved data, or MUAZZIN change was made.
- **Publisher verification: PASS. Source/mirror equality: PASS. Web 813 approval and selector rotation read-back: PASS. Approval publisher follow-up: SUCCESS. Check for Update: PASS (user-confirmed 2026-12-29). Phone Test: PASS (user-confirmed 2026-12-29).**
- My Diary only; MUAZZIN untouched.


# My Diary — Gallery Tap Hint on Image Size Popup — Web Update 833 — APPROVED PASS — 2026-12-31

- User requested removing the **×** control from the popup opened by **📷 Mobile se Image Lagayein**, adding the one-line hint **“Gallery kholne Tap Karein”** above the existing popup text, and making a tap anywhere in the popup open Gallery. The existing three text lines, Copy label/design, and remaining popup content were kept unchanged. The Copy button retains its copy action; tapping it also triggers the popup's Gallery-open behavior as specified by the user.
- Pre-change source safety backup branch: `backup/before-web833-gallery-tap-2026-12-31`. Register-edit safety backup branch: `backup/pre-web833-register-update-2026-12-31`; its Register blob SHA `fe1062e47825776917eb3177045a45a61c65da88` and latest.json blob SHA `cb980035d89d02051ba1f39c2e14aa322656712b` were verified identical to Main immediately before this approval/Register update.
- Feature PR **#1236** merged as commit `adf29c3b194a1d810db62f89549aa3a52748875f`. The change was limited to `web-source/index.html`; Main `web-source/index.html` and `diary-web/index.html` were fetched and verified byte-identical at Git blob SHA `9252958800d32e98bd875ec280e4349cbc5648cc`.
- Published candidate Web **833** SHA-256 was independently recomputed from the live Main source and matched `c50d43ff3f2b10c4e28a2ad19c52313d7af2a85671ef099a8a0347582afc097a`. Live Main `latest.json` advertised `webVersion: 833` and the same SHA-256 before approval.
- User explicitly confirmed on **2026-12-31** for Web **833**: **Check for Update: PASS** and **Phone Test: PASS**.
- Approval selector update: **New Update = 833; Pichla Update = 832**. Web 833 is pinned to immutable commit `adf29c3b194a1d810db62f89549aa3a52748875f` and SHA-256 above. Previous-approved Web 832 remains pinned to immutable commit `4effa2febd9310376572306053cf97f9df72d957`, SHA-256 `ec0ea270cda0c174133e42f5a6af26aa3527acdaf5f1671a65fa26e9db10d3bd`.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, native Android, PIN, notes, photos, alarms, saved-data, or MUAZZIN changes were made.
- **Source/mirror equality: PASS. SHA-256: PASS. Check for Update: PASS (user-confirmed 2026-12-31). Phone Test: PASS (user-confirmed 2026-12-31).**
- My Diary only; MUAZZIN untouched.


# My Diary — Remove “(optional)” from All Interface Labels — Web Update 857 — APPROVED PASS — 2027-01-02

- User requested removing the literal suffix `(optional)` everywhere in the My Diary web interface. Removed all **11 occurrences** across the translated labels, including Note title, Mobile Number, Return Date, Smart Reminder Details/Related Note, and the Note-name input. The exact label wording changed only; all affected fields remain optional and their validation, storage, and behavior are unchanged.
- Pre-publication safety backup branch: `backup/pre-web857-publish-register-2027-01-02`, created from Main before the Web 857 feed/Register metadata updates. Earlier source-edit backup branch: `backup/pre-mobile-tafseel-labels-web856-2027-01-02` (created before the label edit).
- Feature PR **#1297** merged as commit `b60e5cc986af8929a525eae868e71138374c8b59`. Its only changed files were `web-source/index.html` and `diary-web/index.html`; no APK/native files or MUAZZIN files were changed.
- Main source and mirror were fetched after merge and verified byte-identical at Git blob SHA `46a1d27cb5d68b661ad40b872681d4ed947f94a5`. Both contain **zero** occurrences of `(optional)`. Independently computed UTF-8 SHA-256: `94bcae7b4c128daafb8129e7023ec93e9b5aff9159bb614f29e6416027b33b6d`.
- User explicitly confirmed on **2027-01-02** for Web **857**: **Check For Update: PASS** and **Phone Test: PASS**.
- Approval selectors are now **New Update = Web 857 (APPROVED PASS)** and **Pichla Update = Web 856 (previous approved PASS)**. Web 857 is pinned to immutable commit `b60e5cc986af8929a525eae868e71138374c8b59`, SHA-256 `94bcae7b4c128daafb8129e7023ec93e9b5aff9159bb614f29e6416027b33b6d`. Web 856 remains pinned to immutable commit `1d2cd9dcc5071b8a70fa5b83a5eb2043b11f1c08`, SHA-256 `c9f24b2fea2ce1b4a5cc7e57cfbc9b835edd87028f352bb295420ad21d4aa873`. Web 855 remains in release history and is no longer the immediate Pichla selector.
- Approval/Register safety backup branch immediately before these approval edits: `backup/pre-web857-approval-register-2027-01-02`. Its live Main baseline was fetched before edits; Register blob SHA `7484fad998547b038811cd4ea38f353aa81d6fd2` and `latest.json` blob SHA `ceddf9ef198b5626ea0207988b9f9106e379672b` were recorded.
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, Android/native changes, saved data, PINs, notes, photos, alarms, or MUAZZIN files were changed.
- **Source/mirror equality: PASS. SHA-256/feed match: PASS. Check For Update: PASS (user-confirmed 2027-01-02). Phone Test: PASS (user-confirmed 2027-01-02). Web 857: APPROVED PASS.**
- APK remains **My Diary 1.0.243 / versionCode 242**, APK-bundled Web **817**. No APK build, signing, Android/native changes, or MUAZZIN changes were made.
- **Feature merge: PASS. Source/mirror equality: PASS. SHA-256/feed match: PASS. Candidate Web 857 is advertised in live latest.json. Check for Update and Phone Test are pending user confirmation.**
- My Diary only; MUAZZIN untouched.
