# class 0 (P = nucleus pattern): each known point on a secant P-c gives an involution of the 9-set C = V u {Q} fixing c.
# order of the group generated (cap 20000), for nodes at each depth; compare alive vs dead.
import pickle
from collections import Counter
from quad8 import points_of, quad_stats
P,Q=8,9
def invol(pt):
    perm=list(range(10))
    for a,b in pt:
        perm[a]=b; perm[b]=a
    c=perm[P]; perm[c]=c; perm[P]=P
    # relabel: points 0..7 and Q=9 -> index 8
    m={i:i for i in range(8)}; m[9]=8
    out=[0]*9
    for x in list(range(8))+[9]:
        out[m[x]]=m[perm[x]]
    return tuple(out)
def gorder(gens,cap=20000):
    gens=list(set(gens))
    idt=tuple(range(9)); seen={idt}; fr=[idt]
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
if __name__=='__main__':
    for ci in (0,2,5):
        D=pickle.load(open("tree8_%d.pkl"%ci,"rb")); F,nodes=D["F"],D["nodes"]
        alive=[[k]*len(nodes[k]) for k in range(len(nodes))]
        for k in range(len(nodes)-1,0,-1):
            for i,(par,blk) in enumerate(nodes[k]):
                alive[k-1][par]=max(alive[k-1][par],alive[k][i])
        print("class",ci)
        for k in range(len(nodes)):
            tab=Counter()
            for i in range(len(nodes[k])):
                blocks=[];d=k;idx=i
                while d>0:
                    par,b=nodes[d][idx];blocks.append((d-1,b));idx=par;d-=1
                pts=points_of(F,blocks)
                c=quad_stats(pts)
                go=gorder([invol(p) for p in pts])
                tab[(alive[k][i], c["closed"], c["open"], c["pend2"], go)]+=1
            print(" depth",k)
            for key in sorted(tab):
                if key[2]==0: print("   alive-to %d closed %d open %d pend2 %d  |group| %s : x%d"%(key+(tab[key],)))
            ops=Counter()
            for key in tab:
                if key[2]>0: ops[(key[0]==8, key[4])]+=tab[key]
            print("   open>0 nodes (full?,|group|):",dict(ops))
