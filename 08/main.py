import fileinput
from math import ceil, sqrt
from time import perf_counter

start = perf_counter()

seed: list[str]
pass_start: int
pass_len: int

for line in fileinput.input():
    match line.strip().split(': '):
        case ['Seed', s]:
            seed = list(s)
        case ['Password start', ps]:
            pass_start = int(ps)
        case ['Password length', pl]:
            pass_len = int(pl)

seed_len = len(seed)

def trace_char(pos: int) -> str:
    if pos < seed_len:
        return seed[pos]

    # number of steps to get to pos
    n_steps = ceil( ( sqrt(8 * (pos - seed_len + 1) + 1) - 1 ) / 2 )

    # length of string after n_steps
    str_len = seed_len + n_steps * (n_steps + 1) // 2

    # position of the symbol from the end of string
    rev_pos = str_len - pos - 1

    return trace_char(n_steps + rev_pos - 1)

for start_char in [pass_start, pass_start + 100_000_000_000_000]:
    s = ''
    for i in range(pass_len):
        s += trace_char(start_char + i - 1)
    print(s)

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
