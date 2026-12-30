# weight 15 (dual form: complete 6-arc in a plane of order 10) as an S6-symmetric packing problem.
# Objects: arc points 0..5; duads (15) = secants; matchings (15) = points on 3 secants;
# hexagons (60 six-cycles of K6) = passants.  Each duad e carries 6 "1-points"; a 1-point on e is a set of
# 6 hexagons avoiding e (36 hexagons avoid e).  Conditions (packing part only):
#  (P1) two hexagons sharing a perfect matching already meet in a matching point -> never together in a 1-point
#  (P2) two hexagons are together in at most one 1-point (over all duads)
# full plane also needs: every pair not sharing a matching is together exactly once (covering).
import itertools, sys
from itertools import combinations

V = range(6)
duads = list(combinations(V, 2))
didx = {d: i for i, d in enumerate(duads)}

def hexagons():
    res = set()
    for p in itertools.permutations(range(1, 6)):
        cyc = (0,) + p
        edges = frozenset(tuple(sorted((cyc[i], cyc[(i + 1) % 6]))) for i in range(6))
        res.add(edges)
    return sorted(res, key=lambda s: sorted(s))

HEX = hexagons()
assert len(HEX) == 60

def matchings_of(h):
    # the two perfect matchings of a hexagon
    es = sorted(h)
    out = []
    for m in combinations(es, 3):
        if len(set(sum(m, ()))) == 6:
            out.append(frozenset(m))
    assert len(out) == 2
    return out

HM = [matchings_of(h) for h in HEX]
share = [[bool(set(HM[i]) & set(HM[j])) for j in range(60)] for i in range(60)]
avoid = {e: [i for i, h in enumerate(HEX) if e not in h] for e in duads}
for e in duads:
    assert len(avoid[e]) == 36

def count_one(e, limit=None):
    """number of partitions of avoid[e] into 6 cliques of size 6 (no two sharing a matching)"""
    hs = avoid[e]
    n = len(hs)
    ok = [[not share[hs[a]][hs[b]] for b in range(n)] for a in range(n)]
    sols = []
    used = [False] * n
    cur = []

    def rec():
        # first unused
        try:
            a = used.index(False)
        except ValueError:
            sols.append([tuple(c) for c in cur])
            return
        cand = [b for b in range(a + 1, n) if not used[b] and ok[a][b]]
        used[a] = True
        # choose 5 from cand forming clique
        def ext(cl, start):
            if len(cl) == 6:
                for b in cl[1:]:
                    used[b] = True
                cur.append([hs[x] for x in cl])
                rec()
                cur.pop()
                for b in cl[1:]:
                    used[b] = False
                return
            for k in range(start, len(cand)):
                b = cand[k]
                if all(ok[b][c] for c in cl):
                    cl.append(b)
                    ext(cl, k + 1)
                    cl.pop()
        ext([a], 0)
        used[a] = False

    rec()
    return sols

if __name__ == "__main__":
    import pickle, time
    t = time.time()
    s = count_one((0, 1))
    print("N1 =", len(s), "time", time.time() - t)
    pickle.dump(s, open("w15_N1.pkl", "wb"))
