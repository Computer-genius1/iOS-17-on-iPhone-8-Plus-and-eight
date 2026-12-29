# Analysis tooling (offline, no device)

Reproduces the kernelcache analysis in `../docs/`. All read-only, no hardware.

```
pip install remotezip pyimg4

# pull just the kernelcache (not the 6 GB IPSW) for any device+version
python3 tools/fetch_kernelcache.py iPhone10,1 16.7.16 out/A11_iOS16/   # iPhone 8, A11
python3 tools/fetch_kernelcache.py iPad7,11   17.7    out/A10_iOS17/   # iPad 7, A10 donor

# inspect each: version, symbol count, platform kexts
python3 tools/inspect_kernelcache.py out/A11_iOS16/kernelcache.release.iphone10
python3 tools/inspect_kernelcache.py out/A10_iOS17/kernelcache.release.ipad7c
```

These produced docs/KERNEL_ANALYSIS.md, docs/PORT_CHECKLIST.md and docs/KPI_DELTA.md.
