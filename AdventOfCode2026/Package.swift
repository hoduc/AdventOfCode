// swift-tools-version: 6.4
// The swift-tools-version declares the minimum version of Swift required to build this package.

import PackageDescription

let package = Package(
    name: "AdventOfCode2026",
    products: [
        // Expose your code as a library instead of an executable
        .library(
            name: "AdventOfCode2026",
            targets: ["AdventOfCode2026"]
        )
    ],
    targets: [
        // Targets are the basic building blocks of a package, defining a module or a test suite.
        // Targets can depend on other targets in this package and products from dependencies.
        .target(
            name: "AdventOfCode2026",
            swiftSettings: [
                .enableUpcomingFeature("ApproachableConcurrency"),
            ],
            linkerSettings: [
                .unsafeFlags(["-Xlinker", "/SUBSYSTEM:CONSOLE"], .when(platforms: [.windows]))
            ]
        ),
        .testTarget(
            name: "AdventOfCode2026Tests",
            dependencies: ["AdventOfCode2026"],
            swiftSettings: [
                .enableUpcomingFeature("ApproachableConcurrency"),
            ],
            linkerSettings: [
                .unsafeFlags(["-Xlinker", "/SUBSYSTEM:CONSOLE"], .when(platforms: [.windows]))
            ]
        ),
    ]
)
