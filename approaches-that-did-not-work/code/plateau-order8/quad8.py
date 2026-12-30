# Quadrangle (Fano) statistics on the nodes of the order-8 hyperoval tree.
# known external point = perfect matching of K10 (P=8,Q=9).
# For a 4-set abcd of hyperoval points, diagonal points = points containing {ab,cd}, {ac,bd}, {ad,bc}.
#  closed  : all three known and share a common secant
#  passant : all three known, pairwise no common secant
#  open    : three known, some pair shares a secant not through the third  (non-Fano quadrangle)
#  pend2   : exactly two known and they share a secant (third is then forced onto that secant in a Fano plane)
import pickle, sys
from itertools import combinations
from collections import Counter
P, Q = 8, 9
def E(a, b): return (a, b) if a < b else (b, a)
def unmask(m, EL):
    return [EL[i] for i in range(len(EL)) if m >> i & 1]
EL = list(combinations(range(8), 2))

def points_of(F, blocks):
    pts = []
    for m in F:
        pts.append(frozenset([E(P, Q)] + [E(*e) for e in m]))
    for a, blk in blocks:
        for b, m in blk.items():
            pts.append(frozenset([E(P, a), E(Q, b)] + unmask(m, EL)))
    return pts

def quad_stats(pts):
    d = {}
    for i, X in enumerate(pts):
        for e1, e2 in combinations(sorted(X), 2):
            q = frozenset(e1 + e2)
            d.setdefault(q, []).append(i)
    c = Counter()
    for q, lst in d.items():
        if len(lst) == 3:
            X, Y, Z = (pts[i] for i in lst)
            xy = X & Y; yz = Y & Z; xz = X & Z
            if xy and xy == yz: c["closed"] += 1
            elif not xy and not yz and not xz: c["passant"] += 1
            else: c["open"] += 1
        elif len(lst) == 2:
            X, Y = (pts[i] for i in lst)
            if X & Y: c["pend2"] += 1
            else: c["free2"] += 1
        else:
            c["one"] += 1
    return c

if __name__ == "__main__":
    for ci in range(6):
        D = pickle.load(open("tree8_%d.pkl" % ci, "rb"))
        F, key, nodes = D["F"], D["key"], D["nodes"]
        print("=== class", ci, {t: key.count(t) for t in set(key)}, "L =", [len(x) for x in nodes[1:]])
        depth = len(nodes) - 1
        # alive depth of each node = max depth of a descendant
        alive = [[k] * len(nodes[k]) for k in range(len(nodes))]
        nch = [[0] * len(nodes[k]) for k in range(len(nodes))]
        for k in range(len(nodes) - 1, 0, -1):
            for i, (par, blk) in enumerate(nodes[k]):
                alive[k - 1][par] = max(alive[k - 1][par], alive[k][i])
                nch[k - 1][par] += 1
        for k in range(len(nodes)):
            tab = Counter()
            for i in range(len(nodes[k])):
                blocks = []
                d = k; idx = i
                while d > 0:
                    par, b = nodes[d][idx]
                    blocks.append((d - 1, b)); idx = par; d -= 1
                c = quad_stats(points_of(F, blocks))
                tab[(alive[k][i], c["closed"], c["open"], c["passant"], c["pend2"], nch[k][i])] += 1
            print(" depth", k, "nodes", len(nodes[k]))
            agg = {}
            for (al, cl, op, pa, pe, nc), m in tab.items():
                agg.setdefault(al, []).append((cl, op, pa, pe, nc, m))
            for al in sorted(agg):
                rows = sorted(agg[al])
                tot = sum(r[-1] for r in rows)
                opens = Counter();
                for r in rows: opens[r[1]] += r[-1]
                print("   alive-to %d: %d nodes; open-count hist %s" % (al, tot, dict(sorted(opens.items()))))
                if len(rows) <= 12:
                    for r in rows: print("      closed %d open %d passant %d pend2 %d children %d : x%d" % r)
                else:
                    import statistics
                    print("      closed mean %.1f  open mean %.1f  passant mean %.1f pend2 mean %.1f children mean %.2f" % tuple(
                        sum(r[j] * r[-1] for r in rows) / tot for j in range(5)))
