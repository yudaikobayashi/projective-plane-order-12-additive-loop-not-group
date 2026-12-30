# Glynn-type counting of small configurations, and planes modulo m

> One of the approaches that did not work; see the [README](../README.md) of this folder. The pseudo-models PM1–PM10 it refers to are defined [there](../README.md#pseudo-models). Programs: [`../code/linear-spaces-and-mod-m/`](../code/linear-spaces-and-mod-m/). English summary of one working log (2026-12-27; the 28 candidates of that log are rows E1–E28 of the [README](../README.md) of this folder). Labels: [lit] primary source read, [comp] computed, [hand] hand argument (not independently re-checked), [mem] from memory only.

**Status.** Not peer reviewed, not formalised. Derivations and programs were made by AI (Claude, Anthropic). Nothing here survived as a route to non-existence; the value is the calibration in §1 and the pseudo-model in §2.

## 1. Glynn's counting extended to all linear spaces (failed, PM3)

**Idea.** Kaplan–Kimport–Lawrence–Peilen–Weinreich, *Counting arcs in projective planes via Glynn's algorithm*, arXiv:1612.05246 [lit]: in every plane of order n, the number of k-arcs is a universal polynomial P_k(n) minus a combination of the numbers of a few "superfigurations"; Glynn 1988 (as reported there) gets P_7(6) = −29,257,200 < 0, hence no plane of order 6 — a third proof, using only counts of 7-point configurations. Earlier records had dismissed integrality/non-negativity of k-arc counts on paper; no computation had been done.

**What was done [comp].** `glynn.py` implements Glynn's recursion for all linear spaces on ≤ 9 points (classes 1, 1, 2, 3, 5, 10, 24, 69, 384 — matching the literature; the 7-, 8- and 9-arc formulas agree with the paper, `check.py`).

* **Integrality:** for the 487 classes on ≤ 9 points that are not superfigurations (499 classes in all, 12 superfigurations) and every n = 2..199, the polynomial part and the superfiguration coefficients are divisible by |Aut|. No violation. P_7/7!, P_8/8!, P_9/9! are integers for n = 2..40 (`arcs.py`). Integrality is automatic.
* **Non-negativity LP** (`lp.py`; unknowns = numbers of superfigurations, constraints = every class count ≥ 0; floating-point HiGHS, not re-done exactly):

| n | up to 7 or 8 points | up to 9 points |
|---|---|---|
| 3, 4, 5 | values determined (n = 4: Fano 360, Möbius–Kantor 2520, as in PG(2,4)) | n = 5: unique (0, 0) |
| 6 | infeasible (Glynn reproduced, at 7 points) | infeasible |
| 7 | Fano between 0 and 33,516: nothing forced | at least 57,009 Möbius–Kantor configurations forced |
| 8–12, 20 | nothing forced | nothing forced |

**Ten points [comp]** *[edited; from a separate log of 2026-12-20, programs not included]*. The same linear program was run with all 5,250 linear spaces on 10 points. For k = 7, 8, 9, 10 the only order with a contradiction is n = 6. At 10 points exact integer solutions were found for n = 4, 5, 9–15, 18 and 20; for n = 2, 3, 7, 8 the floating-point run at 10 points was not decisive. Congruences do not help for n = 10, 12.

**Where it stops.** In these computations the LP on k-point configurations forces something only from about k = n + 1 (n = 6, contradiction at 7 points) or k = n + 2 (n = 7, 9 points) on — a quantitative form of PM3. Order 10 needs k ≥ 11–12 (232,929 and 28,872,973 classes, OEIS A001200), order 12 needs ≥ 13 points, where the classes cannot be enumerated. P_9(10)/9! = 43,040,250 > 0 and P_9(12) > 0. Restricting to configurations on c lines (an upward-closed family; the recursion still closes [hand]) turns c = 5 into counting partial configurations of 3 MOLS, but needs about c·n points.

**Restart condition.** Only if an 11-point LP for order 10 were wanted as a check of the method (estimated thousands of core-hours; not proposed, and it would not reach order 12).

## 2. Planes modulo m (failed, new pseudo-model PM8)

**Idea.** To kill the Type II integral solutions (PM5) one needs that entries are 0/1. 0/1 are Teichmüller representatives, so "0/1 matrix A with A Aᵀ ≡ AᵀA ≡ nI + J (mod 2^t)" becomes, Witt component by component, a polynomial system over F_2. Look for an obstruction at some level t.

**What was found [hand].**
* t = 2, n ≡ 2 (mod 4): the rows alone give rank_2 A = (N + 1)/2 and the extended code is self-dual doubly even; for n ≡ 6 (mod 8) the length is not a multiple of 8 — exactly the classical order-6 argument.
* n ≡ 4 (mod 8), mod 8: the Z/4 statement of the order-12 code note (type 4^r 2^{N+1−2r}, Type II of length N + 3) holds from the mod-8 congruence alone; nothing new.
* For general (not 0/1) lifts the only obstruction is diagonal (weights mod 4) — the genus-level invariant of the lattice note, automatic once Bruck–Ryser holds. For 0/1 lifts the obstruction is the whole symmetric matrix and has no group action: the problem splits into "genus level (automatic) + positions (the original problem)" with no invariant in between (same shape as the meta-principle M5 of the order-18 records).
* wt/4 mod 2 on a doubly-even code is a cubic, not a quadratic, form (parity of triple intersections), and A Aᵀ fixes only pairwise intersections; no Arf-type invariant closes. Mod 16 would need four-line patterns, not determined by A Aᵀ (see the even-order note §6).

**Pseudo-models [comp/hand].** `modular.py`:

| n | modulus m | non-plane solution |
|---|---|---|
| 6 | 5 | complement of the Paley design (43, 22, 11) [comp] |
| n ≡ 2 (mod 4) | divisors of n − 1 | complement of a Hadamard design; n = 10 mod 9, 18 mod 17, 26 mod 25 [hand] |
| any | divisors of n | the all-ones matrix J (N ≡ n + 1 ≡ 1) |
| 20 | 16, 33 | symmetric designs (421, 85, 17), (421, 120, 34) would be solutions (existence not checked) |

**Where it stops.** Any argument using 0/1 positions plus a congruence to one modulus is passed by these. Several moduli at once means the exact values — the original problem. The relaxation is not new: m-modular symmetric designs go back to Marrero–Butson, *Modular Hadamard matrices and related designs II*, Canad. J. Math. 1972 (abstract only seen, body not read).

## 3. Other candidates of the same log

26 further candidates (Weil-type characteristic polynomials of AP, interlacing families, equivariant topology, Chevalley–Warning, Hecke-algebra flag modules, quantum codes [[421,1,21]]_5, completely positive factorisations, neighbour moves from Type II solutions, Ostrom-type forced configurations, slice rank, hypercontractivity on S_n, local limit theorems, critical groups, Hodge–Riemann for matroids, Ehrhart counts, …) were dismissed on paper; each with its reason is a row E3–E28 of the [README](../README.md) of this folder. Xu, arXiv:1707.02208 (math.GM; claims non-existence for orders 10–28; abstract only, body not read) was not trusted: an argument using only rational/integral congruences is incompatible with the Type II integral solutions for n = 12, 20 (PM5).
