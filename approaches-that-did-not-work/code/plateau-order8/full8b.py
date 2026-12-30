# invariants of the depth-8 systems (63 perfect matchings of K10): local 1-factorization type at each of the 45 secants,
# automorphism group order (networkx), isomorphism classes.
import pickle, networkx as nx, sys
from collections import Counter
from itertools import combinations
from quad8 import points_of
def local_types(pts):
    out=[]
    for e in combinations(range(10),2):
        ms=[p-{e} for p in pts if e in p]
        assert len(ms)==7
        t=0
        for A,B in combinations(ms,2):
            # count 4-cycles in union
            adj={}
            for a,b in list(A)+list(B):
                adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
            seen=set(); cyc=[]
            for v in adj:
                if v in seen: continue
                c=0; st=[v]; seen.add(v)
                while st:
                    x=st.pop(); c+=1
                    for y in adj[x]:
                        if y not in seen: seen.add(y); st.append(y)
                cyc.append(c)
            if sorted(cyc)==[4,4]: t+=1
        out.append(t)
    return out
def graph(pts):
    G=nx.Graph()
    for v in range(10): G.add_node(("v",v),t=0)
    for i,p in enumerate(pts):
        G.add_node(("m",i),t=1)
    for e in combinations(range(10),2):
        G.add_node(("e",e),t=2); G.add_edge(("e",e),("v",e[0])); G.add_edge(("e",e),("v",e[1]))
    for i,p in enumerate(pts):
        for e in p: G.add_edge(("m",i),("e",e))
    return G
res={}
for ci in (0,5):
    D=pickle.load(open("tree8_%d.pkl"%ci,"rb")); F,nodes=D["F"],D["nodes"]
    tab=Counter(); reps={}
    for i in range(len(nodes[8])):
        blocks=[];d=8;idx=i
        while d>0:
            par,b=nodes[d][idx];blocks.append((d-1,b));idx=par;d-=1
        pts=points_of(F,blocks)
        lt=local_types(pts)
        key=tuple(sorted(Counter(lt).items()))
        tab[key]+=1; reps.setdefault(key,pts)
    print("class",ci,"secant types {#(4,4) pairs: #secants} :")
    for k,v in tab.items(): print("   ",dict(k),"x",v)
    res[ci]=reps
pickle.dump(res,open("full8_reps.pkl","wb"))
