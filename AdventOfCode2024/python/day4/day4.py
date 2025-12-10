# https://adventofcode.com/2024/day/4
"""
--- Day 4: Ceres Search ---

"Looks like the Chief's not here. Next!" One of The Historians pulls out a device and pushes the only button on it. After a brief flash, you recognize the interior of the Ceres monitoring station!

As the search for the Chief continues, a small Elf who lives on the station tugs on your shirt; she'd like to know if you could help her with her word search (your puzzle input). She only has to find one word: XMAS.

This word search allows words to be horizontal, vertical, diagonal, written backwards, or even overlapping other words. It's a little unusual, though, as you don't merely need to find one instance of XMAS - you need to find all of them. Here are a few ways XMAS might appear, where irrelevant characters have been replaced with .:

..X...
.SAMX.
.A..A.
XMAS.S
.X....

The actual word search will be full of letters instead. For example:

MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX

In this word search, XMAS occurs a total of 18 times; here's the same word search again, but where letters not involved in any XMAS have been replaced with .:

....XXMAS.
.SAMXMS...
...S..A...
..A.A.MS.X
XMASAMX.MM
X.....XA.A
S.S.S.S.SS
.A.A.A.A.A
..M.M.M.MM
.X.X.XMASX

Take a look at the little Elf's word search. How many times does XMAS appear?

"""

# LOOK LIKE A FLOOD FILL . FIND AN X do horizontal, vertical, diagonal ?
# EHH WHATEVER LETS JUST LOAD INTO A BIG 2d list

# STILL THINKING ABOUT THE OVERLAPPING WHAT IT MEANS. PROLLY A COUPLE OF MINS OF UM HMM FIRST
# DO WE JUST SEARCH XMAS IN 8 DIRECTION? LETS try that


def flood_fill_board(board):
    count = 0
    yb = len(board)
    xb = len(board[0])

    print(board, yb, xb)

    def extract(sy, sx, iy, ix, ey, ex, message =""):
        print(message + "===")
        letter = ""
        while sy < ey:
            sy += iy
            if sy >= 0 and sy < yb and sx >= 0 and sx < xb:
                letter += board[sy][sx]
        while sx < ex:            
            sx += ix
            if sy >= 0 and sy < yb and sx >= 0 and sx < xb:
                letter += board[sy][sx]
        return letter


    for y in range(yb):
        for x in range(xb):
            if board[y][x] == 'X':
                # E
                if extract(y, x, 0, 1, y, x + 3, "N") == 'MAS':
                    count += 1
                # SE
                if extract(y, x, 1, 1, y + 3, x + 3, "SE") == 'MAS':
                    count += 1
                # S
                if extract(y, x, 1, 0, y + 3, x, "S") == 'MAS':
                    count += 1
                # SW
                if extract(y, x, 1, -1, y + 3, x - 3, "SW") == 'MAS':
                    count += 1
                # W
                if extract(y, x, 0, -1, y, x - 3, "W") == 'MAS':
                    count += 1
                # NW
                if extract(y, x, -1, -1, y - 3, x - 3, "NW") == 'MAS':
                    count += 1
                # N
                if extract(y, x, -1, 0, y - 3, x, "N") == 'MAS':
                    count += 1
                # NE
                if extract(y, x, 1, 1, y - 3, x + 3, "NE") == 'MAS':
                    count += 1
    print("count:", count)
    # multiply by 2 because if we found XMAS the reverse(SAMX) will be counted too    
    # MAYBE THIS THEORY IS WRONG????
    return count

def flood_fill(file_name):
    board = []
    with open(file_name) as f:
        for line in f:
            board.append(line.strip())
    return flood_fill_board(board)

def lines_to_board(lines):
    return lines.split("\n")

# assert flood_fill_board(lines_to_board("""....XXMAS.
# .SAMXMS...
# ...S..A...
# ..A.A.MS.X
# XMASAMX.MM
# X.....XA.A
# S.S.S.S.SS
# .A.A.A.A.A
# ..M.M.M.MM
# .X.X.XMASX""")) == 18

assert flood_fill("day4_sample.txt") == 4

# print(flood_fill()) # 1804 . ANSWER TOO LOW. OKAY MAYBE SPEND 10 more mins. CONTINUE TMR


# ABIT SLEEPY NOW. MAYBE CONTINUE TMR AFTER WORK
# OKAY IM TOO SLEEPY NOW. LETS CONTINUE TMR. DONT KNOW WHEN IM BACK FROM WORK THO. FRIDAY HAS TEAM DINNER