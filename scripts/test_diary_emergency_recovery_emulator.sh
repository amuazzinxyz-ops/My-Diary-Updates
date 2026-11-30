#!/usr/bin/env bash
set -euo pipefail

APK="diary-project/app/build/outputs/apk/debug/app-debug.apk"
test -s "$APK"
echo "Using test APK: $APK"

PKG="$(python3 - <<'PY'
import re
from pathlib import Path
s=Path("diary-project/app/build.gradle.kts").read_text()
m=re.search(r'applicationId\\s*=\\s*"([^"]+)"',s)
if not m:
    raise SystemExit("applicationId not found")
print(m.group(1))
PY
)"
echo "Test package: $PKG"

adb install "$APK"
unzip -p "$APK" assets/index.html > /tmp/diary-web-523-known-good.html
test -s /tmp/diary-web-523-known-good.html
adb push /tmp/diary-web-523-known-good.html /data/local/tmp/diary-web-523-known-good.html

printf '<!doctype html><html><head><title>Test Web 524 failure</title></head><body><h1>Simulated broken Web 524</h1><script>throw new Error("intentional Web 524 startup failure");</script></body></html>\\n' > /tmp/diary-web-524-broken.html
adb push /tmp/diary-web-524-broken.html /data/local/tmp/diary-web-524-broken.html

adb shell "run-as $PKG sh -c 'mkdir -p files/diary-web shared_prefs; cat > files/diary-web/index.html.previous'" < /tmp/diary-web-523-known-good.html
adb shell "run-as $PKG sh -c 'cat > files/diary-web/index.html'" < /tmp/diary-web-524-broken.html
adb shell "run-as $PKG sh -c 'cat > shared_prefs/diary_web_updates.xml'" <<'EOF'
<?xml version="1.0" encoding="utf-8" standalone="yes" ?>
<map>
  <int name="webVersion" value="524" />
  <int name="previousWebVersion" value="523" />
  <boolean name="webStartupPending" value="true" />
  <int name="pendingWebVersion" value="524" />
  <boolean name="forceDownloadedWebBundle" value="false" />
</map>
EOF

adb shell monkey -p "$PKG" 1
PASS=0
for attempt in $(seq 1 30); do
  PREFS="$(adb shell run-as "$PKG" cat shared_prefs/diary_web_updates.xml 2>/dev/null || true)"
  if echo "$PREFS" | grep -q 'name="webVersion" value="523"' && ! echo "$PREFS" | grep -q 'name="webStartupPending" value="true"'; then
    PASS=1
    break
  fi
  sleep 2
done

if [ "$PASS" -ne 1 ]; then
  echo "FAIL: app did not complete Web 523 rollback health check"
  adb logcat -d -s MyDiaryRecovery:E chromium:E AndroidRuntime:E
  exit 1
fi

adb exec-out run-as "$PKG" cat files/diary-web/index.html > /tmp/diary-web-523-restored.html
cmp /tmp/diary-web-523-known-good.html /tmp/diary-web-523-restored.html
echo "PASS: simulated broken Web 524 automatically rolled back to exact Web 523 HTML"
echo "PASS: Android startup health check completed and committed webVersion=523"
echo "PASS: no Check for Update interaction was used"
