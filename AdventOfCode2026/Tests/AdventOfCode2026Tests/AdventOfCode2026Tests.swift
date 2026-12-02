import Testing
@testable import AdventOfCode2026

@Test(arguments: zip(
    ["day1/day1_sample.txt", "day1/day1.txt"],
    [186276, 129518750]
))
func day1_sample(relativePath: String, expected: Int) async throws {
    // print("hello_test!!!")
    Day1().assert(expected: expected, relativePath: relativePath)
}


