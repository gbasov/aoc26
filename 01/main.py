from collections import defaultdict
from operator import itemgetter
from sys import argv

with open(argv[1]) as file:
    input = [int(line) for line in file]

counts: dict[int, int] = defaultdict(int)
for n in input:
    counts[n] += 1

top3 = low3 = 1

for _ in range(3):
    items = counts.items()

    highest = max(items, key=itemgetter(1))
    top3 *= highest[0]
    del counts[highest[0]]

    lowest = min(items, key=itemgetter(1))
    low3 *= lowest[0]
    del counts[lowest[0]]

print(top3, low3)
