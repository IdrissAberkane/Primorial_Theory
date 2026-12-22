# Which proof changes the answer?

Editorial review for Session 089 of the [Session 088](../Sessions/088.md) ranking. The ranks and counts below refer to that snapshot. See the [current guide](Ranking.md) and [full table](ranking.tsv) for later changes.

**For a first reading, begin with seven.** On the eighteen starts from 72 through 89, the two surviving centres after five are 78 and 90. Their residues modulo seven are exchanged by the mirror about zero. The law of the pair is reversible. Both centres die. [Changing the pivot](../Edition/Chapters/Finoga.md#L33) detects precisely the concentration that one exchange could miss.

**For the physical Legendre question, begin with the joint test.** The most useful calculation I found is in [FTR.PROP002](../Edition/Chapters/Transport.md#L275), a proposition outside both rankings of book lemmas and theorems. It takes two valid bounds on the **same conditional loss** and uses the smaller at each prime. On six centres this proves survival where either whole bound alone leaves the answer undecided.

**For revising a proof, begin with the CRT address lemma.** Its 154 direct users span 32 other chapter locations. Adding a prime opens a new coordinate. Reading another digit of an old prime deepens an existing coordinate. The same conditional count supports both operations.

These are three different reasons to give a proof early attention. I would keep the two numerical ranks and add a question beside each recommended proof. What can one now conclude about the law, the observations or the specified origin? A proof that rules out a tempting inference belongs beside the first place a reader might make it.

## What the first three Pareto layers measure

I reconstructed the directed graph from the [numbered claims](../Ledger/claims.json) and [companion inputs](supplement-dependencies.tsv), using the [companion locations](new-results.tsv) to assign chapters. I followed outgoing uses from each result separately and counted each reachable record once. The graph has 1,602 headings and 4,926 distinct directed links. Excluding links incident to the three open assertions leaves 4,910. A path records a possible consequence of revising an input. It does not show that the entire argument at its end depends on every sentence at its beginning.

I added the [atlas subjects](chart-index.tsv) and [formal question](formal-questions.tsv) credits, then recomputed both ranks from the [published rules](Ranking.md#how-to-read-the-ranks) and [individual assessments](ranking-judgments.tsv). Repeatedly removing the undominated score pairs gave the same 21 layers and the same two competition ranks for each of the 916 results. The register also tracks 686 unranked headings. Those retained in the graph can transmit dependencies. The [357 earlier manuscript occurrences](SourceRanking.md) contribute no additional votes.

| Change to the calculation | Results in the first three layers | Original 14 retained | What changed |
|---|---:|---:|---|
| Keep the published rules | 14 | 14 | The layers contain 1, 8 and 5 results. |
| Remove only atlas subject credit | 14 | 14 | The membership survives the change. |
| Remove only formal question credit | 16 | 13 | CH05.THM002 leaves. [CH10.LEM001](../Chapters/CH10.md#L55), [CH25.LEM001](../Chapters/CH25.md#L27) and [CH25.LEM002](../Chapters/CH25.md#L212) enter. |
| Use graph credit alone | 14 | 13 | CH10.LEM001 replaces CH05.THM002. |
| Delete every unranked node and its edges, keeping both other credits | 10 | 10 | CH03.THM001, CH05.THM002, CH06.LEM001 and CH18.LEM001 leave. |

The last line explains why I would keep the full graph. All six immediate uses of CH03.THM001 are propositions or corollaries. Removing them hides the passage from simultaneous congruences to [joining two arithmetic rules at a shared prime](../Chapters/CH07.md#L155). The angle theorem earns two points from question Q10. Its dependence on this credit for a place near the top makes the normalization in its statement especially worth checking.

## Fourteen proof checks

The three numbers under **Reach** count direct users, additional reachable records and outside chapters among the direct users, in that order. The **Scores** are use and power points before ranking. A link in the last column leads to a receiving argument or a separate proof with a stronger conclusion.

### Layer 1

| Proof | Reach | Scores | Judgment and evidence |
|---|---:|---:|---|
| [CH01.LEM001](../Chapters/CH01.md#L67) | 154 / 1263 / 32 | 17 / 7 | Keep first. The orthogonal idempotents invert the prime-power coordinates. Within a fixed cell at level $D$, dividing a representative at $DR$ by $D$ after subtracting the cell label is well defined modulo $R$, even if the factors overlap. Every child has conditional Haar mass $1/R$. [The unit action](../Edition/Chapters/Finoga.md#L23) uses the separate squarefree coordinates. A proper interval need not have these masses. |

### Layer 2

| Proof | Reach | Scores | Judgment and evidence |
|---|---:|---:|---|
| [CH03.THM002](../Chapters/CH03.md#L247) | 62 / 967 / 13 | 17 / 6 | Keep the family qualification. In the half-coordinate, even outputs and the two odd classes modulo four determine the last letter uniquely. At root 1 the deleted loop prevents returns. Restoring it once gives $k+1$ blocks and total valuation $e+2$ at a reached point greater than one. [31 and 27](../Chapters/CH03.md#L432) give the pairs $(39,67)$ and $(41,70)$. Universal reachability remains open. |
| [CH01.THM002](../Chapters/CH01.md#L485) | 8 / 1220 / 5 | 13 / 7 | Keep the extremum. Pairwise coprimality belongs to the new factors, which may overlap the parent. Each pair-difference Gram operator is the axis size times the projection off constants. A single cell raised by one attains the integer lower bound. [The orthogonal decomposition](../Chapters/CH13.md#L232) separates shared support before adding energies. |
| [CH02.LEM001](../Chapters/CH02.md#L49) | 8 / 1106 / 4 | 13 / 7 | Keep the classification. An exponent interval with an interior point lacks a complement there. Widths zero or one give the Boolean case. Reversing exponents gives a genuine complement only at endpoint exponents. [The divisor histogram](../Chapters/CH16.md#L1013) retains prime powers and the gcd stratum. |
| [CH03.LEM001](../Chapters/CH03.md#L88) | 12 / 1032 / 6 | 13 / 7 | Keep the domain test. Reduce every prefix congruence by its gcd, then use the strongest compatible prime powers. Halving and then doubling leaves the final expression unchanged while excluding odd inputs. [The chain theorem](../Chapters/CH07.md#L113) requires an integral path throughout. |
| [CH03.THM001](../Chapters/CH03.md#L119) | 6 / 978 / 3 | 13 / 7 | Keep the finite criterion. Independent inputs require compatible output classes. A shared input must solve the cross-multiplied equations. Fixed legal roots require zero determinants. The manuscript's $3U\equiv1\bmod 2^j$ has a solution at every finite depth and none in the integers at all depths together. See [the shared-prime join](../Chapters/CH07.md#L155). |
| [CH06.LEM001](../Chapters/CH06.md#L62) | 13 / 851 / 3 | 13 / 7 | Keep the zero criterion. Independent choices factor a character average. A single vanishing factor suffices. For fair bits with opposite displacements, identifying the two bits makes their sum constant and can erase the cancellation. [Mixed radices](../Chapters/CH06.md#L99) supply a product law in a genuine complete turn. |
| [CH13.THM001](../Chapters/CH13.md#L122) | 13 / 516 / 4 | 13 / 7 | Keep the conservation theorem. Testing one edge forces equality of the endpoint values. Sending signed currents from one base per component realizes every finitely supported balanced charge. For [directed delivery](../Edition/Inserts/CH13.THM001.md#L1), a forward-closed set can still trap supply. This extra obstruction has its own proof. |
| [CH14.LEM001](../Chapters/CH14.md#L56) | 16 / 486 / 3 | 13 / 7 | Keep the sharp maximum. On the odd spin clock the complete periods vanish and the residual run or its complement attains the smaller length. The neutral tick is essential. I would classify this as a family result. [Gauss–Green](../Chapters/CH14.md#L94) is the general statement for an arbitrary field and finite weights. |

### Layer 3

| Proof | Reach | Scores | Judgment and evidence |
|---|---:|---:|---|
| [CH05.THM002](../Chapters/CH05.md#L584) | 48 / 542 / 11 | 17 / 5 | Keep the family estimate. Substitution of $\delta=7/82$ in the two dual exponents gives $0$ and $-3/328$. The positive powers of both dyadic ratios allow summation. The final logarithm gives $175/82$. The denominator is the complete prime count through $\sqrt n$. A short selected band needs its own normalization. [The fixed-cutoff theorem](../Chapters/CH20.md#L855) handles the changed list. |
| [CH01.LEM003](../Chapters/CH01.md#L267) | 75 / 1239 / 18 | 16 / 6 | Keep the identity rating. Parseval in the parent at frequencies $t+r\ell$ exposes the added energy. Parseval in the other coordinate at $k+D\ell$ groups extensions from a subgroup. The two partitions need not coincide. [Mixed energy](../Chapters/CH01.md#L485) uses the inherited frequencies. |
| [CH10.LEM002](../Chapters/CH10.md#L286) | 6 / 568 / 3 | 12 / 7 | Keep the extremum. Moving an integer vote across a count difference of at least two strictly decreases the convex sum. Unit steps attain the balanced histogram. At $L<D$ even the optimum costs $\log(D/L)$ nats. [Adaptive readings](../Chapters/CH23.md#L2468) retain the optimum when all terminal products coincide. |
| [CH18.LEM001](../Chapters/CH18.md#L64) | 9 / 452 / 3 | 12 / 7 | Keep the exact dual cost. For a mass-zero signed measure, centring the prefix range yields half the circular variation. Successive differences of the downward-step indicators attain this on a finite cyclic list. Isolated point values matter. [The density calculation](../Chapters/CH20.md#L1484) carries the variation budget into a boundary test. |
| [CH23.LEM009](../Chapters/CH23.md#L1796) | 12 / 368 / 4 | 12 / 7 | Essential at the opening. Independent relabelling in each draw position is transitive on all repeated-address lists within a row. A common relabelling can leave two answers identical forever. Infinite binary representation uses a consistent law at every length and a collision probability bounded by $\binom{k}{2}/M$. [Finite signed representation](../Edition/Chapters/Transport.md#L11) addresses a different extension question. |

## Results to reach by question

The pairs below are **use rank / power rank** among the 916 results in the snapshot. I selected endpoints with few direct users, sharp results with a narrow scope and results needed to prevent an incorrect transfer. The ordering follows the experiment. No extra points enter either ranking.

### Could a perfect exchange coexist with an empty window?

| Proof | Ranks | Decision it supports |
|---|---:|---|
| [FINOGA.THM001](../Edition/Chapters/Finoga.md#L33) | 337 / 1 | On an odd prime clock two distinct mirrors generate a full translation. The total variation from that translate bounds the range of the point weights. At seven a single perfect mirror coexists with extinction. For the surviving residues $1,6$ the seven defects are $0,1/2,1,1,1,1,1/2$, of mean $5/7$. |
| [FACE.THM003](../Edition/Chapters/Faces.md#L78) | 758 / 880 | Specify what can be moved. Over proper tests the smallest possible largest count error for a void is $11/35$ with divisible mass, $4/5$ with whole observations and $8/7$ with 18 consecutive starts. My enumeration of all 210 starts found 24 voids. Only 72 and 119 attained $8/7$. The other 22 cost $12/7$. |
| [FINOGA.THM002](../Edition/Chapters/Finoga.md#L67) | 407 / 100 | Multiply each excess by its actual parent mass and the remaining reference fractions. On the opening window the signed charges are $-1/7,10/7$ or $24/35,21/35$ in the opposite order. Both total $9/7$. The mirror upper bounds total $16/7$ and $64/35$, so choosing the order can tighten the test. |
| [TARIFF.THM003](../Edition/Chapters/Tariffs.md#L124) | 555 / 1 | Reject a universal bound based only on taboo count times log period. Three chosen residue menus put all survivors in the first fifth of their product. A half-turn then loses order $X^3$ against a proposed budget of order at most $X^2$, even with the full primorial logarithm. These menus differ from the two fixed residues of twins. |

**How to combine the bounds.** In [the six-centre example](../Edition/Chapters/Transport.md#L275), let $S_j$ be the surviving fraction after $j$ strikes and $H_j$ its Haar reference. The loss at the next prime is the fraction of all original sites first struck there, less the reference strike rate times $S_j$. The signed functional and the mirror each give an upper bound for this same quantity. A void requires the sum of the losses divided by their respective $H_{j+1}$ to equal one.

| Prime | $H_{j+1}$ | Mirror bound | Signed bound | Smaller bound divided by $H_{j+1}$ |
|---|---:|---:|---:|---:|
| 5 | $3/5$ | $3/5$ | $1/10$ | $1/6$ |
| 7 | $3/7$ | $2/7$ | $23/42$ | $2/3$ |

I recounted $36,90,120,210,246,456$. The separate normalized sums are $5/3$ and $13/9$. Taking the smaller bound at each step gives $5/6<1$, certifying survival. Directly, 210 remains. The common population and denominators make this a valid combination. The [illustration](../Edition/Figures/finoga-joint.svg) deserves a place beside the ranked lemmas.

### What changes when a prime enters?

| Proof | Ranks | Decision it supports |
|---|---:|---|
| [FTR.THM001](../Edition/Chapters/Transport.md#L38) | 407 / 1 | A fixed shuffled row with $h$ ones in $k$ positions costs $\binom{2k}{2h}/\binom{k}{h}$ in minimum total absolute representing mass. The Chebyshev polynomial attains the lower bound at the interpolation nodes. For one yes and one no the signed weights $-1/2,2,-1/2$ at $0,1/2,1$ cost three while the word law remains a probability. |
| [FTR.THM002](../Edition/Chapters/Transport.md#L61) | 555 / 100 | For a fixed row with a yes fraction in $[1/4,3/4]$, the Bernstein inverse and the even Chebyshev test give a square-root threshold for vanishing negative mass. The conditional word entropy sum gives vanishing word TV throughout $m=o(k)$. A bound on one quantity cannot simply be substituted for the other. |
| [FTR.THM004](../Edition/Chapters/Transport.md#L146) | 661 / 100 | Keep the integer fixed. An appended bit enters $m$ shuffled readings with probability $m/(k+1)$. The differential operator follows by testing the probability of $j$ consecutive ones. The commutator cancels the change in denominator for two insertions. [The physical menu comparison](../Edition/Chapters/Transport.md#L245) also moves the integers. |
| [PREC.THM001](../Edition/Chapters/Precision.md#L11) | 661 / 1 | In a narrow central band a small signed norm would force an integer recurrence of order $O(\log k)$ for counts with polynomially bounded denominator. Rank and trace then bound each central atom by $O(\log k/k)$. The [Legendre application](../Edition/Chapters/Precision.md#L191) uses half-turn bits and the fixed prime list. A large signed cost here gives no lower bound for twin survival. |
| [CH23.THM012](../Chapters/CH23.md#L2468) | 555 / 1 | On an invertible progression each adaptive leaf fixes one class modulo its branch product. Floor and ceiling counts bound the divergence by $\log(1+B^2/L^2)$ for maximum product $B$. The converse for the worst choice of at most $r$ readings needs $L=o(P)$ and the [fixed-selection transition](../Chapters/CH21.md#L237). |

### What survives a change of volume or a new history?

| Proof | Ranks | Decision it supports |
|---|---:|---|
| [STEP.THM002](../Edition/Chapters/Stride.md#L89) | 661 / 1 | Remove the invariant component and work on the stated projection kernel. Differences of point masses within a class reduce the norm calculation to a single pair. At modulus 12, step 2 and length 4 the forward factor is $1/2$ and the inverse price is $16/3$. An inaccessible residue needs a separate account. |
| [DEFECT.THM001](../Edition/Inserts/CH13.THM001.md#L1) | 758 / 1 | Demand nonnegative delivery. A forward-closed set cannot export surplus. The alternating-path proof realizes the largest trapped surplus as the exact shortfall. On one arrow, trying to deliver in reverse passes the signed component test and fails the directed test. |
| [CH24.THM003](../Chapters/CH24.md#L456) | 661 / 1 | For the specified weight variation cap $1/x$ and unit step, the worst relative error vanishes exactly when $\log(\min(x,P-1))/\log p$ diverges. The interval decomposition reduces the problem to flat errors. A Legendre-length flat interval has $x$ of order $p^2$. The uniform theorem cannot settle that single physical mask. |
| [ZERO.THM001](../Edition/Chapters/Zero.md#L21) | 407 / 411 | After the declared filter, only degrees $0,1,3$ survive. Summing $(D-1)(D-3)$ gives $3T$ on every residual population because a struck row contributes zero. The sum is defined on the empty population. The variance requires positive size. Repeated equality adds no separate constraint on $T$. |
| [ZERO.THM002](../Edition/Chapters/Zero.md#L41) | 661 / 1 | Before filtering, degree two can contribute negatively. Two rounds of all label deletions isolate the nonnegative weight $(d-2)^2(d-1)(d-3)/3$ at degree $d$. The initial test then excludes degree two. This explains exactly what the extra histories can enforce on an unrestricted array. |
| [ZERO.THM005](../Edition/Chapters/Zero.md#L274) | 758 / 909 | For every prime $3\le p\le10^{1000}$ the witness chain supplies a twin and hence strict excess at least $3/N$ on each filtered history. Its finite scope and absence of downstream users place it in the last Pareto layer. It is the first result to cite for a cutoff in that range. Unbounded positivity remains open. |

### How far do the adapters reach?

| Proof | Ranks | Decision it supports |
|---|---:|---|
| [CH25.THM024](../Chapters/CH25.md#L4528) | 407 / 411 | In the Mersenne and Fibonacci experiments, one unconditioned Haar shift serves across heights. After small trials are set aside the expected collision count is summable. The independent indicators belong to distinct prime coordinates. The almost sure asymptotic leaves the marked address zero undecided. |
| [MF.THM018](../Edition/Chapters/Forest.md#L1949) | 661 / 1 | For the Forest board the optimizing tilt is proportional to the minimizing pass average raised to $h-1$. The directional derivative at each vertex gives equality in Hölder. The all-pass atom survives the optimization. Its arithmetic size on heterogeneous donor lists still needs a bound. |
| [CH26.THM019](../Chapters/CH26.md#L4329) | 337 / 880 | The [proof of RH](https://alpo.ge/remark.pdf) selects the positive branch. Subtracting the upper limit of the error from the limit of the cost gives a lower limit of $2\sqrt2-2-\beta$ for the scaled margin. |
| [LOGICFLOW.THM009](../Edition/Inserts/CH27.CONJ001.md#L1) | 758 / 1 | For a supplied marker experiment, transitivity of the permutations with divergent reciprocal-prime weight forces uniqueness. A persistent gap between sorted values would spend infinite squared norm. A proper orbit survives the summable exceptional steps. Only the proved [width criterion (133a)](../Chapters/CH27.md#L2494) enters from the conjecture heading. Choosing suitable trials for any logical problem remains open. |

## Verification limits and editorial decisions

I read the fourteen proof sections and the selected endpoints above, checked the indicated passages between them and recomputed the graph. I did not repeat every analytic input, certify every downstream proof or change the rankings. The following independent finite checks used integer or rational arithmetic.

* For the 210 wheel I counted each nonempty proper prime subset at each empty start and evaluated both strike orders at start 72. For the six centres I recomputed both candidate upper bounds from the hit table.
* For each odd clock from 3 through 61 and each length from zero through twice the period, I maximized the spin and the adjacent contrast over all starts. The 1,950 cases gave the shorter remainder and twice that remainder respectively. The second maximum belongs to [CURL.LEM001](../Edition/Inserts/CH14.LEM001.md#L1). Its attained extrema merit a **criterion** label alongside the family classification.
* I checked the insertion identity on monomials through degree $k+1$ at every height $0\le h\le k$, for both appended bits and $1\le k\le10$. All 1,140 equalities held. At 37 I recounted the [1,332 rows](../Edition/Chapters/Precision.md#L204) and recovered the Chebyshev lower bound $414845/3663$.
* I tested every multiset of at most three rows drawn from the 16 subsets of four labels. All 969 cases agreed with the two-round criterion. The separate eight-row example in ZERO.THM002 gives zero before and after each single deletion and $2/3$ after two distinct deletions.
* I checked the sixteen intervals from the [printed list](../Edition/Chapters/Zero.md#L274). For the thirteen large centres I checked both congruences and the size condition of [ZERO.LEM002](../Edition/Chapters/Zero.md#L257). For the trace check I powered the two-by-two matrix with rows $(t,-1)$ and $(1,0)$ modulo $y-1$, independently of the [adjacent trace recurrence](../Edition/Checks/zero.py#L19). The intervals from $\lceil\sqrt{y+1}\rceil$ through $y-2$ cover without a gap from 3 beyond $10^{1000}$.

For the next pass I would place [the mixed bound](../Edition/Chapters/Transport.md#L275), [the proper-face minimum](../Edition/Chapters/Faces.md#L78) and [the conserved variance sum](../Edition/Chapters/Zero.md#L21) together in the question route. They tell the reader when two measurements reinforce one another, when restricting a population strengthens the conclusion and when many histories express just one equality. Keep the two ranks visible for their separate editorial purposes.

## Decisions for the next ranking

The two recommendations concerning the clock estimates are reflected in the [individual judgments](ranking-judgments.tsv). CH14.LEM001 now has family breadth because the input is the particular odd spin clock. CURL.LEM001 receives criterion credit for its attained extremum. The distinct Gauss–Green transfer retains its general scope. The [Chapter 3 review](../Edition/Review/CH03.tsv) now records why the system $3U\equiv1\bmod 2^j$ excludes every integer representative. The [reader’s route](Ranking.md) opens with the six-centre calculation and then provides the numerical rankings. This historical audit retains the ranks it actually examined.

## Computation and chains · 21 December

The [thirteen declarations](../Edition/Review/ComputationFinoga.md) contain four lemmas and three theorems. All three theorem arguments require qualifications that prevent carrying them over as proved contributions. In particular a vacuous numerical upper bound earns no power credit. The [erasure lemma](../Edition/Review/ChainsFinoga.md) remains a general identity with a narrow use. This leaves the manuscript judgments unchanged.

In the book [TARIFF.LEM002](../Edition/Chapters/Tariffs.md#TARIFF.LEM002) earns general criterion credit. The lower bounds are attained for four different demands. This is the same reason the hitting result in MIX.LEMMA031 earned criterion credit. The earlier label described three arc questions and overlooked the separate single-witness question in the table.

The six new ranked results are in [the adjacent-count chapter](../Edition/Chapters/Profiles.md). PROBE.LEM001 and PROBE.THM001 give exact identities for a general finite label or launch law, including a physical specialization. PROBE.LEM002 and PROBE.LEM003 characterize all ambiguities or all minimizers under their stated assumptions. PROBE.THM003 classifies a sharp threshold across arbitrary coprime prime-power products. PROBE.THM002 is an obstruction for a specified family of lengths and budgets. None earns a computational or asymptotic twin conclusion. The [guide](Ranking.md) links those steps in a reading order that need not agree with their present citation counts.

## Several windows · 21 December

The five ranked statements in [Scans](../Edition/Chapters/Scans.md) have quite different uses. SCAN.LEM001 earns general criterion credit because it characterizes realizability at every finite length and for an infinite sequence. It shares first place in power. The test only decides whether a continuation exists. The counterexample and eight-scan optimum in SCAN.PROP001 are supporting results. Their role in teaching FINOGA merits a place in the opening routes.

SCAN.THM001 is a general estimate on weighted counts. SCAN.LEM002 has an exact decomposition of relative entropy and a lower bound for each specified portion. SCAN.THM002 gives equality between the least total allowed by the interval constraints and a maximum over subsets. Those two receive general identity credit. The [three-clock example](../Edition/Figures/charges.svg) prevents reading the latter as an exact price for arbitrary discrete events.

SCAN.THM003 is a family estimate. It transfers both sides of the numerical two-class sieve to a slightly later cutoff. Its small numerical gain has a consequence for widely separated windows, where an entire additional portion of the prime list can be prescribed before charging the next void. The earlier conditional price remains a high-priority proof input. Neither exponent settles the twin question.

NEG.THEOREM014 and MIX.THEOREM013 keep their revised status. The former asks for an aggregate lower bound, the latter a projection at every odd prime. Both have proofs under the correct endpoint conventions, including the exceptional minus sign. [The stronger intermediate count](../Edition/Review/TariffFamilies.md#proof-and-endpoint-checks) still fails at 17.

## Two sign experiments · 22 December

The first of the [four sign theorems](../Edition/Chapters/Signs.md) computes an exact defect in a specified family. The third gives a family estimate after hiding a final band of primes. The fourth certifies an enclosure, including a proof of where the upper extreme occurs. Its minimum is enclosed in an interval of width $10^{-5}$. None of these gives the exact order of the completely hidden count defect. SIGN.THM002 earns general estimate credit because it applies after conditioning on a passing endpoint on every odd squarefree wheel at every length.

In [the survivor chapter](../Edition/Chapters/Thinning.md), THIN.LEM001 receives general criterion credit. The table of inclusion probabilities specifies the entire group of the observed law. Its high power rank reflects completeness of an answer within this question. It does not reflect difficulty or novelty. THIN.THM001 is a general estimate. Its variance decomposition is exact, but the bound on distance need not be attained. These two statements warrant attention even where few later chapters yet depend on them.

THIN.LEM002, THIN.LEM003 and THIN.THM002 earn family estimate credit. All need the structure of the shifted exponential rows, either for short periods or for the late divisors of pair differences. THIN.THM003 earns family criterion credit for the necessary and sufficient prefix condition and the matching order for the full permutation defect. THIN.COR002 supplies the reason counts alone do not measure that defect. It is included among the supporting entries. The suggestions for sharper constants in the two independent reviews have no rank.

## Hidden phases and permutation costs · 22 December

The two new proofs have different uses for the same kind of observation. [SIGN.THM005](../Edition/Chapters/Signs.md#SIGN.THM005) earns family criterion credit because it gives both asymptotic shares for every permitted sequence of late sets. An upper estimate for one hidden band in SIGN.THM003 follows from it. Its main limitation is imposed by the smallest hidden prime. The order of the completely anonymous exchange remains open.

The five new ranked entries in [Labels](../Edition/Chapters/Labels.md) were judged separately. LABEL.LEM001 is a general estimate. Equal one-site marginals force the signed pair pattern, but the third-moment estimate is an inequality. LABEL.LEM002 is the uniform arithmetic input. Its pair weights control an arbitrary chosen subset as well as a whole active row. This gives it the largest usefulness score among the additions.

LABEL.THM001 and LABEL.THM002 are family estimates. The second can measure the effect of every permutation, even a single transposition, using joint probabilities and changes in their row sums. The error is additive, so the estimate does not identify every exact symmetry. LABEL.THM003 receives family criterion credit. It gives the optimal scale and leading coefficient for a fixed positive proportion of moved sites and the formula for a maximum swap. With a subpower prefix its equivalent holds uniformly down to two moved names. Both finite examples have supporting status, as does the count cancellation in LABEL.COR001. Its importance to the physical variance question merits a direct link despite that status.

The earlier THIN.THM003 still owns the necessary and sufficient condition for asymptotic exchangeability of all labels. It now cites the sharp estimate instead of maintaining a second proof of the lower order. The [independent derivation](../Edition/Review/SparseSigns.md#sharp-size-of-the-defect-through-a-small-power) remains available for checking the inference.

## Adaptive prime tests and prices · 22 December

The two new chapters have six ranked results and seven supporting entries. Their uses in this edition are very different from their role in a first reading. The [cells theorem](../Edition/Chapters/Cells.md#CELL.THM001) has a low use score because few later proofs cite it. It is still a direct answer to the organizing question. It controls every joint cell of the chosen volume and the cost of relabelling a tree of replies. Its power is that of an estimate for a family. The range of permitted prime products and the physical choice of one survivor are indispensable. The [cell length lemma](../Edition/Chapters/Cells.md#CELL.LEM001) is a general estimate. No cap or sampling law enters its floor inequality.

In [the second experiment](../Edition/Chapters/Choices.md), CHOICE.THM001 is a general identity. It both prices an arbitrary subset of readings and supplies the extremizer. CHOICE.LEM001 is a family transfer from an initial arithmetic margin to a longer prescription. CHOICE.THM002 is a family estimate despite allowing every admissible early menu and some late changes after all the phases are known. CHOICE.THM003 is also a family estimate. It is the strongest bridge here from an aggregate information cost to many individual failures of exchangeability along a history. It uses a cutoff below a fixed power less than one. Its new application, CHOICE.COR003, works at any fixed early exponent below one quarter on the actual twin prefix. Uniformity ends before the full physical address is specified.

Reassessed the numerical changes to PAIR.THM001 and SCAN.THM003. Both remain family estimates. The steps at $64/15$ and $1707/400$ serve different tolerances. An improved margin on the same hypothesis does not become an exact criterion. CODE.COR001 now uses the second extra band and is counted as a supporting result. The source rankings are separate because an occurrence in either tariff manuscript cannot inherit the strength of a new proof merely by sharing its subject.

## A width becomes a survival estimate · Session 095

The first proof to read is [SIEVE.PROP001](../Edition/Chapters/Sieve.md#SIEVE.PROP001), one of the 712 supporting entries. Swapping the two sampling rules gives the whole interval range by looking at the largest pair difference. Its small-wheel calculation can be checked without analysis. The direct link to SIEVE.LEM002 carries it to sixteen other entries.

* **SIEVE.LEM002** gets family transfer credit. A start-independent midpoint survives reduction to any fixed squarefree wheel. Passing from the exact pair statistic to the signed error requires cancellation on each fixed divisibility pattern. This is the most sensitive transfer in the calculation.
* **SIEVE.LEM003** gets family estimate credit. It uses both the real interval at each intersection and a second density on pairs of divisors. A larger table can affect this estimate without changing the general transfer.
* **SIEVE.THM004** retains family estimate credit. Its upper saving propagates by the same logarithmic shift through every level. Five direct users and thirteen total dependents put it at usefulness rank 141. The factor six is a lower-count guarantee at sufficiently large lengths. It is not claimed optimal.
* **CHOICE.THM004** gets family estimate credit. At usefulness rank 793 it still supplies a reader with a concrete conclusion after every permitted initial prescription. The fresh law can be biased. The polynomial range of the remaining list matters.

All four ranked results have power rank 437 under the stated rules. This common score classifies scope and conclusion. It does not measure numerical constants. The [additional square calculation](../Edition/Review/SquareProspects.md) and [factor experiments](../Edition/Review/PhysicalAudit.md) are outside the ranked book.

## Which exchange sees the physical origin? · Session 096

For [an introduction by example](../Edition/Chapters/Factors.md#FACT.EX002), start at 23. Extending an interval by one adds a twin while preserving every recorded strike word. A ranking that omits examples would hide the reason for the population term in the theorem. The [example at 97](../Edition/Chapters/Factors.md#FACT.PROP002) further separates the signed and positive readings. Both are among the 717 supporting entries.

* **FACT.LEM001** supplies the exact maximum number of good triples on any alphabet containing a good triple. This is general criterion credit. Its three immediate users and five further dependents put it at usefulness rank 506.
* **FACT.LEM002** has the best coefficient for each length on the same class. The balanced three-letter list forces the lower coefficient, and a balanced two-letter list with far letters attains the upper bound. This earns the same extremum credit. [The independent proof](../Edition/Review/SignedFactors.md#the-integer-correction-in-the-signed-test) checks the remainder classes by a separate argument.
* **FACT.THM001** and **FACT.THM002** determine minima on whole classes of laws with matching constructions. The first prices the distance under positive comparison. The second allows signed combinations, proves the full optimum and handles a diagonal component. As with FTR.THM001 both receive general criterion credit. All four displayed extrema share power rank one. This reflects scope and sharpness under the common-strip hypothesis. The signed result can lose equality on the physical law when that information is erased.
* **FACT.THM003** gets family transfer credit. It sends a conditional price back to the degree count and preserves the physical answer through every strike. Its usefulness rank is 577 and its power rank is 441. It is the proof I would read first for the unbounded question, because it identifies the missing comparison between a law on incidences and a count of rows.

[ALIGN.THM002](../Edition/Chapters/Alignment.md#ALIGN.THM002) keeps family transfer credit. The explicit improvement uses both sides of the numerical sieve margin. [REUSE.THM003](../Edition/Chapters/Reuse.md#REUSE.THM003) retains family criterion credit for the matching orders under the stated assignment rules. Enlarging the common cutoff range still requires the separate lower count on every long interval.

## Session 097 · When does the second draw matter?

Among the 973 ranked results I would teach [READ.LEM001](../Edition/Chapters/Readings.md#READ.LEM001) first. Its ranks are 281 for use and 112 for power. One endpoint drawn from each list gives an event whose change in probability measures the signed price. No asymptotics enter. For the arithmetic question I would begin with [READ.THM001](../Edition/Chapters/Readings.md#READ.THM001), even though its ranks are 806 and 445. It explains how a law almost invariant under every permutation can coexist with an exceptional arithmetic address. Direct reuse alone misses that distinction.

| Result | Use | Power | Reason for the judgment |
|---|---:|---:|---|
| READ.LEM001 | 281 | 112 | Exact exchange identity for any two finite probability laws. |
| READ.LEM002 | 707 | 445 | A family estimate on nested lists. The improvement uses additional sieve input. |
| READ.THM001 | 806 | 445 | A family tail bound. A crossing would put zero inside this rare set. |
| PART.LEM001 | 360 | 112 | General transfer from a bound on squared rank weights to a price by name. |
| PART.LEM002 | 436 | 445 | A family estimate keeping both primes and controlling the positive error uniformly. |
| PART.THM001 | 436 | 445 | A family transfer from saturation to the limiting prime distribution. |
| PART.THM002 | 707 | 112 | A family criterion with matching orders for the overlap under the two hypotheses. |
| HEIGHT.LEM001 | 587 | 1 | Sharp general extremum including attainment and the boundary cases. |
| HEIGHT.THM001 | 587 | 445 | A family transfer from polynomial size and exceptional support to an upper price. |

The most direct answer about symmetries is [PART.COR002](../Edition/Chapters/Partners.md#PART.COR002), one of the 725 supporting entries. Positive defect determines the full group of permutations of the recorded pairs at a finite cutoff. The order of the overlap for a costly selection needs the additional population assumption. Optimizing the two square budgets gives an exact answer to an abstract problem. Whether the arithmetic can realize its optimizer is a separate question.

## Session 098 · How many prime witnesses can be released?

The useful distinction at 173 is between preserving a column and preserving its sum. A second distinction appears on a block of rows. Passing the witnesses around a cycle changes who owns each prime. Releasing a prime altogether needs an alternative coming from outside the assignment. The most useful introduction is [INDEX.LEM001](../Edition/Chapters/Indices.md#INDEX.LEM001). I would finish the route with [ORIENT.THM003](../Edition/Chapters/Orientations.md#ORIENT.THM003), even though it currently has no downstream user.

| Result | Use | Power | Judgment under the published rules |
|---|---:|---:|---|
| INDEX.LEM001 | 525 | 1 | Exact criterion for the full and projected conditional stabilizers on arbitrary finite lists. |
| MATCH.LEM001 | 152 | 114 | General transfer from independent row choices to a count of successful addresses. |
| MATCH.LEM002 | 290 | 114 | Exact identity marking the number of cycles on any simple small graph. |
| MATCH.LEM003 | 208 | 451 | Family estimate. Averaging the three-class sieve controls the short shared primes. |
| MATCH.LEM004 | 208 | 451 | Family estimate. Local loads and marked long cycles justify relative comparisons. |
| MATCH.LEM005 | 290 | 114 | General conditional avoidance transfer under an explicit small local sum. |
| MATCH.THM001 | 290 | 451 | Family estimate. Keep the actual means and the graph factor when measuring relative error. |
| COMPAT.LEM001 | 597 | 451 | Family estimate. The inverse graph supplies the missing long multiplier range. |
| COMPAT.THM001 | 525 | 451 | Family estimate. The root permutation gives a power saving on equal requests. |
| ORIENT.LEM001 | 597 | 114 | General transfer from absolute coefficient bounds to Poisson approximation. |
| ORIENT.LEM002 | 525 | 451 | Family estimate. The derivative of the weighted polynomial gives the actual cycle mean. |
| ORIENT.LEM003 | 720 | 1 | Exact criterion by alternating paths on arbitrary finite lists. |
| ORIENT.THM001 | 597 | 451 | Family estimate of the joint law of private and shared alternatives. |
| ORIENT.THM002 | 720 | 451 | Family estimates for two quantities that variation alone need not control. |
| ORIENT.THM003 | 720 | 451 | Family estimate returning from individual exchanges to the mean and law of dispensable witnesses. |

[The one-bit criterion](../Edition/Chapters/Matching.md#MATCH.COR001), a corollary, is outside the 988 ranked results. It identifies exactly the arithmetic sum still to control. LATE.THM010 retains its original scope on three lists. The extra graph factor is what allows MATCH.THM001 to cover the fourth. Neither result decides how often prime terms occur at zero.

## Session 099 · What survives when the prime names go away?

The [example at 117](../Edition/Chapters/Forest.md#MF.EX004) should precede the general estimate. One threshold and the joint observation live on the same board. In the first reading a displacement of 120 is visible among 2,808 samples. The pair exposes 340. This makes [the hidden-name experiment](../Edition/Chapters/Forest.md#MF.THM020) useful before it has many downstream references.

| Result | Use | Power | Judgment under the published rules |
|---|---:|---:|---|
| MF.LEM009 | 602 | 114 | General identity. The maximum over independent columns at a cap on each nested threshold is exact. |
| MF.THM020 | 828 | 114 | General identity for the probability law after any number of anonymous draws on two columns. |
| MF.THM021 | 726 | 453 | Family identity. On the marked lattice, contraction of the translated residue laws gives the exact remaining defect. |
| MF.LEM010 | 726 | 453 | Family estimate. Above the ordinary capacity each primitive order must use a separate exceptional receiver for this donor. |
| MF.THM022 | 726 | 453 | Family estimate. For a common length and up to $x^2/y$ exceptions the bound uses actual donor payments without an imposed maximum. |
| MF.LEM011 | 602 | 453 | Family estimate. Keep the donor frequencies when interpolating between the two counts of a receiver. |
| MF.THM023 | 726 | 453 | Family estimate. The factor one half on the cost of distinct lengths survives the clipping and removal of weights. |
| MF.THM024 | 726 | 453 | Family estimate. Two independent exponents give a controlled error for large donors and an entropy term for the number of lengths. |

The two highest use ranks in the Forest go to [the first return](../Edition/Chapters/Forest.md#MF.THM001) and [the receiver law](../Edition/Chapters/Forest.md#MF.LEM002), both at 208 for use. The former has fourteen direct users and forty further ones, the latter eight and thirty-seven. [The two local contributions](../Edition/Chapters/Forest.md#MF.LEM003) have sixteen direct users and seven further ones. The rank reflects both counts. The [exact optimum](../Edition/Chapters/Forest.md#MF.THM018) is at 726 for use and tied for first in power. The optimum does not change the probability of passing every test on the original CRT board. [MF.COR010](../Edition/Chapters/Forest.md#MF.COR010) brings the arithmetic gain back to finitely many anonymous observations. The corollary sits outside the 996 ranked results. The actual additive question at fixed $k$ remains open.

## Session 100 · What does one shuffle preserve?

Read [the four positions](../Edition/Chapters/Harmonics.md#HARM.THM009) before the higher-ranked analytic inputs. The target is concrete. Pick 8192, try to distinguish the two triple costs, then try the fourth position. At [10080](../Edition/Chapters/Harmonics.md#HARM.EX001) first let three reveal the imbalance at a tie. Then change to the Robin rate. These operations explain what the observer is allowed to see.

The two new high-power arithmetic criteria have different logical directions. The [four-position test](../Edition/Chapters/Harmonics.md#HARM.THM009) is equivalent to the strict comparison at the given integer. The [two adjacent tests](../Edition/Chapters/Optima.md#OPT.THM002) are equivalent to strictness against fractional rivals. Passing them suffices for strictness against all smaller integers. Their failure alone would leave the integer record undecided.

| Result | Use | Power | Assessment |
|---|---:|---:|---|
| [EXCHG.THM004](../Edition/Chapters/Exponents.md#EXCHG.THM004) | 530 | 456 | The exact hidden rate recovers all old heights. Changing word length has a separate limiting formula. |
| [OPT.THM002](../Edition/Chapters/Optima.md#OPT.THM002) | 731 | 115 | An exact test against the larger comparison class replaces the search over all widths. |
| [OPT.THM003](../Edition/Chapters/Optima.md#OPT.THM003) | 834 | 456 | The uniform asymptotic measures the accumulated changes to old columns at every word length. |
| [HARM.THM007](../Edition/Chapters/Harmonics.md#HARM.THM007) | 609 | 456 | The retained pair and one flag give the exact exchange distance at every support. |
| [HARM.LEM002](../Edition/Chapters/Harmonics.md#HARM.LEM002) | 609 | 1 | Sharp signed and positive extension criteria apply to every exchangeable binary pair with no two zeros. |
| [HARM.THM008](../Edition/Chapters/Harmonics.md#HARM.THM008) | 731 | 456 | The observation preserves the strict comparison even though the difference in prices loses one logarithm. |
| [HARM.THM009](../Edition/Chapters/Harmonics.md#HARM.THM009) | 731 | 115 | Sharp smallest universal length for this comparison. The criterion requires the chosen thinning and fair shuffle. |
| [BAND.THM004](../Edition/Chapters/Bands.md#BAND.THM004) | 834 | 456 | A moment bound transfers both limiting edges. A single random observation can still be arbitrarily far away. |

The most used input on this route is [CH26.LEM009](../Chapters/CH26.md#CH26.LEM009), followed by [the digit price](../Edition/Chapters/Robin.md#ROB.LEM002). Their use ranks are 20 and 48. The [finite support certificate](../Edition/Chapters/Optima.md#OPT.EX002) remains an example even with 664,574 supports. The general record implication stays open. The [proof of RH](https://alpo.ge/remark.pdf) gives the unrestricted sign through Robin’s criterion.

The [table](ranking.tsv) has 1,004 ranked headings, with 114 sharing the highest power score. I rebuilt the adjacency lists, walked the descendants afresh from every heading and counted strict outrankings on each axis. A separate longest-chain calculation on the distinct pairs of scores agreed on all 21 layers. The six Robin companion chapters and Chapters 26 and 27 contain 212 entries, including 124 ranked results. The [source occurrences](SourceRanking.md) retain their own judgments.

## Session 101 · What does the observer keep?

[The first three books](../Edition/Review/FirstThree.md) · [The groups of windows](../Edition/Chapters/Finoga.md#FINOGA.THM003) · [The height exchange](../Edition/Inserts/CH08.THM011.md)

The [ranking table](ranking.tsv) covers 344 lemmas and 663 theorems with 744 additional headings retained as possible intermediates. Rebuilding the graph independently from the book ledger and the individual proof decisions gave all 1,007 pairs of ranks, 21 Pareto layers and 115 results sharing the highest power score. I checked the 182 ranked headings whose primary homes are the opening chapters, Pivots, Transport, Wide, Precision, Blowout or Chapters 1–9, including inserts assigned to those chapters. The [manuscript table](SourceRanking.md) independently covers 357 occurrences.

| Proof | Use rank | Power rank | Editorial decision |
|---|---:|---:|---|
| [CH01.LEM001](../Chapters/CH01.md#CH01.LEM001) | 1 | 1 | Teach the complete CRT address first. Its 163 immediate users extend to 37 other primary locations. Keep the parent label when taking a quotient. |
| [CH03.THM002](../Chapters/CH03.md#CH03.THM002) | 1 | 116 | Keep the reduced parent proof in Chapter 3. Recovering a route and reaching a given integer are separate problems. |
| [CH05.THM002](../Chapters/CH05.md#CH05.THM002) | 1 | 459 | Identify the full prime denominator at the first use. A powerful pointwise estimate can leave a short band or an irregularly weighted window uncontrolled. |
| [FINOGA.THM003](../Edition/Chapters/Finoga.md#FINOGA.THM003) | 610 | 1 | A sharp first loss for any finite list of binary tests. Keep the example beside it. The two envelopes differ at order three. |
| [FINOGA.THM004](../Edition/Chapters/Finoga.md#FINOGA.THM004) | 732 | 116 | Exact characterization in a restricted family of shifts for every prime from five onwards. It does not characterize distant translations. |
| [LAUNCH.THM001](../Edition/Inserts/CH08.THM011.md) | 836 | 116 | A terminal result can deserve a prominent place. Figure 8.15 and the leading constant exhibit nearly complete loss of exchangeability from a single retained label. |

The most useful new illustration for readers is [FINOGA.EX002](../Edition/Chapters/Finoga.md#FINOGA.EX002). It is an example, outside both numbered rankings. The same ten counts give a lower bound of zero on distinct sites and three on intervals. Nothing in that comparison licenses multiplying two independent-looking estimates. The physical geometry restricts which placements have to be considered.

## Session 102 · Which cost belongs on the window?

[The middle four books](../Edition/Review/MiddleFour.md) account for 276 ranked results in 546 records when assigned by primary chapter, including the inserts. In the complete guide 344 lemmas and 665 theorems have two ranks and 750 other claims have no numerical place. Independent sorting and removal of successive undominated sets reproduce all 1,009 rank pairs and 21 layers. The strongest power score is shared by 116 results. The [357 manuscript occurrences](SourceRanking.md) retain their separate evidence.

| Primary proof | Usefulness | Power | Editorial decision |
| --- | ---: | ---: | --- |
| [CH20.LEM006](../Chapters/CH20.md#CH20.LEM006) | 4 | 461 | Reuse this elementary test of the denominator whenever changing a prime horizon. Equal counts can be compared with unequal reference populations. |
| [CH10.LEM001](../Chapters/CH10.md#CH10.LEM001) | 6 | 117 | Establish the parent and the observation before using any deficit. |
| [CH14.LEM001](../Chapters/CH14.md#CH14.LEM001) | 12 | 117 | Keep the two primitives here. The choice of endpoint appears again at a prime square. |
| [CH22.LEM003](../Chapters/CH22.md#CH22.LEM003) | 12 | 117 | Use positivity for mixtures of projection errors. Keep the random translation visible. |
| [CH13.THM001](../Chapters/CH13.md#CH13.THM001) | 20 | 1 | Signed conservation transports the bias through the two-colour boundary without an independence assumption. |
| [CH18.LEM001](../Chapters/CH18.md#CH18.LEM001) | 20 | 1 | The circular test charges both ends of a sector. Reuse it for each labelled prime instead of rederiving the column estimate. |
| [FOLD.THM001](../Edition/Inserts/CH14.THM001.md) | 534 | 1 | The two sharp coefficients hold for arbitrary weights on an odd clock. The classification of extremizers has the additional coprimality assumption. This belongs beside the opening despite few direct users. |
| [GAIN.THM001](../Edition/Inserts/CH10.THM002.md) | 837 | 117 | The price at a digit is sharp in its stated experiment. Changing the population would invalidate the sum of increments. Place it beside the local chain rule. |

For a first reading, use [the example at 23](../Edition/Inserts/CH20.LEM001.md#FOLD.EX001) to choose between these routes. The two-pivot bound is optimal with its fixed observations. With different observations the average over all pivots can cost less. Compare the two at each history. The example itself carries no rank.

## Session 103 · What a single digit can tell us

There are 446 entries with a home in [Books VIII–IX](../Edition/Review/LastTwo.md). Their 262 ranked results divide as 74, 22, 78, 47 and 41 in chapter order. The positions here refer to the full 1,015 at this checkpoint. The two numbers in each row are ranks, with ties. A theorem used once to recover a whole mask can have a lower use score than a lemma applied at every threshold.

| Read or review | Use | Power | What the reader needs |
| --- | ---: | ---: | --- |
| [CH25.LEM001](../Chapters/CH25.md#CH25.LEM001) and [CH25.LEM002](../Chapters/CH25.md#CH25.LEM002) | 6 | 120 | First price the union on one common address. Then control what a new prime can strike. The second step needs the earlier sieve. |
| [CH26.LEM009](../Chapters/CH26.md#CH26.LEM009) | 20 | 465 | Check the discarded smooth integers when moving to uncapped exponents. A small change in a half-window can change the sign. |
| [CH23.LEM009](../Chapters/CH23.md#CH23.LEM009) | 51 | 1 | Specify the action on the names in each draw. A shuffle of positions alone permits dependence of the wrong sign. |
| [CH23.THM019](../Chapters/CH23.md#CH23.THM019) | 51 | 120 | Compare the joint report with both separate reports before adding prices for successive questions. |
| [CH24.LEM001](../Chapters/CH24.md#CH24.LEM001) | 75 | 1 | Lower bounds on undetected support depend on which projections the observer keeps. |
| [CH27.THM003](../Chapters/CH27.md#CH27.THM003) | 75 | 465 | Distinct forbidden offsets price two twin tests on a shared address. |
| [ANSWER.THM001](../Edition/Inserts/CH27.COR011.md#ANSWER.THM001) | 535 | 120 | A sharp estimate converts the exchange cost to the decrease in disagreement. Read this before the two recovery criteria. |
| [FOLD.THM002](../Edition/Inserts/CH23.THM031.md#FOLD.THM002) | 617 | 1 | The cut computes the exact optimum over all splittings priced by these two bounds. It need not give the true strike count. |
| [ROLE.THM001](../Edition/Inserts/CH24.LEM008.md#ROLE.THM001) | 739 | 465 | The uniform rate for two draws uses a retained unit. The corollary at $9/8$ compares that rate with a lower bound for late mass. |
| [ANSWER.THM002](../Edition/Inserts/CH27.COR011.md#ANSWER.THM002) | 739 | 1 | The exact range along one path needs the remainder in the sibling counts. Free choice of binary leaves proves sharpness. |
| [ANSWER.THM003](../Edition/Inserts/CH27.COR011.md#ANSWER.THM003) | 739 | 1 | With the counts oriented by their total, nested row supports determine the entire mask. A diagonal switch certifies ambiguity. |
| [COORD.THM001](../Edition/Inserts/CH25.THM005.md#COORD.THM001) | 843 | 465 | This estimate ends a route. It gives a controlled change of sign for a block total as one common shift grows. |

For a first reading start with [the two lists of mixed lines](../Edition/Inserts/CH27.COR011.md#ANSWER.EX002). Ask which of the observations fixes the orientation of a failure. Return to the high-use pair in Chapter 25 when the task is to bound the number of failures before seeing those lists.
