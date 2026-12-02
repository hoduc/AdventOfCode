# Advent of Code 2026 (Swift)

A protocol-oriented, type-safe Advent of Code solution suite written in Swift and configured for test-driven development (TDD) on Windows, macOS, and Linux.

## Project Architecture

* **Library Target (`Sources/AdventOfCode2026/`):** Contains the shared `DaySolver` protocol, file-loading extensions, and per-day modular solvers.
* **Test Target (`Tests/AdventOfCode2026Tests/`):** Built using Swift’s native `import Testing` framework, leveraging parameterized tests and clean assertions.

## Directory Structure

```text
AdventOfCode2026/
├── Package.swift
├── Sources/
│   └── AdventOfCode2026/
│       ├── DaySolver.swift
│       └── Day1/
│           ├── Day1.swift
│           ├── day1_sample.txt
│           └── day1.txt
└── Tests/
    └── AdventOfCode2026Tests/
        └── Day1Tests.swift

## Running Tests

### All Tests

```bash
swift test
```

### By Day

```bash
swift test --filter Day1
```