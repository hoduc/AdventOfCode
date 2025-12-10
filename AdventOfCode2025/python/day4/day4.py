# https://adventofcode.com/2025/day/4
"""
--- Day 4: Printing Department ---

You ride the escalator down to the printing department. They're clearly getting ready for Christmas; they have lots of large rolls of paper everywhere, and there's even a massive printer in the corner (to handle the really big print jobs).

Decorating here will be easy: they can make their own decorations. What you really need is a way to get further into the North Pole base while the elevators are offline.

"Actually, maybe we can help with that," one of the Elves replies when you ask for help. "We're pretty sure there's a cafeteria on the other side of the back wall. If we could break through the wall, you'd be able to keep moving. It's too bad all of our forklifts are so busy moving those big rolls of paper around."

If you can optimize the work the forklifts are doing, maybe they would have time to spare to break through the wall.

The rolls of paper (@) are arranged on a large grid; the Elves even have a helpful diagram (your puzzle input) indicating where everything is located.

For example:

..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.

The forklifts can only access a roll of paper if there are fewer than four rolls of paper in the eight adjacent positions. If you can figure out which rolls of paper the forklifts can access, they'll spend less time looking and more time breaking down the wall to the cafeteria.

In this example, there are 13 rolls of paper that can be accessed by a forklift (marked with x):

..xx.xx@x.
x@@.@.@.@@
@@@@@.x.@@
@.@@@@..@.
x@.@@@@.@x
.@@@@@@@.@
.@.@.@.@@@
x.@@@.@@@@
.@@@@@@@@.
x.x.@@@.x.

Consider your complete diagram of the paper roll locations. How many rolls of paper can be accessed by a forklift?

--- Part Two ---

Now, the Elves just need help accessing as much of the paper as they can.

Once a roll of paper can be accessed by a forklift, it can be removed. Once a roll of paper is removed, the forklifts might be able to access more rolls of paper, which they might also be able to remove. How many total rolls of paper could the Elves remove if they keep repeating this process?

Starting with the same example as above, here is one way you could remove as many rolls of paper as possible, using highlighted @ to indicate that a roll of paper is about to be removed, and using x to indicate that a roll of paper was just removed:

Initial state:
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.

Remove 13 rolls of paper:
..xx.xx@x.
x@@.@.@.@@
@@@@@.x.@@
@.@@@@..@.
x@.@@@@.@x
.@@@@@@@.@
.@.@.@.@@@
x.@@@.@@@@
.@@@@@@@@.
x.x.@@@.x.

Remove 12 rolls of paper:
.......x..
.@@.x.x.@x
x@@@@...@@
x.@@@@..x.
.@.@@@@.x.
.x@@@@@@.x
.x.@.@.@@@
..@@@.@@@@
.x@@@@@@@.
....@@@...

Remove 7 rolls of paper:
..........
.x@.....x.
.@@@@...xx
..@@@@....
.x.@@@@...
..@@@@@@..
...@.@.@@x
..@@@.@@@@
..x@@@@@@.
....@@@...

Remove 5 rolls of paper:
..........
..x.......
.x@@@.....
..@@@@....
...@@@@...
..x@@@@@..
...@.@.@@.
..x@@.@@@x
...@@@@@@.
....@@@...

Remove 2 rolls of paper:
..........
..........
..x@@.....
..@@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@x.
....@@@...

Remove 1 roll of paper:
..........
..........
...@@.....
..x@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
...x@.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
....x.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
..........
...x@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Stop once no more rolls of paper are accessible by a forklift. In this example, a total of 43 rolls of paper can be removed.

Start with your original diagram. How many rolls of paper in total can be removed by the Elves and their forklifts?

"""

def debug_grids(grids, yb, xb, accessible_rolls):
    for y in range(yb):
        line = ""
        for x in range(xb):
            if (y,x) in accessible_rolls:
                line += 'x'
            else:
                line += grids[y][x]
        print(line)

def in_bound(y, x, yb, xb):
    return y >= 0 and y < yb and x >= 0 and x < xb

def count_accessible_rolls(y, x, grids, yb, xb):
    return len([1 for (yi,xi) in [
            (y-1,x-1), # top-left
            (y-1,x), # top-mid
            (y-1,x+1), # top-right
            (y,x-1), # left
            (y,x+1), # right
            (y+1,x-1), # bottom-left
            (y+1,x), # bottom-mid
            (y+1,x+1) # bottom-right
        ] if in_bound(yi, xi, yb, xb) and grids[yi][xi] == '@'])


def accessible_rolls(grids, yb, xb, rolls):
    accessible_rolls = set([])
    for (y,x) in rolls:
        if count_accessible_rolls(y, x, grids, yb, xb) < 4:
            accessible_rolls.add((y,x))
    return accessible_rolls

def part1_fn(grids, yb, xb, rolls):
    return len(accessible_rolls(grids, yb, xb, rolls))

def part2_fn(grids, yb, xb, rolls):
    rem = 0
    ar = accessible_rolls(grids, yb, xb, rolls)
    while ar:
        rem += len(ar)
        for (y,x) in ar:
            rolls.remove((y,x))
            grids[y] = grids[y][:x] + '.' + grids[y][x+1:]
        ar = accessible_rolls(grids, yb, xb, rolls)
    return rem

def part(file_name, part_fn):
    grids = []
    rolls = [] # [(y,x)]
    yb = 0
    xb = 0
    with open(file_name, 'r') as f:
        for line in f:
            ls = line.strip()            
            for x, c in enumerate(ls):
                if c == '@':
                    rolls.append((yb, x))                
            yb += 1
            grids.append(ls)
    xb = len(grids[0])
    return part_fn(grids, yb, xb, rolls)


def test_part(file_name, part_fn, expected):
    actual = part(file_name, part_fn)
    assert expected == actual, "Expected {} But Got {}".format(expected, actual)

test_part("day4_sample.txt", part1_fn, 13)
test_part("day4.txt", part1_fn, 1457)

test_part("day4_sample.txt", part2_fn, 43)
test_part("day4.txt", part2_fn, 8310)