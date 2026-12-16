# Lean verification

The imported text in `Source/` records the authors’ proposed snippets, including preambles and examples. Its presence carries no compiler status. A separate [checked unit](Checked/Boundary.lean) exercises the verification process on the boundary law from GEN §P01 and ISO §r38.

## Reproduce offline

From the project directory, with Python 3 and Lean 4.36.0 already installed, run

```sh
python3 Lean/check.py
python3 Certificates/boundary.py
```

The first command uses the [toolchain pin](lean-toolchain), reads local elan installations or a standalone Lean compiler, and checks each standalone file below `Checked/` with warnings as errors. To select a specific installed compiler, set `LEAN_BIN` to the absolute path of the actual Lean executable. The unit imports only Lean's bundled `Std`. The checks require neither a Mathlib checkout nor a network connection. The second command uses only the Python standard library.

The equivalent direct command with the pinned compiler already selected is

```sh
cd Lean
lean -DwarningAsError=true Checked/Boundary.lean
```

## Verification record · 12 December 2026

Compiler 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. All three declarations in the namespace `Primorial.Boundary` compiled. Each declaration reports its axioms via `#print axioms`.

| Declaration | Exact scope | Axioms reported |
| --- | --- | --- |
| `balanced_error` | For natural m, Q, j, the scaled expression at H = mQ + j reduces to 2j(Q − j), with natural subtraction. | `propext` |
| `boundary_bound` | For natural j ≤ Q, 4j(Q − j) ≤ Q². | `propext`, `Classical.choice`, `Quot.sound` |
| `cycle_15` | The 15 residues of 7 + 2n modulo 15 for 0 ≤ n < 15 are distinct. | None |

For Q, H positive and H = mQ + j with 0 ≤ j < Q, suppose j cells have count m + 1 and Q − j cells have count m. Then twice HQ times the total variation distance from uniform is the integer expression used in `scaledError`. The verification covers the simplification and bound once those counts are supplied. It leaves the general progression permutation, the link from a probability distribution to that expression, and the optimality argument to the source proof. The finite permutation example is a direct adaptation of GEN §P01 with `decide` in place of `native_decide`.

An independent [finite test](../Certificates/boundary.py) built histograms for every divisor Q of 30, all offsets and unit steps modulo Q, and 1 ≤ H ≤ 3Q + 1. It passed **29,226 cases**. The nonunit control Q = H = 6, d = 2 gives TV = 1/2 as expected.

| File at initialization | SHA-256 |
| --- | --- |
| `Lean/Checked/Boundary.lean` | `5663b31a294774d847f23acac5ae00921f3a96c6b38d33dee1b81249b0453530` |
| `Certificates/boundary.py` | `c6cd778107679afa74cf71e96e9d3248ab804e6764e4404d645c3d6fa51ec6fc` |

## Adding a verification

Preserve the imported copy. Put each adaptation in its own namespaced file under `Checked/`, document the exact theorem and source ID, and include an axiom report for each claim. Review the mathematical scope and axiom lists by hand. Record the compiler, any dependency revisions, the exact file hash and any unformalized hypotheses in the audit. A numerical test or a compiled algebraic subclaim alone cannot certify a chapter.

## Chapter 1 · 12 December 2026

Lean 4.36.0 checked **54 additional declarations** with warnings treated as errors. Each linked record identifies its statements, SHA-256 digest, axiom report and boundary of formalization. The five inline excerpts in [Chapter 1](../Chapters/CH01.md) are compared to checked source text on every standard check.

| Record | Declarations | Main coverage |
|---|---:|---|
| [Cylinders](Cylinders.md) | 14 | Inverse maps, CRT, unit progressions, composition, legal lifts and the decoder at 13 |
| [Refinement](Refinement.md) | 14 | Projection, integer energy and signed charges, endpoint telescoping and entropy coefficients |
| [Contrasts](Contrasts.md) | 5 | Pair differences, two-row reduction and the five parent tables at $p=5$ |
| [Square](Square.md) | 11 | Strict growth, scalar mixed energy, divisibility for balanced margins and the binary Fourier example |
| [Clock](Clock.md) | 10 | Every AC launch time and output trit from 1, plus the stopping-count recurrence identity |

The complete mathematical proofs are in the chapter. The formal units cover selected steps. In particular, the general corner induction, KL inequalities, passage to Borel probability and dimension argument are written proofs. Run `python3 -B Tools/project.py check --full` from the project directory to repeat all six units, the finite checks and the nine plate comparisons.

## Chapter 2 · 12 December 2026

Lean 4.36.0 checked **129 additional declarations** with warnings treated as errors. Each of the six records identifies the compiled statement, SHA-256 digest, axiom report and limits of formalization. [Session 066.1](../Sessions/066.1.md) adds the induction for directed successor rigidity, bringing the six units here to 130 declarations. [Chapter 2](../Chapters/CH02.md) now includes 20 excerpts across all its units.

| Record | Declarations | Main coverage |
|---|---:|---|
| [Symmetry](Symmetry.md) | 28 | Exponent reversal and complements, signed affine operations, Peano rigidity and decomposition, conjugate steps and mixed differences |
| [MirrorWindow](MirrorWindow.md) | 22 | Complementary partners, short counts including even factors, period cancellation and losses modulo 30 |
| [Diamond](Diamond.md) | 22 | Integer pair maps, absence of matches and the general criterion for an empty Legendre-window overlap |
| [Parity](Parity.md) | 19 | Commuting involutions on invariant finite lists, reconstruction, orthogonality and the squared mirror defect |
| [Equipartition](Equipartition.md) | 16 | Jordan sums, cumulative divisor recovery and the endpoint transform after clearing denominators |
| [PhaseCube](PhaseCube.md) | 23 | AC word faces, balanced orientations, lifted clock congruences and all four launch positions at depth two |

The algebraic verification of equipartition begins with cumulative correlation identities. The chapter proves those identities by geometric series, the length cycle and projection of the histogram. Likewise the binomial limit over the divisor cube is a written proof. See the [audit](../PROOF_AUDIT.md) and [session record](../Sessions/002.md) for precise scope.

## Chapter 3 · 12 December 2026

Lean 4.36.0 checked **132 additional theorems** across seven standalone units with warnings treated as errors. Each linked record contains the source hash and axiom information. Fifteen excerpts in [Chapter 3](../Chapters/CH03.md) are matched against these sources.

| Record | Theorems | Main coverage |
|---|---:|---|
| [Atlas](Atlas.md) | 16 | Affine chains, prefix divisibility, hidden fractions, rooted determinants, ancestry classes and two-modulus CRT |
| [Runs](Runs.md) | 28 | Unique binary words, lengths, Pascal counts, extrema and arbitrary vertical suffixes |
| [Address](Address.md) | 25 | Disjoint last edges, uniqueness, full blocks, reachability equivalence and exact first-hit time and cost |
| [Witnesses](Witnesses.md) | 19 | Both addresses for each of 31 and 27, their costs, coefficients, codes and lifted cylinders |
| [Section](Section.md) | 10 | Exhaustion guard and all nine exact vertical rows including ties and the three deepest entries |
| [Clocks](Clocks.md) | 15 | Exact orders of 4 and 9, pure A cylinders, Mersenne bridge and all launch times |
| [Potential](Potential.md) | 19 | The finite choice rule, lifting, existence of routes, telescoping costs and integer growth bounds from 5 and 31 |

The [audit](../PROOF_AUDIT.md) separates kernel calculations, full written proofs and independent numerical tests. In particular the real logarithm comparison and the proof of simultaneous radix inversion are written arguments. The optimized nine-step calculation uses two independent integer recurrences in [the certificate](../Certificates/ch03_blocks.py).

## Chapter 4 · 12 December 2026

Lean 4.36.0 checked **189 additional theorems** across seven units with warnings treated as errors. Each report identifies the source hash, assumptions and compiler evidence. The 17 excerpts in [Chapter 4](../Chapters/CH04.md) are matched against the checked files.

| Unit and report | Theorems | Scope |
|---|---:|---|
| [Spiral](Spiral.md) | 27 | Centred residues, periods, congruence preservation, inverse coefficients and carry composition. |
| [Orders](Orders.md) | 27 | Order lifting at odd primes and both binary starts, with explicit examples. |
| [Reciprocity](Reciprocity.md) | 57 | Opposite-pair sign, floor parity, reciprocity, supplements, prime powers and the square criterion. |
| [Slices](Slices.md) | 19 | Exact reduced period and cylinder coverage under explicit trace and isometry assumptions. |
| [Redistribution](Redistribution.md) | 24 | Finite Parseval under orthogonality, two fibre lengths, quadratic bounds and composition of splits. |
| [Branches](Branches.md) | 22 | Phase arithmetic, nearest wrapped labels, cancellation and repeated refinement. |
| [Chords](Chords.md) | 13 | Multiplicities, chord algebra, sums and concentration given the stated moment and Parseval identities. |

The written proofs supply the specialization to complex roots of unity, the full affine sign and determinant computations, the trigonometric bounds and products, and the passage to the infinite series. The [five certificates](../Sessions/004.md) provide additional arithmetic and numerical comparisons. Formal coverage of each manuscript result is partial.

## Chapter 5 · 12 December 2026

Lean 4.36.0 checked **186 additional theorems** across seven units with warnings treated as errors. Each of the 16 excerpts in [Chapter 5](../Chapters/CH05.md) is matched to its checked code. The reports specify the hypotheses and record the compiler results.

| Unit and report | Theorems | Scope |
|---|---:|---|
| [CentralRows](CentralRows.md) | 30 | Grid counts, spin, square endpoints, bands and additional powers. |
| [Pegging](Pegging.md) | 33 | Prescribed congruences, product bounds, least costs and factorial cancellation. |
| [Fejer](Fejer.md) | 19 | Finite kernel expansion, coefficient algebra and absorption given the shifted bounds. |
| [Differences](Differences.md) | 37 | Finite complex shifts, bilinear expansion and scaled reciprocal-power identities. |
| [Vaughan](Vaughan.md) | 30 | Convolution under the stated identities, product restrictions and correlations. |
| [Resonance](Resonance.md) | 18 | Gap arithmetic, repeated and unequal fractions, partner spacing and cutoff examples. |
| [DualBudget](DualBudget.md) | 19 | Stationary substitution, derivative recurrence and exponent comparisons. |

The analytic estimates and limiting distributions have written proofs. Formal coverage for all Chapter 5 claims is partial. The [session record](../Sessions/005.md) identifies the six accompanying certificates and separates exact comparisons from numerical experiments.

## Chapter 4 follow-up · 12 December 2026

[Wheel](Wheel.md) adds seven Lean 4.36.0 theorems for CH04.PROP003. The conjugacy, the two cleared congruences, the partner criterion and the single-tick example are verified. The [chapter](../Chapters/CH04.md) proves the period, bijectivity, change of digit and real interpolation in writing.

## Chapter 4 midpoint follow-up · 12 December 2026

[Midpoint](Midpoint.md) verifies seven declarations for CH04.PROP004 with Lean 4.36.0. They cover the first unit, the pure-run identities, the algebraic recurrence for the error, the fixed point and the exact example modulo 27. The proof of the general range of the position formula appears in [Chapter 4](../Chapters/CH04.md).

## Chapter 6 · 12 December 2026

[Chapter 6](../Chapters/CH06.md) adds eight units containing 220 checked declarations. Each of the 20 excerpts is taken from the indicated unit and uses its local definitions. The reports distinguish the parts verified by the compiler from the written proofs.

| Report | Theorems | Checked components |
|---|---:|---|
| [PhaseBoxes](PhaseBoxes.md) | 31 | Products, character sums, mixed radices and the reached pair |
| [Inherited](Inherited.md) | 26 | Suffix integrality, survivor indices and precision |
| [Switches](Switches.md) | 29 | Legal reserves, timing displacements, costs and block growth |
| [Gate](Gate.md) | 20 | The finite congruence projection and its protected factors |
| [AbelBox](AbelBox.md) | 46 | Sharp prefix and mixed boundary identities for finite arrays |
| [Tilting](Tilting.md) | 28 | Reflected and arbitrary lists, moment polynomials and the ternary chord estimate |
| [Residual](Residual.md) | 15 | Simultaneous constant removal, dominant cell and threshold comparisons |
| [DivisorFaces](DivisorFaces.md) | 25 | Exact face products, sequential estimates and moment bounds |

The [session record](../Sessions/007.md) lists complementary calculations. The integral arguments, full physical inequalities, Fourier variance formula and limiting laws are written proofs. Formal status for each result is partial.

## Chapter 4 covering arcs · 12 December 2026

[Semicircle](Semicircle.md) checks six declarations including the first A and C examples that fail semicircle containment. [ArcLifts](ArcLifts.md) checks six declarations including the unit in the frequency difference. Both units use bundled Lean 4.36.0. The general size and density estimates in CH04.PROP005 and CH04.THM008 have written proofs.

## Chapter 4 tick labels · 12 December 2026

[TickLabels](TickLabels.md) checks five declarations on the coordinates in CH04.PROP005 and CH04.EX001, including the complete A run from the integer 485.

[PhaseComb](PhaseComb.md) checks five declarations on CH04.EX002, covering all launch rows and the shift identity for each V ray.

## Chapter 7 · 12 December 2026

[Chapter 7](../Chapters/CH07.md) adds seven units with 154 theorems. Each of the 19 snippets is an excerpt from the linked unit and uses the surrounding definitions and hypotheses of that file.

| Report | Theorems | Checked components |
|---|---:|---|
| [Exchange](Exchange.md) | 14 | Affine differences, physical offset, ACV parent and fixed-budget exchange |
| [Seams](Seams.md) | 22 | Prefix minimum, stride factors, joins and incompatible chains |
| [PhaseGrid](PhaseGrid.md) | 24 | Triangular recovery, legal schedules and phase coordinates under the clock hypothesis |
| [Steering](Steering.md) | 25 | Stopping costs, target equation, competing suffixes and binary-only gaps |
| [Descent](Descent.md) | 26 | Exact positive coverage criterion, parent paths and the two radix-16 tables |
| [Regeneration](Regeneration.md) | 20 | Projection, normalization, row optimization, overlap bounds and the recurrence |
| [Backwards](Backwards.md) | 23 | Common paths, moments, period induction under kernel hypotheses and the stationary vector at nine |

[Session 008](../Sessions/008.md) lists complementary checks. The analytic and measure arguments, the full identification of the inverse kernel, the spectrum and asymptotic results are written proofs. Each claim has partial formal coverage.

[PhaseMatrix](PhaseMatrix.md) verifies six statements about directed phase shifts in CH04.PROP006. They include the equivalence between equal difference matrices and a common rotation modulo 27.

## Chapter 8 · 12 December 2026

[Chapter 8](../Chapters/CH08.md) adds nine units with 215 checked theorems. Each of the 24 excerpts uses the definitions and hypotheses of its linked unit.

| Report | Theorems | Checked components |
|---|---:|---|
| [Directions](Directions.md) | 23 | Ordered cuts, reassembly, terminal conditions and budget sections |
| [PhaseCensus](PhaseCensus.md) | 24 | Cost and phase recurrence, trit precision and continuation thresholds |
| [DualCensus](DualCensus.md) | 41 | Budget support, one-V collisions and the two reference balances |
| [HeightSections](HeightSections.md) | 25 | Physical height corrections, clipping and exchange |
| [MixedBudget](MixedBudget.md) | 31 | Wait representatives, phase arithmetic, mixed orders and multiplicities |
| [BlockBalance](BlockBalance.md) | 13 | Signed counts, period identities and cancellation |
| [AtlasFibre](AtlasFibre.md) | 30 | Endpoint equality, ordered offsets and atlas examples |
| [BandError](BandError.md) | 16 | Band boundaries, periodic cancellation and weighted error estimates |
| [RenewalWeights](RenewalWeights.md) | 12 | Run arithmetic, ray identities and rational threshold comparisons |

[Session 009](../Sessions/009.md) lists the eight accompanying certificates. The full analytic and asymptotic arguments appear in the chapter. All 24 manuscript results have partial formal coverage.

[RootPair](RootPair.md) and [DyadicGap](DyadicGap.md) add twelve checks in [Session 009.2](../Sessions/009.2.md). They verify the signed pairing, the finite boundary correction and the dyadic mass inequalities at every length.

## Chapter 9 · 12 December 2026

[Chapter 9](../Chapters/CH09.md) adds nine units with 151 checked theorems. Each of the 26 snippets is a verbatim excerpt from the linked unit.

| Report | Theorems | Checked components |
|---|---:|---|
| [Mountain](Mountain.md) | 21 | Recovery of ranked packets, absence of duplicate plans and the Fibonacci identity |
| [WaitingCosts](WaitingCosts.md) | 19 | Period splitting, rational comparisons, mixed-radix path injection |
| [RankedWaits](RankedWaits.md) | 18 | Ordered waits, tribonacci recursion and cyclic gaps |
| [VerticalCuts](VerticalCuts.md) | 15 | Prefix recovery, product counts, supermultiplicativity and the finite telescoping identity |
| [PhaseLift](PhaseLift.md) | 18 | Spacing, hidden digits, matching and sample quotas |
| [Extremum](Extremum.md) | 18 | Eight-V frontier, binary filters, pincer rows and the pair of deepest thirteen-V addresses |
| [BirthPotential](BirthPotential.md) | 19 | Finite stopping, the two-trit table, all-depth propagation conditional on the large table |
| [MixingRadius](MixingRadius.md) | 14 | Simplex box bounds, dimension splits and mixture arithmetic |
| [PhaseAccess](PhaseAccess.md) | 9 | Terminal recurrence, monotonicity of universal coverage, integer threshold at 29 Vs |

[Session 010](../Sessions/010.md) gives the independent checks. The large integer tables, analytic inequalities and variational proof retain their documented written or computational scope. All 26 results have partial formal coverage.

[Session 014.1](../Sessions/014.1.md) adds [MuhammadGeometry](MuhammadGeometry.md), eleven theorems on the launches for the new coordinate and the integer sites of the first three positive budgets. The affine dimension and real hull proofs have partial formal coverage.

[Session 015.1](../Sessions/015.1.md) adds [BudgetConics](BudgetConics.md). Eleven checks cover the cone, weighted planes and orthogonality. The companion count uses the earlier Mountain unit. Both results have partial formal coverage.

[Session 025.3](../Sessions/025.3.md) adds [WheelFlight](WheelFlight.md) and [FlightDepth](FlightDepth.md). The 36 checks include the exact bounded wheel argument through 31 and 27, a doubling induction and a weighted tree bound.

## Chapter 10 · 12 December 2026

[Chapter 10](../Chapters/CH10.md) adds eight units and 121 checked theorems. All 31 verbatim excerpts have partial formal scope. Each report gives its file digest and compiler output.

| Report | Theorems | Checked components |
|---|---:|---|
| [CRTEntropy](CRTEntropy.md) | 13 | Log coefficients, observation fibres, uniform margins and the odd-column constraint |
| [PrimorialTower](PrimorialTower.md) | 15 | Telescoping and finite comparisons for balanced segments |
| [PhaseAveraging](PhaseAveraging.md) | 14 | Conditional identities, mixtures and moment separation over the rationals |
| [PrimeSchedule](PrimeSchedule.md) | 14 | Directional gains, weighted sum bounds, Fourier powers and the vertical recurrence |
| [CapacityFloor](CapacityFloor.md) | 14 | Minimum ratios, scalar identities and exact comparisons in the finite capacity example |
| [BakerEntropy](BakerEntropy.md) | 16 | Input tilting and the arithmetic of last-trit transport |
| [CensusEntropy](CensusEntropy.md) | 13 | Template multiplicities, leading gap counts and first-trit inequalities |
| [PhaseOccupancy](PhaseOccupancy.md) | 22 | Residual squares, modular lifts, miss probabilities, total variation and shifted poles |

[Session 011](../Sessions/011.md) distinguishes these checks from the written arguments for entropy, uniform distribution and limits.

### Chapter 8 · Conditioning on launch height

| Unit | Theorems | Scope |
|---|---:|---|
| [PureBands](PureBands.md) | 6 | Single-letter heights, trits and singleton count subtraction |
| [BirthBands](BirthBands.md) | 5 | Two-X table and its accumulation over full periods |
| [ExpenseBias](ExpenseBias.md) | 6 | Integer recurrence and adjacent sums |
| [FullLaunch](FullLaunch.md) | 7 | Conditional census of fresh starts in a fully covered binary band |
| [LaunchTransfer](LaunchTransfer.md) | 5 | Producing distinct VC or VCA launches two bits higher on signed inputs |

[Session 011.1](../Sessions/011.1.md) separates these checks from the written asymptotic and all-depth arguments.

## Chapter 11 · 12 December 2026

[Chapter 11](../Chapters/CH11.md) adds 135 checked theorems in eight units. Each report gives the file digest, the verification record and the scope of the excerpts. Every one of the 32 results has partial formal coverage.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [GibbsState](Checked/GibbsState.lean) | 16 | Finite reordering, means, covariance, linear contrasts and budget rank. | [Report](GibbsState.md) |
| [HeightExchange](Checked/HeightExchange.lean) | 18 | Height compensation, example paths, residue differences and centred counts. | [Report](HeightExchange.md) |
| [PhaseEnsemble](Checked/PhaseEnsemble.lean) | 18 | Finite geometric sums, inverse covariance, digit encoding and block estimates. | [Report](PhaseEnsemble.md) |
| [PascalResponse](Checked/PascalResponse.lean) | 17 | Low-row lift arithmetic, centred counts, characters and physical correction bounds. | [Report](PascalResponse.md) |
| [HurwitzResponse](Checked/HurwitzResponse.lean) | 17 | Mixture terms, positive rectangle difference, prefix orders and truncation. | [Report](HurwitzResponse.md) |
| [MuhammadResponse](Checked/MuhammadResponse.lean) | 18 | Row decomposition, pole factors, coefficient comparisons and degree compensation. | [Report](MuhammadResponse.md) |
| [OccupationFlux](Checked/OccupationFlux.lean) | 16 | Incoming and outgoing sums, marginal recurrence, clipped indicators and entropy terms. | [Report](OccupationFlux.md) |
| [BandPressure](Checked/BandPressure.lean) | 15 | Finite cuts, integer floors, row implication, steering budget and geometric tails. | [Report](BandPressure.md) |

The [integer pressure computation](../Certificates/ch11_pressure.py) checks (60) over the complete finite table. Lean checks the local rational implication and the arithmetic bounds independently. The growth proof on the infinite tree and the analytic arguments are in the manuscript. [Session 012](../Sessions/012.md) lists the separate checks.

## Chapter 12 · 12 December 2026

[Chapter 12](../Chapters/CH12.md) adds 158 verified declarations in eight units. Each of the 32 results links an exact excerpt from its verified source. Each report gives the file digest and verification scope.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [SpinMultiplicity](Checked/SpinMultiplicity.lean) | 16 | CRT lift factors, bridge identities, prefix fields and parity comparisons. | [Report](SpinMultiplicity.md) |
| [SpinAction](Checked/SpinAction.lean) | 20 | Binomial modes, checkpoint inequalities, first-contact reflection and the tent endpoint. | [Report](SpinAction.md) |
| [WordIntegral](Checked/WordIntegral.lean) | 19 | Kernel composition, quotient costs, positive operator bounds and exact budgets. | [Report](WordIntegral.md) |
| [PathGauge](Checked/PathGauge.lean) | 22 | Boundary cancellation, returns, backward slope estimates and physical ratios. | [Report](PathGauge.md) |
| [SpinCylinder](Checked/SpinCylinder.lean) | 21 | Progression arithmetic, products, binary shifts and conditional comparisons. | [Report](SpinCylinder.md) |
| [PascalCCT](Checked/PascalCCT.lean) | 19 | Record counts, active variation, the four-band class and Hamming estimate. | [Report](PascalCCT.md) |
| [TemporalSpin](Checked/TemporalSpin.lean) | 22 | Exponent margins, bin crossings, bit positions and relative error scaling. | [Report](TemporalSpin.md) |
| [BranchSpin](Checked/BranchSpin.lean) | 19 | Affine branch examples, transition composition, three-sector counts and least-cost equation. | [Report](BranchSpin.md) |

[Session 013](../Sessions/013.md) lists the separate computations. The complete finite tables, real estimates, path-space limits and arithmetic transfer arguments rely on those computations and the written proofs. Formal coverage remains partial.

### Chapter 11 · Branch reproduction

| Unit | Theorems | Scope |
|---|---:|---|
| [BranchStep](BranchStep.md) | 8 | Affine permutations, unweighted generation and scale-one factors |
| [TritRefresh](TritRefresh.md) | 10 | Clock lap, legality and the opposite orders of the three lifts |
| [RankOne](RankOne.md) | 5 | Descent of the period, collapse and repeated doubling |
| [RenewalRatio](RenewalRatio.md) | 9 | Compositions, adjacent probabilities and the central lower bound |

[Session 013.1](../Sessions/013.1.md) distinguishes these checks from the limit argument and from the hypothesis of balance in all fixed precisions.

## Chapter 13 · 13 December 2026

[Chapter 13](../Chapters/CH13.md) adds 150 checked declarations in eight units. Each of the 32 results links an excerpt from the verified source. Each report gives the file digest and verification scope.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [DefectFlow](Checked/DefectFlow.lean) | 15 | Atomic pairing, current tests, walk sums and inverse data. | [Report](DefectFlow.md) |
| [NoetherCube](Checked/NoetherCube.lean) | 17 | Commuting averages, mixed differences and subset inversion. | [Report](NoetherCube.md) |
| [PhaseChange](Checked/PhaseChange.lean) | 18 | Observation squares, pair decoding, repair estimates and the orbits modulo seventeen. | [Report](PhaseChange.md) |
| [MirrorBalance](Checked/MirrorBalance.lean) | 20 | Moving mirror identities, signed readings and column comparisons. | [Report](MirrorBalance.md) |
| [StripBalance](Checked/StripBalance.lean) | 21 | Strip multiplicities, pooled second moments and ancestor rectangles. | [Report](StripBalance.md) |
| [ExchangeLaw](Checked/ExchangeLaw.lean) | 21 | Remainder differences, horizontal shifts and three template progressions. | [Report](ExchangeLaw.md) |
| [ShellCharge](Checked/ShellCharge.lean) | 20 | Shell charges, weighted arithmetic and signed thresholds. | [Report](ShellCharge.md) |
| [ResidueRigidity](Checked/ResidueRigidity.lean) | 18 | Seven comparisons, digit costs, walk degrees and Fourier tent norms. | [Report](ResidueRigidity.md) |

[Session 014](../Sessions/014.md) lists the separate computations. The Fourier and limiting arguments, the full word census and the general classification and spectral estimates use the written proofs and computational certificates. Formal coverage remains partial.

## Chapter 14 · 13 December 2026

[Chapter 14](../Chapters/CH14.md) adds 137 checked declarations in eight units. Each of the 32 results has a verbatim snippet. The reports record compiler output, proof scope and SHA-256 digests.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [SpinCurl](Checked/SpinCurl.lean) | 15 | Spin differences, weighted seams, gradients and variance algebra. | [Report](SpinCurl.md) |
| [DoubleBoundary](Checked/DoubleBoundary.lean) | 20 | Integer and prime bands, endpoints, folded weights and clipped windows. | [Report](DoubleBoundary.md) |
| [HybridCut](Checked/HybridCut.lean) | 15 | Flow balances, signed corrections, cut crossings and rounding. | [Report](HybridCut.md) |
| [SpinFluctuation](Checked/SpinFluctuation.lean) | 16 | Shifted spins, symmetry, even moments and variance comparisons. | [Report](SpinFluctuation.md) |
| [VolumeFlux](Checked/VolumeFlux.lean) | 18 | Incidences, steps on a clock and legal packet spacing. | [Report](VolumeFlux.md) |
| [MixedCurrent](Checked/MixedCurrent.lean) | 23 | Adjoints, cyclic differences, extreme comparisons and parity. | [Report](MixedCurrent.md) |
| [RailCurrent](Checked/RailCurrent.lean) | 16 | Clock increments, dipoles, ternary phases and tail grouping. | [Report](RailCurrent.md) |
| [WindowCurrent](Checked/WindowCurrent.lean) | 14 | Entrance counts, level cuts, parent steps and exponent comparisons. | [Report](WindowCurrent.md) |

[Session 015](../Sessions/015.md) records the exact finite computations. The general Fourier and probability arguments, flow optimization, integral representation and asymptotic statements rely on the written proofs. Formal coverage remains partial.

## Chapter 15 · 13 December 2026

[Irreversibility and hereditary mixingness](../Chapters/CH15.md) includes one excerpt per result. The eight checked units contain 144 theorems under Lean 4.36.0 with Std.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [ProtectedMixing](Checked/ProtectedMixing.lean) | 15 | Balanced reserves, backward choices, interval support and mass caps. | [Report](ProtectedMixing.md) |
| [InverseMemory](Checked/InverseMemory.lean) | 19 | Inverse bit costs, affine differences, rank and overlap algebra. | [Report](InverseMemory.md) |
| [ForwardSurvival](Checked/ForwardSurvival.lean) | 19 | Seed arithmetic, prefix exponents, weight and contrast comparisons. | [Report](ForwardSurvival.md) |
| [SpectralSurvival](Checked/SpectralSurvival.lean) | 20 | Energy identities, balanced counts, intersections and entropy budgets. | [Report](SpectralSurvival.md) |
| [BinaryPolarization](Checked/BinaryPolarization.lean) | 18 | Height inequalities, rail counts, inverse cuts and overlap calculations. | [Report](BinaryPolarization.md) |
| [PhasePackets](Checked/PhasePackets.lean) | 20 | Lift spacing, exchange constants, rotation estimates and mass comparisons. | [Report](PhasePackets.md) |
| [RenewalProtection](Checked/RenewalProtection.lean) | 18 | Parent check through 2,047, conditional choices, telescoping and exception budgets. | [Report](RenewalProtection.md) |
| [PhysicalShield](Checked/PhysicalShield.lean) | 15 | Parity records, peak budget, overflow bound and signed comparisons. | [Report](PhysicalShield.md) |

[Session 016](../Sessions/016.md) identifies the separate finite checks. The analytic proofs, optimization over arbitrary spaces, exhaustive induction below $2^{31}$ and interval summations are outside these Lean statements. The [first-hit certificate](../Certificates/ch15_shield.py) uses NumPy when available. It also has a slower standard-library path. Formal coverage remains partial.

## Chapter 16 · 13 December 2026

[The geometry of arithmetic volumes](../Chapters/CH16.md) adds eight units with 119 checked theorems. Each result quotes an excerpt from the indicated unit. The reports give compiler output and file digests.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [AddressCounts](Checked/AddressCounts.lean) | 12 | Fibre bounds, a box histogram, periods, unions and intersection arithmetic. | [Report](AddressCounts.md) |
| [ConductorCost](Checked/ConductorCost.lean) | 13 | Orders, small Fourier costs, integer balancing and the signed cycle example. | [Report](ConductorCost.md) |
| [RadixTiling](Checked/RadixTiling.lean) | 13 | Period reduction, unique reconstruction, products and a cost comparison. | [Report](RadixTiling.md) |
| [DirectionalGaps](Checked/DirectionalGaps.lean) | 17 | Cyclic spacing, coverage thresholds and arithmetic of unit directions. | [Report](DirectionalGaps.md) |
| [AffineFibres](Checked/AffineFibres.lean) | 15 | Character sums, lifts, integer deficits and an extremal slice. | [Report](AffineFibres.md) |
| [DivisorVolume](Checked/DivisorVolume.lean) | 15 | Exponent clipping, scaled cancellation, unit counts and total variation. | [Report](DivisorVolume.md) |
| [BakerVolume](Checked/BakerVolume.lean) | 17 | Legal progressions, phase quotas, cyclic loads and reached pairs. | [Report](BakerVolume.md) |
| [RecursiveVolume](Checked/RecursiveVolume.lean) | 17 | Legality guards, branch loss, distinct digits and the two-level threshold. | [Report](RecursiveVolume.md) |

The full counting, Fourier, optimization, divisor and recursive arguments are in the written proofs. Formal coverage is partial. [Session 017](../Sessions/017.md) records the separate finite calculations.

## Chapter 17 · 13 December 2026

[The multiscale boundary tensor](../Chapters/CH17.md) adds eight units with 121 checked theorems. Each manuscript claim includes one excerpt from its unit.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [BoundaryTensor](Checked/BoundaryTensor.lean) | 12 | Fibre inequalities, divisor inversion, integer cuts and balancing. | [Report](BoundaryTensor.md) |
| [BoundaryTransport](Checked/BoundaryTransport.lean) | 16 | Hidden input, cross terms, clipped optimizers and the ACV threshold. | [Report](BoundaryTransport.md) |
| [RailGram](Checked/RailGram.lean) | 12 | Signed overlaps, the floor indicator and the cyclic second difference. | [Report](RailGram.md) |
| [CubeBoundary](Checked/CubeBoundary.lean) | 19 | Order averages, dilations, prime minima and the six-cell game. | [Report](CubeBoundary.md) |
| [MirrorChoice](Checked/MirrorChoice.lean) | 15 | Pair sums, refinement gains, variance and optimal rail positions. | [Report](MirrorChoice.md) |
| [SpiralBoundary](Checked/SpiralBoundary.lean) | 14 | Affine cycles, temporal orders and the nested prefix bound. | [Report](SpiralBoundary.md) |
| [PascalBoundary](Checked/PascalBoundary.lean) | 18 | Wait rotations, sibling errors, strict lifts and blocked steps. | [Report](PascalBoundary.md) |
| [JointPlacement](Checked/JointPlacement.lean) | 15 | Squared norms, incompatible phases, counting and the rail bound. | [Report](JointPlacement.md) |

The written arguments establish the general results. The [finite checks](../Sessions/018.md) exercise a separate set of cases. Formal coverage is partial.

## Chapter 18 · Integrated CCT and arithmetic volume rigidity

[Chapter 18](../Chapters/CH18.md) adds eight units and 109 checked components. [Session 019](../Sessions/019.md) separates these components from the written arguments and the independent computations.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [MaskPrice](Checked/MaskPrice.lean) | 17 | Signed variation, prices and binary mask recurrences | [Report](MaskPrice.md) |
| [CutPrimitive](Checked/CutPrimitive.lean) | 12 | Staircase errors, cut differences and endpoint tests | [Report](CutPrimitive.md) |
| [BirthSpin](Checked/BirthSpin.lean) | 17 | Entrance ticks, signed averages and the elementary floor sieve | [Report](BirthSpin.md) |
| [ZeroSector](Checked/ZeroSector.lean) | 15 | Two-clock separation, deletion margins and scaled identities | [Report](ZeroSector.md) |
| [TupleVolume](Checked/TupleVolume.lean) | 14 | Distinct draws, tuple costs and balance | [Report](TupleVolume.md) |
| [WaveVolume](Checked/WaveVolume.lean) | 11 | Differences, box powers and angular examples | [Report](WaveVolume.md) |
| [DigitVolume](Checked/DigitVolume.lean) | 11 | Tick counts, zero faces and digit phases | [Report](DigitVolume.md) |
| [PhaseRigidity](Checked/PhaseRigidity.lean) | 12 | Shifted scores, active tests and extremizers | [Report](PhaseRigidity.md) |

## Chapter 19 · The grand cooperation of symmetries

[Chapter 19](../Chapters/CH19.md) adds eight units and 116 checked components. [Session 020](../Sessions/020.md) separates these components from the written arguments and the independent computations.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [PacketCover](Checked/PacketCover.lean) | 16 | Capacity identities, prices, whole votes and layer costs | [Report](PacketCover.md) |
| [SiblingFibres](Checked/SiblingFibres.lean) | 15 | Positive lifts, translated fibres, end cuts and complement bounds | [Report](SiblingFibres.md) |
| [ExchangeShells](Checked/ExchangeShells.lean) | 12 | Paired seats, corners, shell and layer identities | [Report](ExchangeShells.md) |
| [PhysicalBoxes](Checked/PhysicalBoxes.lean) | 15 | Prefix products, mixed drops and deletion comparisons | [Report](PhysicalBoxes.md) |
| [PacketCuts](Checked/PacketCuts.lean) | 12 | Folded differences, period prices and conditional counts | [Report](PacketCuts.md) |
| [FertileBlocks](Checked/FertileBlocks.lean) | 15 | Legal budgets, leaf costs and physical quotas | [Report](FertileBlocks.md) |
| [SiblingEntropy](Checked/SiblingEntropy.lean) | 19 | Offset identities, lifted digits and integer bounds | [Report](SiblingEntropy.md) |
| [GrandCooperation](Checked/GrandCooperation.lean) | 12 | Pair switches, threshold counts and signed spin identities | [Report](GrandCooperation.md) |

## Chapter 20 · The Legendre window

[Chapter 20](../Chapters/CH20.md) adds eight units and 108 checked components. [Session 021](../Sessions/021.md) separates these components from the written arguments and the independent computations.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [LegendrePairs](Checked/LegendrePairs.lean) | 13 | Visit counts, slices and interpolation costs | [Report](LegendrePairs.md) |
| [ConductorLaw](Checked/ConductorLaw.lean) | 13 | Conductor inversion, grouped energy and product counts | [Report](ConductorLaw.md) |
| [LegendreMirrors](Checked/LegendreMirrors.lean) | 14 | Rounded overlap, parity and joint signs | [Report](LegendreMirrors.md) |
| [FixedRows](Checked/FixedRows.lean) | 16 | Turn sums, extrema and prime row comparisons | [Report](FixedRows.md) |
| [JointAngles](Checked/JointAngles.lean) | 13 | Spacing, rank identities and angular correlations | [Report](JointAngles.md) |
| [LegendreSieve](Checked/LegendreSieve.lean) | 16 | Survival counts and inclusion-exclusion identities | [Report](LegendreSieve.md) |
| [LegendreCurrent](Checked/LegendreCurrent.lean) | 12 | Run endpoints, spin signs and mean shifts | [Report](LegendreCurrent.md) |
| [LegendreSectors](Checked/LegendreSectors.lean) | 11 | Sieve arithmetic, grid spacing, merges and deletion costs | [Report](LegendreSectors.md) |

## Chapter 7 · Grafting · 13 December 2026

[GraftLaw](GraftLaw.md) checks fourteen component theorems on affine displacements, successive returns and shifts. [GraftColour](GraftColour.md) checks ten concerning the opening fork, the returning A card and the cleared arithmetic of the signed correlations. The seven excerpts in [Chapter 7](../Chapters/CH07.md) also use [Exchange](Exchange.md). The full combinatorial and spectral arguments are written proofs.

## Chapter 21 · The general short-window theorem

[Chapter 21](../Chapters/CH21.md) adds eight units and 113 checked components. [Session 022](../Sessions/022.md) separates these components from the written arguments and the independent computations.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [WindowProjection](Checked/WindowProjection.lean) | 14 | Mask counts, replacement errors and threshold comparisons | [Report](WindowProjection.md) |
| [WindowSpectrum](Checked/WindowSpectrum.lean) | 14 | Support energies, atom bounds and finite ties | [Report](WindowSpectrum.md) |
| [WindowSectors](Checked/WindowSectors.lean) | 14 | Affine overlaps, grid interpolation and mixed cuts | [Report](WindowSectors.md) |
| [WindowRows](Checked/WindowRows.lean) | 14 | Frequency spacing, prime pairs and triangular sums | [Report](WindowRows.md) |
| [WindowInteractions](Checked/WindowInteractions.lean) | 14 | Block truncations, products and missing patterns | [Report](WindowInteractions.md) |
| [WindowDirections](Checked/WindowDirections.lean) | 16 | Waiting budgets, conditional counts and switch arithmetic | [Report](WindowDirections.md) |
| [WindowTransition](Checked/WindowTransition.lean) | 13 | Tent identities, shifts, minor arc costs and the threshold comparison | [Report](WindowTransition.md) |
| [WindowPlacement](Checked/WindowPlacement.lean) | 14 | Range errors, covariance, inverse-stride rounding and product bounds | [Report](WindowPlacement.md) |

## Chapter 22 · Taboo spectra and collective arithmetic observables

[Chapter 22](../Chapters/CH22.md) adds eight units and 125 checked components. [Session 023](../Sessions/023.md) separates these components from the written arguments and the independent computations.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [TabooMoments](Checked/TabooMoments.lean) | 16 | Joint counts, repeated visits, spans and moment identities | [Report](TabooMoments.md) |
| [TabooPhases](Checked/TabooPhases.lean) | 16 | Character products, phase ratios and sampling costs | [Report](TabooPhases.md) |
| [TabooVariance](Checked/TabooVariance.lean) | 16 | Projection errors, divisor mixtures and profile comparisons | [Report](TabooVariance.md) |
| [TabooBlocks](Checked/TabooBlocks.lean) | 14 | Alternating brackets, tree weights and conditioning | [Report](TabooBlocks.md) |
| [TabooRough](Checked/TabooRough.lean) | 15 | Prime factor counts, delay identities and signed extremes | [Report](TabooRough.md) |
| [TabooPoisson](Checked/TabooPoisson.lean) | 15 | Independent thinning, moment comparisons and gap counts | [Report](TabooPoisson.md) |
| [TabooExtremes](Checked/TabooExtremes.lean) | 15 | Missing patterns and the product threshold | [Report](TabooExtremes.md) |
| [TabooRigidity](Checked/TabooRigidity.lean) | 18 | Local inversion, direction factors and the rounding test | [Report](TabooRigidity.md) |

## Chapter 23 · The master theorem of arithmetic Haarness

[Chapter 23](../Chapters/CH23.md) adds eight units and 109 checked components. [Session 024](../Sessions/024.md) separates these components from the written arguments and the independent computations.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [MasterPrecision](Checked/MasterPrecision.lean) | 14 | Centred scores, support comparisons, precision and hidden yields | [Report](MasterPrecision.md) |
| [MasterWindows](Checked/MasterWindows.lean) | 12 | Weighted segments, progression envelopes and sharp cuts | [Report](MasterWindows.md) |
| [MasterBoxes](Checked/MasterBoxes.lean) | 15 | Side contamination and costs of redundant cancellation | [Report](MasterBoxes.md) |
| [MasterFibres](Checked/MasterFibres.lean) | 13 | Conditional counts and discrete row budgets | [Report](MasterFibres.md) |
| [MasterWeights](Checked/MasterWeights.lean) | 14 | Moment tests, polynomial cancellation and fixed legal cuts | [Report](MasterWeights.md) |
| [MasterLegal](Checked/MasterLegal.lean) | 14 | Cumulative trit ceilings, averages and finite waits | [Report](MasterLegal.md) |
| [MasterObservers](Checked/MasterObservers.lean) | 12 | Repeated readings and unit-grid separation | [Report](MasterObservers.md) |
| [MasterEnvelopes](Checked/MasterEnvelopes.lean) | 15 | Shared prices, whole batches and complementary averages | [Report](MasterEnvelopes.md) |

### The de Finetti Angle

[Session 025.2](../Sessions/025.2.md) adds five units and 56 checked components for [Chapter 23, Part I](../Chapters/CH23.md#de-finetti-angle). The finite identities support the written proofs. The analytic estimates and limits are outside the formal coverage.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [DeFinettiPrices](Checked/DeFinettiPrices.lean) | 16 | Coherence, histories, middle squares, majorities and affinities | [Report](DeFinettiPrices.md) |
| [OrderedPrices](Checked/OrderedPrices.lean) | 8 | Block gain, reflections and two end losses | [Report](OrderedPrices.md) |
| [FinitePrices](Checked/FinitePrices.lean) | 8 | Sampling distinct primes, extension obstruction and count comparisons | [Report](FinitePrices.md) |
| [LegendrePrices](Checked/LegendrePrices.lean) | 16 | Energy bounds, sign overlap, interpolation and convexity of word prices | [Report](LegendrePrices.md) |
| [PredictionBudget](Checked/PredictionBudget.lean) | 8 | Conditional means, variance conservation and finite sums | [Report](PredictionBudget.md) |
| [EntropyStirring](Checked/EntropyStirring.lean) | 17 | Rounding, prime products, kernel bounds, second moments and tilted prices in [Part J](../Chapters/CH23.md#entropy-and-stirring) | [Report](EntropyStirring.md) |
| [PublicClocks](Checked/PublicClocks.lean) | 19 | Finite calculations for selection, changes of scale, boundary tiles and staking in [Part K](../Chapters/CH23.md#public-prime-clocks) | [Report](PublicClocks.md) |
| [Parking](Checked/Parking.lean) | 19 | Fibre counts, digit factors, information overlaps and phase deletions in [Part L](../Chapters/CH23.md#maxwells-demon) | [Report](Parking.md) |
| [DiagonalRead](Checked/DiagonalRead.lean) | 20 | Marker digits, reversible record capacities, forward and reverse defects, lift counts and matrix estimates in [Part M](../Chapters/CH23.md#goedel-diagonal) | [Report](DiagonalRead.md) |
| [MersenneTransport](Checked/MersenneTransport.lean) | 26 | Exponent transport, affine lifts, mirror identities, cofactor tests and variation in [Part N](../Chapters/CH23.md#mersenne-transform) | [Report](MersenneTransport.md) |
| [VolumeSynergy](Checked/VolumeSynergy.lean) | 25 | Tree losses, mixed boundaries, diagonal phase constraints and orbit prices in [Part O](../Chapters/CH23.md#mixing-audit) | [Report](VolumeSynergy.md) |
| [ChineseOvershoot](Checked/ChineseOvershoot.lean) | 22 | Peano boundary, exponential prefix, face parity, coefficient inequalities and resonance in [Part P](../Chapters/CH23.md#chinese-overshoot) | [Report](ChineseOvershoot.md) |

## Session 024.1

[PhaseProduct](PhaseProduct.md) verifies the joint Pascal count, leading quotient and common binary height identities with the [standalone file](Checked/PhaseProduct.lean).

## Chapter 24 · Applications, exact limits and research frontier

[Chapter 24](../Chapters/CH24.md) adds eight units and 109 checked components. [Session 025](../Sessions/025.md) separates these components from the written arguments and the independent computations.

| Unit | Theorems | Checked components | Record |
|---|---:|---|---|
| [FrontierRecovery](Checked/FrontierRecovery.lean) | 12 | Sparse support, binary squares, interval lifts and the example on 385 | [Report](FrontierRecovery.md) |
| [FrontierPrimes](Checked/FrontierPrimes.lean) | 14 | Endpoint subtraction, sieve identities and hidden clock examples | [Report](FrontierPrimes.md) |
| [FrontierSieve](Checked/FrontierSieve.lean) | 14 | Interval scores, boundary caps, variance and deletion | [Report](FrontierSieve.md) |
| [FrontierRigidity](Checked/FrontierRigidity.lean) | 15 | Binary rotations, complexity counts and simplex errors | [Report](FrontierRigidity.md) |
| [FrontierDynamics](Checked/FrontierDynamics.lean) | 14 | Multiplicities, fixed roots, fibre loss and explicit tables | [Report](FrontierDynamics.md) |
| [FrontierPhases](Checked/FrontierPhases.lean) | 14 | Legal budgets and finite phase counts | [Report](FrontierPhases.md) |
| [FrontierHurwitz](Checked/FrontierHurwitz.lean) | 14 | Physical mass inequalities and finite trit tests | [Report](FrontierHurwitz.md) |
| [FrontierDetection](Checked/FrontierDetection.lean) | 12 | Signed cancellation, root comparison and late arrival | [Report](FrontierDetection.md) |
