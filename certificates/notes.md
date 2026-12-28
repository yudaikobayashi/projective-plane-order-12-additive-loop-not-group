# SAT formulations and proof certificates

A third route, written without looking at the two search implementations. It does not use candidate counting or the
case split over orbits. Its purpose is to replace "trust the search program" by "trust a proof checker", as far as
that was achieved; the last section says exactly what is and what is not covered.

Notation: G a group of order n with identity e = 0, L(x, y) = xy its Cayley table, cells (x, y), O = (e, e). The
*base lines* are the rows, the columns and the sets L = c.

## Tools

- CaDiCaL 1.9.5 (tag `rel-1.9.5`), built from source with MinGW; `cc.cpp` links its library.
- drat-trim and its `lrat-check` (github.com/marijnheule/drat-trim, commit 2e3b2dc of 2024-11-25).
- The LRAT checker of Lean 4 core, `Std.Tactic.BVDecide.Reflect.verifyCert`, whose soundness is the core theorem
  `verifyCert_correct`; `leancheck/` makes it a command-line program (toolchain `v4.37.0-rc1`). Trusted in that
  program: its DIMACS reader and the compiled code.
- On Windows both CaDiCaL and drat-trim open proof files in text mode, which corrupts binary DRAT (the first Z₉ proof
  came out NOT VERIFIED for this reason). `windows-patches.diff` is the fix ("wb" / "rb") used for all runs here.

## Formula 1: complete sets of MOLS (`gen.py`)

An affine plane of order n contains the Cayley 3-net of G if and only if L belongs to a set of n − 1 mutually
orthogonal Latin squares: coordinatize the three classes of the net by row, column and symbol; the other n − 2
parallel classes are squares M₀, …, M_{n−3}.

Variables m[t][cell][symbol], and E[t][p][q] ("p and q have the same symbol in M_t") for cells p < q on no common
base line. Clauses:

1. every cell of M_t has exactly one symbol;
2. every row, column and L-line contains every symbol exactly once in M_t (Latin, and orthogonal to L);
3. m[t][p][a] ∧ m[t][q][a] → E[t][p][q], and E[t][p][q] ∧ m[t][p][a] → m[t][q][a] in both directions;
4. for every such pair p, q exactly one t has E[t][p][q]. "At most one" is the orthogonality of M_s and M_t; "at
   least one" follows by counting (through p there are n − 2 further lines with n − 1 further points each, and
   (n − 1)(n − 2) points on no base line through p);
5. normal form: M_t(e, y) = y for all y, and M_t(x₀, e) = s_t, where x₀ = 1 and s₀ < s₁ < … are the elements of
   G ∖ {e, x₀}.

*The normal form loses no solution.* Renaming the symbols of each M_t separately keeps the squares orthogonal, so
the row e of every M_t can be made the identity (as it is in L). Then M_t(x₀, e) ≠ e (column e), M_t(x₀, e) ≠ x₀
(the pair (x₀, x₀) of (L, M_t) already occurs in the cell (e, x₀)), and M_s(x₀, e) ≠ M_t(x₀, e) for s ≠ t (the pair
(v, v) of (M_s, M_t) occurs in the cell (e, v)). So the n − 2 values M_t(x₀, e) are the n − 2 elements of
G ∖ {e, x₀} in some order, and the squares can be renumbered to make them increasing.

For n ≤ 6 the generator also writes every clause with its meaning (`.map`), small enough to read.
`checkmodel.py` decodes a model and checks the n − 1 squares directly, without the formula.

## Formula 2: transversals (`gen2.py`)

One variable per transversal of L ("this transversal is a line"). For every pair of cells on no common base line:
exactly one chosen transversal contains both (one clause "at least one", and Sinz's sequential counter for "at most
one"). No symmetry breaking. Correctness: the lines of a plane outside the three base classes are transversals; and
if every such pair is on exactly one chosen transversal, then with the base lines every pair of points is on exactly
one line and all lines have n points, which is a 2-(n², n, 1) design, i.e. an affine plane of order n.
`checkmodel2.py` checks a model directly. The generator enumerates the transversals itself:
2,025 (Z₉), 2,241 (Z₃²), 46,080 (A₄), 76,032 (D₆), 198,144 (Z₂ × Z₆).

## Controls (`sol/controls-2026-12-29.log`, run from the included sources)

| formula | satisfiable, model checked | unsatisfiable, DRAT verified by drat-trim |
|---|---|---|
| 1 | Z₃, Z₂², Z₅, Z₇, Z₂³, Z₃² | Z₄, Z₆, S₃, Z₈, D₄, Q₈, Z₂ × Z₄, Z₉ |
| 2 | Z₇, Z₂³, Z₃² | D₄, Z₉ |

(Z₄, Z₆, S₃, Z₈: Hall–Paige. D₄, Q₈, Z₂ × Z₄: the plane of order 8 is unique. Z₉: see the README.)

## Z₁₂ and Dic₃ (formula 1)

Both formulas have 96,480 variables and 3,601,570 clauses. CaDiCaL: unsatisfiable in 16.6 s and 17.2 s of CPU time.
drat-trim: `s VERIFIED` for both (`sol/Z12.dratcheck`, `sol/Dic3.dratcheck`, 2026-12-24; repeated from scratch on
2026-12-29, `sol/recheck-2026-12-29/`). The proofs (24 MB each) are not included:

```
python gen.py Z12 cnf/Z12.cnf && cadical cnf/Z12.cnf proof/Z12.drat --binary=true ; drat-trim cnf/Z12.cnf proof/Z12.drat
```

This only confirms by SAT what the Hall–Paige theorem gives (these tables have no transversal at all).

## A₄ and D₆: cubes from the stars at O (formula 2)

Formula 2 as a whole was not decided by CaDiCaL for A₄, D₆ or Z₂ × Z₆ in the time tried (some hundreds of CPU
seconds at low priority), nor was formula 1. It is split by the star at O.

**(i) Stars.** If a plane contains the net, the n − 2 lines through O outside the base classes are transversals
through O, pairwise disjoint outside O, covering each of the (n − 1)(n − 2) cells on no base line through O exactly
once. Call such a family a star.

**(ii) Chunks (`chunk.py`).** For stars S₁, …, S_m and the formula F of `gen2.py`, with new variables d_i:
F_chunk = F ∧ (d₁ ∨ … ∨ d_m) ∧ ⋀ (d_i → ℓ) for every literal ℓ of S_i (the 10 transversal variables of S_i).
F_chunk is unsatisfiable if and only if F ∧ S_i is unsatisfiable for every i.

**(iii) Driver (`cc.cpp`).** Loads F_chunk once, solves under the assumption d_i for each i, and after each
unsatisfiable answer writes the lemma ¬d_i into the DRAT proof (it follows by unit propagation from the clauses
CaDiCaL has just derived); at the end it solves without assumptions and the proof ends with the empty clause. The
proof is checked against the chunk formula only, so neither the driver nor the solver is trusted.

**(iv) Symmetry (`symstars.py`).** H is the group of permutations of the cells generated by
(x, y) ↦ (φx, φy) for φ ∈ Aut G, (x, y) ↦ (y⁻¹, x⁻¹) and (x, y) ↦ (xy, y⁻¹). The script checks for every generator
that it is a permutation of the cells, fixes O and maps the set of base lines onto itself, and then generates the
group: |H| = 144 for A₄, 72 for D₆ (36 for Z₉, 288 for Z₃²).
*Lemma.* h ∈ H maps a plane P containing the net to a plane h(P) containing the net, and the star of P at O to the
star of h(P) at O. Hence, if no plane contains the net together with S, no plane contains the net together with
h(S); it is enough to refute one star in every H-orbit. The script takes as representative of each orbit the
lexicographically least image.

From (i)–(iv): **if the list of stars is complete and every chunk formula is unsatisfiable, no affine plane contains
the net.**

### Results

| | A₄ | D₆ |
|---|---|---|
| formula 2: variables / clauses | 3,079,440 / 9,100,080 | 5,086,224 / 15,030,576 |
| stars at O (`stars_dlx.cpp`) | 31,404 | 1,158,678 |
| H-orbits of stars | 395 | 17,415 |
| chunks with orbit representatives | 1 (`A4reps`) | 6 (`D6reps_0..5`, 2,903 or 2,902 stars each) |
| solving, CPU time | 2,011 s | 40,665 to 42,960 s per chunk |
| DRAT proof | 0.35 MB | 0.66 to 0.78 MB per chunk |
| drat-trim | VERIFIED | VERIFIED, all 6 |
| lrat-check (after `drat-trim -L`) | VERIFIED | not run |
| Lean core LRAT checker (after `lratnorm.py`) | VERIFIED | not run |
| all stars without symmetry | 6 chunks of 5,234 stars (`ch_A4_0..5`), 37,164 to 38,221 CPU s each; drat-trim VERIFIED, all 6 | not run |

Logs of 2026-12-24/25: `sol/A4reps.*`, `sol/ch_A4_*.log`, `sol/D6reps_*.log`, `sol/pipeline.log`. All 13 DRAT
files in `proof/` for A₄ and D₆ were checked again with drat-trim on 2026-12-29 (`sol/recheck-2026-12-29/`), the
A₄ ones against chunk formulas regenerated from the included scripts, the D₆ ones against the original chunk
formulas, which the included scripts reproduce byte for byte (`SHA256SUMS`).

About `sol/pipeline.log`: two instances of `pipeline.sh` were running, so every line appears twice, and for D₆ two
`cc` processes wrote each proof and log file at the same time (the ends of `D6reps_0.log` and `D6reps_3.log` are
garbled). This does not affect the conclusion, which rests on drat-trim accepting the stored proof files; these are
the files re-checked on 2026-12-29. The script never reached its last line because it was waiting for the check
described next.

### Not certified: completeness of the star lists

The lists come from enumeration programs. For A₄ two enumerations (`stars2.cpp`, `stars_dlx.cpp`) give the same
set of 31,404 stars, and implementations 1 and 2 count 31,404 as well; for D₆ `stars_dlx.cpp` and implementation 2
both count 1,158,678 (the sets were not compared).

A certificate was designed but its check was not completed for A₄ and not attempted for D₆:
`cover.py` writes the formula "a family of transversals through O covers each of the (n − 1)(n − 2) cells exactly
once, and is none of the listed stars", which is unsatisfiable exactly when the list is complete, and
`covertree2.cpp` writes a DRAT proof of it directly from the exact-cover search tree. For Z₉ this is VERIFIED, and
after removing one star from the list the same proof is NOT VERIFIED, as it should be. For A₄ the proof has
38.5 million lemmas (1.07 GB); its drat-trim check was stopped unfinished on 2026-12-26 and will not be resumed.

So what the certificates establish is: **under (a) the two formulation arguments above, (b) the symmetry lemma
together with the correctness of `symstars.py`'s orbit computation (not needed for the A₄ chunks without symmetry),
and (c) the completeness of the star list, there is no plane containing the net of A₄ (three checkers) or of D₆
(drat-trim).** Point (c) rests on programs, not on a checked proof.

### Z₂ × Z₆

No certificate. Formula 2 has 13,267,728 variables and 39,208,752 clauses; the number of stars at O is estimated
at 6 to 7 · 10⁹ (about 8 · 10⁷ orbits), out of reach for this method as it stands.

## The whole pipeline on Z₉ (seconds)

Run again on 2026-12-29 from the included files, every step with the expected outcome:
330 stars (both enumerations, equal as sets), 24 orbits, chunk of the 24 representatives unsatisfiable,
`proof/Z9reps.drat` VERIFIED by drat-trim, lrat-check and the Lean checker; cover formula proof `proof/tree2_Z9.drat`
VERIFIED; with one star removed NOT VERIFIED; `proof/g2_Z9.drat` (formula 2 as a whole) VERIFIED.

```
mkdir -p cnf
python gen2.py Z9 cnf/g2_Z9.cnf                      # also writes cnf/g2_Z9.cnf.tr (the transversals)
python table.py Z9 cubes/table_Z9.txt
g++ -O2 -o stars_dlx stars_dlx.cpp && ./stars_dlx cnf/g2_Z9.cnf.tr 9 cubes/table_Z9.txt cubes/stars_Z9.txt
python symstars.py Z9 cnf/g2_Z9.cnf.tr cubes/stars_Z9.txt cubes/reps_Z9.txt
python chunk.py cnf/g2_Z9.cnf cubes/reps_Z9.txt 1 0 chunks/Z9reps      # chunk J of K: stars with index = J mod K
./cc chunks/Z9reps.cnf chunks/Z9reps.cubes proof/Z9reps.drat sol/Z9reps.log
drat-trim chunks/Z9reps.cnf proof/Z9reps.drat -L proof/Z9reps.lrat
lrat-check chunks/Z9reps.cnf proof/Z9reps.lrat
python lratnorm.py 212065 proof/Z9reps.lrat proof/Z9reps_n.lrat       # 212065 = number of clauses of the chunk
leancheck/.lake/build/bin/lratcheck chunks/Z9reps.cnf proof/Z9reps_n.lrat
python cover.py Z9 cnf/g2_Z9.cnf.tr cubes/stars_Z9.txt cubes/cover_Z9.cnf
g++ -O2 -o covertree2 covertree2.cpp && ./covertree2 cnf/g2_Z9.cnf.tr 9 cubes/table_Z9.txt proof/tree2_Z9.drat
drat-trim cubes/cover_Z9.cnf proof/tree2_Z9.drat
```

`cc` is `cc.cpp` compiled against the CaDiCaL library (`g++ -O2 -I cadical/src cc.cpp cadical/build/libcadical.a`);
`lratcheck` is built by `lake build` in `leancheck/`. `lratnorm.py` renumbers the LRAT file, because drat-trim's
numbering of deletion lines is rejected by Lean's parser (lrat-check accepts it); it is not trusted, the checker
reads its output against the formula.

## Checking the stored A₄ and D₆ proofs

The formulas are large (185 MB for `A4reps.cnf`, 310 MB for each `D6reps_j.cnf`) and are not included; they are
regenerated in under a minute each and can be compared with `SHA256SUMS`.

```
mkdir -p cnf
python gen2.py A4 cnf/g2_A4.cnf
python chunk.py cnf/g2_A4.cnf cubes/reps_A4.txt 1 0 chunks/A4reps
drat-trim chunks/A4reps.cnf proof/A4reps.drat                      # 13 to 290 s
for j in 0 1 2 3 4 5; do python chunk.py cnf/g2_A4.cnf cubes/stars_A4.txt 6 $j chunks/A4_$j
                         drat-trim chunks/A4_$j.cnf proof/ch_A4_$j.drat; done
python gen2.py D6 cnf/g2_D6.cnf
for j in 0 1 2 3 4 5; do python chunk.py cnf/g2_D6.cnf cubes/reps_D6.txt 6 $j chunks/D6reps_$j
                         drat-trim chunks/D6reps_$j.cnf proof/D6reps_$j.drat; done      # about 1 min each
```

`chunk.py` overwrites the `.cubes` files with identical content. `cubes/stars_A4.txt` (all 31,404 stars),
`cubes/reps_A4.txt` and `cubes/reps_D6.txt` are included; the list of all stars of D₆ (57 MB) is not: `table.py`,
`stars_dlx` and `symstars.py` reproduce it (the D₆ enumeration took 13 hours of wall time at idle priority on a
loaded machine; `symstars.py` on the original list gave `reps_D6.txt` again on 2026-12-29).

## Not included

`cnf/` (all formulas), the chunk formulas, `proof/Z12.drat`, `proof/Dic3.drat`, the LRAT files (96 MB for
`A4reps`), `cubes/stars_D6.txt`, the cover formula and tree proof for A₄ (1.07 GB), the solver and checker binaries,
and the abandoned attempts (whole-formula runs, a cover formula split into cubes, a sampled Z₁₁ run).
