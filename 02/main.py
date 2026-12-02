from sys import argv

points = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v' : 5}

with open(argv[1]) as file:
    steps = [points[c] for c in file.readline().strip()]

def dist(steps: list[int]) -> int:
    pos = 0
    dist = 0
    for next in steps:
        if next > pos:
            dist += next - pos
        else:
            dist += 6 - pos + next
        pos = next
    return dist


print(dist(steps))

order = [0,5,4,3,2,1]
steps.sort(key=lambda p: order.index(p))

print(dist(steps))
