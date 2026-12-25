#!/usr/bin/env python3
"""Removes text metadata (render paths, dates) from preview PNGs; pixels stay untouched.   python tools/strip_png.py Batch_006/previews [...]"""
import sys, glob, struct
def strip(p):
    d = open(p, "rb").read(); assert d[:8] == b"\x89PNG\r\n\x1a\n", p; i, out = 8, [d[:8]]
    while i < len(d): n = struct.unpack(">I", d[i:i + 4])[0]; k = d[i + 4:i + 8]; out.append(d[i:i + 12 + n] if k in (b"IHDR", b"PLTE", b"tRNS", b"IDAT", b"IEND", b"sRGB", b"gAMA", b"cHRM") else b""); i += 12 + n
    q = b"".join(out)
    if q != d: open(p, "wb").write(q)
    return q != d
if __name__ == "__main__": print(sum(strip(p) for a in sys.argv[1:] for p in glob.glob(f"{a}/*.png")), "files cleaned")
