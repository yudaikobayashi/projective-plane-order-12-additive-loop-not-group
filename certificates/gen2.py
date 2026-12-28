r"""Second, structurally different CNF (transversal / exact-cover form).

Fact: with the 3 parallel classes of the Cayley net (rows, columns, L-lines) fixed, the other
lines of an affine plane are transversals of L, and a set S of transversals completes the net to
an affine plane  iff  every pair of cells that is not on a common row/column/L-line lies on
exactly one member of S.  (=>: plane axioms.  <=: then every pair of points is on exactly one
line, all lines have n points, so it is a 2-(n^2, n, 1) design = affine plane of order n.)

Variables: y[i] for each transversal i ("T_i is a line").
Clauses: for each non-collinear pair {p,q}: ALO over the transversals containing p and q,
         AMO by a sequential counter (Sinz 2005) with fresh auxiliaries.
No symmetry breaking at all.
usage: python gen2.py GROUP out.cnf    (writes out.cnf.tr: the transversal of var i on line i)
"""
import sys
from gen import GROUPS, check_group

def all_transversals(T):
    n = len(T); out = []; ys = []; usedc = set(); usedL = set()
    def rec(x):
        if x == n: out.append(tuple(ys)); return
        for y in range(n):
            if y in usedc or T[x][y] in usedL: continue
            ys.append(y); usedc.add(y); usedL.add(T[x][y])
            rec(x + 1)
            ys.pop(); usedc.discard(y); usedL.discard(T[x][y])
    rec(0); return out

def main():
    g, out = sys.argv[1], sys.argv[2]
    T = GROUPS[g](); check_group(T); n = len(T)
    tr = all_transversals(T)
    cell = lambda x, y: x * n + y
    pairs = {}
    for i, t in enumerate(tr):
        cs = [cell(x, t[x]) for x in range(n)]
        for a in range(n):
            for b in range(a + 1, n):
                pairs.setdefault((cs[a], cs[b]), []).append(i + 1)
    # sanity: every non-collinear pair should appear as a key only if covered; check count
    def collinear(p, q):
        x1, y1 = divmod(p, n); x2, y2 = divmod(q, n)
        return x1 == x2 or y1 == y2 or T[x1][y1] == T[x2][y2]
    allpairs = [(p, q) for p in range(n * n) for q in range(p + 1, n * n) if not collinear(p, q)]
    nv = len(tr); cls = []
    for pq in allpairs:
        xs = pairs.get(pq, [])
        cls.append(list(xs))  # ALO (empty clause if no transversal covers the pair)
        k = len(xs)
        if k <= 1: continue
        s = list(range(nv + 1, nv + k)); nv += k - 1
        cls.append([-xs[0], s[0]])
        for i in range(1, k - 1):
            cls.append([-xs[i], s[i]]); cls.append([-s[i - 1], s[i]]); cls.append([-xs[i], -s[i - 1]])
        cls.append([-xs[k - 1], -s[k - 2]])
    with open(out, 'w') as f:
        f.write(f"c gen2 group {g} order {n} transversals {len(tr)}\n")
        f.write(f"p cnf {nv} {len(cls)}\n")
        for c in cls: f.write(' '.join(map(str, c)) + ' 0\n')
    with open(out + '.tr', 'w') as f:
        for t in tr: f.write(' '.join(map(str, t)) + '\n')
    print(g, 'transversals', len(tr), 'vars', nv, 'clauses', len(cls))

if __name__ == '__main__':
    main()
