# exact counts for all graph classes with small predicted count
import sys, math, time
from itertools import combinations
from w15sat import classes
from w15count import count
N1 = 42496
PA = float(sys.argv[3]); PD = 645248 / N1**2
def order(E):
    E = list(E); out = []
    while E:
        best = max(E, key=lambda e: (sum(1 for f in out if not set(e) & set(f)), -sum(e)))
        out.append(best); E.remove(best)
    return out
kmin, kmax, cut = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[4])
for k in range(kmin, kmax + 1):
    for E in classes(k):
        a = sum(1 for e, f in combinations(E, 2) if set(e) & set(f)); d = k*(k-1)//2 - a
        pred = k*math.log10(N1) + a*math.log10(PA) + d*math.log10(PD)
        if pred > cut: continue
        Eo = order(E)
        t = time.time(); L = count(Eo)
        line = f"k={k} E={Eo} adj={a} disj={d} pred_log10={pred:.2f} levels={L} time={time.time()-t:.0f}"
        print(line, flush=True); open("w15batch_results.txt", "a").write(line + "\n")
