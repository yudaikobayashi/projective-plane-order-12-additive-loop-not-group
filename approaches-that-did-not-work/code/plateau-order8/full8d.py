import pickle, networkx as nx
from collections import Counter
from quad8 import points_of
from full8c import gorder
for ci in (0,5):
    D=pickle.load(open("tree8_%d.pkl"%ci,"rb")); F,nodes=D["F"],D["nodes"]
    gen=[[0,0] for _ in nodes[8]]
    rep=None
    for i in range(len(nodes[8])):
        blocks=[];d=8;idx=i
        while d>0:
            par,b=nodes[d][idx];blocks.append((d-1,b));idx=par;d-=1
        pts=points_of(F,blocks)
        G=nx.Graph(); G.add_nodes_from(range(63))
        for x in range(63):
            for y in range(x):
                if not pts[x]&pts[y]: G.add_edge(x,y)
        k9=sum(1 for c in nx.find_cliques(G) if len(c)==9)
        gen[i]=[1,0] if k9==28 else [0,1]
        if k9==1 and rep is None: rep=pts
    cur=gen
    print("class",ci)
    for k in range(8,-1,-1):
        tab=Counter(tuple(x) for x in cur if x!=[0,0])
        print("  depth",k,"nodes with full descendants (genuine,spurious):",dict(sorted(tab.items())))
        if k==0: break
        up=[[0,0] for _ in nodes[k-1]]
        for i,(par,blk) in enumerate(nodes[k]):
            up[par][0]+=cur[i][0]; up[par][1]+=cur[i][1]
        cur=up
    # group of a spurious representative, per nucleus candidate
    for N in range(10):
        others=[x for x in range(10) if x!=N]; ix={x:j for j,x in enumerate(others)}
        gens=[]
        for p in rep:
            perm=list(range(9))
            for a,b in p:
                if a==N or b==N: continue
                perm[ix[a]]=ix[b]; perm[ix[b]]=ix[a]
            gens.append(tuple(perm))
        go=gorder(gens,400000)
        if N in (0,8,9): print("   spurious rep, N =",N,"group order",go)
