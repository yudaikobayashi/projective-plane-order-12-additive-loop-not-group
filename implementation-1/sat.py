# sat.py NAME CASE : does the 3-net of the Cayley table NAME lie in an affine plane of order n?
# Lines other than rows/columns/symbols = 120 (n^2-2n... = n(n-2)) transversals pairwise sharing <=1 cell.
# Symmetry breaking: orbits of transversals under the paratopism group of the group table; CASE i = "rep of orbit i is a line,
# no line from orbits < i". Result appended to res/NAME.txt (resumable: finished cases are skipped by run.sh).
import sys, os, itertools, time, numpy as np
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
name=sys.argv[1]; case=int(sys.argv[2])
L=open(f'tables/{name}.txt').read().split(); n=int(L[0]); M=np.array(L[1:],dtype=int).reshape(n,n)
T=np.loadtxt(f'tr/{name}.txt',dtype=np.int16); NT=len(T)
inv=[int(np.where(M[x]==0)[0][0]) for x in range(n)]
def orbits():
    fn=f'orb/{name}.npy'
    if os.path.exists(fn): return np.load(fn)
    # automorphisms
    gens=[]; S={0}
    def span(g):
        S={0}; fr=[0]
        while fr:
            nf=[]
            for a in fr:
                for b in g:
                    c=int(M[a][b])
                    if c not in S: S.add(c); nf.append(c)
            fr=nf
        return S
    for x in range(1,n):
        if x not in span(gens): gens.append(x)
    auts=[]
    for img in itertools.product(range(1,n),repeat=len(gens)):
        phi={0:0}; ok=True; fr=[0]
        for g,i in zip(gens,img): pass
        while fr and ok:
            nf=[]
            for a in fr:
                for g,i in zip(gens,img):
                    c=int(M[a][g]); d=int(M[phi[a]][i])
                    if c in phi:
                        if phi[c]!=d: ok=False;break
                    else: phi[c]=d; nf.append(c)
                if not ok:break
            fr=nf
        if ok and len(set(phi.values()))==n and all(phi[int(M[a][b])]==M[phi[a]][phi[b]] for a in range(n) for b in range(n)):
            auts.append([phi[a] for a in range(n)])
    print('|Aut|=',len(auts),flush=True)
    # cell maps as functions on theta arrays
    key={T[i].tobytes():i for i in range(NT)}
    def apply(f):  # f: (x,y)->(x',y'); returns permutation of transversal indices
        X=np.arange(n)
        out=np.empty(NT,dtype=np.int64)
        xs=np.empty((n,n),dtype=int); ys=np.empty((n,n),dtype=int)
        for x in range(n):
            for y in range(n): xs[x,y],ys[x,y]=f(x,y)
        for i in range(NT):
            th=T[i]; nx=xs[X,th]; ny=ys[X,th]; t=np.empty(n,dtype=np.int16); t[nx]=ny
            out[i]=key[t.tobytes()]
        return out
    maps=[]
    g2=gens
    for a in g2: maps.append(lambda x,y,a=a:(int(M[a][x]),y)); maps.append(lambda x,y,a=a:(x,int(M[y][a])))
    for al in auts: maps.append(lambda x,y,al=al:(al[x],al[y]))
    maps.append(lambda x,y:(inv[y],inv[x])); maps.append(lambda x,y:(int(M[x][y]),inv[y]))
    par=np.arange(NT)
    def find(a):
        while par[a]!=a:
            par[a]=par[par[a]]; a=par[a]
        return a
    for f in maps:
        p=apply(f)
        for i in range(NT):
            a,b=find(i),find(int(p[i]))
            if a!=b: par[max(a,b)]=min(a,b)
    root=np.array([find(i) for i in range(NT)])
    os.makedirs('orb',exist_ok=True); np.save(fn,root); return root
root=orbits(); reps=sorted(set(root.tolist()))
if case<0: print(name,'NT',NT,'orbits',len(reps),'sizes',[int((root==r).sum()) for r in reps]); sys.exit()
r0=reps[case]; t0=time.time()
X=np.arange(n)
inc=np.zeros((NT,n*n),dtype=np.int8)
for x in range(n): inc[np.arange(NT),x*n+T[:,x]]=1
meet=inc@inc[r0].astype(np.int32)
ok=(meet<=1)&(root>=r0); ok[r0]=False
idx=np.where(ok)[0]; var={int(t):k+1 for k,t in enumerate(idx)}
print(name,'case',case,'rep',r0,'candidates',len(idx),flush=True)
# items: noncollinear pairs not covered by T0
cells0=set(int(x*n+T[r0][x]) for x in range(n))
items={}
for t in idx:
    cs=[x*n+int(T[t][x]) for x in range(n)]
    v=var[int(t)]
    for a,b in itertools.combinations(cs,2): items.setdefault((a,b),[]).append(v)
need=0; s=Cadical195(); top=len(idx); dead=False
for a in range(n*n):
    for b in range(a+1,n*n):
        xa,ya,xb,yb=a//n,a%n,b//n,b%n
        if xa==xb or ya==yb or M[xa][ya]==M[xb][yb]: continue
        if a in cells0 and b in cells0: continue
        need+=1; lits=items.get((a,b),[])
        if not lits: dead=True; break
        s.add_clause(lits)
        if len(lits)>1:
            if len(lits)<=6:
                for u,v in itertools.combinations(lits,2): s.add_clause([-u,-v])
            else:
                enc=CardEnc.atmost(lits,1,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv)
                for c in enc.clauses: s.add_clause(c)
    if dead: break
if dead: res='UNSAT(item without option)'
else:
    print('items',need,'vars',top,'encode time %.0f'%(time.time()-t0),flush=True)
    r=s.solve(); res='SAT' if r else 'UNSAT'
    if r:
        m=set(l for l in s.get_model() if 0<l<=len(idx)); sol=[int(idx[l-1]) for l in sorted(m)]+[int(r0)]
        open(f'res/{name}_sol_{case}.txt','w').write(' '.join(map(str,sol)))
os.makedirs('res',exist_ok=True)
open(f'res/{name}.txt','a').write(f'{case} {res} cand={len(idx)} time={time.time()-t0:.0f}\n'); print(res)
