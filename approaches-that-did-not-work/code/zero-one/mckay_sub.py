# McKay's 5 MOLS of order 12: (1) the net is a difference-matrix net (central translations, centre class 0 = rows);
# (2) subnets that do not contain class 0: transversals, and the largest set of transversals through a point meeting pairwise only there.
import sys, itertools, time
import numpy as np
exec(open('mckay12.py').read().split("for a in range(k):")[0])   # data only
perms = set()
for s in sq:
    for r in range(n): perms.add(tuple(s[r].tolist()))
perms = sorted(perms)
comp = lambda a, b: tuple(a[b[i]] for i in range(n))
closed = all(comp(a, b) in perms for a in perms for b in perms)
abel = all(comp(a, b) == comp(b, a) for a in perms for b in perms)
def order(a):
    e = tuple(range(n)); q = a; o = 1
    while q != e: q = comp(q, a); o += 1
    return o
print('distinct row permutations of the 5 squares:', len(perms), ' closed:', closed, ' abelian:', abel, ' element orders:', sorted(order(a) for a in perms))
print('regular:', all(len(set(a[i] for a in perms)) == n for i in range(n)))
def transversals(sub, cap=3 * 10**6):
    labs = [cls[i].ravel().tolist() for i in sub]
    base = labs[0]; others = labs[1:]
    lines = [[pt for pt in range(n * n) if base[pt] == a] for a in range(n)]
    res = []; used = [0] * len(others); cur = []
    def rec(a):
        if len(res) >= cap: return
        if a == n:
            res.append(frozenset(cur)); return
        for pt in lines[a]:
            if any(used[j] >> L[pt] & 1 for j, L in enumerate(others)): continue
            for j, L in enumerate(others): used[j] |= 1 << L[pt]
            cur.append(pt); rec(a + 1); cur.pop()
            for j, L in enumerate(others): used[j] ^= 1 << L[pt]
    rec(0)
    return res
def maxclique(vs, nb):
    best = [0]
    def rec(size, cand):
        if size > best[0]: best[0] = size
        while cand:
            if size + len(cand) <= best[0]: return
            v = cand.pop()
            rec(size + 1, [u for u in cand if u in nb[v]])
    rec(0, list(vs))
    return best[0]
import sys as _s
WITH0 = len(_s.argv) > 1   # argument given: the 4-subnets that contain the centre class 0 (cross-check of dmpoint.py)
for s in ((4,) if WITH0 else (6, 5, 4)):
    for sub in ([(0,) + c for c in itertools.combinations(range(1, 7), 3)] if WITH0 else itertools.combinations(range(1, 7), s)):
        t0 = time.time()
        T = transversals(sub)
        if len(T) >= 3 * 10**6: print(sub, 'more than 3e6 transversals, skipped'); continue
        need = 13 - s
        cl = []
        for r in range(n):          # points (r, 0): representatives under the central translations
            P = r * n
            TP = [t for t in T if P in t]
            nb = {i: set() for i in range(len(TP))}
            for i in range(len(TP)):
                for j in range(i):
                    if len(TP[i] & TP[j]) == 1: nb[i].add(j); nb[j].add(i)
            cl.append(maxclique(range(len(TP)), nb))
        nonline = sum(1 for t in T if len(set(p // n for p in t)) > 1)
        print('subnet', sub, 'transversals', len(T), '(not lines of class 0:', nonline, ')  max pairwise-once sets through (r,0):', cl, ' needed', need, ' time', round(time.time() - t0, 1), flush=True)
