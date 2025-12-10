# https://adventofcode.com/2025/day/5
"""
--- Day 5: Cafeteria ---

As the forklifts break through the wall, the Elves are delighted to discover that there was a cafeteria on the other side after all.

You can hear a commotion coming from the kitchen. "At this rate, we won't have any time left to put the wreaths up in the dining hall!" Resolute in your quest, you investigate.

"If only we hadn't switched to the new inventory management system right before Christmas!" another Elf exclaims. You ask what's going on.

The Elves in the kitchen explain the situation: because of their complicated new inventory management system, they can't figure out which of their ingredients are fresh and which are spoiled. When you ask how it works, they give you a copy of their database (your puzzle input).

The database operates on ingredient IDs. It consists of a list of fresh ingredient ID ranges, a blank line, and a list of available ingredient IDs. For example:

3-5
10-14
16-20
12-18

1
5
8
11
17
32

The fresh ID ranges are inclusive: the range 3-5 means that ingredient IDs 3, 4, and 5 are all fresh. The ranges can also overlap; an ingredient ID is fresh if it is in any range.

The Elves are trying to determine which of the available ingredient IDs are fresh. In this example, this is done as follows:

    Ingredient ID 1 is spoiled because it does not fall into any range.
    Ingredient ID 5 is fresh because it falls into range 3-5.
    Ingredient ID 8 is spoiled.
    Ingredient ID 11 is fresh because it falls into range 10-14.
    Ingredient ID 17 is fresh because it falls into range 16-20 as well as range 12-18.
    Ingredient ID 32 is spoiled.

So, in this example, 3 of the available ingredient IDs are fresh.

Process the database file from the new inventory management system. How many of the available ingredient IDs are fresh?

--- Part Two ---

The Elves start bringing their spoiled inventory to the trash chute at the back of the kitchen.

So that they can stop bugging you when they get new inventory, the Elves would like to know all of the IDs that the fresh ingredient ID ranges consider to be fresh. An ingredient ID is still considered fresh if it is in any range.

Now, the second section of the database (the available ingredient IDs) is irrelevant. Here are the fresh ingredient ID ranges from the above example:

3-5
10-14
16-20
12-18

The ingredient IDs that these ranges consider to be fresh are 3, 4, 5, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, and 20. So, in this example, the fresh ingredient ID ranges consider a total of 14 ingredient IDs to be fresh.

Process the database file again. How many ingredient IDs are considered to be fresh according to the fresh ingredient ID ranges?



"""

def part1_fn(ids, ranges):
    fresh = 0
    for id in ids:
        for (f, t) in ranges:
            if id >= f and id <= t:
                fresh += 1
                break
    return fresh

def part2_fn(ids, ranges):
    # print([t - f + 1 for (f,t) in ranges])
    return sum([t - f + 1 for (f,t) in ranges])

def part(file_name, part_fn):
    ranges = []
    ids = []
    rr_mode = True
    with open(file_name, 'r') as f:
        for line in f:
            line = line.strip()
            if not line: # reading ids
                rr_mode = False
                continue
            if rr_mode:
                ls = [int(e) for e in line.split("-")]
                ranges.append((ls[0], ls[1]))
            else:
                ids.append(int(line))
    # print(ranges)
    # print(ids)

    # sort the ranges
    # and the merge them so that we do not duplicate count
    # (10,14) (16,20) (12,18)
    # (10,14) (12,18) (16,20)
    # => (10, 18) (16, 20)
    # => (10,20) => 20 - 10 + 1 : 11
    # (3,5) => 5 - 3 + 1 : 3 
    # => 11 + 3 = 14
    
    # print(f"before-sort:{ranges}")
    # print("====")
    ranges.sort()
    # print(f"sort:{ranges}")
    # print("===")
    i, j = 0, 1
    while i < len(ranges) and j < len(ranges):
        # no overlap
        if ranges[j][0] > ranges[i][1]:
            ranges = ranges[:i+1] + ranges[j:]
            i += 1
            j = i + 1
        else:
            # some overlap
            ranges[i] = (ranges[i][0], max(ranges[i][1], ranges[j][1]))
            j += 1
        # print(ranges)
    if j:
        ranges = ranges[:i+1] + ranges[j:]
    # print(f"merge:{ranges}")

    return part_fn(ids, ranges)

def test_part(file_name, part_fn, expected):
    actual = part(file_name, part_fn)
    assert expected == actual, "Expected {} But Got {}".format(expected, actual)


test_part("day5_sample.txt", part1_fn, 3)
test_part("day5.txt", part1_fn, 896)

test_part("day5_sample.txt", part2_fn, 14)
test_part("day5.txt", part2_fn, 346240317247002)