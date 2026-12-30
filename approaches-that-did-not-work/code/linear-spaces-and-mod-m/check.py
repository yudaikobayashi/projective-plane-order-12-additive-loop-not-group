import pickle, sys
from math import factorial
K=int(sys.argv[1])
D=pickle.load(open(f"glynn_{K}.pkl","rb"))
def peval(p,q):
    r=0
    for c in reversed(p): r=r*q+c
    return r
def P7(q): return (q*q+q+1)*(q*q+q)*q*q*(q-1)**2*(q-3)*(q-5)*(q**4-20*q**3+148*q*q-468*q+498)
def P8(q): return (q*q+q+1)*(q*q+q)*q*q*(q-1)**2*(q-5)*(q**7-43*q**6+788*q**5-7937*q**4+47097*q**3-162834*q*q+299280*q-222960)
c9=[1,-75,2529,-50392,655284,-5787888,34956422,-141107418,356715069,-477084077,143263449,237536370,52873326,-2811240,-588466080,389304720,0,0,0]
def P9(q): return sum(c*q**(18-i) for i,c in enumerate(c9))
ref={7:P7,8:P8,9:P9}
aut={}
for k in D:
    for C in D[k]: aut[C['id']]=C['aut']
for k in sorted(D):
    arc=[C for C in D[k] if len(C['lines'])==0][0]
    A=arc['A']
    if k in ref:
        ok=all(peval(A['1'],q)==ref[k](q) for q in range(2,40))
        print("k",k,"arc polynomial matches literature:",ok)
        for v,p in A.items():
            if v!='1': print("   coeff of U",v[1],"=",p," (paper's A_s = k!/|Aut| * U_s; |Aut|=",aut[v[1]],")")
# integrality of polynomial parts and of unknown coefficients (in unlabelled terms)
bad=0; tot=0
for k in sorted(D):
    for C in D[k]:
        if C['superfig']: continue
        tot+=1
        for n in range(2,200):
            for v,p in C['A'].items():
                val=peval(p,n)
                mult = 1 if v=='1' else aut[v[1]]
                if (val*mult) % C['aut'] !=0:
                    bad+=1
                    if bad<20: print("NON-INTEGRAL: class",C['id'],"lines",C['lines'],"n",n,"var",v,"val",val,"aut",C['aut'])
print("classes checked",tot,"non-integral events",bad)
