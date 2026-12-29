# Boot-trust analysis (risk #1): can an iOS 17 kernel be checkm8/pongoOS-patched on A11?

Investigated offline by comparing kernel structure, since this is the gate that decides whether
the project can boot at all. Static analysis; nothing tested on hardware.

## Segment layout: identical class
Both kernelcaches have the SAME segments, and crucially **neither has a `__PPLTEXT`/`__PPLDATA`
segment**:
```
__TEXT __DATA_CONST __TEXT_EXEC __KLD __LASTDATA_CONST __LAST __KLDDATA __DATA __BOOTDATA
__PRELINK_TEXT __PRELINK_INFO __PLK_TEXT_EXEC __PRELINK_DATA __PLK_DATA_CONST __PLK_LLVM_COV
__PLK_LINKEDIT __LINKINFO __LINKEDIT
```
This is the classic prelinked arm64 kernelcache layout. The A10 iOS 17 kernel is the **same
structural class** as the A11 iOS 16 kernel that pongoOS / checkra1n-KPF already patch today.

## PPL / SPTM / exclaves / CTRR (string presence)
| token | A11 iOS 16 | A10 iOS 17 | reading |
|---|---|---|---|
| CTRR | 39 | 29 | present in both; pongoOS/KPF already handle CTRR on A10/A11 |
| PPL (segment) | none | none | no separate PPL text segment in either |
| SPTM | 2 | 2 | negligible; SPTM is an A15+/arm64e mechanism, not active here |
| exclave | 0 | 73 | **new in iOS 17**: references absent from iOS 16 |

## Honest reading
- The isolation mechanism pongoOS/KPF must defeat on this hardware is **CTRR**, and it is present
  and comparable in both kernels. PPL-segment and SPTM (A12+/A15+, arm64e) are **not** the active
  mechanism on A10/A11 (plain arm64, no PAC).
- iOS 17 introduces **exclaves references** (73 strings) that iOS 16 lacks entirely. On non-arm64e
  hardware exclaves are very likely inert code paths rather than an active enforcement layer, but
  this is the one thing that could still trip a KPF written for iOS 16 kernels.

## Revised risk #1
**Lower than first flagged.** The iOS 17 A10 kernel is the same patchable class as the A11 iOS 16
kernel, with CTRR as the real barrier (already handled). The residual unknown is whether the new
exclaves code paths affect the kernel patches — answerable only by running KPF against this kernel
and, ultimately, on a device. Not a structural wall; a thing to test.
