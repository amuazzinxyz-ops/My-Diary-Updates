# My Diary — Direct Restore Web Update 696 — Check for Update PASS / Phone Test PASS — 2026-12-14

- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** after restoring the exact Web Update **696** bundle.
- The phone has received the restored Web 696 update, and the user confirmed the phone test passed. This confirmation applies to the restored Web 696 state only; it does not validate or re-include the later Web 697+ Clock experiments.
- Live Main `latest.json` remains at `webVersion: 696`, with Web SHA-256 `fec4aeb59bfc754991afe3da2b0796084253d9355e91da090240749433dee84b`.
- Main `web-source/index.html` and `diary-web/index.html` remain the exact matching Web 696 bundle (Git blob SHA `e3c97557a77cb02d33a83aad2020683fd3f259da`). Restore PR #883 was merged; publisher workflow #1064 / run `49322968713` completed SUCCESS.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build or change. No app source change was made for this confirmation—this is a register-only update.
- Safety backup branch for this documentation change: `backup/pre-register-phone-confirmation-20261214`. My Diary only; MUAZZIN untouched.

---

# My Diary — Clock First-Paint Correction Merged, Publication Pending — 2026-12-14

- User confirmed Web 697 installed but the Clock still flashes a thick/partial line before fully appearing. Web 697 did not resolve the issue; do not mark it fixed.
- Root cause in current source: `makeOverlay()` constructs the Diary header while the overlay is `display:none`. The header therefore has zero dimensions during the initial `load();applyAll()` saved-layout restoration. The Clock's outline/shadow could be painted before its real saved position was applied after opening.
- Clock-only correction in PR #882: initialize only the Clock as `visibility:hidden`; while its header is detached or has no measurable dimensions, keep it hidden. Once the overlay is opened and the header is connected/measurable, synchronously apply the existing saved x/y/size layout and reveal the Clock in the same opening task. No timer, animation-frame wait, new UI, or changes to clock content/styling, saved settings, Button Set Karein, or unrelated features.
- Backup branch: `backup/pre-clock-first-paint-web697-2026-12-14`. Feature branch: `fix/clock-first-paint-visibility-web698-2026-12-14`. PR #882 merged to Main as `a441e15d37799283fd5536281e05400f84b1626c`.
- Static validation: both inline JavaScript blocks parsed successfully. No real browser/device test has been run.
- **Publication is pending:** Main `latest.json` still advertises Web Update 697; the source/mirror synchronization and publisher workflow have not yet been run. Do not tell the user to Check for Update until the publisher has completed successfully and the feed, mirror, and checksum have been verified.
- APK remains My Diary 1.0.233 / versionCode 232 / package com.personal.diaryapp. No APK build or release. My Diary only; MUAZZIN untouched.

---

# My Diary — Clock Normal-Flow Immediate Display — Web Update 697 Published — Device Test Pending — 2026-12-14

- User clarified the Clock must appear immediately like the Meri Diary heading; its existing clock/date function is already correct and must remain unchanged.
- Root cause addressed in the Clock-only layout code: the old saved-position implementation removed the Clock from normal document flow, inserted an invisible spacer, measured that spacer, and reapplied its position after the overlay opened. This introduced a separate delayed measurement/layout path.
- Correction: keep the Clock in normal document flow, like the heading, and translate only its painted box to the saved x/y coordinates. Apply the saved position synchronously immediately after the overlay receives its open class. The existing saved x/y/size values, Button Set Karein drag/resize/reset logic, clock time/date, and visual styling are preserved.
- Safety backup branch: `backup/pre-clock-flow-layout-web696-2026-12-14`. Feature branch: `fix/clock-normal-flow-immediate-web697-2026-12-14`. PR #881 merged to Main as `709542321639f96ab59d0888fb7701daaae720e7`.
- Static validation: main JavaScript block parsed successfully. PR changed only `web-source/index.html`; standard publisher synchronized `diary-web/index.html`.
- Publisher workflow #1061 / run `49318202262` completed SUCCESS. Published Web Update **697** with SHA-256 `9e5647d8e5c15e238c815013e73b7e90e268f1316a943ecf40c6ec026d4abf85`.
- Post-publication Main verification: `latest.json` advertises `webVersion: 697` and the same SHA-256; `web-source/index.html` and `diary-web/index.html` are byte-identical at blob SHA `911fc5f77bd2f559c1cf9101f0bed832ab182360`.
- APK remains My Diary **1.0.233 / versionCode 232**, package `com.personal.diaryapp`, SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native change, signing, or release.** No MUAZZIN files changed.
- **Publication/source/mirror/checksum/JavaScript syntax: PASS. Check for Update: PENDING. Phone Test: PENDING.** User must confirm the Clock appears fully from the first moment when closing/reopening Diary, with no line/flash/delay. Also verify Button Set Karein saved position, size, drag, and reset still work and all other buttons remain unchanged. Do not claim device PASS until user confirms.

---

# My Diary — Direct Restore to Web Update 696 — Check for Update PASS / Phone Test PASS — 2026-12-14

- User explicitly confirmed **Check for Update: PASS** and **Phone Test: PASS** after the direct restore to Web Update **696**.
- The confirmed phone result applies to the exact previously approved Web 696 bundle; no Web 697–703 changes are included in the active feed or restored bundle.
- Live Main `latest.json` advertises `webVersion: 696` and `webSha256: fec4aeb59bfc754991afe3da2b0796084253d9355e91da090240749433dee84b`.
- The exact Web 696 source blob is `e3c97557a77cb02d33a83aad2020683fd3f259da`. The restored `web-source/index.html` and `diary-web/index.html` are the same exact Web 696 content, as verified after publication.
- Safety backup of the pre-rollback Web 703 Main state remains: `backup/pre-direct-web696-rollback-web703-2026-12-14`. Rollback PR #880 was merged; publisher workflow #1060 / run `49312344479` completed SUCCESS.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`; no APK build or APK change. My Diary only; MUAZZIN untouched.
- **Check for Update: PASS — user confirmed 2026-12-14. Phone Test: PASS — user confirmed 2026-12-14.** Register documentation only; no further app changes were made.

---

# My Diary — Saved-Position Diary Clock Immediate Visibility — Web Update 703 Published — Device Test Pending — 2026-12-14

- User confirmed the Clock had been moved and saved through **Button Set Karein**. Web 702 did not solve the delay because its remaining opening-readiness and measurable-dimensions gate still hid the saved custom-position Clock. The user had already confirmed Web 701 did not solve the same delay.
- Reviewed the live Main register, `latest.json`, source/mirror, and exact Web 696/697/698/699/700/701/702 code before this correction. Historical comparison showed Web 696 applied the saved CSS percentage position without a JS visibility gate; Web 697 introduced the hidden-until-measurable guard for the saved-position Clock. Web 699 added opening-readiness gating, Web 700 moved the dimension gate, and Web 702 removed that gate only for the default position, leaving the saved-position delay intact.
- Web 703 removes only the saved-position Clock's JS measurement/readiness visibility gate. The existing saved CSS percentage position is applied immediately on opening; the existing spacer is synchronized against the now-open Clock, and the existing ResizeObserver remains for subsequent layout changes. The saved x/y/size values, Clock styling/date/time, Button Set Karein behavior, Meri Diary heading, Me and × controls are unchanged.
- Only `web-source/index.html` and its synchronized `diary-web/index.html` changed for the feature. No other buttons/features, notes/photos/PIN/data, native Android, APK, or MUAZZIN files changed.
- Safety backup of pre-fix Web 702 Main: `backup/pre-saved-clock-immediate-web702-2026-12-14`. Fix branch: `fix/saved-clock-immediate-visible-web703-2026-12-14`. Fix PR #878 merged to Main as `b8dc6543973527ae8692e336b30e9bd88a60549f`.
- The established source-only publisher-trigger procedure was followed in PR #879, merged as `97f7bd9333f48ce7e8006371606633fcb87c5a04`. An earlier overlapping publisher run #1058 / `49309557894` failed its push because the second publisher run had advanced Main; it did not publish a new web bundle. Standard publisher workflow #1059 / run ID `49309655692` completed **SUCCESS** and prepared **Web Update 703**.
- Publisher log reports Web 703 SHA-256 `32584b63c93168aa15433481e2119c96da428e692f66be2c421699aadbc49bfb`. Post-publication Main verification: `latest.json` advertises `webVersion: 703` and this exact checksum; `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `56bf828f4ecf2c7109529f28f2fce3ab577cd6dd`. The removed saved-position visibility gate is absent from both files.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7447b0d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native change, signing, or release.
- Publication/source/mirror/checksum verification: **PASS**. Check for Update: pending user confirmation. Phone Test: pending user confirmation. Ask the user to install Web 703, close and reopen Diary several times, and verify the saved-position Clock appears immediately at its saved location with no two-second delay or partial-line flash. Confirm the saved position/size and all other buttons remain unchanged. Do not claim device PASS until the user confirms.

---

# My Diary — Default Diary Clock Immediate Visibility — Web Update 702 Published — Device Test Pending — 2026-12-14

- User confirmed Web 701 did not solve the roughly two-second delay. Do not claim the Clock issue is fixed until the user confirms on the phone.
- Reviewed the exact preceding Web 698/699/700/701 changes and the current source before editing. Confirmed the actual regression: Web 698 hid the Clock only when a saved absolute/custom position needed opening-time measurement. Web 699 changed the guard to hide every Clock layout and made the opening-begin callback hide it unconditionally. Web 700 moved the 100×36px measurement guard outside the saved-position branch, so the default Clock also waited. Web 701 removed the two-frame wait but left both universal hiding gates in place; this explains why the delay persisted.
- Web 702 restores the Web 698 behavior for the default Clock: the default Clock is no longer hidden while the Diary panel opens and does not wait for the opening-ready/dimension gate. The readiness and 100×36px measurement guard remain only for a saved custom absolute position, where measurement is required. The immediate open-time measurement and existing ResizeObserver remain. Clock style, colour, size/position values, saved-position spacer, Button Set Karein, Meri Diary heading, Me and × controls are unchanged.
- Only `web-source/index.html` and synchronized `diary-web/index.html` changed. No other buttons/features, notes/photos/PIN/data, native Android, APK, or MUAZZIN files changed.
- Safety backup of pre-fix Web 701 Main: `backup/pre-clock-default-visible-web701-2026-12-14`. Fix branch: `fix/clock-default-show-immediately-web702-2026-12-14`. PR #876 merged to Main as `b9c3cec00bec17b3df82a7ff1ab8c6e7a59c8b54`.
- The established source-only publisher-trigger procedure was followed in PR #877, merged as `ba2309522c2ce3cfdb95bf0220003aca57b5463f`. Standard publisher workflow #1057 / run ID `49308126527` completed SUCCESS and prepared Web Update 702.
- Publisher log reports Web 702 SHA-256 `c5012c682e38cc7453510f7729048413417fb312bf13b6ab64e42e1827a5773c`. Post-publication Main verification: `latest.json` advertises `webVersion: 702` and this exact SHA-256; `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `db38c715840921f6066647cd0271569ea9d3711c`.
- APK remains My Diary 1.0.233 / versionCode 232 / package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native change, signing, or release.
- Publication/source/mirror/checksum verification: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation. Ask user to install Web 702, close and reopen Diary several times, and confirm the default Clock appears immediately and fully, without the two-second wait or partial-line flash. Verify saved custom Clock position and all other buttons remain unchanged. Do not claim device PASS until user confirms.

---

# My Diary — Clock Appears Immediately on Diary Open — Web Update 701 Published — Device Test Pending — 2026-12-14

- User reported that the existing digital Clock appeared about two seconds after opening the Diary panel; the earlier thick/partial-line flash had already stopped. All other buttons were correct and must remain untouched. This is the Diary header Clock, not 🌍 World Clock.
- Reviewed this Master Register, live `latest.json`, the exact Web 698/699/700 entries, Main source/mirror, and the established `.github/workflows/publish-diary-web-update.yml` process before editing.
- Confirmed the Web 699/700 opening gate used two nested `requestAnimationFrame` waits before measuring the Clock. The overlay is already given its `open` class before `refreshDiaryClockSpacerAfterOpen()` runs. Minimal Web 701 change: call the existing `measureAfterLayout()` immediately after the overlay opens, removing only the two-frame wait. The existing opening-ready gate, 100×36px complete-dimensions guard, ResizeObserver, Clock style, size/position storage, saved-position spacer, Button Set Karein, Meri Diary heading, Me and × controls remain unchanged.
- Only `web-source/index.html` and synchronized `diary-web/index.html` changed. No other buttons/features, notes/photos/PIN/data, native Android, APK, or MUAZZIN files changed.
- Safety backup branch: `backup/pre-clock-opening-delay-web700-2026-12-14`. Fix branch: `fix/clock-show-immediately-web701-2026-12-14`. Fix PR #874 merged to Main as `15484022d9776ab17967e63efa1bd5a145feb9cc`. The earlier experimental per-frame-loop PR #873 was closed unmerged and is not part of Main.
- The established source-only publisher-trigger process was followed in PR #875, merged as `2db0d3f81f920da0cd94b98adc531a0afebc7710`. Publisher run #1054 / `49306945019` completed SUCCESS and repaired the stale checksum for the already-matching Web 700 source/mirror; the source-only trigger then caused standard publisher run #1055 / `49307053050` to complete SUCCESS and prepare Web Update 701.
- Publisher log reports Web 701 SHA-256 `56a49f35e80113d42923b92fab2102ca1bd294c8fa78beea1d294430b08a3a6b`. Post-publication Main verification: `latest.json` is valid and advertises `webVersion: 701` with this exact checksum; `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `6819292944993dc8b7acf1954eadb6cf3bf9ba7f`. Both contain immediate measurement and no longer contain the nested two-frame opening wait.
- APK remains My Diary 1.0.233 / versionCode 232 / package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. No APK build, native change, signing, or release.
- Publication/source/mirror/checksum verification: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation. Ask user to install Web 701, close and reopen Diary several times, and confirm the Clock appears immediately and fully with no thick/partial line; verify saved Clock position/size and all other buttons remain unchanged. Do not claim device PASS until user confirms.

---

# My Diary — Clock Opening Partial-Line Guard — Web Update 700 Published — Device Test Pending — 2026-12-14

- User clarified the only defect is the existing digital Clock inside the My Diary panel briefly appearing as a thick/partial line before fully rendering. All other buttons are already correct and must remain untouched. This is not the separate World Clock.
- Main Register and live Main files were checked first. Before the fix, Web Update was 699; APK remained My Diary 1.0.233 / versionCode 232 / package com.personal.diaryapp. Main source and mirror were byte-identical at blob SHA bc1e6e885dbada5ae19384118385a7f9b57f06b9.
- Source inspection found the Web 699 opening gate's measurable-dimensions check existed only inside the saved absolute-position branch. The default Clock layout could therefore be revealed before its complete box had usable dimensions. The correction moves a shared measurement gate ahead of both default and saved-position branches: the header must have measurable width/height and the Clock box must be at least 100px wide and 36px high before reveal. Existing Clock appearance, size/position storage, transform, saved-position spacer, Button Set Karein, Meri Diary heading, Me and × controls are unchanged.
- Only the existing Clock opening/layout code in web-source/index.html and synchronized diary-web/index.html changed. No other buttons/features, notes/photos/PIN/data, native Android, APK, or MUAZZIN files changed.
- Safety backup branch: backup/pre-clock-measurement-guard-web699-2026-12-14. Fix branch: fix/clock-default-measurement-guard-web700-2026-12-14. PR #871 merged to Main as ee0bf0b951e7e18e3343f9f9dc37544f1752d4df.
- Publisher run #1052 / 49303083447 completed SUCCESS but only repaired the stale checksum for Web 699 because source and mirror were already synchronized. The established source-only publisher-trigger procedure was followed in PR #872, merged as ac479f331eea2a7519ef20814e53b4294ad2a204.
- Standard web publisher workflow #1053 / run ID 49303253251 completed SUCCESS and prepared Web Update 700. Publisher log reports SHA-256 237c5cd99d870bbfa359b0eff720c025f472c169e4a13df50a3db01bc98dfed9.
- Post-publication Main verification: latest.json advertises webVersion 700 and the same SHA-256. web-source/index.html and diary-web/index.html are byte-identical at Git blob SHA cd23ce988d45383b64e67812a3c04f7c3d06cd87; both contain the shared complete-measurement guard. latest.json remains valid and preserves APK feed fields.
- APK remains My Diary 1.0.233 / versionCode 232, APK SHA-256 75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245. No APK build, native change, signing, or release.
- Publication/source/mirror/checksum verification: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation. Ask user to install Web 700, close and reopen Diary several times, and verify the Clock appears fully from the first moment with no thick/partial line; verify saved Clock position/size and all other buttons remain unchanged. Do not claim device PASS until user confirms.

---

# My Diary — Clock Opening Flash Fix — Web Update 699 Published — Device Test Pending — 2026-12-14

- User clarified that the actual defect is the existing **digital Clock inside the My Diary panel** briefly showing a thick/partial line before fully appearing when Diary opens/reopens. Do not change the Meri Diary heading or the separate 🌍 World Clock.
- Root cause in Web 697/698: the opening-readiness visibility gate applied only when Clock had saved custom x/y coordinates. In the default position, `apply('clock')` could clear visibility before the opening layout settled; a previously installed ResizeObserver could also reveal it early.
- Minimal Web 699 correction: while `diaryClockOpeningReady` is false, `apply('clock')` now keeps the Clock hidden for **both default and custom-position layouts**. Every opening begins by hiding the Clock; the existing two-animation-frame settle callback marks it ready and applies the layout. The saved absolute-position dimension guard remains in place.
- Scope: only the existing Clock opening/visibility logic in `web-source/index.html` and the synchronized `diary-web/index.html`. No Meri Diary heading, Me/×, Button Set Karein settings, Clock styling/time/date, notes/photos/PIN/data, other features, native Android, APK, or MUAZZIN changes.
- Safety backups: `backup/pre-clock-unconditional-opening-gate-web698-2026-12-14` (pre-fix Web 698 Main); `backup/pre-web699-publisher-trigger-2026-12-14` (pre-publisher-trigger Main).
- Feature branch `fix/clock-unconditional-opening-gate-web699-2026-12-14`; PR #869 merged as `afb8ce0bac1ed038618fbca7f480d6aa4c64213c`. Publisher-trigger PR #870 merged as `b290ef4e630230b9523d8c3b00157bb5be168f07`.
- The first publisher pass after PR #869 repaired the feed checksum but did not increment the web version because source and mirror already matched. The established source/mirror-difference publisher-trigger procedure was then followed. Standard publisher workflow **#1051 / run ID `49301318217`** completed **SUCCESS**; job `151694090504` reports all publish steps completed successfully and prepared **Web Update 699** with SHA-256 `c85a4756c37363b1e85bcfdb124ca4fe0dd1feda1bf7ccdd64cffe13d41dd07f`.
- Post-publication Main verification: `latest.json` advertises `webVersion: 699` and the same SHA-256. `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `bc1e6e885dbada5ae19384118385a7f9b57f06b9`. Independently calculated exact UTF-8 SHA-256 matches the feed. Both files contain the universal opening gate for default and saved-position Clock layouts.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native Android change, signing, or release.** My Diary only; MUAZZIN untouched.
- **Web Update 699 publication/source/mirror/checksum verification: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Ask the user to install Web 699 via Check for Update, close and reopen Diary several times, and confirm the Clock appears fully without any line flash in both default and saved-position layouts. Do not mark device tests PASS until the user confirms.

---

# My Diary — Clock Opening Flash Fix — Web Update 698 Published — Device Test Pending — 2026-12-14

- User reported that when closing and reopening My Diary, the Clock briefly showed a thick/partial line before fully appearing. The targeted Web 698 correction adds an opening-readiness gate: each Diary open resets readiness and keeps a saved-position Clock hidden; after the existing two-animation-frame layout-settling step, readiness is enabled and the saved Clock layout is applied. ResizeObserver callbacks during the opening window cannot reveal the Clock prematurely.
- Scope is limited to the existing Clock opening/layout logic in `web-source/index.html` and the synchronized `diary-web/index.html`. Preserved Clock appearance, saved x/y/size, Button Set Karein, Meri Diary heading, Me and × controls, notes/photos/PINs/data, reminders/widgets, native Android, APK, and MUAZZIN.
- Pre-edit safety backup: `backup/pre-clock-opening-flash-web697-2026-12-14` (known-good Web 697 baseline). Additional pre-publisher-trigger Main backup: `backup/pre-web698-publisher-trigger-2026-12-14`.
- Feature branch: `fix/clock-opening-flash-web698-2026-12-14`. PR #867 merged to Main as `4bfadf4954cbed5ae482be9efdbb688eba4cca8b`.
- Standard publisher-trigger branch: `publish/web698-standard-trigger-2026-12-14`. PR #868 merged to Main as `59f6b8f93a8748b1ce91356de6d9d3d57cb9b853`. The first publisher run #1048 / run ID `49299678565` succeeded but only synchronized the checksum because source and mirror already matched; the established publisher-trigger procedure was then followed. Standard publisher workflow #1049 / run ID `49299949220` completed **SUCCESS** and published **Web Update 698**.
- Post-publish Main verification: `web-source/index.html` and `diary-web/index.html` are byte-identical at Git blob SHA `a9bd79c5a6b6e65dcf467c261d7ecef77d0a8443`. Independently calculated exact UTF-8 SHA-256 is `d23e8f598283bb41f1ddb18acc28c0f652ded2ce75f3ebdcecce28dedbe65562`; it matches live `latest.json.webSha256`. Live `latest.json` advertises `webVersion: 698`. Both inline JavaScript blocks passed syntax compilation (2/2).
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native Android change, signing, or release.** My Diary only; MUAZZIN untouched.
- **Publication/source/mirror/checksum/JavaScript syntax verification: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Do not mark device tests PASS until the user confirms Web 698 installs and the Clock opens without the partial/thick-line flash, while its saved position/size and the Meri Diary heading, Me and × controls remain correct.

---

# My Diary — Clock Opening Flash Fixed — Web Update 697 Published — Device Test Pending — 2026-12-14

- User reported that when closing and reopening My Diary, the digital Clock briefly showed only a thin line before the full Clock appeared. Diagnosis: the saved absolute Clock layout was first applied while the Diary panel/header was detached and had zero layout dimensions; the later open-time measurement then corrected it, causing the visible flash.
- Minimal fix in PR #865: when a saved Clock position is present but the header or Clock has no measurable dimensions, keep only the Clock temporarily hidden and defer applying its absolute position. After the Diary opens and real dimensions are available, apply the existing saved position/size and reveal the Clock. When no custom Clock position is saved, clear the temporary visibility override.
- Preserved Clock design/colour, saved position and size values, Button Set Karein behavior, Meri Diary heading, Me and × controls, all other features/data/PINs/photos, native Android, APK, and MUAZZIN.
- Safety backup branch: `backup/pre-clock-opening-flash-web696-2026-12-14`. Feature branch: `fix/clock-opening-flash-web697-2026-12-14`. PR #865 merged to Main as `70dddd60d3bfa57446e4d6c8c51d954daead67a3`.
- Both inline JavaScript blocks passed syntax compilation (2/2). Main source and mirror were published byte-identically at Git blob SHA `fb9f5f6dab7ffecb53f242d2b4858437b96f8027`.
- Publisher-trigger PR #866 merged as `0b3a7b6e6b14edbf750fa0b1d2ae88000aeca0db`. Standard publisher workflow #1047 / run ID `49296542709` completed **SUCCESS** and published **Web Update 697** with SHA-256 `4cb0b7102eb241c286edd18a0f5d72fc7263428ef5f27fbc5b9ef785e1ae790e`. Live Main `latest.json` is valid and advertises Web 697 with this exact publisher-calculated checksum; source and mirror are byte-identical.
- APK remains **My Diary 1.0.233 / versionCode 232**, package `com.personal.diaryapp`, APK SHA-256 `75e16b1665fa98e11543ac7440b7d8dd1a25c22bc1cbc4a659b09ecea9fe2245`. **No APK build, native Android change, or release.** My Diary only; MUAZZIN untouched.
- **Publication/source/mirror/checksum/JavaScript syntax verification: PASS. Check for Update: pending user confirmation. Phone Test: pending user confirmation.** Do not mark device tests PASS until the user confirms that Web 697 installs and the Clock opens without the partial-line flash, while its saved position and other controls remain correct.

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


# My Diary — Direct Restore Attempt to Web Update 696 — 2026-12-14

- User requested trying the exact previously confirmed Web Update **696** number first, before using a new rollback delivery number. This is a deliberate direct-version rollback attempt; do not silently convert it to Web 704.
- Restored bundle source is the exact Web 696 published source blob `e3c97557a77cb02d33a83aad2020683fd3f259da`, previously verified by publisher workflow #1045 / run `49293931500` with SHA-256 `fec4aeb59bfc754991afe3da2b0796084253d9355e91da090240749433dee84b`. Both `web-source/index.html` and `diary-web/index.html` are set to this same blob.
- The update feed is deliberately set to `webVersion: 696` and the exact Web 696 checksum. The normal publisher workflow should detect that source, mirror, and checksum already match and skip auto-incrementing the number.
- Safety backup branch: `backup/pre-direct-web696-rollback-web703-2026-12-14` (pre-change Main commit `7ee9ad998f31bfbb57fad45e35d0554278a0bb43`). Work branch: `rollback/direct-web696-restore-2026-12-14`.
- **Publication and device update result: PENDING.** This direct lower-number attempt may not be offered to phones already on a higher webVersion. Do not mark Check for Update or Phone Test PASS. If the user's phone does not receive Web 696, use the user's approved fallback: publish the same exact Web 696 bundle under the next new delivery number.
- APK remains My Diary 1.0.233 / versionCode 232; no APK build. My Diary only; MUAZZIN untouched.


# My Diary — Direct Restore Web Update 696 — Restore Prepared / Phone Test Pending — 2026-12-14

- User reported the Clock opening flash/line remained unresolved and explicitly requested removing the newer Web Updates and restoring the exact previously confirmed Web Update **696** directly.
- Current newer delivery Web 698 (including the attempted Clock first-paint correction) is being removed from the live source/feed by restoring the exact Web 696 HTML bundle; this is a direct lower-number restore, **not** a new incremented Web version. The exact restored source and mirror are the previously verified Git blob `e3c97557a77cb02d33a83aad2020683fd3f259da`; the Web 696 SHA-256 is `fec4aeb59bfc754991afe3da2b0796084253d9355e91da090240749433dee84b`.
- The restored manifest keeps My Diary package `com.personal.diaryapp`, APK `1.0.233` / versionCode `232`, and APK SHA-256 unchanged. It advertises `webVersion: 696` and the exact Web 696 checksum. No APK build or native changes.
- Safety backup branch: `backup/pre-direct-web696-restore-web698-2026-12-14` at pre-restore Main commit `3373762fba0e1f3e9900c6aee779834ed3e9e547`. Restore branch: `rollback/direct-web696-restore-web698-2026-12-14`.
- PR #883 merged to Main as `e6a5a0b2f9f277357a4ba9c9e86fea67564e600c`. Publisher workflow #1064 / run `49322968713` completed **SUCCESS**. Live Main source and mirror both match exact Web 696 blob `e3c97557a77cb02d33a83aad2020683fd3f259da`; live `latest.json` advertises Web 696 and the expected SHA-256 `fec4aeb59bfc754991afe3da2b0796084253d9355e91da090240749433dee84b`. Publisher log confirms the source/mirror/checksum already match and correctly skipped creating a new version. APK remains 1.0.233 / code 232, unchanged; no APK build. **Publication: PASS. Check for Update: PENDING. Phone Test: PENDING.** User must confirm the app receives Web 696 and that the previous working Clock behavior is restored. My Diary only; MUAZZIN untouched.
