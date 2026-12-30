# Real MUBs from an affine plane of order n and a Hadamard matrix of order n (Wocjan-Beth), n = 4.
# Checks: (a) n+1 real orthonormal bases of R^{n^2}, pairwise unbiased;
#         (b) after taking basis 0 as reference, the other bases are +-1 matrices (times 1/n): n mutually unbiased Hadamard matrices;
#         (c) 3-vector pattern counts are determined by the pairwise inner products (mod 4 argument);
#         (d) the 4-vector statistic sum_i x_i y_i z_i w_i is NOT constant (so nothing is forced at the 4-vector level).
import itertools, collections
import numpy as np

# GF(4) = {0,1,a,a+1}, elements 0..3, addition = xor, multiplication table
mul = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
n = 4
pts = [(x, y) for x in range(n) for y in range(n)]
idx = {p: i for i, p in enumerate(pts)}
classes = []
# slopes m in GF(4): y = m x + b ; and vertical x = c
for m in range(n):
    cl = []
    for b in range(n):
        cl.append([idx[(x, mul[m][x] ^ b)] for x in range(n)])
    classes.append(cl)
classes.append([[idx[(c, y)] for y in range(n)] for c in range(n)])
H = np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])
bases = []
for cl in classes:
    B = np.zeros((n*n, n*n))
    r = 0
    for line in cl:
        for h in range(n):
            for j, p in enumerate(line):
                B[r, p] = H[h, j] / 2.0
            r += 1
    bases.append(B)
ok = True
for i, B in enumerate(bases):
    ok &= np.allclose(B @ B.T, np.eye(n*n))
    for j in range(i):
        G = B @ bases[j].T
        ok &= np.allclose(np.abs(G), 1.0 / n)
print("(a) %d real MUBs in R^%d:" % (len(bases), n*n), ok)
# (b) reference basis 0
Hs = [np.rint(n * (bases[0] @ B.T)).astype(int) for B in bases[1:]]
print("(b) +-1 matrices:", all(set(np.unique(M)) <= {-1, 1} for M in Hs),
      " Hadamard:", all((M @ M.T == n*n*np.eye(n*n)).all() for M in Hs),
      " unbiased:", all(set(np.unique(np.abs(Hs[i] @ Hs[j].T))) == {n} for i in range(len(Hs)) for j in range(i)))
# rows of Hs[k] are +-1 vectors of length 16 (coordinates = vectors of basis k+1 expressed in basis 0 ... transposed, same thing)
# (c) three vectors from three different matrices
d = n*n
cnt3 = collections.Counter()
for (i, j, k) in itertools.combinations(range(len(Hs)), 3):
    for x in Hs[i]:
        for y in Hs[j]:
            for z in Hs[k]:
                a = int(((x == y) & (y == z)).sum())
                pred = (d + x @ y + y @ z + z @ x) // 4
                cnt3[(a == pred)] += 1
print("(c) #agree-all = (d + xy + yz + zx)/4 for all triples:", dict(cnt3))
# (d) four vectors from four different matrices
cnt4 = collections.Counter()
for (i, j, k, l) in itertools.combinations(range(len(Hs)), 4):
    for x in Hs[i][:4]:
        for y in Hs[j]:
            for z in Hs[k]:
                xyz = x * y * z
                for w in Hs[l]:
                    signs = (int(np.sign(x@y)), int(np.sign(x@z)), int(np.sign(x@w)), int(np.sign(y@z)), int(np.sign(y@w)), int(np.sign(z@w)))
                    cnt4[(sum(s > 0 for s in signs), int(xyz @ w))] += 1
print("(d) (number of positive pairwise products, sum x y z w) -> count")
for k in sorted(cnt4):
    print("   ", k, cnt4[k])
