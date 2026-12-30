# Ostrom's pigeonhole count.  P, three lines l1,l2,l3 through P, R,S off these lines (R != S).
# For X2 on l2, X2 != P, X2 not on RS: X1 = RX2 ^ l1, X3 = SX2 ^ l3, third side t = X1X3, hit = t ^ RS.
# n-1 = 8 third sides, hits avoid R,S,U1,U3 -> at most n-3 = 6 values.  K = number of coinciding pairs (= Desargues pairs).
# pigeonhole: K >= 2.  uniform-random null: E K = 28/6 = 4.67.  Desarguesian: K = 28.
import numpy as np
from planes9 import all_planes, tables
rng = np.random.default_rng(5)
S_ = 200000
P_ = all_planes(); N, k = 91, 10
for name, lines in P_.items():
    join, meet, inc = tables(lines, N)
    L = np.array([sorted(l) for l in lines]); D = np.array([[j for j in range(N) if inc[p, j]] for p in range(N)])
    P = rng.integers(0, N, S_)
    li = np.argsort(rng.random((S_, k)), axis=1)[:, :3]
    l = D[P[:, None], li]
    R = rng.integers(0, N, S_); S = rng.integers(0, N, S_)
    ok = R != S
    for i in range(3): ok &= ~inc[R, l[:, i]] & ~inc[S, l[:, i]]
    P, l, R, S = P[ok], l[ok], R[ok], S[ok]
    rs = join[R, S]
    okk = ~inc[P, rs]        # generic: P not on RS  (otherwise treat separately)
    hits = np.full((len(P), k), -1, dtype=int)
    for t in range(k):
        X2 = L[l[:, 1], t]
        good = (X2 != P) & ~inc[X2, rs]
        X2s = np.where(good, X2, 0)
        X1 = meet[join[R, X2s] if True else 0, l[:, 0]]
        X1 = meet[np.where(good, join[R, X2s], l[:, 1]), l[:, 0]]
        X3 = meet[np.where(good, join[S, X2s], l[:, 1]), l[:, 2]]
        good &= (X1 != X3)
        tl = np.where(good, join[np.where(good, X1, 0), np.where(good, X3, 1)], 0)
        h = meet[np.where(tl == rs, (rs + 1) % N, tl), rs]
        hits[:, t] = np.where(good & (tl != rs), h, -1 - t)
    hs = np.sort(hits, axis=1)
    K = np.zeros(len(P), dtype=int); m = (hits >= 0).sum(1)
    for a in range(k):
        for b in range(a + 1, k):
            K += (hits[:, a] == hits[:, b]) & (hits[:, a] >= 0)
    for label, sel in (("P off RS", okk & (m == 8)), ("P on RS", ~okk)):
        if sel.sum() == 0: continue
        Ks = K[sel]
        print("%-9s %-9s n=%d  #sides %s  mean K %.3f  min %d  max %d  P(K=min) %.4f  hist(0..10) %s" % (
            name, label, sel.sum(), np.unique(m[sel]).tolist(), Ks.mean(), Ks.min(), Ks.max(), (Ks == Ks.min()).mean(),
            np.round(np.bincount(Ks, minlength=11)[:11] / len(Ks), 3).tolist()), flush=True)
