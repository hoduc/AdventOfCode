/*
--- Day 1: Dusty Shed ---

"So, you know how we've been having such bad weather?" The Elf's hat is almost blown off her head as she leads you further into the outskirts of the North Pole complex. "The planes haven't been able to fly for a while, which means we're getting quite low on supplies. If we don't get new parts soon, we won't have time to make all the presents for Christmas!"

She leads you around a corner and toward a building you've never been inside. "Of course, we haven't always used planes." You almost trip over a long piece of metal as she slowly pushes open a rusty door on the side of the building. It takes your vision a few moments to adjust to the darkness; at first, all you can make out is dust and cobwebs.

"That brings us to our backup plan." You finally manage to resolve the large machine in the middle of the room: it's a giant Christmas train! Elves are hurriedly cleaning, organizing, loading, and otherwise preparing the train for immediate departure.

The Elf carefully leads you through the chaos. "There's an old rail network that reaches enough of the important facilities near here to get us what we need, if you're quick." Clearly, the Elves have already decided that you will be going on this mission.

To save Christmas, the Elves need you to return with the supplies they need by December 12th.

Collect stars by solving puzzles. Two puzzles will be made available on each day; the second puzzle is unlocked when you complete the first. Each puzzle grants one star. Good luck!

There are only six more types of things that the Elves need to find and load on the train before it can depart. All of the crates, tanks, boxes, and bins are labeled with the ID number of the type of thing they contain; the Elves have even found a list of each container's ID number (your puzzle input) for you to reference.

Unfortunately, although there was clearly a careful inventory management system at work here once, those records seem to have been lost, and so nobody remembers what each ID actually means.

You approach a group of Elves searching for the contraptions, gizmos, and apparatuses. They have had no luck searching through the hundreds of crates, but one of the Elves seems to recall that they used to have a lot of apparatuses and gizmos and contraptions.

Maybe there's a faster way to find what they're looking for: identify the three most common IDs in the list. For example:

57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76

In this list, the three most common IDs are 76, 57, and 43. Surely, these are the IDs for the gizmos, contraptions, and apparatuses! (Multiplying these IDs together gives 186276.)

Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
*/

import Foundation

struct Day1: Day {
    static func readFile(fileName: String) {
        
    }

    
    func execute() {
        var containers = [Int: Int]()
        let fileURL = URL(fileURLWithPath: "Sources/AdventOfCode2026/day1/day1.txt")

        do {
            // 1. Read the file bytes safely into a Data container
            let data = try Data(contentsOf: fileURL)
            
            // 2. Decode the Data into a native Swift String safely
            if let contents = String(data: data, encoding: .utf8) {
                
                // 3. Process the content line by line
                contents.enumerateLines { line, stop in
                    // TODO: online because we want to initialize a structure that can store them
                    
                    if !line.isEmpty, let number = Int(line){                        
                        containers[number, default: 1] += 1
                    }

                }
            } else {
                print("Failed to decode file contents as UTF-8.")
            }

            print(containers.sorted {$0.value > $1.value}.map{$0.key}.prefix(3).reduce(1, *))
            
        } catch {
            print("Failed to read file: \(error)")
        }
    }
}