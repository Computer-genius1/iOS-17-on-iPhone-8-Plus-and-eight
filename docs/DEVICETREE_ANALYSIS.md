# Device tree analysis: what iOS 17 actually adds

Goal: find the device-tree properties the iPhone 8's own (iOS 16) tree would need to gain for an
iOS 17 userland - the equivalent of the iPhone 7 port's `dt_add17.py`.

## Methodology (important)
Comparing the iPhone 8 tree to the iPad 7 tree mixes two variables (different device AND different
iOS) and is noisy - it surfaces iPad docks, GPS, cameras, etc. that are not iOS-17-new.
The clean isolation is the **same device across versions**: iPad 7 (j171ap) iOS 16.6.1 vs 17.7.

## Result: only 16 genuinely iOS-17-new properties
```
app-macho-architecture      framebuffer-identifier     partition-style
bcd-usb-version             host-os-information        sched-preemption-disable-mode
chrome-identifier           interrupt-masked           trm-enabled
cl4-entropy                 interrupt-masked-b         trm-profile
device-tree-tag             interrupt-masked-debug-mode
e-apfs                      panic-trace-mode
```
(1085 props at iOS 16 → 1100 at iOS 17 on the same board.)

Most are small scalars/tags: `device-tree-tag`, `partition-style`, `e-apfs`, `app-macho-architecture`,
`host-os-information`, the `interrupt-masked*` trio, `trm-*`, `panic-trace-mode`. This matches what
the iPhone 7 port injects, and confirms device-tree synthesis is **low/medium difficulty**.

## Plan for A11
1. Start from the iPhone 8's own iOS 16.7 device tree (keeps the iPhone 8 hardware identity).
2. Inject the 16 properties above, sourcing values from the iPad 7 iOS 17 tree where device-neutral.
3. Keep iPhone-8-specific nodes (cameras H10, Touch ID, no Pearl/FaceID) untouched.

Values and a copy-vs-regenerate classification: docs/data/dt_iOS17_new_prop_values.md.
**Caution:** 4 of the 16 (`device-tree-tag`, `chrome-identifier`, `interrupt-masked`,
`interrupt-masked-b`) are device/SoC/form-factor-specific and must be regenerated for T8015/iPhone 8,
not copied from the iPad. Static analysis; nothing tested on hardware.
