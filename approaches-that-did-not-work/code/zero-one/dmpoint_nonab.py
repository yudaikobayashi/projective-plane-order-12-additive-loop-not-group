# The test of dmpoint.py for the non-abelian groups A_4 and D_6 (lines y = g s(x), central translations y -> h y).
# Transversals of  inf + rows {e, id, th}: graphs of h phi, phi a normalised orthomorphism orthogonal to th.
# h phi and h' phi' meet at x iff phi(x) phi'(x)^{-1} = h^{-1} h'.
import pickle, collections, sys, random
from lib import alt4, dihedral, orthogonal
import numpy as np
def maxclique(vs, nb):
    best = [0]
    def rec(size, cand):
        if size > best[0]: best[0] = size
        while cand:
            if size + len(cand) <= best[0]: return
            v = cand.pop()
            rec(size + 1, [u for u in cand if u in nb[v]])
    rec(0, list(vs))
    return best[0]
for name, G in (('A4', alt4()), ('D6', dihedral(6))):
    d = pickle.load(open('orth_%s.pkl' % name, 'rb'))
    orth = d['orth']; adj = d['adj']; N = len(orth)
    random.seed(2)
    for i in random.sample(range(N), 100):
        th = orth[i]; assert th[0] == 0 == G.e and len(set(th)) == 12 and orthogonal(G, th, list(range(12)))
        for j in random.sample(range(N), 200): assert orthogonal(G, th, orth[j]) == (j in adj[i])
    print(name, 'orthomorphisms', N, ' #neighbours -> count:', sorted(collections.Counter(len(a) for a in adj).items()))
    res = collections.Counter()
    for i in range(N):
        Phi = sorted(adj[i])
        if len(Phi) < 9: continue
        cl = []
        for x0 in range(12):
            nb = {a: set() for a in Phi}
            for u, a in enumerate(Phi):
                for b in Phi[:u]:
                    df = G.mul[np.asarray(orth[a]), G.inv[np.asarray(orth[b])]].tolist()
                    if df.count(df[x0]) == 1: nb[a].add(b); nb[b].add(a)
            cl.append(maxclique(Phi, nb))
        res[(len(Phi), min(cl), max(cl))] += 1
    print('  nets with >= 9 neighbours: (#neighbours, min max-clique, max max-clique) -> count', sorted(res.items()), ' needed 9')
