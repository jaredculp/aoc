from collections import defaultdict, deque

input = [x.strip() for x in open("2026/inputs/06.txt").readlines()]

G = defaultdict(set)
for i in input:
    first, rest = i.split("-")
    for other in rest.split(","):
        G[first].add(other)
        G[other].add(first)


def find_max_distance_to_light(start_light):
    q = deque([(start_light, 0)])
    seen = {start_light}
    max_distance = 0

    while q:
        current_light, distance = q.popleft()
        max_distance = max(max_distance, distance)

        for connected_light in G[current_light]:
            if connected_light in seen:
                continue

            seen.add(connected_light)
            q.append((connected_light, distance + 1))

    return max_distance


print(min(G.keys(), key=find_max_distance_to_light))
