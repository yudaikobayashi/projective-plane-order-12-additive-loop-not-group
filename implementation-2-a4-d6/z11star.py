# Build C(star) for the Desarguesian star of Z11 in pure python and write it in dump format.
n=11
star=[tuple(m*x%n for x in range(n)) for m in range(1,n-1)]  # y=mx, m!=0,-1
out=[];p=[0]*n
def rec(x,cm,sm,hits):
    if x==n:
        if p[0]!=0: out.append(tuple(p))
        return
    for y in range(n):
        if cm>>y&1: continue
        s=(x+y)%n
        if sm>>s&1: continue
        k=-1
        if x>0:
            for i,q in enumerate(star):
                if q[x]==y: k=i
        if k>=0 and hits>>k&1: continue
        p[x]=y; rec(x+1,cm|1<<y,sm|1<<s,hits|(1<<k if k>=0 else 0))
rec(0,0,0,0)
print('Desarguesian star of Z11: |C| =',len(out))
with open('dump_Z11_desarg.txt','w') as f:
    f.write('STAR %d\n'%len(out))
    for q in star+out: f.write(' '.join(map(str,q))+'\n')
    f.write('END\n')
