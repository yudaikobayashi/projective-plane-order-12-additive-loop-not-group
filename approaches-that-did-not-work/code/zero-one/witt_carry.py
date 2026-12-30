# Check of the "Witt carry" form of the duality on McKay's 7-net of order 12, p = 3.
# For a relation f of a net K (sum_i f_i(L_i(P)) = 0 in F_3) let F_i = f_i o L_i, tau = Teichmueller lift (0, 1, -1),
# Psi = (sum_i tau(F_i)) / 3.  Then  Psi = -W_3(F_1..F_k) (mod 3),  W_3 = ((sum x)^3 - sum x^3)/3,
# the sums of Psi over the lines of class i are f_i + const, and Psi has the same sum on every transversal (tautology).
import sys, itertools
import numpy as np
from lib import rank_mod, nullspace_mod
exec(open('mckay12.py').read().split("for a in range(k):")[0])
def inc(sub):
    A = np.zeros((n * n, len(sub) * n), dtype=np.int64)
    for c, i in enumerate(sub):
        A[np.arange(n * n), c * n + cls[i].ravel()] = 1
    return A
for sub in [(0, 1, 2), (0, 1, 2, 3, 4, 5), tuple(range(7))]:
    A = inc(sub); B = nullspace_mod(A, 3); ok = True; outside = 0
    rk = rank_mod(A.T, 3)
    for f in B:
        tau = np.where(f == 2, -1, f)
        F = np.array([tau[c * n + cls[i].ravel()] for c, i in enumerate(sub)])       # integers 0, 1, -1
        s = F.sum(axis=0); assert (s % 3 == 0).all()
        Psi = (s // 3) % 3
        W = ((s ** 3 - (F ** 3).sum(axis=0)) // 3) % 3
        ok &= bool(((Psi + W) % 3 == 0).all())
        for c, i in enumerate(sub):
            ls = np.array([Psi[cls[i].ravel() == a].sum() for a in range(n)]) % 3
            ok &= len(set(((ls - f[c * n:(c + 1) * n]) % 3).tolist())) == 1
        if rank_mod(np.vstack([A.T, Psi]), 3) > rk: outside += 1
    print('subnet', sub, 'relations', len(B), ' formula and line sums hold:', ok, ' basis relations whose Psi is outside the span of the lines:', outside)
