# Chapter 25 · The questions behind the scans

## Population and coverage

This note covers the [base chapter](../../Chapters/CH25.md). Its [claim review](CH25.tsv) has 82 identifiers. All 82 have direct references among the 261 [Chapter 25 chart rows](../Charts/CH25.md). The [reading ledger](readings.tsv) records an additional 101 source lines, comprising 90 name matches, ten question matches and one logical implication. Those are occurrences in the text, including section titles, figures, proof clauses and the final tables. Some occurrences concern the same question. Their routes use 139 distinct existing chart keys. No additional uncharted problem emerged from this pass.

The location in the ledger follows the source scanner. A transition such as L1079 or L1818 can still carry the preceding result's identifier. Its chart route follows the new topic. The line number and digest distinguish such transitions. The chart numbers below have the prefix **ch25-**. References to other parts of the book serve to identify dependencies. This pass did not review the separately inserted proofs.

| Source lines | Readings | Question that determines the experiment |
| --- | ---: | --- |
| 17–551 | 7 | What is the price of a whole consecutive void, and where must the physical origin lie? |
| 552–1078 | 17 | Do a reflection, a change of slope or exclusion of the interior leave the same event? |
| 1079–1817 | 12 | Does the observer translate a whole interval, its root, or the input to a polynomial? |
| 1818–2702 | 23 | Is one varying the coefficient, the exponent, both exponent coordinates or all prime coordinates? |
| 2703–3667 | 5 | Is the search finite, and does an arbitrary local solution yield the required integer solution? |
| 3668–4656 | 24 | Is one divisor needed per term, and which rows can share a prime coordinate? |
| 4657–4735 | 13 | Is failure existential, simultaneous at prescribed indices, or eventual? |

## Clarifications worth retaining

* **L1075, CH25.THM005.** The claim concerning a quarter of the mean is valid. Equation (29) alone gives a price for a *fixed* bound on representations. For the growing quarter threshold, use (14) with cap two on the Goldbach core and Sophie Germain scan and (45) on each fixed consecutive gap. At $t=10/3$ the original cap-two threshold is $7/16>1/4$. The nonnegative edge can only help the Goldbach total exceed a quarter of its core mean. Summability and the countable intersection over fixed even gaps suffice. No single starting index uniform in the gap is needed.
* **L1538, CH25.THM006.** The second clipped weight uses the same fixed bounded sequence and root law (64) as the first. Its coefficient is positive for $e^{5/2}/16<t\le1$. The upper endpoint for $\delta$ is strict, since the argument must still make $H^{\delta(2t+1)}$ times a power of $\log H$ negligible against $H$. This differs from the degree-only estimate of CH25.PROP008, which needs admissibility but no irreducibility.
* **L2208, L2316 and L4722.** The limit theorem concerns the full interior Pierpont shell and random common additive phases. It does not evaluate $W$ at zero. The order-$\log X$ conditional price in (117) uses both bounds on the prefix count. An unconditioned upper bound and a conditional lower bound cannot be combined into an unconditioned asymptotic. The separate question of infinitely many Fermat primes on the omitted axis $b=0$ survives any conclusion about interior primes. See 133–135.
* **L2495–2502.** The exact power at finite $z$ in (125) requires independent coordinate translations. For a common translation the count factors on each rectangle at fixed phase, while expectation of that product generally differs from the product of expectations. The variance and telescoping estimate suffice for the limiting power with fixed dimension.
* **L2843.** This is a contradiction inside the sign-pair proof. Since a divisor residue of the reduced denominator is a unit, equality with its negative would force $A\mid2$. It does not introduce an unsettled conjecture. At $A=1,2$ the mirror fixes the residues and the divergence is zero.
* **L4317–4329.** Equation (216) gives a logarithmic error $o(m_X)$ after multiplication. This need not imply a probability ratio tending to one. The list restriction from another row requires known nondivisibility at the physical phase. Being beyond that row's square root alone does not justify exclusion.
* **L4663–4704.** For the full consecutive scan one may condition at $H_i^s$ using the uniform reduction (128) to the endpoint count. The progression proof of (45) alone conditions through the smaller cutoff $\lfloor H_i/Q\rfloor^\delta$. For arbitrary earlier events use (234) only when their coordinates have already been exposed. Formula (235) instead controls a choice of one unknown late index.

## Additional checks outside the selected lines

The scanner attributes the selected lines to 43 numbered results and the opening. The remaining 39 results also enter the arithmetic and the price statements. The following notes give their routes as well as the qualifications on nearby prose questions.

### One shared interval

**CH25.LEM001, THM001, LEM002 and LEM003** use rows 1–9 and 14–21. In a cyclic gap of distance $g$, exactly $(g-H)_+$ starts miss all survivors over $H$ sites. The spacings through 7 have multiplicities $3,8,2,2$ at $6,12,18,30$. This gives 195 misses at length one and two at length 29. Length 30 already forces at least one survivor. The one-site probability does not exponentiate. The conditional charge for extending a void uses a ratio of nested counts. At L102 a marked survivor weights a window in proportion to its number of survivors, so its count law differs from a uniformly chosen window conditioned only on a visit.

Each prime is a single random coordinate. Parseval bounds the variance over coordinates, while an upper sieve on short progressions bounds a late strike. In the weighted square, subtracting projects out the contribution of the independent inclusion indicators. At cap two and $t=10/3$ the improved threshold $55/64$ exceeds three quarters. Uniform statements only hold in the specified length and cutoff range. A prescribed prefix can settle a small row by itself.

Rows 12–13 and 31–35 separate a limit of relative losses from exact emptiness. At L548 a gain of $1/\mu_z$ over the relative lower endpoint suffices on an unbounded sequence of physical rows. The translated null event could still contain every integer.

### Barycentres, slopes and interior positions

**CH25.PROP003, LEM006 and PROP005** use 51–54 and 40–44. In the barycentre test an odd prime dividing $b$ merges two rejected distances, so averaging over fixed cutoffs cannot simply replace the moving divisor factor in (30). The summable majorant in (32) handles that change. An equality pair contributes once and the small-prime edges are counted separately. The triangle gives a weighted ratio of totals. The threshold $G_b\to\infty$ would rule out even bounded subsequences, beyond the eventual existence statement.

The unit multiplier in (35) changes the step. At lag twelve the twin and Sophie counts through seven are eight and six, respectively. Reserving proper divisors on the interior of a gap supplies a particular progression. Other classes can contribute to the full volume. The full gap-six identity through eleven gives 142 successful classes among 270 passing the endpoints. Every physical pair corresponding to a late successful start in that scan has no interior prime. The uniform upper bound for an extra passing offset is what permits a price on *all* starts.

### Two geometries at a square

**CH25.PROP006, LEM008 and PROP007** use 76 and 91–94. Summation over the full open square gaps telescopes the prime counts. Summation of only their first sites tests a different polynomial. At $H=10$ the latter has four empty shifts among 2,210, even though the physical block has three successes. Odd primes with roots of $-1$ have two roots and the others have none. The quadratic smoothed root law follows without the general field input.

**CH25.LEM009, PROP009, LEM010 and LEM011** use 95–96 and 99–103. The finite-difference coefficient at either end of the recurrence is a unit, so $d+1$ consecutive values suffice to determine a fixed divisor. Polynomial degree bounds the number of roots only after excluding identically zero reductions. For the sharper general coefficient, primes outside the leading coefficient and order index identify distinct roots with degree-one prime ideals. The asserted pole is an input. Passing from smoothed to ordered products uses a positive measure, the zero limiting mass at the cut, and a comparison with the one-taboo series. The test in (70) vanishes from one onwards. It does not give a constant density on the entire nonnegative line.

**CH25.PROP010, LEM012 and THM007** use 79, 82 and 85–87. At $m=43$ the ordinary and square minima are zero and two, and the actual row has twelve primes. The root law weights a square by its number of preimages. For a late prime a realized strike is one progression of sites even though any one site can be struck by two root choices. The two bounds enter different parts of (86). The mean $2mV_1(m)$ belongs to ordinary translations. For example, at $m=7$ the 210 ordinary phases give 672 visits in total while the 210 root phases give 652. In (83) the triangular weight comes from a difference of two indices. The nonconstant product coefficients have magnitude at most $1/\sqrt{qr}$ by CRT and Gauss sums. Orthogonality bounds the sum of the squared interval multipliers. This controls the mean on any large enough retained subset.

### Exponents and moving constellations

**CH25.LEM013 and LEM014** use 112–114 and 128–130. The six exponential clocks share the period 24. They cover all residues for the coefficient 271129 and the output always exceeds the covering factors. Thus the actual exponent passing fraction vanishes and a relative error against it is undefined. Dirichlet's theorem is used only to populate the coprime coefficient progression with primes. The Proth row instead runs through every odd coefficient below $2^n$. The power of two in the prime minus one identifies a unique row.

For Pierpont the area formula uses positive exponent pairs. An odd common factor implies a proper factor of the output, but eliminating these pairs alone does not guarantee primality. The thinner open interval in one exponent has length one and loses its integer at an integral endpoint. This happens in at most one interior row by unique factorization.

**CH25.LEM016 and PROP013** use 136–140. The group generated by two and three determines the coincidence probability. The order of two supplies a summable upper bound when reciprocals of group sizes are needed. Uniform fibres under reduction give the conditional-mean identity (108). Mean-square convergence alone would allow a vanishing normalized count and infinitely many individual hits. The separate estimate (116) on enlarged dyadic shells forces eventual absence on the zero set almost surely. When using (121a) for a small positive $R$, the relative probability error must be $o(v)$ to yield the quoted logarithmic price. The proof supplies this stronger bound.

The width of the moving family matters. A fixed gap vector occupies zero limiting volume in a full-dimensional dilate. For a fixed admissible pattern, the uniform estimate (128) transfers the normalized count between the ordinary and consecutive versions. It does not supply their conjectured value. Rows 150–164 retain this distinction, including blocked menus and the shifted-pattern counterexample.

### Finite denominator tests and signed cubes

**CH25.PROP015, COR005, THM014 and LEM019** use 166, 169–174 and 177–178. The pair of divisor witnesses may have multiplicity, so its count cannot be read as a count of ordered solutions. A finite input succeeds when any one tested row completes. A uniform law on units gives a different divergence from the sign average. Rows with moduli of gcd greater than two share a sign. Counting one bit per connected component is valid for simultaneous failure in the specified joint divisor experiment. A smaller successful denominator can be scaled to any multiple, forcing a least failure to be prime once small cases are checked.

**CH25.LEM020, THM015 and THM016** use 180 and 182–186. The elementary progression estimate allows an error of order $b^8$ in the reciprocal log-weight sum. In (163) the growing range $b\le(\log z)^{1/24}$ keeps its error smaller than the main term. The assignment for numerator five allows doubled primes in the class two modulo five, including the modulus four from doubling two, and squares in the class three construction. The price for avoiding input residues and the divergence of divisor signs at a fixed input cannot be added. In particular 73 evades the indicated numerator-four menus yet succeeds at $x=20$.

**CH25.LEM021, PROP017, LEM022 and LEM023** use 194–200 and 204. A barycentre only requests the target $3b$. Solving all such targets would still omit other admissible classes. For an admissible target the full congruence test has compatible solutions. At three one must permit changing the initial residue modulo nine to construct a path. The row at target nine with all three initial residues zero cannot be kept at the next depth. For the height test, a single class can miss solutions that occur in another class. On a fixed shell the distinct-translate intersection bound counts a double zero when both elimination coefficients vanish. Division by that coefficient would discard genuine solutions.

**CH25.THM017–019** use 205–210 and 215–217. The cubic observer reads fresh prime coordinates on successive dyadic shells, so the joint price follows from independence across heights. Terms within a shell share a translation. Changing the prescribed prime size can change the series of prices from divergent to convergent. With all classes retained at an ordinary translation in $9\mathbb Z^3$, eventual absence means finitely many solutions, allowing earlier ones. For a cube target the permutations of the cancelling triples force a much larger count than the mean. Charging each named permutation separately would overcount the common constraint on one prime.

### Hits, distinct witnesses and tail events

**CH25.LEM027, PROP020, LEM028 and PROP021** use 230, 237–238 and 245–246. The uniform bound for the early part of the list follows by sieving the parameter of each signed progression on dyadic blocks. The leading constant for the complete list uses the stated Siegel–Walfisz input in (206). Fix the family and list first. Filtering preserves every physical divisor within the trial cutoff but changes the reference mean.

For the square sequence at indices five and seven, 37 of 105 translations hit both rows and only 13 give distinct witnesses. Pairwise coprimality at zero does not persist automatically under translation. The disjoint private lists use the order restrictions on both indices and remove requests in which one prime could divide two shifted terms. The construction for a general strong divisibility sequence additionally requires exhaustive trial lists and invertible strides. A prime forced by a constant test cannot simultaneously witness another row in a matching.

For the cumulative cost use 239–250 and 256–260. Consecutive blocks may use the same prime. Half-open reservations and deleting shared candidates supply the lower probability bound in (218). In the almost sure count (226) one first charges each large prime only once, then bounds duplicates within and across rows by summable second counts. A typical shift sees logarithmically many occupied rows. At zero a last prime would require all sufficiently late prime-index rows to be occupied. The constructed sequences show why strong divisibility alone cannot bridge this gap. Sharing between the two real families also matters, as 233 divides the Mersenne term of index 29 and equals the Fibonacci term of index 13. The handoff at L4735 is the separate Robin threshold problem, routed to row 261.

## Verification

All 101 source lines matched the recomputed digest and section location, and every chart key resolved in the [index](../../NextVersion/chart-index.tsv). The eight base scripts under [Certificates](../../Certificates) passed with Python 3 and bytecode generation disabled. The checks include 472 finite window laws, 1,999,000 Goldbach candidates, 13 square-phase laws, the six-prime cover, 4,095 Proth positions, two Pierpont laws, 8,911 successful denominator rows among 18,090, seven cube shells, 47,425 trial slots and both shared-coordinate matching counts 487 and 485. These are finite checks. The analytic input, asymptotic estimates and questions about the particular origin require their separate arguments.
