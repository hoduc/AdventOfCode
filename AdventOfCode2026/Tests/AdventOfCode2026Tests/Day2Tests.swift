import Testing
@testable import AdventOfCode2026



@Test(arguments: zip(
    ["day2/day2_sample.txt", "day2/day2_sample2.txt", "day2/day2_sample3.txt", "day2/day2_sample4.txt", "day2/day2.txt"],
    [16, 11, 30, 35, 3645]
))
func day2_part1(relativePath: String, expected: Int) async throws {
    Day2().assert1(expected: expected, relativePath: relativePath)
}


@Test(arguments: zip(
    ["day2/day2_part2_sample.txt", "day2/day2_part2_sample2.txt", "day2/day2_part2_sample3.txt", "day2/day2_part2_sample4.txt", "day2/day2.txt"],
    [32, 33, 55, 103, 5887]
))
func day2_part2(relativePath: String, expected: Int) async throws {
    Day2().assert2(expected: expected, relativePath: relativePath)
}

