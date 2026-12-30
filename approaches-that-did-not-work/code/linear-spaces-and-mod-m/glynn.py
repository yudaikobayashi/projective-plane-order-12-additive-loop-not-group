# Glynn's algorithm (Kaplan et al. arXiv:1612.05246, Lemma 3.9 / Alg. 3.10) for ALL linear spaces on <= K points.
# Output: for every isomorphism class T of linear spaces on k <= K points, the number A_T of ordered k-tuples
# of points of a projective plane of order q that strongly realize a fixed labelled T, as
#   A_T = poly(q) + sum_s poly_s(q) * U_s,   U_s = labelled strong count of superfiguration s (= |Aut s| * #copies).
# Usage: python glynn.py K   -> writes glynn_K.pkl
import sys, pickle, itertools, time
from collections import defaultdict

K = int(sys.argv[1]) if len(sys.argv) > 1 else 8

# ---------- polynomials: dict var -> list of int coeffs (low degree first); var '1' = constant part ----------
def padd(a, b, s=1):
    r = list(a) + [0] * max(0, len(b) - len(a))
    for i, c in enumerate(b): r[i] += s * c
    while r and r[-1] == 0: r.pop()
    return r
def pmul(a, b):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r
def eadd(E, F, mult=[1]):
    for v, p in F.items():
        t = pmul(p, mult)
        r = padd(E.get(v, []), t)
        if r: E[v] = r
        elif v in E: del E[v]
def peval(p, q):
    r = 0
    for c in reversed(p): r = r * q + c
    return r

# ---------- linear spaces: tuple of full-line bitmasks (>=3 points), on k points ----------
def bits(m):
    r = []; i = 0
    while m:
        if m & 1: r.append(i)
        m >>= 1; i += 1
    return r
def lp_table(k, lines):
    # lp[a][b] = mask of the line through a,b (full line, or the pair)
    lp = [[0] * k for _ in range(k)]
    for a in range(k):
        for b in range(k):
            if a != b: lp[a][b] = (1 << a) | (1 << b)
    for L in lines:
        pts = bits(L)
        for a in pts:
            for b in pts:
                if a != b: lp[a][b] = L
    return lp
def invariant(k, lines):
    per = [[] for _ in range(k)]
    for L in lines:
        s = bin(L).count('1')
        for a in bits(L): per[a].append(s)
    return tuple(sorted(tuple(sorted(x)) for x in per))

def weak_maps(k, flines, lp, order=None, active=None):
    """yield all bijections pi (list) of [k] such that each line of f maps into a line of the target (lp table)."""
    fl = [bits(L) for L in flines]
    if order is None:
        # order points: those on many lines first
        deg = [0] * k
        for pts in fl:
            for a in pts: deg[a] += 1
        order = sorted(range(k), key=lambda a: -deg[a])
        if active is not None:
            order = [a for a in order if a in active]
    pos = {a: i for i, a in enumerate(order)}
    # for each point, constraints: lines of f containing it, with earlier points
    chk = [[] for _ in range(k)]
    for pts in fl:
        ps = sorted(pts, key=lambda a: pos[a])
        for j in range(2, len(ps)):
            chk[ps[j]].append((ps[0], ps[1]))
    pi = [-1] * k
    used = [False] * k
    kk = len(order)
    def rec(i):
        if i == kk:
            yield pi
            return
        a = order[i]
        for x in range(k):
            if used[x]: continue
            ok = True
            for (b, c) in chk[a]:
                if not (lp[pi[b]][pi[c]] >> x) & 1:
                    ok = False; break
            if ok:
                pi[a] = x; used[x] = True
                yield from rec(i + 1)
                used[x] = False; pi[a] = -1
    yield from rec(0)

FACT = [1]
for _i in range(1, 20): FACT.append(FACT[-1] * _i)
def count_weak(k, flines, lp):
    act = set()
    for L in flines: act.update(bits(L))
    c = 0
    for _ in weak_maps(k, flines, lp, active=act): c += 1
    return c * FACT[k - len(act)]

class Cls:
    pass

def classify(k, prev):
    """prev: list of Cls on k-1 points -> list of Cls on k points"""
    if k == 1:
        c = Cls(); c.k = 1; c.lines = (); return [c]
    byinv = defaultdict(list)
    out = []
    for P in prev:
        km = k - 1
        lp = lp_table(km, P.lines)
        cand = set()
        for a in range(km):
            for b in range(a + 1, km):
                cand.add(lp[a][b])
        cand = sorted(cand)
        # choose sets of pairwise disjoint lines
        res = []
        def rec(i, usedmask, chosen):
            if i == len(cand):
                res.append(tuple(chosen)); return
            rec(i + 1, usedmask, chosen)
            if not (cand[i] & usedmask):
                chosen.append(cand[i]); rec(i + 1, usedmask | cand[i], chosen); chosen.pop()
        rec(0, 0, [])
        for chosen in res:
            cs = set(chosen)
            lines = [L for L in P.lines if L not in cs] + [L | (1 << km) for L in chosen]
            lines = tuple(sorted(lines))
            inv = (len(lines), invariant(k, lines))
            found = False
            nl = len(lines)
            for C in byinv[inv]:
                for _ in weak_maps(k, lines, C.lp):
                    found = True; break
                if found: break
            if not found:
                C = Cls(); C.k = k; C.lines = lines; C.lp = lp_table(k, lines); C.inv = inv
                byinv[inv].append(C); out.append(C)
    return out

def is_iso_class(k, lines, classes_by_inv):
    inv = (len(lines), invariant(k, lines))
    for C in classes_by_inv[inv]:
        for _ in weak_maps(k, lines, C.lp):
            return C
    raise RuntimeError("class not found")

def main():
    t0 = time.time()
    N_poly = [1, 1, 1]  # q^2+q+1
    allcls = {}
    prev = None
    for k in range(1, K + 1):
        cl = classify(k, prev)
        for i, C in enumerate(cl):
            C.id = (k, i)
            C.lp = lp_table(k, C.lines)
            C.inv = (len(C.lines), invariant(k, C.lines))
            C.aut = count_weak(k, C.lines, C.lp)
            deg = [0] * k
            for L in C.lines:
                for a in bits(L): deg[a] += 1
            C.deg = deg
            C.superfig = (k >= 1 and min(deg) >= 3)
        allcls[k] = cl
        byinv = defaultdict(list)
        for C in cl: byinv[C.inv].append(C)
        print(f"k={k}: {len(cl)} classes, superfigurations {sum(C.superfig for C in cl)}, t={time.time()-t0:.1f}s", flush=True)
        # ---- strong counts ----
        if k == 1:
            cl[0].A = {'1': list(N_poly)}
        else:
            # order classes from most collinear to least: process f after all g > f.  g > f (after relabelling) implies
            # g has more collinear triples. Sort by number of collinear triples descending.
            def ntrip(C):
                return sum(len(bits(L)) * (len(bits(L)) - 1) * (len(bits(L)) - 2) // 6 for L in C.lines)
            order = sorted(cl, key=lambda C: -ntrip(C))
            pcl = allcls[k - 1]
            for C in order:
                if C.superfig:
                    C.A = {('U', C.id): [1]}
                    continue
                # ---- B_f via removing a point p of index <= 2
                cands = [a for a in range(k) if C.deg[a] <= 2]
                p = max(cands, key=lambda a: C.deg[a])
                # relabel: points other than p -> 0..k-2
                others = [a for a in range(k) if a != p]
                idx = {a: i for i, a in enumerate(others)}
                def remap(mask):
                    m = 0
                    for a in bits(mask):
                        if a != p: m |= 1 << idx[a]
                    return m
                fprime = tuple(remap(L) for L in C.lines if bin(remap(L)).count('1') >= 3)
                Lp = [remap(L) for L in C.lines if (L >> p) & 1]  # L' sets (size >= 2)
                B = {}
                ACT = set()
                for L in fprime: ACT.update(bits(L))
                for L in Lp: ACT.update(bits(L))
                FREE = FACT[k - 1 - len(ACT)]
                for G in pcl:
                    # sum of mu over labelled g ~ G with g >= f'
                    tot = [0, 0, 0]  # polynomial in q (deg<=2) accumulated
                    cnt = 0
                    for pi in weak_maps(k - 1, fprime, G.lp, active=ACT):
                        cnt += 1
                        if len(Lp) == 0:
                            mu = [1 - (k - 1), 1, 1]
                        elif len(Lp) == 1:
                            pts = bits(Lp[0])
                            M = G.lp[pi[pts[0]]][pi[pts[1]]]
                            mu = [1 - bin(M).count('1'), 1, 0]
                        else:
                            p1 = bits(Lp[0]); p2 = bits(Lp[1])
                            M1 = G.lp[pi[p1[0]]][pi[p1[1]]]
                            M2 = G.lp[pi[p2[0]]][pi[p2[1]]]
                            if M1 == M2:
                                mu = [1 - bin(M1).count('1'), 1, 0]
                            elif M1 & M2:
                                mu = [0, 0, 0]
                            else:
                                mu = [1, 0, 0]
                        tot[0] += mu[0]; tot[1] += mu[1]; tot[2] += mu[2]
                    if cnt == 0: continue
                    tot = [t * FREE for t in tot]
                    assert all(t % G.aut == 0 for t in tot), (C.id, G.id, tot, G.aut)
                    tot = [t // G.aut for t in tot]
                    while tot and tot[-1] == 0: tot.pop()
                    if tot: eadd(B, G.A, tot)
                # ---- A_f = B_f - sum_{g > f} A_g
                A = dict((v, list(pp)) for v, pp in B.items())
                for G in cl:
                    if ntrip(G) < ntrip(C): continue
                    if G is C:
                        continue
                    if ntrip(G) == ntrip(C):
                        continue  # g >= f with same number of collinear triples means g == f
                    w = count_weak(k, C.lines, G.lp)
                    if w == 0: continue
                    assert w % G.aut == 0
                    eadd(A, G.A, [-(w // G.aut)])
                C.A = A
        prev = cl
        print(f"   counts done, t={time.time()-t0:.1f}s", flush=True)
    data = {}
    for k in allcls:
        data[k] = [dict(id=C.id, lines=C.lines, aut=C.aut, superfig=C.superfig, A=C.A) for C in allcls[k]]
    pickle.dump(data, open(f"glynn_{K}.pkl", "wb"))
    print("saved", flush=True)

if __name__ == "__main__":
    main()
