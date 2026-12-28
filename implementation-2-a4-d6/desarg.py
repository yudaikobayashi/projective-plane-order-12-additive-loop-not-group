# Direct check: in AG(2,q) with the 3-net x=const, y=const, x+y=const (Cayley table of (F_q,+)),
# the other lines y = m x + b (m != 0,-1) are transversals pairwise sharing <=1 cell; star at O has |C| >= (q-1)(q-2).
import itertools,sys
def field(q):
    if q==11: return list(range(11)),lambda a,b:(a+b)%11,lambda a,b:a*b%11
    if q==8: # F2[t]/(t^3+t+1)
        def mul(a,b):
            r=0
            for i in range(3):
                if b>>i&1: r^=a<<i
            for i in (4,3):
                if r>>i&1: r^=0b1011<<(i-3)
            return r
        return list(range(8)),lambda a,b:a^b,mul
    if q==9: # F3[i]/(i^2+1), element a+3b
        add=lambda x,y:(x%3+y%3)%3+3*((x//3+y//3)%3)
        def mul(x,y):
            a,b,c,d=x%3,x//3,y%3,y//3
            return (a*c-b*d)%3+3*((a*d+b*c)%3)
        return list(range(9)),add,mul
for q in (8,9,11):
    F,add,mul=field(q)
    neg1=[x for x in F if add(x,1)==0][0]
    lines=[]
    for m in F:
        if m==0 or m==neg1: continue
        for b in F:
            L=tuple(add(mul(m,x),b) for x in F)   # row x -> column y
            assert sorted(L)==F and sorted(add(x,L[x]) for x in F)==F   # transversal of the addition table
            lines.append(L)
    assert len(lines)==q*(q-2)
    for p,r in itertools.combinations(lines,2): assert sum(1 for x in F if p[x]==r[x])<=1
    star=[L for L in lines if L[0]==0]
    assert len(star)==q-2
    print('q=%d: %d lines y=mx+b are transversals of (F_q,+), pairwise meet <=1; star at O has %d lines; other lines %d = (q-1)(q-2)=%d'%(q,len(lines),len(star),len(lines)-len(star),(q-1)*(q-2)))
