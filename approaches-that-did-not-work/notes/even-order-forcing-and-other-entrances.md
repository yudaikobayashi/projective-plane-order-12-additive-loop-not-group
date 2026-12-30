# Entrances not in the record: three near misses and why they stop

> One of the approaches that did not work; see the [README](../README.md) of this folder. The pseudo-models PM1–PM10 it refers to are defined [there](../README.md#pseudo-models). Programs referred to below are in [`../code/even-order-and-other-entrances/`](../code/even-order-and-other-entrances/). This note is reproduced from the working record with file paths adapted; its content is unchanged unless marked *[edited]*.
> *[edited]* The one-line verdicts on all 38 candidates are rows F1–F38 of the [README](../README.md) of this folder.

**Status.** Not peer reviewed, not formalised, not independently re-checked. Hand arguments and three small computations (§5). Programs and derivations by AI (Claude, Anthropic). **No non-existence result is obtained, and no entrance survives.** Nothing here is claimed to be new.

Notation: Π a projective plane of order n, N = n² + n + 1, A its incidence matrix, PM1–PM5 the pseudo-models of the README. The full list of 38 candidates with one-line verdicts is in the [README](../README.md) of this folder, rows F1–F38.

## 0. Summary

| § | entrance | what is true | where it stops |
|---|---|---|---|
| 1 | the theorems that derive "n is a prime power" from incidence axioms alone in even order (Dembowski, Heise) | the mechanism is: parity (nucleus of an oval) → a regular generalized quadrangle → a symmetric design in which every line meets every block → a projective 3-space | it needs a large interlocked family of ovals; a single plane is not forced to contain even one oval. Does not act on order 10 |
| 2 | real mutually unbiased bases from a plane of order n ≡ 0 (mod 4) and a Hadamard matrix of order n | a three-vector argument modulo 4 excludes three unbiased real Hadamard matrices of order 4s², s odd: an obstruction of 0/1 type that is not Bruck–Ryser | vacuous for n ≡ 0 (mod 4); the four-vector level is free (computed for n = 4); 7 such bases exist in R^144 |
| 3 | the cubic form "weight/4 mod 2" on the doubly even code (n ≡ 2 mod 4), and the residues modulo 16 without a 2-adic twin | the polarisation of the cubic form is the relation "three lines are not concurrent"; n ≡ 10, 12 (mod 16) are not congruent to any prime power modulo 16 | the only independent evaluation of the cubic form is Gleason's theorem (already used by Lam); a congruence modulo 16 needs intersections of four lines |
| 4 | permanents in characteristic 3 | per A is computable in polynomial time modulo 3 when n ≡ 2 (mod 3) (Kogan); per PG(2,q) ≡ 0, 0, 1, 0 (mod 3) for q = 2, 3, 4, 5 | 3 ∤ n: p-adic twin. 3 ∣ n: no second evaluation of the number of systems of distinct representatives |

## 1. Prime power from incidence alone: the even-order theorems

### 1.1 What the literature has

Two theorems reach "n = 2^k" for a combinatorial structure of even order with no hypothesis on automorphisms, no quadratic form and no computer.

* **Dembowski (1963/64).** A finite inversive plane of even order n is the geometry of plane sections of an ovoid of PG(3, n); in particular n is a power of 2.
* **Heise (1974).** A finite Minkowski plane of even order is Miquelian. Minkowski planes of order n are the same as sharply 3-transitive sets of permutations of n + 1 points; projective planes of order n are the same as sharply 2-transitive sets on n points.

Bagchi's proof of Dembowski's theorem (arXiv:2303.02013; read through an HTML rendering) isolates the steps:

1. The derived structure at a point x is an affine plane of order n in which the circles not through x are ovals. n even ⇒ every oval has a nucleus (the tangents are concurrent).
2. Hence (Lemma 3.3(b), 3.4): for a point x off a circle C, exactly one circle of each pencil at x touches C; for two points e = {x, y}, exactly n − 1 circles touch every circle through e, and they partition the remaining points. The second statement is "upper bound by parity, and the average equals the upper bound".
3. Points and circles, with the pencils as lines, form a generalized quadrangle of order (n, n). Step 2 produces C(n² + 1, 2) induced K_{n+1,n+1}, the maximum, so the quadrangle is regular (Lemma 2.1).
4. Benson (1970): a regular generalized quadrangle of order (n, n) is W(n). The proof builds a symmetric design with the parameters of PG(3, n) in which every line meets every block and quotes
5. Dembowski–Wagner (1960): such a design is PG(d, q), q a prime power, d ≥ 3. Behind it is Veblen–Young: a projective space of dimension ≥ 3 is Desarguesian.

**Observation.** In every case found, the prime power comes from step 5: a projective space of dimension at least 3 is constructed. Parity (step 1) is what makes the construction close up, and it enters only through nuclei of ovals.

### 1.2 Transfer to a single plane

An inversive plane of order n is n² + 1 affine planes of order n (one per point) sharing their ovals: each derived plane carries the n²(n − 1) circles not through the point, a family of ovals in which three points determine one. A Minkowski plane is (n + 1)² interlocked affine planes. The forcing uses the whole family.

For a bare plane Π of even order:

* No oval is forced. Four of the known planes of order 16 have no hyperoval (Penttila–Royle–Simpson 1996; from memory, not re-read), and for order 10 Lam–Thiel–Swiercz–McKay 1983 showed that no hyperoval exists at all. So step 1 has no object to act on, and the entrance does not act on order 10 (third sieve fails).
* The forced objects in even order are codewords of the binary code. For n ≡ 0 (mod 4) the record has "an even-type set of size 14, 18, 22 or 26 exists" (order 12). A hyperoval gives an abstract hyperoval (Thompson) = pg(6, 10, 5) for order 12; this is recorded in [order-10-and-the-plateau.md](order-10-and-the-plateau.md) as pseudo-model 6 and is not a generalized quadrangle. Benson's counting (step 3) has no analogue: the numbers that are determined in a plane are the numbers of free configurations (at most 6 points), and no parity bound attaches to them.
* Constructing a symmetric design with λ > 1 from Π directly: the complement of Π has lines of size 2; Wallis's design (n²(n + 2), n² + n, n) has (v − λ)/(k − λ) not an integer, so its lines are never maximal. No construction of a design with the parameters of PG(3, n) from a single plane of order n is known to me.
* Sharply 2-transitive ⇒ extension to a sharply 3-transitive set on one more point: for Desarguesian planes AGL(1, q) extends to PGL(2, q), but nothing forces an extension for a general plane.

**Verdict.** N (hypothesis not forced). Chance that this mechanism decides an open order: below 0.3 %. It would become an entrance only with a theorem "every plane of order n ≡ 0 (mod 4) contains a family of (hyper)ovals closed under …", for which there is no evidence.

Sieves: PM1/PM5 — rejected (ovals are 0/1 objects); prime powers — consistent (the conclusion is PG(3, 2^k)); order 10 — does not act.

## 2. Real mutually unbiased bases

### 2.1 The implication

Let n ≡ 0 (mod 4), H a Hadamard matrix of order n, and 𝒜 an affine plane of order n. For a parallel class c, a line ℓ of c and a row h of H put v_{c,ℓ,h} = n^{-1/2} Σ_{P∈ℓ} H(h, π_ℓ(P)) e_P (π_ℓ a numbering of ℓ). These are n + 1 orthonormal bases of R^{n²}, and vectors of different bases have inner product ±1/n (two lines meet in one point): n + 1 real mutually unbiased bases (Wocjan–Beth). With one basis as reference the others are n mutually unbiased real Hadamard matrices of order n². `mub4.py` checks this for n = 4.

So a plane of order 12 gives 13 real MUBs in R^144 (12 unbiased Hadamard matrices of order 144); order 20 gives 21 in R^400; order 28 gives 29 in R^784.

### 2.2 The obstruction that exists

**Lemma (three vectors).** Let x, y, z ∈ {±1}^d. Then xy + yz + zx ≡ −d (mod 4), and the number of coordinates where all three agree is (d + xy + yz + zx)/4.

*Proof.* In each coordinate x_i y_i + y_i z_i + z_i x_i is 3 or −1. ∎

**Corollary.** If d = 4s² with s odd there are no three ±1 vectors with pairwise inner products ±2s, hence at most 2 mutually unbiased real Hadamard matrices (this is, as far as I remember, Holzmann–Kharaghani–Orrick 2010; the abstract could not be retrieved, the proof above is complete). For s even there is no condition.

This is an arithmetic obstruction that uses that three vectors are ±1 simultaneously. It is not rational (PM1 does not apply: it is a statement about ±1 vectors) and it is 2-adic.

### 2.3 Why it stops

* For n ≡ 0 (mod 4) we have d = n² = 4s² with s = n/2 even: the lemma is satisfied. The same n has no Hadamard matrix when n ≡ 2 (mod 4), so the corollary never meets a plane.
* Three ±1 vectors are determined up to coordinate permutation by their three inner products. So every three-point quantity of the associated association scheme (LeCompte–Martin–Owens; not re-read) is determined by d: triple intersection numbers give nothing beyond the lemma. `mub4.out`: all 16,384 triples agree with the formula.
* Four vectors: Σ_i x_i y_i z_i w_i is not determined. `mub4.out`: for the same pattern of signs of the six inner products the value is 0 or ±16. There is no four-vector congruence of the same kind.
* p-adic twin on the side p ∣ n: orders 4, 8, 16 give 5, 9, 17 real MUBs in R^16, R^64, R^256. Any identity that is a polynomial congruence in n with 2-power denominators and holds for these must distinguish 12 from 4 modulo 16 (§3.2); the three-vector lemma sees n modulo 4 only.
* Local sieve (PM3): N(12) ≥ 5 gives 7 real MUBs in R^144 that exist. An argument on few bases cannot reach 13.
* Known upper bounds: d/2 + 1 bases (73 for d = 144), i.e. 2s² unbiased Hadamard matrices of order 4s² (Kharaghani–Sasani–Suda, abstract). Nothing between.

**Verdict.** T + PM3. Chance: below 0.3 %. The statement "12 mutually unbiased real Hadamard matrices of order 144 do not exist" would imply the non-existence of a plane of order 12, but it is not easier: no tool is known for it.

Sieves: PM1/PM5 — rejected; prime powers — n = 4, 8, 16 satisfy everything; order 10 — no Hadamard matrix of order 10, does not act.

## 3. The cubic form on the doubly even code

### 3.1 The form

Let n ≡ 2 (mod 4), D the extended binary code (self-dual, doubly even, dimension (N + 1)/2), q(x) = wt(x)/4 mod 2.

* q(x + y) − q(x) − q(y) = |x ∩ y|/2 mod 2, and this is not bilinear: its defect is T(x, y, z) = |x ∩ y ∩ z| mod 2, a symmetric trilinear form with T(x, x, y) = 0.
* For extended lines: T(ℓ₁, ℓ₂, ℓ₃) = 1 + [ℓ₁, ℓ₂, ℓ₃ concurrent] (the 1 is the extension coordinate). So the polarisation of q is the ternary relation of the dual plane.
* For a set S of lines, with s_P the number of lines of S through P: q(Σ_S ℓ) = c(|S|) + Σ_P C(s_P, 3) mod 2, where c depends on |S| mod 4 and n mod 8 only. (n = 10: q(ℓ) = 1, q(ℓ + m) = 1.)
* Σ_{x∈D} (−1)^{q(x)} = W_D(1, e^{iπ/4}). With Gleason's generators, φ₈(1, ζ₈) = −12 and φ₂₄(1, ζ₈) = −1056, so for n = 10 the sum is a linear function of the two free coefficients (A₁₂, A₁₆).

So "number of concurrent triples in S, modulo 2, summed with signs over all sets of lines" is a known function of the weight enumerator. This is a 2-adic, global, non-linear use of the 0/1 property — the shape that the record asks for — but it is Gleason's theorem read modulo 8, i.e. information Lam's proof already uses. The derivative quadratic forms q(x + ·) − q(·) are the split weight enumerators at the word x, also already used.

Each pencil spans an (n + 1)-dimensional subspace on which T vanishes identically: N totally T-singular subspaces of dimension n + 1 in a space of dimension (N + 1)/2, any two sharing at least the common line. No extremal theory for singular subspaces of alternating trilinear forms over F₂ is known to me that would bound such a configuration.

### 3.2 Residues without a twin

A congruence that is a polynomial identity in n and holds for all planes holds for n = 2^k. Modulo 16 the even prime powers are 2, 4, 8, 0. So n ≡ 10 (mod 16) (10, 26, 42, 58) and n ≡ 12 (mod 16) (12, 28, 44) have no twin modulo 16; n = 18, 34, 50 ≡ 2 and n = 20, 36 ≡ 4 do (they need modulo 32 or 64). This is principle I of [lattices-and-invariants.md](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/blob/main/approaches-that-did-not-work/notes/lattices-and-invariants.md) made explicit for the open orders: **a 2-adic congruence could separate 12 and 28 (and would have separated 10 and 26) at the level modulo 16, and 20 only at the level modulo 32.**

A congruence modulo 16 of doubly-even type needs the pattern of four objects at once (weights modulo 16 ⇔ intersections of four words modulo 2). For four lines the pattern (general position, three concurrent, all concurrent) is not determined by A Aᵀ, and the words whose weight is a universal polynomial in n are sums over free configurations only. [glynn-counts-and-modular-planes.md](glynn-counts-and-modular-planes.md) §2 reached the same place from the Witt-vector side ("the step of the genus is automatic, the step of the positions is the problem").

**Verdict.** R (3.1) and F (3.2). Chance: below 0.3 %.

Sieves: PM1/PM5 — rejected (doubly even = column 0/1 property); prime powers — n = 2 satisfies Gleason; order 10 — this is part of Lam's proof, and it needed the search.

## 4. Permanents in characteristic 3

In characteristic 3, per A = (−1)^m Σ_J det A_J det A_{J^c} (principal minors; each permutation with c cycles is counted (−2)^c times). Kogan (FOCS 1996, abstract) : per A is computable in polynomial time over characteristic 3 when rank(A Aᵀ − I) ≤ 1. For a plane with n ≡ 2 (mod 3), (iA)(iA)ᵀ = I − J over F₉, so the hypothesis holds (orders 20, 26, 35, 38, 44).

`perm_small.out`: per of the incidence matrix of PG(2, q) is 24, 3852, 18 534 400, 4 598 378 639 550 for q = 2, 3, 4, 5; modulo 3: 0, 0, 1, 0; 2-adic valuations 3, 2, 12, 1.

Whatever formula Kogan's algorithm gives, for 3 ∤ n it holds for PG(2, q) with q ≡ n modulo a high power of 3 (PM2), and a congruence for the number of systems of distinct representatives contradicts nothing unless that number is evaluated a second time. For 3 ∣ n (orders 12, 15, 18, 24) Kogan's hypothesis fails (A Aᵀ ≡ J). **Verdict.** T/F. Chance: below 0.1 %.

## 5. Computations

One thread.

| program | output | content | time |
|---|---|---|---|
| `mub4.py` | `mub4.out` | §2: 5 real MUBs in R^16 from AG(2,4) and H(4); three-vector formula on all triples; four-vector statistic not constant | seconds |
| `perm_small.py 2 3 4` | `perm_small.out` | §4: permanents for q = 2, 3, 4 (Ryser, exact) | 20 s |
| `perm5.c` | `perm_small.out` | §4: q = 5, exact in 128-bit integers | 73 s |

## 6. Small facts used in the table in the README (rows F1–F38)

* Krein parameters of the net graph L_k(n) (eigenvalues k(n − 1), n − k, −k): the two Krein inequalities are (n − k + 1)(n − 2k)(1 − k) ≤ (n(k + 1) − 2k)(k − 1)² and k(k − 1)(n + 2 − 2k) ≤ k(n − 2)(n − k + 1)², both strict for 2 ≤ k ≤ n, n ≥ 3 (first: after dividing by k − 1 the left side is at most (n + 2)²/8 and the right side at least n(k − 1); second: similar). No Krein parameter vanishes, so the method of triple intersection numbers has no equation to start from. The amorphic scheme with n + 1 classes is formally self-dual with all q^k_{ij} = p^k_{ij} = 1 for distinct i, j, k.
* The configuration obtained by fixing one point P (fibres {P}, lines on P, other points, other lines; relation "collinear with P" on the other points) is coherent for every plane, so the Terwilliger algebra with respect to a point has the same structure constants for all planes of order n. The same holds for two fixed points. With four fixed points in general position the closure generates the plane.
* A plane of order n is a tight 2-design in the Hamming scheme H(n + 1, n) (Rao's bound n² = 1 + (n + 1)(n − 1) with equality; all distances equal n). The Lloyd-type polynomial has degree 1 and root n: no condition.
* The algebra of functions on the lines with pointwise product, transported to the points by A: e_P ∗ e_P = e_P, e_P ∗ e_Q = (1/n)(Σ_{R∈PQ} e_R − u), u = (n + 1)^{-1} Σ_R e_R the unit. Associativity on a triangle is "every point lies on a line through R meeting PQ". So "odeco tensor" and "commutative associative algebra with a basis of idempotents" are restatements of the axioms.
* Latin squares in a plane of order 12 have no quotient Z₄ or Z₁₂ and may have quotients Z₂, Z₃, Z₆ (sum of Δ over a transversal; the homomorphic image must satisfy (n/|G|)·σ_G = 0). This is linear information modulo 4.
* Orlik–Solomon algebra of the matroid of Π over F_p, p ∣ n: a ∧ b = 0 ⇔ (Σ_ℓ a) b|_ℓ = (Σ_ℓ b) a|_ℓ for every line ℓ. Hence the hull C^⊥ is a subspace on which the wedge vanishes identically; the other resonant pairs come from embedded dual nets, which are not forced.

## 7. Confidence

§1: the description of Bagchi's proof 90 % (read through a rendering, not the PDF); the statement that a bare plane gives no starting object 95 %. §2: lemma and corollary 99 %; computations as stated; the attribution to Holzmann–Kharaghani–Orrick 80 %. §3.1 formulas 93 % (hand, not re-checked by program). §3.2: 97 %. §4: values computed; Kogan's statement from the abstract only. §6: 90 % each (hand).

## 8. Assessment

No entrance survives. Of the 38 candidates, about a third need a hypothesis that a bare plane does not provide or have no second evaluation, about a quarter are restatements or empty conditions, and the rest fall to the twin, to polynomiality in n, to scale, or overlap the record (README, rows F1–F38). The observation of §1.1 is the one thing worth keeping: the only mechanism in the literature that turns incidence axioms into "prime power" is the construction of a projective space of dimension ≥ 3, and it has never been started from a single plane.
