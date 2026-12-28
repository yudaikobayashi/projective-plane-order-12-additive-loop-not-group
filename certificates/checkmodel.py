"""Decode a SAT model of gen.py's CNF and verify, independently of the CNF,
that the Cayley table L plus the decoded squares form n-1 MOLS (an affine plane)."""
import sys, itertools
sys.path.insert(0, '.')
from gen import GROUPS
g, sol = sys.argv[1], sys.argv[2]
T = GROUPS[g](); n = len(T); K = n - 2
true = set()
for line in open(sol):
    if line.startswith('v'):
        true.update(int(v) for v in line.split()[1:] if int(v) > 0)
# m variables are numbered first: var = 1 + ((t*n*n + cell)*n + s)
M = [[[None]*n for _ in range(n)] for _ in range(K)]
for t in range(K):
    for x in range(n):
        for y in range(n):
            ss = [s for s in range(n) if 1 + ((t*n*n + x*n + y)*n + s) in true]
            assert len(ss) == 1; M[t][x][y] = ss[0]
sq = [T] + M
rows = [[x for y in range(n)] for x in range(n)]
for A in sq:
    for x in range(n): assert sorted(A[x]) == list(range(n))
    for y in range(n): assert sorted(A[x][y] for x in range(n)) == list(range(n))
for A, B in itertools.combinations(sq, 2):
    assert len({(A[x][y], B[x][y]) for x in range(n) for y in range(n)}) == n*n
print(g, "OK:", len(sq), "MOLS of order", n, "(affine plane containing the Cayley 3-net)")
