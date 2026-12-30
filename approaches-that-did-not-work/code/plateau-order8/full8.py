# depth-8 nodes: is the secant structure a genuine hyperoval of a plane?  (non-joined graph must split into 28 K9)
import pickle, networkx as nx
from collections import Counter
from quad8 import points_of, quad_stats
from grp8 import invol, gorder
for ci in (0,5):
    D=pickle.load(open("tree8_%d.pkl"%ci,"rb")); F,nodes=D["F"],D["nodes"]
    tab=Counter()
    for i in range(len(nodes[8])):
        blocks=[];d=8;idx=i
        while d>0:
            par,b=nodes[d][idx];blocks.append((d-1,b));idx=par;d-=1
        pts=points_of(F,blocks)
        assert len(set(pts))==63
        G=nx.Graph(); G.add_nodes_from(range(63))
        for x in range(63):
            for y in range(x):
                if not pts[x]&pts[y]: G.add_edge(x,y)
        cl=[c for c in nx.find_cliques(G)]
        k9=[c for c in cl if len(c)==9]
        # edges covered exactly once by K9s?
        cov=Counter()
        for c in k9:
            for a in c:
                for b in c:
                    if a<b: cov[(a,b)]+=1
        ok = len(k9)==28 and len(cov)==G.number_of_edges() and all(v==1 for v in cov.values())
        tab[(G.number_of_edges(), len(k9), max(len(c) for c in cl), ok)]+=1
    print("class",ci,"(nonjoined edges, #K9, max clique, plane?) :",dict(tab))
