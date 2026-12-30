# pair compatibility of single-duad solutions; SAT for sets of duads
import pickle, random, sys, itertools, time
from itertools import combinations
from w15 import HEX, duads, share, avoid, didx
import numpy as np

S01 = pickle.load(open("w15_N1.pkl", "rb"))   # solutions for duad (0,1): list of 6 tuples of 6 hexagon ids
hid = {h: i for i, h in enumerate(HEX)}

def perm_hex(g):
    # g: tuple permutation of 0..5 -> map on hexagon ids
    out = []
    for h in HEX:
        out.append(hid[frozenset(tuple(sorted((g[a], g[b]))) for a, b in h)])
    return out

def pairmask(sol, phex=None):
    # 60x60 boolean "together" matrix as python int bitmask over pairs
    m = 0
    for cl in sol:
        if phex:
            cl = [phex[x] for x in cl]
        for a, b in combinations(sorted(cl), 2):
            m |= 1 << (a * 60 + b)
    return m

def transport(e):
    # a permutation g with g(0)=e[0], g(1)=e[1]
    rest = [x for x in range(6) if x not in e]
    return tuple([e[0], e[1]] + rest)

if __name__ == "__main__":
    random.seed(1)
    M0 = [pairmask(s) for s in S01]
    for e in [(0, 2), (2, 3)]:
        ph = perm_hex(transport(e))
        Me = [pairmask(s, ph) for s in S01]
        n = len(M0)
        T = 2000000
        hit = 0
        for _ in range(T):
            if M0[random.randrange(n)] & Me[random.randrange(n)] == 0:
                hit += 1
        print("duad", e, "p =", hit / T, "hits", hit, " predicted L2 =", n * n * hit / T)
