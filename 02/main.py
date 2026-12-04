import fileinput
from time import perf_counter

start = perf_counter()

points = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v' : 5}

steps = [points[c] for c in fileinput.input().readline().strip()]

def dist(steps: list[int]) -> int:
    pos = 0
    dist = 0
    for next in steps:
        dist += 6 if next == pos else (next - pos) % 6
        pos = next
    return dist

print(dist(steps))

order = [0,5,4,3,2,1]
steps.sort(key=lambda p: order.index(p))

print(dist(steps))

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
