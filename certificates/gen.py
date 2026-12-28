r"""Independent CNF generator: "the Cayley table of G extends to a complete set of
n-1 MOLS" (= an affine plane of order n containing the Cayley 3-net of G).

Written from scratch (without looking at implementation-1/ or implementation-2-*/).

Usage: python gen.py GROUP out.cnf   (GROUP in Z8? see groups below)
Writes out.cnf and out.cnf.map (human-readable variable meaning).

Encoding (n = |G|, e = 0 is the identity, L(x,y) = x*y):
  m[t][x][y][s]  (t = 0..n-3)  "square M_t has symbol s in cell (x,y)"
  E[t][p][q]     (p<q cells not on a common row/column/L-line)
                 "cells p, q carry the same symbol in M_t"
Clauses (all are satisfied by every complete MOLS set in normal form):
  (1) each cell exactly one symbol in each M_t
  (2) each row / each column / each L-line (cells with L = c) contains every
      symbol exactly once in M_t   (Latin + orthogonal to L)
  (3) m[t][p][a] & m[t][q][a] -> E[t][p][q]
      E[t][p][q] & m[t][p][a] -> m[t][q][a]            (E is exactly "same symbol")
  (4) for each non-collinear pair p,q: exactly one t with E[t][p][q]
      (at most one = pairwise orthogonality; at least one is implied by counting)
  (5) normal form: M_t(e,y) = y for all y; M_t(x0,e) = sym[t] where x0 = 1 and
      sym = sorted(G \ {e, x0}).  Justification in notes.md.
"""
import sys, itertools

def cyclic(n):
    return [[(a + b) % n for b in range(n)] for a in range(n)]

def direct(t1, t2):
    n1, n2 = len(t1), len(t2)
    idx = lambda a, b: a * n2 + b
    T = [[0] * (n1 * n2) for _ in range(n1 * n2)]
    for a1 in range(n1):
        for b1 in range(n2):
            for a2 in range(n1):
                for b2 in range(n2):
                    T[idx(a1, b1)][idx(a2, b2)] = idx(t1[a1][a2], t2[b1][b2])
    return T

def from_elems(elems, op):
    # elems[0] must be the identity
    pos = {g: i for i, g in enumerate(elems)}
    return [[pos[op(a, b)] for b in elems] for a in elems]

def perm_group(gens, deg):
    ident = tuple(range(deg))
    comp = lambda p, q: tuple(p[q[i]] for i in range(deg))  # p after q
    seen = [ident]; S = {ident}; i = 0
    while i < len(seen):
        for g in gens:
            h = comp(g, seen[i])
            if h not in S:
                S.add(h); seen.append(h)
        i += 1
    return from_elems(seen, comp)

def dihedral(k):  # order 2k, elements r^i s^j as (i,j)
    elems = [(i, j) for j in range(2) for i in range(k)]
    def op(a, b):
        i1, j1 = a; i2, j2 = b
        return ((i1 + (i2 if j1 == 0 else -i2)) % k, (j1 + j2) % 2)
    return from_elems(elems, op)

def quaternion8():
    # Q8 as unit quaternions {±1,±i,±j,±k}: represent as (sign, unit) unit in 1,i,j,k
    mult = {('1', u): (1, u) for u in '1ijk'}
    mult.update({(u, '1'): (1, u) for u in '1ijk'})
    for u in 'ijk': mult[(u, u)] = (-1, '1')
    mult[('i', 'j')] = (1, 'k'); mult[('j', 'i')] = (-1, 'k')
    mult[('j', 'k')] = (1, 'i'); mult[('k', 'j')] = (-1, 'i')
    mult[('k', 'i')] = (1, 'j'); mult[('i', 'k')] = (-1, 'j')
    elems = [(s, u) for s in (1, -1) for u in '1ijk']
    def op(a, b):
        s, u = mult[(a[1], b[1])]
        return (a[0] * b[0] * s, u)
    return from_elems(elems, op)

def dicyclic3():
    # Dic3 = <a, x | a^6 = 1, x^2 = a^3, x a x^-1 = a^-1>, elements a^i x^j
    elems = [(i, j) for j in range(2) for i in range(6)]
    def op(p, q):
        i1, j1 = p; i2, j2 = q
        if j1 == 0:
            return ((i1 + i2) % 6, j2)
        # x a^i2 = a^-i2 x
        i = (i1 - i2) % 6
        if j2 == 0:
            return (i, 1)
        return ((i + 3) % 6, 0)  # x x = a^3
    return from_elems(elems, op)

GROUPS = {
    'Z8': lambda: cyclic(8), 'Z2^3': lambda: direct(cyclic(2), direct(cyclic(2), cyclic(2))),
    'Z2xZ4': lambda: direct(cyclic(2), cyclic(4)), 'D4': lambda: dihedral(4), 'Q8': quaternion8,
    'Z9': lambda: cyclic(9), 'Z3^2': lambda: direct(cyclic(3), cyclic(3)),
    'Z11': lambda: cyclic(11), 'Z7': lambda: cyclic(7), 'Z5': lambda: cyclic(5),
    'Z4': lambda: cyclic(4), 'Z2^2': lambda: direct(cyclic(2), cyclic(2)), 'Z3': lambda: cyclic(3),
    'Z6': lambda: cyclic(6), 'S3': lambda: dihedral(3), 'Z10': lambda: cyclic(10), 'D5': lambda: dihedral(5),
    'Z12': lambda: cyclic(12), 'Z2xZ6': lambda: direct(cyclic(2), cyclic(6)),
    'D6': lambda: dihedral(6), 'Dic3': dicyclic3,
    'A4': lambda: perm_group([(1, 2, 0, 3), (1, 0, 3, 2)], 4),
}

def check_group(T):
    n = len(T)
    assert all(T[0][x] == x and T[x][0] == x for x in range(n)), "identity must be 0"
    for a in range(n):
        assert sorted(T[a]) == list(range(n))
    for a, b, c in itertools.product(range(n), repeat=3):
        assert T[T[a][b]][c] == T[a][T[b][c]]

def generate(T, x0=1, normal=True, cubemode=False):
    n = len(T); K = n - 2
    cells = [(x, y) for x in range(n) for y in range(n)]
    cid = {c: i for i, c in enumerate(cells)}
    nv = 0; names = []
    def new(name):
        nonlocal nv
        nv += 1; names.append(name); return nv
    m = [[[new(f"m t={t} cell=({x},{y}) sym={s}") for s in range(n)] for (x, y) in cells] for t in range(K)]
    def collinear(p, q):
        (x1, y1), (x2, y2) = cells[p], cells[q]
        return x1 == x2 or y1 == y2 or T[x1][y1] == T[x2][y2]
    pairs = [(p, q) for p in range(n * n) for q in range(p + 1, n * n) if not collinear(p, q)]
    E = {}
    for t in range(K):
        for (p, q) in pairs:
            E[(t, p, q)] = new(f"E t={t} cells={cells[p]},{cells[q]}")
    cls = []; tags = []
    def add(c, tag):
        cls.append(c); tags.append(tag)
    def exactly_one(lits, tag):
        add(list(lits), tag + " ALO")
        for a, b in itertools.combinations(lits, 2):
            add([-a, -b], tag + " AMO")
    lines = []
    for x in range(n): lines.append(("row", x, [cid[(x, y)] for y in range(n)]))
    for y in range(n): lines.append(("col", y, [cid[(x, y)] for x in range(n)]))
    for c in range(n): lines.append(("Lsym", c, [cid[(x, y)] for x in range(n) for y in range(n) if T[x][y] == c]))
    for t in range(K):
        for p in range(n * n):
            exactly_one([m[t][p][s] for s in range(n)], f"(1) t={t} cell={cells[p]}")
        for (kind, v, ln) in lines:
            for s in range(n):
                exactly_one([m[t][p][s] for p in ln], f"(2) t={t} {kind}={v} sym={s}")
        for (p, q) in pairs:
            ev = E[(t, p, q)]
            for a in range(n):
                add([-m[t][p][a], -m[t][q][a], ev], f"(3a) t={t}")
                add([-ev, -m[t][p][a], m[t][q][a]], f"(3b) t={t}")
                add([-ev, -m[t][q][a], m[t][p][a]], f"(3b) t={t}")
    for (p, q) in pairs:
        exactly_one([E[(t, p, q)] for t in range(K)], f"(4) cells={cells[p]},{cells[q]}")
    if cubemode:
        # (5') row e identity in every M_t; squares 1..K-1 ordered by M_t(x0,e) strictly increasing.
        # M_0 is left free (it is the square whose e-class is the cube's transversal).
        for t in range(K):
            for y in range(n):
                add([m[t][cid[(0, y)]][y]], f"(5') row e t={t}")
        c0 = cid[(x0, 0)]
        for t in range(1, K - 1):
            for a in range(n):
                for b in range(a + 1):
                    add([-m[t][c0][a], -m[t + 1][c0][b]], f"(5') order t={t}<{t+1}")
    elif normal:
        sym = [s for s in range(n) if s not in (0, x0)]
        for t in range(K):
            for y in range(n):
                add([m[t][cid[(0, y)]][y]], f"(5) row e t={t}")
            add([m[t][cid[(x0, 0)]][sym[t]]], f"(5) order t={t}")
    return nv, cls, tags, names, m, cells

def main():
    g, out = sys.argv[1], sys.argv[2]
    normal = '--no-normal' not in sys.argv
    cubemode = '--cube' in sys.argv
    T = GROUPS[g]()
    check_group(T)
    nv, cls, tags, names, m, cells = generate(T, normal=normal, cubemode=cubemode)
    with open(out, 'w') as f:
        f.write(f"c group {g} order {len(T)}\n")
        f.write(f"p cnf {nv} {len(cls)}\n")
        for c in cls:
            f.write(" ".join(map(str, c)) + " 0\n")
    with open(out + ".map", 'w') as f:
        f.write(f"group {g}\ntable\n")
        for row in T: f.write(" ".join(map(str, row)) + "\n")
        for i, nm in enumerate(names): f.write(f"{i+1} {nm}\n")
        if len(T) <= 6:  # full annotated clause list only for hand-checkable sizes
            f.write("clauses\n")
            for c, tg in zip(cls, tags): f.write(tg + " : " + " ".join(map(str, c)) + "\n")
    print(g, "vars", nv, "clauses", len(cls))

if __name__ == '__main__':
    main()
