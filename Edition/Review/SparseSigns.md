# Sparse signs · What the common phase leaves exchangeable

**Review status.** Session 092 checked the joint limits, the full permutation criterion and the order of the defect through THIN.THM003. Session 093 checked [the leading constant](#the-leading-constant-from-signed-pair-terms), the cancellation for row counts, the variance comparison and the maximum over a fixed fraction of moved labels. The reader uses a [single growing band](../Chapters/Labels.md) and a local estimate at each retained site. This gives a uniform formula for each individual permutation. The two-stage limiting proof below provides an independent comparison for the coarser estimates.

The [two output rows](TariffFamilies.md#proof-and-endpoint-checks) use **one additive shift of the values**. The common-shift question differs from moving the index and from counting every occupied residue. At $z=5$ the certification interval $(5,25]$ includes 25. The footprint window $[6,25)$ excludes it. The single-row argument is [TARIFF.THM009](../Chapters/Tariffs.md#TARIFF.THM009). These checks concern [the joint and labelled laws](../Chapters/Thinning.md), with independent proofs of the upper count and the limiting moments.

## A check on four labels

Order the values as $(9,25,7,23)$, first Cullen, then Woodall, at indices 2 and 3. Through two, condition on an even shift. Enumerating all fifteen such shifts modulo 30 gives the following multiplicities.

| Four pass bits | 1001 | 1110 | 0111 | 0110 | 0011 | 1000 | 1010 | 0101 | 0001 | 1100 |
|---|---|---|---|---|---|---|---|---|---|---|
| Multiplicity | 3 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |

The two counts are exchangeable. The involution $u\mapsto-32-u$ reverses the four positions since opposite values sum to 32. It exchanges the counts **and** reverses index order. Exchanging signs at each fixed index instead has total variation $7/15$. This is the maximum over the 24 permutations. Four permutations give zero, sixteen give $6/15$ and four give $7/15$. Every label has marginal $8/15$. Conditioning further on $u=0,2,4\bmod6$ leaves the lists $(25,7,23)$, $(9,23)$ and $(9,25,7)$ respectively. Each list has distinct residues at five. Each final law on those remaining labels is exactly exchangeable, since five can remove at most one label and every single removal has probability $1/5$. The physical address $u=0$ gives counts $(0,2)$.

**The distances at five.** Measure probabilities in units of $1/15$. Group the masses, including unobserved subsets, by the number of passing labels. At sizes one, two and three the ordered lists of masses are $(0,0,1,1)$, $(1,1,1,1,2,3)$ and $(0,0,2,2)$. Sizes zero and four have no mass. The exchangeable law giving each subset of the respective sizes $3/4,1,3/2$ units and zero at the two ends totals 15 units. Each assigned value is a median of its group, hence minimizes the sum of absolute deviations. The nearest exchangeable distance is $9/30=3/10$. Symmetrizing the original law uses group means instead, giving distance $1/3$. Against independent retention with probability $8/15$ the labelled distance is $19153/50625$. Comparing only the count with $\operatorname{Bin}(4,8/15)$ gives $3853/16875$. The nearest exchangeable law, the symmetrized law and the independent model serve different purposes.

## The sampling law and its fixed gates

Fix $b\ge2$ and distinct fixed integers $a_1,\ldots,a_m$. Row $j$ has values $x=nb^n+a_j$, $n\ge1$, with $z<x\le z^2$. The index string has length $L_j\sim H/\log b$ where $H=\log z$ by the counting argument of [TARIFF.THM007](../Chapters/Tariffs.md#TARIFF.THM007). The actual values are eventually distinct even across rows, since the increments of $nb^n$ diverge. A shared uniform $u\bmod z\#$ tests each output at all primes through $z$. A history through $Y\le z$ specifies the residues of $u$ at the primes through $Y$. The remaining residues are independent and uniform. Denote the actual surviving labels at this stage by $T_Y$.

The primes dividing $b$ decide whole rows. Given $u\bmod\operatorname{rad}(b)$, row $j$ is active exactly when $\gcd(u+a_j,b)=1$. All other rows are empty. For the two original signs, $b=2$ and $a_j=\pm1$, both survive this gate just when $u$ is even.

At any finite set of primes $q\nmid b$, the index period $P=\operatorname{lcm}_q q(q-1)$ makes the output readings jointly uniform for a uniform index. Peel off the largest $q$. Conditional on $n\bmod P/q$, the smaller readings and $b^n\bmod q$ are fixed, while $n\bmod q$ is uniform. The remaining period contains the full period for the smaller primes. This also covers $q=2$ for odd $b$. With $t$ the product of those primes, $P\le t^2$, hence the count of any one prescription on a string of length $L$ is $L/t+O(t)$. The final partial period contributes at most $P/t$ to the absolute error.

## Bounds for realized histories

For $Y$ beyond the gate primes put
$$
 d(Y,z)=\prod_{Y<q\le z}(1-1/q),\qquad N_Y=\#T_Y .
$$
Each label of $T_Y$ has exact marginal $d(Y,z)$. Mertens gives $d(Y,z)\ll_b\log(2Y)/H$. The independently thinned reference retains each label of $T_Y$ with this probability, independently of the others.

**Uniform upper count.** The affine-parameter hypothesis of [CH25.LEM002](../../Chapters/CH25.md#L212) need not hold for $nb^n+a_j$. The following square uses the period estimate above. Set $D=H^{1/10}$ and let $\mathcal D$ be the squarefree integers at most $D$ supported on primes through $Y$ coprime to $b$. Put
$$
 B=\sum_{d\in\mathcal D}1/\varphi(d),\qquad
 \lambda_d=\frac{d}{B}\sum_{\substack{m\in\mathcal D\\d\mid m}}
                   \frac{\mu(m/d)\mu(m)}{\varphi(m)} .
$$
Then $B\gg_b\log(2\min(Y,D))$. Group the harmonic sum over $n\le\min(Y,D)$ coprime to $b$ by radical and use $\sum_{\operatorname{rad}(n)=d}1/n=1/\varphi(d)$. We have $\lambda_1=1$, $|\lambda_d|\le d$, and by inversion
$$
 \sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}
 =\sum_{t\in\mathcal D}\varphi(t)
 \left(\sum_{\substack{d\in\mathcal D\\t\mid d}}\lambda_d/d\right)^2
 =1/B .
$$
Square the sum of $\lambda_d$ over those $d$ whose primes all strike the site. At a survivor the square is one. Summing the square gives an upper bound $L_j/B+O(D^6)$, since each lcm $[d,e]\le de$ costs $O([d,e])$ in period rounding. Consequently $N_Y\ll_{b,m}H/\log(2\min(Y,H))$. In particular $N_Yd(Y,z)$ is bounded for $Y\le H^A$ at every fixed $A>0$.

**Collisions.** For a single row and a positive difference $s$ the collision at $q\nmid b$ forces
$$
 (b^s-1)n+sb^s\equiv0\pmod q .
$$
There are $O(H/q+1)$ choices for the smaller index, except when $b^s\equiv1$, in which case $q\mid s$ is necessary. There are $O(H/q)$ exceptional differences. Thus the number of ordered collisions, even including the diagonal, is $O(H^2/q+H)$. This bounds the squared norm of the residue histogram. Cauchy–Schwarz gives the same order between any two rows, including equal indices. For every pair of distinct labels the nonzero difference $\Delta$ has $\log|\Delta|=O_b(H)$, so $\sum_{q\mid\Delta}\log q=O_b(H)$.

## Replacing the late tests

The target is the **final set at cutoff $z$** in its stated window. The argument does not assert independent histories of that set at all the intermediate cutoffs.

Replace the tests at primes $q>Y$ in descending order. Each replacement gives every label its own independent strike of probability $1/q$. Given the labels $J$ surviving all other tests, the two strike laws on $J$ have equal one-site marginals. Their total variation is at most
$$
 2\sum_{\{x,x'\}\subset J}\left(q^{-2}+\mathbf1_{q\mid x-x'}/q\right).
$$
Indeed, for either law the singleton probabilities differ from the marginals by nonnegative losses with sum at most twice the expected number of struck pairs. The empty-set probability differs from one minus the sum of the marginals by at most that pair expectation. The probability of two or more strikes is also at most that expectation. Add the absolute differences for the two laws and divide by two.

Conditional on the lower phases, the possible pairs are those still present just before $q$. Each pair belongs to $J$ with probability $d(q,z)^2\ll_b(\log q/H)^2$ because higher tests are already independent. There are two ways to finish.

* **Direct check without a sieve on $T_Y$.** For $Y<q\le H$, the collision bound on the full rows gives cost $O((\log q)^2/q^2)$ per prime. Use partial summation to bound their sum by $O(\log(2Y)/Y)$. For $H<q\le H^2$, there are $O(H)$ colliding pairs, so their cost is $O((\log H)^2/H)$ summed over the band, using $\sum_{H<q\le H^2}1/q=O(1)$. For $q>H^2$ the collision cost per pair before the factor $O(H^{-2})$ is at most $(2\log H/H^2)\sum_{q\mid\Delta}\log q\ll\log H/H$. The $q^{-2}$ terms above $H$ contribute $O(\log H/H)$ in total. Thus the distance vanishes as soon as $Y\to\infty$.
* **A bound for a long prescription.** Put $B_0=\max(H,Y)$. The lower true tests through $B_0$ are common to all comparisons for $q>B_0$. Fix those phases first. Only $O(H^2/\log^2H)$ pairs remain by the upper count. Each has $\sum_{q>B_0,\ q\mid\Delta}(\log q)^2/q\ll H\log B_0/B_0$. The noncollision sum $\sum_{q>B_0}(\log q)^2/q^2$ is $O(\log B_0/B_0)$. Thus this portion costs $O(H\log B_0/(B_0\log^2 H))$. Average over any initially unspecified phases through $B_0$. For $Y\ge H$ this accounts for the whole distance.

**Check by a product of common-prime factors.** For a pair in $T_Y$ write $R(v,w)=\prod_{v<q\le w,\ q\mid\Delta}(1-1/q)^{-1}$. Its probability of reaching $J$ is at most $d(Y,z)^2(1-1/q)^{-2}R(Y,q^-)$, since the distinct-residue factors are at most the independent probabilities. The collision terms telescope because $R(Y,q)-R(Y,q^-)=R(Y,q^-)/(q-1)$ at a divisor. The resulting total bound is a constant times
$$
 d(Y,z)^2\sum_{\{x,x'\}\subset T_Y}
 \big(R(Y,z)-1+R(Y,z)/Y\big).
$$
If $Y<H$, on each band $v<q\le w=\min(v^2,H)$ starting at $v=Y$, the maximum $R(Y,w)$ is $O(\log w/\log Y)$ by Mertens. Sum the increment over all pairs using the collision bound. The cost is $O(H^2\log w/(v\log Y))$ on that band. Summing over $v=Y,Y^2,Y^4,\ldots$ gives $O(H^2/Y)$. Beyond $B_0$ we have $\log R(B_0,z)\ll H/(B_0\log B_0)$ for every pair. Use the actual upper count for the constant part of $R(Y,B_0)$ and the preceding increment estimate for the rest. This recovers $O(\log^2Y/Y+1/\log H)$ for $Y\le H$ and $O(H\log Y/(Y\log^2 H))$ for $Y\ge H$.

## Count laws and the necessity of a growing history

Freeze through $Y_0=\sqrt{\log H}$. The period $P$ of the unramified tests is $H^{o(1)}$, so every active row retains $(1+o(1))L_j\prod_{q\le Y_0,\ q\nmid b}(1-1/q)$ uniformly in the chosen phases. Its mean after the remaining tests tends to
$$
 \lambda_b=\frac{e^{-\gamma}}{\log b\,g_b},
 \qquad g_b=\prod_{q\mid b}(1-1/q).
$$
Independent thinning therefore gives independent Poisson limits of mean $\lambda_b$ on the active rows. The comparison above gives the same joint limit for actual uniform late phases. Averaging over the extra prefix coordinates gives this law even after fixing only a bounded initial history containing the gate primes. When a gate prime is still unobserved, average over the remaining gate choices too. At longer prescriptions the actual means may depend on the history. At $Y=z$ nothing remains random.

**Independent check of the moments.** Total variation alone does not control covariance on growing rows. For fixed mixed factorial orders summing to $h$, draw ordered distinct indices within each named row, independently across rows. The collision count above is valid for this draw. Equal indices on different rows are allowed. For the odd-prime proof in [TARIFF.THM009](../Chapters/Tariffs.md#TARIFF.THM009), replace the initial product through $Y_0$ by the indicator that all the tuple entries pass the fixed unramified tests, divided by $\prod_{q\le Y_0,\ q\nmid b}(1-1/q)^h$. Call this factor $A$. Its expected value under independent full-period draws is one by peeling. It is $O_{b,h}((\log Y_0)^h)$, so changing to the string and excluding repeats costs $O_{b,h}((\log Y_0)^h(P+1)/H)=o(1)$ in expectation.

Beyond $Y_0$ use the product $G$ of THM009 on all $h$ entries. On $Y_0\le v<w\le H$ its log has mean absolute value $O_h(1/v)$ by pair collisions and the $O_h(q^{-2})$ Taylor remainder. With $W=(\log H)^{h+2}$, $G(Y_0,W)$ is bounded by Mertens. Replacing it by one after multiplication by $A$ costs $O_{b,h}((\log Y_0)^h/Y_0)$ in mean. In the next comparison use the bound $O_{b,h}((\log H)^h)$ for the **entire** product through $H$, including $A$. The mean error is $O_{b,h}((\log H)^h/W)$. Above $H$ the nonzero differences give $G(H,z)=1+O_{b,h}(1/\log H)$ uniformly. The preceding product has bounded expectation. Thus the mixed factorial moments of the active counts tend to $\lambda_b^h$. This argument works uniformly for the prescribed history through $Y_0$.

For $b=2$ and offsets $\pm1$, write $c=e^{-\gamma}/\log 2$. Even shifts give independent limiting counts with mean $2c$ each. The odd branch is identically zero, so the joint void probability tends to $(1+e^{-4c})/2$ and the covariance tends to $c^2$. More generally the limiting covariance for two distinct rows is
$$
 \lambda_b^2\left(
 \prod_{q\mid b}\left(1-\frac{\#\{a_i\bmod q,a_j\bmod q\}}q\right)-g_b^2
 \right),
$$
where the cardinality counts the distinct residues of both offsets. Different parities at base two give mutually exclusive activity. These correlations come from the common gates.

**Which exchanges?** On the actual prefix survivors take the maximum distance between the final subset law and its image under a permutation of all the labels. Independent thinning is invariant under every such permutation, so the maximum is at most twice the thinning error. Conversely, along any sequence with a bounded prefix, pass to a subsequence with the prefix primes and phases fixed. Assume at least one row remains possible after the prescribed gate tests. Take one such row and one fixed omitted prime $r\nmid b$. Its prefix survivors are asymptotically equidistributed among the $r$ output residues by the fixed period calculation. The actual final set must miss at least one of these groups, since $r$ strikes. The count in this row is at least $r$ with probability bounded away from zero by the preceding limit, including its positive chance of gate survival. Symmetrize by all permutations within that row. Given at least $r$ survivors, a uniform $r$-sample from the symmetrized set hits every group with probability $r!/r^r+o(1)$. The discrepancy of the event that all groups are hit gives a positive lower bound on distance to the symmetrization, hence on the maximum permutation defect.

Thus growth of the prefix cutoff is necessary and sufficient on histories with a possible active row. A fully killed population has zero defect for any cutoff. Swapping only two individual labels costs at most $2d(Y,z)$ by a union bound, which already tends to zero at a fixed prefix. The necessity uses permutations moving many labels. Finally the all-zero prefix still leaves random late primes until the full prescription. No translation limit proves a prime at the distinguished address.

## Sharp size of the defect through a small power

Here $Y\to\infty$ with $Y\le H^{1/80}$, and at least one row remains active. All constants may depend on the fixed base and offsets. The following checks support the two-sided order $1/(Y\log Y)$ for distance to independent thinning, distance to the nearest permutation-invariant law, and maximum permutation defect.

**Uniform populations.** For $Y\le x\le H^{1/40}$, require $N_x\gg H/\log x$ on every active history. The same estimate applies immediately before a prime $x$. Adapt the block argument of [CH25.LEM002](../../Chapters/CH25.md#L212), with an error $O(d)$ per selected modulus $d$ in place of its affine rounding error.

Take successive blocks $(x^{2^{-i-1}},x^{2^{-i}}]$ from $i=0$ while the lower endpoint exceeds a fixed $Q$ containing the gate primes below it. Take $Q$ large enough that each block has $\sum 1/q\le1$ and survival factor $V_i\ge1/3$ by Mertens. Leftover primes are at most $Q^2$. Handle their unramified tests by the exact inclusion-exclusion polynomial $I_*$. Only active rows are counted. The upper endpoint can be excluded for a test immediately before a prime.

For each block write $I_i$ for the survival indicator, $U_i$ for the Bonferroni upper polynomial through even degree $m_i-1$ with $m_i=5+2i$, and $D_i$ for the sum of products at degree $m_i$. Then
$$
 I_*\prod_i I_i\ \ge\
 I_*\left(\prod_i U_i-\sum_i D_i\prod_{j\ne i}U_j\right).
$$
This follows by telescoping $0\le U_i-I_i\le D_i$. Under independent reference strikes of probability $1/q$ let $V$ be the full survival product of the unramified tests. The right side has mean at least $V(1-Te^T)$, since $\mathbb E U_i\le V_i+\mathbb E D_i$ and
$$
 T=\sum_i\mathbb E D_i/V_i\le3\sum_{s\ge5}1/s!<.03 .
$$
Each monomial has modulus $d\ll_Q x^{14}$ since $\sum_{i\ge0}(5+2i)2^{-i}=14$. A product contains each selected modulus at most once. Each monomial occurs in at most one correction term, since its full-degree block is unique. Thus the rounding cost is $O_Q(x^{28})=o(H/\log x)$. Requiring an extra cell at $r\le2x$ changes the absolute cost to $O_Q(rx^{28})$, still $o(H/(r\log x))$ since $x^{30}\le H^{30/40}$. Since $V\asymp_b1/\log x$, this proves the required lower bound.

**Cell upper bounds.** For $Y<q\le H^{1/40}$ impose one output cell modulo $q$ on top of the upper square over the lower prime tests. Each term at $t=[d,e]$ now has density $1/(qt)$ and period at most $(qt)^2$, hence error $O(qt)$. The cell size is at most
$$
 L_j/(qB)+O(qD^6)\ll H/(q\log q).
$$
Indeed $q^2D^6\le H^{4/5}$ and $B\gg\log q$. This holds on the survivors immediately before $q$. It also holds on $T_Y$ for $Y<q\le2Y$, using $B\gg\log Y$. Summing over the fixed rows gives the same order. Thus immediately before $q$ at most $O(H^2/(q\log^2q))$ unordered pairs collide there. In the descending comparison, multiplying the collision and independent pair terms by $d(q,z)^2$ gives $O(1/q^2)$ per prime. Above $H^{1/40}$ the direct check already costs $O(\log H/H^{1/40}+(\log H)^2/H)=o(1/(Y\log Y))$. This proves the claimed upper order after summing primes.

**An event sensitive to the omitted band.** Let $\mathcal B$ be the primes in $(Y,2Y]$. Mark an unordered pair of $T_Y$ if it collides at any $q\in\mathcal B$. The cell bound and prime number theorem give at most $O(H^2/\log^3Y)$ marked pairs. Their share $\pi_{\mathcal B}$ among all pairs of $T_Y$ is $O(1/\log Y)$ by the uniform lower bound.

Independently retain each final survivor with a small fixed probability $t>0$. Test whether the resulting set has size two and is a marked pair. Compare the true probability minus the independently thinned reference by the descending replacements. In the comparison at $q$, condition on the true lower histories. Each of the $N$ labels still present is included among the other surviving sites $J$ independently with probability $p=t\,d(q,z)$. When $|J|=2$, an unmarked pair contributes zero. A marked pair contributes a conditional difference $a(1-a)$ if it collides at $q$ and $-a^2$ otherwise, where $a=1/q$.

For $q\in\mathcal B$, there are at least $(N^2/q-N)/2\gg N^2/q$ collisions by summing squared cell sizes. Each such pair occurs alone with probability $p^2(1-p)^{N-2}\gg p^2$ since $Np\ll t$. Also $Np\gg t$ by the lower bound. The sum of the positive contributions is at least a constant times $t^2\sum_{q\in\mathcal B}q^{-2}\gg t^2/(Y\log Y)$. For all $q>Y$ the magnitude of the negative two-site terms is bounded by
$$
 O\left(\frac{H^2}{\log^3Y}
 \sum_{q>Y}\frac{t^2(\log q)^2}{H^2q^2}\right)
 =O\left(\frac{t^2}{Y\log^2Y}\right).
$$
For $|J|\ge3$ each pair in the variation estimate requires at least one additional retained site. Conditional on retaining the pair, this has probability at most $Np$. Through $H^{1/40}$ the cost is therefore $O(t^3/(Y\log Y))$. Beyond that cutoff use the preceding negligible tail. Choosing $t$ sufficiently small and then $Y$ large leaves a positive difference of order $1/(Y\log Y)$.

Finally subtract $\pi_{\mathcal B}$ times the indicator of size exactly two. This changes the difference by $O(\pi_{\mathcal B}/(Y\log Y))$ by the upper bound. The new statistic has range of length one and mean zero for every exchangeable law, because independent auxiliary thinning preserves exchangeability. Its expectation under the true law lower-bounds the distance to every exchangeable law before thinning. Symmetrization gives the lower bound for maximum permutation defect as well. The argument does not require independent displacements for different rows.

## The leading constant from signed pair terms

**Independent comparison.** This refinement checks [THIN.THM003](../Chapters/Thinning.md#THIN.THM003) at the level of signed measures. Keep one actual active history through $Y$ with $Y\to\infty$ and $Y\le H^{1/80}$. Write $S=T_Y$, $N=|S|$, $d=d(Y,z)$, $\mu=Nd$, $R=1/(Y\log Y)$, and $P,Q$ for the final law and independent thinning on $S$. We have $\mu\asymp1$ uniformly. Then
$$
 \operatorname{TV}(P,Q)\sim D(P)\sim\epsilon(P)\sim \tfrac12\mu^2 R,\qquad
 \operatorname{TV}\big(\mathcal L_P(|X|),\operatorname{Bin}(N,d)\big)=o(R).
$$
Here $X$ denotes the random final set. The actual mean matters. If $\log Y=o(\log H)$ then $\mu$ can be replaced by the number of active rows times $\lambda_b$. The upper estimates below also use the preceding lower population bound $N_j\gg H/\log Y$ on every active row.

### A mean-square estimate across clocks

Fix $A>1$ and restrict attention to primes in $\mathcal B_A=(Y,AY]$. For $q$ there let $n_{q,t}$ count the members of $S$ in output cell $t\bmod q$. Put
$$
 \sigma_q^2=\frac{q}{N^2}\sum_{t\bmod q}(n_{q,t}-N/q)^2 .
$$
On the original list of all $L=\sum_jL_j\asymp H$ labels give every label mass $1/L$ and consider the functions
$$
 f_{q,t}(x)=\sqrt q\,(\mathbf1_{x\equiv t\bmod q}-1/q).
$$
Their Gram matrix is within $O_A(Y^5/H)=o(1)$ in operator norm of the block diagonal matrix with blocks $I_q-\mathbf1\mathbf1^\top/q$. Indeed, a single output cell differs from uniform in mass by $O(q/H)$ and a simultaneous prescription at distinct $q,r$ by $O(qr/H)$ from mass $1/(qr)$, by the period calculation. Each Gram entry therefore differs by $O_A(Y^3/H)$ at most, including entries at one prime. There are $O_A(Y^2)$ functions, so the maximum absolute row sum gives the bound.

The squared norm of the coefficient map $g\mapsto(\langle g,f_{q,t}\rangle)_{q,t}$ equals the largest Gram eigenvalue. Apply it to $\mathbf1_S$. This gives
$$
 \frac{N^2}{L^2}\sum_{q\in\mathcal B_A}\sigma_q^2
 \le (1+o(1))N/L,\qquad
 \sum_{q\in\mathcal B_A}\frac{\sigma_q+\sigma_q^2+q/N}{q^2}=o_A(R).
$$
For the second inequality use $\sum\sigma_q^2\ll\log Y$, Cauchy–Schwarz, and $Y/N=o(1)$. The estimate works for any subset of this size.

### What changes in one replacement

At $q\in\mathcal B_A$ define, for unordered pairs of different labels,
$$
 c_{ij}=\mathbf1_{q\mid x_i-x_j}/q-1/q^2 .
$$
Given all the sites $J$ that would survive if this one clock were omitted in the descending comparison, the signed change of the final subset law, true minus independent, is
$$
 \sum_{\{i,j\}\subseteq J}c_{ij}
 \big(\delta_J-\delta_{J\setminus\{i\}}-\delta_{J\setminus\{j\}}
                         +\delta_{J\setminus\{i,j\}}\big)
$$
up to a remainder bounded in absolute mass by a constant times the sum of the two third factorial moments of the number struck in $J$.

To check this, work first with strike sets. The displayed pair term reproduces exactly the signed inclusion probability of every pair. It has zero total mass and zero first marginals. After subtraction, the remainder has all these quantities zero. Its masses on pairs, singletons and the empty set are determined by those on sets $U$ of size at least three. In absolute sum they cost at most $\binom{|U|}{2}$, $|U|(|U|-2)$ and $\binom{|U|-1}{2}$ respectively per unit of mass on $U$, by successively imposing the three zero conditions. This proves the claimed bound after complementing within $J$.

Given the lower phases, write $M$ for the number present before $q$, and $m_t$ for its cell counts. Then $M\ll H/\log q$, $\max_t m_t\ll H/(q\log q)$, and the independent later probability $p=d(q,z)\ll\log q/H$. The two expected third factorial strike moments are bounded by
$$
 \frac{p^3}{q}\sum_t m_t^3+\frac{p^3 M^3}{q^3}\ll q^{-3}.
$$
Their sum over the band is $o(R)$.

### Which law may weight the pair term?

The law of $J$ is within $O(R)$ in total variation of independent thinning on $S$ with probability $d'=d/(1-1/q)$. Replace the smaller still-true clocks exactly as in the upper bound. Omitting $q$ increases each independent later probability by at most a factor two. All earlier cells have the original bounds.

The pair operator on $|J|\le K$ has absolute mass norm $O(K^2/q)$ for each fixed $K\ge3$. Consequently substituting the independent $J$ law there costs $O(K^2 R\sum_{\mathcal B_A}1/q)=o_{A,K}(R)$ over the band. On larger sets, conditional on one pair being retained, the expected number of further sites is bounded under both models, including conditional on lower phases in the first. Thus the probability of exceeding $K$ is $O(1/K)$. The expected sum of $|c_{ij}|$ over available pairs is $O_A(q^{-2})$ in either model. For the actual comparison use $p^2(\sum_t m_t^2/q+M^2/q^2)$. For the independent model use the corresponding bound on $S$, since every $q$-cell has $O_A(H/(q\log Y))$ members by [THIN.LEM002](../Chapters/Thinning.md#THIN.LEM002) at $x=AY$ with the tests in the intervening band omitted. This proves an additional $O_A(R/K)$ error. Let $K$ grow after taking the limit in $Y$.

In the resulting independent pair terms replace $d'$ by $d$. For each pair, the probability of including it changes by relative $O(1/q)$. Given its inclusion the law on the other sites changes by at most $N|d'-d|=O(1/q)$ in total variation by coupling each coin. Multiplying by the preceding $O_A(q^{-2})$ bound and summing proves an $o_A(R)$ cost.

### Extracting the part visible only with labels

Let $X_i=\mathbf1_{i\in X}$ and $k=|X|$. Under $Q$, the density of each resulting pair term relative to $Q$ is $c_{ij}(X_i-d)(X_j-d)/(1-d)^2$. This follows by evaluating the four states of the pair. The factor $(1-d)^{-2}$ can be discarded with aggregate $O_A(dR)=o_A(R)$ error in $L^1(Q)$ by the preceding absolute pair bound.

For $i$ in cell $t$, $\sum_{j\ne i}c_{ij}=(n_{q,t}-1)/q-(N-1)/q^2$. Therefore
$$
 \sum_i\left|\sum_{j\ne i}c_{ij}\right|
 \le\frac{N^2}{q^2}\left(\sigma_q+\sigma_q^2+\frac qN\right).
$$
Indeed, bound $\sum_t n_{q,t}|n_{q,t}-N/q|$ by $(N/q)\sum_t|n_{q,t}-N/q|+\sum_t(n_{q,t}-N/q)^2$. The linear and constant terms of the density cost at most twice the displayed bound times $d^2$ in $L^1(Q)$. Their sum is $o_A(R)$ by the mean-square estimate.

Define the nonnegative weight and scalar
$$
 U(X)=\sum_{q\in\mathcal B_A}\frac1q
                 \sum_{\{i,j\}\subset X}\mathbf1_{q\mid x_i-x_j},
 \qquad W=\sum_{q\in\mathcal B_A}q^{-2}\sim (1-1/A)R .
$$
The prime number theorem gives the equivalent for fixed $A$. With $\|\cdot\|_1$ denoting absolute mass for a signed measure, the preceding calculation gives
$$
 P-Q=\big(U(X)-\binom{k}{2}W\big)\,Q+E,\qquad
 \|E\|_1=o_A(R)+O(R/A).
$$
Indeed the replacement steps above $AY$ cost $O(R/A)$ with a constant independent of $A$, by summing $O(q^{-2})$ through $H^{1/40}$ and using the direct tail beyond. Also
$$
 \mathbb E_Q U=\binom N2 d^2 W+o_A(R)=\tfrac12\mu^2 W+o_A(R).
$$
For this last identity sum $d^2\sum_{i<j}c_{ij}$ by the row-sum estimate.

Under $Q$, conditional on $k$, every $k$-subset is equally likely. Hence
$$
 \mathbb E_Q[U\mid k]
 =\binom{k}{2}\frac{\mathbb E_Q U}{\binom N2 d^2}.
$$
Averaging the signed expansion over $k$-subsets proves the claimed count estimate on letting $A\to\infty$. The two nonnegative terms in the expansion have the same total mass up to $o_A(R)$, giving the desired upper bound on $\operatorname{TV}(P,Q)$. For the maximum permutation defect the count term cancels under every permutation. The absolute mass of the difference of the two permuted positive terms is at most twice $\mathbb E_Q U$, so the same upper bound holds.

For the converse take a nearest exchangeable law $Q_*$, which exists on the finite simplex. It has $\operatorname{TV}(Q_*,Q)\le2\operatorname{TV}(P,Q)=O(R)$. Test $E_K=\{U>0,\ k\le K\}$. In a uniform $k$-subset with $k\le K$, the probability of at least one such collision is $O_{A,K}(1/\log Y)$ by the cell bounds and the sum of prime reciprocals over the band. Thus $|Q_*(E_K)-Q(E_K)|=o_{A,K}(R)$ by comparing the two count distributions. The count term of the signed expansion contributes only $o_{A,K}(R)$ on $E_K$. The positive term there has mass at least $\mathbb E_Q U-O(R/K)$, since conditional on any particular retained pair the expected number of other labels is bounded. Consequently
$$
 D(P)\ \ge\ \tfrac12\mu^2 W-o_{A,K}(R)-O(R/K)-O(R/A).
$$
Take the limit first with fixed $A,K$, then let $K$ and $A$ grow. Use $D(P)\le\epsilon(P)$ and $D(P)\le\operatorname{TV}(P,Q)$. This gives all three equivalents uniformly on the stated active histories.

### Keeping a count in every row

The preceding $o(R)$ count error still holds for the **joint vector** of counts. To check this, split the actual labels into active rows $S_j$ of sizes $N_j\asymp H/\log Y$. Apply the Gram estimate to each $S_j$ separately. Write $n_{j,t}$ for its $q$-cell sizes and $\sigma_{q,j}$ for the corresponding normalized discrepancy. For two distinct rows $j,l$,
$$
 \left|\sum_{i\in S_j,\ i'\in S_l}c_{ii'}\right|
 =\frac1q\left|\sum_t(n_{j,t}-N_j/q)(n_{l,t}-N_l/q)\right|
 \le\frac{N_jN_l}{q^2}\sigma_{q,j}\sigma_{q,l}.
$$
For within-row pairs use the previous row-sum bound restricted to that row. Thus the absolute signed pair sums for all row pairs, added over $q\in\mathcal B_A$ and multiplied by $d^2$, are $o_A(R)$. Under $Q$ conditional on the row counts, all pairs in a given row pair have the same inclusion probability. This common nonnegative probability has unconditional expectation $d^2$. Therefore the $L^1(Q)$ norm of the conditional mean of $U-\binom{k}{2}W$ given the row counts is $o_A(R)$. Averaging the signed expansion and letting $A$ grow proves the assertion.

Finally an individual Bernoulli variable of mean $d$ is at distance $d(1-e^{-d})\le d^2$ from a Poisson variable of the same mean. Coupling independently per label costs at most $Nd^2\ll\log Y/H=o(R)$. The actual vector of counts is thus within $o(R)$ of independent Poisson variables of means $N_jd$. In particular the conditional probability of an all-row void is $e^{-\mu}+o(R)$ and its price is $\mu/\log 2+o(R)$ bits. This precision concerns the actual history-dependent means. A limiting constant alone does not provide an approximation at that rate.

### Where the variance cancels

In the same range, the signed and unsigned second moments behave differently. Let $B_{\mathrm{rep}}$ denote the descending replacement bound of [THIN.THM001](../Chapters/Thinning.md#THIN.THM001). Then
$$
 \operatorname{Var}_P k-Nd(1-d)=o(R),\qquad
 \sum_{i\ne j}|\Pr_P(i,j\in X)-d^2|\ \sim\ B_{\mathrm{rep}}\ \sim\ 2\mu^2R .
$$
Here the sum is ordered. This conclusion needs its own argument because small total variation alone does not control second moments.

At $q\in\mathcal B_A$, a fixed pair's probability of surviving all other clocks in the descending comparison is $d^2(1+O_A(1/\log Y))$ uniformly. The higher clocks are independent. The independent $q$-factor is omitted. Each lower true clock $r>Y$ changes the corresponding independent pair factor by a ratio $1+O(1/r)$, and the sum of those reciprocals is $O_A(1/\log Y)$. Above $AY$ both the ordered pair errors and the replacement charges are bounded in sum by $O(R/A)+o(R)$ as before.

Write $U_{ij}=\sum_{q\in\mathcal B_A,\ q\mid x_i-x_j}1/q$. The signed error of an ordered pair on the band is $d^2(U_{ij}-W)$ up to an error bounded by $O_A(d^2(U_{ij}+W)/\log Y)$. The replacement charge has the same approximation with $U_{ij}+W$. The row-sum calculation implies $d^2\sum_{i\ne j}U_{ij}=\mu^2 W+o_A(R)$ and $d^2\sum_{i\ne j}W=\mu^2 W+o_A(R)$. Only $O_A(1/\log Y)$ of the ordered pairs have $U_{ij}>0$, so $d^2\sum_{i\ne j}\min(U_{ij},W)=o_A(R)$. The signed sum cancels to leading order, whereas both the absolute sum and the replacement bound give $2\mu^2W+o_A(R)$ on the band. Let $A$ grow and use the exact variance identity. Thus the labelled distance is asymptotic to one quarter of this bound even though the conditional variance agrees with the independent one up to $o(R)$. The sampling law here still randomizes the unobserved phases. It differs from the physical filtered variance at zero.

### How many labels must move?

**Restriction to a fixed share.** Under the same assumptions, fix $0<\rho\le1$. Restrict the maximum permutation defect to permutations moving at most $\lfloor\rho N\rfloor$ of the labels present after the history. Then
$$
 \epsilon_\rho(P)=
 \max_{\pi:\,\#\{i:\pi(i)\ne i\}\le\lfloor\rho N\rfloor}
              \operatorname{TV}(P,\pi_*P)
 \ \sim\ (2\rho-\rho^2)\,\frac{\mu^2 R}{2}.
$$
In particular moving half the labels can reveal three quarters of the leading defect. Moving $o(N)$ labels reveals $o(R)$ by monotonicity and then letting the fixed fraction tend to zero.

To see this, choose **any** $T\subseteq S$ of size $\lfloor\rho N\rfloor$ and allow all permutations of $T$ fixing its complement pointwise. Write $U_T$ for the part of $U$ coming from pairs with at least one endpoint in $T$. When comparing $P$ to any of these permutations, the count term and $U-U_T$ cancel in the signed expansion. For $\rho<1$ the mean-square estimate applies to the complement, uniformly in its choice, since its size is still comparable to $H/\log Y$ for fixed $\rho$. For $\rho=1$ the complement is empty. Subtraction gives
$$
 \mathbb E_Q U_T
 =d^2\left(\binom N2-\binom{N-|T|}2\right)W+o_{A,\rho}(R)
 =(2\rho-\rho^2)\,\frac{\mu^2 W}{2}+o_{A,\rho}(R).
$$
The total variation between $P$ and a permuted law is therefore at most $\mathbb E_Q U_T+o_A(R)+O(R/A)$, since the two positive measures formed from $U_T Q$ have equal mass. Every permitted permutation is supported in some such $T$.

For the reverse inequality let $\overline P_T$ denote the average over the allowed permutations of this fixed $T$. Test the event $F_K=\{U_T>0,\ k\le K\}$. The positive measure $U_T Q$ gives it mass at least $\mathbb E_Q U_T-O(R/K)$ by the preceding conditional tail estimate. Its permutation average gives it mass $o_{A,K,\rho}(R)$. Indeed, conditional on any starting set of size $k\le K$, the labels in $T$ are reassigned uniformly without replacement. For each pair involving $T$, reveal one randomly reassigned endpoint last. For a given $q$ its probability of colliding with the other endpoint is at most
$$
 \frac{\max_t n_{q,t}}{|T|-K}=O_{A,\rho}(1/q)
$$
by the cell bound. Summing over the pairs and the band gives $O_{A,K,\rho}(1/\log Y)$, and the measure being averaged has total mass $O(R)$. Larger sets cannot enter $F_K$. The same cancellation of the count and complement terms holds under this averaging. Thus
$$
 \epsilon_\rho(P)\ge \operatorname{TV}(P,\overline P_T)
 \ge \mathbb E_Q U_T-o_{A,K,\rho}(R)-O(R/K)-O(R/A).
$$
First let $Y$ grow, then $K$ and $A$. The fraction $2\rho-\rho^2$ is the limiting share of pairs with at least one endpoint available to move. The calculation does not give a relative asymptotic for a fraction tending to zero.
