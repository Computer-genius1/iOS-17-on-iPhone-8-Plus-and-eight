#!/usr/bin/env python3
"""Diff Apple device tree property names between two DeviceTree.*.im4p files.

    pip install pyimg4
    python3 tools/devicetree_diff.py OLD.im4p NEW.im4p
Use the SAME board across two iOS versions to isolate version-new properties.
"""
import sys, struct
def unwrap(p):
    import pyimg4
    im=pyimg4.IM4P(open(p,"rb").read())
    try: im.payload.decompress()
    except Exception: pass
    return im.payload.output().data
def props(dtb):
    names=set()
    def rd(o):
        np,nc=struct.unpack("<II",dtb[o:o+8]); o+=8
        for _ in range(np):
            nm=dtb[o:o+32].split(b"\x00")[0].decode("ascii","replace"); o+=32
            ln=struct.unpack("<I",dtb[o:o+4])[0]&0x7fffffff; o+=4; o+=(ln+3)&~3
            names.add(nm)
        for _ in range(nc): o=rd(o)
        return o
    rd(0); return names
if len(sys.argv)<3: raise SystemExit(__doc__)
a=props(unwrap(sys.argv[1])); b=props(unwrap(sys.argv[2]))
print("only in NEW (%d):"%len(b-a))
for p in sorted(b-a): print("  ",p)
print("only in OLD (%d)"%len(a-b))
