#!/usr/bin/env python3
"""Fetch just the kernelcache from an Apple IPSW, by device+version, without downloading the IPSW.

Uses api.ipsw.me for the IPSW URL and remotezip to range-fetch the single kernelcache entry.
    pip install remotezip
    python3 tools/fetch_kernelcache.py iPhone10,1 16.7.16 out/
Modern kernelcaches (iOS 10+) are unencrypted, so no keys are needed.
"""
import sys, os, json, urllib.request
from remotezip import RemoteZip

def ipsw_url(device, version):
    with urllib.request.urlopen(f"https://api.ipsw.me/v4/device/{device}?type=ipsw") as r:
        d=json.load(r)
    for f in d["firmwares"]:
        if f["version"]==version:
            return f["url"], f["buildid"]
    raise SystemExit(f"no IPSW for {device} {version}")

def main():
    if len(sys.argv)<4: raise SystemExit(__doc__)
    device, version, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(outdir, exist_ok=True)
    url, build = ipsw_url(device, version)
    print(f"{device} {version} ({build})\n{url}")
    with RemoteZip(url) as z:
        for n in z.namelist():
            if n.lower().startswith("kernelcache"):
                print("extracting", n)
                z.extract(n, outdir)

if __name__=="__main__":
    main()
