# 3-nets {X,Y,Z} on a line in the four projective planes of order 9: is the coordinate loop a group?
import sys, itertools, json, collections
import numpy as np
from planes import plane9, NFM, F9A, F9M

def hall():
    # NFM[x][m] is additive in x  ->  lines y = x*m + b, x = c, plus the line at infinity
    for m in range(9):
        for a in range(9):
            for b in range(9):
                assert NFM[F9A[a][b]][m] == F9A[NFM[a][m]][NFM[b][m]]
    pid = lambda x, y: 9 * x + y          # affine 0..80, infinity: 81+m (m=0..8), 90 = vertical
    lines = []
    for m in range(9):
        for b in range(9):
            lines.append([pid(x, F9A[NFM[x][m]][b]) for x in range(9)] + [81 + m])
    for c in range(9):
        lines.append([pid(c, y) for y in range(9)] + [90])
    lines.append(list(range(81, 91)))
    N = np.zeros((91, 91), dtype=np.int8)
    for i, L in enumerate(lines):
        for j in L: N[i, j] = 1
    return N

def check(N):
    assert N.shape == (91, 91)
    assert (N.sum(1) == 10).all() and (N.sum(0) == 10).all()
    A = N.astype(int)
    assert (A @ A.T == 9 * np.eye(91, dtype=int) + 1).all()
    assert (A.T @ A == 9 * np.eye(91, dtype=int) + 1).all()

def tables(N):
    A = N.astype(int)
    J = np.full((91, 91), -1, dtype=np.int64)   # line through two points
    M = np.full((91, 91), -1, dtype=np.int64)   # meet of two lines
    for l in range(91):
        ps = np.flatnonzero(N[l])
        for p in ps:
            for q in ps:
                if p != q: J[p, q] = l
    for p in range(91):
        ls = np.flatnonzero(N[:, p])
        for l in ls:
            for m in ls:
                if l != m: M[l, m] = p
    assert ((J >= 0) | np.eye(91, dtype=bool)).all() and ((M >= 0) | np.eye(91, dtype=bool)).all()
    return J, M

def classify(T):
    """T: 9x9 Latin square with symbols 0..8 -> 'Z9', 'Z3xZ3' or 'nongroup'"""
    T = np.asarray(T)
    P = np.empty((9, 9), dtype=np.int64)       # principal isotope with identity T[0][0]
    P[T[:, 0][:, None], T[0, :][None, :]] = T
    e = T[0, 0]
    assert (P[e] == np.arange(9)).all() and (P[:, e] == np.arange(9)).all()
    if not (P[P] == P[:, P]).all():            # P[P][a,b,c]=(a*b)*c ; P[:,P][a,b,c]=a*(b*c)
        return 'nongroup'
    for x in range(9):
        if P[P[x, x], x] != e: return 'Z9'
    return 'Z3xZ3'

def nets(N, J, M):
    cnt = collections.Counter()
    perline = []
    for l in range(91):
        on = np.flatnonzero(N[l]); off = np.flatnonzero(N[l] == 0)
        c = collections.Counter()
        for X, Y, Z in itertools.combinations(on, 3):
            lx = [i for i in np.flatnonzero(N[:, X]) if i != l]
            ly = [i for i in np.flatnonzero(N[:, Y]) if i != l]
            lz = {i: k for k, i in enumerate(i for i in np.flatnonzero(N[:, Z]) if i != l)}
            ix = {v: k for k, v in enumerate(lx)}; iy = {v: k for k, v in enumerate(ly)}
            T = np.full((9, 9), -1, dtype=np.int64)
            for p in off:
                a = ix[J[p, X]]; b = iy[J[p, Y]]
                assert T[a, b] == -1
                T[a, b] = lz[J[p, Z]]
            assert sorted(T.sum(0)) == [36] * 9 and all(sorted(r) == list(range(9)) for r in T) \
                   and all(sorted(r) == list(range(9)) for r in T.T)
            c[classify(T)] += 1
        cnt.update(c); perline.append((c['Z9'], c['Z3xZ3'], c['nongroup']))
    return cnt, collections.Counter(perline)

def fano(N, J, M):
    """number of Fano subplanes = (#quadrangles with collinear diagonal points)/7"""
    tot = 0
    allp = np.arange(91)
    for p in range(91):
        for q in range(p + 1, 91):
            for r in range(q + 1, 91):
                if J[p, q] == J[p, r]: continue
                s = allp[r + 1:]
                ok = (N[J[p, q], s] == 0) & (N[J[p, r], s] == 0) & (N[J[q, r], s] == 0)
                s = s[ok]
                d1 = M[J[p, q], J[r, s]]; d2 = M[J[p, r], J[q, s]]; d3 = M[J[q, r], J[p, s]]
                tot += int((N[J[d1, d2], d3] == 1).sum())
    assert tot % 7 == 0
    return tot // 7

if __name__ == '__main__':
    # self-test of the classifier
    z9 = [[(i + j) % 9 for j in range(9)] for i in range(9)]
    e9 = [[3 * ((i // 3 + j // 3) % 3) + (i % 3 + j % 3) % 3 for j in range(9)] for i in range(9)]
    rng = np.random.default_rng(1)
    for T, want in ((z9, 'Z9'), (e9, 'Z3xZ3')):
        for _ in range(50):
            T2 = rng.permutation(9)[np.array(T)[rng.permutation(9)][:, rng.permutation(9)]]
            assert classify(T2) == want
    Nh = hall()
    planes = {'PG(2,9)': plane9('pg')[0], 'Hall': Nh, 'dual Hall': Nh.T.copy(), 'Hughes': plane9('hughes')[0]}
    res = {}
    for name, N in planes.items():
        check(N); J, M = tables(N)
        cnt, perline = nets(N, J, M)
        assert sum(cnt.values()) == 10920
        res[name] = dict(Z9=cnt['Z9'], Z3xZ3=cnt['Z3xZ3'], nongroup=cnt['nongroup'],
                         per_line={str(k): v for k, v in sorted(perline.items())})
        print(name, res[name], flush=True)
        if '--fano' in sys.argv:
            res[name]['fano'] = fano(N, J, M); print(name, 'Fano subplanes', res[name]['fano'], flush=True)
        json.dump(res, open('result.json', 'w'), indent=1)
