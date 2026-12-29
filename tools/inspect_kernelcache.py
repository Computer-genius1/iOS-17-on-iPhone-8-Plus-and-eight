#!/usr/bin/env python3
"""Inspect a kernelcache: Darwin/XNU version, SoC target, arch, kext list, symbol count.

    pip install pyimg4
    python3 tools/inspect_kernelcache.py kernelcache.release.iphone10
Handles IMG4/IM4P-wrapped, compressed kernelcaches and bare Mach-O.
"""
import sys, struct, re

def to_macho(data):
    if data[:4] in (b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe"):
        return data
    try:
        import pyimg4
        im4p=pyimg4.IM4P(data); im4p.payload.decompress()
        return im4p.payload.output().data
    except Exception as e:
        raise SystemExit(f"could not unwrap: {e}")

FAT=0xcafebabe
def inner(m): return struct.unpack(">I",m[16:20])[0] if struct.unpack(">I",m[:4])[0]==FAT else 0

def segments_symbols_kexts(data):
    b=inner(data); m=data[b:]
    ncmds=struct.unpack("<I",m[16:20])[0]; off=32
    nsyms=0; kexts=[]
    for _ in range(ncmds):
        cmd,cs=struct.unpack("<II",m[off:off+8])
        if cmd==0x2:
            _,n2,_,_=struct.unpack("<IIII",m[off+8:off+24]); nsyms=n2
        if cmd==0x19 and m[off+8:off+24].split(b"\x00")[0]==b"__PRELINK_INFO":
            fo,fsz=struct.unpack("<QQ",m[off+40:off+56])
            blob=m[fo:fo+fsz]
            kexts=sorted({x.decode() for x in re.findall(rb"<key>CFBundleIdentifier</key>\s*<string>([^<]+)</string>",blob)})
        off+=cs
    return nsyms, kexts

def main():
    if len(sys.argv)<2: raise SystemExit(__doc__)
    data=to_macho(open(sys.argv[1],"rb").read())
    ver=re.search(rb"Darwin Kernel Version[^\x00]+", data)
    print("version:", ver.group(0).decode() if ver else "?")
    nsyms, kexts = segments_symbols_kexts(data)
    print("symbols:", nsyms, " kexts:", len(kexts))
    for k in kexts:
        if re.search(r"T801[05]|AGX|ARMPlatform|PMGR|DART|SART|CameraInterface|ErrorHandler", k):
            print("  platform:", k)

if __name__=="__main__":
    main()
