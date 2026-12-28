r"""Chunk CNF for certified cube runs.
F_j = F  AND  (d_1 or ... or d_m)  AND  (d_i -> l) for every literal l of star S_i (i in chunk j)
with fresh selector variables d_i.  F_j is UNSAT  iff  F AND S_i is UNSAT for every S_i in the chunk.
Writes OUT.cnf and OUT.cubes (one line "d_i" per star, used as assumptions by cc.exe).
usage: python chunk.py F.cnf STARS.txt K J OUT    (chunk J of K: stars with index = J mod K)"""
import sys
F, stars, K, J, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
S = [list(map(int, l.split())) for i, l in enumerate(open(stars)) if l.strip() and i % K == J]
with open(F) as f:
    head = []
    for line in f:
        if line.startswith('p cnf'):
            _, _, nv, nc = line.split(); nv = int(nv); nc = int(nc); break
        head.append(line)
    d = list(range(nv + 1, nv + 1 + len(S)))
    extra = [d[:]] + [[-d[i], l] for i, s in enumerate(S) for l in s]
    with open(out + '.cnf', 'w') as g:
        g.writelines(head)
        g.write(f"p cnf {nv + len(S)} {nc + len(extra)}\n")
        for line in f: g.write(line)
        for c in extra: g.write(' '.join(map(str, c)) + ' 0\n')
with open(out + '.cubes', 'w') as g:
    for v in d: g.write(f"{v}\n")
print(out, 'stars', len(S))
