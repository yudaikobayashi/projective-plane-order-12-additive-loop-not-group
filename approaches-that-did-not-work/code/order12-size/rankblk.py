# rankblk.py n p kmax samples seed -- F (random 1-factorization of K_n) + k further blocks through P (SAT, hoext.py),
# then rank mod p (and mod 2) of the (secants) x (known points) incidence matrix.
# generic prediction: (n+2) + (n-1)(k+1) - k   (k relations: sums over the k+1 full secants through P are all equal to j)
import sys, random, itertools
from hoext import Model, random_1f
from pysat.solvers import Solver

def rank_mod(rows, p):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, p); rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

n, p, kmax, N, seed = map(int, sys.argv[1:6])
P, Q = n, n + 1
E14 = [(u, v) for u in range(n + 2) for v in range(u + 1, n + 2)]
idx = {e: i for i, e in enumerate(E14)}
out = open(f'rank_n{n}_p{p}.txt', 'a')
for j in range(N):
    rng = random.Random(seed * 100003 + j); F = random_1f(n, rng)
    for k in range(kmax + 1):
        cols = []
        for u in range(n + 2):                       # hyperoval points: stars
            cols.append([1 if u in e else 0 for e in E14])
        for m in F:                                  # X_i on PQ
            c = [0] * len(E14); c[idx[(P, Q)]] = 1
            for e in m: c[idx[e]] = 1
            cols.append(c)
        if k:
            M = Model(n, F, blocksP=list(range(k)))
            s = Solver(name='cadical195', bootstrap_with=M.clauses); r = s.solve(); mod = set(x for x in s.get_model() if x > 0) if r else None; s.delete()
            if not r: print(j, k, 'UNSAT'); break
            for (a, b) in M.S:
                c = [0] * len(E14); c[idx[(a, P)]] = 1; c[idx[(b, Q)]] = 1; cnt = 2
                for e in M.E:
                    if (a, b, e) in M.y and M.y[(a, b, e)] in mod: c[idx[e]] = 1; cnt += 1
                assert cnt == n // 2 + 1
                cols.append(c)
        rows = [list(r) for r in zip(*cols)]
        # sanity: every two distinct exterior columns share <= 1 secant
        rp = rank_mod(rows, p); r2 = rank_mod(rows, 2)
        pred = (n + 2) + (n - 1) * (k + 1) - k
        line = f'{j} k={k} cols={len(cols)} rank_{p}={rp} generic={pred} rank_2={r2}'
        print(line, flush=True); out.write(line + '\n'); out.flush()
