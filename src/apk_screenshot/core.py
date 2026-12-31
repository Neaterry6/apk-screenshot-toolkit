import subprocess
PRESETS={"mobile":(1080,2400),"tablet":(1600,2560),"tv":(1920,1080),"square":(1080,1080)}
ROTATIONS={"portrait":0,"landscape":1,"portrait-reverse":2,"landscape-reverse":3}
def adb_cmd(*args,serial=None):
    cmd=["adb"]
    if serial: cmd+=["-s",serial]
    return cmd+list(args)
def run(cmd,runner=subprocess.run,**kw):
    return runner(cmd,capture_output=True,**kw)
def devices(runner=subprocess.run):
    r=run(adb_cmd("devices"),runner,text=True)
    return [l.split()[0] for l in r.stdout.splitlines()[1:] if l.strip().endswith("device")]
def install(apk,serial=None,runner=subprocess.run):
    return run(adb_cmd("install","-r",apk,serial=serial),runner,text=True)
def launch(package,serial=None,runner=subprocess.run):
    return run(adb_cmd("shell","monkey","-p",package,"-c","android.intent.category.LAUNCHER","1",serial=serial),runner,text=True)
def rotate(orientation,serial=None,runner=subprocess.run):
    if orientation not in ROTATIONS: raise ValueError(f"orientation must be one of {sorted(ROTATIONS)}")
    run(adb_cmd("shell","settings","put","system","accelerometer_rotation","0",serial=serial),runner)
    return run(adb_cmd("shell","settings","put","system","user_rotation",str(ROTATIONS[orientation]),serial=serial),runner)
def preset(name,serial=None,runner=subprocess.run):
    if name=="reset": return run(adb_cmd("shell","wm","size","reset",serial=serial),runner)
    if name not in PRESETS: raise ValueError(f"preset must be one of {sorted(PRESETS)} or reset")
    w,h=PRESETS[name]
    return run(adb_cmd("shell","wm","size",f"{w}x{h}",serial=serial),runner)
def screenshot(out,serial=None,runner=subprocess.run):
    r=run(adb_cmd("exec-out","screencap","-p",serial=serial),runner)
    if not r.stdout.startswith(b"\x89PNG"): raise RuntimeError("screencap did not return a PNG — is a device connected?")
    open(out,"wb").write(r.stdout); return out
def record(out,seconds=30,serial=None,runner=subprocess.run,remote="/sdcard/apk-screenshot.mp4"):
    run(adb_cmd("shell","screenrecord","--time-limit",str(seconds),remote,serial=serial),runner)
    run(adb_cmd("pull",remote,out,serial=serial),runner)
    run(adb_cmd("shell","rm",remote,serial=serial),runner)
    return out
