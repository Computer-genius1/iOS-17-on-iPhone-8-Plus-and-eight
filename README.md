# iOS 17 on iPhone 8 / 8 Plus (A11) — research project

**Status: research / early scaffolding. This does NOT install iOS 17 on anything yet.**
There is currently no working path, and the hardest piece may not be achievable with public
tooling at all (see below). Do **not** expect a flasher here, and do **not** run anything in
this repo against your only phone.

## What this is
An honest, open attempt at something nobody has done: running **iOS 17** on the
**iPhone 8, 8 Plus and X** (Apple **A11 / T8015**). Apple's support for these devices ends at
iOS 16.

## Why it's hard (the one-paragraph version)
The existing iPhone 7 iOS 18 port works because the iPhone 7 and the iPad 7 are the **same SoC**
(A10 / T8010), so Apple already shipped an iOS 17/18 kernel for that exact chip and the port
borrows it. The iPhone 8/8 Plus/X are **T8015 (A11)**, and **no Apple device on A11 ever received
iOS 17** — so the iOS 17 kernel, sepOS and device tree for this chip were never created by anyone.
Four of the five pieces needed are feasible; the **kernelcache** is an open research problem.

## Feasibility at a glance
| Piece | A11 status | Difficulty |
|---|---|---|
| Boot chain (checkm8 / pongoOS / palera1n) | already covers A11 | Doable |
| Userland (iPadOS 17 ships arm64, which A11 runs) | donor exists | Doable |
| Device tree | synthesize from iOS 16 tree + reverse-engineered 17 props | Medium |
| SEP (Touch ID / passcode) | no donor → run SEP-less, like the 6s port | Medium |
| **Kernelcache** | **no T8015 iOS 17 kernel exists — must be built by hand** | **Unknown / maybe infeasible** |

See [`docs/REQUIREMENTS.md`](docs/REQUIREMENTS.md) and [`docs/KERNEL_PROBLEM.md`](docs/KERNEL_PROBLEM.md).

**Update (analysis done):** the real kernels have now been pulled and compared — see
[`docs/ASSESSMENT.md`](docs/ASSESSMENT.md), [`docs/KERNEL_ANALYSIS.md`](docs/KERNEL_ANALYSIS.md),
[`docs/KPI_DELTA.md`](docs/KPI_DELTA.md), [`docs/PORT_CHECKLIST.md`](docs/PORT_CHECKLIST.md),
[`docs/DEVICETREE_ANALYSIS.md`](docs/DEVICETREE_ANALYSIS.md). Short version: not disproven, more
tractable than it looked via retargeting the A10 iOS 17 kernel to T8015; the open gate is whether
an iOS 17 kernel can be checkm8/pongoOS-booted on A11 at all. Still nothing tested on hardware.

## Honesty policy
This project will always state plainly what has been **tested on real hardware** versus only
reasoned about on paper. As of now: **nothing has been tested on hardware.** Every claim here is
static analysis. Contributions that overstate results will be rejected.

## Prior art this builds on (all GPL)
- amy-and-nicole/iphone-7-7p-ios-18 — the A10 donor-port method this analysis is based on
- palera1n / checkra1n teams — checkm8, pongoOS, KPF
- turdus merula (sep.lol) — SEP handling on A9/A10
- LukeZGD/Legacy-iOS-Kit, asdfugil, verygenericname, and others credited upstream

## License
GPL-2.0-or-later, to match the upstream legacy-iOS projects this derives from.


## Documents (analysis so far — all offline, nothing hardware-tested)
- [`docs/ASSESSMENT.md`](docs/ASSESSMENT.md) — integrated verdict + ranked risks (start here)
- [`docs/REQUIREMENTS.md`](docs/REQUIREMENTS.md) — the 5 pieces vs the iPhone 7 (A10) method
- [`docs/KERNEL_PROBLEM.md`](docs/KERNEL_PROBLEM.md) — why A11 has no donor; Approach A vs B
- [`docs/KERNEL_ANALYSIS.md`](docs/KERNEL_ANALYSIS.md) — real kernel versions/arch/SoC
- [`docs/KPI_DELTA.md`](docs/KPI_DELTA.md) — Darwin 22→23 symbol diff (~205 added)
- [`docs/PORT_CHECKLIST.md`](docs/PORT_CHECKLIST.md) — the T8010→T8015 driver swap list
- [`docs/DEVICETREE_ANALYSIS.md`](docs/DEVICETREE_ANALYSIS.md) — the 16 iOS-17-new DT properties
- [`docs/BOOT_TRUST_ANALYSIS.md`](docs/BOOT_TRUST_ANALYSIS.md) — risk #1 (CTRR/PPL/exclaves)
- [`docs/USERLAND.md`](docs/USERLAND.md) — the arm64 userland donor
- [`docs/FIRST_EXPERIMENT.md`](docs/FIRST_EXPERIMENT.md) — the RAM-first on-device test plan
- [`docs/ROADMAP.md`](docs/ROADMAP.md) — phased plan, device work ordered last
- [`tools/`](tools) — reproduce the analysis; [`macos/a11boot/`](macos/a11boot) — boot harness (guarded)
