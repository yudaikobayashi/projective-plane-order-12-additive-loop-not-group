# Desargues as agreement of two bijections.  Fix O, lines l1,l2,l3 through O, triangle A1A2A3 (A_i on l_i), B1 on l1, B2 on l2.
# For B3 on l3 other than O, A3, l3^B1B2 (7 values): f(B3) = A2A3 ^ B2B3,  g(B3) = A2A3 ^ (P12 P13), P13 = A1A3 ^ B1B3.
# c = number of B3 with f = g.   random-bijection null: E c = 1, Poisson-like.  Desarguesian: c = 7.
import numpy as np
from planes9 import all_planes, tables
rng = np.random.default_rng(3)
S = 300000
P = all_planes(); N, k = 91, 10
for name, lines in P.items():
    join, meet, inc = tables(lines, N)
    L = np.array([sorted(l) for l in lines]); D = np.array([[j for j in range(N) if inc[p, j]] for p in range(N)])
    O = rng.integers(0, N, S)
    li = np.argsort(rng.random((S, k)), axis=1)[:, :3]
    l = D[O[:, None], li]
    def pick(i):
        return L[l[:, i], rng.integers(0, k, S)]
    A1, A2, A3, B1, B2 = pick(0), pick(1), pick(2), pick(0), pick(1)
    ok = (A1 != O) & (A2 != O) & (A3 != O) & (B1 != O) & (B2 != O) & (A1 != B1) & (A2 != B2)
    O, A1, A2, A3, B1, B2, l = O[ok], A1[ok], A2[ok], A3[ok], B1[ok], B2[ok], l[ok]
    a12, a13, a23, b12 = join[A1, A2], join[A1, A3], join[A2, A3], join[B1, B2]
    nc = a12 != a13
    P12 = meet[a12, b12]; X = meet[l[:, 2], b12]
    c = np.zeros(len(O), dtype=int); m = np.zeros(len(O), dtype=int)
    for t in range(k):
        B3 = L[l[:, 2], t]
        good = (B3 != O) & (B3 != A3) & (B3 != X)
        B3s = np.where(good, B3, A1)  # dummy
        f = meet[a23, join[B2, B3s]]
        P13 = meet[a13, join[B1, B3s]]
        g = meet[a23, join[P12, P13]]
        c += good & (f == g); m += good
    c = c[(m == 7) & nc]
    h = np.bincount(c, minlength=8) / len(c)
    print("%-9s n=%d  mean c = %.3f  P(c=j), j=0..7: %s" % (name, len(c), c.mean(), np.round(h, 4).tolist()), flush=True)
import math
print("null (derangement-type, 7 points): mean 1, P(c=j) ~", [round(math.exp(-1)/math.factorial(j),4) for j in range(8)])
