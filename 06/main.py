import fileinput
from collections import defaultdict
from sys import argv
from time import perf_counter

start = perf_counter()

test_input = 'test' in argv[1]

nodes: dict[int, set[int]] = defaultdict(set)

for line in fileinput.input():
    a, *links = map(int, line.replace('-', ',').split(','))
    for b in links:
        nodes[a].add(b)
        nodes[b].add(a)

corners = [node for node,links in nodes.items() if len(links) == 2]

# ==== PART 1 =====

# Find middle points A and B on opposite sides
node = corners[0]
prev = None
path = [node]
traversed_corners = 1
while traversed_corners < 4:
    for link in nodes[node]:
        if link != prev and len(nodes[link]) <= 3:
            path.append(link)
            if link in corners:
                traversed_corners += 1
            prev = node
            node = link
            break

width = (len(path) - 1) // 3 + 1
mid_index = width // 2
mid_a = path[mid_index]
mid_b = path[-mid_index - 1]

# Find shortest path between A and B
stack = [(mid_a, 0)] # with distance
visited = {mid_a: -1} # with backtracking links
while stack:
    node, dist = stack.pop(0)
    dist += 1
    for link in nodes[node]:
        if link not in visited:
            visited[link] = node
            stack.append((link, dist))
            if link == mid_b:
                break

# Go from B to A with backtracking links and stop in the middle
center = mid_b
for _ in range(mid_index):
    center = visited[center]

print('center', center)

time_p1 = (perf_counter() - start) * 1000

# ==== PART 2 ====
start = perf_counter()

# Traverse line by line and calculate coordinates
coords: dict[int, tuple[int, int]] = {}
line_start = corners[0]
first_line = True
x = y = -1
while line_start:
    node = line_start
    x = 0
    y += 1

    last_line = len([l for l in nodes[line_start] if l not in coords]) == 1
    
    while node:
        coords[node] = (x, y)
        x += 1

        new_links = [l for l in nodes[node] if l not in coords] 

        if len(new_links) > (0 if last_line else 1):
            if first_line:
                # pick link with minimal connections
                node = min(new_links, key=lambda l: len(nodes[l]))
            else:
                # pick link with most connections to the traversed ones
                node = max(new_links, key=lambda l: len([lx for lx in nodes[l] if lx in coords])) 
        else:
            node = None

    first_line = False
    line_start = next((l for l in nodes[line_start] if l not in coords), None)

assert coords[center] == (mid_index, mid_index)

# ==== TRANSFORM ====

a, b, c = coords[1], coords[2], coords[3]

if test_input:
    aa, bb, cc = (11, 20), (10, 22), (12, 20)
else:
    aa, bb, cc = (47, 30), (29, 59), (56, 35)

ux, uy = b[0] - a[0], b[1] - a[1]
vx, vy = c[0] - a[0], c[1] - a[1]

uux, uuy = bb[0] - aa[0], bb[1] - aa[1]
vvx, vvy = cc[0] - aa[0], cc[1] - aa[1]

d = ux * vy - uy * vx

assert d != 0 # points not collinear

r11 = (uux * vy - vvx * uy) / d
r12 = (vvx * ux - uux * vx) / d
r21 = (uuy * vy - vvy * uy) / d
r22 = (vvy * ux - uuy * vx) / d

p = coords[7 if test_input else 2026]

wx, wy = p[0] - a[0], p[1] - a[1]
pp = (
    int(aa[0] + r11 * wx + r12 * wy),
    int(aa[1] + r21 * wx + r22 * wy)
)

print(pp)

time_p2 = (perf_counter() - start) * 1000
print(f"{time_p1:.1f}ms, {time_p2:.1f}ms")
