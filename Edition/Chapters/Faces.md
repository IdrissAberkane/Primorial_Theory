# Can a void hide from every proper face?

A list can have the right residue counts at every prime and still miss a pattern. How much freedom remains if every proper divisor of the wheel has the right counts? Two axes decide whether a void is possible. The exact size of a partial loss can depend on all of them.

## FACE.THM001 · The largest invisible deficit {#FACE.THM001}

Take $s\ge2$ finite coordinates with the uniform product law $U$. On coordinate $i$ let a nonempty proper subset pass. Write $d_i$ for its passing fraction, $d=\prod_i d_i$ for the global passing fraction, and $a_i=(1-d_i)/d_i$. Number the coordinates so that $a_1\le a_2\le\cdots\le a_s$. Thus the first two have the highest passing fractions. Let $A$ be the event of passing everywhere.

Consider all probability laws $P$ whose projection on **each proper subset** of the coordinates is the uniform product law there. Then

$$
\boxed{\min_P P(A)=d(1-\eta),\qquad
\eta=\min_{0\le 2j\le s}\prod_{i=1}^{2j}a_i.}
$$

In particular a void is possible precisely when $d_1+d_2\le1$. The same minimum holds if one requires only the correct probability of passing on every proper subset.

**Proof.** Classify each observation by its set $F$ of failed coordinates. Its reference cell has mass

$$
u_F=\prod_{i\notin F}d_i\prod_{i\in F}(1-d_i)
=d\prod_{i\in F}a_i.
$$

Put $x=d-P(A)$. The changes in cell masses are forced to be

$$
P(F\text{ is the exact failure set})-u_F=(-1)^{\#F+1}x .
$$

Indeed the two entries differing in one failure flag sum to their reference mass when that flag is forgotten. Successive flips therefore reverse the sign. Even under the weaker hypothesis, inclusion and exclusion on any proper list of flags recovers its exact pattern probabilities from the pass probabilities on subsets. This gives the same pair sums.

For $x\ge0$ only the even cells lose mass. The largest possible $x$ is at most the smallest even-cell mass. At each even size the least product uses the initial segment of the sorted list, giving $x\le d\eta$. The empty product is one.

Conversely set $x=d\eta$. The resulting masses are nonnegative and sum to one. Within each cell use the conditional uniform product law. On forgetting any one coordinate, the two signed changes cancel at every retained point, since they use the same conditional law on the remaining flags. All proper projections therefore agree with the reference.

A void is possible if and only if $\eta=1$. If $a_1a_2\ge1$, every nonempty even product is at least one by pairing its factors. If $a_1a_2<1$, those two factors already obstruct a void. Clearing denominators gives $d_1+d_2\le1$ as claimed. □
**In plain English.** To remove mass at the all-pass corner without changing any face reading, add that mass at each singly failed corner, remove it at each doubly failed corner, and continue alternating. The first even corner to run out of mass stops the operation.

**Worked example.** For the twin mask through 7, the passing fractions at primes $7,5,2,3$ are $5/7,3/5,1/2,1/3$. The sorted odds of failing relative to passing are $2/5,2/3,1,2$. Hence $\eta=\min(1,4/15,8/15)=4/15$. At least $11/210$ of the probability remains at the successful corner, against a reference $15/210$.

This bound is sharp for probability laws. It does not assert that a consecutive interval realises the extremal law. Indeed an unweighted list with all proper projections uniform on a squarefree wheel with at least two primes must have length divisible by every one-prime deletion modulus, hence by their least common multiple, the full period. A consecutive list of that length has exactly the full reference law.

## FACE.COR001 · The energy of a concealed change {#FACE.COR001}

Fix a feasible reduction $x=d\delta$ with $0\le\delta\le\eta$. The minimum energy $\mathbb E_U[(P/U-1)^2]$ under the same proper-face conditions is

$$
\frac{\delta^2}{\prod_i a_i}.
$$

**Proof.** Conditional averaging of $P/U$ inside a cell can only decrease the mean squared deviation from one, with equality for the conditional uniform choice above. The averaged contribution of cell $F$ is $x^2/u_F$. Sum and use $\sum_F1/u_F=\prod_i(1/d_i+1/(1-d_i))$. □

At the extreme twin law the required energy is $(4/15)^2/(8/15)=2/15$. In the language of [CH01.THM002](#CH01.THM002) it is entirely in the interaction of all four axes. Every lower-order term is zero.

## FACE.THM002 · A test on three measured counts {#FACE.THM002}

Let $S_B$ be the number of observations passing on the set $B$ of axes in an arbitrary list of length $L$. Put $d_B=\prod_{k\in B}d_k$ and $D_B=S_B-Ld_B$. Choose two axes $i,j$ and let $B$ be the remaining axes. Write $Bi$ for $B\cup\{i\}$, and likewise for $Bj$ and $Bij$.

$$
S_{Bij}=L d_B(d_i+d_j-1)+D_{Bi}+D_{Bj}-D_B+N,
$$

where $N$ counts observations passing on $B$ and failing **both** additional tests. In particular a void requires

$$
\boxed{D_B-D_{Bi}-D_{Bj}\ \ge\ Ld_B(d_i+d_j-1).}
$$

**Proof.** Among the $S_B$ observations, inclusion and exclusion gives $S_{Bij}=S_{Bi}+S_{Bj}-S_B+N$. Insert the three references and use $N\ge0$. □

If all three absolute errors are bounded by $E$ and $d_i+d_j>1$, a void forces $E\ge Ld_B(d_i+d_j-1)/3$. This test works on the prescribed window, without any random shift.

**Return to the eighteen positions.** At $[72,90)$ the tests at 2 and 3 retain $77,83,89$. Adding 5 leaves $77,89$. Adding 7 instead leaves $83$. Thus $S_B=3$, $S_{B5}=2$, $S_{B7}=1$ and $N=0$. The signed errors are $0,1/5,-8/7$. Their combination is $33/35$, exactly the required $18\cdot11/210$. Even though two separate projections have hits, the hits never meet.

![On the eighteen positions beginning at 72, three starts pass the tests through 3. Two survive the additional test at 5 and the third survives the test at 7.](../Figures/faces.svg)

## FACE.THM003 · The price of order on eighteen sites {#FACE.THM003}

Keep the same twin test on the four axes $2,3,5,7$. Give the population total mass 18. Require the complete test to be empty. How small can the largest discrepancy on the **proper** tests be? Write

$$
E=\max_{\varnothing\ne B\subsetneq\{2,3,5,7\}}\lvert S_B-18d_B\rvert.
$$

The answer depends on what the eighteen units of mass are allowed to do.

| Population | Minimum $E$ in counts | A test attaining the maximum at an optimum |
| --- | ---: | --- |
| Freely divisible weights | $11/35$ | Pass at 2 and 3 |
| Eighteen individual observations with repetitions allowed | $4/5$ | Pass at 2, 3 and 5 |
| Eighteen consecutive integers | $8/7$ | Pass at 2, 3 and 7 |

**Proof for weights.** The three-face inequality gives $3E\ge33/35$. The following two witnesses prove the first two upper bounds. The row label lists exactly the failed tests. For example $25$ denotes failure at 2 and 5. All these patterns exist by independent choice of residues and the Chinese remainder theorem. The middle column is in units of $1/35$ of a count. The right column is in whole counts.

| Failures | $35$ times the weight | Multiplicity |
| --- | ---: | ---: |
| None | 0 | 0 |
| $2,3,5,7$ separately | $79,124,64,52$ | $2,4,2,1$ |
| $23,25,27,35,37,57$ | $67,7,0,37,13,0$ | $2,0,0,0,0,0$ |
| $235,237,257,357$ | $72,43,8,25$ | $3,1,1,2$ |
| $2357$ | 39 | 0 |

The weight column sums to 630. To check a test $B$, add entries whose labels contain no digit of $B$. For the four triples the weight error is $-11/35$ each. The errors on $23$ and $35$ are $11/35$ and $5/35$ respectively. All other nonempty proper errors vanish. This attains the lower bound.

**Proof for whole observations.** If $E<4/5$, the integral count on $23$ is exactly three. The counts on $235$ and $237$ are at least two each because their expectations are $9/5$ and $15/7$. They would overlap, contradicting emptiness. For the achieving multiplicities the single, pair and triple counts, in the orders just listed, are

$$
(9,6,10,13),\quad (3,5,6,3,4,8),\quad (1,2,4,2).
$$

Subtracting the reference values gives largest absolute error $4/5$.

**Proof for consecutive sites.** In a period the passing starts are

$$
11,17,29,41,59,71,101,107,137,149,167,179,191,197,209.
$$

Thus an empty list of length 18 must start in $72,\ldots,83$ or $108,\ldots,119$. The reflection $x\mapsto-2-x\bmod210$ preserves every test and pairs the two ranges. On $[72,90)$ the counts in the same order are

$$
(9,6,11,13),\quad (3,5,6,4,4,7),\quad (2,1,3,2).
$$

The largest error is $8/7$. On moving the start from 72 to 73 the test at 5 and 7 loses 72 and gains no hit. From 73 to 83 the ten departing sites and their partners eighteen steps later have the same pass flags for this joint test, as reduction modulo 35 shows. The count stays six against the reference $54/7$. This forces error $12/7$. Consequently the only optimal starts are 72 and 119 modulo 210. $\square$

**In plain English.** On every one of these populations the full mask loses exactly $9/7$ hits. Allowing fractions, requiring whole observations, and placing the observations in arithmetic order give three different prices on the smaller tests. In the last step even the cheapest void must leave an error greater than one on some proper projection.

## Discrepancy blowout charts for missing intersections

| Problem | Window | Reference | Log term | Budget | Required change |
| --- | --- | --- | --- | --- | --- |
| [Perfect proper projections](#FACE.THM001) | Product of $s$ axes | $d$ | Direct counting | At most $d\eta$ removable | Void requires $\eta=1$ |
| [Energy of a hidden loss](#FACE.COR001) | Same experiment | Uniform product | None | Squared density error | At least $\delta^2/\prod_i a_i$ |
| [Three observed faces](#FACE.THM002) | $L$ labelled sites | $d_B$ | None | Three signed discrepancies | At least $Ld_B(d_i+d_j-1)$ in combination |
| [Freely divisible trials](#chart-face-weights) | Mass 18 | Four twin tests | None | Void with fractional labels | $E\ge11/35$ |
| [Whole trials](#chart-face-integral) | 18 labels | Same mask | None | Integral counts | $E\ge4/5$ |
| [Ordered trials](#chart-face-ordered) | 18 consecutive integers | Same mask | None | Only the start varies | $E\ge8/7$ |

The point of the three-count row is to transfer the obstruction to simpler counts. If those counts are themselves just as hard to control, the identity gives a precise remaining task.

**What changes in integer order?** A probability law on the wheel with every proper projection uniform can still assign zero mass to a consecutive run of positions. The [sharp run threshold](#chart-invisible-run) is 42 sites on the wheel of 210. The [energy chart](#chart-visible-cost) gives the first unavoidable price and the [interactive calculation](#GAP.THM002) gives it for every run length.
