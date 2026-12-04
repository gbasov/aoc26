import fileinput
from time import perf_counter

start = perf_counter()

lines:list[list[int]] = [
    [i for i, c in enumerate(line) if c == '#']
    for line in fileinput.input()
]

trees:set[tuple[int,int]] = set()

for j, line in enumerate(lines):
    for i in line:
        trees.add((j, i))

squares = h_squares = 0

for j1, line1 in enumerate(lines):
    for i1 in line1: # top
        for dj, line2 in enumerate(lines[j1:]): 
            j2 = j1 + dj
            for i2 in line2:
                if (di := i2 - i1) <= 0: # right
                    continue
                if (j2 + di, i2 - dj) not in trees: # bottom
                    continue
                if (j1 + di, i1 - dj) not in trees: # left
                    continue

                squares += 1
                if dj == 0:
                    h_squares += 1

print(h_squares, squares)

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
