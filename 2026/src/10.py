from collections import deque

input = open("2026/inputs/10.txt").read().split("\n\n")

totals = 1
for map in input:
    map = map.splitlines()
    R = len(map)
    C = len(map[0])

    robots, shelters = (
        {(r, c) for r in range(R) for c in range(C) if map[r][c] == symbol}
        for symbol in {"@", "S"}
    )

    total = 0
    for robot in robots:
        q = deque([(robot, 0)])
        visited = {robot}
        while q:
            (r, c), distance = q.popleft()

            if (r, c) in shelters:
                total += distance
                break

            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if (
                    (0 <= nr < R)
                    and (0 <= nc < C)
                    and (nr, nc) not in visited
                    and map[nr][nc] != "#"
                ):
                    visited.add((nr, nc))
                    q.append(((nr, nc), distance + 1))

    totals *= total

print(totals)
