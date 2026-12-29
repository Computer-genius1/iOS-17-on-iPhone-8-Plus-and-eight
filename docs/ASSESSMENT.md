# Overall feasibility assessment (evidence-integrated)

Pulls together KERNEL_ANALYSIS, KPI_DELTA, PORT_CHECKLIST and DEVICETREE_ANALYSIS.
Everything here is static analysis of real Apple images. **Nothing has been tested on hardware.**

## Revised verdict
A tethered iOS 17 boot on A11 (iPhone 8 / 8 Plus / X) is **not disproven and looks more tractable
than it first appeared** — via Approach B (retarget the version-matched A10 iOS 17 kernel to
T8015), NOT via forward-porting A11's iOS 16 kernel.

Evidence for optimism:
- Both kernels are plain arm64 (no PAC gap).
- Kernel KPI surface barely moved 16→17 (5851 shared symbols; ~205 added, 22 removed).
- The SoC driver swap is a finite, enumerable set (~12 families), each with a T8015 counterpart
  already present in the A11 iOS 16 kernel.
- Only 16 iOS-17-new device-tree properties, mostly trivial tags.
- iPadOS 17 userland is arm64 by construction (the iPad 6/7 that run it are A10/arm64), so a
  userland donor exists and is ABI-compatible with A11.

## Ranked remaining risks (the honest hard parts)
1. **SPTM / exclaves-era boot trust.** The iOS 17 kernel exports exclaves/image4-monitor symbols
   (`_ml_paddr_is_exclaves_owned`, `_kernel_image4_monitor_trap`) absent from A11's iOS 16 world.
   The checkm8→pongoOS kernel-patch flow that works on A11 at iOS 16 may need rework to patch an
   iOS 17 kernel. HIGH risk; affects whether it boots at all.
2. **Struct-layout drift behind stable symbol names.** Matching KPI names don't guarantee matching
   struct ABIs; drivers can miscompile silently. Must be checked per driver. MEDIUM-HIGH.
3. **GPU (AGX G9P→G10P).** The Metal/AGX firmware+userland stack is tightly coupled and historically
   the hardest subsystem to bring up on a port. MEDIUM-HIGH.
4. **SEP-less on A11.** No iOS 17 sepOS donor exists, so SEP-less (like the A9 6s port) is the only
   option — no Touch ID/passcode/Apple Pay, and A11 data-protection/keybag paths may break more than
   on A9/A10. MEDIUM; likely degrades the result rather than blocking boot.
5. **DART/SART IOMMU differences** (A11 adds SART). LOW-MEDIUM.

## What would turn "maybe" into "yes" or "no"
- Prove or disprove that an iOS 17 (Darwin 23) kernel can be checkm8/pongoOS-patched and booted on
  T8015 at all (risk #1). This is the true gate and is testable only on a device.
- Everything up to that gate is buildable offline and is now scoped.

## Status of the five pieces
| Piece | Verdict after analysis |
|---|---|
| Boot chain | mechanism works on A11; iOS 17 kernel-patch path is the open risk (#1) |
| Userland | donor exists, arm64 — OK |
| Device tree | 16 props identified — OK, low/medium |
| SEP | SEP-less only — degraded but not blocking |
| Kernelcache | Approach B scoped to ~12 driver families + risks above — the real work |
