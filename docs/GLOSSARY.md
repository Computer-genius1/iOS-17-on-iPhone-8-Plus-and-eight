# Plain-language guide

What this project is, in normal words, and what the jargon means.

## The goal
Run **iOS 17** on the **iPhone 8 / 8 Plus / X**. Apple only ever gave these phones up to iOS 16.
So this is unofficial, experimental, and — if it ever works — "tethered" (needs a computer to
start each time).

## Why it's hard, in one line
To run an iOS version, a phone needs a matching **kernel** (the core of the system) built for its
exact **chip**. Apple never built an iOS 17 kernel for the iPhone 8's chip, and that kernel is the
piece nobody has.

## The key terms
- **A11 / T8015** — the chip inside the iPhone 8/8 Plus/X. (A10/T8010 is the iPhone 7 and iPad 7.)
- **Kernel / kernelcache** — the heart of iOS. Must match the chip. The missing piece here.
- **Donor** — borrowing Apple's files from a device that *did* get iOS 17. The iPad 7 (A10) is the
  donor; the catch is it's a *different chip* from the iPhone 8.
- **Driver (kext)** — code for one piece of hardware (camera, GPU, power). We'd swap the iPad's
  chip drivers for the iPhone 8's.
- **Device tree** — a description of the phone's hardware the system reads at boot. We found the
  16 small things iOS 17 adds to it.
- **checkm8** — an unfixable flaw in these chips that lets us run unofficial code. This is what
  makes any of this possible on the iPhone 8.
- **pongoOS / KPF** — tools that use checkm8 to load and patch a kernel.
- **SEP** — the separate security chip (Touch ID, passcode, Apple Pay). We'd likely have to run
  *without* it, so those features wouldn't work.
- **Tethered** — the phone can't start on its own; it needs the computer each boot.

## Where things stand
Most of the puzzle is now mapped and looks doable. The one unsolved piece is building the iPhone
8's iOS 17 kernel — real, months-long reverse-engineering that also needs a spare phone to test on
(and that phone could be ruined). Nothing here has been tried on a real phone yet.

## What you can safely do right now
Nothing that risks a phone. The current work is all on a computer: studying Apple's files and
planning. The phone only matters once there's a candidate kernel to test — see FIRST_EXPERIMENT.md.
