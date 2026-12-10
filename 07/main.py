import fileinput
from time import perf_counter

start = perf_counter()

type Equation = tuple[dict[str, float], tuple[float, float]]
type Matrix = list[tuple[list[float], tuple[float, float]]]

eqs: list[Equation] = []

for line in fileinput.input():
    match line.strip().replace(',', ' ').split(' '):
        case [c, 'is', 'between', a, 'and', b]:
            eqs.append(( {a: 1, b: 1, c: -2}, (0, 0) ))

        case [a, 'is', dx, dy, 'from', b]:
            eqs.append(({ a: 1, b: -1 }, (float(dx), float(dy))))

        case [a, 'is', 'at', x, y]:
            eqs.append(({a: 1}, (float(x), float(y))))

def subsystem(eqs: list[Equation], var_name: str) -> tuple[Matrix, list[str]]:
    vars_set = set()
    stack = [var_name]
    eq_indexes = set()

    # find subset of variables that make a system with var_name
    while stack:
        var = stack.pop()
        vars_set.add(var)
        for j, eq in enumerate(eqs):
            eq_vars = eq[0].keys()
            if var not in eq_vars:
                continue
            for eq_var in eq_vars:
                if eq_var not in vars_set:
                    vars_set.add(eq_var)
                    stack.append(eq_var)
            eq_indexes.add(j)
    
    vars = list(vars_set)
    vars.sort()
    
    sub_eqs = [eq for j,eq in enumerate(eqs) if j in eq_indexes]

    m: Matrix = [
        ([eq[0].get(var, 0) for var in vars], eq[1])
        for eq in sub_eqs
    ]

    return (m, vars)

def solve(m: Matrix, vars: list[str], var_name: str) -> tuple[float, float]|None:
    pivot_rows: set[int] = set()
    
    for i in range(len(vars)):
        # find pivot row
        pj = next(
            (j for j, row in enumerate(m) if row[0][i] != 0 and j not in pivot_rows),
            None
        )
        if pj is None:
            continue
            
        pivot_rows.add(pj)
        prow = m[pj]
        pk = prow[0][i]
        
        # normalize pivot row
        m[pj] = prow = (
            [k / pk for k in prow[0]],
            (prow[1][0] / pk, prow[1][1] / pk)
        )

        # subtract pivot row from other rows
        for j, row in enumerate(m):
            if j == pj:
                continue
            if (k := row[0][i]) != 0:
                m[j] = (
                    [kk - k * prow[0][ii] for ii, kk in enumerate(row[0])],
                    (row[1][0] - k * prow[1][0], row[1][1] - k * prow[1][1])
                )

    # find equation with only var_name
    var_index = vars.index(var_name)
    for row in m:
        if row[0][var_index] != 0 and sum(k != 0 for k in row[0]) == 1:
            return row[1]

for var_name in ['SHOVEL', 'X']:
    m, vars = subsystem(eqs, var_name)
    print(var_name, solve(m, vars, var_name))

exec_time = (perf_counter() - start) * 1000
print(f"{exec_time:.1f}ms")
