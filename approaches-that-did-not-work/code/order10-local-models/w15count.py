# exact number of solutions of the packing problem W15 for a list of duads (ordered), by DFS with forward checking.
# usage: python w15count.py "01 23 45" ...   each argument = one graph
import pickle, sys, itertools, time, math
import numpy as np
from itertools import combinations
from w15 import HEX, duads, share, avoid
from w15b import perm_hex, transport, S01

W = 57
def mask_arr(sol, ph):
    a = np.zeros(W, dtype=np.uint64)
    for cl in sol:
        cl = sorted(ph[x] for x in cl)
        for x, y in combinations(cl, 2):
            b = x * 60 + y
            a[b >> 6] |= np.uint64(1 << (b & 63))
    return a

_cache = {}
def masks(e):
    if e not in _cache:
        ph = perm_hex(transport(e))
        _cache[e] = np.array([mask_arr(s, ph) for s in S01])
    return _cache[e]

def orbit_reps(E):
    # orbits of S01 under the subgroup of S6 fixing duad {0,1} and the edge set E
    key = lambda sol: frozenset(frozenset(c) for c in sol)
    idx = {key(s): i for i, s in enumerate(S01)}
    stab = []
    for g in itertools.permutations(range(6)):
        if set(g[:2]) == {0, 1} and {tuple(sorted((g[a], g[b]))) for a, b in E} == set(E):
            stab.append(perm_hex(g))
    seen = np.zeros(len(S01), dtype=bool)
    reps = []
    for i, s in enumerate(S01):
        if seen[i]: continue
        orb = set()
        for ph in stab:
            orb.add(idx[frozenset(frozenset(ph[x] for x in c) for c in s)])
        for j in orb: seen[j] = True
        reps.append((i, len(orb)))
    return reps

def count(E, verbose=False):
    E = [tuple(sorted(e)) for e in E]
    e0 = E[0]
    M = [masks(e) for e in E]
    assert e0 == (0, 1)
    reps = orbit_reps(E)
    k = len(E)
    levels = [0] * (k + 1)
    def dfs(j, cands, mult):
        # cands[j..] arrays of indices still compatible
        levels[j] += mult
        if j == k: return
        if j == k - 1:
            levels[k] += mult * len(cands[j]); return
        for i in cands[j]:
            cur = M[j][i]
            new = list(cands)
            dead = False
            for t in range(j + 1, k):
                c = cands[t]
                okm = ~np.any(M[t][c] & cur, axis=1)
                new[t] = c[okm]
                if len(new[t]) == 0:
                    dead = True; break
            if dead:
                levels[j + 1] += mult
                continue
            dfs(j + 1, new, mult)
    allidx = np.arange(len(S01))
    for (i, sz) in reps:
        cands = [None] + [allidx] * (k - 1)
        cands[0] = np.array([i])
        dfs(0, cands, sz)
    return levels[1:]

if __name__ == "__main__":
    LN, LA, LD = math.log10(42496), None, None
    for arg in sys.argv[1:]:
        E = [(int(x[0]), int(x[1])) for x in arg.split()]
        t = time.time()
        L = count(E)
        print(arg, "levels:", L, "time %.0f" % (time.time() - t), flush=True)
        open("w15count_results.txt", "a").write(f"{arg} levels={L}\n")
