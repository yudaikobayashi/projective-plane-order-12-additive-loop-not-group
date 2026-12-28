# Implementation 2 for A₄ and D₆: all stars, no symmetry

Written from the problem statement, without reading implementation 1. It uses no symmetry and no case
split, so nothing about orbits has to be trusted.

## What is computed

G is the group, n = 12, cells are pairs (x, y), the symbol of a cell is xy, O = (e, e). A transversal is written as
the list of the columns y for the rows x = 0, …, n − 1.

1. All transversals of the Cayley table are enumerated by backtracking (`enumT`). Those through O are the possible
   lines through O (`lineP`), the others are the possible lines off O (`candP`).
2. The *region* is the set of the (n − 1)(n − 2) = 110 cells that lie on none of the three net lines through O. In a
   plane that contains the net, the n − 2 = 10 further lines through O are transversals through O that are pairwise
   disjoint outside O, so they partition the region. Such a set of 10 transversals is a *star*. All stars are
   enumerated as exact covers of the region (branch on the region cell that lies on the fewest remaining lines).
   The first branching cell gives the top-level branches (376 for A₄, 576 for D₆); they are split into two parts
   (`r` mod 2) only to use two processes.
3. For every star S: C(S) = the transversals off O that meet every line of S in at most one cell. The other
   n(n − 2) − (n − 2) = 110 lines of a plane containing S belong to C(S). Two necessary conditions are tested:
   - |C(S)| ≥ 110;
   - every cell c ≠ O lies on at least n − 2 = 10 members of C(S) if c is outside the region, and on at least
     n − 3 = 9 if c is in the region (a point lies on 13 lines: 3 net lines, and one line of the star if it is in the
     region).
   Stars that pass both tests are written to a dump file with their C(S).
4. `complete.py` / `complete_g.py` decide for every dumped star, with two SAT solvers (CaDiCaL 1.5.3 and Glucose 4
   through PySAT), whether a subset of C(S) completes the star: no two chosen lines share a pair of cells, and every
   cell lies on exactly the required number of chosen lines. A model is re-checked directly (120 lines, pairwise
   meeting in at most one cell).

## Results (run on 2026-12-23; repeated with the included `star2.cpp` on 2026-12-29, identical per branch)

| group | transversals (through O / off O) | stars | nodes | max of C(S) | stars with C(S) ≥ 110 | pass the cell test | completable |
|---|---|---|---|---|---|---|---|
| A₄ | 46,080 (3,840 / 42,240) | 31,404 | 47,688,327 | 144 | 696 | 0 | 0 |
| D₆ | 76,032 (6,336 / 69,696) | 1,158,678 | 753,030,334 | 204 | 1,008,282 | 18 | 0 |

`python agg.py "prog_A4_thr0_sym0_*of2.txt" 110` and the same for D6 print these numbers from the per-branch
records (`branch i stars … nodes … degpass … hist |C|:count … END`); `hist_A4.txt`, `hist_D6.txt` are the
distributions of |C(S)|.

- D₆: `dump_D6_all.txt` holds the 18 stars that pass the cell test; both solvers report all 18 not completable.
- A₄: no star passes the cell test, so the program dumps nothing. `dump_A4_all.txt` is from the first revision of
  the program, which dumped every star with |C(S)| ≥ 110 before the cell test was added: it holds exactly the 696
  such stars (|C| from 110 to 144), and both solvers report all 696 not completable. `recheckC.py` recounts C(S) for
  the star with |C| = 144 in plain Python.
- `example_A4_star.txt`, `example_D6_star.txt`: one star with large C(S) each, with the Cayley table, readable.

So no affine plane of order 12 contains the 3-net of A₄ or of D₆.

## Controls (same program)

| group | stars | pass the cell test | completable | known |
|---|---|---|---|---|
| Z₂³ | 8 | 8 | 8 | AG(2, 8) |
| D₄, Q₈, Z₂ × Z₄ | 4, 28, 0 | 0 | – | the plane of order 8 is unique |
| Z₃² | 1,910 | 184 | 175 | planes of order 9 |
| Z₉ | 330 | 3 | 0 | see README, Controls |
| Z₁₁ | 2,087,488 | 125,909 | not all tested | AG(2, 11) |

For Z₁₁ only the first 3 passing stars were dumped (none completable); `z11star.py` builds C(S) for the Desarguesian
star y = mx and `complete.py` completes it to a plane. `desarg.py` checks directly that the lines y = mx + b of
AG(2, q), q = 8, 9, 11, are transversals of the addition table that pairwise meet in at most one cell.

The star counts and the 175 completable stars of Z₃² agree with implementation 1 (`implementation-1/out/raw_stars.txt`)
and, for A₄ and D₆, with the independent enumerations in `certificates/`.

## Files

```
star2.cpp      the program:  star2 GROUP count | star2 GROUP run r m thr dumpLimit [sym [degLim]]
agg.py         sums the per-branch records     complete.py, complete_g.py   SAT completion of dumped stars
prog_<G>_thr0_sym0_<r>of<m>.txt   per-branch records      log_*.txt   console output      dump_*.txt   dumped stars
recheckC.py, desarg.py, z11star.py   checks described above
```

The options `thr`, `sym`, `degLim` (pruning on partial stars, orbit representatives at the top level) were not used
for the results above (`thr = 0`, `sym = 0`).
