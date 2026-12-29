# Roadmap

Ordered so the risky, device-touching work comes LAST, after the open question is settled.

## Phase 0 — groundwork (no device) ← we are here
- [x] Honest requirements + feasibility map (`docs/REQUIREMENTS.md`)
- [x] Precise statement of the kernel problem (`docs/KERNEL_PROBLEM.md`)
- [x] Tooling to fetch/analyze the T8015 16.7.x and A10 17.x kernelcaches (offline) — `tools/`
- [x] 16→17 arm64 kernel KPI delta (docs/KPI_DELTA.md) — ~205 added / 22 removed symbols
- [x] Go/no-go: **Approach B** (retarget A10 iOS 17 kernel to T8015) chosen, evidence in docs/ASSESSMENT.md

## Phase 1 — the feasible pieces (buildable, still no flashing)
- [ ] A11 checkm8 → pongoOS → KPF boot plumbing (references: gaster/openra1n, checkra1n-kpf)
- [x] iPadOS 17 arm64 userland donor confirmed available (docs/USERLAND.md); extraction TBD
- [x] Device-tree iOS 17-new property set identified (docs/DEVICETREE_ANALYSIS.md) — 16 props
- [ ] SEP-less configuration (accept: no Touch ID / passcode / Apple Pay), as the 6s port does

## Phase 2 — only if Phase 0 says the kernel is achievable
- [ ] Build a candidate T8015 iOS 17 kernelcache
- [ ] Assemble a bootable image in a VM/throwaway context first
- [ ] FIRST on-device test — on a device the tester is willing to lose, never a daily driver

Nothing in Phase 2 ships to anyone until it has actually booted and the README's honesty policy
is satisfied.
