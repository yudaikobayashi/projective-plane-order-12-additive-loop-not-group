# exact min of a weight count (binary search with exact feasibility), uses lpx.py
import sys, time
from lpx import build, reduce, exact_feas
from flint import fmpq
def run(n, r, zA, target, zB=(), eq=True):
    ws, EQ, GE = build(n, r, zA, zB, eq=eq)
    red = reduce(ws, EQ, GE)
    if red is None: return None
    free, expr, rows = red
    idx = {w: t for t, w in enumerate(ws)}
    # target: list of weights; minimize sum
    d = {}; c = fmpq(0)
    for w in target:
        dj, cj = expr[idx[w]]; c += cj
        for f, x in dj.items(): d[f] = d.get(f, 0) + x
    def feas(t):
        rr = rows + [({f: -x for f, x in d.items()}, c - t, 'OBJ')]
        return exact_feas(rr, len(free))[0]
    if not exact_feas(rows, len(free))[0]: return 'INFEASIBLE'
    lo, hi = fmpq(0), fmpq(1)
    if feas(fmpq(0)): return 0
    while not feas(hi): lo = hi; hi = hi * 4
    for _ in range(30):
        mid = (lo + hi) / 2
        if feas(mid): hi = mid
        else: lo = mid
    return float(lo), float(hi)
if __name__ == '__main__':
    n = int(sys.argv[1]); r = int(sys.argv[2])
    zA = [int(x) for x in sys.argv[3].split(',')] if sys.argv[3] != '-' else []
    tg = [int(x) for x in sys.argv[4].split(',')]
    eq = 'noeq' not in sys.argv
    t0 = time.time()
    print('n', n, 'r', r, 'zA', zA, 'min sum', tg, 'eq' if eq else 'noeq', '->', run(n, r, zA, tg, eq=eq), '%.0fs' % (time.time() - t0), flush=True)
