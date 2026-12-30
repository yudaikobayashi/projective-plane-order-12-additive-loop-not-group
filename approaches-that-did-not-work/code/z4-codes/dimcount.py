# Number of unknowns of the split symmetrized weight enumerators (S_0,S_1,S_2,S_3) of the Z/4 code of a plane, 4 || n.
# Unknown = S_0 (class 0 = H_R = C_R^perp). S_2 = S_0(c,b,a), 2 S_1 = MW(S_0)/|H| - S_0 - S_2 =: F.
# Conditions: S_0 supported on n1 = 0 mod 4, n2 = n1/4 mod 2;  F(a, eta b, -c) = eta^5 F(a,b,c)  (n1 = 1 mod 4, norm = 5 mod 8).
# Optional extra (all-ones vector, class 1):  S_1(x,y,x) = S_0(y,x,y).
# Linear algebra mod a prime p = 1 mod 8 using random evaluation points.
# usage: python dimcount.py N [ones]
import sys, numpy as np
N = int(sys.argv[1]); ones = 'ones' in sys.argv
p = 2305843009213693951 - 0  # placeholder, replaced below
p = 998244353  # = 1 mod 8 (119*2^23+1)
assert p % 8 == 1
rng = np.random.default_rng(1)
# eta = primitive 8th root of unity mod p
g = 3
eta = pow(g, (p - 1) // 8, p); assert pow(eta, 4, p) == p - 1
idx = [(i, j) for i in range(0, N + 1, 4) for j in range(0, N + 1 - i) if (j - i // 4) % 2 == 0]
nv = len(idx)
I1 = np.array([i for i, j in idx]); J = np.array([j for i, j in idx]); I0 = N - I1 - J
invH = pow(pow(2, N - 1, p), p - 2, p)
def powtab(x):
    t = [1]
    for _ in range(N): t.append(t[-1] * x % p)
    return np.array(t, dtype=object)
def ev(a, b, c):
    """row vector of monomials a^n0 b^n1 c^n2 over idx (object ints mod p)"""
    A = powtab(a % p); B = powtab(b % p); C = powtab(c % p)
    return (A[I0] * B[I1] * C[J]) % p
def Frow(a, b, c):
    return (ev(a + 2*b + c, a - c, a - 2*b + c) * invH - ev(a, b, c) - ev(c, b, a)) % p
rows = []
m = nv + 60
for _ in range(m):
    a, b, c = [int(x) for x in rng.integers(1, p, 3)]
    r = (Frow(a, eta * b % p, -c) - pow(eta, 5, p) * Frow(a, b, c)) % p
    rows.append(r)
if ones:
    for _ in range(N + 30):
        x, y = [int(t) for t in rng.integers(1, p, 2)]
        r = (Frow(x, y, x) * pow(2, p - 2, p) - ev(y, x, y)) % p
        rows.append(r)
M = np.array(rows, dtype=object)
def rank_mod(M):
    M = np.array(M % p, dtype=np.int64); r = 0; R, C = M.shape
    for c in range(C):
        nzr = np.nonzero(M[r:, c])[0]
        if len(nzr) == 0: continue
        pr = r + nzr[0]
        if pr != r: M[[r, pr]] = M[[pr, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        col = M[:, c].copy(); col[r] = 0
        nz = np.nonzero(col)[0]
        M[nz] = (M[nz] - col[nz, None] * M[r][None, :]) % p
        r += 1
        if r == R: break
    return r
rk = rank_mod(M)
print('N', N, 'ones' if ones else '', ' monomials of S_0:', nv, ' rank', rk, ' unknowns (dim of solution space):', nv - rk, flush=True)
