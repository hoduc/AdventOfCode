# https://adventofcode.com/2025/day/6
"""
--- Day 6: Trash Compactor ---

After helping the Elves in the kitchen, you were taking a break and helping them re-enact a movie scene when you over-enthusiastically jumped into the garbage chute!

A brief fall later, you find yourself in a garbage smasher. Unfortunately, the door's been magnetically sealed.

As you try to find a way out, you are approached by a family of cephalopods! They're pretty sure they can get the door open, but it will take some time. While you wait, they're curious if you can help the youngest cephalopod with her math homework.

Cephalopod math doesn't look that different from normal math. The math worksheet (your puzzle input) consists of a list of problems; each problem has a group of numbers that need to be either added (+) or multiplied (*) together.

However, the problems are arranged a little strangely; they seem to be presented next to each other in a very long horizontal list. For example:

123 328  51 64
 45 64  387 23
  6 98  215 314
*   +   *   +

Each problem's numbers are arranged vertically; at the bottom of the problem is the symbol for the operation that needs to be performed. Problems are separated by a full column of only spaces. The left/right alignment of numbers within each problem can be ignored.

So, this worksheet contains four problems:

    123 * 45 * 6 = 33210
    328 + 64 + 98 = 490
    51 * 387 * 215 = 4243455
    64 + 23 + 314 = 401

To check their work, cephalopod students are given the grand total of adding together all of the answers to the individual problems. In this worksheet, the grand total is 33210 + 490 + 4243455 + 401 = 4277556.

Of course, the actual worksheet is much wider. You'll need to make sure to unroll it completely so that you can read the problems clearly.

Solve the problems on the math worksheet. What is the grand total found by adding together all of the answers to the individual problems?

--- Part Two ---

The big cephalopods come back to check on how things are going. When they see that your grand total doesn't match the one expected by the worksheet, they realize they forgot to explain how to read cephalopod math.

Cephalopod math is written right-to-left in columns. Each number is given in its own column, with the most significant digit at the top and the least significant digit at the bottom. (Problems are still separated with a column consisting only of spaces, and the symbol at the bottom of the problem is still the operator to use.)

Here's the example worksheet again:

123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  

Reading the problems right-to-left one column at a time, the problems are now quite different:

    The rightmost problem is 4 + 431 + 623 = 1058
    The second problem from the right is 175 * 581 * 32 = 3253600
    The third problem from the right is 8 + 248 + 369 = 625
    Finally, the leftmost problem is 356 * 24 * 1 = 8544

Now, the grand total is 1058 + 3253600 + 625 + 8544 = 3263827.

Solve the problems on the math worksheet again. What is the grand total found by adding together all of the answers to the individual problems?

"""
from functools import reduce

def apply_operator(operator, x, y):
    if operator == '+':
        return int(x) + int(y)
    # the rest is just *?
    return int(x) * int(y)


def part1_fn(problem):
    return problem

"""
['123', ' 45', '  6']
=>
['356', '24 ', '1  ']
"""
def part2_fn(problem):
    right_problem = []
    l = len(problem[0]) - 1
    while l >= 0:
        right_problem.append("".join([n[l] for n in problem]))        
        l -= 1
    # print(f"{problem} => {right_problem}")
    return right_problem


def part(file_name, part_fn):
    problems = []
    operators = []
    lines = []
    with open(file_name, 'r') as f:
        for line in f:
            # operands lines
            if line[0] not in ['+', '*']:
                lines.append(line)
            else:
                b, e, l = 0, 0, len(lines[0])
                def column_delimeter_found(delimeter):
                    return len([1 for s in range(1, len(lines)) if lines[s][e] == delimeter]) == len(lines) - 1
                while e < l:
                    if (lines[0][e] == ' ' and column_delimeter_found(' ')) or (lines[0][e] == '\n' and column_delimeter_found('\n')):
                        # column of space or '\n found, [b, e) is the number
                        problems.append([lines[s][b:e] for s in range(len(lines))])
                        b = e + 1
                    e += 1
                operators = line.split()
        # print(lines)
        # print(problems)
        # print(operators)
    
    return sum(reduce(lambda x,y: apply_operator(operators[i], x, y), part_fn(problems[i])) for i in range(len(operators)))

def test_part(file_name, part_fn, expected):
    actual = part(file_name, part_fn)
    assert expected == actual, "Expected {} But Got {}".format(expected, actual)

test_part("day6_sample.txt", part1_fn, 4277556)
test_part("day6.txt", part1_fn, 4693419406682)

test_part("day6_sample.txt", part2_fn, 3263827)
test_part("day6.txt", part2_fn, 3263827)
