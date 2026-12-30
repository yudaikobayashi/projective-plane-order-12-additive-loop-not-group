# Difference matrices over G = Z_3 x Z_2^2 (data: ../multiclass/orth12.pkl, complete list of
# normalised orthomorphisms and their orthogonality graph).  Net of rows 0, id, th_1..th_c with the centre class inf.
# Its transversals are the graphs of phi + g, phi a common neighbour of th_1..th_c, g in G.
# A plane containing the (c+3)-net needs 10 - c further parallel classes, i.e. 12(10 - c) transversals: #common neighbours >= 10 - c.
import pickle, collections
d = pickle.load(open('../multiclass/orth12.pkl', 'rb'))
orth = d['orth']; adj = [set(int(j) for j in a) for a in d['adj']]
N = len(orth)
# verify the data: orthomorphisms and adjacency (sample) 
add = d['add']; neg = d['neg']
def isperm(v): return len(set(v)) == 12
import random
random.seed(1)
for i in random.sample(range(N), 300):
    th = orth[i]
    assert isperm(th) and isperm([add[th[x]][neg[x]] for x in range(12)]) and th[0] == 0
    for j in random.sample(range(N), 300):
        a = isperm([add[th[x]][neg[orth[j][x]]] for x in range(12)])
        assert a == (j in adj[i])
print('orthomorphisms', N, 'data verified on a sample')
deg = collections.Counter(len(a) for a in adj)
print('c=1 (4-net inf+3 rows): #common neighbours -> #nets', sorted(deg.items()), ' needed >= 9')
c2 = collections.Counter(); c3 = collections.Counter(); c4 = collections.Counter()
for i in range(N):
    for j in adj[i]:
        if j > i: c2[len(adj[i] & adj[j])] += 1
print('c=2 (5-net inf+4 rows):', sorted(c2.items()), ' needed >= 8')
for t in d['k3']:
    a, b, c = map(int, t); c3[len(adj[a] & adj[b] & adj[c])] += 1
print('c=3 (6-net inf+5 rows):', sorted(c3.items()), ' needed >= 7')
for t in d['k4']:
    a, b, c, e = map(int, t); c4[len(adj[a] & adj[b] & adj[c] & adj[e])] += 1
print('c=4 (7-net inf+6 rows):', sorted(c4.items()), ' needed >= 6')
