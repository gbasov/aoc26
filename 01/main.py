from collections import defaultdict
from math import inf
from sys import argv

with open(argv[1]) as file:
    input = [int(line) for line in file]

counts: dict[int, int] = defaultdict(int)
for n in input:
    counts[n] += 1

top3 = low3 = 1

for _ in range(3):
    max = (1, 0)
    min = (1, inf)
    for n, c in counts.items():
        if c > max[1]:
            max = (n, c)
        if c < min[1]:
            min = (n, c)
    top3 *= max[0]
    low3 *= min[0]
    counts.pop(max[0])
    counts.pop(min[0])
            
print(top3, low3)
