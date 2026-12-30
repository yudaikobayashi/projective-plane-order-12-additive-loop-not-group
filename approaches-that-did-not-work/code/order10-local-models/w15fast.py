# fast exact counter for W15: precomputed compatibility matrices for the two canonical pairs (01,02), (01,23),
# transported by S6.  usage: python w15fast.py kmin kmax cut_log10
import itertools, sys, os, time, math
import numpy as np
from itertools import combinations
from w15b import perm_hex, transport, S01
from w15count import masks
from w15sat import classes

NS = len(S01)
key = lambda cls: frozenset(frozenset(c) for c in cls)
IDX = {key(s): i for i, s in enumerate(S01)}

def compat_matrix(c, fn):
    if os.path.exists(fn):
        return np.load(fn)
    M0, Mc = masks((0, 1)), masks(c)
    out = np.zeros((NS, (NS + 7) // 8), dtype=np.uint8)
    for i in range(NS):
        out[i] = np.packbits(~np.any(Mc & M0[i], axis=1))
    np.save(fn, out)
    return out

CA = compat_matrix((0, 2), "C_adj.npy")
CD = compat_matrix((2, 3), "C_disj.npy")

_pcache = {}
def idxperm(h):
    # h in Stab{0,1} (tuple perm): index permutation i -> index of h(S01[i])
    if h not in _pcache:
        ph = perm_hex(h)
        _pcache[h] = np.array([IDX[frozenset(frozenset(ph[x] for x in c) for c in s)] for s in S01], dtype=np.int32)
    return _pcache[h]

def inv(g):
    r = [0] * 6
    for i, x in enumerate(g): r[x] = i
    return tuple(r)
def mul(g, h):  # (g*h)(x) = g(h(x))
    return tuple(g[h[x]] for x in range(6))

def pair_tables(e, f):
    """returns (C, a, b): compat(i at e, j at f) = bit C[a[i]] at position b[j]"""
    if set(e) & set(f):
        s = (set(e) & set(f)).pop(); x = (set(e) - {s}).pop(); y = (set(f) - {s}).pop()
        rest = [v for v in range(6) if v not in (s, x, y)]
        g = (s, x, y) + tuple(rest)          # g: 0->s,1->x,2->y : maps 01->e, 02->f
        C, c = CA, (0, 2)
    else:
        rest = [v for v in range(6) if v not in e + f]
        g = tuple(e) + tuple(f) + tuple(rest)  # maps 01->e, 23->f
        C, c = CD, (2, 3)
    gi = inv(g)
    a = idxperm(mul(gi, transport(e)))
    b = idxperm(mul(inv(transport(c)), mul(gi, transport(f))))
    return C, a, b

def count(E):
    E = [tuple(sorted(e)) for e in E]
    k = len(E)
    T = {(s, t): pair_tables(E[s], E[t]) for s in range(k) for t in range(s + 1, k)}
    # symmetry: subgroup fixing E[0]=(0,1) and E as a set
    assert E[0] == (0, 1)
    stab = [idxperm(g) for g in itertools.permutations(range(6))
            if set(g[:2]) == {0, 1} and {tuple(sorted((g[x], g[y]))) for x, y in E} == set(E)]
    seen = np.zeros(NS, dtype=bool); reps = []
    for i in range(NS):
        if seen[i]: continue
        orb = {int(p[i]) for p in stab}
        for j in orb: seen[j] = True
        reps.append((i, len(orb)))
    total = 0
    def dfs(j, cands, mult):
        nonlocal total
        if j == k - 1:
            total += mult * len(cands[j]); return
        for i in cands[j]:
            new = list(cands); dead = False
            for t in range(j + 1, k):
                C, a, b = T[(j, t)]
                row = np.unpackbits(C[a[i]])[:NS]
                c = cands[t]
                new[t] = c[row[b[c]] == 1]
                if len(new[t]) == 0:
                    dead = True; break
            if not dead:
                dfs(j + 1, new, mult)
    allidx = np.arange(NS)
    for (i, sz) in reps:
        dfs(0, [np.array([i])] + [allidx] * (k - 1), sz)
    return total

LN1, LPA, LPD = math.log10(42496), math.log10(47785618 / 42496**2), math.log10(645248 / 42496**2)
def order(E):
    # greedy order minimizing the largest predicted prefix count; then relabel so that the first edge is (0,1)
    best = None
    for start in E:
        out = [start]; rest = [e for e in E if e != start]; cur = LN1; worst = cur
        while rest:
            def inc(e):
                return LN1 + sum(LPA if set(e) & set(f) else LPD for f in out)
            e = min(rest, key=inc); cur += inc(e); worst = max(worst, cur)
            out.append(e); rest.remove(e)
        if best is None or worst < best[0]:
            best = (worst, out)
    worst, out = best
    s0 = out[0]; others = [v for v in range(6) if v not in s0]
    m = {s0[0]: 0, s0[1]: 1}
    for t, v in enumerate(others): m[v] = t + 2
    return [tuple(sorted((m[a], m[b]))) for a, b in out], worst

if __name__ == "__main__":
    N1 = NS; PA = 47785618 / N1**2; PD = 645248 / N1**2
    kmin, kmax, cut = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    for k in range(kmin, kmax + 1):
        for E in classes(k):
            a = sum(1 for e, f in combinations(E, 2) if set(e) & set(f)); d = k*(k-1)//2 - a
            pred = k*math.log10(N1) + a*math.log10(PA) + d*math.log10(PD)
            if pred > cut: continue
            Eo, worst = order(E)
            if worst > float(sys.argv[4]): continue
            t = time.time(); L = count(Eo)
            line = f"k={k} E={Eo} adj={a} disj={d} pred_log10={pred:.2f} count={L} log10={math.log10(L) if L else float('-inf'):.2f} time={time.time()-t:.0f}"
            print(line, flush=True); open("w15fast_results.txt", "a").write(line + "\n")
