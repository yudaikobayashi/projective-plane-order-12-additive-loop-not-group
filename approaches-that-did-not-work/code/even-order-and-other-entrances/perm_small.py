# Permanent of the incidence matrix of PG(2,q), q = 2, 3, 4 (exact, Ryser with Gray code), and its residues.
# Purpose: data for candidate "permanent identities in characteristic 3 (Kogan) / 2-adic valuation of per".
import sys, itertools
from math import prod

def gf(q):
    if q in (2, 3, 5, 7):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    if q == 4:
        add = [[a ^ b for b in range(4)] for a in range(4)]
        mul = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
        return add, mul
    raise ValueError

def plane(q):
    add, mul = gf(q)
    pts = []
    for v in itertools.product(range(q), repeat=3):
        if any(v):
            f = next(x for x in v if x)
            if f == 1:
                pts.append(v)
    N = len(pts)
    A = [[0]*N for _ in range(N)]
    for i, l in enumerate(pts):
        for j, p in enumerate(pts):
            s = 0
            for a, b in zip(l, p):
                s = add[s][mul[a][b]]
            A[i][j] = 1 if s == 0 else 0
    return A

def per(A):
    N = len(A)
    cols = [[A[i][j] for i in range(N)] for j in range(N)]
    rows = [0]*N
    total = 0
    gray_prev = 0
    for k in range(1, 1 << N):
        g = k ^ (k >> 1)
        b = (g ^ gray_prev).bit_length() - 1
        if g >> b & 1:
            for i in range(N):
                rows[i] += cols[b][i]
        else:
            for i in range(N):
                rows[i] -= cols[b][i]
        gray_prev = g
        p = prod(rows)
        if p:
            total += p if (N - bin(g).count("1")) % 2 == 0 else -p
    return total

for q in [int(x) for x in sys.argv[1:]] or [2, 3]:
    A = plane(q)
    v = per(A)
    t = v; e2 = 0
    while t % 2 == 0:
        t //= 2; e2 += 1
    print("q=%d N=%d per=%d  mod3=%d mod9=%d v2=%d" % (q, len(A), v, v % 3, v % 9, e2), flush=True)
