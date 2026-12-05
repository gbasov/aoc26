import fileinput
from time import perf_counter

start = perf_counter()

btns = [x.strip('[]') for x in fileinput.input().readline().strip().split(' ')]

ops = []
for btn in btns:
    match btn:
        case 'oct':
            op = btn, lambda buf: int(format(buf, 'o'))
        case 'bksp':
            op = btn, lambda buf: buf // 10
        case _:
            match list(btn):
                case ['*', n]:
                    op = btn, lambda buf, n=int(n): buf * n
                case ['/', n]:
                    op = btn, lambda buf, n=int(n): buf // n
                case [a, '-', '>', b]:
                    op = btn, lambda buf, a=a, b=b: int(str(buf).replace(a, b))
                case _:
                    op = btn, lambda buf, n=int(btn): buf * 10 + n
    ops.append(op)

nums = {0}
max_presses = 3
stack = [(0, 0)]
while stack:
    buf, step = stack.pop()
    step += 1
    for _, op in ops:
        new_buf = op(buf)
        nums.add(new_buf)
        if step < max_presses:
            stack.append((new_buf, step))

print(sum(nums))

nums = {0}
max_num = 10_000
stack = [0]
while stack:
    buf = stack.pop()
    for _, op in ops:
        new_buf = op(buf)
        if new_buf < max_num and new_buf not in nums:
            nums.add(new_buf)
            stack.append(new_buf)

print(sum(nums))

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
