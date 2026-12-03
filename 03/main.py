from sys import argv

lines:list[list[int]] = []

with open(argv[1]) as file:
    lines = [
        [i for i, c in enumerate(line) if c == '#']
        for line in file
    ]

# j, i1, i2
pairs:set[tuple[int, int, int]] = set()

for j, line in enumerate(lines):
    for i, tree in enumerate(line):
        for tree1 in line[i + 1:]:
            pairs.add((j, tree, tree1))

squares = 0

for (j, i1, i2) in pairs:
    w = i2 - i1
    if (j + w, i1, i2) in pairs:
        squares += 1

print(squares)
