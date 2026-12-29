# images/ — what the harness needs before it will touch a device

The harness (stage 3) refuses to proceed until ALL of these exist and validate as T8015 Image4:

- `kernelcache.img4` — a T8015 iOS 17 kernelcache (Approach B: A10 iOS 17 kernel with the SoC
  drivers swapped per ../../../docs/PORT_CHECKLIST.md). **Does not exist yet.**
- `devicetree.img4` — iPhone 8 iOS 16.7 device tree + the 16 iOS-17-new properties, with the 4
  device/SoC-specific ones regenerated for T8015 (../../../docs/data/dt_iOS17_new_prop_values.md).
- `sep.img4` — SEP-less configuration (no iOS 17 sepOS donor for A11; see docs/ASSESSMENT.md).
- `Pongo.bin` — pongoOS payload (from palera1n/checkra1n), for stage 2.

Until `kernelcache.img4` can be built, there is nothing to boot. That is the project's open work.
