# Hall plane of order 16 (Hall system over F4) and PG(2,4)-type checks; Fano rate and Desargues agreement count.
import numpy as np, itertools
from planes9 import tables, dual
# F4 = {0,1,w,w+1} coded 0,1,2,3 ; add = xor
def m4(a,b):
    if a==0 or b==0: return 0
    lg={1:0,2:1,3:2}; ex=[1,2,3]
    return ex[(lg[a]+lg[b])%3]
def inv4(a): return {1:1,2:3,3:2}[a]
# irreducible x^2 + r x + s over F4 (char 2: f(x)=x^2 - r x - s = x^2 + r x + s)
irr=[(r,s) for r in range(4) for s in range(4) if all((m4(x,x)^m4(r,x)^s)!=0 for x in range(4))]
r,s=irr[0]
def f(x): return m4(x,x)^m4(r,x)^s
def hmul(a,b):
    a1,a2=a; b1,b2=b
    if b2==0: return (m4(a1,b1), m4(a2,b1))
    return (m4(a1,b1)^m4(m4(a2,inv4(b2)),f(b1)), m4(a1,b2)^m4(a2,b1)^m4(a2,r))
E=[(x,y) for x in range(4) for y in range(4)]; ix={e:i for i,e in enumerate(E)}
def add(a,b): return (a[0]^b[0],a[1]^b[1])
def plane(mul,q=16):
    lines=[]
    for m in E:
        for b in E:
            lines.append(frozenset([q*ix[x]+ix[add(mul(x,m),b)] for x in E]+[q*q+ix[m]]))
    for c in E:
        lines.append(frozenset([q*ix[c]+y for y in range(q)]+[q*q+q]))
    lines.append(frozenset(range(q*q,q*q+q+1)))
    return lines
def check(lines,N,k):
    assert len(lines)==N and all(len(l)==k for l in lines)
    cnt=np.zeros((N,N),dtype=int)
    for l in lines:
        l=list(l); cnt[np.ix_(l,l)]+=1
    return (cnt[~np.eye(N,dtype=bool)]==1).all()
def stats(name,lines,N,k,S=300000,seed=7):
    rng=np.random.default_rng(seed)
    join,meet,inc=tables(lines,N)
    L=np.array([sorted(l) for l in lines]); D=np.array([[j for j in range(N) if inc[p,j]] for p in range(N)])
    q=np.array([rng.choice(N,4,replace=False) for _ in range(100000)])
    a,b,c,d=q.T
    ok=~(inc[c,join[a,b]]|inc[d,join[a,b]]|inc[d,join[a,c]]|inc[d,join[b,c]])
    a,b,c,d=a[ok],b[ok],c[ok],d[ok]
    x=meet[join[a,b],join[c,d]]; y=meet[join[a,c],join[b,d]]; z=meet[join[a,d],join[b,c]]
    fano=inc[z,join[x,y]].mean()
    O=rng.integers(0,N,S); li=np.argsort(rng.random((S,k)),axis=1)[:,:3]; l=D[O[:,None],li]
    pick=lambda i: L[l[:,i],rng.integers(0,k,S)]
    A1,A2,A3,B1,B2=pick(0),pick(1),pick(2),pick(0),pick(1)
    ok=(A1!=O)&(A2!=O)&(A3!=O)&(B1!=O)&(B2!=O)&(A1!=B1)&(A2!=B2)
    O,A1,A2,A3,B1,B2,l=O[ok],A1[ok],A2[ok],A3[ok],B1[ok],B2[ok],l[ok]
    a12,a13,a23,b12=join[A1,A2],join[A1,A3],join[A2,A3],join[B1,B2]
    nc=a12!=a13
    P12=meet[a12,b12]; X=meet[l[:,2],b12]
    c=np.zeros(len(O),dtype=int); m=np.zeros(len(O),dtype=int)
    for t in range(k):
        B3=L[l[:,2],t]; good=(B3!=O)&(B3!=A3)&(B3!=X)
        B3s=np.where(good,B3,A1)
        fz=meet[a23,join[B2,B3s]]; P13=meet[a13,join[B1,B3s]]; g=meet[a23,join[P12,P13]]
        c+=good&(fz==g); m+=good
    c=c[(m==k-3)&nc]
    h=np.bincount(c,minlength=k-2)/len(c)
    print("%-10s order %d: Fano rate %.4f; Desargues agreements among %d: mean %.3f (null 1), P(c=0,1,2,3,4) %s, P(c=all) %.4f"%(name,k-1,fano,k-3,c.mean(),np.round(h[:5],3).tolist(),h[k-3]),flush=True)
if __name__=="__main__":
    Hl=plane(hmul); print("Hall16 plane axioms:",check(Hl,273,17), "(r,s)=",(r,s))
    stats("Hall16",Hl,273,17)
    stats("dualHall16",dual(Hl,273),273,17)
    from planes9 import all_planes
    for nm,ln in all_planes().items(): stats(nm,ln,91,10)
