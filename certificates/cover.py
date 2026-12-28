r"""Cover formula for the O-stars (independent of gen2's numbering except that it reuses the
transversal variable numbers 1..N so the star lists can be used as they are).
Variables: y_i for transversals T_i through O.  For each cell q off the base lines through O:
exactly one chosen T_i contains q  (ALO + sequential-counter AMO).  Plus, for each listed star S,
the clause NOT S.  UNSAT  <=>  every family of transversals through O that covers each such q
exactly once is a listed star.
usage: python cover.py GROUP F.cnf.tr STARS.txt OUT.cnf"""
import sys
from gen import GROUPS
g, trf, stars, out = sys.argv[1:5]
T = GROUPS[g](); n = len(T)
tr = [list(map(int, l.split())) for l in open(trf)]
thru = [(i + 1, t) for i, t in enumerate(tr) if t[0] == 0]
nv = len(tr); cls = []
for x in range(1, n):
    for y in range(1, n):
        if T[x][y] == 0: continue
        xs = [v for v, t in thru if t[x] == y]
        cls.append(xs[:])
        k = len(xs)
        if k > 1:
            s = list(range(nv + 1, nv + k)); nv += k - 1
            cls.append([-xs[0], s[0]])
            for i in range(1, k - 1):
                cls += [[-xs[i], s[i]], [-s[i - 1], s[i]], [-xs[i], -s[i - 1]]]
            cls.append([-xs[k - 1], -s[k - 2]])
for l in open(stars):
    if l.strip(): cls.append([-int(v) for v in l.split()])
with open(out, 'w') as f:
    f.write(f"p cnf {nv} {len(cls)}\n")
    for c in cls: f.write(' '.join(map(str, c)) + ' 0\n')
print(out, 'vars', nv, 'clauses', len(cls))
