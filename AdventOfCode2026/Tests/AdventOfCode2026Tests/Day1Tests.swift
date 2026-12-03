import Testing
@testable import AdventOfCode2026

@Test(arguments: zip(
    ["day1/day1_sample.txt", "day1/day1.txt"],
    [186276, 129518750]
))
func day1_part1(relativePath: String, expected: Int) async throws {
    Day1().assert1(expected: expected, relativePath: relativePath)
}


@Test(arguments: zip(
    ["day1/day1_sample.txt", "day1/day1.txt"],
    [193050, 123]
))
func day1_part2(relativePath: String, expected: Int) async throws {
    Day1().assert2(expected: expected, relativePath: relativePath)
}

