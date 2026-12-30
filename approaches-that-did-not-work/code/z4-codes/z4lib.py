# Exact MacWilliams matrix for split symmetrized weight enumerators (see notes/order-12-codes-and-scale.md §3).
import numpy as np
from math import comb
from functools import lru_cache

@lru_cache(maxsize=None)
def kr(m, A, B):
    """coefficient of z^m in (1+z)^A (1-z)^B"""
    if m < 0 or A < 0 or B < 0 or m > A + B: return 0
    return sum((-1)**j * comb(B, j) * comb(A, m - j) for j in range(max(0, m - A), min(B, m) + 1))

def mwc(N, m, nn):
    """coefficient of a^{m0} b^{m1} c^{m2} in (a+2b+c)^{n0} (a-c)^{n1} (a-2b+c)^{n2}"""
    m1, m2 = m; n1, n2 = nn; n0 = N - n1 - n2
    if N - n1 - m1 < 0: return 0
    return (1 << m1) * kr(m1, n0, n2) * kr(m2, N - n1 - m1, n1)

def type0(N):
    return [(i, j) for i in range(0, N + 1, 4) for j in range(0, N + 1 - i) if (j - i // 4) % 2 == 0]
def type1(N):
    return [(i, j) for i in range(1, N + 1, 4) for j in range(0, N + 1 - i) if (j - (i - 1) // 4 - 1) % 2 == 0]
def allmon(N):
    return [(i, j) for i in range(N + 1) for j in range(N + 1 - i)]

def eq_row(N, m, cols, colpos):
    """exact row of  MW(S_0) - |H| (S_0 + S_0^sw)  at monomial m, over the columns cols (list of (n1,n2))."""
    H = 1 << (N - 1)
    r = [mwc(N, m, nn) for nn in cols]
    if m in colpos: r[colpos[m]] -= H
    sw = (m[0], N - m[0] - m[1])
    if sw in colpos: r[colpos[sw]] -= H
    return r
