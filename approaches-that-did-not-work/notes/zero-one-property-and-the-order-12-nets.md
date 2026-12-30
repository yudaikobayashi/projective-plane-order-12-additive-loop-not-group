# The 0/1 property, and the known 7-nets of order 12 as a test case

> One of the approaches that did not work; see the [README](../README.md) of this folder. The pseudo-models PM1–PM10 it refers to are defined [there](../README.md#pseudo-models). Programs referred to below are in [`../code/zero-one/`](../code/zero-one/). This note is reproduced from the working record with file paths adapted; its content is unchanged unless marked *[edited]*.
> *[edited]* **Theorem T below is contained in the theorem of this repository** ([README](../../README.md), published 2026-12-29): no affine plane of order 12 contains the Cayley 3-net of a group of order 12, and the 4-nets of Theorem T contain such a 3-net. That theorem has two independent implementations; the computation recorded here is one computation with sampled lists and is kept only as a record. The question left open at the end of §2 (the Cayley 3-net of Z_2 × Z_6 alone) is settled by the same theorem.
> *[edited]* "The previous note" is [nets-tools-applied-to-planes.md](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/blob/main/approaches-that-did-not-work/notes/nets-tools-applied-to-planes.md).

**Status.** Not peer reviewed, not formalised, not independently re-checked (one instance was computed by two different programs, see §5). Programs and derivations by AI (Claude, Anthropic). **No non-existence result for a plane is obtained.** Novelty of §2 not established (§6).

Notation as in [nets-tools-applied-to-planes.md](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/blob/main/approaches-that-did-not-work/notes/nets-tools-applied-to-planes.md) (d(K) = dim N_K over F_p, δ(K) = d(K) − C(|K|, 2), G\*, the pseudo-plane M′) and the README (PM1–PM5).

## 0. Summary

| | statement | kind |
|---|---|---|
| Thm T (§2), *superseded, see above* | Let G be a group of order 12 and 𝒩 a 4-net of order 12 given by a 3-row difference matrix over G together with the centre class (equivalently: G acts on 𝒩 as central translations, regularly on each line of one class). Then 𝒩 lies in no affine plane of order 12. More precisely a net containing 𝒩 has at most 9 classes for G = Z_2 × Z_6, at most 8 for D_6, and 𝒩 is maximal for A_4. (Z_12 and Dic_3 have no such net.) | computed, complete lists of orthomorphisms |
| Prop. M (§3) | McKay's 5 MOLS of order 12 (SageMath `MOLS_12_5`) form a difference-matrix 7-net over Z_2 × Z_6. 3-rank 73, 2-rank 62. It has no transversal; each 6-subnet has exactly 12 transversals (the lines of the omitted class); every subnet with at least 4 classes lies in no affine plane (4-subnets: at most 3 to 5 further classes). | computed |
| Prop. R (§4) | The rank conditions (duality) do not exclude the 7-net: its 3-rank 73 is the generic value. What they say for a 7-net K of order 12 with 3-rank 73 inside a plane: the 6 complementary classes carry only constant relations, every further class raises the 3-rank by exactly 1, i.e. the 12 lines of a further class are congruent modulo the span of the lines of K. | hand, 95 % |
| §1 | Target 1 (an identity that uses the 0/1 property): nothing that forces G\* or the hypothesis of Theorem C. Six candidates and where they stop. | negative |

## 1. Target 1: identities that use the 0/1 property

What the property is. For a rational matrix with the two Gram identities and class row sums 1, "0/1" is the same as integrality at all primes (Prop. 1(d) of the previous note). M′ is integral at p and fails at other primes. Modulo p the only trace of 0/1 is that the lines of a class are orthogonal idempotents (C_i is a subalgebra).

| # | candidate | M′ | real nets | forces G\* / Theorem C? | stopped by |
|---|---|---|---|---|---|
| Z1 | Frobenius x ↦ x^p entrywise | holds (every vector of F_p^P is fixed) | holds | no | vacuous |
| Z2 | Teichmüller lifts: for a relation f, F_i = f_i∘L_i, Ψ = (Σ τ(F_i))/p. Then Ψ ≡ −W_p(F_1, …, F_k) (mod p), W_p = ((Σx)^p − Σx^p)/p; the sums of Ψ on the lines of class i ∈ K are f_i + const, and Ψ has the same sum on every transversal. | not defined (no idempotents) | holds (`witt_carry.py`) | no: it is the map N_K → C_{K^c}^⊥/C_I^⊥ of the duality written as a polynomial of degree p; on transversals it is a tautology (Σ_{P∈t} τ(F_i(P)) = Σ_x τ(f_i(x))) | = Prop. 3 of the previous note |
| Z3 | lifting to Z/p² | passes | passes | no: for p ∥ n the invariant factors at p are 1 and p only | PM1 |
| Z4 | products of three or more class indicators (triple intersections, Latin square of a 3-subnet, cycle structure, parity) | fails (not 0/1) | every Latin square occurs as a 3-net; nets with 6 classes and only constant relations exist (rows of McKay's net, d = 5) | no: a polynomial identity of degree r in line indicators sees r classes at a time, and is satisfied by real nets with up to 6 classes of order 12 without non-constant relations. Parity: closed entrance ([lattices-and-invariants.md](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/blob/main/approaches-that-did-not-work/notes/lattices-and-invariants.md)) | PM3 |
| Z5 | shortest vectors of the line lattice | fails | — | equivalent to the problem | closed entrance ([lattices-and-invariants.md](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/blob/main/approaches-that-did-not-work/notes/lattices-and-invariants.md)), PM5 |
| Z6 | Moorhouse's bound d ≤ 3 for 3-nets (uses idempotents) | not tested | holds | upper side only | — |

Remarks. (a) "3-rank ≤ 72 for 7 classes" is not a property of 7-nets of order 12: McKay's 7-net has 3-rank 73. (It does contain 6 classes with a non-constant relation, because of the centre; a 7-net of order 12 in which no 6 classes carry a non-constant relation is not known.) So G\* for order 12 cannot come from 7 classes alone; the argument has to use the other 6. (b) Z2 is the one new formula here; the Ψ of a relation is in general outside the span of the lines of K (10 of 11 basis relations for the 7-net), but the condition it puts on transversals is automatic.

Assessment of target 1: below 1 %. Reason: modulo p the 0/1 property is the combinatorics itself, and genuine nets without non-constant relations exist up to n/2 classes.

## 2. Theorem T

Setting. G of order 12, rows s_0 = e, s_1 = id, s_2 = θ (every 3-row difference matrix is equivalent to this form), points (x, y) ∈ G × G, class ∞: x = const, class of row i: y s_i(x)^{-1} = const. The transversals of this 4-net are the graphs y = hφ(x), h ∈ G, φ a normalised orthomorphism orthogonal to θ. Two of them, hφ and h′φ′, meet at x iff φ(x)φ′(x)^{-1} = h^{-1}h′.

In an affine plane containing the net, 9 lines of the missing classes pass through each point (x_0, y_0) and meet pairwise only there. So for every x_0 the graph Γ_{x_0} on Φ(θ) = {φ orthogonal to θ} (φ ~ φ′ iff x ↦ φ(x)φ′(x)^{-1} takes its value at x_0 only once) has a clique of size 9, and |Φ(θ)| ≥ 9. With c further classes instead of 9: a clique of size c.

Computation (`dmcount.py`, `dmpoint.py`, `dmpoint_nonab.py`):

| G | orthomorphisms | \|Φ(θ)\| | largest clique in Γ_{x_0} over all θ, x_0 |
|---|---|---|---|
| Z_2 × Z_6 | 16512 | 0, 2–9, 12, 16, 32, 48; ≥ 9 for 1344 of them | 5 (needed 9) |
| D_6 | 6336 | 0, 2, 4 | — (at most 48 transversals, needed 108) |
| A_4 | 3840 | 0 | — (no transversal) |

Also: 5-nets (∞ + 4 rows): at most 8 common neighbours, needed 8, and then the largest clique is 2; 6-nets: at most 1; 7-nets: 0 (no 7-row difference matrix; this last fact is, as far as we remember, Baumert–Hall 1973, not read). ∎

The lists of orthomorphisms are those of `orth12.pkl` (made by `../code/multiclass/orth12.py`) and `orth_{A4,D6}.pkl` (made by `orthcount.py`; not included); here only a sample of the orthogonality graph was re-verified. The counts 16512, 6336, 3840 agree with the values we remember from the literature (not re-read).

In terms of Latin squares: the Cayley table of a group of order 12 together with an orthogonal mate obtained from it by permuting columns is not contained in a complete set of 11 MOLS.

What Theorem T does not say: nothing about a 3-net that is the Cayley table of G with further classes that are not G-invariant. For Z_2 × Z_6 that would need 10 orthomorphisms agreeing pairwise only at 0 at every point; a count suggests that this local condition can be met (about 10^10 expected configurations at one point), so the test of this note does not decide it. *[edited]* It was decided later: see the [README](../../README.md) of this repository.

## 3. McKay's 7-net (Proposition M)

`mckay12.py`: classes 0 = rows (the centre), 1 = columns, 2–6 = the squares. The row permutations of the five squares are 12 permutations forming a regular abelian group with element orders 1, 2³, 3², 6⁶, i.e. Z_2 × Z_6.

| size of subnet | dim N over F_3 (rank) | over F_2 (rank) |
|---|---|---|
| 3 | 2 or 3 (34, 33); 3 exactly for the 15 triples containing class 0 | 2 or 4 |
| 4 | 3 or 5 | 3, 5, 7 |
| 5 | 4 or 7 | 4, 6, 10, 12 |
| 6 | 5 (without class 0) or 9 (rank 67 or 63) | 13 or 17 (rank 59 or 55) |
| 7 | 11 (rank 73) | 22 (rank 62) |

No violation of a stage inequality for p = 3. (p = 2 is outside the theory: 4 | 12.)

Transversals (`mckay12.py`, `mckay_sub.py`): 7-net: 0. Each 6-subnet: 12, the lines of the omitted class. 5-subnets without class 0: 30, at most 2 through a point meeting pairwise only there (needed 8). 4-subnets without class 0: 74 to 456, at most 3 or 4 (needed 9). 4-subnets with class 0: 48 to 576, at most 3 to 5 (needed 9); this agrees with `dmpoint.py`.

So no subnet with at least 4 classes of this net lies in an affine plane of order 12. The 3-subnets are not decided.

## 4. What the ranks say (Proposition R)

Let K be 7 classes of an affine plane of order 12 with 3-rank 73, M the other 6 classes. Then d(K) = 11, δ(K) = −10 = δ(M), so d(M) = 5: only constant relations on M and on all its subsets. For j ∈ M: d(K ∪ j) = δ(M ∖ j) + 28 = 4 − 10 + 28 = 22, rank 74. In general rank(K ∪ J) = 73 + |J| for J ⊂ M, |J| ≤ 5. Hence for two lines t, t′ of the same class j ∈ M: 1_t − 1_{t′} ∈ C_K. This is the condition an 8th class would have to meet; it is a condition on pairs of disjoint transversals of K. For McKay's net it is empty, because there are no transversals.

G\* for this net: the 7 classes have rank 73 > 72, but six of its 6-subnets have a non-constant relation, so a plane containing it would satisfy G\* through the complements of those. The hypothesis of Theorem C fails for it (20 non-special triples), which is no contradiction (Theorem C's hypothesis is not known to hold).

## 5. Computations

One thread; each program under 2 minutes.

| program | output | content |
|---|---|---|
| `mckay12.py` | `mckay12.out` | ranks over F_3, F_2 of all 127 subnets, special triples, transversals of the 7-net and the 6-subnets |
| `mckay_sub.py` | `mckay_sub.out` | subnets without class 0 (sizes 6, 5, 4): transversals and the point test, by a general program |
| `mckay_sub.py with0` | `mckay_sub_with0.out` | 4-subnets with class 0, same general program: agrees with `dmpoint.py` (cross-check on one instance) |
| `dmcount.py` | `dmcount.out` | numbers of common neighbours, Z_2 × Z_6 |
| `dmpoint.py` | `dmpoint.out` | the point test, Z_2 × Z_6 |
| `dmpoint_nonab.py` | `dmpoint_nonab.out` | A_4, D_6 |
| `witt_carry.py` | `witt_carry.out` | Z2 of §1 on three subnets |

## 6. Literature

Not read this time: Johnson–Dulmage–Mendelsohn 1961 (the 5 MOLS; the squares used here are McKay's from the SageMath database, same group), Baumert–Hall, *Nonexistence of certain planes of order 10 and 12*, JCT A 14 (1973) 273–280, and Janko–van Trung 1982 (a generalisation). Those concern collineation groups of the plane; Theorem T concerns a group acting on a 4-subnet only, with arbitrary further classes. Whether Theorem T is in the literature was not determined (two web searches, nothing found; van Greevenbroek–Jedwab's survey arXiv:1806.04279 has nothing on order 12). arXiv:2601.22205 bounds nets with a point-transitive group fixing every class (≤ 4 classes for order 12); the group here is not point-transitive.

## 7. Confidence

Theorem T: 90 % (complete lists taken from earlier work; point test verified by a second program on McKay's net only). Proposition M: 97 %. Proposition R: 95 %. Z2: 97 %.

## 8. Assessment

Non-existence of a plane of order 12 or 20 from this entrance: below 1 %. Theorem T removes 4-nets with a regular central group, which a plane is not known to contain anyway. The known 7-nets of order 12 are all of this kind, so they give no test of G\* for group-free nets.
