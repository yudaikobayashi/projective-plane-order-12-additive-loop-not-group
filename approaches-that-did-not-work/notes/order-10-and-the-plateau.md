# The proof for order 10 read as a theory, and the "plateau" inverse problem

> One of the approaches that did not work; see the [README](../README.md) of this folder. The pseudo-models PM1–PM10 it refers to are defined [there](../README.md#pseudo-models). Programs: [`../code/order10-local-models/`](../code/order10-local-models/) (§1–§3) and [`../code/plateau-order8/`](../code/plateau-order8/) (§4–§5). This note is an English summary of two working logs (2026-12-26), not a translation. Labels: [lit] read in a primary source, [rec] taken from earlier records, [comp] computed, [hand] hand argument (not independently re-checked), [est] estimate.

**Status.** Not peer reviewed, not formalised. Derivations and programs were made by AI (Claude, Anthropic). The computations were run once; the symmetry reduction of one counting program had a bug that was found and fixed (§2). No non-existence result.

## 0. Summary

1. Each stage of the proof that there is no plane of order 10 was matched with the pseudo-models. PM1 and PM5 die at the minimum-weight stage (the 0/1 property of rows and columns), PM2 dies because the code is built at a prime (2, 5) for which no twin exists, PM4 dies at the numerical values of the Gleason unknowns, and PM3 (the local random model) is never refuted by theory: the computer search only confirms that the search tree dies where the random model's first moment drops below 1. **No single fact removes all pseudo-models at once.**
2. For the weight-15 case the smallest contradictory sub-configurations were found by exact counting: they involve 5 of the 15 secants of a complete 6-arc of the dual plane and are not local (about 51 lines × 75 points). The boundary between solvable and unsolvable sub-problems lies where the first-moment prediction equals 1.
3. "Excess" R = log₁₀(actual count) − log₁₀(first-moment prediction): real planes of order 8 have R ≈ 24–27 in the hyperoval tree, order 10 has R ≤ 2.7 where measured. Non-existence would follow from an upper bound on R; **no principle bounding R was found.**
4. The "plateau inverse problem" (large R forces algebraic closure) is **false as stated**: 7/8 of the order-8 plateau nodes are Mathon's abstract hyperoval, which is not a plane (PM6). Closure rates in the non-Desarguesian planes of order 9 are only 1.4–1.7 times the random baseline.

## 1. Stages of the proof and where the pseudo-models fall [hand, standard facts]

Stages: S0 — 2 ∥ 10 gives rank₂ = 56 and a doubly even self-dual extended code. S1 — minimum weights (nothing below 11, weight 11 only lines, weight 12 hyperovals). S2 — Gleason/MacWilliams: the enumerator is fixed by w12, w15, w16; if all three are 0, w19 = 24,675. S3 — configurations around words of weight 15 (1), 12 (396), 16 (6), 19 (66 → 45). S4 — exhaustive search.

| pseudo-model | survives | falls at |
|---|---|---|
| PM1 rational / 2-adic integral | S0 (dimension and self-orthogonality use only A Aᵀ = 10I + J 2-adically) | S1: "a word meets every line with the same parity" together with "the 11 lines through a point partition the other points" (0/1 property of rows and columns) |
| PM5 Type II integral solutions | S0 for the row code (a row of norm 11 has a number of odd entries ≡ 3 mod 4) | for the column code at S0 (not doubly even); for the row code at S1. Row side: 3-line argument [hand], not checked on the actual Hall–Ryser matrix |
| PM2 p-adic twin | — | before S0: for p = 2, 5 there is no prime q ≡ 10 (mod p^k) |
| PM3 local random model | S0–S3 | S4: the search confirms the random model rather than refuting it (§2, §3) |
| PM4 m = 1 (n = 2) | S0–S2 (Fano plane, [8,4,4]) | numerical values: the number of Gleason unknowns relative to the minimum weight n + 2 differs with n (n = 2: 0, n = 10: 2, n = 18: 10) |

In every weight case, PM1, PM2, PM4, PM5 are gone before the case split (by S2); inside the case split the only opponent is PM3.

## 2. Weight 15: the minimal contradictory cores [comp]

A weight-15 word is a complete 6-arc O of the dual plane. Fifteen secants (the duads of O), 36 tangents, 60 passants; outside points lie on 1 or 3 secants; the 15 three-secant points are the 15 perfect matchings (synthemes) of K₆; a passant contains exactly two of them, whose union is a 6-cycle. The case becomes the packing problem W15: for every duad e, partition the 36 six-cycles avoiding e into six groups of six, such that (P1) two 6-cycles sharing a matching are never in the same group and (P2) two 6-cycles share a group at most once over all duads. (The 51 × 75 matrix of Bright et al. is the sub-problem on 5 duads.)

Let L(Γ) be the exact number of solutions of W15 restricted to a set Γ of duads (a graph on 6 vertices), and pred(Γ) = N1^k · p_a^(#adjacent pairs) · p_d^(#disjoint pairs) the first-moment prediction.

* One duad: N1 = 42,496 (agrees with 41,475 + 1,021 of Bright et al.). Two duads: adjacent 47,785,618 (p_a = 0.02646), disjoint 645,248 (p_d = 3.573 × 10⁻⁴).
* Up to 4 duads every type has solutions (SAT and exact counting); log₁₀ L vs log₁₀ pred agree within about 0.7.
* 5 duads (15 types): 8 types solvable, **7 types unsolvable**: 4-cycle + pendant edge; K₁,₃ + 14 + 25; K₁,₃ + path 1-4-5; triangle + path 4-3-5; 4-cycle + disjoint edge; 5-cycle; path P₆. Their log₁₀ pred are −0.11, −1.98, −1.98, −3.85, −3.85, −1.98, −3.85; the smallest solvable one has −0.11 (L = 4). **The border is at pred = 1.**
* 6 duads: of the 16 types with pred ≤ 10², only K₁,₅ + 23 is solvable (L = 16, pred 10^−1.5).
* Bug and fix: the first batch program used a wrong orbit reduction; its output `w15batch_results_BUGGY_orbits.txt` is invalid and is not included. `w15fast.py` takes orbits only under the stabiliser of Γ; its values for 2, 3, 4 duads agree with a slow second implementation (`w15count.py`, corrected) and with SAT. No independent re-check beyond that.

Consequence: a short hand proof of the weight-15 case is not to be expected (2 % as recorded): the contradiction needs 5 of 15 secants, 30 of the 90 one-secant points, and potentially all 60 passants.

## 3. The hyperoval tree of order 8 and 10 [comp]

Model: F a 1-factorisation of K_{n} (the secant PQ of a hyperoval), blocks = the outside points of the secants Pa; L_k = number of ways to add k blocks. For all 6 classes of 1-factorisations of K₈:

| class of F | L₁ … L₈ | pred L₄, L₈ | extends |
|---|---|---|---|
| (4,4)×21 | 240, 1736, 848, 360, 144, 128, 128, 128 | 2.5, 3·10⁻²⁴ | yes |
| (8)×21 (perfect) | 138, 528, 56, 16, 16, 16, 16, 16 | 0.17, 3·10⁻²⁷ | yes |
| (4,4)×9 + (8)×12 | 132, 408, 68, 68, 8, 0 | 0.05 | dies at block 6 |
| (4,4)×13 + (8)×8 | 136, 232, 28, 0 | 0.001 | dies at block 4 |
| (4,4)×7 + (8)×14 | 128, 378, 2, 0 | 0.04 | dies at block 4 |
| (4,4)×3 + (8)×18 | 140, 348, 25, 0 | 0.01 | dies at block 4 |

The first moment says "dies at block 4" for all six; four do, two reach a plateau (L_k constant from block 4–5 on, ratio 10²⁴–10²⁸ to the prediction). For order 10 [rec, lit] the prediction is L₄ = 3, L₅ = 3·10⁻⁹, and the literature has 58 completions at block 6 and none at block 7: all 396 classes behave like the four dying classes of order 8. *(Correction by the later log, §4: the "plateau" counts abstract hyperovals, not hyperovals of planes.)*

Named observations (not theorems): **F1 first-moment rule** — the order-10 trees die at the depth where the pairwise-independent expected count drops below 1. **F2 plateau** — in existing planes the count becomes constant from some depth on. Excess R: order 8 has R = 24–27 at the end of the tree; order 10, W15, R ≤ 2.7 (one type), otherwise ≤ 0.7. A plane of order 10 would need R ≥ 180 in W15 and about R ≥ 60 in the hyperoval tree. "Non-existence ⇔ R bounded" is the form a theory would have to take; there is no principle that bounds R from above.

Transfer: W15 is specific to n = 4, 10 (n² − 14n + 40 = 0). The hyperoval formulation is uniform in even n, but measuring F1 for order 12 costs as much as the search.

## 4. The plateau inverse problem [comp, lit]

Question: does large excess force algebraic closure (Desargues configurations, subplanes)? Order-8 data (all ~5,000 nodes of the six trees):

* **Fact A.** Every node that reaches depth 8 has no "open" quadrangle (two of the three diagonal points share a secant but the third is not on it). A single open quadrangle kills the node later. The four dying classes already contain 8, 12, 8, 6 four-cycles of two factors whose diagonals are not in one factor; the two extending classes contain none. Lemma [hand, 3 lines]: three perfect matchings of K₆, pairwise sharing an edge, share a common edge; so quadrangle types are closed / passant / open only.
* **Fact B (correction of §3).** Of the 128 and 16 depth-8 nodes, only 16 and 2 (1/8) are hyperovals of real planes. The other 112 and 14 satisfy "63 perfect matchings of K₁₀, each pair of disjoint edges in exactly one", with the same local quadrangle statistics, but the graph of pairs not sharing a secant does not split into 28 copies of K₉, so passants cannot be built. Groups: real ones generate PSL(2, 8) (order 504), the others A₉ (181,440). **So 7/8 of the plateau is not a plane; the excess comes from a structure weaker than a plane.**
* [lit, via Bamberg–Klawuhn arXiv:2507.00813, Example 4.3 and §5, read] These are Thompson's abstract hyperovals (1980); order 8 has exactly two, with stabilisers PΓL(2, 8) and M₉:C₃ (Mathon 1981), ratio 1512/216 = 7, matching 112/16 = 14/2 = 7. De Clerck 1979: abstract hyperoval of order 2s ⇔ partial geometry pg(s, 2s − 2, s − 1); none of order 6; none of order 10 (Lam–Thiel–Swiercz–McKay 1983). So w12 = 0 for order 10 is the stronger statement that no abstract hyperoval of order 10 exists. (Thompson, Mathon, De Clerck: original papers not read.)
* The deep-dying class (4,4)×9 + (8)×12 survives exactly on the branches where the third point of each of its 12 non-closing 4-cycles appears late; the depth of death is decided by where the defect sits in the block order, not by structure.
* No additive law "each closed configuration multiplies the count by c" was found; the relation is a threshold (open = 0 is necessary).

## 5. Closure rates in planes of order 9 and 16 [comp, lit]

Desargues measured as the agreement count c of two bijections (random baseline 1, Desarguesian n − 2):

| plane | Fano share of quadrangles | mean c | share with c maximal |
|---|---|---|---|
| PG(2,9) | 0 | 7.00 | 1 |
| Hall 9 | 0.205 | 1.73 | 0.051 |
| dual Hall 9 | 0.204 | 1.73 | 0.051 |
| Hughes 9 | 0.132 | 1.60 | 0.018 |
| Hall 16 | 0.636 | 5.51 (of 14) | 0.042 |

Ostrom's pigeonhole [lit: strong form in the introduction of Lazebnik–Leshock, Des. Codes Cryptogr. 90 (2022) 1203, read; Ostrom 1957 not read] forces at least 2 Desargues pairs per configuration; the random expectation is C(n−1, 2)/(n − 3) = 4.67 for n = 9; measured 7.08, 7.12, 6.63, and the minimum 2 occurs in 2–3 % of cases. **What is forced is below the random baseline**, so Ostrom forces no excess.

Statements and their status: (I-0) Ostrom — proved, forces no excess. (I-8) abstract hyperovals of order 8 have no open quadrangle — computed for all nodes, hand proof incomplete. (I-1, conjectural) every finite plane has mean c ≥ 1 + δ — no handle. (II) an upper bound on excess for non-prime-power orders — could not be formulated. "Large R ⇒ plane" — **false** (Mathon). "Large R ⇒ an exact symmetry" — stronger than the open question whether every finite plane has a non-trivial collineation (PM4 applies).

## 6. Where to restart

* An upper-bound principle for the excess R (§3), or a principle that turns large R into an exact central collineation. Without one of these, the direction is below 0.5 %.
* Smaller items recorded as possible: mean c for all known planes of order 16, 25, 27 (whether some plane is close to the random baseline); a hand proof of (I-8).
