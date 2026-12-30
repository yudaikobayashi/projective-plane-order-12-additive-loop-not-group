# Necessary condition for the net  inf + rows {0, id, th_1..th_c}  (order 12, G = Z_3 x Z_2^2) to lie in an affine plane:
# through the point (x0, y0) pass 10 - c lines of the missing classes; each is the graph of phi + g (phi a common neighbour),
# g = y0 - phi(x0), and two of them meet only in (x0, y0):  phi - phi' takes its value at x0 nowhere else.
# So the graph Gamma_{x0} on the common neighbours must have a clique of size 10 - c, for every x0.
import pickle, collections, sys
d = pickle.load(open('../multiclass/orth12.pkl', 'rb'))
orth = d['orth']; adj = [set(int(j) for j in a) for a in d['adj']]
add = d['add']; neg = d['neg']; N = len(orth)
def diff(a, b): return [int(add[orth[a][x]][neg[orth[b][x]]]) for x in range(12)]
def maxclique(vs, nb):
    best = [0]
    def rec(size, cand):
        if size > best[0]: best[0] = size
        if size + len(cand) <= best[0]: return
        cand = list(cand)
        while cand:
            if size + len(cand) <= best[0]: return
            v = cand.pop()
            rec(size + 1, [u for u in cand if u in nb[v]])
    rec(0, vs)
    return best[0]
def gamma(Phi, x0):
    nb = {a: set() for a in Phi}
    for i, a in enumerate(Phi):
        for b in Phi[:i]:
            df = diff(a, b)
            if df.count(df[x0]) == 1: nb[a].add(b); nb[b].add(a)
    return nb
res1 = collections.Counter()
for i in range(N):
    Phi = sorted(adj[i])
    if len(Phi) < 9: continue
    cl = tuple(maxclique(Phi, gamma(Phi, x0)) for x0 in range(12))
    res1[(len(Phi), min(cl), max(cl))] += 1
print('c=1, nets with >= 9 common neighbours: (#neighbours, min over x0 of max clique, max over x0) -> count; needed 9')
for k, v in sorted(res1.items()): print('  ', k, v)
res2 = collections.Counter()
for i in range(N):
    for j in adj[i]:
        if j < i: continue
        Phi = sorted(adj[i] & adj[j])
        if len(Phi) < 8: continue
        cl = tuple(maxclique(Phi, gamma(Phi, x0)) for x0 in range(12))
        res2[(len(Phi), min(cl), max(cl))] += 1
print('c=2, nets with >= 8 common neighbours: needed 8')
for k, v in sorted(res2.items()): print('  ', k, v)
