"""Linux ctypes reference wrapper. Supply the separately compiled native library."""
import ctypes
import math
from pathlib import Path

class BloodBridge:
    def __init__(self, library):
        self.lib = ctypes.CDLL(str(Path(library).resolve(strict=True)))
        self.add = self.lib.blood_add_i32
        self.add.argtypes = [ctypes.c_int32, ctypes.c_int32]
        self.add.restype = ctypes.c_int64
        self.fadd = self.lib.blood_add_f64
        self.fadd.argtypes = [ctypes.c_double, ctypes.c_double]
        self.fadd.restype = ctypes.c_double
        self.byte_length = self.lib.blood_utf8_byte_length
        self.byte_length.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_size_t]
        self.byte_length.restype = ctypes.c_uint64
        self.trap = self.lib.blood_last_trap_code
        self.trap.argtypes = []
        self.trap.restype = ctypes.c_uint32

    def _checked(self, fn, *args):
        result = fn(*args)
        if self.trap():
            raise RuntimeError("Blood reported a native trap")
        return result

    def add_i32(self, a, b):
        for x in (a, b):
            if type(x) is not int or not -2**31 <= x < 2**31:
                raise ValueError("expected signed 32-bit integer")
        return self._checked(self.add, a, b)

    def add_f64(self, a, b):
        if any(type(x) is not float or not math.isfinite(x) for x in (a, b)):
            raise ValueError("expected finite float operands")
        result = self._checked(self.fadd, a, b)
        if not math.isfinite(result):
            raise OverflowError("nonfinite sum")
        return result

    def utf8_byte_length(self, value):
        if type(value) is not str:
            raise ValueError("expected a string")
        encoded = value.encode("utf-8")
        buf = (ctypes.c_uint8 * len(encoded)).from_buffer_copy(encoded)
        return self._checked(self.byte_length, buf, len(encoded))
