# mod-m "planes": 0/1 matrices with A A^T = A^T A = nI + J (mod m).  Examples that are not planes.
import numpy as np
def check(A,n,m):
    N=len(A); B=(n*np.eye(N,dtype=np.int64)+1)
    return bool(((A@A.T-B)%m==0).all() and ((A.T@A-B)%m==0).all())
# (1) complement of the Paley design on 43 points: (43,22,11).  n=6, m=5.
p=43; Q={(x*x)%p for x in range(1,p)}
D=[x for x in range(p) if x not in Q]          # non-residues and 0: size 22
A=np.array([[1 if (j-i)%p in D else 0 for j in range(p)] for i in range(p)],dtype=np.int64)
print("Paley complement (43,22,11): row sum",A[0].sum(),"; mod-5 plane of order 6:",check(A,6,5),"; mod 3:",check(A,6,3),"; mod 2:",check(A,6,2))
# (2) all-ones matrix when m | n
for n,m in ((12,4),(20,4),(20,5),(12,3),(10,2),(10,5)):
    N=n*n+n+1; J=np.ones((N,N),dtype=np.int64)
    print("J, n",n,"m",m,":",check(J,n,m))
# (3) parameter search: symmetric (N,k,lam) parameter sets (existence not claimed) that would be mod-m planes of order n
for n in (10,12,15,18,20,24,26,28):
    N=n*n+n+1; out=[]
    for k in range(2,N-1):
        if (k*(k-1))%(N-1)==0:
            lam=k*(k-1)//(N-1)
            if k==n+1: continue
            import math
            g=math.gcd(k-(n+1),lam-1)
            if g>1: out.append((k,lam,g))
    print("n",n,"N",N,"(k,lambda,largest m):",out)
