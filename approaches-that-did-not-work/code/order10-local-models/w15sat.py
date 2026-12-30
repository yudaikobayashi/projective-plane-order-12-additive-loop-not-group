# SAT: packing problem for a set of duads (a graph on the 6 arc points). Find minimal UNSAT graphs.
import itertools, sys, time, json, os
from itertools import combinations
from pysat.solvers import Cadical153, Glucose4
from pysat.card import CardEnc, EncType
from w15 import HEX, duads, share, avoid

LOG10_N1, LA, LD = 4.6283, -1.5765, -3.4271   # log10 N1, log10 p_adj, log10 p_disj (sampled)

def build(E, cover=False):
    vid = {}
    cnf = []
    def var(e, a, b):
        k = (e, a, b)
        if k not in vid:
            vid[k] = len(vid) + 1
        return vid[k]
    for e in E:
        hs = avoid[e]
        for a, b in combinations(hs, 2):
            if not share[a][b]:
                var(e, a, b)
    top = len(vid)
    for e in E:
        hs = avoid[e]
        for a in hs:
            lits = [vid[(e, min(a, b), max(a, b))] for b in hs if b != a and not share[a][b]]
            c = CardEnc.equals(lits=lits, bound=5, top_id=top, encoding=EncType.seqcounter)
            top = max(top, c.nv)
            cnf.extend(c.clauses)
        for a, b, c in combinations(hs, 3):
            sab, sac, sbc = share[a][b], share[a][c], share[b][c]
            n = sab + sac + sbc
            if n >= 2:
                continue
            if n == 1:
                if sab:
                    cnf.append([-vid[(e, a, c)], -vid[(e, b, c)]])
                elif sac:
                    cnf.append([-vid[(e, a, b)], -vid[(e, b, c)]])
                else:
                    cnf.append([-vid[(e, a, b)], -vid[(e, a, c)]])
            else:
                x, y, z = vid[(e, a, b)], vid[(e, a, c)], vid[(e, b, c)]
                cnf.append([-x, -y, z]); cnf.append([-x, -z, y]); cnf.append([-y, -z, x])
    for e, f in combinations(E, 2):
        common = sorted(set(avoid[e]) & set(avoid[f]))
        for a, b in combinations(common, 2):
            if not share[a][b]:
                cnf.append([-vid[(e, a, b)], -vid[(f, a, b)]])
    return cnf, vid

def canon(E):
    best = None
    for g in itertools.permutations(range(6)):
        im = tuple(sorted(tuple(sorted((g[a], g[b]))) for a, b in E))
        if best is None or im < best:
            best = im
    return best

def classes(k):
    seen = {}
    for E in combinations(duads, k):
        c = canon(E)
        seen.setdefault(c, E)
    return list(seen)

def stats(E):
    a = d = 0
    for e, f in combinations(E, 2):
        if set(e) & set(f):
            a += 1
        else:
            d += 1
    return a, d, LOG10_N1 * len(E) + LA * a + LD * d

if __name__ == "__main__":
    kmin, kmax = int(sys.argv[1]), int(sys.argv[2])
    out = open("w15sat_results.txt", "a")
    unsat_min = []
    if os.path.exists("w15_unsat.json"):
        unsat_min = [tuple(map(tuple, x)) for x in json.load(open("w15_unsat.json"))]
    for k in range(kmin, kmax + 1):
        for E in classes(k):
            # skip if contains known unsat graph (up to iso): brute force
            skip = False
            for U in unsat_min:
                if len(U) < k:
                    for sub in combinations(E, len(U)):
                        if canon(sub) == U:
                            skip = True
                            break
                if skip:
                    break
            if skip:
                continue
            cnf, vid = build(E)
            t = time.time()
            s = Glucose4(bootstrap_with=cnf)
            s.conf_budget(int(sys.argv[3]) if len(sys.argv) > 3 else 4000000)
            r = s.solve_limited()
            st = s.accum_stats()
            a, d, pred = stats(E)
            line = f"k={k} E={E} adj={a} disj={d} pred_log10={pred:.1f} SAT={r} conflicts={st['conflicts']} time={time.time()-t:.1f}"
            print(line, flush=True)
            out.write(line + "\n"); out.flush()
            if r is False:
                unsat_min.append(E)
                json.dump(unsat_min, open("w15_unsat.json", "w"))
            s.delete()
