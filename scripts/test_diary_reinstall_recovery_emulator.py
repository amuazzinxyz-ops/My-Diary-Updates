#!/usr/bin/env python3
"""End-to-end Android emulator test: create recovery copy, uninstall, reinstall, recover."""
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

PACKAGE = "com.personal.diaryapp"
ACTIVITY = "com.muazzin.diary.MainActivity"
RECOVERY_DIR = "/sdcard/Download/My Diary Recovery"

def run(args, check=True, capture=True):
    p = subprocess.run(args, text=True, stdout=subprocess.PIPE if capture else None,
                       stderr=subprocess.STDOUT if capture else None)
    if check and p.returncode:
        raise RuntimeError("Command failed: " + " ".join(args) + "\n" + (p.stdout or ""))
    return p.stdout or ""

def dump_ui():
    run(["adb", "shell", "uiautomator", "dump", "/sdcard/window.xml"], check=False)
    return run(["adb", "exec-out", "cat", "/sdcard/window.xml"], check=False)

def find_bounds(needle, xml_text=None):
    xml_text = xml_text if xml_text is not None else dump_ui()
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return None
    for node in root.iter("node"):
        value = (node.attrib.get("text", "") + " " + node.attrib.get("content-desc", "")).strip()
        if needle.casefold() in value.casefold():
            match = re.search(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", node.attrib.get("bounds", ""))
            if match:
                x1,y1,x2,y2=map(int,match.groups())
                return ((x1+x2)//2,(y1+y2)//2,value)
    return None

def wait_for(needle, timeout=20):
    end=time.time()+timeout
    last=""
    while time.time()<end:
        last=dump_ui()
        hit=find_bounds(needle,last)
        if hit:
            return hit
        time.sleep(1)
    raise RuntimeError("UI text not found: "+needle+"\n"+last[:5000])

def tap(needle, timeout=20):
    x,y,value=wait_for(needle,timeout)
    run(["adb","shell","input","tap",str(x),str(y)])
    print("Tapped UI:",value)
    time.sleep(2)

def launch():
    run(["adb","shell","am","force-stop",PACKAGE],check=False)
    run(["adb","shell","am","start","-n",PACKAGE+"/"+ACTIVITY])
    time.sleep(9)

def main():
    if len(sys.argv)!=2:
        raise SystemExit("Usage: test_diary_reinstall_recovery_emulator.py <debug-apk>")
    apk=sys.argv[1]
    run(["adb","wait-for-device"])
    run(["adb","install","-r",apk])
    launch()
    tap("Meri Diary",timeout=25)
    tap("Backup Banayein",timeout=25)
    time.sleep(4)
    run(["adb","shell","input","keyevent","4"],check=False)
    time.sleep(3)
    names=run(["adb","shell",'ls -1 "'+RECOVERY_DIR+'"'],check=False).splitlines()
    files=[x.strip() for x in names if x.strip().startswith("My-Diary-Recovery-") and x.strip().endswith(".json")]
    if not files:
        raise RuntimeError("Recovery copy was not created in shared Downloads. ls output:\n"+ "\n".join(names))
    print("PASS: recovery copy created in shared Downloads:",files[-1])

    run(["adb","uninstall",PACKAGE])
    time.sleep(3)
    run(["adb","install",apk])
    launch()
    ui=dump_ui()
    if "Purana Backup Mila Hai" in ui:
        print("PASS: automatic MediaStore recovery discovery succeeded after reinstall")
    elif "Purana Backup Dhoondein" in ui:
        print("INFO: previous MediaStore item was not auto-visible after reinstall; SAF fallback is required")
        tap("Backup Chunein",timeout=15)
        # DocumentsUI may show the recovery file directly in Recent or the folder in Downloads.
        selected=False
        end=time.time()+25
        while time.time()<end and not selected:
            current=dump_ui()
            for filename in files:
                hit=find_bounds(filename,current)
                if hit:
                    x,y,value=hit
                    run(["adb","shell","input","tap",str(x),str(y)])
                    print("Selected recovery file:",value)
                    selected=True
                    break
            if selected: break
            folder=find_bounds("My Diary Recovery",current)
            if folder:
                x,y,value=folder
                run(["adb","shell","input","tap",str(x),str(y)])
                print("Opened recovery folder:",value)
                time.sleep(2)
            else:
                time.sleep(1)
        if not selected:
            # One more pass after entering the folder.
            for filename in files:
                hit=find_bounds(filename)
                if hit:
                    x,y,value=hit
                    run(["adb","shell","input","tap",str(x),str(y)])
                    print("Selected recovery file:",value)
                    selected=True
                    break
        if not selected:
            raise RuntimeError("SAF picker did not expose the saved recovery file")
        wait_for("Purana Backup Mila Hai",timeout=20)
        print("PASS: SAF fallback selected and validated the recovery envelope")
    else:
        raise RuntimeError("No recovery prompt appeared after reinstall; startup UI:\n"+ui[:5000])

    tap("Restore Karein",timeout=20)
    status=wait_for("My Documents:",timeout=30)
    print("PASS: existing importNotes restore pipeline completed through recovery adapter")
    if "diaryReinstallRecoveryPrompt" in status[2]:
        raise RuntimeError("Recovery prompt did not dismiss after restore")
    print("PASS: reinstall recovery emulator end-to-end checks complete")

if __name__=="__main__":
    main()
