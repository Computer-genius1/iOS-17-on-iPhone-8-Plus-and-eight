# Kernelcache analysis (real kernels, static, no device)

Pulled the actual (unencrypted) kernelcaches and read them. This is evidence, not speculation.
Nothing tested on hardware.

## What was examined
| | A11 target | A10 iOS 17 donor |
|---|---|---|
| Device | iPhone 8 (iPhone10,1) | iPad 7 (iPad7,11) |
| Build | iOS 16.7.16 (20H392) | iPadOS 17.7 (21H16) |
| Kernel | Darwin **22.6.0**, xnu-8796.142.1.703.8 | Darwin **23.6.0**, xnu-10063.142.1.700.5 |
| Built for | RELEASE_ARM64_**T8015** | RELEASE_ARM64_**T8010** |
| Arch | arm64 (no PAC) | arm64 (no PAC) |
| Decompressed Mach-O | ~51 MB | ~45 MB |

## Findings
1. **Same instruction set.** Both are plain arm64 (A11 and A10 predate arm64e/PAC). No PAC gap to
   cross. This is the encouraging part.
2. **Different XNU major version.** A11's newest official kernel is Darwin 22 (iOS 16); the iOS 17
   userland expects Darwin 23. That one-major-version gap IS the kernel↔userland ABI problem.
3. **The iPhone 7 port never faced this.** It boots the iPad 7's *native* iOS 17/18 kernel (Darwin
   23/24) because iPhone 7 and iPad 7 are the same SoC (T8010). A11 has no native iOS 17 kernel, so
   the A11 project cannot copy that approach - it must either cross the XNU version boundary or
   retarget a kernel's SoC. This is concrete proof A11 is a harder problem, not just "no donor."
4. **The T8015 platform code exists** - in the Darwin 22 A11 kernel (AppleT8015 etc.). The A10
   iOS 17 kernel carries AppleT8010 instead.

## Two approaches, now evidence-informed
### A. Forward-port the A11 Darwin-22 kernel under the iOS 17 (Darwin-23) userland
- Must bridge a full XNU major version of KPI/struct/syscall/trustcache drift. Large; this is
  exactly the boundary the iPhone 7 port avoided.

### B. Retarget the A10 iOS 17 (Darwin-23, T8010) kernel to T8015  ← looks more tractable
- Keeps the kernel version the userland expects (Darwin 23). The task becomes: replace T8010
  platform/SoC support (pmgr, AIC, memory map, KTRR/CTRR, SoC drivers) with T8015's, which already
  exist in the Darwin-22 A11 kernel and must be ported across ONE XNU version into the Darwin-23
  kernel. Still cross-SoC kernel bring-up, but version-matched to userland.

## Honest verdict on "can we create a tethered boot of iOS 17?"
- The tethered-boot **mechanism** on A11: yes (checkm8/pongoOS already work).
- A tethered boot **of iOS 17**: an open research problem with a concrete, describable attack
  (Approach B), uncertain outcome, and NO device needed for the next phase. Not proven possible,
  not proven impossible. This is the real frontier, stated with evidence.

## Next offline step
Load both Mach-O kernelcaches in a disassembler/ipsw tooling and enumerate, for Approach B, the
exact set of T8010 platform drivers/KPIs to swap for T8015 - producing a concrete port checklist.
