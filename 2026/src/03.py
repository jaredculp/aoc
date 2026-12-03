from itertools import combinations

input = open("2026/inputs/03.txt").readlines()

X = len(input[0])
Y = len(input)

trees = {complex(x, y) for y in range(Y) for x in range(X) if input[y][x] == "#"}

p1 = set()
p2 = set()
for a, b in combinations(trees, 2):
    for turn in (1j, -1j):
        offset = (b - a) * turn
        square = frozenset({a, b, a + offset, b + offset})

        if not all(corner in trees for corner in square):
            continue

        if offset.real == 0 or offset.imag == 0:
            p1.add(square)
        else:
            p2.add(square)

print(len(p1))
print(len(p1) + len(p2))
