import Foundation
import Testing

protocol Day<Result> {
    associatedtype Result: Equatable
    var baseDirectory: String { get }

    func solve1(relativePath: String) -> Result
    func solve2(relativePath: String) -> Result
}

extension Day {
    var baseDirectory: String {
        return "Sources/AdventOfCode2026"
    }

    func loadLines(from relativePath: String, using onLine: @escaping (String) -> Void) {
        let fileURL = URL(fileURLWithPath: baseDirectory).appendingPathComponent(relativePath)
        do {
            let data = try Data(contentsOf: fileURL)
            if let contents = String(data: data, encoding: .utf8) {
                contents.enumerateLines { line, _ in
                    onLine(line)
                }
            } else {
                print("Failed to decode file contents as UTF-8 for: \(fileURL.path)")
            }
        } catch {
            print("Failed to read file at \(fileURL.path): \(error)")
        }
    }

    func assert(expected: Result, relativePath: String, solveFn: @escaping(String) -> Result, sourceLocation: SourceLocation = #_sourceLocation) {
        let actual = solveFn(relativePath)
        #expect(actual == expected, sourceLocation: sourceLocation)
    }

    func assert1(expected: Result, relativePath: String, sourceLocation: SourceLocation = #_sourceLocation) {
        assert(expected: expected, relativePath: relativePath, solveFn: solve1)
    }

    func assert2(expected: Result, relativePath: String, sourceLocation: SourceLocation = #_sourceLocation) {
        assert(expected: expected, relativePath: relativePath, solveFn: solve2)
    }

    
}