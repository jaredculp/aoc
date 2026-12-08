input = [x.strip() for x in open("2026/inputs/08.txt").readlines()]

seed, start, length = [x for _, x in (line.split(": ") for line in input)]
start, length = map(int, (start, length))

step, position = 1, 0
while len(seed) < start + length:
    seed += seed[position : position + step][::-1]
    step, position = step + 1, position + 1
print(seed[start - 1 : start + length - 1])
