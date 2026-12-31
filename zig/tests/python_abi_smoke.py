import ctypes
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
libdir = root / "zig-out" / "lib"
if sys.platform == "win32":
    library_path = libdir / "ivhs_kungen_zig.dll"
elif sys.platform == "darwin":
    library_path = libdir / "libivhs_kungen_zig.dylib"
else:
    library_path = libdir / "libivhs_kungen_zig.so"
if not library_path.exists():
    raise SystemExit(f"Zig shared library was not built: {library_path}")

library = ctypes.CDLL(str(library_path))
library.ivhs_kungen_zig_abi_version.argtypes = []
library.ivhs_kungen_zig_abi_version.restype = ctypes.c_uint32
library.ivhs_kungen_validate_lesson_span.argtypes = [
    ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64, ctypes.POINTER(ctypes.c_uint64)
]
library.ivhs_kungen_validate_lesson_span.restype = ctypes.c_uint8

assert library.ivhs_kungen_zig_abi_version() == 1
end = ctypes.c_uint64()
assert library.ivhs_kungen_validate_lesson_span(4, 6, 12, ctypes.byref(end)) == 0
assert end.value == 10
assert library.ivhs_kungen_validate_lesson_span(9, 2, 10, ctypes.byref(end)) == 2
assert library.ivhs_kungen_validate_lesson_span(0, 0, 10, ctypes.byref(end)) == 2
import os
os.environ["KUNGEN_USE_ZIG_CATALOG_ABI"] = "1"
sys.path.insert(0, str(root.parent))
import kungen_app

pages = kungen_app.all_markdown_pages()
assert pages
assert kungen_app._zig_validate_catalog_span(0, 1, len(pages))
assert not kungen_app._zig_validate_catalog_span(len(pages), 1, len(pages))
print("Kungen Zig ctypes + offline reader catalog integration: OK")
