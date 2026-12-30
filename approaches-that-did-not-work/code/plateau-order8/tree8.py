# Order-8 hyperoval tree with all nodes stored, per class of 1-factorization F of K8.
# Model as ../order10-local-models/ho8.py.  Vertices 0..7 = hyperoval points other than P=8, Q=9.
# A known external point = perfect matching of K10 (frozenset of edges).
# usage: python tree8.py <class index 0..5>   -> tree8_<i>.pkl
import sys, pickle, itertools
from itertools import combinations
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../order10-local-models'))
_argv=sys.argv; sys.argv=[_argv[0]]
import ho8
sys.argv=_argv
n = 8
V = range(n)
E = ho8.E; eid = ho8.eid

def build(F):
    col = {}
    for i, m in enumerate(F):
        for e in m:
            col[eid[e]] = i
    RM = {}
    for a in V:
        for b in V:
            if a == b: continue
            lst = []
            for m in ho8.all_pm([x for x in V if x != a and x != b]):
                cs = [col[eid[e]] for e in m]
                if len(set(cs)) == len(cs):
                    mask = 0
                    for e in m: mask |= 1 << eid[e]
                    lst.append(mask)
            RM[a, b] = lst
    def blocks_at(a, prev):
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
    # nodes[k] = list of (parent index, block dict)
    nodes = [[(-1, None)]]
    for k in range(n):
        cur = []
        for pi, (pp, blk) in enumerate(nodes[k]):
            # reconstruct prev
            prev = []
            d = k; idx = pi
            while d > 0:
                par, b = nodes[d][idx]
                prev.append((d - 1, b)); idx = par; d -= 1
            prev.reverse()
            for nb in blocks_at(k, prev):
                cur.append((pi, nb))
        nodes.append(cur)
        print(k + 1, len(cur), flush=True)
        if not cur: break
    return nodes

if __name__ == "__main__":
    ci = int(sys.argv[1])
    Fs = ho8.all_F()
    cls = {}
    for F in Fs:
        cls.setdefault(ho8.inv(F), []).append(F)
    keys = sorted(cls.keys())
    key = keys[ci]
    F = cls[key][0]
    print("class", ci, {t: key.count(t) for t in set(key)}, "size", len(cls[key]), flush=True)
    nodes = build(F)
    pickle.dump({"F": F, "key": key, "nodes": nodes}, open("tree8_%d.pkl" % ci, "wb"))
