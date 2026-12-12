# Primorial Theory · Proof audit

**Baseline · 12 December 2026**

This is a review of scope, hypotheses and dependencies. No complete source proof has been promoted to a new manuscript theorem at initialization. The [theorem ledger](THEOREM_LEDGER.md) tracks claims. [Shared notation](Foundations/NOTATION.md) records conventions. The [roadmap](ROADMAP.md) fixes the questions to be studied.

## Evidence and decisions

ARC §12 sets the programme approved in §13. The earlier outlines in §§03 and 06 have historical value. Preserve their mathematics. ARC §§01–02 reconstruct the first two replies. Later replies use normalized formatting, and the archive figures are reconstructions. Check earlier numbered claims against the actual compendia. An embedded copy, such as VX in PFM Appendix B, supplies a second locator for the same material.

Use a separate record for each claim that can change status independently.

| Evidence | Decision at intake | Evidence needed for promotion |
|---|---|---|
| Source statement or supplied proof | Retain its exact scope and original attribution | Trace each step and prerequisite, including hidden domain restrictions |
| Conditional deduction | Carry the hypothesis into every use | Discharge the hypothesis or keep it in the conclusion’s statement |
| Research target or conjecture | Open | Supply a full argument covering the specified population and quantifiers |
| Finite certificate or numerical experiment | Restricted to its inputs and precision | Reproduce it with recorded parameters and error bounds. A generalization needs its own argument |
| Lean example or fragment | Check its own declaration separately | Record the file, toolchain, dependencies, command, result and any assumptions or unfinished declarations |

A proof may be complete relative to explicit classical inputs. Name each input and identify where it is used. A successful Lean run applies only to the declarations actually checked. Preserve any superseded claim, its correction and the list of affected dependents.

## Priority findings

### CCT · CH05, CH06, CH12, CH14, CH18–CH23

**Open quantitative claim.** ARC §07, parts 2–3, proposes angular discrepancy of order \(n^{-1/48}\) for every sufficiently large integer. ARC §08, part 1, proposes a uniform bound over prime prefixes. Keep their proof obligations separate. The CRT divisibility argument in §07, part 1, controls pegging to a fixed residue when \(n-a\ne0\). A bias involving many different residues needs a separate estimate.

- **Endpoints.** ARC §07 uses primes \(q<\sqrt n\). ARC §12, prompt 05, uses \(q\le\sqrt n\). At a prime square the second convention includes one extra zero. Record the convention in the numerator and denominator. Handle empty spectra and small divisors explicitly. ARC §08 defines spin on odd primes only. Separate 2 and its half-turn, and count neutral zeroes.
- **Analytic argument.** Check the truncated Möbius–von Mangoldt convolution with its cutoff and small terms. Track product constraints, shortened dyadic intervals, floor conventions, coefficient divisor bounds and logarithmic losses. Derive the bilinear inequality after Cauchy–Schwarz and differencing, including the diagonal, the shift range and the moving endpoints. Establish uniform second-derivative estimates across the stated frequency range. Account for prime powers, partial summation, discarded small primes, normalization by prime count and the Erdős–Turán truncation.
- **Prefix strength.** Test uniformity in both endpoints. The denominator for a spin prefix is the size of the **whole** relative spectrum. A short band formed by subtraction inherits an absolute count error. A relative discrepancy inside that band needs division by its own size. The angular-sector version needs uniform sector estimates, beyond the signed-spin estimate.
- **Dependent statements.** Keep ARC §08, parts 4–6, conditional wherever they use the rate. This includes the horizontal side of the double-boundary bound, the amplitude of the horizontal primitive and the divisor-cube average. Track the finite summation identity, vertical cycle estimate and discrete curl separately. Check oriented edges, band counts, column intervals and the correction from a discrete clock to continuous angular measure.

### Weighted cancellation · CH06, CH14, CH17, CH19

**Hypothesis to tighten.** GEN P31 uses the bound of one on every prefix’s absolute count error for each residue. A repeated permutation of all \(Q\) cells supplies this bound. Equal frequencies over an arbitrary longer period do not suffice. For example, repeat \(00001111\) modulo 2 and give the first four terms weight one each. The observed zero mass is 4, its uniform target is 2 and the error is 2. Require the precise cycle condition or a separately bounded prefix error. In several dimensions record the actual product structure, mixed differences and boundary terms.

**Exponent change.** DIA L40–L42 give hypotheses on independent switches, additive endpoint increments and nonzero ternary phase shifts. L42 treats general \(s>0\). DIA L43 and L45 specialize the physical estimates to \(s=3/2\). ARC §01 applies an extension at \(s=9/8\). Keep its exponent calculation and eligibility of the constructed family explicit before importing it. Preserve the historical specialization. A bound for the constructed family needs a coverage or residual estimate to control a larger population.

### Arithmetic populations · CH01–CH04, CH13, CH16–CH23

| Source | Check before use |
|---|---|
| ARC §§03–06, GEN P01–P06, ISO r37–r39 | Separate the first-digit matrix, prime powers and the full profinite limit. A split into \(r\) daughters holds for both new and existing factors. CRT independence and a permutation by multiplication by \(r\) require the appropriate coprimality. The exact daughter remainder in §06 uses consecutive quotient indices. |
| ARC §§03–04, 09 | Specify Fourier normalization, exact character support, the constant term and empty fibres. A mean square over one support, an average over all characters and a maximum over characters answer different questions. Joint directional symmetry defects differ from marginal discrepancies. Reflection through zero is trivial modulo 2. Additive spin and the Legendre-symbol orientation have different definitions. |
| GEN P01, P04–P05, P28–P29 | For a progression of step \(d\) modulo \(Q\), record \(\gcd(d,Q)\). A nonunit step stays in a coset. Complete parameter boxes have equal-sized fibres on their image. For truncated boxes count multiplicity, prove injectivity if needed and check the mass of any conditioned slice. |
| ARC §§03, 08, 12, GEN P10, ISO r42 | For \(1\le L\le P\), a consecutive interval has full joint TV \(1-L/P\). In \((p,p^2]\) the zero-taboo count is \(\pi(p^2)-\pi(p)\). Its ratio to the equilibrium prediction tends to \(e^\gamma/2\) using the prime number theorem and Mertens’ product theorem. Test absolute and relative errors separately. Distinguish the fixed cutoff \(p\) from each row’s moving cutoff. |
| ARC §12, prompts 18–23 | Rigidity for arbitrary volumes and the grand cooperation theorem remain targets. Specify which observable is bounded. Exhibit the packets in the actual volume, account for overlaps and uncovered mass, and control the total signed boundary. Choosing only positive-spin cells demonstrates why geometry matters. |

### Legal transport and enumeration · CH03, CH06–CH09, CH15–CH16, CH19, CH24

- **Cylinders and ancestry.** ARC §05, DIA L01–L04, GEN P11–P15, P18–P19, ISO r32–r36. State the carrier, pairwise coprime input radices and carrier coprimality. Check prefix integrality, positivity and any extra domain restrictions. Require unit multipliers on residual coordinates. The clock of GEN P12 assumes \(B\equiv1\pmod q\) at each input prime and \(B\equiv1\pmod4\) if 2 is an input prime. A unique ancestry code needs decodable output signatures.
- **Counting convention.** DIA L01, VX §§3–5, PFM L01–L09, L20–L23. Delete the root loop \(C(1)=1\) for reduced addresses. Establish the cycle-free hypothesis elsewhere or count addresses with multiplicity. Distinguish total X-depth, pure runs, terminal V-closure, exact budgets and ceilings. Keep phase averages separate from counts for a fixed root. PFM L04 reserves \(3^{r+1}\) V-actions at fixed precision \(r\) and gives a lower bound for births. ARC §11’s alternating SG run comparison uses positive \(t\) for \(V^t(1)\).
- **Measures and occupation.** ARC §03, part VIII, GEN P14–P17, P19–P20, P26–P29, P32. The Jacobian \(D/b^e\) weights a particular ensemble. Check suffix partition, sufficient preparation, total mass before and after normalization, and multiplicities. Keep multiplier and physical height distinct and allow returns from above a terminal ceiling. Finite phase steering and the decreasing-parent example in P14 do not prove numerical universality for original ACV. P17 explicitly assumes it.

### Arithmodynamics and Hurwitz limits · CH10–CH15, CH24

- ARC §§08–10 give discrete identities. For each Noetherian or thermodynamic assertion, specify the symmetry, state, operation and exact identity. Record the population held fixed under refinement. Shannon entropy, normalized entropy, relative entropy, coordinate TV, joint TV, angular discrepancy and physical mass require individual definitions. A permutation preserves entropy. Coordinate averaging has a separate entropy-production identity. Check convergence before summing infinite path families or differentiating a partition function.
- GEN P21–P24, P32 and ISO r20–r22, r27 and its audit distinguish prepared forward sampling, the stationary inverse law and raw height sections. The corrected inverse marginal in original A, B, C order is \((11,2,8)/21\). Preserve GEN P28’s corrected order \(\operatorname{ord}_{109}(4)=18\). Absolute balanced capacity is monotone under nested growth. Normalized discrepancy needs additional control. A fixed-X section may concentrate in its binary coordinate.
- VX §§7–10, PFM L24–L26 and its audit distinguish reached, ambient and residual histograms. Preserve the physical weight \((3x+1)^{-9/8}\), including affine corrections. A positive bounded increasing mass yields a limit. Identifying that limit needs further evidence. PFM L24 requires a recurrent uniform strict margin with its stated initial coverage. The six-renewal certificate in L26 applies to its specified starting population. Repetition and extrapolation from finite truncations require independent justification.

## Review history

| Date | Scope | Action | Effect |
|---|---|---|---|
| 2026-12-12 | Initialization | Reviewed ARC §A and source qualifications, sampled definitions and compared hypotheses | Recorded the CCT endpoint discrepancy, GEN P31 prefix condition, weight specializations and conditional dependencies. No research chapter signed off. |

Append a dated row for each review. Include claim ID, source locator, exact assumptions, proof location, evidence, decision, corrected version if any and affected downstream IDs. Resolve conflicts in the manuscript while preserving the original source text.

## Verification evidence · 12 December 2026

For GEN.P01 and ISO.R38, [Boundary.lean](Lean/Checked/Boundary.lean) checks a scaled error identity assuming balanced counts, the quadratic upper bound and one permutation modulo 15. The [finite census](Certificates/boundary.py) independently counts residues for divisors of 30. The [verification record](Lean/README.md) gives the toolchain, axioms, counts and exclusions. These checks do not certify the full optimality theorem. The 150 imported blocks retain their proposed status.

## Session 001 · Chapter 1 · 12 December 2026

**Reviewer** — Codex. The 13 entries below have full mathematical proofs in [Chapter 1](Chapters/CH01.md). Compiler evidence is **partial** for every entry. The [claim register](Ledger/claims.json) records the source passages, direct dependencies, figures, checked units and finite certificates. No prior claim was replaced. Earlier source labels retain their intake status.

The common inputs are Euclidean division, Bézout's identity, unique factorization, finite sums and elementary linear algebra. The analytic arguments use the derivative of the logarithm, ordinary interval length, countable subadditivity and uniqueness of a probability on a generating algebra. Finite character orthogonality, the needed valuation formula and the dimension bounds are derived in the chapter.

| Claim | Scope checked | Decisive step or restriction |
|---|---|---|
| CH01.LEM001 | Positive integer resolutions. Any factor r ≥ 2 for the split. Prime r for the next-digit interpretation. | Constructed both inverses, including level 1. The factorial chain gives the probability on all cylinder levels. Density of the ordinary integers does not imply surjectivity. |
| CH01.LEM002 | Independent unit-affine maps of the CRT factors. Fixed mirror parameter for composition, compatible parameters across levels. | Checked the idempotents, successor, involutions and reduction. The sign action at modulus 2 has a kernel. No sample invariance is assumed. |
| CH01.THM001 | A single finite list with fixed nonnegative weights of positive total at D and Dr. D ≥ 1 and r ≥ 2. | Squared deviations split orthogonally. Checked the KL equality case on the support, the cancellation formula for TV and the entropy convention on empty cells. Normalized Haarness has its own sign test. |
| CH01.LEM003 | The fixed law of THM001. The row-length formula requires an equally weighted nonempty interval. | Derived both groupings by finite character orthogonality. Pullback multiplies indices by r. Restriction groups indices modulo D. The shorter-interval identity uses r dividing L. |
| CH01.LEM004 | Fine and coarse permutations commute with reduction. The same signed array is pushed forward by summing. | Checked the cocycle sign, fibre orthogonality, and the factor 4 with an attaining swap at modulus 2. A progression telescopes with the outgoing endpoint positive. |
| CH01.PROP001 | L ≥ 1 visits of weight 1. Integral offset and step, including step 0. Prime r for the two daughter cases. | The period is D/gcd(d,D). Recomputed TV against the entire quotient, retaining inaccessible cells. The complete-period optimality argument uses integer counts. |
| CH01.PROP002 | Finite integral parameter box with positive side lengths, each tuple weighted equally and all collisions retained. | Factored the transform and telescoped opposite faces. A kernel difference must be integral and realizable inside the box. Full parameter periods give uniformity on the image coset. |
| CH01.THM002 | Q ≥ 1. Pairwise coprime axes of size at least 2. Fixed nonnegative weights, W > 0. Integer weights for the lower bound. Unit step modulo the top and weight 1 for (5). | Independent derivations via characters and corner differences agree, including axes dividing Q. The induction counts unequal slice pairs. A single excess visit attains the bound. Tables contain raw weights, so the coefficient is Q/W². |
| CH01.COR001 | The uniform parameter box of PROP002 and the coprime axes of THM002. | A nontrivial geometric factor must close for each relevant conductor. In the collision example the parity counts are 4 and 2, giving mixed energy 2/9. |
| CH01.THM003 | Q ≥ 1, coprime r,s ≥ 2. Fixed weighted law for the information identity. Equal weights, L ≥ 1 and step coprime to Qrs for (7). | Checked empty and singleton parents, adjacent sizes and uniformity forced by the integer margins. The scalar B inequality also holds for overlapping factors. The CRT and information conclusions use coprimality. |
| CH01.THM004 | Chronological integral affine words. Fixed carrier coprime to each of the pairwise coprime input radices. Same transported weights and any residual modulus R ≥ 1. | Verified the reverse divisibility step, the shift in the free coordinate and the output-to-input Haar ratio D/M. The full bijection uses DR and MR. The raw output modulo R can lose phases if M is a nonunit. |
| CH01.LEM005 | Integral root and word as in THM004. B a positive power of the carrier, 1 modulo each input prime and 1 modulo 4 when 2 occurs. Resolutions supported on input primes. | Expanded the geometric sum including the dyadic case. The launch spacing cancels the denominator valuation. The Lean clock treats AC from u = 1 for all times. This counts phases, with no numerical height bound. |
| CH01.PROP003 | Formal ACV actions in u, without pruning. A fixed sequence of finite nonnegative waits for the ternary set. Standard 3-adic distance. | Verified reverse order, one-bit rejection, the empty word, exact and overshooting depths. The cylinder cover and the fair binary measure give matching dimensions. No claim concerns the union over schedules. |

**Consequences for later uses.** The factorization and cancellation criteria apply to a fixed population. A new endpoint weighting, a new numerical window, deletion of a loop, and removal of multiplicities each change that population. Neither the finite phase laws nor the diagnostic at p = 5 supplies an asymptotic estimate for primes or a reachability proof.

**Evidence.** [The compiler records](Lean/README.md) give the pinned Lean version, file hashes, axiom reports and precise scope. [Session 001](Sessions/001.md) gives the finite checks. The two independent formulae for the mixed energy and the count test for entropy were compared on the same square of resolutions. The register assigns no mathematical status on the strength of a numerical test.

## Session 002 · Chapter 2 · 12 December 2026

**Reviewer** — Codex. The 13 entries below have written proofs in [Chapter 2](Chapters/CH02.md). Each is partially formalized. The [claim register](Ledger/claims.json) lists direct proof dependencies separately from sources. The archive's odd-factor inequality in ARC §03 has been sharpened with an exact count. The cycle identity, conductor calculation and Legendre-window proportion are derived here. No historical priority claim is implied.

The common inputs are the arithmetic and finite Fourier identities of Chapter 1, finite-dimensional orthogonality, elementary binomial counting and absolutely convergent geometric series. The chapter derives the needed prime-count bound and the divisor inversion argument. The full mirror, the local midpoint mirror and the projected law have separate roles.

| Claim | Scope checked | Decision |
|---|---|---|
| CH02.LEM001 | All divisors of a fixed positive integer. Faces have consecutive exponents on the free axes. | Counted every translated cube, including vertices. Reversal of exponents gives a lattice complement only at a unitary divisor. |
| CH02.LEM002 | Arbitrary positive Q and R, integer c. Images live at the least common multiple. | Reduced the two congruences by the shared gcd. Uniqueness at the product requires coprimality. Shared digits restrict the domain unless the common modulus divides both 2 and c. |
| CH02.THM001 | Complete prime-power factors of N. Translations and independent sign changes. Complex span for the matrix algebra. | The sign kernel is trivial on all axes of size greater than 2. A midpoint with odd parameter switches the binary axis. Frequency orbits determine the operator blocks. |
| CH02.LEM003 | Fixed weighted law. The conditional formula assumes an invariant selected marginal. Equality of complementary defects assumes full symmetry. | Verified both by disintegration and complementary action. Monotonicity holds along refinement of the held coordinates with fixed reflected axes. |
| CH02.THM002 | Unit weights on L consecutive integers. N = QR with Q and R coprime. Reflect through the window midpoint. | Adjacent histogram counts make the absolute and squared differences agree. The diamond counts ordered pairs. Complete periods cancel, and complementing preserves the loss numerator. |
| CH02.COR001 | The interval of THM002. The fixed-point count uses all Q. The estimate against 1 − 1/Q assumes odd Q and L ≤ R. | Grouped partner pairs by held-coordinate spacing. The residual partial block has at most one fixed point. Even moduli were considered separately. |
| CH02.THM003 | The interval of THM002, including singleton factors and lengths spanning multiple periods. | Translate intersections force the slope to be ±1 at a nondegenerate invariant interval. Full separation uses the least odd cost at original length L. Maximal folded loss uses h. |
| CH02.PROP001 | Integer steps including 0. Uniform visits to the progression or parameter box. Compare arbitrary weights under the same mirror. | Reduced the period separately on the two factors. The parameter box bound uses independence and contraction of convolution. Collisions keep their multiplicities. |
| CH02.COR002 | Integer p ≥ 2. Uniform visits to (p,p²] and uniform choice among all 2^π(p) reflected subsets. | Paired the two orientations by their unique odd divisor. The central binomial coefficient bound proves convergence without a prime distribution assumption. This counts mirrors, not primes in the window. |
| CH02.THM004 | One complete period of lengths, moving midpoint, fixed coprime factors. Sum L times TV. | Derived the pair series including parity. Periodicity removes the simple pole. The pooled loss differs from an equal-length average of the TV distances. |
| CH02.LEM004 | Counting inner product, complete prime-power axes, fixed centre within each decomposition. | Verified commutation and orthogonality. A factor at precision 2 contributes only the sign determined by c. Full symmetry excludes every odd-cardinality parity set. |
| CH02.THM005 | Raw visit histograms for all lengths 1 to N, matching midpoint at every length. Unit steps. Exact conductor d > 1 dividing N. | The norm changes by n/N under averaging to level n. The N/n periods cancel this factor. Divisor recovery and the two endpoint contributions give equal totals for all even subsets, including the empty subset. |
| CH02.PROP002 | Pure A/C patterns on the complete unpruned V-clock from 1, chronological actions, complete launch periods. | Checked the change of sign from u to the odd coordinate x. Faces specify different launch cells. The CA class is time 3 modulo 9. The conclusion concerns phases with uniform labelled visits. |

**Verification.** [The compiler records](Lean/README.md) detail scope, hashes, compiler version and axiom lists. [Session 002](Sessions/002.md) records independent counts. Coverage includes integer characterizations of the diamond, the Legendre criterion, general mirror parity splitting and the endpoint transform. The generating functions, real projection identities, interval rigidity proof and limiting argument are mathematical proofs in the chapter.

**Downstream use.** Equation (15) sums over all window lengths with their own midpoint and raw weights. A single fixed histogram need not divide its energy equally. The limit in (11) ranges over mirror choices and does not estimate the number of primes in the interval. The ACV comparison counts labelled phases at full periods. No earlier theorem status changed.

## Session 003 · Chapter 3 · 12 December 2026

**Reviewer** — Codex. The 14 entries below have full mathematical proofs in [Chapter 3](Chapters/CH03.md). All have partial Lean coverage. The declared sources include antecedents and motivating questions. They do not certify new assertions. In particular, the local allowance argument, the growing gap through 31 and the simultaneous two-radix construction have their own proofs here.

The chapter uses elementary integer division, Bézout and CRT, finite sums, induction, the binomial theorem and monotonicity of logarithms. The finite calculations use failure guards and exact integers. The forward list to 27, both large offsets, the complete table of least choices and the period example were independently recomputed from the displayed data.

| Claim | Scope checked | Decision |
|---|---|---|
| CH03.LEM001 | Positive affine multipliers and denominators, signed integer offsets. Test each prefix for exact division. | The lcm of reduced prefix moduli determines the input period. The last equation alone can lose an earlier factor. Positivity, branch restrictions and reduction are separate. |
| CH03.THM001 | Nonempty finite family in a common integer coordinate. Distinguish free inputs, one common input and fixed roots. | The shared gcd criterion applies to entire progressions. A prescribed root also requires exact equality. Modular reconstruction uses a strict size bound. |
| CH03.PROP001 | Fixed radix at least two with leading zeros removed, or a prescribed finite mixed schedule including padding. | Division with remainder gives the unique digits. Count changes only in the fixed alphabet. Taking a minimum across every possible radix collapses the one-digit cost. |
| CH03.LEM002 | All positive odd integers. Reduced SG from 1. Count maximal constant runs. | Checked the root, coincident extrema at length one and the initial run merge on a vertical suffix. Length is one less than the binary length of the odd integer. |
| CH03.THM002 | Positive odd integers, root 1, deletion of its C loop. The first-hit formula is for nonempty reduced paths. | The three inverse classes exhaust the carrier. Exactly one C must be restored in the first block. The equivalence with a finite hit of 1 asserts no universal termination. |
| CH03.COR001 | Nonempty ACV word legal and reduced from 1, in the positive u coordinate. Lifts start at 1 modulo the full ternary modulus. | A positive offset makes U strictly smaller than the output modulus. Removing a marker bit and subtracting one uses the u to z conversion. The empty code is treated separately. |
| CH03.PROP002 | Reduced addresses for the odd targets 31 and 27. Coefficients and offsets expressed in u. | Replayed every letter and checked both integer equations, the shared prefix, offset update, peak and first-hit counts. The extra CA costs two X and three exponent bits. |
| CH03.PROP003 | Entire reduced root-1 section with at most eight V letters. Each exact row contains every possible ending. | The last V gives disjoint exhaustive rows. The kernel reports failure if any live tail exceeds its allowance. Independent layer enumeration has a distinct failure guard. No height truncation or extrapolation. |
| CH03.LEM003 | Maximal terminal powers for reached x greater than one. The Mersenne bridge is legal without a root assumption. | Stripping each letter decreases its indicated valuation by exactly one or two. The bridge gives equivalence of reachability, with no assertion of infinitely many reached Mersennes. |
| CH03.THM003 | Positive r. Compare two endpoints on one reduced path. Separately minimize over the full suffix cylinder. | Exact phase follows by cubing and factoring. A shorter binary length and r final ones force the run decrease. Cylinder minima coincide at 3 for r = 1 and have disjoint witnesses for r ≥ 2. |
| CH03.LEM004 | Positive odd input greater than one, prime to three. Every selected block ends at a unit. The table uses x modulo 81, the choice x modulo 243. | Checked 162 unit classes with six possible exponents. A lift preserves the quotient modulo 81. Summing the local inequalities cancels intermediate charges. No optimality assumption for the table. |
| CH03.THM004 | Common reduced root-1 targets. SG counts runs. ACV counts X plus one off the root. | The rule through 31 gives a genuine infinite path. The integer bound implies the logarithmic inequality with positive slope difference. The reverse ratio is not deduced. Appended tails give two sequences on which both dimensions diverge. |
| CH03.THM005 | Two fixed radix charts, h at least four. The finite distribution counts padded suffixes over one full exponent period. | Orders give exact coverage of the two allowed subgroups. The periods are coprime. Adding a period avoids spurious leading padding. The connecting A string is legal from its own input. |
| CH03.PROP004 | Odd 3-units above 1. Each block contains one X and up to two trailing V actions, ends at a unit and has exponent at most six. | Verified the exact minima by both forward and inverse transitions at every level through nine. The repeated bound uses the unit condition to restart. The value 23 is sharp within this restricted move set. |

**Verification.** [Compiler records](Lean/README.md) identify all hashes, axiom reports and scope. [Session 003](Sessions/003.md) records the independent enumerations. In particular the 162 existence checks and the nine complete vertical budget rows were evaluated in Lean. The bridge from the enumeration to all paths, the real logarithm comparison, the full general atlas and the joint digit distribution use the written proofs. The independent nine-step optimization uses exact integer computation.

**Downstream use.** Every comparison of a finite SG and ACV dimension uses an actual reached point. The pure bridge in (15) has a specified starting value. The unbounded ratio in both directions in (15) concerns binary and ternary radix runs. Equation (14) gives an additive result in the ACV-over-SG direction. These statements require neither a global Collatz hypothesis nor a probability law on endpoints. Earlier records are unchanged.
