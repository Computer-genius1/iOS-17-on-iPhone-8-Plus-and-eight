# A11 (iPhone 8 / 8 Plus / X) -> iOS 17: engineering requirements & feasibility

Grounded in the real internals of the iPhone 7 iOS 18 port (amy-and-nicole/iphone-7-7p-ios-18).
Written to be the honest starting map for a from-scratch attempt. Nothing here has been built or tested.

## The crux, stated plainly
The iPhone 7 port is feasible for ONE reason: the iPhone 7 and the iPad 7 are the **same SoC** -
both are **T8010 (A10 Fusion)**. So Apple already shipped an iOS 17/18 **kernelcache for T8010**
(in the iPad 7), and the port just swaps iPhone-specific kexts into it.

The iPhone 8 / 8 Plus / X are **T8015 (A11)**. **No Apple device on T8015 ever received iOS 17.**
There is therefore no iOS 17 kernelcache, no iOS 17 sepOS, and no iOS 17 device tree for T8015
anywhere in existence. That is the whole problem, and it is not a sourcing problem - it is a
"the artifact was never created by anyone" problem.

## Component-by-component: what the 7 port does -> what A11 needs

### 1. Kernelcache  -- THE WALL
- 7 port: takes the iPad 7's T8010 iOS 18 kernelcache and moves iPhone 7 drivers in (kc_tool).
  Works because donor and target are the SAME SoC.
- A11: no T8015 iOS 17 kernelcache exists. You cannot "move iPhone 8 kexts into an iPad 7 cache" -
  the iPad 7 cache is compiled for A10, a different SoC generation (different memory map, KTRR/KPP,
  AMCC, CoreCrypto, SoC drivers).
- Candidate paths, both unprecedented and of unknown feasibility:
  (a) Forward-port T8015's last official kernel (iOS 16.7.x) to satisfy the iOS 17 userland's KPIs.
      = bridging the iOS16<->iOS17 kernel/userland ABI boundary by hand. Very large, uncertain.
  (b) Retarget an iOS 17 kernel from another SoC to T8015. Cross-SoC kernel bring-up. Very large.
- This is the single piece that makes the project "something no one has done." It may not be
  achievable at all, and it cannot be verified without the device.

### 2. SEP (Touch ID / passcode / Apple Pay)
- 7 port: patches the iPad Pro 2 (T8011) 17.7 sepOS one byte (chip-id 0x8011->0x8010), re-wraps it
  in the iPad 7 (T8010) sepOS im4p with a known key. Works because a same-version A10-FAMILY sepOS
  exists to patch.
- A11: no iOS 17 sepOS exists for any A11 chip, and A11's SEP is hardened. Realistic target:
  **SEP-less**, exactly like the A9 iPhone 6s port (which ships with Touch ID/passcode NOT working).
- Verdict: feasible only by dropping Secure Enclave features. Acceptable if the goal is "boots to
  home screen," not a daily driver with Apple Pay.

### 3. Device tree
- 7 port: iPhone's own 15.8.8 tree + iOS17/18-new properties copied from the iPad 7 17/18 tree.
- A11: synthesize from the iPhone 8's own iOS 16.7.x device tree + the iOS17-new properties
  (reverse-engineered, since no A11 iOS17 tree exists). Medium difficulty, plausible.

### 4. Userland  -- THE ENCOURAGING PART
- iPadOS 17 officially supports the iPad 6/7 (A10), so its userland contains **arm64** slices.
- A11 is arm64 (not arm64e). So an **iPadOS 17 userland donor exists and is ABI-compatible** with
  A11, the same way the 7 port uses iPadOS 18 userland. This piece is NOT the blocker.

### 5. Boot chain  -- FEASIBLE
- checkm8 works on A11 (bootrom, unpatchable). pongoOS / checkra1n-KPF / palera1n support A11.
  iBoot patching (iBootpatch2-style) needs A11 targeting but is within known art.
- Tethered boot (needs a computer every power-on) is the expected, accepted model.

## Honest feasibility summary
| Piece          | A11 status                                  | Difficulty |
|----------------|---------------------------------------------|-----------|
| Boot chain     | checkm8/pongo/palera1n already cover A11     | Doable    |
| Userland       | iPadOS 17 arm64 donor EXISTS                 | Doable    |
| Device tree    | synthesize from iOS16 tree + RE'd 17 props   | Medium    |
| SEP            | none exists -> go SEP-less (no Touch ID/PIN) | Medium    |
| **Kernelcache**| **no T8015 iOS17 kernel exists anywhere**    | **Unknown / may be infeasible** |

## Bottom line
Four of the five pieces are doable or medium. The port lives or dies on ONE thing: producing a
T8015 iOS 17 kernelcache that Apple never made, by hand. That is genuinely unprecedented, could
take many months, and may turn out to be impossible with public tooling. I can't fake a result
there, and I can't test any of it without the physical device. But THIS is the real first step,
and the honest work I can do: build the four feasible pieces and document the kernel problem
precisely enough that the hard part can actually be attacked.
