# Unknowns left after the plane conditions (mod p rank). Also checks the identities on PG(2,4) data (exact).
# usage: python count2.py N n [pkl of S for the check]
import sys, pickle, numpy as np, random
from z4lib import *
N = int(sys.argv[1]); n = int(sys.argv[2]); p = 998244353
T0 = type0(N); T1 = type1(N); pos0 = {m: t for t, m in enumerate(T0)}
T1s = set(T1); H = 1 << (N - 1)
random.seed(5)
mons = [m for m in allmon(N) if m not in T1s]
print('N', N, 'type0', len(T0), 'type1', len(T1), 'non-type1 monomials', len(mons), flush=True)

def rank_mod(M):
    M = np.array(M, dtype=np.int64) % p; r = 0; R, C = M.shape; piv = []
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
        piv.append(c); r += 1
        if r == R: break
    return r, piv
def modrow(r): return [x % p for x in r]

# base equations: a random subset of the non-type1 monomials (enough to reach the full rank; checked against dimcount.py)
sub = mons if len(mons) < 2500 else random.sample(mons, len(T0) + 250)
base = [modrow(eq_row(N, m, T0, pos0)) for m in sub]
rk0, _ = rank_mod(base)
print('base rank', rk0, ' -> unknowns', len(T0) - rk0, flush=True)

def unit(m):
    r = [0] * len(T0); r[pos0[m]] = 1; return r
def s1row(m):      # 2|H| S_1[m] as a row in S_0
    return modrow([mwc(N, m, nn) for nn in T0])
conds = {}
# P1: minimum weights
P1 = [unit(m) for m in T0 if m[0] in (4, 8, n) and n % 4 == 0 and m[0] <= n]            # class 0/2 residues of weight < n+2
P1 = [unit(m) for m in T0 if 0 < m[0] <= n]
P1 += [unit((0, j)) for j in range(1, n + 2) if (0, j) in pos0]                           # even-type sets of size < n+2
P1 += [unit((0, N - j)) for j in range(0, n + 1) if (0, N - j) in pos0]                    # odd-type sets of size < n+1
P1 += [unit(m) for m in T0 if N - m[0] < n + 1]                                            # class 0 residue = complement of an odd word of weight < n+1
P1 += [s1row(m) for m in T1 if m[0] < n + 1]                                               # class 1 residues of weight < n+1
P1 += [s1row(m) for m in T1 if 0 < N - m[0] <= n]                                          # class 1 residue = complement of an even word of weight <= n
P1 += [s1row((n + 1, j)) for j in range(1, n) if (n + 1, j) in T1s]                        # L + 2v: |v \ L| >= n
conds['P1 min weights'] = P1
P2 = [unit((0, N - n - 3))] if (0, N - n - 3) in pos0 and n + 3 < n + n**0.5 + 1 else []
conds['P2 Bruen'] = P2
# P3: moments of line intersections.  S_0[N-n-1, m] = #{(L, v): |v cap L| = m}, v even-type.
P3 = []
for e in range(3):
    r = [0] * len(T0)
    for m in range(0, n + 2):
        if (N - n - 1, m) in pos0: r[pos0[(N - n - 1, m)]] += [1, m, m * m][e]
    for w in range(0, N + 1):
        if (0, w) in pos0: r[pos0[(0, w)]] -= [N, (n + 1) * w, w * w + n * w][e]
    P3.append(modrow(r))
conds['P3 line moments'] = P3
# S_1[n+1, j] = #{(L, v): |v \ L| = j}: same pairs, graded differently; first moments
P4 = []
for e in range(1, 3):
    r = [0] * len(T0)
    for j in range(0, N + 1):
        if (n + 1, j) in T1s:
            rr = s1row((n + 1, j))
            c = [1, j, j * j][e]
            r = [(x + c * y) % p for x, y in zip(r, rr)]
    for w in range(0, N + 1):
        if (0, w) in pos0:
            # sum over L of (w - m)^e  times 2|H|
            val = [N, N * w - (n + 1) * w, N * w * w - 2 * w * (n + 1) * w + w * w + n * w][e]
            r[pos0[(0, w)]] = (r[pos0[(0, w)]] - 2 * H * val) % p
    P4.append(r)
conds['P4 moments of |v - L|'] = P4

if len(sys.argv) > 3:
    S = pickle.load(open(sys.argv[3], 'rb'))
    s0 = [int(S[0, i, j]) for (i, j) in T0]
    bad = sum(1 for m in mons if sum(x * y for x, y in zip(eq_row(N, m, T0, pos0), s0)) != 0)
    print('PG check: base equations violated:', bad)
    bad1 = sum(1 for m in T1 if sum(mwc(N, m, nn) * y for nn, y in zip(T0, s0)) != 2 * H * int(S[1, m[0], m[1]]))
    print('PG check: S_1 formula violated:', bad1)
    for name, rows in conds.items():
        v = [sum(x * y for x, y in zip(r, s0)) % p for r in rows]
        # inhomogeneous ones: (0,0), (0,N-n-1), S_1[n+1,0] are not in the lists, so all should vanish
        print('PG check', name, 'nonzero:', sum(1 for x in v if x), 'of', len(v))
cur = list(base); rk = rk0
for name, rows in conds.items():
    cur += rows
    rk2, _ = rank_mod(cur)
    print('%-28s rows %4d  rank +%d -> unknowns %d' % (name, len(rows), rk2 - rk, len(T0) - rk2), flush=True)
    rk = rk2
print('(affine: S_0[0,0] = 1, S_0[0,N-n-1] = N, are 2 of the unknowns with known values)')

# ---- projection to the binary data D_w = S_0[0,w] (even-type sets) and comparison with the binary count ----
Dc = [unit((0, w)) for w in range(0, N + 1) if (0, w) in pos0]
rk3, _ = rank_mod(cur + Dc)
print('Z4: unknowns', len(T0) - rk, ' kernel of projection to (D_w):', len(T0) - rk3, ' image dim:', rk3 - rk, flush=True)
# binary: D_w for even w, C = dual; conditions: C_i = 0 for i = 2,3 mod 4 and 0 < i < n+1 ; D_w = 0 for 0<w<n+2, w > N-n-1, Bruen
from math import comb
ws = [w for w in range(0, N + 1, 2)]
def K(i, w): return kr(i, N - w, w)
rowsb = [[K(i, w) % p for w in ws] for i in range(1, N + 1) if (i % 4 in (2, 3)) or i < n + 1 or 0 < N - i < n + 1]
def ub(w):
    r = [0] * len(ws); r[ws.index(w)] = 1; return r
rowsb += [ub(w) for w in ws if 0 < w < n + 2 or w > N - n - 1]
if n + 3 < n + n**0.5 + 1: rowsb += [ub(N - n - 3)]
rkb, _ = rank_mod(rowsb)
print('binary (2-rank free): variables', len(ws), 'rank', rkb, ' unknowns', len(ws) - rkb)
