# Primorial tensors and parking · Review record

## Reading the record

[Tensor.tsv](Tensor.tsv) maps the 321 declarations of [CRT Haarness](../../NextVersion/Primorial_Theory_CRT_Haarness.tex) and the 260 declarations of [Nested Primorial Tensors](../../NextVersion/Nested_Primorial_Tensors.tex) to [Tensor](../Chapters/Tensor.md), [Parking](../Chapters/Parking.md) and the related proofs below. The [inventory](../../NextVersion/manuscripts.tsv) supplies line ranges, including the repeated conjectures. The [section index](../../NextVersion/sections.tsv) also covers sections without separate declarations. The surviving articles use integer half-open intervals throughout.

Each row records the disposition of a mathematical statement, example or definition. Several entries use the same evidence when a common proof subsumes them. A target indicates the argument responsible for the material. Some definitions and auxiliary examples can be recovered directly from it. They need no separate reader-facing statement. The counts measure source coverage. They do not measure independent theorems or line-by-line formal proof verification. In particular a replacement proves the specified narrower or alternative statement only.

**Policy for conflicting meanings.** A matrix cell contains the residue. A tensor cell contains the full base-$p$ numeral, whose first division produces the quotient and residue. A nested branch can change bases. These conventions separate the finite sample space from a display of the same integer in many bases. The Euclidian layer therefore opens with 17 and the carry to 18. The first prime row alone does not control how quickly the joint histogram fills.

**Policy for costs.** The charts distinguish count deficit, probability deficit, number of marked tiles, minimum number of forbidden cells, specificity in nats, description length in bits and a bound on a sum of Fourier amplitudes. The probability of a missing event is a separate question from whether its fixed integer phase is empty. A complete period cannot have a positive-density event missing at every translate. No general estimate charging a logarithmic discrepancy allowance per forbidden class enters these proofs.

## Exact readings and their prices

Follow a question from the input to the output, in this order.

1. [Low prefixes and last digits](Digits.md) tests reconstruction, including simultaneous reads at overlapping resolutions. DIGIT.THM003 is an all-offset test. DIGIT.THM005 realizes maximal joint loss with uniform proper marginals on every even primorial from thirty onward.
2. [Forward progressions](Stride.md) separates the step, origin, output row, conditioning weights and feasible integral budgets. Its discrepancy is a weighted mean of conditional variations.
3. [Sampling weights](Law.md) treats full-space variation and entropy. LAW.THM002 optimizes both at fixed variation and explains the parity mirror. LAW.COR001 computes the exact hidden-label budget.
4. [Descriptions and motions](Encoding.md) states the decoder inputs. A large entropy cost for the distribution of bad starts can coexist with a short instruction for a distinguished starting point.

The [CRT appendix review](TensorAppendix.md) records the six chains and the hypotheses of each transfer. The [NPT compendium review](TensorCompendium.md) checks all nineteen parts against their proof locations. [Following one interval through the low labels](TensorFinoga.md) gives the link to exchangeable observations.

## Existing book and independent inputs

| Existing arguments | Integration |
| --- | --- |
| [CH01](../../Chapters/CH01.md) LEM001, LEM002, PROP001–002, THM003 | Reuse the CRT inverse and hierarchy of cylinder resolutions. The finite interval argument now gives both one-sided extrema at fixed test size. A Cartesian product of sampling laws is different from the distribution of a sum of independent generators. |
| [CH02](../../Chapters/CH02.md) LEM001, THM001, THM002 and [CH06](../../Chapters/CH06.md) LEM001, PROP001 | Keep the distinction between commuting group coordinates, ordered quotient digits and character cancellation. The explicit base-axis carry and the wrap at prime powers are proved in TENSOR.LEM002. |
| [CH05](../../Chapters/CH05.md) PROP001, THM002 and [CH23](../../Chapters/CH23.md) THM037 | A peg specifies a congruence, and its location after a cut is the first lift. The estimate for the mean angle of uncontrolled axes imports CH05.THM002 for increasing input. The deterministic deletion inequality needs none of its analytic proof. |
| [CH13](../../Chapters/CH13.md) LEM001, LEM003 and [CH16](../../Chapters/CH16.md) PROP001, COR001, LEM002 | Signed histogram transport needs compatible labels. For many progressions, specify whether common sites are counted repeatedly. For a nonunit step divide by the gcd and retain the correct accessible coset. |
| [CH17](../../Chapters/CH17.md) LEM001, PROP001 and [CH20](../../Chapters/CH20.md) LEM001 | Compare the deterministic boundary profile with general signed discrepancy estimates. A direct positive-part calculation yields exact total variation at one divisor. Marginal variation alone cannot recover joint defect. |
| [CH22](../../Chapters/CH22.md) LEM001, THM001, COR003 and [CH24](../../Chapters/CH24.md) LEM003, THM003 | Multiplying local allowed counts settles the complete wheel. Translation moments, lower sieve bounds and the physical endpoint count need separate hypotheses. PARK.THM006 uses the prime number theorem directly at a fixed power of the next prime. |
| [CH25](../../Chapters/CH25.md) PROP002, LEM006, COR004 | The twin-centre interval translates by minus one to the twin-start interval. Forced composite interiors for a run of units are only divisibility tests until proper divisibility and prime endpoints are known. Relative constants for prime tuples depend on the indicated tuple conjecture. |

## CRT Haarness section audit

| Sections | Resolution |
| --- | --- |
| CRT.S01 | Use the separation of permission, certification and actual-prime counts as the organising question of Parking. Interpret all surveys of later results subject to the proofs below. |
| CRT.S02–03 | TENSOR.LEM001 and TENSOR.THM001 give the digit algorithm, CRT address and conditional uniformity of extra axes. Mesh size and sample size are separate. |
| CRT.S04 | TENSOR.THM002 and TENSOR.THM003 replace two-sided relaxations by the sharp allowed-set overlap and exact total variation. PARK.LEM001 and PARK.PROP002 supply unit and twin examples. |
| CRT.S05 | TENSOR.LEM002 subtracts the block wrap before division. On the changed base axis also retain the low-digit carry in every other quotient reading. The six-point example below detects its omission. Lifting a fresh prime is TENSOR.THM001. |
| CRT.S06 | TENSOR.LEM001 and TENSOR.THM001–003 use the product of prime powers. The depth-two counts modulo four on 30 consecutive integers from zero are $8,8,7,7$. At a multiple of the modulus floor and ceiling coincide. |
| CRT.S07 | PARK.LEM001 proves the unit lifts, reflection and equal fertility under prime extension. Multiplication by a later prime permutes old classes. This gives invariance of uniform mass and permits short cycles, including a fixed zero. |
| CRT.S08 | PARK.THM001 proves strict support growth at each odd refinement. PARK.LEM001 gives the product with the actual number of distinct obstructed classes, including colliding offsets. |
| CRT.S09 | PARK.THM002 gives the first accepted composite, an exact least-factor recursion and inclusion-exclusion. PARK.THM006 resolves the fixed-power asymptotic. [Layers](../Chapters/Layers.md) treats the whole series at once. PARK.PROP001 limits reflection claims to what the certification interval supplies. |
| CRT.S10 | TENSOR.THM004 proves the fixed-menu means and deletion estimate. The average at 210 is a finite counterexample to an exact constant. It gives no counterexample to a limit. The strict square cutoff excludes the prime at a perfect square. |
| CRT.S11 | TENSOR.THM003 uses natural logs, the pooled reference under coarsening and a nonempty selection event for conditioning. The cost of conditioning on a subset differs from the divergence forced by excluding it. |
| CRT.S12 | TENSOR.THM002 uses one signed edge ledger. TENSOR.PROP002 uses a common conditioning string for transported descriptions. Counting programs restricts the number of short descriptions, with no bound on their maximum discrepancy. |
| CRT.S13 | TENSOR.PROP001 proves the coordinate metric and a finite displacement-pairing statement. TENSOR.PROP002 covers reversible algorithms, explicit complements to projections and normal forms for affine words. A carry history requires the route as input. |
| CRT.S14 | PARK.PROP001 separates balances of raw congruences, unit-filtered congruences in the certified range and actual primes on moving windows. A common endpoint main term has to dominate its endpoint errors. |
| CRT.S15 | TENSOR.THM002–003 and TENSOR.COR001 handle orbit counts, entropy, nonunit steps, compatible transport, multiple pieces and Cartesian products. TENSOR.THM001 identifies zero intersections. PARK.THM007 gives precise neighbourhood statements. An arbitrary population cycle need not induce the correct projected order. |
| CRT.S16 | See the conjecture table below. All twelve conjecture occurrences, including the four earlier introductions, have individual rows in the TSV. |
| CRT.S17 | Independent arithmetic checks cover the printed support examples through 510510, the first layers, reflected survivors, mirror counts and moving prime averages. The reader tables retain the cases that distinguish the regimes. |
| CRT.S18 | Prefix-free program length counts bits with shared finite data. Entropy is expressed in nats. Selection of an empty event has no conditional law and $0\log 0$ in a sum contributes zero. |
| CRT.S19–21 | The original ledger, notation and scope notes are navigational. The TSV points to the proofs used here. Do not import theorem status by proximity to a ledger summary. |

### Conjecture status

| CRT keys | Disposition and proof |
| --- | --- |
| CONJECTURE001, CONJECTURE005 | **Strict growth proved.** At most two copies of a gap lose endpoints. Deleting a left endpoint of a largest gap produces a strictly larger one. Persistence of each old length is essential to the support conclusion. The statement concerns the circular unit mask. |
| CONJECTURE002, CONJECTURE007 | **Dilution proved.** Removing a fraction $\lambda$ of coordinates changes a unit-range mean by at most $\lambda$. With $n\to\infty$ use CH05.THM002 for an error $O(n^{-1/24})+\lambda$ about one half. Neither bound uses program length. |
| CONJECTURE003, CONJECTURE009 | **Partial, general question undefined.** The tensor and affine rules have fixed generating algorithms with parameters supplied. Affine words reduce to one translation and a unit multiplication. No specified presentation for every conceivable natural operation is available. |
| CONJECTURE004, CONJECTURE010 | **Conditional.** On $(a,b]$ relative balance follows if a common main term has positive increment and the sum of endpoint errors is little-oh of that increment. The words “suitable long” alone supply no uniform error. |
| CONJECTURE006 | **Uniform density in absolute error.** PARK.THM006 gives the fixed-power formula. [LAYER.THM001](../Chapters/Layers.md#LAYER.THM001) controls the sum of absolute errors over all factors, at every exponent at least two. The moving exponent and first correction are assessed in [the layer review](Layers.md). The bound is on the cumulative scale, so a layer with only a few products is still counted by the finite recursion. |
| CONJECTURE008 | **Alternative sufficient condition proved.** TENSOR.PROP002 bounds all translated interval discrepancies by the weighted Fourier mass of selected frequencies and a residual energy term. Short descriptions alone do not control this sum. CODE.THM001 charges the conditional cost of selecting the test and the description deficit of the observed start. |
| CONJECTURE011 | **Product-box bound proved.** Independent empirical coordinates have additive divergence. For distinct sites on each side the sharper expression is $\sum_i\log(D_i/L_i)$. A side exceeding its period counts visits with multiplicity. For distinct sites LAW.PROP002 gives the exact aggregate criterion and refutes the growing-dimensional sidewise inference. With repetitions LAW.COR002 supplies the exact aggregate criterion for variation and divergence. Even unboundedly many visits per site on each separate axis can leave a nonvanishing joint error. |
| CONJECTURE012 | **Two readings separated.** A fixed set of arbitrarily many old axes recurs at distance one infinitely often by the cyclotomic argument. A fixed-radius neighbourhood meets only a vanishing fraction of the old axes. The two results have different quantifiers. |

## Nested Primorial Tensors section audit

| Sections | Resolution |
| --- | --- |
| NPT.S01–04 | Use the same positions and spectra as CRT.S02. The full expansion, a quotient-residue encoding and the first residue are kept distinct. The quotient tree has an explicit common-prefix interpretation in TENSOR.LEM001. |
| NPT.S05–07 | TENSOR.THM001 reconstructs digits triangularly. A full mixed word and the CRT spectrum each specify the same integer. Prime-order changes require evaluation and re-expansion. |
| NPT.S08–11 | TENSOR.THM001 counts exact fibres, proves the Boolean structure of the divisor lattice and identifies intersections of observable event families using an intermediate compatible assignment. |
| NPT.S12–14 | TENSOR.LEM002 identifies the diagonal motion and mixed odometer. Haar invariance follows from permutations. Full-period orbit averages require that the motion actually visit every point. |
| NPT.S15–16 | TENSOR.THM001 gives cylinder sizes and the distinction between prescribed and exact zero coordinates. Translations transport tests by moving their labels. |
| NPT.S17–18 | TENSOR.LEM001–002 treat carries, terminating paths and the recursion on a quotient. At a block wrap, the ordinary integer step needs correction for the quotient calculation. |
| NPT.S19–20 | TENSOR.COR001 lifts a quotient class to an entire group of consecutive residues at the larger period. Unaligned intervals still have an exact edge count and exact uniformity on full turns. |
| NPT.S21–24 | TENSOR.PROP002 combines fixed algorithms and self-delimiting descriptions. TENSOR.THM001 proves independence for disjoint coordinate restrictions at Haar. Independence of probabilities does not imply additivity of shortest program lengths. |
| NPT.S25–26 | TENSOR.THM001 proves tower compatibility, preservation under reduction, ring splitting and idempotents. At 17 the prime orders $(2,3,5)$ and $(5,3,2)$ have mixed digits $(1,2,2)$ and $(2,0,1)$, respectively. |
| NPT.S27–28 | TENSOR.LEM002 gives the cyclic action. TENSOR.PROP001 pairs **differences** in phase space. A translation preserves differences, while at absolute points it may change a bilinear pairing. Horizontal motion, divisor projections and vertical quotients are consolidated in TENSOR.THM001. |
| NPT.S29–31 | PARK.THM003 separates arbitrary arrangements, coordinate permutations and diagonal translations. TENSOR.THM002 supplies the exact boundary obstruction under the latter. At resolutions exceeding the sample the edge is the whole sample. |
| NPT.S32 | PARK.LEM002 counts marked cyclic starts. At the full-period scale all underlying sets coincide. PARK.THM004 records the linked residual lengths and phases. PARK.PROP002 treats the physical window. |
| NPT.S33 | PARK.THM003 classifies all zero bills for full labels and for projected product memberships. PARK.LEM002 gives exact net cancellation for a swap. PARK.THM004 gives a stability bound for arbitrary arrangements. The existence of a short correction algorithm cannot be ruled out from nonzero cost. |
| NPT.S34 | PARK.PROP002 keeps the increasing translated benchmark, with exact rational recomputation at every tabulated prime. A larger inventory or mean alone does not force any chosen interval to contain a success. |
| NPT.S35 | PARK.PROP002 identifies the physical window and its exact quotient. Zero satisfies the congruences but represents $(-1,1)$. The certificate for positive passing centres is valid. At cutoff 13 the physical count is nine. |
| NPT.S36 | PARK.THM003 proves the trivial stabilizer when each local set is nonempty and proper. Retaining marked arithmetic membership differs from retaining every local tile count. PARK.THM005 computes the two distinct minima for the twin test. |
| NPT.S37 | PARK.THM004 shows how a deficit relative to the minimum over coordinate relabellings forces nonperiodicity and a positive bill. It also bounds the signed complete-tile departures in a proposed edge decomposition. |
| NPT.S38 | TENSOR.PROP001 derives the finite cochain identity and computes the dimensions by character contraction for complex coefficients. Translations and coordinate projections give cochain maps. A generic map of sets or equal-size fibre count makes no assertion about images of higher faces. |
| NPT.S39–40 | The synthesis and compendium restate previous material. Parts 1–6 use TENSOR.LEM001, TENSOR.THM001 and TENSOR.COR001. Parts 7–10 use TENSOR.LEM002 and TENSOR.THM002. Part 11 uses TENSOR.PROP002. Parts 12–14 use TENSOR.THM001 and TENSOR.PROP001. Parts 15–17 use the Parking results. Part 18 uses TENSOR.PROP001. Part 19 is subject to the same scope restrictions. |

## Diagnostic calculations

1. **Base-axis carry.** In the six-point block add the mod-2 idempotent $3$ to $1$. The quotient by $2$ changes from $0$ to $2$. Reducing $-2^{-1}$ modulo $3$ predicts $1$. The missing unit is the low-digit carry. A second check sends $29$ to $0$ in the 30-wheel and reads the result modulo $4$, where the block wrap remains visible.
2. **Moving labels.** The population cycle $0,2,4,1,3,5$ is perfectly balanced after six steps but its first two labels agree modulo two. For descriptions, take a common incompressible word carried by every input label and then drop the word. The transported test need not be cheap given the output enumeration alone.
3. **Mirror asymmetry.** The reflection about 105 sends $23$ and $41$ to $187$ and $169$. These composites survive modulo 210. In $[2,121)$ the counts in the two unit classes modulo 6 are $12$ and $14$ when the primes through 7 have been removed. Restoring 5 and 7 changes the pair to $13$ and $15$.
4. **Cancellation.** Swapping 11 and 12 on the wheel of 30 costs 24 in full-label discrepancy and 12 in product discrepancy. Every tile containing both positions contributes zero. Raw updates at separate sites can substantially overstate net cost.
5. **Different translations.** At cutoff 11 and physical length 108 the minimum over free local permutations is 2. Over translations it is 4, while the actual count is 7. At cutoff 13 with length 154 the three counts are 1, 3 and 9. These examples preclude identifying the two minima or deducing unbounded growth from this finite run.
6. **Translated benchmark.** At cutoffs 13, 17, 19, 23 and 29 the exact product $p^2 A_p/(p\#)$ rounds to 8.357, 12.610, 14.093, 18.856 and 27.910. For cutoff 7 the all-origin nominal mean, the physical mean conditional on 2 and 3, and the all-origin physical mean are $7/2,3,20/7$ respectively.

## Verification levels

- [tensor.py](../Checks/tensor.py) runs without external packages. It checks all six orderings of the first three primes, signed carry steps through two block lengths, sharp extremal errors on effective periods up to eight, quotient windows, early gap supports and the arithmetic data above. It evaluates all 720 permutations of the six-wheel and all 435 transpositions on the 30-wheel. The twin-centre search merges equal remaining subsets after each prime. The translation minimum is independently checked by sliding over every possible wheel start through cutoff 13.
- [tensor.lean](../Checks/tensor.lean) checks algebraic steps of digit expansion, wrap and quotient transport, and extremal edge inequalities with the counts and overlap assumptions supplied. It does not formalise the entire enumeration or the analytic estimates.
- [parking.lean](../Checks/parking.lean) proves persistence of an arbitrary periodic gap and existence of a larger gap after deleting multiples of $q\ge3$ from a period $D>0$ with supplied Bézout coefficients. Apply it to a largest gap to deduce strict support growth. It also checks the single sliding update and the strict benchmark inequality.
- Both Lean files use the standard library. The printed dependencies have no extra theorem assumptions beyond Lean's ordinary logical axioms. The fixed-power asymptotic uses the prime number theorem. The unrestricted moving-angle rate is an input from the book. The new relative-balance statement is conditional as indicated above.

Run from the repository root with the pinned Lean version.

~~~sh
python3 -B Edition/Checks/tensor.py
lean +leanprover/lean4:v4.36.0 Edition/Checks/tensor.lean
lean +leanprover/lean4:v4.36.0 Edition/Checks/parking.lean
~~~
