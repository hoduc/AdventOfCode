# https://adventofcode.com/2025/day/2
"""
--- Day 2: Gift Shop ---

You get inside and take the elevator to its only other stop: the gift shop. "Thank you for visiting the North Pole!" gleefully exclaims a nearby sign. You aren't sure who is even allowed to visit the North Pole, but you know you can access the lobby through here, and from there you can access the rest of the North Pole base.

As you make your way through the surprisingly extensive selection, one of the clerks recognizes you and asks for your help.

As it turns out, one of the younger Elves was playing on a gift shop computer and managed to add a whole bunch of invalid product IDs to their gift shop database! Surely, it would be no trouble for you to identify the invalid product IDs for them, right?

They've even checked most of the product ID ranges already; they only have a few product ID ranges (your puzzle input) that you'll need to check. For example:

11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124

(The ID ranges are wrapped here for legibility; in your input, they appear on a single long line.)

The ranges are separated by commas (,); each range gives its first ID and last ID separated by a dash (-).

Since the young Elf was just doing silly patterns, you can find the invalid IDs by looking for any ID which is made only of some sequence of digits repeated twice. So, 55 (5 twice), 6464 (64 twice), and 123123 (123 twice) would all be invalid IDs.

None of the numbers have leading zeroes; 0101 isn't an ID at all. (101 is a valid ID that you would ignore.)

Your job is to find all of the invalid IDs that appear in the given ranges. In the above example:

    11-22 has two invalid IDs, 11 and 22.
    95-115 has one invalid ID, 99.
    998-1012 has one invalid ID, 1010.
    1188511880-1188511890 has one invalid ID, 1188511885.
    222220-222224 has one invalid ID, 222222.
    1698522-1698528 contains no invalid IDs.
    446443-446449 has one invalid ID, 446446.
    38593856-38593862 has one invalid ID, 38593859.
    The rest of the ranges contain no invalid IDs.

Adding up all the invalid IDs in this example produces 1227775554.

What do you get if you add up all of the invalid IDs?

--- Part Two ---

The clerk quickly discovers that there are still invalid IDs in the ranges in your list. Maybe the young Elf was doing other silly patterns as well?

Now, an ID is invalid if it is made only of some sequence of digits repeated at least twice. So, 12341234 (1234 two times), 123123123 (123 three times), 1212121212 (12 five times), and 1111111 (1 seven times) are all invalid IDs.

From the same example as before:

    11-22 still has two invalid IDs, 11 and 22.
    95-115 now has two invalid IDs, 99 and 111.
    998-1012 now has two invalid IDs, 999 and 1010.
    1188511880-1188511890 still has one invalid ID, 1188511885.
    222220-222224 still has one invalid ID, 222222.
    1698522-1698528 still contains no invalid IDs.
    446443-446449 still has one invalid ID, 446446.
    38593856-38593862 still has one invalid ID, 38593859.
    565653-565659 now has one invalid ID, 565656.
    824824821-824824827 now has one invalid ID, 824824824.
    2121212118-2121212124 now has one invalid ID, 2121212121.

Adding up all the invalid IDs in this example produces 4174379265.

What do you get if you add up all of the invalid IDs using these new rules?

"""
def invalid_id(id, repeat=2):
    # print(id)
    # python split into array of size same as repeat?
    if len(id) % repeat != 0:
        # print("len-criteria!!!")
        # print("-----")
        return False
    # (start, stop, step)
    # example: 
    # 0123
    # 6464
    # [0:2] vs [1*2: 1*2 + 2] = [2:4]
    # len = 2 bc 4 // 2?
    # 012345678
    # 123123123
    # chunk_len = 9 // 3 = 3
    # [0:3] v.s [1*3: 1*3 + 3] ~ [3:6] v.s [2*3: 2*3 + 3] ~ [6:9]
    chunk_len = len(id) // repeat
    first_chunk = id[:chunk_len]
    # print("chunk_len:", chunk_len)
    # print("first_chunk:", first_chunk)
    # no leading 0
    if first_chunk[0] == '0':
        # print("leading-0-criteria!!!")
        # print("-----")
        return False
    # 2 / 2 = 1
    i = chunk_len
    while i < len(id):
        # print("v.s:", id[i: i + chunk_len])
        if id[i: i + chunk_len] != first_chunk:
            # print("subsequence_chunk-criteria!!!", id[i: i + chunk_len])
            # print("---")
            return False
        i += chunk_len
    # print("True!!!")
    # print("-----")
    return True

def test_invalid_id(id, expected):
    actual = invalid_id(id)
    assert expected == actual, "Expected {} But Got {}".format(expected, actual)

test_invalid_id("101", False)
test_invalid_id("55", True)
test_invalid_id("51", False)
test_invalid_id("0101", False)
test_invalid_id("6464", True)
test_invalid_id("123123", True)


def part(file_name, invalid_fn):
    invalid_id_sum = 0
    with open(file_name, 'r') as f:
        for line in f:
            for r in line.strip().split(","):
                f, t = [int(e) for e in r.split("-")]
                # print(f,t)
                for i in range(f, t+1):
                    if invalid_fn(str(i)):
                        # print(i)
                        invalid_id_sum += i
                # print("===")
    return invalid_id_sum


def part1(file_name):
    return part(file_name, invalid_id)

def part2(file_name):
    def invalid_id_part2(id):
        for i in range(2, len(id) + 1):
            if invalid_id(id, i):
                return True
        return False
    return part(file_name, invalid_id_part2)

def test_part(part_str, part_fn, file_name, expected):
    actual = part_fn(file_name)
    assert expected == actual, "[{}] [{}] Expected {} But Got {}".format(part_str, file_name, expected, actual)

def test_part1(file_name, expected):
    test_part("part1", part1, file_name, expected)

def test_part2(file_name, expected):
    test_part("part2", part2, file_name, expected)


test_part1("day2_sample.txt", 1227775554)
test_part1("day2.txt", 26255179562)
test_part2("day2_sample.txt", 4174379265)
test_part2("day2.txt", 31680313976)