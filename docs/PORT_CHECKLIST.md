# Approach B port checklist: T8010 -> T8015 (evidence-based)

Built by parsing the __PRELINK_INFO kext tables of the two real kernelcaches
(A10 iPadOS 17.7 donor, A11 iOS 16.7.16 source). Full lists in docs/data/.
Shared kexts: 194. Donor-only: 34. A11-only: 47. Static analysis; nothing tested.

## The encouraging result
The platform/SoC/GPU drivers that must change are a **finite, enumerable set (~30)**, and a
**T8015 counterpart already exists** in the A11 iOS 16 kernel for nearly every T8010 driver in the
iOS 17 donor. This turns "retarget the SoC" from vague into a concrete swap list.

## The T8010 -> T8015 swap map
| Donor (A10 iOS 17, T8010)            | A11 counterpart (from iOS 16)         | Notes |
|--------------------------------------|---------------------------------------|-------|
| AppleT8010                           | AppleT8015                            | core platform |
| AppleT8010PMGR                       | AppleT8015PMGR                        | power manager |
| AppleT8010PCIe                       | AppleT8015PCIe                        | PCIe |
| AppleT8010SmartIO                    | AppleT8015SmartIO                     | |
| AppleT8010CLPC                       | AppleT8015CLPCv3                      | closed-loop perf ctl (version bump) |
| AppleT8010PMPFirmware                | AppleT8015PMPFirmware                 | |
| AppleS5L8960XDART                    | AppleT8015DART (+ AppleSART)          | DART differs; A11 adds SART |
| AppleT8010PDMAudio                   | AppleMCA2-T8015 / AppleARMIISAudio    | audio path differs |
| AppleHurricaneErrorHandler           | AppleMonsoonErrorHandler              | A10 Hurricane/Zephyr -> A11 Monsoon/Mistral |
| AGXG9P / AGXFirmwareKextG9PRTBuddy   | AGXG10P / AGXFirmwareKextG10PRTBuddy  | GPU: Apple G9P -> G10P |
| AppleH9CameraInterface               | AppleH10CameraInterface               | ISP generation |
| (iPhone X only) Pearl/FaceID         | AppleH10PearlCameraInterface          | iPhone 8 has none; X only |

Shared and reusable as-is (sample): AppleARMPlatform, ApplePMGR, AppleARMPMU,
AppleARMWatchdogTimer, AppleEmbeddedPCIE, AppleM68Buttons, IODARTFamily, IOGPUFamily,
AppleAOPAudio, the SEP stack (moot if SEP-less).

## The hard part, now precisely scoped
Each T8015 driver above exists only **built against Darwin 22 (xnu-8796) KPIs**. To live in the
Darwin 23 (xnu-10063) iOS 17 kernel they must be rebuilt/adapted across one XNU major version
(KPI symbols, struct layouts, IOKit ABI). That is the real work - but it is now a bounded list of
~12 driver families, not an open-ended unknown.

## Next offline steps
1. For each row, diff the driver's imported KPI symbols (Darwin 22 vs 23) to size the ABI delta.
2. Determine per driver: recompilable from headers, binary-patchable, or needs reverse-engineering.
3. Stand up the GPU (AGX G10P) and DART/SART as the two highest-risk items first.
