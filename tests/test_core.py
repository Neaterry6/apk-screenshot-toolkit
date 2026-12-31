import unittest
from apk_screenshot import core
class Fake:
    def __init__(self): self.calls=[]
    def __call__(self,cmd,capture_output=True,**kw):
        self.calls.append(cmd)
        class R: pass
        r=R(); r.stdout=b"\x89PNGdata" if "screencap" in cmd else "List of devices attached\nemulator-5554\tdevice\n"; return r
class T(unittest.TestCase):
    def test_devices(self): self.assertEqual(core.devices(Fake()),["emulator-5554"])
    def test_rotate(self):
        f=Fake(); core.rotate("landscape",runner=f)
        self.assertIn("user_rotation",f.calls[-1]); self.assertEqual(f.calls[-1][-1],"1")
    def test_preset_and_shot(self):
        f=Fake(); core.preset("tablet",runner=f); self.assertIn("1600x2560",f.calls[-1])
        import tempfile,os
        out=os.path.join(tempfile.mkdtemp(),"s.png"); core.screenshot(out,runner=Fake())
        self.assertTrue(open(out,"rb").read().startswith(b"\x89PNG"))
    def test_record_flow(self):
        f=Fake(); core.record("demo.mp4",10,runner=f)
        flat=[" ".join(c) for c in f.calls]
        self.assertTrue(any("screenrecord" in c for c in flat)); self.assertTrue(any("pull" in c for c in flat))
if __name__=="__main__": unittest.main()
