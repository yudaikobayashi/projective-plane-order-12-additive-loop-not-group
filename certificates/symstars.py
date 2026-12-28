r"""Reduce O-stars modulo H = the group of net symmetries fixing the cell O = (e,e).
Generators (each is CHECKED below to map every row/column/L-line onto a row/column/L-line and to fix O):
  a(phi): (x,y) -> (phi x, phi y)        phi in Aut(G)  (found by brute force over generator images)
  s1:     (x,y) -> (y^-1, x^-1)          (rows <-> columns)
  s2:     (x,y) -> (x y, y^-1)           (rows <-> L-lines)
Lemma (hand): such a cell map h sends lines of a plane containing the net to lines of a plane
containing the net, and the O-star of P to the O-star of h(P).  So F AND S is UNSAT for all stars S
as soon as it is UNSAT for one S per H-orbit.
usage: python symstars.py GROUP F.cnf.tr STARS.txt REPS.txt
Writes REPS.txt (one star per orbit, the lexicographically smallest sorted image) and prints counts.
"""
import sys, itertools
from gen import GROUPS
g, trf, starf, out = sys.argv[1:5]
T = GROUPS[g](); n = len(T)
inv = [next(b for b in range(n) if T[a][b] == 0) for a in range(n)]
# Aut(G): brute force over all bijections is too many; build from images of a generating set.
def gens_of_group():
    S = []; H = {0}
    for a in range(n):
        if a in H: continue
        S.append(a)
        # closure
        H = {0}; frontier = [0]
        while frontier:
            x = frontier.pop()
            for s in S:
                y = T[x][s]
                if y not in H: H.add(y); frontier.append(y)
        if len(H) == n: break
    return S
gs = gens_of_group()
def extend(images):
    phi = {0: 0}; frontier = [0]
    while frontier:
        x = frontier.pop()
        for s, im in zip(gs, images):
            y = T[x][s]; z = T[phi[x]][im]
            if y in phi:
                if phi[y] != z: return None
            else:
                phi[y] = z; frontier.append(y)
    if len(set(phi.values())) != n: return None
    for a in range(n):
        for b in range(n):
            if phi[T[a][b]] != T[phi[a]][phi[b]]: return None
    return [phi[a] for a in range(n)]
auts = []
for images in itertools.product(range(n), repeat=len(gs)):
    p = extend(images)
    if p is not None: auts.append(p)
cellmaps = []
for p in auts: cellmaps.append(lambda x, y, p=p: (p[x], p[y]))
cellmaps.append(lambda x, y: (inv[y], inv[x]))
cellmaps.append(lambda x, y: (T[x][y], inv[y]))
# check each generator: permutes the set of base lines, fixes O
def lines():
    L = [frozenset((x, y) for y in range(n)) for x in range(n)]
    L += [frozenset((x, y) for x in range(n)) for y in range(n)]
    L += [frozenset((x, y) for x in range(n) for y in range(n) if T[x][y] == c) for c in range(n)]
    return set(L)
base = lines()
for h in cellmaps:
    assert h(0, 0) == (0, 0)
    assert len({h(x, y) for x in range(n) for y in range(n)}) == n * n
    assert {frozenset(h(x, y) for (x, y) in Ln) for Ln in base} == base
# generate the group H as permutations of cells
def perm_of(h): return tuple(h(c // n, c % n)[0] * n + h(c // n, c % n)[1] for c in range(n * n))
gensP = [perm_of(h) for h in cellmaps]
ident = tuple(range(n * n)); Hs = {ident}; fr = [ident]
while fr:
    p = fr.pop()
    for q in gensP:
        r = tuple(q[p[c]] for c in range(n * n))
        if r not in Hs: Hs.add(r); fr.append(r)
print(g, '|Aut G| =', len(auts), ' |H| =', len(Hs))
tr = [tuple(map(int, l.split())) for l in open(trf)]
tid = {t: i + 1 for i, t in enumerate(tr)}
def img(p, v):
    t = tr[v - 1]; cs = [p[x * n + t[x]] for x in range(n)]
    ys = [None] * n
    for c in cs: ys[c // n] = c % n
    return tid[tuple(ys)]
Hl = list(Hs)
# transversal permutation for each h (only transversals through O are needed)
thru = [i + 1 for i, t in enumerate(tr) if t[0] == 0]
tp = [{v: img(p, v) for v in thru} for p in Hl]
seen = set(); reps = []; total = 0
for line in open(starf):
    if not line.strip(): continue
    S = tuple(sorted(map(int, line.split()))); total += 1
    can = min(tuple(sorted(m[v] for v in S)) for m in tp)
    if can not in seen:
        seen.add(can); reps.append(can)
with open(out, 'w') as f:
    for r in reps: f.write(' '.join(map(str, r)) + '\n')
print('stars', total, 'orbits', len(reps))
