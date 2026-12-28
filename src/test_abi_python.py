import ctypes
import os

# Load shared library
lib_path = os.path.join(os.path.dirname(__file__), "libabi.so")
lib = ctypes.CDLL(lib_path)

# Function signatures set karo
lib.check_stack_alignment.argtypes = [ctypes.c_uint64]
lib.check_stack_alignment.restype = ctypes.c_int

lib.check_callee_saved.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
lib.check_callee_saved.restype = ctypes.c_int

lib.get_rsp.restype = ctypes.c_uint64

# Test 1: Alignment check
rsp = lib.get_rsp()
aligned = lib.check_stack_alignment(rsp)
print(f"RSP = 0x{rsp:x}, aligned = {aligned}")

# Test 2: Callee-saved (RBX used=1, saved=0 -> clobber)
print("RBX used=1, saved=0 ->", lib.check_callee_saved(0, 1))  # expect 0

# Test 3: Callee-saved (RBX used=1, saved=1 -> safe)
print("RBX used=1, saved=1 ->", lib.check_callee_saved(1, 1))  # expect 1

# Test 4: R12 used=1, saved=0 -> clobber
print("R12 used=1, saved=0 ->", lib.check_callee_saved(0, 4))  # expect 0

# Test 5: R12 used=1, saved=1 -> safe
print("R12 used=1, saved=1 ->", lib.check_callee_saved(4, 4))  # expect 1
