# LP: unknown unlabelled counts u_s >= 0 of superfigurations; every class count A_C(n)/|Aut C| >= 0.
import pickle, sys
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction
K=int(sys.argv[1]); ns=[int(x) for x in sys.argv[2:]] or [6,10,12,14,15,18,20]
D=pickle.load(open(f"glynn_{K}.pkl","rb"))
def peval(p,q):
    r=0
    for c in reversed(p): r=r*q+c
    return r
aut={}; lines={}
for k in D:
    for C in D[k]: aut[C['id']]=C['aut']; lines[C['id']]=C['lines']
sup=[C['id'] for k in sorted(D) for C in D[k] if C['superfig']]
print("unknowns:",sup,[aut[s] for s in sup])
for n in ns:
    rows=[];rhs=[];ids=[]
    for k in sorted(D):
        for C in D[k]:
            if C['superfig']: continue
            const=Fraction(peval(C['A'].get('1',[]),n),C['aut'])
            co=[Fraction(peval(C['A'].get(('U',s),[]),n)*aut[s],C['aut']) for s in sup]
            # const + co.u >= 0
            if all(c==0 for c in co):
                if const<0: print("  n",n,"class",C['id'],"constant count negative:",const)
                continue
            rows.append(co); rhs.append(const); ids.append(C['id'])
    A=np.array([[-float(c) for c in r] for r in rows]); b=np.array([float(x) for x in rhs])
    scale=np.maximum(1,np.abs(b)); 
    res=linprog(np.zeros(len(sup)),A_ub=A/scale[:,None],b_ub=b/scale,bounds=[(0,None)]*len(sup),method="highs")
    print("n",n,"constraints",len(rows),"LP status:",res.status,res.message[:60])
    if res.status==0:
        for j,s in enumerate(sup):
            for sgn in (1,-1):
                c=np.zeros(len(sup)); c[j]=sgn
                r=linprog(c,A_ub=A/scale[:,None],b_ub=b/scale,bounds=[(0,None)]*len(sup),method="highs")
                print("   ",("min" if sgn==1 else "max"),"u",s,"=", (sgn*r.fun if r.status==0 else r.message[:40]))
