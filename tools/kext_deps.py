#!/usr/bin/env python3
"""Print a kext's load address and OSBundleLibraries (KPI deps) from a kernelcache Mach-O.

    python3 tools/kext_deps.py A11_iOS16.macho AppleT8015PMGR
Parses the __PRELINK_INFO plist (Apple ID/IDREF compact form) targetedly.
Note: symbol-level imports in a prelinked kernelcache are resolved via fixup
chains, not a per-kext symtab, so this reports bundle-level deps only. For
symbol/struct-level analysis use blacktop/ipsw.
"""
import sys, struct, re
FAT=0xcafebabe
def inner(m): return struct.unpack(">I",m[16:20])[0] if struct.unpack(">I",m[:4])[0]==FAT else 0
def prelink_blob(mm):
    nc=struct.unpack("<I",mm[16:20])[0]; off=32
    for _ in range(nc):
        cmd,cs=struct.unpack("<II",mm[off:off+8])
        if cmd==0x19 and mm[off+8:off+24].split(b"\x00")[0]==b"__PRELINK_INFO":
            fo,fsz=struct.unpack("<QQ",mm[off+40:off+56]); return mm[fo:fo+fsz]
        off+=cs
    return b""
def kext_block(t,name):
    i=t.find(b"<key>CFBundleName</key><string>"+name.encode()+b"</string>")
    if i<0: return None
    start=t.rfind(b"<dict>",0,i); depth=0
    for mo in re.finditer(rb"<dict>|</dict>",t[start:]):
        depth+= 1 if mo.group()==b"<dict>" else -1
        if depth==0: return t[start:start+mo.end()]
    return None
def main():
    if len(sys.argv)<3: raise SystemExit(__doc__)
    mm=open(sys.argv[1],"rb").read(); b=inner(mm)
    t=prelink_blob(mm[b:]).split(b"\x00")[0]
    blk=kext_block(t,sys.argv[2])
    if not blk: raise SystemExit("kext not found: "+sys.argv[2])
    la=re.search(rb'_PrelinkExecutableLoadAddr</key><integer[^>]*>(0x[0-9a-fA-F]+)</integer>',blk)
    print("loadAddr:", la.group(1).decode() if la else "?")
    m=re.search(rb"<key>OSBundleLibraries</key><dict>(.*?)</dict>",blk,re.S)
    print("OSBundleLibraries:")
    for k in (re.findall(rb"<key>([^<]+)</key>",m.group(1)) if m else []):
        print("  ", k.decode())
if __name__=="__main__": main()
