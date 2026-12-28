# Pure-python recomputation of |C(star)| for the dumped A4 star with the largest |C|.
import itertools
n=12
els=[p for p in itertools.permutations(range(4)) if sum(1 for i in range(4) for j in range(i+1,4) if p[i]>p[j])%2==0]
idx={p:i for i,p in enumerate(els)}
mul=[[idx[tuple(els[x][els[y][i]] for i in range(4))] for y in range(n)] for x in range(n)]
best=None;cur=None
for l in open('dump_A4_all.txt'):
    if l.startswith('STAR'): cur=[int(l.split()[1])]
    elif l.startswith('END'):
        if best is None or cur[0]>best[0]: best=cur
    else: cur.append(tuple(map(int,l.split())))
cnt=best[0];star=best[1:11]
for p in star:
    assert p[0]==0 and sorted(p)==list(range(n)) and sorted(mul[x][p[x]] for x in range(n))==list(range(n))
cov=set()
for p in star:
    for x in range(1,n):
        assert (x,p[x]) not in cov; cov.add((x,p[x]))
assert len(cov)==110
print('star is valid: 10 transversals through O, disjoint elsewhere')
tot=0;good=0
p=[0]*n
def rec(x,cm,sm,hits):
    global tot,good
    if x==n:
        tot+=1
        if p[0]!=0: good+=1
        return
    for y in range(n):
        if cm>>y&1: continue
        s=mul[x][y]
        if sm>>s&1: continue
        # which star line contains (x,y)?
        k=-1
        for i,q in enumerate(star):
            if q[x]==y and x>0: k=i
        if k>=0 and hits>>k&1: continue   # would meet star line k twice
        p[x]=y
        rec(x+1,cm|1<<y,sm|1<<s,hits|(1<<k if k>=0 else 0))
rec(0,0,0,0)
print('dump says |C| =',cnt,'; python recount of transversals avoiding O meeting each star line <=1 time =',good)
