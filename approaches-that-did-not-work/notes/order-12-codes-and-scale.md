# Order 12 by codes: Lam's method, its size, and three attempts to shrink it

> One of the approaches that did not work; see the [README](../README.md) of this folder. The pseudo-models PM1–PM10 it refers to are defined [there](../README.md#pseudo-models). Programs: [`../code/order12-size/`](../code/order12-size/) and [`../code/z4-codes/`](../code/z4-codes/). English summary of five working logs (2026-12-22 to 2026-12-26). Labels: [lit] primary source read, [rec] earlier records, [comp] computed, [hand] hand argument (not independently re-checked unless stated), [est] estimate, [mem] from memory only.

**Status.** Not peer reviewed, not formalised. Derivations and programs were made by AI (Claude, Anthropic). Where two records give different size estimates, the later one is used and the difference is noted (§2).

## 1. What is forced, and what cannot be removed linearly [rec, comp]

For a plane of order 12 the binary code is not self-dual (4 ∥ 12), its 2-rank r lies between 35 and 78 (r ≤ 78 from shadows and the Arf invariant), and the record's Proposition 1.1 says: **an even-type set of size 14 (hyperoval), 18, 22 or 26 must exist.** Exact LP (`lpx.py`: equalities eliminated exactly, then an exact rational phase-1 simplex; r = 78 with A_w = B_w for w ≡ 0 mod 4, Bruen's bound A₁₄₂ = 0, B₂₄ ≥ C(157, 2)):

| sizes set to 0 | result |
|---|---|
| even 14, 16, 18, 20; odd 17, 21 | feasible; only 22 remains |
| even 14, 16, 18, 20, 22; odd 17, 21 | feasible; only 26 remains |
| even 14, 18, 22, 26 | infeasible (Proposition 1.1 reproduced) |

So **22 alone and 26 alone cannot be excluded by linear conditions.** The floating-point solver HiGHS wrongly reported infeasibility on the same problem; only the exact computation is used. Splitting into the three self-dual [158, 79] codes when r = 78 does not change feasibility (W_i = (W_D − W₀)/3 is always a solution) [hand].

Forced counts (anatomy, exact LP with binary search, r = 78): if 14, 18, 22 are absent, **at least 3,091,379 sets of size 26** (the analogue of w19 = 24,675 for order 10); also A₁₄ + A₁₈ + A₂₂ + A₂₆ ≥ 721; with 14 absent A₁₈ + A₂₂ + A₂₆ ≥ 7,337; with 14, 18 absent A₂₂ + A₂₆ ≥ 109,242. For r = 77: 1,362 and 5,976,755; r = 70: 781,436,049. Only r = 70, 77, 78 were computed, so this is not stated as a proposition for all r.

## 2. Size of the search [lit, comp, est]

Order 10 for comparison [lit: Bright et al., arXiv:1911.04032, 2001.11973, 2001.11974, 2012.04715, full texts; Lam–Thiel–Swiercz 1989; Lam's Monthly article]:

| case | starts | original | SAT re-proof |
|---|---|---|---|
| weight 15 | 1 | 3 h (1973) | 6.8 s |
| weight 12 (oval) | 396 one-factorisations of K₁₀ | 183 days VAX (~4,400 h) | 1,850 core-hours; 58 completions at block 6, none at block 7 |
| weight 16 | 6 configurations (10 after refinement) | ~2,000 h | ~30 h |
| weight 19 | 66 → 45 by hand; A2 639,075 | 800 VAX-days + ~2,000 h CRAY-1A; 2·10¹⁴ cases | 16,600 core-hours |

Order 12, hyperoval case: 526,915,620 starting one-factorisations of K₁₂ (Dinitz–Garnick–McKay 1994). Measured tree widths with Knuth's random descent (`blk.cpp`, two random F each): order 10 — L₁ = 3.78·10⁵ (exact count 377,850), L₂ ≈ 3.3–4.3·10⁷; order 12 — L₁ = 5.6·10¹¹, L₂ ≈ 3.4–3.6·10¹⁷. Pairwise compatibility p = 2.3·10⁻⁴ (order 10) and 1.1·10⁻⁶ (order 12); the model predicts death at F + 5 blocks for order 10 (correct) and F + 5–6 for order 12. Width per start in block units: ~4·10⁷ (order 10) vs ~6·10¹⁷ (order 12), ratio 1.5·10¹⁰; with the ratio 1.33·10⁶ of starts this is **about 2·10¹⁶ times the order-10 oval case for the hyperoval case alone**, i.e. about 4·10¹⁹ core-hours at the same speed (10¹⁴–10¹⁵ with known reductions).

*Discrepancy between records.* The strategy report (12-26) and an earlier log (12-22) give "≥ 10¹¹ core-hours" for the hyperoval case; another estimate in the 12-22 log gives ≥ 1.5·10¹³; an estimate before that (theory1) gave 2.5·10⁹. The later measurement (anatomy, 12-26) above supersedes them; it says the ≥ 10¹¹ figure is a correct lower bound but about 8 orders too small. Likewise the commonly quoted "10⁷ times too far" is the ratio of the lower bound to a PC budget, not the actual factor.

Other cases: size 18 has about 18 skeletons (from 16 four-regular graphs on 9 vertices, a number quoted from memory and not checked, + 2); size 22 about 10¹⁵ classes of (22₄) configurations and size 26 about 10⁴⁰ (± 10 orders) [est, calibrated on the known counts of (18₄), (19₄) configurations, which were not checked against the literature]. Each skeleton is followed by an extension of the hyperoval kind.

Hand results [hand]: a minimal 22-set has no 10-secant; a minimal 26-set has no 10- or 12-secant (14 is impossible for any 26-set); point types of a minimal 26-set reduce from 11 to 6. Effect on the skeleton counts: negligible.

## 3. Z/4 codes and a Gleason-type theorem (length 160) [hand + comp]

Proposition 1.1_R: for 4 ∥ n, the Z/4-span C_R of the lines has |C_R| = 2^{N+1}, type 4^r 2^{N+1−2r}, and C_R = H_R^⊥ where H_R is spanned by differences of lines. Independently re-derived (97 %) and checked on PG(2, q) for q = 2, 3, 4, 5, 7, 8, 9 (it fails for q = 8, 2 and odd q, as it should). It follows directly from Klemm 1986 (cited through Xiang's 2004 survey, original not read) and corresponds to Lander's chain (Lander 1983 not read): **not new.**
Extension by three coordinates gives a Type II self-dual Z/4 code of length N + 3 = 160 for n ≡ 4 (mod 8) (n = 12, 20, 28). [lit] Dougherty, Math. J. Okayama Univ. 40 (1998) 45–54 (read) uses the same three-coordinate trick over fields; Dougherty–Gulliver–Ramadurai 2007 (not read) probably contains the ring version.

Counting unknowns (mod-p rank computations): general Type II Z/4 codes of length 160 have a 154-dimensional space of symmetrised enumerators (Molien series (1 + t¹⁶)/((1 − t⁸)²(1 − t²⁴))); split by the extension: 420; adding minimum weights (+178 ranks), Bruen (+1), moments of intersections with lines (+1): **239 unknowns**. Projected to the binary data (numbers of even-type sets) the image is 20-dimensional — exactly the dimension the binary conditions alone give. **The Z/4 identities do not remove a single binary unknown**; the extra 220 are new unknowns (joint distribution of residue and torsion parts). Positive control order 4: 12 → 1 dimension by minimum weights alone, the same as binary. Reason: doubly even binary codes of length ≡ 0 mod 8 containing 1 are residues of Type II Z/4 codes (for self-dual binary codes this is Theorem 3 of the survey of Rains and Sloane, arXiv:math/0208001, read; the general case was not checked). Factor gained: **1**. The non-negativity of the 3,180 joint counts (an exact LP with 240 unknowns) was not run (5 % to remove 22 or 26; the hyperoval case would remain).

## 4. The ternary code as a filter [hand + comp]

The ternary code imposes **no** linear condition at the starting one-factorisation F (S = H ∪ {X_i}: C|_S = F₃²⁵, no word of C^⊥ supported on S, only ⟨PQ⟩ of C) [hand]. The 91 secants span ≤ 78 dimensions over F₃ [hand]. With B blocks through P (including PQ) the known columns number 14 + 11B with B relations, and the measured rank is exactly 14 + 10B (orders 12 mod 3 and mod 2; order 10 mod 5: 12 + 8B) [comp, `rankblk.py`]; so the rank bound 78 acts first at **B = 7**, i.e. after at least 65 of 143 outside points are known — the depth where the search dies anyway. Order 10 control (5 ∥ 10): bound 55, acts at B = 6, the last level before the known death. Weight-distribution LPs on the hyperoval code T = [143, 64, ≥ 15] are independent of F. Moorhouse's net results bound special triples from above, so F can never violate them. Factor gained: 1 on the starts, 1–10 on the search [est].

## 5. Other theory on the starts [hand]

The hyperoval structure gives a 2-(66, 6, 1) design with 91 parallel classes, a strongly regular graph srg(143, 70, 33, 35) on outside points, NᵀN = 10I + J − A(T(14)); all eigenvalue and Bruck–Ryser-type conditions hold. The structure 12 = 3·4 gives a dual maximal arc of degree 6 (66 points) and, for |S| ≡ 2 (mod 4), a dual even-type set of lines meeting S in 0 mod 4 points — sizes 46–66 in the cases checked, nothing small. The only forced count is 3,003 four-cycles. 6-arcs exist in every plane of order 12 (one start instead of 5·10⁸), but without parity constraints the tree becomes the whole plane.

## 6. Verdict and restart conditions

| factor | order 10 | order 12 | ratio | removable by theory? |
|---|---|---|---|---|
| forcing | equalities ⇒ w19 = 24,675 | one of 14, 18, 22, 26 | — | needs a non-linear forcing of 2-word intersections |
| starts (lightest case) | 396 | 526,915,620 | 1.3·10⁶ | no |
| tree width per start | 4·10⁷ | 6·10¹⁷ | 1.5·10¹⁰ | no |
| other cases | 1, 10, 66 → 650,370 | ~18, ~10¹⁵, ~10⁴⁰ | 10⁹–10³⁴ | only by removing 22 and 26 |

Restart if: a split weight enumerator relative to a forced word z (coordinates split at z) gives a contradiction in exact LP (3 % for the hyperoval, 5 % for 22 or 26; not run; positive controls: hyperovals of order 4 and 8); or a non-linear constraint removes 22 and 26 (genus-2 enumerators, < 2 %).
