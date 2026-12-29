# a11boot — macOS tethered-boot harness (A11)

**This does NOT boot iOS 17 on an iPhone 8/8 Plus/X, and it will not pretend to.**

A tethered boot sends the device a kernelcache + device tree + sepOS built for its chip (T8015)
at iOS 17. Those images do not exist (see `../../docs/KERNEL_PROBLEM.md`). This harness implements
the surrounding plumbing — checkm8 pwn (stage 1), pongoOS upload (stage 2) — and then **hard-stops
at stage 3** unless verified T8015 iOS 17 images are present, which today they cannot be.

Why ship a harness that stops? So that if/when the kernel problem is solved, the boot pipeline is
already written and reviewed, instead of being improvised against a real phone under pressure.

## Build (on macOS)
```
swift build        # author has NOT compiled this yet; expect to fix warnings
```

## Requires (installed separately, GPL/open)
- `gaster` or `openra1n` (checkm8)
- pongoOS payload + KPF under the images dir

## Safety
Stage 3 refuses to send anything to the device without real, SoC-verified images. Do not remove
that guard to "see what happens" — wrong-SoC Image4 over checkm8 can wedge a device.
