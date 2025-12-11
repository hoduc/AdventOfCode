# https://adventofcode.com/2025/day/8
"""
--- Day 8: Playground ---

Equipped with a new understanding of teleporter maintenance, you confidently step onto the repaired teleporter pad.

You rematerialize on an unfamiliar teleporter pad and find yourself in a vast underground space which contains a giant playground!

Across the playground, a group of Elves are working on setting up an ambitious Christmas decoration project. Through careful rigging, they have suspended a large number of small electrical junction boxes.

Their plan is to connect the junction boxes with long strings of lights. Most of the junction boxes don't provide electricity; however, when two junction boxes are connected by a string of lights, electricity can pass between those two junction boxes.

The Elves are trying to figure out which junction boxes to connect so that electricity can reach every junction box. They even have a list of all of the junction boxes' positions in 3D space (your puzzle input).

For example:

162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689

This list describes the position of 20 junction boxes, one per line. Each position is given as X,Y,Z coordinates. So, the first junction box in the list is at X=162, Y=817, Z=812.

To save on string lights, the Elves would like to focus on connecting pairs of junction boxes that are as close together as possible according to straight-line distance. In this example, the two junction boxes which are closest together are 162,817,812 and 425,690,689.

By connecting these two junction boxes together, because electricity can flow between them, they become part of the same circuit. After connecting them, there is a single circuit which contains two junction boxes, and the remaining 18 junction boxes remain in their own individual circuits.

Now, the two junction boxes which are closest together but aren't already directly connected are 162,817,812 and 431,825,988. After connecting them, since 162,817,812 is already connected to another junction box, there is now a single circuit which contains three junction boxes and an additional 17 circuits which contain one junction box each.

The next two junction boxes to connect are 906,360,560 and 805,96,715. After connecting them, there is a circuit containing 3 junction boxes, a circuit containing 2 junction boxes, and 15 circuits which contain one junction box each.

The next two junction boxes are 431,825,988 and 425,690,689. Because these two junction boxes were already in the same circuit, nothing happens!

This process continues for a while, and the Elves are concerned that they don't have enough extension cables for all these circuits. They would like to know how big the circuits will be.

After making the ten shortest connections, there are 11 circuits: one circuit which contains 5 junction boxes, one circuit which contains 4 junction boxes, two circuits which contain 2 junction boxes each, and seven circuits which each contain a single junction box. Multiplying together the sizes of the three largest circuits (5, 4, and one of the circuits of size 2) produces 40.

Your list contains many junction boxes; connect together the 1000 pairs of junction boxes which are closest together. Afterward, what do you get if you multiply together the sizes of the three largest circuits?

--- Part Two ---

The Elves were right; they definitely don't have enough extension cables. You'll need to keep connecting junction boxes together until they're all in one large circuit.

Continuing the above example, the first connection which causes all of the junction boxes to form a single circuit is between the junction boxes at 216,146,977 and 117,168,530. The Elves need to know how far those junction boxes are from the wall so they can pick the right extension cable; multiplying the X coordinates of those two junction boxes (216 and 117) produces 25272.

Continue connecting the closest unconnected pairs of junction boxes together until they're all in the same circuit. What do you get if you multiply together the X coordinates of the last two junction boxes you need to connect?


"""

from math import sqrt, prod

# point is a tuple of (x, y, z)
# assumption is both p1 and p2
# having the same number of tuple components
def dist(p1, p2):
    def sq(p):
        return p*p
    return sqrt(sum([sq(p1[i] - p2[i]) for i in range(len(p1))]))

def part(file_name, total_connections):
    points = []
    pairs = []
    with open(file_name) as f:
        for line in f:
            x, y, z = [int(e) for e in line.strip().split(",")]
            points.append((x, y, z))
    
    for i in range(len(points)):
        pi = points[i]
        for j in range(i+1, len(points)):
            pj = points[j]
            pairs.append((dist(pi, pj), pi, pj))
    pairs.sort()


    circuits = {}

    # p => [p.parent, p.size]
    def find(p):
        if p not in circuits:
            # originally the parent of p is itself
            circuits[p] = [p, 1]
            return circuits[p]
        root = p
        while circuits[root][0] != root:
            root = circuits[root][0]
        
        # fix all the parent of p to root to points to p
        while circuits[p][0] != root:
            parent = circuits[p][0]
            circuits[p][0] = root
            p = parent
        return circuits[root]

    # We need a way to quickly figure out if the two points
    # need connecting if they are indirectly connected ?
    # Sound like we need to figure out the connected components
    # This is the disjoint set data structure
    # https://en.wikipedia.org/wiki/Disjoint-set_data_structure
    for _, p1, p2 in pairs[:total_connections]:
        # print(p1, p2)
        p1 = find(p1)
        p2 = find(p2)
        # disjoint data set
        # if they are in the same unit
        # do nothing
        if p1 == p2:
            # print("same-unit!!!!")
            continue
        # p1 to always be the one with size > p2
        # swap p1, p2 as needed ?
        if p1[1] < p1[1]:
            p1, p2 = p2, p1
        # p1.size += p2.size
        p2[0] = p1[0]
        p1[1] += p2[1]

        # print(circuits)
        # print("----")
    connected_components = [v for k,v in circuits.items() if k == v[0]]
    # print("component-root:", connected_components)
    # print([e[-1] for e in sorted(connected_components, key=lambda item: item[1], reverse=True)[:3]])
    return prod([e[-1] for e in sorted(connected_components, key=lambda item: item[1], reverse=True)[:3]])

# TODO: Is there a better way to unify both of part1 and part2
# int he way that it is nicer.
def part2(file_name):
    points = []
    pairs = []
    with open(file_name) as f:
        for line in f:
            x, y, z = [int(e) for e in line.strip().split(",")]
            points.append((x, y, z))
    
    for i in range(len(points)):
        pi = points[i]
        for j in range(i+1, len(points)):
            pj = points[j]
            pairs.append((dist(pi, pj), pi, pj))
    pairs.sort()


    circuits = {}

    # p => [p.parent, p.size]
    def find(p):
        if p not in circuits:
            # originally the parent of p is itself
            circuits[p] = [p, 1]
            return circuits[p]
        root = p
        while circuits[root][0] != root:
            root = circuits[root][0]
        
        # fix all the parent of p to root to points to p
        while circuits[p][0] != root:
            parent = circuits[p][0]
            circuits[p][0] = root
            p = parent
        return circuits[root]

    # We need a way to quickly figure out if the two points
    # need connecting if they are indirectly connected ?
    # Sound like we need to figure out the connected components
    # This is the disjoint set data structure
    # https://en.wikipedia.org/wiki/Disjoint-set_data_structure
    for _, p1, p2 in pairs:
        # print(p1, p2)
        pb1, pb2 = p1, p2        
        p1 = find(p1)
        p2 = find(p2)
        # disjoint data set
        # if they are in the same unit
        # do nothing
        if p1 == p2:
            # print("same-unit!!!!")
            continue
        # p1 to always be the one with size > p2
        # swap p1, p2 as needed ?
        if p1[1] < p1[1]:
            p1, p2 = p2, p1
        # p1.size += p2.size
        p2[0] = p1[0]
        p1[1] += p2[1]
        if len(circuits) == len(points):
            return pb1[0] * pb2[0]
    return -1

def test_part1(file_name, total_connections, expected):
    actual = part(file_name, total_connections)
    assert expected == actual, "Expected {} But Got {}".format(expected, actual)


def test_part2(file_name, expected):
    actual = part2(file_name)
    assert expected == actual, "Expected {} But Got {}".format(expected, actual)

test_part1("day8_sample.txt", 10, 40)
test_part1("day8.txt", 1000, 133574)

test_part2("day8_sample.txt", 25272)
test_part2("day8.txt", 2435100380)
