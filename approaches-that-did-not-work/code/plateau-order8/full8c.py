import pickle, networkx as nx
from collections import Counter
from itertools import combinations
from quad8 import points_of
def gorder(gens,cap):
    gens=list(set(gens)); idt=tuple(range(9)); seen={idt}; fr=[idt]
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                k=tuple(h[g[i]] for i in range(9))
                if k not in seen:
                    seen.add(k); nf.append(k)
                    if len(seen)>cap: return cap+1
        fr=nf
    return len(seen)
for ci in (0,5):
    D=pickle.load(open("tree8_%d.pkl"%ci,"rb")); F,nodes=D["F"],D["nodes"]
    tab=Counter()
    for i in range(len(nodes[8])):
        blocks=[];d=8;idx=i
        while d>0:
            par,b=nodes[d][idx];blocks.append((d-1,b));idx=par;d-=1
        pts=points_of(F,blocks)
        # nucleus: the vertex N such that for each matching, removing N's edge ... find by closed count: use all candidates
        res=[]
        for N in range(10):
            others=[x for x in range(10) if x!=N]; ix={x:j for j,x in enumerate(others)}
            gens=[]
            for p in pts:
                perm=list(range(9))
                for a,b in p:
                    if a==N or b==N: continue
                    perm[ix[a]]=ix[b]; perm[ix[b]]=ix[a]
                gens.append(tuple(perm))
            res.append(gorder(gens,600))
        G=nx.Graph(); G.add_nodes_from(range(63))
        for x in range(63):
            for y in range(x):
                if not pts[x]&pts[y]: G.add_edge(x,y)
        k9=sum(1 for c in nx.find_cliques(G) if len(c)==9)
        tab[(k9, tuple(sorted(res)))]+=1
    print("class",ci)
    for k,v in tab.items(): print("  #K9",k[0]," group orders over the 10 choices of N (cap 600):",k[1]," x",v)
