# https://adventofcode.com/2024/day/9
"""
--- Day 9: Disk Fragmenter ---

Another push of the button leaves you in the familiar hallways of some friendly amphipods! Good thing you each somehow got your own personal mini submarine. The Historians jet away in search of the Chief, mostly by driving directly into walls.

While The Historians quickly figure out how to pilot these things, you notice an amphipod in the corner struggling with his computer. He's trying to make more contiguous free space by compacting all of the files, but his program isn't working; you offer to help.

He shows you the disk map (your puzzle input) he's already generated. For example:

2333133121414131402

The disk map uses a dense format to represent the layout of files and free space on the disk. The digits alternate between indicating the length of a file and the length of free space.

So, a disk map like 12345 would represent a one-block file, two blocks of free space, a three-block file, four blocks of free space, and then a five-block file. A disk map like 90909 would represent three nine-block files in a row (with no free space between them).

Each file on disk also has an ID number based on the order of the files as they appear before they are rearranged, starting with ID 0. So, the disk map 12345 has three files: a one-block file with ID 0, a three-block file with ID 1, and a five-block file with ID 2. Using one character for each block where digits are the file ID and . is free space, the disk map 12345 represents these individual blocks:

0..111....22222

The first example above, 2333133121414131402, represents these individual blocks:

00...111...2...333.44.5555.6666.777.888899

The amphipod would like to move file blocks one at a time from the end of the disk to the leftmost free space block (until there are no gaps remaining between file blocks). For the disk map 12345, the process looks like this:

0..111....22222
02.111....2222.
022111....222..
0221112...22...
02211122..2....
022111222......

The first example requires a few more steps:

00...111...2...333.44.5555.6666.777.888899
009..111...2...333.44.5555.6666.777.88889.
0099.111...2...333.44.5555.6666.777.8888..
00998111...2...333.44.5555.6666.777.888...
009981118..2...333.44.5555.6666.777.88....
0099811188.2...333.44.5555.6666.777.8.....
009981118882...333.44.5555.6666.777.......
0099811188827..333.44.5555.6666.77........
00998111888277.333.44.5555.6666.7.........
009981118882777333.44.5555.6666...........
009981118882777333644.5555.666............
00998111888277733364465555.66.............
0099811188827773336446555566..............

The final step of this file-compacting process is to update the filesystem checksum. To calculate the checksum, add up the result of multiplying each of these blocks' position with the file ID number it contains. The leftmost block is in position 0. If a block contains free space, skip it instead.

Continuing the first example, the first few blocks' position multiplied by its file ID number are 0 * 0 = 0, 1 * 0 = 0, 2 * 9 = 18, 3 * 9 = 27, 4 * 8 = 32, and so on. In this example, the checksum is the sum of these, 1928.

Compact the amphipod's hard drive using the process he requested. What is the resulting filesystem checksum? (Be careful copy/pasting the input for this puzzle; it is a single, very long line.)

--- Part Two ---

Upon completion, two things immediately become clear. First, the disk definitely has a lot more contiguous free space, just like the amphipod hoped. Second, the computer is running much more slowly! Maybe introducing all of that file system fragmentation was a bad idea?

The eager amphipod already has a new plan: rather than move individual blocks, he'd like to try compacting the files on his disk by moving whole files instead.

This time, attempt to move whole files to the leftmost span of free space blocks that could fit the file. Attempt to move each file exactly once in order of decreasing file ID number starting with the file with the highest file ID number. If there is no span of free space to the left of a file that is large enough to fit the file, the file does not move.

The first example from above now proceeds differently:

00...111...2...333.44.5555.6666.777.888899
0099.111...2...333.44.5555.6666.777.8888..
0099.1117772...333.44.5555.6666.....8888..
0099.111777244.333....5555.6666.....8888..
00992111777.44.333....5555.6666.....8888..

The process of updating the filesystem checksum is the same; now, this example's checksum would be 2858.

Start over, now compacting the amphipod's hard drive using this new method instead. What is the resulting filesystem checksum?

"""

def part1_move_file(blocks, block, free_blocks):
    # find in the free_blocks where block should occupy
    sz = 0
    i = 0
    while i < len(free_blocks) and sz < block[-1]:
        free_block = free_blocks[i]
        # eat all the freeblock
        # HGMM TEMPTING TO START DAY10. maybe hangaround this til 7:30
        # HECK lets start day10. brain free for now
        st = free_block[0]
        end = st + free_block[-1]
        if sz + free_block[-1] > block[-1]:
            end -= (sz + free_block[-1] - block[-1])
        for j in range(st, end):
            blocks[j] = blocks[block[0]]
        i += 1
        sz += free_block[-1]
    free_blocks = free_blocks[i+1:] + [block]
    return free_blocks

def part2_move_file(blocks, block, free_blocks):
    return free_blocks


def part(file_name, move_file_fn = part1_move_file):
    # orginal do string but switch to list for item assignment
    blocks = []
    file_blocks = []
    free_blocks = []
    id = 0
    bl_start = 0
    with open(file_name) as f:
        for line in f:
            line = line.strip()
            i = 0
            while i <= len(line) - 1:
                number_of_blocks = int(line[i])
                blocks += [str(id) for i in range(number_of_blocks)]
                file_blocks += [(bl_start, number_of_blocks)]
                bl_start += number_of_blocks
                if i + 1 < len(line):
                    free_spaces = int(line[i+1])
                    free_blocks += [(bl_start, free_spaces)]
                    blocks += ['.' for i in range(free_spaces)]
                    bl_start += free_spaces
                id += 1
                i += 2
    print(blocks)
    print(file_blocks)
    print(free_blocks)
    for file_block in reversed(file_blocks):
        free_blocks = move_file_fn(blocks, file_block, free_blocks)

           
    return sum([i * int(block) for i,block in enumerate(blocks) if block.isdigit()])

def insert_block(blocks, block, msg=""):
    # HMM SOME GLOBAL VARIABLE
    i = 0
    while i < len(blocks) and blocks[i][-2] < block[-2]:
        i += 1
    if i == len(blocks):
        blocks += [block]
    else:
        blocks = blocks[:i] + [block] + blocks[i:]
    # print(f"{msg}:{blocks}")
    return blocks

def part1_move_file(blocks, free_blocks):
    while blocks[-1][-2] > free_blocks[0][0]:
        block = blocks.pop()
        free_block = free_blocks.pop(0)
        # print(f"{block} vs {free_block}")
        # determine whether we can eat the block right away
        if block[-1] > free_block[-1]: # eat block but leftover come back to block
            # fill the free_block
            # WHEN WE ADD A BLOCK WE GOTTA DO INSERTION SORT
            # that is we scan from the beginning til the right spot. that is fine for now
            blocks = insert_block(blocks, [block[0], free_block[0], free_block[-1]], "blocks")
            blocks = insert_block(blocks, [block[0], block[1], block[-1] - free_block[-1]], "blocks")
            
            free_blocks = insert_block(free_blocks, [block[1] + block[-1] - free_block[-1], free_block[-1]], "free_blocks")
        elif block[-1] == free_block[-1]: # nothing comes back
            blocks = insert_block(blocks, [block[0], free_block[0], free_block[-1]], "blocks")
            free_blocks = insert_block(free_blocks, [block[1], block[-1]], "free_blocks")
        else: # split free block
            blocks = insert_block(blocks, [block[0], free_block[0], block[-1]], "blocks")
            # remove the free one that take the place of block
            free_blocks = insert_block(free_blocks, [free_block[0] + block[-1], free_block[-1] - block[-1]], "free_blocks")
            # take the block spot
            free_blocks = insert_block(free_blocks, [block[1], block[-1]], "free_blocks")
    return blocks

## HAVE TO COOK FOR NEXT WEEK. BE BACK IN THE AFTERNOON
def part2_move_file(blocks, free_blocks):
    i = len(blocks)
    while blocks[-1][-2] > free_blocks[0][0]:
        block = blocks.pop()
        free_block = free_blocks.pop(0)
        # print(f"{block} vs {free_block}")
        # determine whether we can eat the block right away
        if block[-1] > free_block[-1]: # eat block but leftover come back to block
            # fill the free_block
            # WHEN WE ADD A BLOCK WE GOTTA DO INSERTION SORT
            # that is we scan from the beginning til the right spot. that is fine for now
            blocks = insert_block(blocks, [block[0], free_block[0], free_block[-1]], "blocks")
            blocks = insert_block(blocks, [block[0], block[1], block[-1] - free_block[-1]], "blocks")
            free_blocks = insert_block(free_blocks, [block[1] + block[-1] - free_block[-1], free_block[-1]], "free_blocks")
        elif block[-1] == free_block[-1]: # nothing comes back
            blocks = insert_block(blocks, [block[0], free_block[0], free_block[-1]], "blocks")
            free_blocks = insert_block(free_blocks, [block[1], block[-1]], "free_blocks")
        else: # split free block
            blocks = insert_block(blocks, [block[0], free_block[0], block[-1]], "blocks")
            # remove the free one that take the place of block
            free_blocks = insert_block(free_blocks, [free_block[0] + block[-1], free_block[-1] - block[-1]], "free_blocks")
            # take the block spot
            free_blocks = insert_block(free_blocks, [block[1], block[-1]], "free_blocks")
    return blocks


# part refactor
def part_ref(file_name, move_file_fn = part1_move_file):
    check_sum = 0
    # orginal do string but switch to list for item assignment
    blocks = [] # elem: [id, start_index, size]
    free_blocks = [] # elem: [start_index, size]
    id = 0
    idx = 0
    with open(file_name) as f:
        for line in f:
            line = line.strip()
            i = 0
            while i <= len(line) - 1:
                number_of_blocks = int(line[i])
                blocks += [[id, idx, number_of_blocks]]
                idx += number_of_blocks
    
                if i + 1 < len(line):
                    free_spaces = int(line[i+1])
                    free_blocks += [[idx, free_spaces]]
                    idx += free_spaces
                id += 1
                i += 2
    blocks = move_file_fn(blocks, free_blocks)
    # print("blocks:", blocks)
    # print("free_blocks:", free_blocks)

    # This is where part 1 and part2 differ
    # possibly put it into function first
    # but for now lets see if we can make part1 work first.

    

    
        
        # should be a heap ? BACK IN 5 mins. lets read some heap on

        # print("blocks:" , blocks)
        # print("free_blocks:", free_blocks)
        # print("===")
    # calculate check_sum
    for id, start_index, sz in blocks:
        check_sum += sum([i * id for i in range(start_index, start_index + sz)])
    print("check_sum:", check_sum)
    return check_sum


assert part("day9_sample.txt") == 60
# assert part("day9_sample2.txt") == 1928
# print(part("day9.txt")) # 6386640365805

# assert part("day9_sample.txt", part2_move_file) == 132
# assert part("day9_sample2.txt", part2_move_file) == 2858

# assert part_ref("day9_sample.txt") == 60
# assert part_ref("day9_sample2.txt") == 1928
# assert part_ref("day9.txt") == 6386640365805

# FINISHED COOKING AND NAP FOR SO LONG
# I PROLLY THINK IN MY SLEEP
# WHY DONT WE KEEP THE ORIGINAL APPROACH
# AND JUST FIND THE FREE BLOCK AND DISTRIBUTE ACROSS,
# LETS TRY THAT