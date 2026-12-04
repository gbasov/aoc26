import fileinput
from time import perf_counter

start = perf_counter()

lines = [list(line.strip()) for line in fileinput.input()]

def min_pattern(line: list[str]) -> int:
    for pattern_len in range(1, len(line)):
        pattern_matching = True
        for i in range(pattern_len):
            pattern_symbol = '?'
            symbol_matching = True
            for j in range(i, len(line), pattern_len):
                line_symbol = line[j]
                if line_symbol == '?':
                    continue
                elif pattern_symbol == '?':
                    pattern_symbol = line_symbol
                elif pattern_symbol != line_symbol:
                    symbol_matching = False
                    break

            if not symbol_matching:
                pattern_matching = False
                break

        if pattern_matching:
            return pattern_len

    return len(line)

total = sum([min_pattern(line) for line in lines])
print(total)

single_line = [c for line in lines for c in line]
single_line_min = min_pattern(single_line)
print(single_line_min)

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
