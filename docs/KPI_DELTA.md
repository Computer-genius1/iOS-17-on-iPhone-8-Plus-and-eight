# Kernel KPI delta: Darwin 22 (iOS 16, A11) vs Darwin 23 (iOS 17, A10)

Extracted the LC_SYMTAB of both real kernelcaches and diffed. This sizes the kernel-exported
symbol surface a ported driver binds against. Static analysis; nothing tested.

## Result (surprisingly small)
| | count |
|---|---|
| Symbols in A11 iOS 16 kernel | 5873 |
| Symbols in A10 iOS 17 kernel | 6056 |
| **Shared** | **5851** |
| Only in iOS 17 (added/changed) | 205 |
| Only in iOS 16 (removed) | 22 |

Only ~205 exported symbols appear in the iOS 17 kernel that are absent from iOS 16, and only 22
went away. The vast majority of the KPI surface (5851) is identical by name. For Approach B
(retargeting the version-matched iOS 17 kernel to T8015), a driver that bound to iOS 16 KPIs will
find almost all of them still present.

## What the 205 new symbols are about (notable clusters)
- **Exclaves / SPTM-era isolation**: e.g. `_ml_paddr_is_exclaves_owned`, `_kernel_image4_monitor_trap`.
  New in iOS 17; relevant to boot/trust, less so to leaf device drivers.
- **Skywalk networking**: `_kern_channel_*`, `_kern_nexus_get_flowswitch_instance`,
  `_kern_packet_check_for_expiry_and_notify` - userland-networking plumbing.
- **ML/CPU topology helpers**: `_ml_get_cpu_number_local`, `_ml_get_cluster_number_local`.
- **ECC**: `_kern_ecc_poll_register`.

Full lists: docs/data/sym_only_iOS17.txt, docs/data/sym_only_iOS16.txt.

## Honest caveat
Symbol *names* matching is necessary but not sufficient: a KPI can keep its name while a struct it
touches changes layout between 22 and 23, which the symbol table does not reveal. So this bounds
the surface optimistically. The 22 removed symbols and any layout-shifted structs are where a
ported driver will actually break, and must be checked per driver.

## Takeaway for feasibility
The kernel/userland ABI jump from Darwin 22 to 23 looks **modest at the exported-symbol level**,
which supports Approach B over Approach A: keep the iOS 17 (Darwin 23) kernel, swap the SoC
drivers, rather than drag an iOS 16 kernel across the version gap.
