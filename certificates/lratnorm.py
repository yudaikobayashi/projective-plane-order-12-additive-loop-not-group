"""Renumber an LRAT proof: lemma ids consecutive after the CNF's clauses, deletion lines carry the
id of the latest lemma (drat-trim writes other ids, which Lean's parser rejects). Untrusted
(the checker reads the result against the CNF). usage: python lratnorm.py NCLAUSES IN OUT"""
import sys
nc, inp, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
mp = {}; last = nc; cur = nc
with open(inp) as f, open(out, 'w') as g:
    for line in f:
        t = line.split()
        if not t: continue
        if t[1] == 'd':
            ids = [str(mp.get(int(x), int(x))) for x in t[2:-1]]
            g.write(f"{cur} d {' '.join(ids)} 0\n"); continue
        old = int(t[0]); cur += 1; mp[old] = cur
        z = t.index('0', 1)
        lits = t[1:z]; hints = t[z + 1:-1]
        nh = [(('-' if h.startswith('-') else '') + str(mp.get(abs(int(h)), abs(int(h))))) for h in hints]
        g.write(f"{cur} {' '.join(lits + ['0'] + nh)} 0\n")
