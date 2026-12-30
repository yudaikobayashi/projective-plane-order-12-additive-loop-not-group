# generic Desargues / Fano / Pappus rates, per centre (or per point), in the planes of order 9.
import numpy as np
from planes9 import all_planes, tables
rng = np.random.default_rng(2)
S = 1500000
P = all_planes()
N, k = 91, 10
for name, lines in P.items():
    join, meet, inc = tables(lines, N)
    L = np.array([sorted(l) for l in lines]); D = np.array([[j for j in range(N) if inc[p, j]] for p in range(N)])
    O = rng.integers(0, N, S)
    li = np.argsort(rng.random((S, k)), axis=1)[:, :3]
    l = D[O[:, None], li]
    A = np.zeros((S, 3), dtype=int); B = np.zeros((S, 3), dtype=int)
    ok = np.ones(S, dtype=bool)
    for i in range(3):
        pa = L[l[:, i], rng.integers(0, k, S)]; pb = L[l[:, i], rng.integers(0, k, S)]
        ok &= (pa != O) & (pb != O) & (pa != pb)
        A[:, i] = pa; B[:, i] = pb
    A = A[ok]; B = B[ok]; O = O[ok]; l = l[ok]
    a = [join[A[:, 0], A[:, 1]], join[A[:, 0], A[:, 2]], join[A[:, 1], A[:, 2]]]
    b = [join[B[:, 0], B[:, 1]], join[B[:, 0], B[:, 2]], join[B[:, 1], B[:, 2]]]
    gen = (a[0] != a[1]) & (b[0] != b[1])           # triangles
    p = [meet[a[i], b[i]] for i in range(3)]
    # genericity: P_ij not on the three lines through O; A_k not on b_ij, B_k not on a_ij
    for i in range(3):
        for j in range(3):
            gen &= ~inc[p[i], l[:, j]]
    opp = [2, 1, 0]
    for i in range(3):
        gen &= ~inc[A[:, opp[i]], b[i]] & ~inc[B[:, opp[i]], a[i]]
    O = O[gen]; p = [x[gen] for x in p]
    cl = inc[p[2], join[p[0], p[1]]]
    per = np.array([cl[O == c].mean() for c in range(N)])
    ax = join[p[0], p[1]]
    perax = np.array([cl[ax == c].mean() for c in range(N)])
    # is centre on axis among closed ones
    print("%-9s generic Desargues rate %.4f (n=%d); per-centre min %.3f max %.3f; per-axis(line P12P13) min %.3f max %.3f; centre-on-axis among closed %.3f, among all %.3f"
          % (name, cl.mean(), len(cl), per.min(), per.max(), perax.min(), perax.max(), inc[O, ax][cl].mean(), inc[O, ax].mean()))
    vals, cnts = np.unique(np.round(per, 2), return_counts=True)
    print("    per-centre rate histogram:", dict(zip(vals.tolist(), cnts.tolist())))
    vals, cnts = np.unique(np.round(perax, 2), return_counts=True)
    print("    per-axis rate histogram:", dict(zip(vals.tolist(), cnts.tolist())), flush=True)
