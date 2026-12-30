# Reduced exact LP for the weight distribution of D = C^perp (plane of order n = 0 mod 4, 2-rank r).
# Equalities eliminated exactly (flint rref, pivots on HIGH weights so free vars = low weights), then
# float HiGHS on the reduced system (exploration) and, with 'exact', exact fmpq phase-1 simplex.
# usage: python lpx.py n r [zA=..] [zB=..] [eq] [bruen] [exact] [min=A14|max=A14]
import sys, time
from math import comb
from flint import fmpq_mat, fmpq
def kraw(v, i, w):
    return sum((-1)**j*comb(w,j)*comb(v-w,i-j) for j in range(0,min(i,w)+1) if i-j<=v-w)
def build(n, r, zA=(), zB=(), eq=False, bruen=True, lines=True):
    v=n*n+n+1; k=v-r; ws=list(range(n+2,v,2)); nv=len(ws); idx={w:t for t,w in enumerate(ws)}
    two_k=2**k; half=(v-1)//2
    EQ=[]; GE=[]   # (dict, rhs): sum d x = rhs ; sum d x >= rhs
    EQ.append(({idx[w]:1 for w in ws}, two_k-1))
    for i in range(1,half+1):
        d={idx[w]:kraw(v,i,w) for w in ws}; k0=comb(v,i)
        if i<=n or i%4 in (2,3) or i in zB: EQ.append((d,-k0))
        elif i==n+1: EQ.append((d,two_k*v-k0))
        else:
            lo=0
            if lines and i==2*n: lo=comb(v,2)            # L+L'
            GE.append((d, two_k*lo-k0))
    for w in ws:
        if w%4==0:
            d={idx[u]:-kraw(v,w,u) for u in ws}; d[idx[w]]+=two_k
            (EQ if eq else GE).append((d,comb(v,w)))
    for w in zA: EQ.append(({idx[w]:1},0))
    if bruen: EQ.append(({idx[v-n-3]:1},0))
    return ws, EQ, GE
def reduce(ws, EQ, GE):
    nv=len(ws)
    # column order reversed: column c <-> variable nv-1-c
    M=fmpq_mat(len(EQ),nv+1)
    for a,(d,b) in enumerate(EQ):
        for j,c in d.items(): M[a,nv-1-j]=c
        M[a,nv]=b
    R,rk=M.rref()
    piv=[]
    for a in range(rk):
        c=0
        while c<=nv and R[a,c]==0: c+=1
        if c==nv: return None
        piv.append(c)
    ps=set(piv); freec=[c for c in range(nv) if c not in ps]
    free=[nv-1-c for c in freec]            # variable indices (weights high->low order)
    fi={j:t for t,j in enumerate(free)}
    expr={}
    for a,c in enumerate(piv):
        expr[nv-1-c]=({fi[nv-1-f]:-R[a,f] for f in freec if R[a,f]!=0}, R[a,nv])
    for j in free: expr[j]=({fi[j]:fmpq(1)},fmpq(0))
    rows=[]
    for j in range(nv):
        d,c=expr[j]; rows.append((dict(d),-c,'A%d'%ws[j]))
    for gi,(d0,b) in enumerate(GE):
        d={}; c=fmpq(0)
        for j,co in d0.items():
            dj,cj=expr[j]; c+=co*cj
            for f,x in dj.items(): d[f]=d.get(f,0)+co*x
        d={f:x for f,x in d.items() if x!=0}
        rows.append((d,b-c,'G%d'%gi))
    return free, expr, rows
def highs(rows, nf, obj=None, sense=1):
    import numpy as np
    from scipy.optimize import linprog
    A=np.zeros((len(rows),nf)); b=np.zeros(len(rows))
    scale=[1.0]*nf
    # column scaling: use magnitude of constant terms / coefs heuristically
    for t in range(nf):
        m=[abs(float(r[0][t])) for r in rows if t in r[0]]
        scale[t]=1.0
    for a,(d,h,_) in enumerate(rows):
        mx=max([abs(float(x)) for x in d.values()]+[abs(float(h))]+[1e-300])
        for f,x in d.items(): A[a,f]=float(x)/mx
        b[a]=float(h)/mx
    c=np.zeros(nf)
    if obj is not None: c[obj]=sense
    res=linprog(c,A_ub=-A,b_ub=-b,bounds=[(None,None)]*nf,method='highs')
    return res
def exact_feas(rows, nf):
    # find y (free sign -> but all free are A_w >= 0 rows included; use y>=0) with G y >= h. phase-1 simplex in fmpq
    m=len(rows); nc=nf+m+m+1
    T=[]
    for a,(d,h,_) in enumerate(rows):
        line=[fmpq(0)]*nc
        sg=1 if h>=0 else -1
        for f,x in d.items(): line[f]=x*sg
        line[nf+a]=fmpq(-sg); line[nf+m+a]=fmpq(1); line[-1]=h*sg
        T.append(line)
    basis=[nf+m+a for a in range(m)]
    ncol=nf+m
    obj=[fmpq(0)]*nc
    for a in range(m):
        for j in range(ncol): obj[j]-=T[a][j]
        obj[-1]-=T[a][-1]
    it=0
    while True:
        ent=-1
        if it<300:
            best=0
            for j in range(ncol):
                if obj[j]<best: best=obj[j]; ent=j
        else:
            for j in range(ncol):
                if obj[j]<0: ent=j; break
        if ent<0: break
        lv=-1; br=None
        for a in range(m):
            x=T[a][ent]
            if x>0:
                q=T[a][-1]/x
                if br is None or q<br or (q==br and basis[a]<basis[lv]): br=q; lv=a
        piv=T[lv][ent]; rowp=[x/piv for x in T[lv]]; T[lv]=rowp
        nz=[j for j,x in enumerate(rowp) if x!=0]
        for a in range(m):
            if a!=lv:
                f=T[a][ent]
                if f!=0:
                    Ta=T[a]
                    for j in nz: Ta[j]-=f*rowp[j]
        f=obj[ent]
        if f!=0:
            for j in nz: obj[j]-=f*rowp[j]
        basis[lv]=ent; it+=1
    y=[fmpq(0)]*nf
    for a in range(m):
        if basis[a]<nf: y[basis[a]]=T[a][-1]
    return (obj[-1]==0), y, it
if __name__=='__main__':
    n=int(sys.argv[1]); r=int(sys.argv[2]); zA=[]; zB=[]; o=sys.argv[3:]
    for a in o:
        if a.startswith('zA=') and len(a)>3: zA=[int(x) for x in a[3:].split(',')]
        if a.startswith('zB=') and len(a)>3: zB=[int(x) for x in a[3:].split(',')]
    t0=time.time()
    ws,EQ,GE=build(n,r,zA,zB,eq='eq' in o,bruen='nobruen' not in o)
    red=reduce(ws,EQ,GE)
    tag='n %d r %d zA %s zB %s %s'%(n,r,zA,zB,' '.join(x for x in o if '=' not in x))
    if red is None: print(tag,'INFEASIBLE(eq)'); sys.exit()
    free,expr,rows=red
    print(tag,'free:',[ws[j] for j in free],flush=True)
    if 'exact' in o:
        feas,y,it=exact_feas(rows,len(free))
        print(tag,'EXACT','FEASIBLE' if feas else 'INFEASIBLE','iters',it,'%.0fs'%(time.time()-t0),flush=True)
        if feas:
            print('  ',' '.join('%d:%.4g'%(ws[j],float(y[t])) for t,j in enumerate(free)))
    else:
        res=highs(rows,len(free))
        print(tag,'HIGHS status',res.status,res.message[:40],'%.0fs'%(time.time()-t0),flush=True)
        if res.status==0:
            print('  ',' '.join('%d:%.4g'%(ws[j],res.x[t]) for t,j in enumerate(free)))
