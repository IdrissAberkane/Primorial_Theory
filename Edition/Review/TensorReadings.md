# Square windows, two boundary tests and one-bit polls

## Scope of the contextual decisions

The [reading ledger](readings.tsv) records 49 named lines in [CRT Haarness](../../NextVersion/Primorial_Theory_CRT_Haarness.tex) and 45 in [Nested Primorial Tensors](../../NextVersion/Nested_Primorial_Tensors.tex). All 94 source addresses were checked against their line digests including the second occurrence of the text at CRT L6925 and L11813. These lines include statements of problems, proofs, repeated summaries, index terms and two bibliography entries. The counts measure reviewed passages. They do not measure independent questions.

The [declaration inventory](../../NextVersion/manuscripts.tsv) and [Tensor decisions](Tensor.tsv) agree on 321 CRT and 260 NPT identifiers. Of the 94 lines, 35 fall inside the declared statement spans. The rest draw on the surrounding proofs and exposition, including summaries without individual identifiers. Use [the existing section review](Tensor.md) for the other declarations. The direct keys below are in [the atlas](../atlas.psv).

## Certification, reflection and the meaning of Legendre

The name Legendre here refers to a divisibility certificate. Its appearance does not introduce a problem about a prime between consecutive squares. CRT.S01, S02, S04, S07, S09 and S19 run from the unit test to the safe interval. A complete block and its lift have exact local counts, by PARK.LEM001. At $P=p\#$ and next prime $q$, PARK.THM002 uses $2\le n<q^2$. The first composite to pass is $q^2$. The long count ending at $p^2$ omits the tested primes even if taken from 2. See **scope-lift**, **parking-4**, **long**, **decay** and **later-layers**.

CRT.THEOREM046 and CRT.COROLLARY023 give **scope-reflect**. CRT.FAILEDCLAIM001 and the CRT.S17 table require **scope-mirrors**. Reflecting $[2,p^2]$ instead of $[1,p^2]$ removes a permitted pair of endpoints. Counting only the permitted population gives these values by direct trial division.

| Cutoff | Permitted in either cut | Permitted primes on high side |
| ---: | ---: | ---: |
| 5 | 6 | 6 |
| 7 | 11 | 9 |
| 11 | 25 | 15 |
| 13 | 33 | 14 |
| 17 | 54 | 21 |

At 5 the ranges overlap, the entire high interval is safe, and the prime 5 itself is missing from its filtered count. The high cut has seven raw primes. The caption at CRT L12201 therefore needs an exception. At 7 exactly $187$ and $169$ spoil the high count. Nothing in this enumeration proves a limiting high precision. PARK.PROP001 separately treats unequal class counts on a single cut. A reflection comparing two different cuts cannot decide that question.

## Two scales of alignment

CRT.S10 L6770 and L6925 and CRT.CONJECTURE007 at L11813 use a deleted fraction of the full moving prime row. TENSOR.THM004 gives the estimate when the fraction vanishes. The analytic input concerns the strict moving list. A small fixed sample or an arbitrary remaining population need not be centred. CRT.S12 and S18 require a declared alignment test in addition to a program length. In particular at odd block length the prefix counterexample has density $\lfloor N/2\rfloor/N$.

CRT.CONJECTURE012 at L12009 concerns nearness, which calls for specifying both the axes and their offsets. PARK.THM007 handles fixed intersections. TURN.THM004 and TURN.THM006 cover a single moving-square test and its terminal bands. [SCOPE.THM001](../Inserts/CH05.PROP003.md) adds the two-boundary experiment. With a *common* offset, the answer is the support of $q-1$. With different offsets on the *same* row, the limiting probability is an integral. The band estimate CH05.THM002 and the prime number theorem supply the two coordinates. The small-radius leading term $4h$ is obtained after the prime limit. An arbitrary shrinking radius permits an absolute vanishing conclusion, without a corresponding relative asymptotic. See **scope-linear**, **scope-joint**, **scope-product** and **scope-shared**.

## A one-bit observation and a whole-window event

CRT.THEOREM104 needs a unit step on the observed quotient. CRT.DEFINITION112 and CRT.THEOREM116 then concern a coarsened pass indicator. The expansion as an asymptotic equivalent has a zero leading term at ratio one. TENSOR.THM003 uses an additive remainder. [SCOPE.THM002 and SCOPE.COR001](../Inserts/CH25.LEM002.md) give the curvature bounds, the necessary and sufficient vanishing criterion, the unconditional uniform cap estimate and the polylogarithmic family extension. See **scope-local**, **scope-poll**, **scope-sieve**, **scope-many** and **scope-void**.

CRT.PROPOSITION007 has two separate consequences. A positive fixed ratio constant needs the empirical asymptotic, which remains open for general admissible tuples. Small binary divergence already follows from the upper half of CH25.LEM002. For growing families the offset span enters the bound on exceptional primes dividing the product of pair differences. Neither proof gives a positive count or a vanishing relative error. Even an entirely empty interval would give vanishing divergence at this resolution. The cost in CH25.COR001 conditions a random whole phase on having zero survivors. It is not the divergence of a single sampled bit.

## Compensation and preserving the marked sites

NPT.DEFINITION077 and NPT.THEOREM091 use $[0,p^2)$ including the zero centre. For a single divisor, TENSOR.THM002 and TENSOR.THM003 give **scope-cut**. The compatible edges in PARK.THM004 prevent regarding different divisors as freely selectable. NPT.S34–35 and the repeated material in S39–40 separate into **scope-benchmark**, **scope-thirteen**, **scope-quotient** and the existing certified count at CH25.PROP002. The exact value $117/14$ in NPT.S34 rounds to $8.357$ at three decimals. The nominal sample at thirteen gives ten successes and the physical sample nine. The converse in PARK.PROP002 is restricted to endpoints above the tested cutoff. The strict condition makes a positive centre a multiple of six, ruling out 1 among its neighbours.

[The conditional growth and turnover proofs](../Inserts/CH25.PROP002.md) use the actual physical length $p^2-p-2$. SCOPE.THM003 gives **scope-frozen** even on a prescribed small subproduct. It compares means for the same selected axes. SCOPE.PROP001 gives **scope-strip**, **scope-increment** and **scope-physical**. The physical change equals incoming whole pairs in the upper strip minus at most one lost pair. Eventual strict growth would imply infinitely many twins. No lower bound ensuring that growth is asserted.

For NPT.THEOREM110–111 and L8701, keep labelled site membership distinct from an invariant definition of the predicate. PARK.THM003 classifies bill-zero arrangements. PARK.THM004 prices departures relative to the minimum over local sets. SCOPE.THM004 measures changed membership even at zero bill. The shifts at 7 are 30 and 180, each with exactly six changed bits. A uniform CRT instruction generates analogous examples with unbounded movement at bounded program length given the cutoff. See **scope-hamming**, **scope-evacuation** and **scope-recipe**. No complexity lower bound follows from a movement count alone.

## Verification

Run [scopes.py](../Checks/scopes.py) and [tensor.py](../Checks/tensor.py) with Python 3. The first checks rational cut endpoints, joint integral evaluations, coincident offsets, binary divergence bounds, the reflected cuts, 5,543 fixed-phase comparisons, physical changes, complete translation searches through eleven and all product passing sets of prescribed sizes through seven. The entropy and integral tests use floating point for logs. All cardinalities and rational comparisons use integers or fractions. The finite checks verify examples and identities. The analytic conclusions use the proofs and their stated inputs.
