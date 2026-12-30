# hoext.py -- extension of a hyperoval secant 1-factorization F to (part of) a projective plane of order n.
# Model (notes/order-12-codes-and-scale.md): H = {P,Q} u V, |V| = n. X_c (c = color) on line PQ has matching {PQ} u F_c.
# Every other external point is Y_ab (a != b in V): matching {Pa, Qb} u M_ab, M_ab perfect matching of V-{a,b}.
import itertools, random, sys, time
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

def edges_of(n):
    return [(u, v) for u in range(n) for v in range(u + 1, n)]

def color_map(F):
    col = {}
    for c, m in enumerate(F):
        for (u, v) in m:
            col[(min(u, v), max(u, v))] = c
    return col

def check_1f(n, F):
    col = color_map(F)
    assert len(F) == n - 1 and len(col) == n * (n - 1) // 2
    for m in F:
        s = [x for e in m for x in e]
        assert sorted(s) == list(range(n))
    return True

class Model:
    def __init__(self, n, F, blocksP=None, blocksQ=None, passants=False, rainbow=True, pair=True):
        self.n = n; self.F = F; self.col = col = color_map(F)
        E = edges_of(n); self.E = E
        pool = IDPool(); self.pool = pool; cl = []
        if blocksP is None: blocksP = list(range(n))
        if blocksQ is None: blocksQ = []
        S = set((a, b) for a in blocksP for b in range(n) if b != a)
        S |= set((a, b) for b in blocksQ for a in range(n) if a != b)
        S = sorted(S); self.S = S
        y = {}
        for (a, b) in S:
            for e in E:
                if a not in e and b not in e:
                    y[(a, b, e)] = pool.id(('y', a, b, e))
        self.y = y
        def card_eq(lits, k):
            cl.extend(CardEnc.equals(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)
        def amo(lits):
            if len(lits) > 1:
                cl.extend(CardEnc.atmost(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
        Yedges = {ab: [e for e in E if ab[0] not in e and ab[1] not in e] for ab in S}
        for ab in S:
            a, b = ab
            for w in range(n):
                if w in ab: continue
                card_eq([y[(a, b, e)] for e in Yedges[ab] if w in e], 1)
            if rainbow:
                for c in range(n - 1):
                    amo([y[(a, b, e)] for e in Yedges[ab] if col[e] == c])
        # blocks: line Pa (resp. Qb) gives a 1-factorization: each edge avoiding a in exactly one M_ab
        for a in blocksP:
            for e in E:
                if a in e: continue
                card_eq([y[(a, b, e)] for b in range(n) if b != a and b not in e], 1)
        for b in blocksQ:
            for e in E:
                if b in e: continue
                card_eq([y[(a, b, e)] for a in range(n) if a != b and a not in e], 1)
        # two Y's share at most one edge of K_{n+2}
        if pair:
            for ab, cd in itertools.combinations(S, 2):
                common = [e for e in Yedges[ab] if e in set(Yedges[cd])]
                if ab[0] == cd[0] or ab[1] == cd[1]:
                    for e in common:
                        cl.append([-y[ab + (e,)], -y[cd + (e,)]])
                else:
                    ts = []
                    for e in common:
                        t = pool.id(('t', ab, cd, e)); ts.append(t)
                        cl.append([-y[ab + (e,)], -y[cd + (e,)], t])
                    amo(ts)
        if passants:
            assert set(blocksP) == set(range(n))
            h = n // 2
            p = {}
            for i in range(n - 1):
                ci = [e for e in E if col[e] == i]
                for ab in S:
                    lits = []
                    for k in range(h):
                        v = pool.id(('p', i, k, ab)); p[(i, k, ab)] = v; lits.append(v)
                        for e in ci:
                            if (ab + (e,)) in y: cl.append([-v, -y[ab + (e,)]])
                    amo(lits)
                    # avoid color i -> on some passant through X_i
                    cl.append(lits + [y[ab + (e,)] for e in ci if (ab + (e,)) in y])
                for k in range(h):
                    for v_ in range(n):
                        card_eq([p[(i, k, (v_, b))] for b in range(n) if b != v_], 1)
                        card_eq([p[(i, k, (a, v_))] for a in range(n) if a != v_], 1)
                    for e in E:
                        if col[e] == i: continue
                        qs = []
                        for ab in S:
                            if (ab + (e,)) not in y: continue
                            q = pool.id(('q', i, k, ab, e)); qs.append(q)
                            cl.append([-q, p[(i, k, ab)]]); cl.append([-q, y[ab + (e,)]])
                            cl.append([q, -p[(i, k, ab)], -y[ab + (e,)]])
                        card_eq(qs, 1)
            # passants through different X_i share at most one Y
            pas = [(i, k) for i in range(n - 1) for k in range(h)]
            for P1, P2 in itertools.combinations(pas, 2):
                if P1[0] == P2[0]: continue
                rs = []
                for ab in S:
                    r = pool.id(('r', P1, P2, ab)); rs.append(r)
                    cl.append([-p[P1 + (ab,)], -p[P2 + (ab,)], r])
                amo(rs)
            self.p = p
        self.clauses = cl

    def solve(self, solver='cadical153', assumptions=()):
        with Solver(name=solver, bootstrap_with=self.clauses) as s:
            r = s.solve(assumptions=list(assumptions))
            self.model = s.get_model() if r else None
        return r

def random_1f(n, rng):
    """random 1-factorization of K_n by randomized backtracking (biased, not uniform)."""
    E = edges_of(n)
    while True:
        rem = set(E); F = []
        ok = True
        for c in range(n - 1):
            m = random_pm(n, rem, rng)
            if m is None: ok = False; break
            F.append(m); rem -= set(m)
        if ok: return F

def random_pm(n, rem, rng, tries=200):
    adj = {v: [] for v in range(n)}
    for (u, v) in rem: adj[u].append(v); adj[v].append(u)
    for _ in range(tries):
        free = set(range(n)); m = []
        ok = True
        while free:
            v = min(free, key=lambda x: (sum(1 for w in adj[x] if w in free), rng.random()))
            nb = [w for w in adj[v] if w in free and w != v]
            if not nb: ok = False; break
            w = rng.choice(nb); m.append((min(v, w), max(v, w))); free -= {v, w}
        if ok: return m
    return None

if __name__ == '__main__':
    pass
