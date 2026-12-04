import fileinput
from time import perf_counter

start = perf_counter()

lines = [list(line.strip()) for line in fileinput.input()]

def match(chunk: list[str], pattern: list[str]) -> tuple[bool, list[str]]:
    for i, c in enumerate(chunk):
        if c == '?':
            continue
        elif pattern[i] == '?':
            pattern[i] = c
        elif c != pattern[i]:
            return (False, pattern)
    
    return (True, pattern)

def min_pattern(line: list[str]) -> int:
    for pattern_len in range(1, len(line)):
        pattern = line[:pattern_len]
        matching = True

        for off in range(pattern_len, len(line), pattern_len):
            chunk = line[off:off + pattern_len]
            matching, pattern = match(chunk, pattern)
            if not matching:
                break

        if matching:
            return pattern_len
            
    return len(line)

total = sum([min_pattern(line) for line in lines])
print(total)

single_line = [c for line in lines for c in line]
single_line_min = min_pattern(single_line)
print(single_line_min)

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
