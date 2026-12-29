# Driver note: Power Manager (AppleT8015PMGR) — first offline pass

Target: port `AppleT8015PMGR` into the A10 iOS 17 (Darwin 23) kernel for Approach B.
All static analysis of the real kernelcaches. Nothing built or tested on hardware.

## What PMGR is
The power manager: clocks, power domains and device power gating for the SoC. It is a child of
`AppleARMPlatform` and `ApplePMGR`, and it matches against the `pmgr` node in the device tree. If
PMGR doesn't come up, nothing downstream powers on — so it's an early, essential driver.

## Finding 1 — dependency sets are identical (good)
Extracted OSBundleLibraries from both kexts:

| | AppleT8015PMGR (A11, iOS16) | AppleT8010PMGR (A10, iOS17) |
|---|---|---|
| com.apple.kpi.bsd / libkern / mach / iokit / unsupported / private | yes | yes |
| com.apple.kec.Libm | yes | yes |
| com.apple.driver.AppleARMPlatform | yes | yes |
| com.apple.driver.ApplePMGR | yes | yes |

The T8015 power manager needs **exactly the same** bundle-level dependencies as the T8010 one, and
both parents (`AppleARMPlatform`, `ApplePMGR`) are present in BOTH kernels. So dropping
`AppleT8015PMGR` into the iOS 17 kernel introduces **no missing dependency** at the bundle level.

## Finding 2 — the real compatibility question is one level down
`AppleT8015PMGR` was compiled against iOS 16's `ApplePMGR`/`AppleARMPlatform` and the Darwin 22
KPIs. In the iOS 17 kernel those parents are the Darwin 23 versions. The port is sound only if the
C++ v-table / class ABI of `ApplePMGR` and `AppleARMPlatform` did not change incompatibly 16→17.
The KPI_DELTA pass showed the kernel's exported symbol surface barely moved, which is encouraging,
but IOKit class layout is not visible from the symbol table.

## Open items (need better tooling, NOT guessed here)
1. Resolve `AppleT8015PMGR`'s symbol-level imports. In a prelinked kernelcache these go through
   fixup chains, not a per-kext symtab (our quick extractor returns 0 — a tooling limit, not a
   result). Use blacktop/ipsw or resolve `__DATA_CONST.__got` against the kernel symtab.
2. Diff the IOKit class ABI of `ApplePMGR` / `AppleARMPlatform` between Darwin 22 and 23
   (v-table size/order), since PMGR subclasses/consumes them.
3. Confirm the iPhone 8 device tree `pmgr` node (register ranges, ps-* power-state entries) is
   carried from the iPhone 8's own iOS 16 tree, not the iPad's.

## Honest status
Encouraging first pass: PMGR's dependency graph ports cleanly in principle. The decisive checks
(IOKit class ABI, symbol-level fixups) need a proper kernelcache analysis tool and, ultimately, a
device. Added `tools/kext_deps.py` to reproduce Finding 1 for any kext.
