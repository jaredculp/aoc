from collections import Counter
from functools import reduce
from operator import mul

input = [int(x) for x in open("2026/inputs/01.txt").readlines()]

counts = Counter(input)
most = counts.most_common(n=3)
least = counts.most_common()[:-4:-1]

for n in (most, least):
    print(reduce(mul, (x for x, _ in n)))
