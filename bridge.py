"""Checked ctypes wrapper for the exported scalar function; no zero-copy claims."""
import ctypes
from pathlib import Path
class BloodBridge:
    def __init__(self, library):
        self.lib=ctypes.CDLL(str(Path(library).resolve(strict=True)))
        self.add=self.lib.blood_add_i32
        self.add.argtypes=[ctypes.c_int32,ctypes.c_int32]
        self.add.restype=ctypes.c_int64
        self.trap=self.lib.blood_last_trap_code
        self.trap.argtypes=[]
        self.trap.restype=ctypes.c_uint32
    def add_i32(self,a,b):
        for x in (a,b):
            if type(x) is not int or not -2**31<=x<2**31: raise ValueError("expected signed 32-bit integer")
        result=self.add(a,b)
        if self.trap(): raise RuntimeError("Blood reported a native trap")
        return result
