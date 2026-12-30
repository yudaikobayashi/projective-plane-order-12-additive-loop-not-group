# closure rates in the four planes of order 9 (random sampling): Fano, Desargues, Pappus.
import numpy as np, sys
from planes9 import all_planes, tables
rng = np.random.default_rng(1)
S = 400000
P = all_planes()
def run(name, lines, N, k):
    join, meet, inc = tables(lines, N)
    L = np.array([sorted(l) for l in lines])            # line -> its k points
    D = np.array([[j for j in range(N) if inc[p, j]] for p in range(N)])  # point -> its k lines
    # --- Fano: 4 points no three collinear
    q = np.array([rng.choice(N, 4, replace=False) for _ in range(S)])
    a, b, c, d = q.T
    ok = ~(inc[c, join[a, b]] | inc[d, join[a, b]] | inc[d, join[a, c]] | inc[d, join[b, c]])
    a, b, c, d = a[ok], b[ok], c[ok], d[ok]
    x = meet[join[a, b], join[c, d]]; y = meet[join[a, c], join[b, d]]; z = meet[join[a, d], join[b, c]]
    fano = inc[z, join[x, y]].mean(); nf = ok.sum()
    # --- Desargues: centre O, three lines through O, two points on each
    O = rng.integers(0, N, S)
    li = np.array([rng.choice(k, 3, replace=False) for _ in range(S)])
    l = D[O[:, None], li]                                 # S x 3 lines through O
    A = np.zeros((S, 3), dtype=int); B = np.zeros((S, 3), dtype=int)
    for i in range(3):
        while True:
            pa = L[l[:, i], rng.integers(0, k, S)]; pb = L[l[:, i], rng.integers(0, k, S)]
            bad = (pa == O) | (pb == O) | (pa == pb)
            if i == 0 and 'A0' not in dir(): pass
            A[:, i] = np.where(bad, -1, pa); B[:, i] = np.where(bad, -1, pb)
            break
    ok = (A >= 0).all(1) & (B >= 0).all(1)
    A = A[ok]; B = B[ok]
    p12 = meet[join[A[:, 0], A[:, 1]], join[B[:, 0], B[:, 1]]]
    p13 = meet[join[A[:, 0], A[:, 2]], join[B[:, 0], B[:, 2]]]
    p23 = meet[join[A[:, 1], A[:, 2]], join[B[:, 1], B[:, 2]]]
    des = inc[p23, join[p12, p13]].mean(); nd = ok.sum()
    # --- Pappus: two lines, three points on each (off the intersection)
    l1 = rng.integers(0, N, S); l2 = rng.integers(0, N, S)
    ok = l1 != l2
    l1 = l1[ok]; l2 = l2[ok]; X = meet[l1, l2]; s = len(l1)
    def three(lv):
        out = np.zeros((s, 3), dtype=int); good = np.ones(s, dtype=bool)
        idx = np.array([rng.choice(k, 3, replace=False) for _ in range(s)])
        out = L[lv[:, None], idx]
        good = (out != X[:, None]).all(1)
        return out, good
    A, ga = three(l1); B, gb = three(l2)
    g = ga & gb; A = A[g]; B = B[g]
    r12 = meet[join[A[:, 0], B[:, 1]], join[A[:, 1], B[:, 0]]]
    r13 = meet[join[A[:, 0], B[:, 2]], join[A[:, 2], B[:, 0]]]
    r23 = meet[join[A[:, 1], B[:, 2]], join[A[:, 2], B[:, 1]]]
    pap = inc[r23, join[r12, r13]].mean(); npp = g.sum()
    print("%-9s Fano %.4f (n=%d)  Desargues %.4f (n=%d)  Pappus %.4f (n=%d)" % (name, fano, nf, des, nd, pap, npp), flush=True)
for name, lines in P.items():
    run(name, lines, 91, 10)
