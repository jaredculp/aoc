waypoints = "roygbv"
program = list(open("2026/inputs/02.txt").read().strip())


def next_waypoint(i: int, target: str) -> tuple[int, int]:
    distance = 1
    i += 1
    while waypoints[i % len(waypoints)] != target:
        i += 1
        distance += 1

    return i, distance


def part1():
    i = waypoints.find("r")
    total_distance = 0

    for target in program:
        i, distance = next_waypoint(i, target)
        total_distance += distance

    return total_distance


def part2():
    i = waypoints.find("r")
    total_distance = 0
    remaining = list(program)

    while remaining:
        next_steps = {target: next_waypoint(i, target) for target in set(remaining)}
        target = max(next_steps, key=lambda t: next_steps[t][1])
        i, distance = next_steps[target]
        total_distance += distance
        remaining.remove(target)

    return total_distance


print(part1())
print(part2())
