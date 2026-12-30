# No planar ternary ring of order 12 has an additive loop that is a group

**Theorem.** Let G be a group of order 12. No affine plane of order 12 contains the Cayley 3-net of G, i.e. there is
no affine plane on the point set G × G in which all rows {x} × G, all columns G × {y} and all sets
{(x, y) : xy = c} are lines. Equivalently: no planar ternary ring coordinatizing a projective plane of order 12 has
an additive loop that is a group. (Whether a plane of order 12 exists is open.)

The groups of order 12 are Z₁₂, Dic₃ = Z₃ ⋊ Z₄, A₄, D₆ = S₃ × Z₂ and Z₂ × Z₆. For Z₁₂ and Dic₃ the statement follows
from the Hall–Paige theorem: their Sylow 2-subgroup is cyclic, so their Cayley tables have no transversal at all.
For A₄, D₆ and Z₂ × Z₆ the proof is an exhaustive computer search.

No collineation is assumed. Each of the three computed groups was done by two programs written independently of each
other. For A₄ and D₆ there are in addition SAT refutations with machine-checked proofs, which cover the search but not
one enumeration step (see "What is verified, and how").

> Most derivations and programs were made by AI (Claude, Anthropic) under the author's direction. Not peer reviewed.

A companion result for the multiplicative loop:
[projective-plane-order-12-multiplicative-loop-not-group](https://github.com/yudaikobayashi/projective-plane-order-12-multiplicative-loop-not-group).

## Relation to known results

- Baumert and Hall (J. Combin. Theory Ser. A 14 (1973) 273–280) showed that no projective plane of order 12 has a
  group of 12 elations with a fixed centre and axis. In the words of their introduction: a suitable ternary ring
  has an additive loop that is a group *and* every map (x, y) ↦ (x, y + b) is a collineation. They exclude the groups
  with a cyclic Sylow 2-subgroup by Hall–Paige and search A₄, S₃ × Z₂ and Z₂ × Z₂ × Z₃ by machine. The theorem above
  has the same list of groups and drops the collineations, so it is the stronger statement.
- Janko and van Trung (J. Combin. Theory Ser. A 32 (1982) 378–385) weakened the hypothesis of Baumert–Hall to an
  elation group of order 4 (Theorem A). A collineation is still assumed.
- In the language of orthomorphisms, the Baumert–Hall result is Corollary 13.14 of Evans' book (2018): no group of
  order 12 admits a complete set of orthomorphisms. That concerns sets of mutually orthogonal Latin squares all of
  which come from orthomorphisms of G. Here only one square, the Cayley table, is tied to the group; the other ten
  are arbitrary Latin squares. Evans (2013, Table 2) gives the size of the largest sets obtainable from orthomorphisms for
  the groups of order 12 (5, 3 and 2 squares for Z₂ × Z₆, D₆ and A₄), and Lazebnik and Thomason (2004, §4.5) count
  the 16,512 orthomorphisms of Z₂ × Z₆ (the number of transversals through one cell found here).
- For order 9 the corresponding question is settled by the classification of the planes: Egan and Wanless (2016,
  Table 16) list the Cayley table of Z₉ as belonging to no complete set of MOLS, which is what our Z₉ control finds.
- We found no earlier statement of the theorem. Texts read: Baumert–Hall 1973 in full; the first page (Theorem A and
  the setting) of Janko–van Trung 1982; chapters 1, 8 and 11–15 of Evans 2018 (chapters 13 "Groups of small order" and
  14 "Projective planes from complete sets of orthomorphisms" are the relevant ones); the cited table or section of
  Evans 2013, Lazebnik–Thomason 2004 and Egan–Wanless 2016. Not read: chapters 3–7, 9 and 10 of Evans 2018; the
  papers of Owens and Preece on the planes of order 9. MathSciNet was not available.

## Formulation

Let n = 12, write the cells of the Cayley table as (x, y) with symbol xy, and let O = (e, e).

- **Planes and transversals.** In an affine plane containing the net, every line outside the three classes of the
  net meets each row, column and symbol line exactly once: it is a transversal of the Cayley table. There are
  n(n − 2) = 120 such lines and any two share at most one cell. Conversely, 120 transversals that pairwise share at
  most one cell cover 120 · 66 = 7,920 pairs of cells, which is the number of pairs on no common net line, so
  together with the net they form an affine plane. Hence: *a plane exists if and only if there are 120 transversals
  pairwise sharing at most one cell.*
- **Ternary rings.** In a planar ternary ring the lines x = c, y = c and y = x + b form the 3-net of the additive
  loop. A loop isotopic to a group is isomorphic to it, so some ternary ring of a plane Π has additive loop G if and
  only if, for some line ℓ of Π and three points of ℓ, the 3-net of the affine plane Π ∖ ℓ with these three
  directions is the Cayley net of G.
- **Stars.** The 10 lines through O outside the net are transversals through O that are pairwise disjoint outside
  O; they partition the 110 cells on no net line through O. Such a set is called a *star*. Given a star S, the
  other 110 lines lie in C(S), the set of transversals off O meeting each line of S at most once. Necessary:
  |C(S)| ≥ 110, and every cell other than O lies on at least 10 members of C(S) (9 if the cell is on a line of S).
- **Symmetry.** Let Γ be the group of permutations of the cells generated by the translations (x, y) ↦ (ax, y) and
  (x, y) ↦ (x, yb), the maps (x, y) ↦ (φx, φy) with φ ∈ Aut G, and (x, y) ↦ (y⁻¹, x⁻¹), (x, y) ↦ (xy, y⁻¹). Every
  generator maps net lines to net lines, so Γ maps transversals to transversals and planes containing the net to
  planes containing the net. |Γ| = 6 |G|² |Aut G| (20,736 for A₄; 10,368 for D₆ and Z₂ × Z₆).
- **Case split.** Number the orbits of Γ on transversals 𝒪₀, 𝒪₁, … and fix in each a representative T_i through O.
  Case i: a plane containing T_i all of whose 120 lines lie in 𝒪_i ∪ 𝒪_{i+1} ∪ …. If P is any plane containing the
  net, i the least index with a line L of P in 𝒪_i, and γ ∈ Γ maps L to T_i, then γ(P) is a plane of case i. So the
  cases are exhaustive. In case i one enumerates the stars containing T_i made of allowed transversals and tries to
  complete each.

## Results

| group | transversals | stars at O | implementation 1 | implementation 2 | SAT with checked proofs |
|---|---|---|---|---|---|
| Z₁₂, Dic₃ | 0 | – | 0 transversals | 0 transversals (Z₁₂) | whole formula refuted, DRAT verified |
| A₄ | 46,080 | 31,404 | 9 cases, 197,027 nodes, 0 planes | all 31,404 stars, 47,688,327 nodes, 0 planes | 395 stars (one per orbit): DRAT verified by 3 checkers; also all 31,404 stars: DRAT verified |
| D₆ | 76,032 | 1,158,678 | 23 cases, 2,611,398 nodes, 0 planes | all 1,158,678 stars, 753,030,334 nodes, 0 planes | 17,415 stars (one per orbit): DRAT verified by drat-trim |
| Z₂ × Z₆ | 198,144 | not counted (about 6–7 · 10⁹ estimated) | 52 cases, 887,254,834 nodes, 9,319,774 stars, 0 planes | 52 cases, 1,013,761,069 nodes, 8,842,429 stars, 0 planes | none |

Details per implementation:

- **Implementation 1** (`implementation-1/`; case split). A₄ and D₆ with `plane.cpp`: partial stars are pruned when
  |C| < 110 (from 5 lines on), complete stars are tested for |C| ≥ 110 and the cell condition, survivors are
  completed by an exact cover of the pairs of cells. Here C(S) is restricted to the orbits allowed in the case. A₄: no
  complete star has |C| ≥ 110 (largest 101). D₆: 1,798 complete stars have |C| ≥ 110 (cases 0–3: 1,658, 121, 17, 2),
  none survives the cell condition and the completion step. Z₂ × Z₆ with
  `plane2.cpp` / `plane3.cpp` (orbits ordered by decreasing size, pruning from 7 lines on): 9,319,774 complete stars,
  9,319,089 of them with |C| ≥ 110, none can be completed.
- **Implementation 2 for A₄ and D₆** (`implementation-2-a4-d6/`; no symmetry, no case split). Enumerates every star
  at O. A₄: 696 stars have |C| ≥ 110 (largest 144), none passes the cell condition. D₆: 1,008,282 stars have
  |C| ≥ 110 (largest 204), 18 pass the cell condition, none can be completed (two SAT solvers).
- **Implementation 2 for Z₂ × Z₆** (`implementation-2-z2z6/`; own case split, dancing links). Every one of the
  8,842,429 stars fails a covering condition at the cells of T_i.
- The node and star counts of the two implementations are not comparable for Z₂ × Z₆: the search trees differ, and
  orbits of equal size are ordered differently, so the cases differ. Compared directly: the number of stars of
  Z₂ × Z₆ containing one fixed transversal (number 189 in the common list), with no restriction on orbits, is
  3,789,619 in both programs (`implementation-1/out2/Z2xZ6_count189.txt`, `implementation-2-z2z6/cases/k0.done`).

### What is verified, and how

| group | level |
|---|---|
| Z₁₂, Dic₃ | A theorem (Hall–Paige 1955). Confirmed by enumeration (no transversal) and by a SAT refutation of "the Cayley table lies in a complete set of MOLS", whose DRAT proof is accepted by drat-trim. |
| A₄ | Two independent search programs. In addition: for each of the 395 orbit representatives of stars, "this star lies in a plane containing the net" is refuted by SAT, and the DRAT proof is accepted by drat-trim, by lrat-check and by the LRAT checker of Lean 4 core; the same for all 31,404 stars without symmetry (drat-trim). **Not machine-checked:** that the list of 31,404 stars is complete. A proof certificate for this was produced (1.07 GB) but its check was stopped unfinished and will not be resumed; four enumerations (implementations 1 and 2, two in `certificates/`) agree on the number, and the two in `certificates/` on the set. |
| D₆ | Two independent search programs. In addition: SAT refutations for the 17,415 orbit representatives, DRAT accepted by drat-trim (the LRAT checkers were not run). **Not machine-checked:** completeness of the list of 1,158,678 stars (no certificate attempted; implementation 2 and the enumeration in `certificates/` agree on the number) and the orbit reduction by `symstars.py`. |
| Z₂ × Z₆ | Two independent search programs only. Both use a case split by a symmetry group of the same order, derived separately. No certificate. |

The arguments that are done by hand in all three routes are in "Formulation" above,
[`implementation-2-a4-d6/notes.md`](implementation-2-a4-d6/notes.md),
[`implementation-2-z2z6/notes.md`](implementation-2-z2z6/notes.md) and
[`certificates/notes.md`](certificates/notes.md).

## Controls

Same programs as for order 12.

| group | order | stars at O | result | agrees with |
|---|---|---|---|---|
| Z₂³ | 8 | 8 | 8 planes (every star extends) | AG(2, 8) |
| D₄, Q₈, Z₂ × Z₄ | 8 | 4, 28, 0 | none | the plane of order 8 is unique |
| Z₃² | 9 | 1,910 | 175 stars extend; 183 planes containing the net | the planes of order 9 (see below) |
| Z₉ | 9 | 330 | none | Egan–Wanless 2016; see below |
| Z₁₁ | 11 | 2,087,488 | a plane is found | AG(2, 11) |

- All three implementations and both SAT formulations agree on Z₂³, Z₃², Z₉; implementation 1, the A₄/D₆ program
  of implementation 2 and the first SAT formulation also on D₄, Q₈, Z₂ × Z₄. For Z₃² and Z₉, `implementation-1/sat.py` (the case split as one SAT problem
  per case) gives the same answer in every case as `plane.cpp`.
- **Z₉ against the known planes** (`control-order-9/`): in each of the four projective planes of order 9, all
  10,920 3-nets (a line and three of its points) were classified. Z₉ never occurs; Z₃ × Z₃ occurs 10,920 times in
  PG(2, 9), 1,200 times in the Hall plane, 480 times in its dual and 78 times in the Hughes plane; all other nets
  are not group nets.
- Z₁₁: implementation 1 finds a plane in one case and none in the others (which case depends on the order of the
  orbits); implementation 2 completes the star y = mx. Z₁₁ was not used as a control of exhaustiveness.

## Files

```
implementation-1/
  groups.py      Cayley tables (tables/)            trans.cpp   all transversals (tr/, not included)
  sat.py         orbits of transversals (orb/<G>.txt = orbit root of each transversal); SAT version of a case
  roots.py, make_rank.py   orbit files for the C++ programs (orb/<G>_rank.txt = orbits by decreasing size)
  plane.cpp      case search (A4, D6)                run.sh
  plane2.cpp, plane3.cpp   case search with orbits by decreasing size (Z2xZ6); plane3 can split a case   run2.sh, run3.sh
  plane_raw.cpp, plane3c.cpp, star.cpp   variants used for cross-checks: all stars / count only
  out/<G>_<case>.txt    A4, D6 and controls: the line "DONE case=… nodes=… survivors=…", and "PLANE …" if one is found
  out2/Z2xZ6_<case>.txt 52 cases;  out2/Z2xZ6_branches.txt  the 6,648 depth-1 branches;  out2/ also holds controls
  out/raw_stars.txt, out2/Z2xZ6_count189.txt, res/   cross-checks
implementation-2-a4-d6/     star2.cpp, agg.py, complete*.py, per-branch records, dumped stars, notes.md
implementation-2-z2z6/      search.c, orbits.py, cases/k<k>.done, controls.txt, notes.md
certificates/               gen.py, gen2.py (formulas), cc.cpp (driver), symstars.py, chunk.py, cover.py, …,
                            proof/*.drat, cubes/, chunks/, sol/ (logs), leancheck/, SHA256SUMS, notes.md
control-order-9/            nets9.py, planes.py, result.json
```

In the DONE lines, `allstars` counts the complete stars reached (after pruning), `stars_passing_count` those with
|C| ≥ 110, `survivors` those completed to a plane.

Outputs: the order-12 results of implementation 1 for Z₂ × Z₆, of implementation 2 and of `certificates/` are the
files written by the original runs (2026-12-23 to 25). The A₄ and D₆ files in `implementation-1/out/` and the control
outputs (except the Z₁₁ records of implementation 2) were written again on 2026-12-29 with the included sources; for A₄ and D₆ they agree with the original run in
every field except the node count, which was larger by one per case (the root). Not included: transversal lists,
intermediate and resume files, large dumps, SAT formulas, the larger proofs (listed in `certificates/notes.md`), and
the outputs of abandoned attempts.

[`approaches-that-did-not-work/`](approaches-that-did-not-work/): other approaches to order 12 (codes, a Lam-type search, counts of configurations, order 10 as a test case) that did not work,
and why; the theorem does not depend on them.

## Reproducing

```
cd implementation-1
python groups.py; mkdir -p tr res
for p in trans plane plane2 plane3; do g++ -O3 -march=native -o $p.exe $p.cpp; done
for g in A4 D6 Z2xZ6; do ./trans.exe tables/$g.txt tr/$g.txt; done   # 46080, 76032, 198144
# orb/ is included; to recompute:  python sat.py A4 -1; python roots.py A4; python make_rank.py A4   (needs numpy, python-sat)
./run.sh A4 0 1 2 3 4 5 6 7 8                  # seconds
./run.sh D6 $(seq 0 22)                        # seconds
./run2.sh Z2xZ6 $(seq 51 -1 0)                 # recorded: cases 2-51 about 4 hours, case 0 about 9.5 hours, case 1 about 5 hours (loaded machine)
grep -c PLANE out/A4_*.txt out/D6_*.txt out2/Z2xZ6_*.txt             # all 0
```

Finished cases are skipped (move the included outputs away to recompute) and an interrupted case resumes from its
`.prog` file. `./run3.sh Z2xZ6 0 5 r` (r = 0, …, 4) runs case 0 in five processes.

```
cd implementation-2-a4-d6
g++ -O3 -march=native -o star2 star2.cpp
./star2 A4 run 0 2 0 1000000 & ./star2 A4 run 1 2 0 1000000 & wait    # under a minute
./star2 D6 run 0 2 0 1000000 & ./star2 D6 run 1 2 0 1000000 & wait    # a few minutes (7 CPU minutes on 2026-12-29)
python agg.py "prog_A4_thr0_sym0_*of2.txt" 110;  python agg.py "prog_D6_thr0_sym0_*of2.txt" 110
cat dump_D6_?of2.txt > dump_D6_all.txt;  python complete.py D6 12 dump_D6_all.txt;  python complete_g.py D6 12 dump_D6_all.txt

cd ../implementation-2-z2z6
gcc -O3 -march=native -o search.exe search.c;  gcc -O3 -o trans2 trans2.c;  mkdir -p cases
./trans2 2 6 all_2x6.txt                                              # 198144
bash run_cases.sh 0 1                                                 # recorded CPU time: 5.6 hours in total
cat cases/*.done                                                      # planes=0 in all 52 lines
```

The programs append to their record files, so move the included records away first. The SAT route is described in
`certificates/notes.md`.

## References

- L. D. Baumert, M. Hall, Jr., Nonexistence of certain planes of order 10 and 12, J. Combin. Theory Ser. A 14 (1973) 273–280.
- J. Egan, I. M. Wanless, Enumeration of MOLS of small order, Math. Comp. 85 (2016) 799–824.
- A. B. Evans, A class of orthogonal latin square graphs, Australas. J. Combin. 57 (2013) 189–216.
- A. B. Evans, Orthogonal Latin Squares Based on Groups, Developments in Mathematics 57, Springer, 2018.
- M. Hall, L. J. Paige, Complete mappings of finite groups, Pacific J. Math. 5 (1955) 541–549.
- Z. Janko, T. van Trung, A generalization of a result of L. Baumert and M. Hall about projective planes of order 12, J. Combin. Theory Ser. A 32 (1982) 378–385.
- F. Lazebnik, A. Thomason, Orthomorphisms and the construction of projective planes, Math. Comp. 73 (2004) 1547–1557.

## License

Text and data: CC BY 4.0 (`LICENSE`). Code: MIT (`LICENSE-CODE`).
