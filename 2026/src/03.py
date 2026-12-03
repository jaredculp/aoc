from itertools import combinations

input = open("2026/inputs/03.txt").readlines()

X = len(input[0])
Y = len(input)

trees = {(x, y) for y in range(Y) for x in range(X) if input[y][x] == "#"}

p1 = set()
p2 = set()
# get square dimensions from a candidate pair of corners
for (x1, y1), (x2, y2) in combinations(trees, 2):
    dx, dy = x2 - x1, y2 - y1

    # rotate the arrow (dx, dy) 90 degrees from both points
    # rotation is done by swapping dx, dy and negating one
    for turn_x, turn_y in ((-dy, dx), (dy, -dx)):
        square = frozenset(
            (
                (x1, y1),
                (x2, y2),
                (x1 + turn_x, y1 + turn_y),
                (x2 + turn_x, y2 + turn_y),
            )
        )

        if not all(corner in trees for corner in square):
            continue

        # moving solely in x or y implies grid-aligned
        if dx == 0 or dy == 0:
            p1.add(square)
        else:
            p2.add(square)

print(len(p1))
print(len(p1) + len(p2))
