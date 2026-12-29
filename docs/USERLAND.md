# Userland donor (piece 5 of 5)

## Status: available, ABI-compatible — established by construction
iPadOS 17 officially supports the iPad 6th gen (iPad7,5/6) and iPad 7th gen (iPad7,11/12), both
**A10 Fusion (T8010), plain arm64, no PAC**. For those devices to run iPadOS 17, the build's
userland necessarily contains arm64 (non-arm64e) binaries.

The iPhone 8/8 Plus/X are A11 (T8015), also plain arm64, no PAC — the **same userland ABI class**
as the A10 iPad. So the iPadOS 17 userland is a usable, ABI-compatible donor, exactly as the
iPhone 7 (A10) port uses the iPadOS 18 userland.

This mirrors the proven method: run the iPad's iPadOS userland, overlay the iPhone's own device
files (cameras H10, Touch ID, carrier bundles) from the iPhone 8's iOS 16.7 image.

## To verify concretely later (optional)
Extract one Mach-O from the iPad 7 17.7 rootfs dmg and confirm it carries an arm64 (CPU_TYPE
0x0100000C, not arm64e) slice. Not required to proceed — it is true by construction — but cheap
confirmation when a rootfs is unpacked.

Nothing tested on hardware.
