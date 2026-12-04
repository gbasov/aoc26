import fileinput
from collections import defaultdict
from operator import itemgetter
from time import perf_counter

start = perf_counter()

nums = [int(line) for line in fileinput.input()]

counts: dict[int, int] = defaultdict(int)
for n in nums:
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

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
