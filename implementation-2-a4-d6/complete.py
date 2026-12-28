# Try to complete each dumped surviving star to a full set of n(n-2) lines, by SAT.
# usage: complete.py GROUPTAG n dumpfile [maxstars]
import sys, itertools
from pysat.solvers import Cadical153
n=int(sys.argv[2]); fn=sys.argv[3]; mx=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
def blocks():
    cur=None
    for l in open(fn):
        if l.startswith('STAR'): cur=[]
        elif l.startswith('END'): yield cur; cur=None
        else: cur.append(tuple(map(int,l.split())))
tot=sat=0
for b in blocks():
    if tot>=mx: break
    tot+=1
    star=b[:n-2]; cand=b[n-2:]
    cells=lambda p:[(x,p[x]) for x in range(n)]
    # cayley symbol not needed: pairs sharing row or col are trivially not both on a transversal; symbol-sharing likewise.
    covered=set()
    for p in star:
        for a,c in itertools.combinations(cells(p),2): covered.add((a,c))
    pairmap={}
    for i,p in enumerate(cand):
        for a,c in itertools.combinations(cells(p),2):
            assert (a,c) not in covered
            pairmap.setdefault((a,c),[]).append(i+1)
    s=Cadical153()
    for k,v in pairmap.items():
        for i,j in itertools.combinations(v,2): s.add_clause([-i,-j])
    # each cell not O needs: number of lines through it = n-2 total (incl. star line if any)
    starcells=set(c for p in star for c in cells(p))
    bycell={}
    for i,p in enumerate(cand):
        for c in cells(p): bycell.setdefault(c,[]).append(i+1)
    from pysat.card import CardEnc
    top=len(cand)
    ok=True
    for x in range(n):
        for y in range(n):
            if (x,y)==(0,0): continue
            need=n-2-(1 if (x,y) in starcells else 0)
            lits=bycell.get((x,y),[])
            if len(lits)<need: ok=False;break
            cnf=CardEnc.equals(lits=lits,bound=need,top_id=top)
            top=max(top,cnf.nv)
            for cl in cnf.clauses: s.add_clause(cl)
        if not ok: break
    r = ok and s.solve()
    if r:
        sat+=1
        m=[i for i in s.get_model()[:len(cand)] if i>0]
        lines=list(star)+[cand[i-1] for i in m]
        assert len(lines)==n*(n-2)
        # independent check: pairwise share <=1 cell
        for p,q in itertools.combinations(lines,2):
            assert sum(1 for x in range(n) if p[x]==q[x])<=1
    s.delete()
print(sys.argv[1],'surviving stars tested',tot,'completable to a plane',sat)
