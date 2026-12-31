import os,unittest
from bridge import BloodBridge
class BridgeTests(unittest.TestCase):
    def setUp(self): self.bridge=BloodBridge(os.environ.get("BLOOD_BRIDGE_LIB","./libblood_python.so"))
    def test_parity(self):
        for a,b in [(0,0),(15,-4),(2**31-1,2**31-1),(-2**31,-2**31)]:
            self.assertEqual(self.bridge.add_i32(a,b),a+b)
    def test_bounds(self):
        for x in [True,2**31,-2**31-1,"1"]:
            with self.assertRaises(ValueError): self.bridge.add_i32(x,1)

    def test_float_and_utf8(self):
        self.assertEqual(self.bridge.add_f64(1.5, 2.25), 3.75)
        for text in ("", "Ada", "മലയാളം", "a\0b", "𐍈"):
            self.assertEqual(self.bridge.utf8_byte_length(text), len(text.encode("utf-8")))
        for bad in (float("nan"), float("inf"), True, "1"):
            with self.assertRaises(ValueError):
                self.bridge.add_f64(bad, 1.0)
        with self.assertRaises(ValueError):
            self.bridge.utf8_byte_length(b"bytes")
