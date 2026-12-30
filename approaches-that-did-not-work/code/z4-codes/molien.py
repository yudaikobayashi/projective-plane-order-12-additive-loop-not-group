# Molien series of the group for symmetrized weight enumerators of Type II Z4 codes (and with the swap a<->c).
import numpy as np, itertools
eta = np.exp(2j*np.pi/8)
M = np.array([[1,2,1],[1,0,-1],[1,-2,1]], dtype=complex)/2
D = np.diag([1, eta, -1])
Sw = np.array([[0,0,1],[0,1,0],[1,0,0]], dtype=complex)
def closure(gens):
    key = lambda g: tuple(np.round(g.flatten(), 6).view(float).round(6) + 0.0)
    seen = {key(np.eye(3, dtype=complex)): np.eye(3, dtype=complex)}; front = [np.eye(3, dtype=complex)]
    while front:
        new = []
        for g in front:
            for h in gens:
                x = g @ h; k = key(x)
                if k not in seen: seen[k] = x; new.append(x)
        front = new
        if len(seen) > 200000: raise SystemExit('too big')
    return list(seen.values())
def molien(G, dmax):
    # coefficient of t^d in 1/det(1 - t g): complete homogeneous symmetric polynomial of eigenvalues
    out = np.zeros(dmax + 1, dtype=complex)
    for g in G:
        ev = np.linalg.eigvals(g)
        c = np.zeros(dmax + 1, dtype=complex); c[0] = 1
        for l in ev:
            for d in range(1, dmax + 1): c[d] += l * c[d - 1]
        out += c
    return np.round((out / len(G)).real, 6)
for name, gens in (('Type II swe <M,D>', [M, D]), ('with swap', [M, D, Sw])):
    G = closure(gens); m = molien(G, 168)
    print(name, '|G| =', len(G), ' dims at 8,16,24,32,40,48:', [int(m[d]) for d in (8,16,24,32,40,48)], ' at 24:', int(m[24]), ' at 160:', m[160])
