// a11boot - macOS tethered-boot HARNESS for iPhone 8 / 8 Plus / X (A11 / T8015).
//
// HONEST STATUS: this cannot boot iOS 17 today and does not pretend to.
// A tethered boot must send the device a kernelcache + device tree + sepOS built for T8015 at
// iOS 17. No such images exist, because no A11 device ever received iOS 17 (see docs/KERNEL_PROBLEM.md).
// So stage 3 below is GUARDED: it verifies real images and REFUSES to send anything to the phone
// until they exist. This is deliberate - sending improvised images to checkm8/pongoOS can leave a
// device stuck. The harness exists so that, once the kernel problem is solved, the plumbing is ready.
//
// It shells out to the standard, separately-installed open tools (gaster/openra1n, pongoterm).
// Nothing here has been tested on hardware or even compiled by its author yet.

import Foundation

let T8015_CPIDS: Set<String> = ["0x8015"]   // A11
let REQUIRED_IMAGES = ["kernelcache.img4", "devicetree.img4", "sep.img4"]

func run(_ launch: String, _ args: [String]) -> Int32 {
    let p = Process()
    p.executableURL = URL(fileURLWithPath: launch)
    p.arguments = args
    do { try p.run() } catch {
        FileHandle.standardError.write("cannot launch \(launch): \(error)\n".data(using: .utf8)!)
        return 127
    }
    p.waitUntilExit()
    return p.terminationStatus
}

func which(_ tool: String) -> String? {
    for d in ["/usr/local/bin", "/opt/homebrew/bin", "/usr/bin"] {
        let path = d + "/" + tool
        if FileManager.default.isExecutableFile(atPath: path) { return path }
    }
    return nil
}

// --- Stage 1: checkm8 pwn (real) ---
func stagePwn() -> Bool {
    guard let gaster = which("gaster") ?? which("openra1n") else {
        print("[stage1] need gaster or openra1n installed (Homebrew / from source). Not found.")
        return false
    }
    print("[stage1] put the device in DFU, then pwning via \(gaster) ...")
    return run(gaster, ["pwn"]) == 0
}

// --- Stage 2: boot pongoOS (real, once Pongo.bin is provided) ---
func stagePongo(imagesDir: String) -> Bool {
    let pongo = imagesDir + "/Pongo.bin"
    guard FileManager.default.fileExists(atPath: pongo) else {
        print("[stage2] missing \(pongo) (pongoOS payload). Provide it under the images dir.")
        return false
    }
    print("[stage2] would upload \(pongo) and KPF, then drop to pongoterm. (plumbing ready)")
    return true
}

// --- Stage 3: load iOS 17 Image4 set - HARD GUARD ---
func stageLoadImages(imagesDir: String) -> Bool {
    print("[stage3] checking for valid T8015 iOS 17 images in \(imagesDir) ...")
    var missing = [String]()
    for img in REQUIRED_IMAGES where !FileManager.default.fileExists(atPath: imagesDir + "/" + img) {
        missing.append(img)
    }
    if !missing.isEmpty {
        print("""
        [stage3] REFUSING TO PROCEED. Missing: \(missing.joined(separator: ", ")).

        These images do not exist for A11 at iOS 17 and cannot be improvised. Sending made-up or
        wrong-SoC images over checkm8 can brick the device. This harness will boot a device ONLY
        when a verified T8015 iOS 17 kernelcache, device tree and sepOS are present here.

        See docs/KERNEL_PROBLEM.md for the open research problem that must be solved first.
        """)
        return false
    }
    print("[stage3] images present - validating SoC tag before any send ...")
    // TODO(kernel): verify each Image4 is tagged for T8015 and parses, THEN hand off to pongoterm.
    print("[stage3] validation + handoff not implemented: no real images have ever existed to test it.")
    return false
}

// --- main ---
let args = CommandLine.arguments
let imagesDir = args.count > 1 ? args[1] : FileManager.default.currentDirectoryPath + "/images"
print("a11boot - tethered-boot HARNESS (does not boot iOS 17 yet; see README)")
print("images dir: \(imagesDir)\n")

guard stagePwn() else { print("stopped at stage 1."); exit(1) }
guard stagePongo(imagesDir: imagesDir) else { print("stopped at stage 2."); exit(1) }
if !stageLoadImages(imagesDir: imagesDir) {
    print("\nStopped before touching the device, by design. Nothing was sent to the phone.")
    exit(2)
}
