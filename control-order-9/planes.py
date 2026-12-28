# Small planes and involution quotients (signed orbit matrices). Light controls only.
import itertools, numpy as np

# ---------- GF(2^k) ----------
def gf2k(k):
    poly = {2: 0b111, 3: 0b1011, 4: 0b10011}[k]
    q = 1 << k
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if a & q: a ^= poly
            b >>= 1
        return r
    M = [[mul(a, b) for b in range(q)] for a in range(q)]
    inv = [0] * q
    for a in range(1, q):
        for b in range(1, q):
            if M[a][b] == 1: inv[a] = b
    return q, M, inv

def pg2_char2(k):
    q, M, inv = gf2k(k)
    def norm(v):
        f = next(x for x in v if x); fi = inv[f]
        return tuple(M[fi][x] for x in v)
    pts = sorted({norm(v) for v in itertools.product(range(q), repeat=3) if any(v)})
    idx = {v: i for i, v in enumerate(pts)}
    N = np.zeros((len(pts), len(pts)), dtype=np.int8)
    for i, L in enumerate(pts):
        for j, P in enumerate(pts):
            if (M[L[0]][P[0]] ^ M[L[1]][P[1]] ^ M[L[2]][P[2]]) == 0: N[i, j] = 1
    # elation (x,y,z) -> (x+z, y, z): centre (1,0,0), axis z=0
    perm = [idx[norm((P[0] ^ P[2], P[1], P[2]))] for P in pts]
    return N, perm

# ---------- GF(9) and the nearfield of order 9 ----------
# element a+b*i, i^2=-1, coded 3a+b
def f9mul(x, y):
    a, b = divmod(x, 3); c, d = divmod(y, 3)
    return ((a * c - b * d) % 3) * 3 + (a * d + b * c) % 3
def f9add(x, y):
    a, b = divmod(x, 3); c, d = divmod(y, 3)
    return ((a + c) % 3) * 3 + (b + d) % 3
F9M = [[f9mul(x, y) for y in range(9)] for x in range(9)]
F9A = [[f9add(x, y) for y in range(9)] for x in range(9)]
SQ = {F9M[x][x] for x in range(1, 9)}
def cube(x): return F9M[x][F9M[x][x]]
NFM = [[(F9M[x][y] if (y in SQ or y == 0) else F9M[cube(x)][y]) for y in range(9)] for x in range(9)]
def smul(c, x):  # c in F_3 (0,1,2) times x
    return F9M[c * 3][x]

def plane9(kind):
    """kind = 'pg' (PG(2,9)) or 'hughes'. Points: right-scalar classes of N^3."""
    MUL = F9M if kind == 'pg' else NFM
    def cls(v):
        return frozenset(tuple(MUL[x][k] for x in v) for k in range(1, 9))
    seen = {}; pts = []
    for v in itertools.product(range(9), repeat=3):
        if any(v) and v not in seen:
            c = cls(v)
            for u in c: seen[u] = len(pts)
            pts.append(min(c))
    assert len(pts) == 91
    A = [[0, 1, 0], [0, 0, 1], [1, 1, 0]]  # companion of x^3 = x + 1 over F_3
    def app(Mx, v):
        out = []
        for r in range(3):
            s = 0
            for c in range(3):
                s = F9A[s][smul(Mx[r][c], v[c])]
            out.append(s)
        return tuple(out)
    lines = []
    if kind == 'pg':
        for L in pts:
            lines.append(frozenset(j for j, P in enumerate(pts)
                                   if F9A[F9A[F9M[L[0]][P[0]]][F9M[L[1]][P[1]]]][F9M[L[2]][P[2]]] == 0))
    else:
        ts = [3] + [t for t in range(9) if t % 3 != 0]   # 1 and the six elements outside F_3
        ts = [t for t in ts if t == 3 or t % 3 != 0]
        assert len(ts) == 7
        for t in ts:
            base = [P for P in pts if F9A[F9A[P[0]][NFM[t][P[1]]]][P[2]] == 0]
            cur = base
            for m in range(13):
                lines.append(frozenset(seen[v] for v in cur))
                cur = [app(A, v) for v in cur]
    lines = sorted(set(lines), key=sorted)
    N = np.zeros((len(lines), 91), dtype=np.int8)
    for i, L in enumerate(lines):
        for j in L: N[i, j] = 1
    assert len(lines) == 91 and (N.sum(1) == 10).all()
    G = N.astype(int) @ N.T.astype(int)
    assert (G == 9 * np.eye(91, dtype=int) + 1).all(), "not a plane"
    # homology diag(-1,1,1)
    perm = [seen[(smul(2, P[0]), P[1], P[2])] for P in pts]
    return N, perm

# ---------- quotient by an involutory collineation ----------
def quotient(N, perm):
    """returns S (signed orbit matrix on moved line orbits x moved point orbits), point classes, line classes,
    plus the orbit representatives."""
    v = N.shape[1]
    perm = list(perm)
    assert all(perm[perm[i]] == i for i in range(v))
    rows = {tuple(np.flatnonzero(N[i])): i for i in range(N.shape[0])}
    lperm = [rows[tuple(sorted(perm[j] for j in np.flatnonzero(N[i])))] for i in range(N.shape[0])]
    fixp = [i for i in range(v) if perm[i] == i]
    fixl = [i for i in range(N.shape[0]) if lperm[i] == i]
    prep = [i for i in range(v) if perm[i] > i]
    lrep = [i for i in range(N.shape[0]) if lperm[i] > i]
    S = np.zeros((len(lrep), len(prep)), dtype=np.int64)
    for a, l in enumerate(lrep):
        for b, p in enumerate(prep):
            S[a, b] = int(N[l, p]) - int(N[l, perm[p]])
    # classes: point orbit -> fixed line through p and perm[p]; line orbit -> fixed point on l and lperm[l]
    def line_through(p, r):
        return next(i for i in range(N.shape[0]) if N[i, p] and N[i, r])
    pcls = [line_through(p, perm[p]) for p in prep]
    lcls = [next(j for j in range(v) if N[l, j] and N[lperm[l], j]) for l in lrep]
    return S, pcls, lcls, prep, lrep, fixp, fixl, lperm

def rank_mod(M, p):
    M = np.array(M, dtype=np.int64) % p
    r = 0
    for c in range(M.shape[1]):
        piv = np.flatnonzero(M[r:, c])
        if not len(piv): continue
        piv = piv[0] + r
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        nz = np.flatnonzero(M[:, c]); nz = nz[nz != r]
        M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % p
        r += 1
        if r == M.shape[0]: break
    return r

def nullspace_mod(M, p):
    """basis of {w : M w = 0 mod p} as rows."""
    M = np.array(M, dtype=np.int64) % p
    n = M.shape[1]; r = 0; pivs = []
    for c in range(n):
        if r == M.shape[0]: break
        piv = np.flatnonzero(M[r:, c])
        if not len(piv): continue
        piv = piv[0] + r
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        nz = np.flatnonzero(M[:, c]); nz = nz[nz != r]
        M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % p
        pivs.append(c); r += 1
    free = [c for c in range(n) if c not in pivs]
    K = np.zeros((len(free), n), dtype=np.int64)
    for i, f in enumerate(free):
        K[i, f] = 1
        for j, pc in enumerate(pivs):
            K[i, pc] = (-M[j, f]) % p
    return K
