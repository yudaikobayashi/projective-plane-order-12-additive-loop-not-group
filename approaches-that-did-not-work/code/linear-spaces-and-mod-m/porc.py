# formal "PG(2,n)": the Desarguesian quasi-polynomial for 9-arcs (ISS / Kaplan et al. Thm 1.3) evaluated at non-prime-powers
import itertools
def br(q,a,b,c,d,e):
    return (q**10-75*q**9+2530*q**8-50466*q**7+657739*q**6-5835825*q**5+35563770*q**4-146288034*q**3+386490120*q*q-588513120*q+389442480
            -1080*(q**4-47*q**3+807*q*q-5921*q+15134)*a+840*(9*q*q-243*q+1684)*b+30240*(-9*c+9*d+2*e))
for q in (6,10,12,14,15,18,20):
    vals=[]
    for a,c in ((1,0),(0,1),(0,0)):
        for b in (0,1,2):
            for d in (0,1,2):
                for e in (0,1,2):
                    vals.append(br(q,a,b,c,d,e))
    print(q,"min bracket",min(vals),"max",max(vals), "all positive" if min(vals)>0 else "some negative")
# sanity: real fields
print("q=7:",br(7,0,2,0,0,0),"(PG(2,7) has no 9-arcs -> 0 expected)", " q=8:",br(8,1,0,0,0,1)>0)
