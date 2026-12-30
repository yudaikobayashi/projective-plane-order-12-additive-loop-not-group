# The four projective planes of order 9: PG(2,9), Hall, dual Hall, Hughes.  Each returned as list of lines (frozensets of points 0..90).
import itertools, numpy as np

# F9 = F3[i], i^2 = -1.  element = (a,b) = a + b i, coded as 3a+b
def fadd(x, y): return ((x // 3 + y // 3) % 3) * 3 + (x % 3 + y % 3) % 3
def fneg(x): return ((-(x // 3)) % 3) * 3 + (-(x % 3)) % 3
def fmul(x, y):
    a, b, c, d = x // 3, x % 3, y // 3, y % 3
    return ((a * c - b * d) % 3) * 3 + (a * d + b * c) % 3
SQ = {fmul(x, x) for x in range(1, 9)}
def fcube(x): return fmul(x, fmul(x, x))
def nmul(x, y):  # right nearfield: (x+y)o z = x o z + y o z
    if y == 0 or x == 0: return 0
    return fmul(x, y) if y in SQ else fmul(fcube(x), y)
F3 = [0, 3, 6]  # a + 0 i  (a = 0,1,2)

def check_plane(lines, N=91, k=10):
    assert len(lines) == N and all(len(l) == k for l in lines)
    cnt = np.zeros((N, N), dtype=int)
    for l in lines:
        l = list(l)
        for a in l:
            for b in l:
                cnt[a, b] += 1
    off = cnt[~np.eye(N, dtype=bool)]
    assert (off == 1).all()
    return True

def affine_to_proj(mul):
    # affine points (x,y) -> 9x+y ; infinite points 81+m (slope m), 90 = vertical
    lines = []
    for m in range(9):
        for b in range(9):
            lines.append(frozenset([9 * x + fadd(mul(x, m), b) for x in range(9)] + [81 + m]))
    for c in range(9):
        lines.append(frozenset([9 * c + y for y in range(9)] + [90]))
    lines.append(frozenset(range(81, 91)))
    return lines

def dual(lines, N=91):
    # points of dual = lines; lines of dual = points
    return [frozenset(j for j, l in enumerate(lines) if p in l) for p in range(N)]

def hughes():
    # points: triples over N mod right multiplication
    reps = {}; pts = []
    for v in itertools.product(range(9), repeat=3):
        if v == (0, 0, 0) or v in reps: continue
        idx = len(pts); pts.append(v)
        for k in range(1, 9):
            reps[tuple(nmul(c, k) for c in v)] = idx
    assert len(pts) == 91
    # Singer cycle of PG(2,3): companion matrix of a primitive cubic over F3
    def f3(a): return [0, 3, 6][a % 3]
    for coeffs in itertools.product(range(3), repeat=3):
        A = [[0, 1, 0], [0, 0, 1], list(coeffs)]
        M = np.array(A); P = np.eye(3, dtype=int); order = None
        for e in range(1, 27):
            P = (P @ M) % 3
            if (P == np.eye(3, dtype=int) * P[0, 0]).all() and P[0, 0] != 0 and (P - np.diag(np.diag(P)) == 0).all():
                order = e; break
        if order == 13: break
    def apply(A, v):
        out = []
        for row in A:
            s = 0
            for a, x in zip(row, v):
                t = x if a == 1 else (fneg(x) if a == 2 else 0)
                s = fadd(s, t)
            out.append(s)
        return tuple(out)
    ts = [3] + [t for t in range(9) if t not in F3]   # 1 = element 3 (a=1,b=0)
    lines = []
    for t in ts:
        base = [v for v in pts if fadd(fadd(v[0], nmul(t, v[1])), v[2]) == 0]
        cur = base
        for m in range(13):
            lines.append(frozenset(reps[v] for v in cur))
            cur = [apply(A, v) for v in cur]
    return lines

def all_planes():
    P = {}
    P["PG(2,9)"] = affine_to_proj(fmul)
    P["Hall"] = affine_to_proj(nmul)
    P["dualHall"] = dual(P["Hall"])
    P["Hughes"] = hughes()
    for k, v in P.items(): check_plane(v)
    return P

def tables(lines, N=91):
    join = np.full((N, N), -1, dtype=np.int16)
    for j, l in enumerate(lines):
        l = list(l)
        for a in l:
            for b in l:
                if a != b: join[a, b] = j
    inc = np.zeros((N, N), dtype=bool)  # inc[p, line]
    for j, l in enumerate(lines):
        for p in l: inc[p, j] = True
    meet = np.full((N, N), -1, dtype=np.int16)
    D = dual(lines)
    for p, ls in enumerate(D):
        ls = list(ls)
        for a in ls:
            for b in ls:
                if a != b: meet[a, b] = p
    return join, meet, inc

if __name__ == "__main__":
    P = all_planes()
    for k, v in P.items(): print(k, "ok", len(v))
