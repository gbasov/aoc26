import fileinput
from time import perf_counter

start = perf_counter()

type Point = tuple[int,int]
type PointDict = dict[Point, str]

grid = [
    [char for char in line.strip()]
    for line in fileinput.input()
]

W = len(grid[0])
H = len(grid)

DIRS = [(0,1),(0,-1),(1,0),(-1,0)]
TRACES = {'-','|','F','J','L','7'}
TRACE_DIRS: dict[str, list[Point]] = {
    '-': [(1,0),(-1,0)],
    '|': [(0,1),(0,-1)],
    'F': [(1,0),(0,1)],
    '7': [(-1,0),(0,1)],
    'L': [(0,-1),(1,0)],
    'J': [(0,-1),(-1,0)],
    '#': []
}

def print_grid():
    symbols = {'.': '·', '-': '─', '|': '│', 'F': '┌', 'J': '┘', 'L': '└', '7': '┐', '#': '#'}
    for line in grid:
        print(''.join(symbols[trace] for trace in line))

def get(i: int, j: int, path: PointDict|None = None) -> str:
    if path is not None and (point := (i,j)) in path:
        return path[point]

    return grid[j][i] if 0 <= i < W and 0 <= j < H else '#'

def suggest(i: int, j: int, path: PointDict|None = None) -> set[str]:
    # find traces that don't conflict with any neighbor
    suggestions = set()
    for trace in TRACES:
        conflict = False
        for di,dj in DIRS:
            neighbor_trace = get(i+di, j+dj, path)
            if neighbor_trace == '.':
                continue
            is_opened_to_neighbor = (di, dj) in TRACE_DIRS[trace]
            neighbor_is_opened = (-di, -dj) in TRACE_DIRS[neighbor_trace]
            if (conflict := is_opened_to_neighbor != neighbor_is_opened):
                break
        if not conflict:
            suggestions.add(trace)
            
    return suggestions

def calc_ttp() -> int:
    ttp = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    return sum(ttp[trace] * (1 + j + 1000 * i) for j,line in enumerate(grid) for i,trace in enumerate(line))

# ==== PART 1 =====
suggested = -1
while suggested != 0:
    suggested = 0
    for j, line in enumerate(grid):
        for i, trace in enumerate(line):
            if trace != '.':
                continue
            if len(suggestions := suggest(i, j)) == 1:
                line[i] = suggestions.pop()
                suggested += 1

print('PART 1:', calc_ttp())

# ==== PART 2 =====
total_traces = sum(1 for line in grid for trace in line if trace != '#')

def next_point(point: Point, prev: Point|None, point_trace: str) -> Point:
    i,j = point
    return next(p for di,dj in TRACE_DIRS[point_trace] if ((p := (i+di, j+dj)) != prev))

def suggest_with_looping_check(i: int, j: int) -> set[str]:
    suggestions = suggest(i, j)
    if len(suggestions) == 1:
        return suggestions

    looping_suggestions: set[str] = set()
    for suggestion in suggestions:
        start_point = point = (i,j)
        prev = None
        point_trace = suggestion
        path:PointDict = {point: suggestion}
        while not (is_looping := (point == start_point and len(path) > 1)):
            ni,nj = next_point(point, prev, point_trace)
            next_trace = get(ni,nj)
            found = next_trace != '.'
            if not found:
                next_suggestions = suggest(ni,nj,path)
                if len(next_suggestions) == 1:
                    next_trace = next_suggestions.pop()
                    found = True
            if found:
                prev = point
                point = (ni,nj)
                point_trace = next_trace
                path |= {point: next_trace}
            else:
                break
        if is_looping and len(path) < total_traces:
            looping_suggestions.add(suggestion)

    return suggestions - looping_suggestions

suggested = -1
while suggested != 0:
    suggested = 0
    for j, line in enumerate(grid):
        for i, trace in enumerate(line):
            if trace != '.':
                continue
            if len(suggestions := suggest_with_looping_check(i, j)) == 1:
                line[i] = suggestions.pop()
                suggested += 1
                continue

print_grid()
print('PART 2:', calc_ttp())

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
