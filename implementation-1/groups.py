# Cayley tables of small groups (identity = 0). usage: python groups.py  -> writes tables/<name>.txt
import itertools, os
def closure(gens):
    n=len(gens[0]); e=tuple(range(n)); G=[e]; S={e}; i=0
    while i<len(G):
        g=G[i]; i+=1
        for h in gens:
            k=tuple(g[h[j]] for j in range(n))
            if k not in S: S.add(k); G.append(k)
    return G
def table(G):
    idx={g:i for i,g in enumerate(G)}; n=len(G[0])
    return [[idx[tuple(a[b[j]] for j in range(n))] for b in G] for a in G]
def cyc(n,*cycles):
    p=list(range(n))
    for c in cycles:
        for i in range(len(c)): p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
def ab(*ms):
    els=list(itertools.product(*[range(m) for m in ms])); idx={g:i for i,g in enumerate(els)}
    return [[idx[tuple((a[i]+b[i])%ms[i] for i in range(len(ms)))] for b in els] for a in els]
T={}
T['Z12']=ab(12); T['Z2xZ6']=ab(2,6)
T['A4']=table(closure([cyc(4,(0,1,2)),cyc(4,(0,1),(2,3))]))
T['D6']=table(closure([cyc(6,(0,1,2,3,4,5)),cyc(6,(1,5),(2,4))]))
# Dic3 = <a,b | a^6=1, b^2=a^3, bab^-1=a^-1> as Z3 x| Z4 : permutation rep on 12 points via regular rep built by hand
def dic3():
    els=[(i,j) for j in range(2) for i in range(6)]  # a^i b^j
    def mul(x,y):
        i,j=x;k,l=y
        # a^i b^j a^k b^l = a^(i + (-1)^j k) b^(j+l), b^2=a^3
        ii=(i+(k if j==0 else -k))%6; jj=j+l
        if jj==2: ii=(ii+3)%6; jj=0
        return (ii,jj)
    idx={g:i for i,g in enumerate(els)}
    return [[idx[mul(a,b)] for b in els] for a in els]
T['Dic3']=dic3()
T['Z2^3']=ab(2,2,2); T['Z2xZ4']=ab(2,4); T['Z8']=ab(8)
T['D4']=table(closure([cyc(4,(0,1,2,3)),cyc(4,(1,3))]))
def q8():
    els=[(i,j) for j in range(2) for i in range(4)]
    def mul(x,y):
        i,j=x;k,l=y
        ii=(i+(k if j==0 else -k))%4; jj=j+l
        if jj==2: ii=(ii+2)%4; jj=0
        return (ii,jj)
    idx={g:i for i,g in enumerate(els)}
    return [[idx[mul(a,b)] for b in els] for a in els]
T['Q8']=q8()
T['Z3^2']=ab(3,3); T['Z9']=ab(9); T['Z7']=ab(7); T['Z11']=ab(11); T['Z13']=ab(13); T['Z2^4']=ab(2,2,2,2); T['Z4^2']=ab(4,4); T['Z2^2']=ab(2,2);T['Z5']=ab(5)
def check(M):
    n=len(M)
    assert all(M[0][i]==i and M[i][0]==i for i in range(n))
    assert all(sorted(r)==list(range(n)) for r in M)
    assert all(M[M[a][b]][c]==M[a][M[b][c]] for a in range(n) for b in range(n) for c in range(n))
os.makedirs('tables',exist_ok=True)
for k,M in T.items():
    check(M)
    open(f'tables/{k}.txt','w').write(f"{len(M)}\n"+"\n".join(" ".join(map(str,r)) for r in M)+"\n")
print(len(T),'tables')
