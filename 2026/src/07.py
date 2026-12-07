import re

input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".splitlines()
input = open("2026/inputs/07.txt").readlines()


L = {}
for line in input:
    if match := re.match(r"([A-Z]+) is at (\d+),(\d+)", line):
        letter, x, y = match.groups()
        L[letter] = lambda x=int(x), y=int(y): (x, y)

    elif match := re.match(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
        letter, dx, dy, from_ = match.groups()
        L[letter] = lambda dx=int(dx), dy=int(dy), from_=from_: (
            L[from_]()[0] + dx,
            L[from_]()[1] + dy,
        )

    elif match := re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        letter, this, that = match.groups()
        L[letter] = lambda this=this, that=that: (
            (L[this]()[0] + L[that]()[0]) // 2,
            (L[this]()[1] + L[that]()[1]) // 2,
        )


print(L["SHOVEL"]())
