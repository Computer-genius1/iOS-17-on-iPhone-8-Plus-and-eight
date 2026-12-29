# The kernelcache problem (the crux)

Everything else in this project is tractable. This document is the honest statement of the one
piece that is not, so it can be attacked directly instead of pretended around.

## Why the A10 method does not transfer
The iPhone 7 port assembles its kernelcache like this:
1. Start from the **iPad 7's** iOS 17/18 kernelcache — already compiled for **T8010 (A10)**.
2. Move the iPhone 7's own device drivers (kexts) into it (`kc_tool`).
3. Patch the device tree so userland still sees the iPhone identity.

Step 1 is the whole trick, and it only exists because iPhone 7 == iPad 7 == **T8010**.

For **T8015 (A11)** there is **no iOS 17 kernelcache from any Apple device**, because Apple never
shipped iOS 17 to any A11 product. A10's iPad 7 cache cannot be reused: it targets a different SoC
(different memory map, KTRR/CTRR lockdown, AMCC, SoC-specific drivers, cache topology).

## The two candidate approaches (both unproven)
### A. Forward-port A11's last official kernel (iOS 16.7.x) to the iOS 17 userland
- A11 *did* get an official iOS 16.7.x kernelcache (real, exists, for T8015).
- The task: make that iOS 16 kernel satisfy what the iОS 17 **userland** expects across the
  kernel↔userland boundary (KPIs, syscall/struct layouts, dyld/launchd/APFS expectations,
  Sandbox/AMFI/trustcache format changes between 16 and 17).
- Unknowns: how wide the 16→17 kernel/userland ABI gap really is; whether SPTM/exclaves-era
  changes (if any reached 17) are reachable from a 16 kernel; how many drivers need back/forward
  porting. This is large and may hit a hard incompatibility.

### B. Retarget an iOS 17 kernel from a different SoC to T8015
- Take an iOS 17 arm64 kernel (e.g. from an A10 device that got 17) and bring it up on A11.
- Unknowns: cross-SoC kernel bring-up (platform-expert, pmgr, AIC/AICv2, memory map, KTRR). A11
  and A10 differ enough that this is close to a new platform port.

## What "progress" honestly looks like here
- A reproducible way to **decrypt + analyze** the T8015 iOS 16.7.x kernelcache and the A10 iOS 17
  kernelcache side by side, diffing KPIs and driver sets.
- A written catalogue of the 16→17 userland↔kernel ABI deltas that actually matter on arm64.
- A go/no-go determination on approach A vs B **before** anyone risks a device.

## What this project will NOT do
- Ship a "kernelcache" that is untested and present it as working.
- Provide an install/boot script that could run against a device before the kernel question is
  answered. Bricking someone's only phone to look productive is not acceptable.
