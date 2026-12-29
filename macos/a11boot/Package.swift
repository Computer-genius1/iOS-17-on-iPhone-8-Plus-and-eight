// swift-tools-version:5.7
// UNTESTED SCAFFOLD. Builds with `swift build` on macOS; not yet compiled or run by its author.
import PackageDescription

let package = Package(
    name: "a11boot",
    platforms: [.macOS(.v12)],
    targets: [
        .executableTarget(name: "a11boot", path: "Sources/a11boot")
    ]
)
