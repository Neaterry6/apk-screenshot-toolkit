import argparse
from . import core
def main(argv=None):
    ap=argparse.ArgumentParser(prog="apk-screenshot",description="Screenshot/record Android apps over ADB.")
    ap.add_argument("--serial",help="device serial (see: devices)")
    sub=ap.add_subparsers(dest="cmd",required=True)
    sub.add_parser("devices")
    p=sub.add_parser("install"); p.add_argument("apk")
    p=sub.add_parser("launch"); p.add_argument("package")
    p=sub.add_parser("shot"); p.add_argument("-o","--output",default="screen.png")
    p=sub.add_parser("record"); p.add_argument("-o","--output",default="demo.mp4"); p.add_argument("--seconds",type=int,default=30)
    p=sub.add_parser("rotate"); p.add_argument("orientation",choices=sorted(core.ROTATIONS))
    p=sub.add_parser("preset"); p.add_argument("name",choices=sorted(core.PRESETS)+["reset"])
    a=ap.parse_args(argv)
    if a.cmd=="devices": print("\n".join(core.devices()) or "no devices — enable USB debugging and connect")
    elif a.cmd=="install": print(core.install(a.apk,a.serial).stdout)
    elif a.cmd=="launch": core.launch(a.package,a.serial); print("launched",a.package)
    elif a.cmd=="shot": print(core.screenshot(a.output,a.serial))
    elif a.cmd=="record": print(core.record(a.output,a.seconds,a.serial))
    elif a.cmd=="rotate": core.rotate(a.orientation,a.serial); print("rotated",a.orientation)
    elif a.cmd=="preset": core.preset(a.name,a.serial); print("preset",a.name)
    return 0
if __name__=="__main__": raise SystemExit(main())
