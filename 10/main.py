import fileinput
from time import perf_counter

start_time = perf_counter()

type Point = tuple[int,int]
type Grid = list[list[str]]

DIRS = [(0,1),(0,-1),(1,0),(-1,0)]

regions: list[Grid] = [[]]
for line in fileinput.input():
    if line := list(line.rstrip()):
        regions[-1].append(line)
    else:
        regions.append([])

def bfs(grid: Grid, start: Point) -> int:
    stack: list[tuple[Point, int]] = [(start, 0)]
    visited: set[Point] = set()
    while stack:
        (i,j), moves = stack.pop(0)
        if grid[j][i] == 'S':
            return moves
        
        stack += [(p, moves+1) for di,dj in DIRS if grid[j+dj][i+di] != '#' and (p:=(i+di,j+dj)) not in visited]
        visited.add((i, j))
    return 0

total_instructions = 1
for region in regions:
    robots: list[Point] = [(i,j) for j,line in enumerate(region) for i,char in enumerate(line) if char == '@']
    total_instructions *= sum(bfs(region, robot) for robot in robots)

print(total_instructions)

exec_time = (perf_counter() - start_time) * 1000
print(f"{exec_time:.1f}ms")
