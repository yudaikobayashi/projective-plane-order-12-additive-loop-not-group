# Approaches that did not work: order 12, order 10 as a test case, and general counting arguments

What was tried in December 2026 towards the non-existence of a projective plane of order 12 without assuming a collineation or a group, and why it stopped. This includes the study of the order-10 proof as a test case, counts of small configurations, and the known prime-power theorems for even order. The theorem of this repository is not part of this list.

**Not peer reviewed, not formalised. Derivations and programs were made by AI (Claude, Anthropic). Most items were examined once.** Nothing in this folder proves or disproves the existence of a plane, and nothing outside this folder depends on it.

Labels in the notes: [lit] read in a primary source; [rec] taken from earlier working records; [comp] computed; [hand] hand argument, not independently re-checked unless stated; [est] estimate; [mem] from memory, not checked.

## Pseudo-models

We call *pseudo-model* an object that is not a projective plane of order n but shares a large part of the structure of one. An argument that a pseudo-model satisfies cannot prove non-existence. Before working on an idea, check that it uses a property that each of them lacks. The numbering is that of the working records; those not needed here are left out.

| | pseudo-model | definition | what it passes | how to kill it |
|---|---|---|---|---|
| PM1 | rational / p-local equivalent | a rational matrix A with A Aᵀ = AᵀA = nI + J (exists whenever Bruck–Ryser holds); more strongly, p-adic integral solutions for every p (the genus of the lattice) | everything functorial in A over Q or Z_p: Hasse invariants, Hermitian forms, Smith forms locally, characteristic polynomials, ranks of linear functors, local lattice invariants | use integrality *globally* (classes, positions of entries), not only locally |
| PM2 | p-adic twin | for p ∤ n: PG(2, q) with q a prime, q ≡ n (mod p^k) (Dirichlet), for any k | every identity "f(n) ≡ 0 (mod p^j)" or "f(n) ∈ Z_(p)" that is derived for all planes from the axioms by counting (any denominator); with a collineation, the twin can be chosen with the same fixed structure (order 18: p = 7, 19) | use the arithmetic of the prime divisors of n, an inequality, or a congruence to a modulus at which n has no prime-power neighbour (modulo 16: n ≡ 6, 10, 12, 14; modulo 9: n ≡ 6) |
| PM2′ | twin on the side p ∣ n | PG(2, p^a) for p^a ∥ n | the local structure of the p-adic code of the plane | couple information at two different primes |
| PM3 | local random model | the first-moment ("expected number") model of a plane: conditions on configurations of small radius | every condition of radius r as long as the expected number of solutions is ≫ 1. Calibrations: Glynn-type counting acts only at about n + 1 to n + 2 points; the order-10 searches die where the expected count drops below 1; for order 18 with a collineation of order 19 the border is at 4 rows | global quantities, or a computation that goes past the border (which is what the order-10 search did) |
| PM4 | the case m = 1 | for n = pm with p ∥ n: the same argument applied with m = 1, i.e. to a plane of prime order p, where planes exist | every argument that does not use m > 1. Such an argument would prove something false, or prove that all planes of prime order are Desarguesian. Neighbouring sizes play the same role (n = 2 for order 10: Fano plane, [8, 4, 4] code; m = 3 for GH(4m; EA(4)), see PM9) | use m > 1 essentially, or be empty for prime orders |
| PM5 | Type II integral solutions | integral A with A Aᵀ = nI + J that are not incidence matrices after sign changes (Ryser; Hall–Ryser for n = 10; Johnsen 1966). Exist for n = 2, 4, 8, 10, 12, 18, 20, 26, 50; for n = 12, 20 a simple construction from a Hadamard matrix of order n | the row lattice, integrality, positivity of rows, everything that uses A only through A Aᵀ | the 0/1 property of columns: the extended column code doubly even, the 2-adic quadratic form q_w (normality) |
| PM6 | abstract hyperoval | Thompson's abstract hyperovals (equivalently partial geometries pg(s, 2s − 2, s − 1) for order 2s, De Clerck). Order 8 has two, with stabilisers PΓL(2, 8) and M₉:C₃; the second (Mathon; its involutions generate A₉) is not a hyperoval of a plane | the local quadrangle statistics and the counts of the hyperoval search tree: 7/8 of the "plateau" nodes of order 8 are this object | construct the passants / the rest of the plane |
| PM8 | plane modulo m | a 0/1 matrix with A Aᵀ ≡ AᵀA ≡ nI + J (mod m): complement of the Paley (43, 22, 11) design for n = 6, m = 5; complement of a Hadamard design for n ≡ 2 (mod 4), m ∣ n − 1; the all-ones matrix for m ∣ n | 0/1 positions together with any single congruence | several moduli at once, i.e. exact values — which is the original problem |
| PM9 | GH(12; EA(4)) | the generalized Hadamard matrix of order 12 over Z₂², which exists | every invariant of GH(4m; EA(4)) derived for all odd m (relevant because a (C, ℓ)-transitive plane of order 20 gives a GH(20; EA(4))) | use m = 5 |

## Methods

100 rows. Columns: *why it stopped*; *stopped by*: a pseudo-model (previous section) or the kind of fact ("automatic" = holds in every plane-like object for a formal reason; "restatement" = equivalent to the original problem; "size" = beyond computation; "wrong direction" = gives upper bounds where lower bounds are needed); *odds*: the subjective estimate recorded at the time that the direction leads to non-existence ("—" = none recorded). "This row only" means that no note describes the idea further. The identifiers are those of the working records.

### Codes, the scale of the search, symmetry

| id | method | aim | why it stopped | stopped by | odds | note |
|---|---|---|---|---|---|---|
| T1 | Lam-type search from hyperovals and even-type sets of size 14, 18, 22, 26 (order 12) | non-existence of order 12 | 526,915,620 starts and a tree about 10^10 times wider than for order 10 | size | < 0.01 % | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T2 | Exact LP for the weight distribution | remove the sizes 22 and 26 | 22 alone and 26 alone remain feasible | no contradiction | < 1 % | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T3 | Sieve the one-factorisations of K₁₂ | fewer starts | none removed by cheap conditions | PM3 | — | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T4 | Hyperoval pairs as start | use forced numbers | no hyperoval is forced | not forced | — | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T5 | Fix the 2-rank r between 35 and 78 | stronger weight equations | even r = 78 does not strengthen the forcing (LP by cosets) | nothing new | < 1 % | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T6 | Z/4 code and Gleason-type theorem (length 160) | fewer unknowns | 239 unknowns; the projection to the binary data has the same dimension 20 | nothing new | 5 % for the untested inequalities | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T7 | Ternary code as a filter for the starts | fewer starts | the conditions are empty on the starts and act first at block 7 | size | < 0.01 % | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T8 | Other theory on the starts: structure 12 = 3·4, designs 2-(66,6,1), srg(143,70,33,35), forced 4-cycles, 6-arcs as start | fewer or cheaper starts | all conditions are automatic, or parity is lost | PM1, size | < 0.01 % | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T9 | Point types of minimal 22- and 26-sets | fewer types | 11 → 6 types; the skeletons stay at about 10¹⁵ and 10⁴⁰ | size | < 0.01 % | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T10 | Split weight enumerator relative to a forced word z | remove a case without search | not run | not tried | 3–5 % per case | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T11 | Collineations of order 2 and 3 (order 12) towards Aut Π = 1 | known-best improvement | no bridge from Aut Π = 1 to non-existence; Havelka settled one case by SAT | detour | 0 for existence | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T12 | Invariant even-type sets under an order-3 collineation | smaller search | intermediate goal only, not carried out | not tried | 3–5 % (intermediate) | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| T13 | Six MOLS of order 12 with symmetry | existence side | an automorphism of order 11 gives at most 4 rows; later results: [six-mols-order-12-symmetry](https://github.com/yudaikobayashi/six-mols-order-12-symmetry), [six-mols-order-12-klein-four-group](https://github.com/yudaikobayashi/six-mols-order-12-klein-four-group) | size | 1–2 % (construction) | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |

### The 0/1 property

| id | method | aim | why it stopped | stopped by | odds | note |
|---|---|---|---|---|---|---|
| Z1 | Frobenius applied entrywise | a condition from the 0/1 property | holds for every vector over F_p | empty | < 1 % | [zero-one-property-and-the-order-12-nets](notes/zero-one-property-and-the-order-12-nets.md) |
| Z2 | Teichmüller lifts and Witt carries of a relation | the same | a polynomial form of the duality; automatic on transversals | restatement | < 1 % | [zero-one-property-and-the-order-12-nets](notes/zero-one-property-and-the-order-12-nets.md) |
| Z3 | Lifting relations to Z/p² | the same | for p exactly dividing n the invariant factors at p are 1 and p only | PM1 | < 1 % | [zero-one-property-and-the-order-12-nets](notes/zero-one-property-and-the-order-12-nets.md) |
| Z4 | Products of three or more class indicators | the same | sees r classes at a time; real nets with 6 classes of order 12 satisfy everything | PM3 | < 1 % | [zero-one-property-and-the-order-12-nets](notes/zero-one-property-and-the-order-12-nets.md) |
| Z5 | Shortest vectors of the line lattice | the same | equivalent to the problem | PM5 | < 1 % | [zero-one-property-and-the-order-12-nets](notes/zero-one-property-and-the-order-12-nets.md), [lattices-and-invariants](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/blob/main/approaches-that-did-not-work/notes/lattices-and-invariants.md) |
| Z6 | Moorhouse's bound for 3-nets (uses idempotents) | the same | upper side only | wrong direction | < 1 % | [zero-one-property-and-the-order-12-nets](notes/zero-one-property-and-the-order-12-nets.md) |

### Order 10 as a test case

| id | method | aim | why it stopped | stopped by | odds | note |
|---|---|---|---|---|---|---|
| O1 | Hand proof for the weight-15 case of order 10 | understand why the search fails | the smallest contradictory cores involve 5 of 15 secants, 30 points, all passants; the border is at expected number 1 | PM3 | 2 % (as a proof) | [order-10-and-the-plateau](notes/order-10-and-the-plateau.md) |
| O2 | Bound the excess R(Γ) = log(actual) − log(expected) | an invariant form of non-existence | no principle bounds R from above | PM3 | < 0.5 % | [order-10-and-the-plateau](notes/order-10-and-the-plateau.md) |
| O3 | Large excess forces algebraic closure ("plateau inverse problem") | separate real planes from random behaviour | false as stated: Mathon's abstract hyperoval of order 8 has the excess and is no plane | PM6 | < 0.5 % | [order-10-and-the-plateau](notes/order-10-and-the-plateau.md) |
| O4 | Lower bound for the Desargues closure rate in every finite plane | excess in real planes | Ostrom's pigeonhole gives less (2) than a random model (4.67, n = 9); the conjectural bound alone excludes nothing | too weak | < 0.5 % | [order-10-and-the-plateau](notes/order-10-and-the-plateau.md) |
| O5 | Abstract hyperovals of order 12, 18 by representation theory | exclude hyperovals | a plane need not contain a hyperoval | detour | < 1 % | [order-10-and-the-plateau](notes/order-10-and-the-plateau.md) |

### Counts of small configurations, planes modulo m, and other candidates

| id | method | aim | why it stopped | stopped by | odds | note |
|---|---|---|---|---|---|---|
| E1 | Integrality of the numbers of small configurations modulo p^{a+1}, p dividing n | separate n from prime powers | no violation for the 487 linear spaces on ≤ 9 points that are not superfigurations (499 in all) and n = 2..199 | automatic | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E2 | Glynn's linear program with all linear spaces (non-negativity of all counts) | find n without a plane | kills n = 6 with 7 points; nothing for n = 10, 12 up to 10 points; needs about n + 1 points | PM3, size | < 0.5 % | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E3 | The same for families closed upwards (configurations on c lines) | partial nets (MOLS) | needs about c·n points | PM3, size | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E4 | 0/1 matrices with the plane equations modulo 2^t | obstruction at each level t | genus step automatic, position step is the original problem | PM8 | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E5 | Higher Arf-type invariant wt/4 mod 2 | a quadratic refinement | is cubic, not quadratic: triple intersections are not determined by A Aᵀ | not defined | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E6 | 0/1 matrices with the plane equations modulo one m prime to n | orthogonal group over F_p | complements of Hadamard designs satisfy them | PM8 | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E7 | χ_{AP} is an n-Weil polynomial for each bijection P from points to lines (Deligne modules, Newton polygons) | Honda–Tate type multiplicity conditions | rational normal solutions have the same structure | PM1 | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E8 | Distribution of tr((AP)^k) over all bijections P | compare with random matrices | contractions with fewer than 21 edges are polynomials in n | polynomial in n | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E9 | Interlacing families for a Ramanujan bipartite graph with λ₂ ≤ √n | existence | mean square of the roots of the expected polynomial is n + 1 > n | wrong direction | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E10 | Topological obstructions that vanish exactly for non-prime-powers (Tverberg type) | analogy | vanishing of an obstruction gives no discrete object | wrong direction | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E11 | Alon–Tarsi and Glynn type signed counts modulo p | an existence criterion | no determinant-type polynomial counts planes | restatement | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E12 | Chevalley–Warning, Ax–Katz | p-adic valuation of a count | does not distinguish 0 | wrong type | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E13 | The flag module of the Hecke ring H_Z(A₂, n), where prime divisors of n + 1 enter | integral representation theory | twins q ≡ n modulo powers of n + 1; a lattice always exists by local–global | PM2 | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E14 | p-rank and Smith form of the oppositeness matrix of flags | not a functor of A (Schur products) | gives longer self-orthogonal codes with more free parameters | size | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E15 | Quantum stabiliser code [[421,1,21]]₅ and shadow inequalities (n = 20) | recent tools for AME states | the shadow is trivial for odd primes; for p = 2 the code is not self-dual | size | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E16 | Completely positive factorisation with integral entries | use non-negativity through a cone | exactly N columns is the original problem; no dual certificate for the integral version | restatement | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E17 | W = n A₀⁻¹ A relative to a Type II solution A₀ | use PM5 as a base point | W Wᵀ = n²I restates the design property | restatement | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E18 | Neighbour moves of lattices from a Type II solution to a normal one | existence | planes are isolated for these moves | restatement | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E19 | Implied symmetric designs (Wallis: (n²(n+2), n²+n, n)) | known non-existence | always passes Bruck–Ryser–Chowla (k − λ = n²) | PM1 | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E20 | Ostrom's pigeonhole configuration as a starting point | a configuration forced without symmetry | a 10-point seed does not reduce the search | size | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E21 | Pigeonhole on the free closure of a quadrangle | the same | the type of the forced configuration is not unique | size | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E22 | Slice rank, polynomial method for MDS codes [n+1, 2, n] | upper bound | no algebraic structure on the alphabet | hypothesis not forced | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E23 | Hypercontractivity on S_n, stability for sharply 2-transitive sets | beyond Delsarte | asymptotic; density n(n−1)/n! is out of range | polynomial in n | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E24 | Local limit theorems, circle method (Kuperberg–Lovett–Peled) | expected number with a lattice index | averages; λ = 1 is out of range | PM3 | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E25 | Tactical decompositions without a group | orbit-matrix method in general | the quotient matrices are constant | empty | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E26 | Critical group of the Levi graph | group structure instead of the number of trees | reduces to nI − J; trivial for p not dividing n | PM1, PM2 | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E27 | Hodge–Riemann relations in the Chow ring | inequalities | hold for all matroids | polynomial in n | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| E28 | Ehrhart quasi-polynomial of λ-fold planes at λ = 1 | value at 1 | the degree is the dimension; nothing determines the value | restatement | — | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |

### Prime-power theorems for even order, and other candidates

| id | method | aim | why it stopped | stopped by | odds | note |
|---|---|---|---|---|---|---|
| F1 | Dembowski: inversive planes of even order | prime power from axioms | needs an interlocked family of ovals; no oval is forced in one plane | hypothesis not forced | < 0.3 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F2 | Heise: Minkowski planes of even order | the same | no extension from sharply 2- to 3-transitive sets is forced | hypothesis not forced | < 0.3 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F3 | Dembowski–Wagner applied directly: a symmetric design with λ > 1 from one plane | construct PG(3, n) | no construction known to us | hypothesis not forced | < 0.3 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F4 | Extremal counting of Benson type | equality in a parity bound forces structure | determined counts exist only for free configurations (≤ 6 points), without a parity bound | polynomial in n, PM3 | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F5 | Gleason 1956 (all quadrangles Fano) with the parity of Fano quadrangles | Desargues | no parity theorem; Fano share 0.636 in a Hall plane of order 16 | free | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F6 | Fano subplanes in even order through the binary code | forced subplane | the sum of the seven lines is an ordinary word | PM3 | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F7 | Real MUBs: n ≡ 0 (mod 4) and a Hadamard matrix give n + 1 bases in R^{n²} | bound the number of bases | the mod-4 argument is empty for n ≡ 0 (mod 4); four vectors are free; seven bases exist in R¹⁴⁴ | PM2, PM3 | < 0.3 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F8 | Triple intersection numbers of the scheme of real MUBs | the same | determined by the three inner products | PM2 | < 0.3 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F9 | Regular simplex inscribed in the complementarity polytope | geometry | the polytope exists for all n; "inscribed" is the 0/1 problem | restatement | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F10 | Cubic form q = wt/4 mod 2 for n ≡ 2 (mod 4); its polarisation is "three lines are not concurrent" | a non-linear use of the 0/1 property | the only independent evaluation is Gleason's theorem, already used for order 10 | restatement | < 0.3 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F11 | Residues modulo 16 without a 2-adic twin (n ≡ 10, 12 mod 16) with intersections of four lines | a congruence separating 12 from 4 | the pattern of four lines is not determined | free | < 0.3 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F12 | Extremal theory for the N totally singular pencils of the trilinear form | bound such configurations | no extremal theory for singular subspaces of alternating trilinear forms known to us | free | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F13 | Schur product transported to the points: a commutative algebra with idempotents | algebraic classification | restates the axioms | restatement | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F14 | Orthogonally decomposable tensor of collinear triples | quadratic equations | associativity is the axioms | restatement | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F15 | Permanent in characteristic 3 (Kogan: polynomial time for n ≡ 2 mod 3) | a computable invariant | 3 ∤ n: twin; 3 divides n: no second evaluation | PM2, free | < 0.1 % | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F16 | 2-adic valuation of the permanent (3, 2, 12 for q = 2, 3, 4) | congruence for systems of representatives | no other way to compute their number | free | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F17 | Parity of the number of transversals for n + 1 classes | parity contradiction | the number of transversals that are not lines is unknown | free | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F18 | Δ-lemma (labels in an abelian group) for several classes | generalised Mann condition | the linear relations over F₂ and Z/m | known | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F19 | Hall–Paige for loops: no quotient Z₄, Z₁₂ in order 12 | restrict 3-subnets | linear information modulo 4 | known | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F20 | Krein parameters of the net graph L_k(n) and triple intersection numbers | equations from vanishing Krein parameters | none vanishes | empty | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F21 | Amorphic scheme with n + 1 classes | the same | formally self-dual with all q = 1 | empty | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F22 | Terwilliger algebra at one or two points | multiplicities | the same structure constants for all planes of order n | polynomial in n | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F23 | A plane as a tight 2-design in H(n+1, n), Lloyd-type theorem | integrality of roots | the polynomial has degree 1 and root n | empty | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F24 | EKR for 2-intersecting families of permutations, clique–coclique equality | extremal structure | a restatement of the Delsarte design property | known | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F25 | C₄-free bipartite extremal graphs, number of 8-cycles | stability | polynomial in n; equality is detected locally | PM3 | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F26 | Top-heavy inequality (Huh–Wang) with equality W₁ = W₂ | equality case | equality holds for every plane | polynomial in n | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F27 | Mann's inequality for subsquares (n transversals ⇒ m ≤ n/2) | contradiction | subsquares are not forced; m = 6 is allowed in order 12 | hypothesis not forced | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F28 | Bruck equality n = m² + m (12, 20) and its subplanes | a design S(2, m+1, ·) with the parameters of PG(3, m) | subplanes are not forced | hypothesis not forced | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F29 | Resonance varieties of the Orlik–Solomon algebra over F_p | non-linear use of the hull | the hull is isotropic for the wedge (linear); other components need embedded nets | PM1, hypothesis not forced | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F30 | Davenport constant (Olson) to count 0/1 words of p-adic codes | forced words | guarantees only two words for p = 3 | empty | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F31 | Null designs, Wilson's diagonal form of W_{2,k} | integral solutions | integral solutions always exist | PM1, PM5 | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F32 | Sheaf-theoretic contextuality (Čech, coefficients Z_m) | cohomological obstruction | a linear relaxation modulo one integer | PM8 | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F33 | Degree lower bounds for the Nullstellensatz and polynomial calculus | difference between p dividing n and not | no theory; only n = 6 could calibrate it | size, free | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F34 | Tutte polynomial of the code matroid, generalised Hamming weights | more invariants | the same information as genus-g weight enumerators | known | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F35 | Gonality of the incidence graph (chip firing) | bounds | no second evaluation | free | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F36 | Blocking-set bounds (Bruen) for non-square n to delete odd weights | fewer Gleason unknowns | 10 → 9 unknowns for n = 18, 23 → 22 for n = 26 | size | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F37 | Segre's lemma of tangents for non-Desarguesian planes | structure of ovals | uses associativity and commutativity of coordinates; ovals are not forced | hypothesis not forced | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |
| F38 | Connor's determinant for n lines | partial Hasse–Minkowski conditions | automatic from Bruck–Ryser | known | — | [even-order-forcing-and-other-entrances](notes/even-order-forcing-and-other-entrances.md) |

### Other entrances

| id | method | aim | why it stopped | stopped by | odds | note |
|---|---|---|---|---|---|---|
| X1 | Hasse–Minkowski applied to substructures defined by an even-type set (order 12) | new rational conditions | all follow from Bruck–Ryser by Witt cancellation | PM1 | < 1 % (about 0.1 %) | this row only |
| X3 | Genus-2 weight enumerator with linear programming, n = 10 | test of the method | feasible even with all low-weight information of Lam put in | size | about 1 % | [order-12-codes-and-scale](notes/order-12-codes-and-scale.md) |
| X6 | Four-point semidefinite programming (Lasserre level 2, localised) for TD(4,6) | calibration on order 6 | still feasible at order 6; three-point statistics of a plane are determined by n | PM3 | < 0.3 % | this row only |
| X8 | Non-commutative Delsarte bound with class functions of S_n (Matolcsi–Weiner) | non-existence from characters | known: removes order 6, "non decisive" for 10 and 12 | known | — | this row only |
| X9 | LP and flag-algebra-type SDP over linear spaces on up to 10 points | same as Glynn's program | only n = 6 is excluded | PM3 | < 1 % | [glynn-counts-and-modular-planes](notes/glynn-counts-and-modular-planes.md) |
| X10 | S_n representation theory: LP and SDP for permutation codes | conditions of Bruck–Ryser type | the LP stops at n(n−1); the SDP removes order 6, too many variables for n ≥ 8 | size | < 2 % for n ≥ 10 | this row only |
| X11 | Balancedly splittable Hadamard matrices, order 144 | bridge to order 12 | order 6 analogue with one splitting exists | too weak | 1–2 % | this row only |
| X13 | Orthogonal decompositions of sl_n (Kostrikin), complete MUBs, maximal ETFs | link three prime-power conjectures | no implication in either direction found | no implication | about 1 % | this row only |
| X14 | Random constructions, entropy counting of planes | "planes are rare" | says nothing about existence for one n | PM3 | — | this row only |
| X15 | Proof complexity | expect no short certificates | a remark, not a method; SAT needs structure even at order 9 | — | — | this row only |

## Directions that went furthest

### Order 12 by codes: Z/4 Gleason, the ternary code, and the scale of Lam's method

*Tried.* Transfer Lam's method for order 10. For order 12 one of the even-type sets of size 14 (hyperoval), 18, 22, 26 must exist; three theories were tried to shrink the search: a Gleason-type theorem for the Type II Z/4 code of length 160 (n ≡ 4 mod 8), the ternary code as a filter on the starting configurations, and structural facts on the starts.
*How far.* Exact LP: 22 alone and 26 alone cannot be excluded linearly; if 14, 18, 22 are absent there are at least 3,091,379 sets of size 26 (r = 78). The Z/4 code has 239 unknowns after all constraints; projected to the binary data it gives the same 20 dimensions as the binary theory.
*Stopped.* The Z/4 identities remove no binary unknown (factor gained: 1). The ternary code imposes no condition on the starting one-factorisation and acts first after 7 blocks, where the search dies anyway. Size: 526,915,620 starting one-factorisations of K₁₂, tree width ~6·10¹⁷ per start, about 2·10¹⁶ times the order-10 oval case (about 4·10¹⁹ core-hours at the same speed; 10¹⁴–10¹⁵ with known reductions); sizes 22 and 26 have about 10¹⁵ and 10⁴⁰ skeletons.
*Restart if* an exact LP with the split weight enumerator relative to a forced word gives a contradiction (3 % for the hyperoval case, 5 % for 22 or 26; not run), or a non-linear condition removes 22 and 26. → [notes/order-12-codes-and-scale.md](notes/order-12-codes-and-scale.md)

### The 0/1 property

*Tried.* The pseudo-plane M′ of [the note on net tools](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/blob/main/approaches-that-did-not-work/notes/nets-tools-applied-to-planes.md) fails only the 0/1 property; find an identity that uses 0/1 (Frobenius, Teichmüller lifts and Witt carries, lifts to Z/p², products of three or more class indicators, shortest vectors).
*How far.* 4-nets of order 12 from a 3-row difference matrix over a group of order 12 with the centre class lie in no affine plane ("Theorem T" of the note). This is contained in the theorem of this repository, which has two independent implementations. McKay's 5 MOLS of order 12 form a 7-net with 3-rank 73, the generic value.
*Stopped.* Teichmüller lifts reproduce the duality as a polynomial of degree p (a tautology on transversals); Z/p² sees only invariant factors 1 and p; polynomial identities of degree r see r classes at a time and are satisfied by real 6-class nets without relations (PM3). The known 7-nets of order 12 are all group-based, so they give no test of G\* for group-free nets. Estimate below 1 %.
*Restart if* a group-free net of order 12 with many classes is found. → [notes/zero-one-property-and-the-order-12-nets.md](notes/zero-one-property-and-the-order-12-nets.md)

### The plateau inverse problem

*Tried.* The order-10 searches behave like the first-moment model; real planes of order 8 show a huge "excess" R (log of actual over predicted count, 24–27 in the hyperoval tree). Hypothesis: large excess forces algebraic closure, and non-existence would follow from an upper bound on R.
*How far.* Exact minimal contradictory cores for the weight-15 case of order 10 (5 of 15 secants; the border is exactly where the prediction is 1). Complete hyperoval trees of order 8.
*Stopped.* False as stated: 7/8 of the order-8 plateau nodes are Mathon's abstract hyperoval (PM6; its involutions generate A₉), not a plane. Closure rates in the non-Desarguesian planes of order 9 are only 1.4–1.7 times the random baseline, and Ostrom's pigeonhole forces less than the random expectation. No principle bounding R was found.
*Restart if* an upper-bound principle for R, or a principle turning large R into an exact central collineation, appears (< 0.5 % without one). → [notes/order-10-and-the-plateau.md](notes/order-10-and-the-plateau.md)

### How the even-order "prime power" theorems work (Dembowski, Heise)

*Tried.* The only theorems found that derive "n is a prime power" from incidence axioms alone in even order: Dembowski (inversive planes of even order are egglike) and Heise (Minkowski planes of even order are Miquelian). Could the mechanism start from a single plane?
*How far.* Following Bagchi's proof: nuclei of ovals (parity) → a regular generalized quadrangle of order (n, n) → Benson → a symmetric design with the parameters of PG(3, n) in which every line meets every block → Dembowski–Wagner, i.e. Veblen–Young in dimension ≥ 3.
*Stopped.* The forcing uses a large interlocked family of ovals; a single plane is not forced to contain even one (order 10 has no hyperoval; that some planes of order 16 have none is quoted from memory: Penttila–Royle–Simpson 1996, not read). No construction of a PG(3, n)-design from one plane of order n is known to us. Below 0.3 %.
*Restart if* a theorem "every plane of order n ≡ 0 (mod 4) contains a family of (hyper)ovals closed under …" appears. → [notes/even-order-forcing-and-other-entrances.md](notes/even-order-forcing-and-other-entrances.md) §1

### Real mutually unbiased bases

*Tried.* For n ≡ 0 (mod 4), a plane of order n and a Hadamard matrix of order n give n + 1 real MUBs in R^{n²} (Wocjan–Beth): order 12 gives 13 in R^144.
*How far.* A three-vector lemma mod 4 excludes three unbiased real Hadamard matrices of order 4s², s odd — a genuine ±1 obstruction that is not Bruck–Ryser.
*Stopped.* For n ≡ 0 (mod 4), s = n/2 is even and the lemma is satisfied; three-vector data are determined by d; four-vector data are free (computed for n = 4); 7 real MUBs exist in R^144 (PM3), and orders 4, 8, 16 are twins. Below 0.3 %. → [notes/even-order-forcing-and-other-entrances.md](notes/even-order-forcing-and-other-entrances.md) §2

### The cubic form wt/4 mod 2 and congruences modulo 16

*Tried.* On the doubly even code (n ≡ 2 mod 4), q(x) = wt(x)/4 mod 2 is a cubic form whose polarisation is "three lines are not concurrent" — a global, 2-adic, non-linear use of 0/1. Separately: modulo 16, n ≡ 6, 10, 12, 14 have no prime-power twin, so a 2-adic congruence could in principle separate 12 and 28 (and 10, 26) at level 16; order 20 only at level 32.
*Stopped.* The only independent evaluation of the cubic form is Gleason's theorem read mod 8, which Lam's proof already uses. A congruence mod 16 needs intersection patterns of four lines, which A Aᵀ does not determine; the Witt-vector approach ([notes/glynn-counts-and-modular-planes.md](notes/glynn-counts-and-modular-planes.md) §2) reaches the same place: the genus level is automatic, the position level is the original problem. Below 0.3 %. → [notes/even-order-forcing-and-other-entrances.md](notes/even-order-forcing-and-other-entrances.md) §3

## Observations

Patterns noticed in the records, not theorems.

1. In every case found in the literature where "n is a prime power" is derived from incidence axioms alone (Dembowski; Heise; through Benson and Dembowski–Wagner), the proof constructs a projective space of dimension at least 3 and uses Veblen–Young there. This construction has never been started from a single plane.
2. The only known argument that kills all of PM1–PM5 for a non-prime-power order is the proof for order 10 (codes and exhaustive search); see [the order-10 note](notes/order-10-and-the-plateau.md), §1.
3. The order-10 searches behaved like the local random model: the search trees die at the depth where the first-moment prediction drops below 1, and the measured excess is at most 2.7 (real planes of order 8: 24–27).
4. Local counting conditions (Glynn-type LP on all linear spaces) act only from about n + 1 to n + 2 points on: the contradiction for n = 6 appears at 7 points, the first forced configurations for n = 7 at 9 points, and for n = 9–15, 18 and 20 nothing contradicts them at 10 points.
5. Planes modulo 2^t split into an automatic genus level and a position level equal to the original problem.

## Where the records disagree

The later record is used.

* Size of the order-12 hyperoval search: 2.5·10⁹ (earliest estimate), ≥ 10¹¹ and ≥ 1.5·10¹³ core-hours (12-22), ≥ 10¹¹ (strategy report, 12-26); the later measurement (12-26) gives about 2·10¹⁶ times the order-10 oval case, ~4·10¹⁹ core-hours, and calls 10¹¹ a correct lower bound about 8 orders of magnitude too small. The phrase "10⁷ times too far" was the ratio of the lower bound to a PC budget.
* The plateau of the order-8 hyperoval tree was first read as hyperovals of planes; the later log shows 7/8 of it are abstract hyperovals (see "The plateau inverse problem").
* Matolcsi–Weiner, arXiv:1709.06149: one log marks it as read; the later strategy report says the body was not obtained and relies on that log. It is listed as "not read" below.

## Literature

Only what the records mark as read in the primary text is listed as read.

**Read (full text or the parts stated).** Bright et al., arXiv:1911.04032, 2001.11973, 2001.11974, 2012.04715 (the SAT re-verification of order 10). Lam, Thiel, Swiercz 1989 (order 10). Lam, *The search for a finite projective plane of order 10*, Amer. Math. Monthly (HTML version). Johnsen, Pacific J. Math. 17 (1966), pp. 97–98. Kaplan, Kimport, Lawrence, Peilen, Weinreich, arXiv:1612.05246 (Glynn's algorithm). Bagchi, arXiv:2303.02013 (through an HTML rendering). Bamberg, Klawuhn, arXiv:2507.00813 (Example 4.3, §5). Lazebnik, Leshock, Des. Codes Cryptogr. 90 (2022), introduction. Dougherty, Math. J. Okayama Univ. 40 (1998) 45–54. Moorhouse 1991, 1993, 2010 (2010: Theorems 1.6, 3.9). Xiang's 2004 survey. Wanless (survey). Havelka 2026. Matolcsi, Weiner, arXiv:1801.09480. Litjens, Polak, Schrijver. Tomar (introduction only). Rains, Sloane, *Self-dual codes*, arXiv:math/0208001 (Theorem 3).

**Not read (abstract only, through a secondary source, or from memory).** Ryser 1952 and Hall–Ryser 1954 (through Johnsen; the originals were not obtained, so nothing here depends on their exact statements). Hall–Wilkinson 1984 (not obtained). Lander 1983. Klemm 1986 (through Xiang). Thompson 1980, Mathon 1981, De Clerck 1979 (through Bamberg–Klawuhn). Ostrom 1957 (through Lazebnik–Leshock). Glynn 1988 (through Kaplan et al.). Dembowski 1964, Benson 1970, Dembowski–Wagner 1960 (through Bagchi). Heise 1974 (abstract). Kogan, FOCS 1996 (abstract). Kharaghani–Sasani–Suda (abstract). Holzmann–Kharaghani–Orrick (from memory). Marrero–Butson 1972 (abstract). Baumert–Hall 1973. Janko–van Trung 1982. Penttila–Royle–Simpson 1996 (from memory). Dougherty–Gulliver–Ramadurai 2007. Bonnecaze et al. (abstract). Kharaghani–Suda, arXiv:2211.02410 (abstract). Low–Schmidt (abstract). Xu, arXiv:1707.02208 (abstract; not trusted, see the note on Glynn-type counts, §3). Matolcsi–Weiner, arXiv:1709.06149 (the records disagree on whether it was read).

## Files

* `notes/`: the notes linked above.
* `code/`: small check programs and recorded outputs; see [code/README.md](code/README.md).
* The same kind of record in other repositories: [nets, the rank conjecture, integral lattices and invariants](https://github.com/yudaikobayashi/projective-planes-moorhouse-rank-conjecture/tree/main/approaches-that-did-not-work); [order 20, GH(20; EA(4))](https://github.com/yudaikobayashi/projective-plane-order-20-solvable-collineation-group/tree/main/approaches-that-did-not-work); [order 18](https://github.com/yudaikobayashi/projective-plane-order-18-collineation-constraints/tree/master/approaches-that-did-not-work); order 11: [§7 here](https://github.com/yudaikobayashi/projective-plane-order-11-collineations#7-approaches-that-did-not-work) and [§8 here](https://github.com/yudaikobayashi/projective-plane-order-11-group-triangle-net#8-approaches-that-did-not-work).
* Licence: text CC BY 4.0, code MIT (`code/LICENSE`).
