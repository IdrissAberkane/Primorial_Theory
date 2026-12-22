# What a weighted window can hide

The units modulo twelve sit at $1,5,7,11$. The gaps between them contain $3,1,3,1$ empty sites. A weight at most two can place twelve votes in the two long gaps. A thirteenth vote has to open another gap. If the weight is allowed to rise by a total of five units, exactly thirteen votes can disappear.

To measure a window we need to know how often its weight rises, what it can reach and where it is allowed to lie. One large interval can contain the support of a weight that changes at every site.

## The exact price of a run

### WEIGHT.LEM001 · Balancing two unions of intervals {#WEIGHT.LEM001}

Take a finite line of sites or a finite cycle. On the line, extend all vectors by zero outside. On the cycle, use cyclic differences. For any vector $w$ define
$$
 J(w)=\sum_i(w_i-w_{i-1})_+=\frac12\sum_i\lvert w_i-w_{i-1}\rvert.
$$
For an indicator write $j(E)=J(\mathbf 1_E)$. A proper nonempty set on the cycle costs one per run, and the whole cycle costs zero. On the line each nonempty run costs one, including a run touching an endpoint.

For any real scores $f_i$ let
$$
 F_f(k)=\max_{j(E)\le k}\sum_{i\in E} f_i,\qquad k=0,1,\ldots .
$$
The empty choice is available. The marginal gains $F_f(k+1)-F_f(k)$ are nonnegative and nonincreasing. Write $F_f(x)$ for linear interpolation between successive integers. On a cycle with $\sum_i f_i=0$, complementation gives $F_f=F_{-f}$.

**Proof.** Let $u=\mathbf 1_A+\mathbf 1_B$. We can write the same vector as $\mathbf 1_C+\mathbf 1_D$ with
$$
 \max(j(C),j(D))\le\left\lceil J(u)/2\right\rceil,\qquad
 J(u)\le j(A)+j(B).
$$
The second inequality follows by subtraction and the triangle inequality. To see the first, cut the cycle at a zero if there is one. On the line, take a positive block of $u$ containing $r$ runs at height two. The block costs $1+r$ rises. If $r=0$, give it all to either set. Otherwise give every height-two site to both sets. Give any initial and final strings of ones each to one set. This starts one run for each set by the first double site and adds no start at the end. On each intermediate string of ones choose freely which set to interrupt. Exactly that set starts one further run on returning to height two. Thus after paired starts the remaining starts can be divided as evenly as possible. On a cycle with no zero and both heights present, assign each intervening string of ones in just this way. Each interruption contributes one start and there are no other starts. Constant cycles are immediate.

Use maximizers at $k-1$ and $k+1$ for $A,B$. Then $C,D$ both cost at most $k$ and preserve the sum of the two scores. This proves concavity. Enlarging the allowance proves monotonicity. ∎

**Computing the chart.** On a line scan the sites, keeping the best score for each exact number of starts and last bit. Start with bit zero and count zero. Appending a bit $b$ adds $bf_i$ and increments the count only for a change from zero to one. For a cycle try both first bits, charge all interior transitions and include the last-to-first transition at closure. Take the best feasible entry. This recurrence enumerates all choices by their last bit and uses $O(k+1)$ working entries to find $F_f(k)$.

### WEIGHT.THM001 · Exact discrepancy at a height and variation budget {#WEIGHT.THM001}

Suppose $0\le w_i\le H$ and $J(w)\le K$, with $H>0$ and $K\ge0$. On either domain
$$
 \boxed{\quad\max_w\sum_i w_i f_i=H F_f(K/H).\quad}
$$
This holds for real weights and also for integer weights when $H,K$ are integers. For maximum absolute discrepancy take the larger answer for $f$ and $-f$. For a survivor indicator $g$ of reference density $d$, the score $f=d-g$ measures a **deficit** relative to the weight actually placed.

**Proof.** For $0\le t<H$ let $E_t=\{i:w_i>t\}$. Then
$$
 \int_0^H\mathbf 1_{E_t}\,dt=w,\qquad
 \int_0^H j(E_t)\,dt=J(w).
$$
Each rise crosses precisely that much height. The score is at most the integral of $F_f(j(E_t))$. Apply [concavity](#WEIGHT.LEM001) and monotonicity. Conversely write $K=Hk+r$ with $k$ an integer and $0\le r<H$. Take maximizing indicators at $k$ and $k+1$ with coefficients $H-r$ and $r$. Their sum with these weights respects the cap even on overlaps. Subadditivity gives cost at most $K$. Its score gives equality and for integral budgets the construction is integral. ∎

On a line each superlevel family with at most $k$ runs therefore costs at most $H F_f(k)$, with equality possible using one maximizer at every level. Even a [single supporting interval](#chart-cut-support) allows larger costs. On $2m$ consecutive sites with $g$ marking odd sites, the weights $1+g$ give a surplus $m/2$ against density $1/2$. Here $H=2$ but $J=m+1$. For $m=33$ the surplus is $33/2$, already larger than eight times the product of height, support count, number of taboo classes and binary depth, which is $16$.

**Prescribing the total weight.** For real weights with $\sum_i w_i=A$, the exact maximum is $H$ times the largest third coordinate of a point in the convex hull of
$$
 \left(\#E,\ j(E),\ \sum_{i\in E}f_i\right)
$$
whose first coordinate is $A/H$ and second coordinate is at most $K/H$. An empty feasible slice means the request is impossible. Indeed the level integral gives such a point. Conversely any convex mixture gives a weight by averaging indicators and multiplying by $H$, with variation bounded by convexity. For integer weights and integer $H$, replace the convex mixture by an average of exactly $H$ indicators with repetitions. Use the integer levels in the forward direction. This last distinction matters even with integer budgets. A two-site cycle with $H=1$, $A=1$, $K=0$ admits constant weight $1/2$ and no integral weight.

### WEIGHT.COR001 · How much mass can vanish? {#WEIGHT.COR001}

Let $g$ be binary with at least one survivor. List the lengths of its zero runs on the chosen domain as $\ell_1\ge\ell_2\ge\cdots$, padded by zeros. Define $G(k)=\sum_{i=1}^k\ell_i$ and interpolate linearly. Under the same cap and rise budget, the greatest nonnegative mass that can be placed with $\sum_i w_i g_i=0$ is
$$
 \boxed{\quad A_{\max}=H G(K/H).\quad}
$$
Thus the least rise budget for a specified void mass $A$ is the smallest $K$ with $A\le H G(K/H)$, taking integer $K$ for integral votes with integer $H,A$. If $A>H\sum_i\ell_i$ the cost is infinite. On a line with no survivor use a single gap of the whole length. On a cycle with no survivor the real constant weight costs zero and carries any mass up to the cap times the period. For integer weights there, a nonmultiple of the period within that range costs one rise, by using two adjacent heights with the higher entries consecutive.

**Proof.** Every positive level of a weight avoiding the survivors must lie inside the gaps. A union of at most $k$ runs can use at most $G(k)$ sites, attained by taking the longest gaps. Integrate and interpolate as in [the height theorem](#WEIGHT.THM001). For a smaller mass, fill successive gaps to height $H$ and then fill the last gap uniformly to the required fractional height. With integer votes use the floor of that height and place the leftover units consecutively at one end. The rise cost on this gap is exactly the ceiling of its average height. ∎

This refines the [uncapped minimum](#BOUND.THM001). On the twelve-cycle, $H=2,K=5$ gives $2G(5/2)=13$. Those thirteen missing votes cost $13/3$ in expected survivor count at density $1/3$. In fact the maximum deficit even when survivors may be used is still $13/3$. For $f=1/3-g$ the values $3F_f(k)$ at $k=0,1,2,3,4$ are $0,3,6,7,8$. To check them, an optimal nonempty proper set may fill each gap it touches and discard isolated survivor runs. Joining two gaps across a survivor costs two score units. With $j$ gaps and at most $k$ runs it costs at least $2(j-k)_+$. The sum of the $j$ longest lengths less this cost gives the claimed upper bounds and the separate longest gaps attain them.

| Test | Window | Reference | Scale | Budget | Sharp effect |
|---|---|---|---|---|---|
| [Successive runs](#chart-weight-runs) | Line or cycle | Scores $f$ | Each new run | $k$ runs | Nonincreasing gains of $F_f$ |
| [Height and rises](#chart-weight-cap) | Same | Deficit $d-g$ | Height $H$ | $J\le K$ | $H F_{d-g}(K/H)$ |
| [Total fixed](#chart-weight-mass) | Same | Mass $A$ | Height $H$ | $J\le K$ | Upper boundary of the indicated slice |
| [Void mass](#chart-weight-gaps) | Zero runs $\ell_i$ | No survivors used | Height $H$ | $J\le K$ | $H G(K/H)$ |
| [Units modulo twelve](#chart-weight-dozen) | One cycle | $d=1/3$ | $H=2$ | $K=5$ | $13$ missing votes, deficit $13/3$ |

## Overlap and the choice of period

### WEIGHT.THM002 · The fewest physical intervals realizing a histogram {#WEIGHT.THM002}

Let $g$ be a periodic indicator on the integer parameter, with period $P\ge1$ and actual mean $d$. For finite nonnegative weights $w$, set $A=\sum_i w_i$ and fold by
$$
 U_c=\sum_{i\equiv c\bmod P} w_i,\qquad
 \Delta(w)=\sum_i w_i(g(i)-d)=\sum_{c\bmod P}U_c(g(c)-d).
$$
For a prescribed nonnegative **integer** histogram $U$ on the cycle, the minimum number of disjoint integer intervals whose union folds to $U$ is
$$
 \boxed{\quad\max\left(\mathbf 1_{A>0},J(U)\right),\qquad A=\sum_c U_c.\quad}
$$
There is no bound on the span of the union. For nonnegative real histogram entries the infimum of $J(w)$ among all nonnegative finite lifts is $J(U)$, attained except for a strictly positive constant histogram.

**Proof.** Folding sums corresponding differences, so $J(U)\le J(w)$. For an indicator on the line the latter is the number of runs. A positive constant integer histogram with value $a$ is obtained by one interval of length $aP$.

For a nonconstant histogram subtract its minimum $a$ and cut at a zero of the remainder. Decompose the remainder by its successive levels into positive multiples of proper arc indicators. Their coefficients sum to $J(U)$ by [the level formula](#WEIGHT.THM001). For integral values use unit coefficients. Extend one such interval by $aP$ sites at its right end. This restores the constant part. Translate the intervals by multiples of $P$ to put a gap between any two, preserving all folded counts. For real values and $a>0$, take one coefficient $\alpha>0$, choose a positive integer $b$ with $a/b\le\alpha$, and split off the coefficient $a/b$. Extend just this piece by $bP$ sites. The same separation realizes the required rise budget. If $U$ is constant $a>0$, an interval of length $bP$ and height $a/b$ approaches cost zero. Every nonzero finite weight must rise somewhere. ∎

On a cycle of length six, $U=(2,2,1,1,2,2)$ costs one physical interval. The ten sites $[4,14)$ give exactly these multiplicities. In contrast, if $[0,4)$ and $[2,6)$ are specifications of a **set union**, first merge them to get one full period. If each specification casts votes, the histogram is $(1,1,2,2,1,1)$. For a test marking residue two, the set union has discrepancy zero and the pooled votes have discrepancy $2-8/6=2/3$.

**Sharp union price.** Write $D_*=\max_I\lvert\Delta(\mathbf1_I)\rvert$ over cyclic arcs. For $r$ physical runs with no span restriction the maximum absolute discrepancy is exactly $rD_*$. Add the individual bounds and repeat a maximizing arc at separated translates by $P$. If $D_*=0$ every interval gives zero. Within one prescribed period with the ends identified, the maximum for at most $r$ runs is instead $F_{g-d}(r)$. These statements extend to a common progression by using its index. A cap on physical weights need not survive folding.

### WEIGHT.PROP001 · A literal class price that detects overlap {#WEIGHT.PROP001}

On $x=a+bt$ first [pull tests back](#TARIFF.LEM001) to the parameter $t$. Drop constant passes. Constant failure forces density zero. For the remaining argument assume no constant failure, use the actual joint mean $d$, and take $P$ to be the least common multiple of the remaining test moduli, or one for the empty list. Let $R$ be the sum of the numbers of distinct forbidden classes within the individual tests. As in [the common-factor test](#CUT.THM001), select a nonempty subset of tests and one forbidden residue in each. Retain a selection $\sigma$ only when its congruences agree pairwise modulo the common divisors. Let $D_\sigma$ be the least common multiple of the selected moduli, and $c_\sigma$ the resulting unique class modulo $D_\sigma$. For any divisor $D$ of the common period let $U^{(D)}$ be the histogram folded modulo $D$. Then
$$
 \Delta(w)=\sum_\sigma(-1)^{\#\sigma}
       \left(U^{(D_\sigma)}_{c_\sigma}-A/D_\sigma\right),
 \qquad
 \lvert\Delta(w)\rvert
 \le\sum_\sigma (1-1/D_\sigma)J(U^{(D_\sigma)}).
$$
In particular for a void with $Ad>0$ the full-period rise $J(U)$ is positive and
$$
 \boxed{\quad R>\log_2(1+Ad/J(U)).\quad}
$$
This is a necessary class count. Its denominator uses the **folded** weights. The height-and-rise prices instead optimize the weights for a **fixed** test.

**Proof.** Expand the product of pass indicators on the weighted sample and on a whole period. Each compatible selection gives one residue test. The range of any cyclic vector is at most its total rise. Subtract the average from one entry by summing its differences against the other $D-1$ entries and dividing by $D$. This gives the inequality, with equality in that single-class coefficient for a vector supported on one cell. Folding once more can only decrease the total rise. There are at most $\prod_i(1+u_i)-1\le 2^R-1$ selections, where $u_i$ counts forbidden classes in test $i$. Every factor $1-1/D_\sigma$ is strictly less than one. A positive loss needs a nonconstant histogram and at least one selection. ∎

For example take $x=1+6t$, disallow $7\bmod12$ and $7\bmod18$. The forbidden parameter classes are $1\bmod2$ and $1\bmod3$. On $t=0,\ldots,5$ use weights $(0,1,0,1,2,1)$. The support is empty of survivors, $A=5$, $d=1/3$. The forbidden weights are 3 and 3, with one vote in the intersection. Thus
$$
 \Delta=-(3-5/2)-(3-5/3)+(1-5/6)=-5/3 .
$$
The terms using the two separate axes would overcharge the deficit by $1/6$.

There is no general replacement of $D_*$ by eight times the literal class count times the logarithmic depth. The [concentrated wheel](#TARIFF.THM003) gives a [half-period discrepancy](#chart-half-concentration) larger than any constant times that product on one interval. Using step one and moving the origin gives the same failure for an initial interval of progression indices. Repeating separated copies reproduces that ratio after division by the number of runs. A valid estimate with measured sibling imbalances is [the two-boundary bound](#TARIFF.THM001).

The [longest-gap estimate](#SCAN.THM001) also bounds a partial count from below, even for clocks with shared factors. Its [equality case](#SCAN.COR001) determines every excluded class at the minimum global density.

### WEIGHT.COR002 · Weighting an initial low label before a progression {#WEIGHT.COR002}

Fix a low label $a$ on the wheel $Q=BD$ and give the starts $a+Bz$, $0\le z<D$, nonnegative weights $w_z$ of total $A>0$. Add $d_0i$ for a fresh uniform index $0\le i<L$. For an occupied final row $r\bmod B$, put $t=\gcd(d_0,B)$. Let $i_0$ be the least compatible index and $k$ the number of such indices. Set $c=(a+d_0i_0-r)/B$. For a test $G$ on quotient cells with uniform mean $\bar G$, define
$$
 f_r(z)=\frac1k\sum_{i=0}^{k-1}G(z+c+(d_0/t)i)-\bar G.
$$
The conditional test error is $\sum_z w_z f_r(z)/A$. At fixed mass $A$, cap $H$ and rise $K$ on the quotient cycle, its exact maximum follows from the mass slice of [WEIGHT.THM001](#WEIGHT.THM001), divided by $A$.

**Proof.** The [retained index rule](#STEP.LEM001) gives the same $k$ for every start because its low label is fixed. Conditional weighting therefore preserves $w_z/A$. Each of the $k$ quotient translations preserves the uniform law, giving the centering. If the starting labels vary, the retained lengths can differ and the same normalization can fail. ∎

Take $Q=12,B=3,a=0,d_0=1,L=4$. Test quotient zero with a single initial vote. In row zero the two shifts are 0 and 1, so the greatest surplus over $1/4$ is $1/4$. In row one the only shift is zero and the greatest surplus is $3/4$. A condition on [every occupied row](#STEP.COR001) is stronger than one on the longest row.

| Test | Window | Reference | Scale | Budget | Discrepancy or minimum |
|---|---|---|---|---|---|
| [Lift an integer histogram](#chart-weight-lift) | Free span | $U$ on period $P$ | Cyclic rises | Nonzero mass | $\max(1,J(U))$ intervals |
| [Real lift](#chart-weight-real) | Free span | $U$ | Physical rises | Nonnegative weights | Infimum $J(U)$ |
| [Overlap](#chart-weight-overlap) | $[0,4),[2,6)$ | One mark in six | Period six | Pool or merge | $2/3$ or zero |
| [Free union](#chart-weight-union) | $r$ separated runs | True mean | Interval maximum $D_*$ | Free span | Exactly $rD_*$ |
| [Index union](#chart-weight-ap) | One common AP | Accessible mean | Effective period | $r$ runs | Exactly $rD_*$ at free span |
| [Literal classes](#chart-weight-classes) | Void of mass $A$ | $d>0$ | Folded rise $J(U)$ | $R$ | $R>\log_2(1+Ad/J(U))$ |
| [Nonunit progression](#chart-weight-nonunit) | Six indices | $1/3$ | $2,3,6$ | Five votes | $\Delta=-5/3$ |
| [Conditional row](#chart-weight-row) | $k$ retained shifts | $\bar G$ | Quotient cycle | Mass $A$ | Score for $f_r$ divided by $A$ |

## What an added prime can do

### WEIGHT.PROP002 · Mean, range and energy of a fresh deletion {#WEIGHT.PROP002}

Keep the weighted sample fixed. Introduce a prime $q$ coprime to the old period, and forbid $u$ residues there. Write $x=u/q$. Let $B_r$ be the old survivor weight in residue $r\bmod q$, $S=\sum_r B_r$ and $\Delta=S-Ad$. For a forbidden set $T$,
$$
 \Delta'=(1-x)\Delta-\sum_{r\in T}(B_r-S/q).
$$
The greatest possible decrease in the count is the sum of the $u$ largest entries of $B$, and the least is the sum of the $u$ smallest. If the set is uniform among **all** $u$-subsets, then
$$
 \mathbb E\Delta'=(1-x)\Delta,\qquad
 \mathbb E(\Delta')^2=(1-x)^2\Delta^2+
 \frac{u(q-u)}{q(q-1)}\sum_r(B_r-S/q)^2 .
$$
Thus the mean square rises precisely when the extra term exceeds $x(2-x)\Delta^2$. The mean formula still holds for a uniform translate of a prescribed set. In that experiment use the mean squared centered sum over just those translates for the extra term.

**Proof.** The new density is $(1-x)d$ by coprimality. Subtract the actual deleted weight, as in [the one-axis identity](#TARIFF.PROP005). Sorting gives the extremes. An individual residue is selected with probability $u/q$, and two distinct residues with probability $u(u-1)/(q(q-1))$. Expand the square, using that the centered entries sum to zero. A uniform translate preserves the first probability but can change the second. ∎

For example take $q=5$ and old survivor weights $(1,1,0,0,0)$. For two forbidden classes the extra term is $9/25$ under uniform subsets. Translating $\{0,1\}$ gives deleted counts $2,1,0,0,1$, with variance $14/25$. Translating $\{0,2\}$ gives $1,1,0,1,1$ in a suitable order, with variance $4/25$. The information added by the new prime is the same in all three experiments.

### WEIGHT.THM003 · A single exclusion can move a sibling contrast without bound {#WEIGHT.THM003}

Through a prime $p$, forbid one residue at every prime and put $P=p\#$ and $\rho=\prod_{\ell\le p}(1-1/\ell)$. Split $[0,P)$ recursively into halves of lengths differing by at most one. For every sufficiently large $p$ there is an equal split in this tree and a choice of the old residues such that forbidding just zero at the next prime $q$ changes the left-minus-right survivor count by at least
$$
 \left(\sqrt{2\lambda_2}+o(1)\right)p\sqrt{\rho},
 \qquad \lambda_2=1-e^{-\gamma}(3-2\log 2)>0.
$$
This concerns the **change of the signed contrast**. The parent-centered excess of the left child changes by half as much.

**Proof.** Choose depth $j$ so that $2qp^2\le P/2^j<4qp^2$. Such $j\ge2$ exists eventually by the prime number theorem. At that depth the lengths are the floor and ceiling of $P/2^j$, by induction on the balanced splits. Both occur since $P$ has only one factor two. Select an even length $2L$. Its half has $L\ge qp^2$ and $L\le2qp^2$.

The sites deleted from either half are old survivors among the multiples of $q$. The two lists of multiples are consecutive on a common progression of stride $q$. Their lengths differ by at most one. Trim an outer endpoint if necessary, leaving adjacent lists of equal length $h\in[p^2,2p^2]$. This changes the deletion contrast by at most one.

Now choose a uniform joint shift of the old singleton exclusions. By CRT this gives a uniform starting phase for the unit test modulo $P$, and $q$ is a unit stride. Let $V(l)$ be the variance of a length-$l$ count for that experiment. The two trimmed counts $X,Y$ have the same mean. Their sum has variance $V(2h)$. Hence
$$
 \mathbb E(X-Y)^2=4V(h)-V(2h)=(2\lambda_2+o(1))h\rho.
$$
Indeed the [variance profile](#CH22.THM003) at both lengths uses $\log h/\log p=2+O(1/\log p)$ and the [positive square-scale constant](#CH22.COR003). At least one choice attains the root mean square in absolute value. The endpoint correction is negligible by Mertens' product estimate. ∎

**At the root itself**, take $P=510510=17\#$ and forbid zero throughout. Reflection $n\mapsto P-n$ pairs old units across the midpoint, so the old contrast is zero. The counts of old units congruent to $1\bmod19$ on $[0,255255)$ and $[255255,510510)$ are respectively $2427$ and $2422$. These can be checked by inclusion and exclusion over the divisors $b$ of $P$, counting the unique simultaneous class $0\bmod b$, $1\bmod19$ in each half. The new contrast is $-5$.

### WEIGHT.LEM002 · Random exclusions and the cost of a weighted observation {#WEIGHT.LEM002}

Choose independently at each prime $q\le p$ a uniform set of $u_q$ forbidden residues, with $0\le u_q<q$. Denote the resulting indicator by $g_p$, its mean by $\rho_p=\prod_{q\le p}(1-u_q/q)$ and the discrepancy by $\Delta_p(w)$. The weights are fixed before choosing the sets. Independently form a random divisor $D$ of $p\#$ by including each $q$ with probability $u_q/(q-1)$. Then
$$
 \mathbb E\Delta_p(w)=0,\qquad
 \boxed{\quad\mathbb E\Delta_p(w)^2
 =\rho_p\,\mathbb E_D\sum_{r\bmod D}(U^{(D)}_r-A/D)^2
 \le \rho_p A J(w).\quad}
$$
The identity works for any finite real weights, and the inequality here assumes nonnegative weights on the line. In particular a union of $m$ runs of total length $A$ costs at most $mA\rho_p$ in mean square.

**Proof.** Given a pass at one site, another site at displacement $h$ passes the same test with probability one if $q\mid h$, and $1-u_q/(q-1)$ otherwise. Multiplying gives joint pass probability $\rho_p\Pr(D\mid h)$. Also $\mathbb E(1/D)=\rho_p$. Sum over ordered weighted pairs to obtain the displayed identity. This extends [the singleton projection formula](#CH22.LEM003) by averaging the actual sets as well as their phases.

For one integer interval of length $l$, the squared norm inside the expectation is $r(D-r)/D\le l$, where $r=l\bmod D$, by counting complete turns. Decompose each level of $w$ into runs. The triangle inequality bounds the square root of the projected sum of squares by the integral of the sum of the square roots of the run lengths. Cauchy–Schwarz bounds this by $\sqrt{J(w)A}$, since the total number of runs integrated over height is $J(w)$. The coefficient one cannot be decreased uniformly. One site with unit weight has variance $\rho_p(1-\rho_p)$, and $\rho_p$ can tend to zero. ∎

| Test | Window | Reference | Scale | Budget | Effect |
|---|---|---|---|---|---|
| [Fresh deletion](#chart-weight-delete) | Old weight $S$ | $(1-u/q)d$ | One prime | $u$ classes | Extremes from sorting $B_r$ |
| [Energy change](#chart-weight-energy) | Same | Old $\Delta$ | $x=u/q$ | Uniform subset | Gain iff extra variance exceeds $x(2-x)\Delta^2$ |
| [Subset or shift](#chart-weight-shape) | Two old votes | $q=5$ | Two taboo classes | Same mean | Variances $9/25,14/25,4/25$ |
| [Sibling contrast](#chart-weight-sibling) | Equal halves | One taboo per prime | $q$ next prime | One new class | Change $\gg p\sqrt\rho$ possible |
| [Root at seventeen](#chart-weight-root) | $510510$ cells | Old contrast zero | Two equal halves | Ban $1\bmod19$ | New contrast $-5$ |
| [Random sets](#chart-weight-random) | Weighted observations | $\rho_p$ | Mass $A$ | Rise $J(w)$ | Mean square $\le\rho_p A J(w)$ |

## Can enough added primes force a large loss?

Choose one infinite sequence of independent uniform forbidden sets as in [WEIGHT.LEM002](#WEIGHT.LEM002), now with
$$
 u_q=\min(k,q-1),\qquad k\ge1\ \text{a fixed integer}.
$$
Every prime is active, every local test is proper and the old choices remain fixed at each extension. Write $R_p=\sum_{q\le p}u_q$ and $N_p=p\#$. The prime number theorem and Mertens' product estimate give
$$
 R_p\sim k p/\log p,\qquad \log N_p\sim p,\qquad
 \rho_p\sim c_k(\log p)^{-k},\quad c_k>0 .
$$
For the last relation divide the factors for $q>k$ by $(1-1/q)^k$. Their ratios are positive and $1+O_k(q^{-2})$.

### WEIGHT.THM004 · All short windows and all initial ranges of starts {#WEIGHT.THM004}

Fix $\epsilon>0$. With probability one in the choice of the infinite sequence, for all sufficiently large primes $p$,
$$
 \boxed{\quad
 \sup_{m\ge1}\left(\frac1m\sum_{a=0}^{m-1}
       \max_{I\subseteq[0,p^2)}|\Delta_p(a+I)|^2
       \right)^{1/2}
 \ll_{k,\epsilon}p(\log p)^{(1-k)/2+\epsilon}.\quad}
$$
The maximum is over nonempty integer intervals and $m$ ranges over positive integers. Here $\Delta_p(I)$ means $\Delta_p(\mathbf1_I)$. The range of starts begins at zero. The result also holds with any fixed origin replacing zero. It gives no uniformity over origins chosen after seeing the menu.

**Moments across the prime cutoffs.** Put $X=2^j$ and $H=X^2$. For a fixed finite interval $I$ of length $l$, let $M_p(I)=\Delta_p(I)/\rho_p$. This is a martingale as the successive prime choices through $X$ are revealed. Conditional on the past, each old survivor remains with probability $1-u_q/q$, exactly the factor multiplying the density. Write $M_X$ for the final value at the last prime through $X$ and use the same cutoff convention for $\rho_X$. The [projection estimate](#WEIGHT.LEM002) gives $\mathbb E|M_X|^2\le l/\rho_X$.

For $r=2,4$ the maximum $U=\max_{p\le X}|M_p(I)|$ satisfies
$$
 \|U\|_r\le\frac r{r-1}\|M_X(I)\|_r.
$$
Indeed, on each event that a given cutoff is the first with $|M_p|\ge s$, the conditional mean of $|M_X|$ at that cutoff is at least $s$ by the martingale identity and the triangle inequality. Hence $s\Pr(U\ge s)\le\mathbb E(|M_X|\mathbf1_{U\ge s})$. Multiply by $rs^{r-2}$ and integrate over $s>0$. This gives $\mathbb E U^r\le r\mathbb E(|M_X|U^{r-1})/(r-1)$, and Hölder's inequality finishes the argument.

**A fourth moment for short blocks.** Uniformly for $l\ge1$ we have
$$
 \mathbb E|M_X(I)|^4\ll_k l^2(\log(2X))^{C_k}.
$$
For this estimate fix any menu of the given sizes and first average over a uniform translation of $I$ modulo $N_X$. The law of the random menu is shift invariant, so this suffices. Expand $g_X/\rho_X$ in Fourier characters with coefficients normalized by averaging. A frequency $\alpha$ of exact denominator $d\mid N_X$ has coefficient bounded in absolute value by
$$
 \prod_{q\mid d}\frac{u_q}{q-u_q}\le C^{\omega(d)}/d,
$$
where $C$ depends only on $k$ and $\omega(d)$ counts distinct prime factors. Indeed the frequency is a sum of local fractions $r_q/q$ by CRT. Nonzero local frequencies sum over the forbidden set with a minus sign, and the zero ones have coefficient one.

Centering deletes the constant term. Summing a character over $I$ costs at most $F(\alpha)=\min(l,1/(2\|\alpha\|))$ for $\alpha\ne0$, with $\|\alpha\|$ distance to the nearest integer. Set $F(0)=0$. Expand the fourth power of the real centered sum. Averaging the translation keeps only $\alpha_1+\cdots+\alpha_4=0$ modulo one. For fixed exact denominators $d_1,\ldots,d_4$ let $D$ be their least common multiple. Every prime of $D$ occurs in at least two of them, since a sole nonzero local coordinate could not cancel.

After taking absolute values, enlarge each frequency grid to **all** fractions with denominator dividing $d_i$, keeping the original numerical coefficient bounds outside the sum. The enlarged grids have $\prod_i d_i/D$ tuples of zero sum. To sample one uniformly, at each prime $q\mid D$ draw independent uniform residues at all but one of the indices with $q\mid d_i$. Assign the remaining index the negative of their sum. Use independent draws across primes. Each $\alpha_i$ is uniform on the full $d_i$ grid since every active prime occurs at least twice.

Every independent draw enters only two factors of $\prod_i F(\alpha_i)$. Integrate it out by Cauchy–Schwarz, replacing each affected factor by its root mean square in that variable. Repeat for the other draws. No factor acquires dependence on a new variable. Thus
$$
 \mathbb E\prod_{i=1}^4 F(\alpha_i)
 \le\prod_{i=1}^4\big(\mathbb E F(\alpha_i)^2\big)^{1/2}
 \le (2l)^2 .
$$
The last step uses $2\sum_{b\ge1}\min(l,d_i/(2b))^2\le2d_i l$ by integration of a decreasing function. Multiplying by the tuple count cancels the denominators of the coefficient bound except for $D$. Summing over all conductor patterns therefore costs at most
$$
 (2l)^2\prod_{q\le X}\left(1+\frac{6C^2+4C^3+C^4}{q}\right).
$$
Mertens' estimate proves the asserted fourth moment.

**Maximizing over intervals.** Let $Z(a)$ be the maximum of $|M_p(a+I)|^2$ over primes through $X$ and intervals in $[0,H)$. At dyadic depth $i$ there are $2^i$ blocks of length $H/2^i$. Write $U_i$ for the largest $|M_p|$ over all these blocks and primes through $X$. Bounding the square of a maximum by the sum of squares, or its fourth power by the sum of fourth powers, gives
$$
 \|U_i\|_2\ll_k\min\left(\sqrt{H/\rho_X},\
                 \sqrt H\,2^{-i/4}(\log(2X))^{C_k/4}\right).
$$
Every interval is a disjoint union of at most two maximal included dyadic blocks per level, since their parents must cross one of its two boundary cuts. The root can occur alone. Use the first bound through $\lceil C_k\log_2\log(2X)\rceil$ levels and sum the remaining geometric tail. The triangle inequality gives
$$
 (\mathbb E Z(0))^{1/2}\le 2\sum_{i=0}^{2j}\|U_i\|_2
 \ll_k \sqrt{H/\rho_X}\log(2j).
$$

**Averaging starts.** The nonnegative process $Z(a)$ is periodic with period $N_X$ and its law is invariant under integer shifts. For $\lambda>0$,
$$
 \Pr\left(\sup_{m\ge1}\frac1m\sum_{a=0}^{m-1}Z(a)>\lambda\right)
 \le\mathbb E Z(0)/\lambda .
$$
Indeed, on a fixed period mark every start having a witnessing forward interval. A witness of length at most one period suffices by splitting off whole turns. Scan $n$ consecutive periods, skipping an unmarked site or taking the entire witness at a marked site and resuming just beyond it. These disjoint witnesses cover all marked sites of the scanned range and stay within $n+1$ periods. Their total length times $\lambda$ is at most the total mass in $n+1$ periods. Divide by $nN_X$ and let $n$ grow. Average the resulting marked fraction using shift invariance.

Take $\lambda=Hj^{1+2\epsilon}/\rho_X$. The failure probabilities are $O_k((\log(2j))^2/j^{1+2\epsilon})$, hence summable. With probability one only finitely many failures occur. For $X/2<p\le X$ multiply the square-root bound by $\rho_p\asymp_k\rho_X$ to obtain the assertion. $\square$

**At the prescribed start.** Take $m=1$ and $k=1$. Even with exactly one forbidden class at every prime, almost every such nested sequence gives
$$
 \max_{I\subseteq[0,p^2)}|\Delta_p(I)|
 \ll_\epsilon p(\log p)^\epsilon
 =o(R_p\lceil\log_2 N_p\rceil).
$$
This includes $[p+1,p^2)$ of length $p^2-p-1$, with no exceptional cofinal subsequence. With zero forbidden throughout, the very same density and class budget give [a loss of order $p^2/\log p$](#BUDGET.PROP001) there.

**Inside an old block.** For $k=4$ and $0<\epsilon<1/2$ the bound is $o(R_p)$. Take any old cutoff $y\le p$ and any $1\le L\le\min(N_y,p^2)$, where $N_y=\prod_{q\le y}q$. Use $m=N_y-L+1$ and $I=[0,L)$ at every start. The mean absolute discrepancy of the new test over length-$L$ intervals inside $[0,N_y)$ is therefore $o(R_p)$ uniformly in $y,L$, by Cauchy–Schwarz. This includes genuine extensions with $y<p$ on the square scale whenever the old block is large enough.

### WEIGHT.COR003 · The full-cycle threshold is three {#WEIGHT.COR003}

Average the squared discrepancy over a full period first, then take the maximum over lengths. In the same random experiment, put
$$
 V_p(L)=\frac1{N_p}\sum_{a=0}^{N_p-1}
   |\Delta_p([a,a+L))|^2 .
$$
For each fixed $\epsilon>0$, almost surely
$$
 \boxed{\quad c_k'\sqrt{L\rho_p}\le V_p(L)^{1/2}
 \ll_{k,\epsilon}\sqrt{L\rho_p}\,(\log p)^\epsilon.\quad}
$$
Here $c_k'>0$ and the estimates hold at once for every $1\le L\le p^2$ at every sufficiently large prime.
Thus the full-cycle root mean square is uniformly $o(R_p)$ over these lengths almost surely **exactly for $k\ge3$**. Both conclusions still hold on omitting the wrapping windows. The threshold concerns this random model and this quadratic average.

**A probability measure on frequencies.** Write $v_p=g_p/\rho_p$ and use Fourier coefficients normalized by averaging. At prime $q$ write $\theta_q=1-u_q/q$ and $v^{[q]}$ for its pass indicator divided by $\theta_q$. Put
$$
 W_q(r)=\theta_q |\widehat v^{[q]}(r)|^2,\qquad r\bmod q .
$$
By Parseval $\sum_r W_q(r)=1$, and $W_q(0)=\theta_q$. Multiplication by a unit permutes the uniform forbidden sets. Thus at every $r\ne0$
$$
 \mathbb E W_q(r)=\frac{u_q}{q(q-1)},\qquad
 W_q(r)\le\frac{u_q^2}{q(q-u_q)}\le C_k\mathbb E W_q(r).
$$
The first bound uses the triangle inequality on the forbidden set. The last ratio $u_q(q-1)/(q-u_q)$ is bounded in terms of $k$ since $u_q=\min(k,q-1)$.

Take $X=2^j$ and let $H$ run over powers of two from 1 to $X^2$. The full spectral probability
$$
 W^{(X)}(\alpha)=\rho_X|\widehat v_X(\alpha)|^2,\qquad
 \alpha\in N_X^{-1}\mathbb Z/\mathbb Z
$$
is the product of the $W_q$ in the coordinates $\alpha=\sum_{q\le X}r_q/q$ modulo one, by CRT. Every old coefficient of $v_p$ persists unchanged on extending to $X$, since the normalized new local factors have mean one. For $\|\alpha\|$ the distance to the nearest integer, put
$$
 F_H(0)=0,\qquad
 F_H(\alpha)=\min\left(H,\frac1{2\|\alpha\|}\right)^2\quad(\alpha\ne0),
 \qquad T_X=\sum_{\alpha}W^{(X)}(\alpha)F_H(\alpha).
$$
The geometric sum and Parseval give $V_p(L)/\rho_p^2\le T_X/\rho_X$ for all $p\le X,L\le H$. The zero coefficient has been removed by centering.

**All fixed moments.** For every positive integer $h$,
$$
 \mathbb E T_X^h\ll_{h,k}H^h .
$$
Expand in $h$ frequencies. Compare their expected product of weights with $h$ independent draws from the mean spectral probability. The local comparison factor is one when at most one frequency has nonzero $q$-coordinate, since the zero weight is deterministic. Otherwise the factor is at most $C_k^h$. Independence of the random sets across primes gives the product of these bounds.

For the independent draws let $d_i$ be the exact denominator of the $i$th frequency and $s_q$ the number of these denominators divisible by $q$. Each $d_i$ includes $q$ independently with probability $u_q/q$. Conditional on the denominators the frequencies are independent and uniform on the respective reduced fractions. On the full grid of denominator $d$ the sum of $F_H$ is at most
$$
 2\sum_{r=1}^{\lfloor d/2\rfloor}\min(H,d/(2r))^2\le 2dH,
$$
by integration of the decreasing summand over the positive real axis. Thus the conditional average on reduced fractions is at most $2Hd/\varphi(d)$, also valid for $d=1$. After division by $(2H)^h$ our moment bound is at most
$$
 \prod_{q\le X}\mathbb E\left[
 (q/(q-1))^{s_q} C_k^{h\mathbf1_{\{s_q\ge2\}}}\right]
 \ \ll_{h,k}\ 1 .
$$
Indeed $s_q\ge1$ has probability $O_{h,k}(1/q)$ and $s_q\ge2$ has probability $O_{h,k}(1/q^2)$. Each expectation is $1+O_{h,k}(1/q^2)$.

Choose $h>1/\epsilon$. Markov's inequality at $T_X=Hj^{2\epsilon}$ gives probability $O_{h,k}(j^{-2h\epsilon})$, summable over $j$ even after taking a union over $2j+1$ choices of $H$. On $X/2<p\le X$ take $L\le H<2L$ and use $\rho_p\asymp_k\rho_X$ to obtain the asserted upper estimate.

**A lower bound after conditioning.** Put $Z_{p,L}=V_p(L)/(L\rho_p)$ and fix the forbidden sets through $y=p^{3/4}$. For the remaining primes the mean local weights above can be sampled by first including $q$ in a random divisor $D$ with probability $u_q/(q-1)$, independently, and then drawing a uniform residue at each included prime and zero elsewhere. This is the [random divisor](#WEIGHT.LEM002) restricted to the fresh coordinates. Given $D$ the added frequency is uniform on the entire grid of denominator $D$.

Fix any old frequency $\alpha$. When $D\ge2L$, averaging
$$
 \left|\sum_{j=0}^{L-1}e^{2\pi i j(\alpha+b/D)}\right|^2
$$
over $b\bmod D$ gives $L$ by orthogonality. Removing the zero frequency costs at most $L^2/D\le L/2$. The old spectral probabilities sum to one. Hence by Parseval the conditional expectation of $Z_{p,L}$ is at least $\Pr(D\ge2L)/2$. For sufficiently large $p$, consider the three disjoint prime bands $(p^a,p^b]$ between successive exponents $3/4,5/6,11/12,1$. The probability of selecting a prime in each is bounded away from zero independently of $y$, since in each band the no-selection probability tends to $(a/b)^k$ by Mertens' estimate. Their product of selected primes exceeds $p^{9/4}$.

It follows that for some $c>0$ depending only on $k$, the conditional mean of $Z_{p,L}$ given these old sets is at least $c$, simultaneously for $1\le L\le p^2$ once $p$ is large.

**Why the lower bound holds at every length.** Write $\mathcal F_y$ for the information through $y$. For each positive even $h$,
$$
 \mathbb E\big|Z_{p,L}-\mathbb E(Z_{p,L}\mid\mathcal F_y)\big|^h
       \ll_{k,h} y^{-h/2}.
$$
Indeed $Z_{p,L}$ is the sum of the spectral weights times the squared length-$L$ geometric sum divided by $L$, with the zero frequency omitted. In each summand retain the old weight and subtract from the fresh weight its mean. Expand the $h$th power. If the denominator of any one frequency shares no prime **above** $y$ with another denominator, the contribution is zero. Its centered fresh factor is then independent of all the others with mean zero. This also covers a denominator with no fresh prime.

For the other tuples, expand the centered factors into at most $2^h$ terms. For every term the comparison with the independent mean weights costs at most the same product of local factors $C_k^{h\mathbf1_{\{s_q\ge2\}}}$ as before. Indeed some of the fresh factors now use separate expectations and only the remaining random ones require comparison. Use the same reduced-fraction bound with $H=L$. The resulting product expectation is restricted to patterns in which the sets of indices sharing primes above $y$ cover all $h$ indices.

Select at most $h$ distinct such primes witnessing this cover, with sets of incidences of sizes $s_1,\ldots,s_b\ge2$ and $\sum s_i\ge h$. There are boundedly many abstract incidence patterns for fixed $h$. At a specified prime of multiplicity $s$, the local expectation restricted to these incidences is $O_{h,k}(q^{-s})$. The other primes still cost a bounded product. Sum each selected prime over $q>y$ to get $O_{h,k}(y^{1-s})$. The whole cost is $O_{h,k}(y^{-h/2})$ since $s-1\ge s/2$. This proves the moment estimate.

With $h=10$ and $y=p^{3/4}$, the probability of falling below $c/2$ at **any** of these lengths is $O_k(p^2p^{-15/4})$, summable over $p$. Almost surely every sufficiently late prime therefore satisfies the lower estimate at all lengths.

Finally discarding wrapping windows changes the mean square by $O(L^3/N_p)$, since fewer than $L$ entries are dropped and each squared error is at most $L^2$. This is negligible even at the lower-bound scale. Comparing $p\sqrt{\rho_p}$ with $R_p\sim kp/\log p$ proves the threshold. $\square$

| Test | Window | Reference | Scale | Budget | Effect |
|---|---|---|---|---|---|
| [Initial ranges of starts](#chart-weight-prefix) | All intervals in $[0,p^2)$ after each start | $\rho_p$ | Fixed cap $k$ | Any initial $m$ starts | RMS maximum $\ll p(\log p)^{(1-k)/2+\epsilon}$ |
| [Prescribed square window](#chart-weight-square) | $[p+1,p^2)$ | One exclusion per prime | $R_p\log N_p$ | Fixed nested choices | No forced positive fraction |
| [Old block](#chart-weight-old) | $L\le\min(N_y,p^2)$ | New mean $\rho_p$ | $k=4$ | All starts inside old block | Mean absolute error $o(R_p)$ possible |
| [Whole cycle](#chart-weight-cycle) | Each $L\le p^2$ | Same | Fixed $k$ | Uniform start | Uniform RMS $o(R_p)$ almost surely iff $k\ge3$ |
| [Every length](#chart-weight-every) | $1\le L\le p^2$ | Full cycle | $\sqrt{L\rho_p}$ | Fixed cap $k$ | RMS between a constant and $(\log p)^\epsilon$ times this scale |
| [Fresh primes](#chart-weight-fresh) | After fixing tests through $y=p^{3/4}$ | Conditional square mean | Pairs of conductors | Even moment $h$ | Normalized centered moment $O_{h,k}(y^{-h/2})$ |
