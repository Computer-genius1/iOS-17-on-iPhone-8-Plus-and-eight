#!/usr/bin/env python3
"""Diff the kext (CFBundleIdentifier) sets of two unwrapped kernelcache Mach-Os.

    python3 tools/kext_diff.py A11_iOS16.macho A10_iOS17.macho
Prints shared / only-in-A / only-in-B counts and the platform-driver lines.
Pair with inspect_kernelcache.py; input is the decompressed Mach-O.
"""
import sys, struct, re
FAT=0xcafebabe
def inner(m): return struct.unpack(">I",m[16:20])[0] if struct.unpack(">I",m[:4])[0]==FAT else 0
def kexts(path):
    m=open(path,"rb").read(); b=inner(m); mm=m[b:]
    nc=struct.unpack("<I",mm[16:20])[0]; off=32
    for _ in range(nc):
        cmd,cs=struct.unpack("<II",mm[off:off+8])
        if cmd==0x19 and mm[off+8:off+24].split(b"\x00")[0]==b"__PRELINK_INFO":
            fo,fsz=struct.unpack("<QQ",mm[off+40:off+56]); blob=mm[fo:fo+fsz]
            return sorted({x.decode() for x in re.findall(rb"<key>CFBundleIdentifier</key>\s*<string>([^<]+)</string>",blob)})
        off+=cs
    return []
if len(sys.argv)<3: raise SystemExit(__doc__)
a=set(kexts(sys.argv[1])); b=set(kexts(sys.argv[2]))
print("A:%d  B:%d  shared:%d  onlyA:%d  onlyB:%d"%(len(a),len(b),len(a&b),len(a-b),len(b-a)))
plat=re.compile(r"T801[05]|AGX|ARMPlatform|PMGR|DART|SART|CameraInterface|ErrorHandler|CLPC|SmartIO|PCIe")
for label,s in (("only in A",a-b),("only in B",b-a)):
    hits=[k for k in sorted(s) if plat.search(k)]
    if hits:
        print("\nplatform kexts %s:"%label)
        for k in hits: print("  ",k)
