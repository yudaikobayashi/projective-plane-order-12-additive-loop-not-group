# hyperoval extension tree, order n=8 (exact) : L_k for each isomorphism class of 1-factorization F of K8.
# model as in anatomy/blk.cpp. Also records, per F, pair-independence prediction L1^k p^{k(k-1)/2}.
import itertools, sys, math, random
from itertools import combinations
n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
V = range(n)
E = list(combinations(V, 2)); eid = {e: i for i, e in enumerate(E)}

def all_pm(vs):
    vs = list(vs)
    if not vs:
        yield []
        return
    v = vs[0]
    for w in vs[1:]:
        rest = [x for x in vs if x != v and x != w]
        for m in all_pm(rest):
            yield [(v, w)] + m

PM = [m for m in all_pm(V)]

def all_F():
    # 1-factorizations with factor i containing edge (0,i+1)
    res = []
    def rec(i, used, F):
        if i == n - 1:
            res.append(list(F)); return
        for m in PM:
            if (0, i + 1) in m and not any(eid[e] in used for e in m):
                rec(i + 1, used | {eid[e] for e in m}, F + [m])
    rec(0, frozenset(), [])
    return res

def inv(F):
    # multiset of cycle types of unions of two factors + triple info
    out = []
    for A, B in combinations(F, 2):
        adj = {v: [] for v in V}
        for a, b in A + B:
            adj[a].append(b); adj[b].append(a)
        seen = set(); cyc = []
        for v in V:
            if v not in seen:
                c = 0; stack = [v]; seen.add(v)
                while stack:
                    x = stack.pop(); c += 1
                    for y in adj[x]:
                        if y not in seen:
                            seen.add(y); stack.append(y)
                cyc.append(c)
        out.append(tuple(sorted(cyc)))
    return tuple(sorted(out))

def run(F):
    col = {}
    for i, m in enumerate(F):
        for e in m:
            col[eid[e]] = i
    RM = {}
    for a in V:
        for b in V:
            if a == b: continue
            lst = []
            for m in all_pm([x for x in V if x != a and x != b]):
                cs = [col[eid[e]] for e in m]
                if len(set(cs)) == len(cs):
                    mask = 0
                    for e in m: mask |= 1 << eid[e]
                    lst.append(mask)
            RM[a, b] = lst
    def blocks_at(a, prev):
        # prev: list of (a', {b: mask}); yield dict b->mask
        bs = [b for b in V if b != a]
        res = []
        def rec(i, used, cur):
            if i == len(bs):
                res.append(dict(cur)); return
            b = bs[i]
            for m in RM[a, b]:
                if m & used: continue
                good = True
                for a2, blk in prev:
                    for b2, m2 in blk.items():
                        x = m & m2
                        if b2 == b:
                            if x: good = False; break
                        elif x & (x - 1): good = False; break
                    if not good: break
                if good:
                    cur[b] = m
                    rec(i + 1, used | m, cur)
                    del cur[b]
        rec(0, 0, {})
        return res
    L = [0] * (n + 1)
    def dfs(k, prev):
        L[k] += 1
        if k == n: return
        for blk in blocks_at(k, prev):
            dfs(k + 1, prev + [(k, blk)])
    dfs(0, [])
    return L[1:]

if __name__ == "__main__":
    Fs = all_F()
    print("number of 1-factorizations (normalized):", len(Fs))
    cls = {}
    for F in Fs:
        cls.setdefault(inv(F), []).append(F)
    print("classes by invariant:", len(cls), [len(v) for v in cls.values()])
    for key, lst in cls.items():
        F = lst[0]
        L = run(F)
        p = L[1] / L[0] ** 2 if L[0] else 0
        pred = [L[0] ** k * p ** (k * (k - 1) / 2) for k in range(1, n + 1)]
        print("cycle types:", {t: key.count(t) for t in set(key)})
        print("  L   =", L)
        print("  pred=", ["%.3g" % x for x in pred], flush=True)
