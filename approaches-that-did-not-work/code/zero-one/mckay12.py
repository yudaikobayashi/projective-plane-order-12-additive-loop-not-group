# 5 MOLS of order 12 (SageMath database MOLS_12_5, found by B. McKay): the 7-net and all subnets.
# F_3- and F_2-ranks of all 127 subnets, special triples, transversals of the 7-net and of its 6-subnets.
# One thread, about a minute.
import sys, itertools, time
import numpy as np
from lib import rank_mod
M = """
abcdefghijkl abcdefghijkl abcdefghijkl abcdefghijkl abcdefghijkl
badcfehgjilk ghefklijcdab dcbahgfelkji jilkbadcfehg klijcdabghef
cdabghefklij efghijklabcd lkjidcbahgfe ijklabcdefgh fehgjilkbadc
dcbahgfelkji cdabghefklij ghefklijcdab badcfehgjilk hgfelkjidcba
ijklabcdefgh klijcdabghef efghijklabcd fehgjilkbadc jilkbadcfehg
jilkbadcfehg fehgjilkbadc hgfelkjidcba dcbahgfelkji lkjidcbahgfe
klijcdabghef hgfelkjidcba jilkbadcfehg cdabghefklij dcbahgfelkji
lkjidcbahgfe ijklabcdefgh badcfehgjilk efghijklabcd ghefklijcdab
efghijklabcd jilkbadcfehg fehgjilkbadc lkjidcbahgfe cdabghefklij
fehgjilkbadc dcbahgfelkji cdabghefklij ghefklijcdab badcfehgjilk
ghefklijcdab badcfehgjilk klijcdabghef hgfelkjidcba ijklabcdefgh
hgfelkjidcba lkjidcbahgfe ijklabcdefgh klijcdabghef efghijklabcd
"""
n = 12
rows = [l.split() for l in M.strip().splitlines()]
sq = [np.array([[ord(ch) - 97 for ch in rows[r][k]] for r in range(n)]) for k in range(5)]
R, C = np.meshgrid(np.arange(n), np.arange(n), indexing='ij')
cls = [R, C] + sq           # class 0: rows, class 1: columns, classes 2..6: the squares
k = len(cls)
for a in range(k):
    for b in range(a):
        assert len(set((cls[a] * n + cls[b]).ravel().tolist())) == n * n
print('7-net of order 12: orthogonality verified')
def inc(sub):
    A = np.zeros((n * n, len(sub) * n), dtype=np.int64)
    for c, i in enumerate(sub):
        A[np.arange(n * n), c * n + cls[i].ravel()] = 1
    return A
d = {}
for p in (3, 2):
    for s in range(1, k + 1):
        for sub in itertools.combinations(range(k), s):
            d[(p, sub)] = s * n - rank_mod(inc(sub), p)
    print('p =', p)
    for s in range(1, k + 1):
        vals = sorted(set(d[(p, sub)] for sub in itertools.combinations(range(k), s)))
        print('  size', s, ' dim N values', vals, ' ranks', [s * n - v for v in vals], ' constants only =', s - 1)
    print('  special triples (dim N = 3):', [sub for sub in itertools.combinations(range(k), 3) if d[(p, sub)] > 2])
    for s in range(3, k + 1):
        ex = [(sub, d[(p, sub)]) for sub in itertools.combinations(range(k), s) if d[(p, sub)] > s - 1]
        print('  size', s, 'subnets with a non-constant relation:', len(ex), ex[:8])
# stages
p = 3; viol = 0
for s in range(2, k + 1):
    for sub in itertools.combinations(range(k), s):
        for i in sub:
            rest = tuple(j for j in sub if j != i)
            if d[(p, sub)] - d[(p, rest)] > s - 1: viol += 1
print('violations of the stage inequalities (p = 3):', viol)
# transversals
def transversals(sub, limit=10**7):
    labs = [cls[i].ravel().tolist() for i in sub]
    base = labs[0]; others = labs[1:]
    lines = [[pt for pt in range(n * n) if base[pt] == a] for a in range(n)]
    res = []; used = [0] * len(others); cur = []
    def rec(a):
        if a == n:
            res.append(tuple(cur)); return
        for pt in lines[a]:
            ok = True
            for j, L in enumerate(others):
                if used[j] >> L[pt] & 1: ok = False; break
            if not ok: continue
            for j, L in enumerate(others): used[j] |= 1 << L[pt]
            cur.append(pt)
            rec(a + 1)
            cur.pop()
            for j, L in enumerate(others): used[j] ^= 1 << L[pt]
    rec(0)
    return res
t0 = time.time()
T7 = transversals(tuple(range(k)))
print('transversals of the 7-net:', len(T7), ' time', round(time.time() - t0, 1))
for omit in range(k):
    sub = tuple(j for j in range(k) if j != omit)
    t0 = time.time()
    T = transversals(sub)
    isline = sum(1 for t in T if len(set(cls[omit].ravel()[list(t)].tolist())) == 1)
    print('6-subnet without class', omit, ': transversals', len(T), ' of which lines of the omitted class', isline, ' time', round(time.time() - t0, 1), flush=True)
