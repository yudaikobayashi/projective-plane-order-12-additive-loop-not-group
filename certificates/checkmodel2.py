"""Verify a model of gen2's CNF: chosen transversals + the 3 base classes form an affine plane."""
import sys, itertools
from gen import GROUPS
g, cnf, sol = sys.argv[1:4]
T = GROUPS[g](); n = len(T)
tr = [list(map(int, l.split())) for l in open(cnf + '.tr')]
true = set()
for l in open(sol):
    if l.startswith('v'): true.update(int(v) for v in l.split()[1:] if int(v) > 0)
lines = [[(x, t[x]) for x in range(n)] for i, t in enumerate(tr) if i + 1 in true]
for x in range(n): lines.append([(x, y) for y in range(n)])
for y in range(n): lines.append([(x, y) for x in range(n)])
for c in range(n): lines.append([(x, y) for x in range(n) for y in range(n) if T[x][y] == c])
cov = {}
for L in lines:
    for p, q in itertools.combinations(sorted(L), 2): cov[(p, q)] = cov.get((p, q), 0) + 1
assert len(lines) == n * n + n and len(cov) == (n*n)*(n*n-1)//2 and set(cov.values()) == {1}
print(g, 'OK: affine plane of order', n, 'with', len(lines), 'lines')
