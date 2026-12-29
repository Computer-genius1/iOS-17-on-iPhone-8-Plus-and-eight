# First on-device experiment (for when a sacrificial A11 device is available)

Purpose: answer the one gate (risk #1) — can an iOS 17 (Darwin 23) kernel be checkm8/pongoOS
booted on A11 — with the least risk and the most diagnostic signal. Do this ONLY on a device you
are willing to lose. Everything is tethered; nothing is written to NAND until step 4.

## Ordered steps (safest, most informative first)
1. **Known-good baseline.** checkm8 → pongoOS → boot the device's *own* iOS 16.7 kernel on A11.
   Confirms the local tooling/cable/DFU works. (No new risk; this is established art.)
2. **Unmodified iOS 17 kernel probe (RAM only).** Feed the *stock* A10 iPad 7 iOS 17 kernelcache
   to KPF/pongoOS and attempt a RAM boot. Expectation: it fails (wrong SoC), but WHERE it fails is
   the data — capture serial/UART (or usb) output. Distinguishes "KPF can't parse the iOS 17
   kernel" (risk #1 real) from "kernel parses, panics on T8010 drivers" (expected, Approach B
   territory).
3. **Retargeted kernel, RAM only.** Boot the Approach-B candidate (A10 iOS 17 kernel with T8015
   platform drivers swapped per docs/PORT_CHECKLIST.md) + synthesized device tree
   (docs/DEVICETREE_ANALYSIS.md). RAM boot, no NAND write. Iterate on panics.
4. **Only after a RAM boot reaches userland:** attempt an install to a spare APFS volume, SEP-less.

## What to record each attempt
- Full pongoOS/KPF console + any kernel panic string (especially which driver/subsystem).
- Whether exclaves/image4-monitor paths are hit (relevant to the risk #1 residual unknown).

## Why RAM-first
A tethered RAM boot leaves NAND untouched, so a failed attempt is a reboot away from stock. NAND
writes come only once the kernel is known to reach userland.
