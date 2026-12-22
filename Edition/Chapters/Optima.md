# One competition for all prime supports

At the support through 13 the best Robin score is attained at $13\#\cdot24$. Advancing to 17 changes the residual from 24 to 720. The next two supports, through 19 and 23, also choose 720. Can a residual lose and then return? The [record problem](#BLOCK.THM001) compares with all smaller integers. Here the rivals have the same prime support but can be arbitrarily large.

Write $P_i=p_i\#$, $\theta_i=\log P_i$, $h(s)=\log\log s$ for $s>1$ and let $W_2$ be the [shifted ratio](#BLOCK.LEM001). With $t$ supported on primes through $p_i$ we have
$$
 F(P_i t)=\log R(P_i)+D(\theta_i,t),
 \qquad D(y,t)=\log W_2(t)-h(y+\log t).
$$
The second term gives the extra log gain from repeated primes minus the full size cost. The crucial simplification is that in maximizing it we can allow every positive integer $t$, simultaneously at every support through $p_i\ge13$.

### OPT.LEM001 · Removing the support condition {#OPT.LEM001}

Fix $p=p_i\ge13$. Every maximizer of $D(\theta_i,t)$ over all positive integers is supported on primes **below** $p$. Each sets a strict record for $W_2$ on all integers.

**Proof.** The shifted geometric product is bounded by
$$
 W_2(t)\le\prod_q(1-q^{-2})^{-1}=\zeta(2)<5/3.
$$
Hence a maximum exists. Comparison with $t=1$ gives $s=\theta_i+\log t\le\theta_i^{5/3}$. In fact $s<p^2/2$. For $p\ge61$ use [the binomial estimate](#ROB.PROP005) $\theta_i<3p/2$ and $8(3/2)^5<61$. For $13\le p<61$ multiply the primes up to each endpoint to check $3^pP_i<8^p$. Thus $\theta_i<p$ since $8/3<e$, and $p^{1/3}>2$.

As in [the tangent test](#ROB.PROP005), strict concavity gives for every $u\ne t$
$$
 \log W_2(u)-\log W_2(t)
 \le h(\theta_i+\log u)-h(s)<\frac{\log(u/t)}{s\log s}.
$$
Every smaller $u$ therefore loses strictly in $W_2$. Taking $u=t/q$ for a prime $q\mid t$ shows that its last gain at height $j=1+v_q(t)$ exceeds $\log q/(s\log s)$. For $q\ge p$ the latter exceeds $1/p^2$, whereas $g(q,j)<q^{-j}\le1/p^2$. This excludes such a prime. $\square$

The maximizers on the unrestricted list are therefore exactly the admissible ones. Trials with an outside prime have an assigned value $D$ even though the displayed formula for $F(P_i t)$ would fail for that trial.

### OPT.THM001 · A single interval for each optimum {#OPT.THM001}

For $1<y<z$, every maximizing residual at $y$ divides every maximizing residual at $z$. A fixed $t$ can maximize on only one interval of the real parameter $y$. Ties between two different residuals occur at most once.

**Proof.** For $u>t$ the derivative with respect to $y$ of $D(y,u)-D(y,t)$ is
$$
 h'(y+\log t)-h'(y+\log u)>0.
$$
This proves the interval and tie assertions and orders the maximizers in size. If $t$ wins at $y$ and $u$ wins at $z$ then $y+\log t<z+\log u$. The strict tangent inequalities in [the preceding proof](#OPT.LEM001) apply at both parameters, without the numerical bound on $s$. They put every purchased digit strictly above the price $h'(s)$ and every skipped digit strictly below it, by comparison with the first omitted digit in its column. The price has fallen, so each purchase survives. $\square$

A concrete consequence concerns the [least discrepancy cost](#ROB.PROP003). Put $V(y)=\max_t D(y,t)$. With $E_p$ the log excess of the prime product and $C_p$ the least sum of truncation and size costs,
$$
 C_p-E_p=\gamma-\log R(P_i)-V(\theta_i).
$$
Within a winning interval $V'=-1/(y+\log t)/\log(y+\log t)$ in its interior. On every compact subinterval of $y>1$ there are only finitely many contenders by the product bound and comparison with $t=1$. At an interior switch to a larger $t$ the derivative jumps upwards. In particular $V$ is decreasing and convex. The prime product in the displayed margin still changes with each support.

### OPT.PROP001 · A common finite list {#OPT.PROP001}

For all prime endpoints $13\le p\le N$ together the following construction gives a single ordered list containing every winning residual. Here $N$ is an integer. Write $b(m)=1+\lfloor\log_2 m\rfloor$. Start with $U=N^2$. Allow only digits $(q,j)$ with $j\ge2$ and
$$
 q^j(b(q)-1)<U b(U).
$$
Sum $b(q)$ over those digits to obtain $B$. If $\lfloor3N/2\rfloor+1+B<U$, replace $U$ by this smaller integer and repeat. At termination take the widths of these rows as caps and retain the [strict shifted records](#BLOCK.THM002) within them through size $2^B$.

**Proof.** Initially every winning $s$ is below $U$ by [OPT.LEM001](#OPT.LEM001). Each bought digit satisfies $q^j\log q<s\log s$ by the tangent comparison. Conversion to base two gives the displayed necessary inequality. All eligible rows are initial segments and their widths decrease weakly. Hence $\log_2 t<B$ when any purchase is made, and $\log t\le B$ always. Adding $\theta_i<3N/2$ validates the replacement. Strict descent forces termination. Each winner is a true $W_2$ record and so survives the restricted recursion. Extra candidates are harmless since the objective has already been extended to all integers. $\square$

With $M$ surviving residuals and $K$ requested supports, the largest value on every support can be found with $O(M\log(2K)+K)$ evaluations of $D$. Solve the middle support by scanning its list. Recurse on the left with residuals up to its winner and on the right with residuals from that winner onwards. [Single crossing](#OPT.THM001) justifies both cuts, including at ties. The sum of the lengths of the candidate lists at depth $d$ is at most $M+2^d-1$. This counts evaluations, without assuming that comparing two transcendental scores takes constant time.

### OPT.EX001 · Which optima set ordinary records? {#OPT.EX001}

All 2,579 supports from 13 through 23,159 have a unique winning residual. There are 81 distinct winners. Every resulting integer is a strict ordinary record. In contrast the [sufficient test](#CH26.COR008)
$$
 \frac{g(p,1)}{\log p}\ge\frac1{s\log s}\ge
 \frac{g(r,1)}{\log r},\qquad r=\text{next prime after }p,
$$
certifies only 95 of them.

**Verification.** For $N=23159$ the [finite calculation](#recursion-certificate) ends with $U=35277$ and 989 candidates. It encloses 14,025 scores with the [outward rounding rule](#BLOCK.PROP002). At each middle support the winning lower bound exceeds every other tested upper bound. Repeating the ordinary record search through $23159\#$ times the largest winning residual covers all the winners, even those exceeding $10^{10000}$. Test each pair against its interval. The tangent price falls below the right endpoint rate in 2,455 cases and exceeds the left endpoint rate in 29. At $p=17$ it falls below the right endpoint rate, yet $17\#\cdot720=367567200$ is a strict record.

### OPT.THM002 · Two adjacent comparisons suffice for fractional tails {#OPT.THM002}

Let $p=p_i\ge13$, $r=p_{i+1}$, and let $t$ maximize [the shifted score](#OPT.LEM001) at support $p$. Write $b=\log t$. Take all optional digits $(q,j)$, $j\ge2$, **at all primes**, in decreasing order of $g(q,j)/\log q$. At log budget $v\ge0$ buy whole digits and as much as possible of the next one. Write $U_2(v)$ for their total log gain. This is the [fractional calculation](#RECORD.THM001) starting at height two. The strict tangent inequalities give $U_2(b)=\log W_2(t)$.

Allow a rival any whole first layer $P_l$ including $P_0=1$, and any unrestricted fractional tail, still with total size **strictly below** $P_i t$. The optimum beats all these rivals if and only if
$$
 \begin{aligned}
 U_2(b+\log p)-U_2(b)&\le g(p,1),\\
 U_2(b)-U_2(b-\log r)&\ge g(r,1)\qquad(b>\log r).
 \end{aligned}
$$
In particular passing both tests proves an ordinary record. A failed comparison in this larger class alone cannot refute one.

**Proof.** Every positive rate threshold leaves only finitely many eligible digits above it. The ordered purchases maximize fractional profit by replacing any cheaper purchase by a more profitable one of equal log size. Thus $U_2$ is continuous, strictly increasing and concave. Sorting an actual rival's exponents [improves it](#ROB.LEM002) if necessary. Its shifted tail is an admissible choice for the relaxation. This also covers a rival of the same width, which has strictly less than budget $b$.

With one fewer prime the supremum of available tail budgets is $b+\log p$. With one more it is $b-\log r$. A nonpositive supremum allows no wider rival. At a positive supremum equality of gains suffices to win against every strictly smaller budget. A strict violation gives a victorious fractional rival by continuity, proving necessity.

For a narrower support deleting further first digits releases log sizes at rates of lost gain at least $g(p,1)/\log p$. The average extra gain per unit of budget to the right of $b$ can only fall. For a wider support the new first-digit rates are at most $g(r,1)/\log r$. The average loss per unit removed to the left of $b$ can only rise. These are precisely the two sufficiency implications. ∎

**Two endpoints for a whole interval.** While $t$ stays fixed, the first inequality becomes harder as $p$ increases, and the second becomes easier as $r$ increases. Check the first at the **last** winning support, the second at the **first**. The interior needs no further comparisons. These supports refer to the optimum of $F$. [The other intervals](#BLOCK.THM001) describe strict records of $R$.

### OPT.EX002 · A finite certificate through ten million {#OPT.EX002}

On all 664,574 prime supports with $13\le p\le10^7$ the optimal residual is unique. The 731 distinct residuals all pass [the adjacent comparisons](#OPT.THM002) throughout their winning intervals. Every one of these support optima sets a strict ordinary record. This check compares $R$ with earlier ratios. It does not evaluate the sign of $\gamma-F$ on these larger supports.

**Construction of the list.** For $N=10^7$ start at $U=N^2$, put $H=U b(U)$ with $b(U)$ the bit length as in [the common list](#OPT.PROP001), and replace $U$ by
$$
 \lfloor3N/2\rfloor+1+\lfloor\sqrt H\rfloor b(H)
$$
whenever this decreases it. Indeed $s=\log(P_i t)<U$ initially, and any purchased optional digit has $q^j\log q<s\log s<H\log 2$. At most $\lfloor\sqrt H\rfloor$ bases can occur, each contributing at most $b(H)$ to $\log t$. Add $\theta_i<3N/2$.

At termination $U=15560397$ and $H=373449528$. List the 894 digits with $q^j(b(q)-1)<H$, $j\ge2$. Every excluded digit has rate below $1/(H\log2)$. In the list exactly 880 rates exceed that threshold, and the rates are strictly separated. Every optimum is one of their 881 prefixes, including the empty prefix, by the tangent rule. For every fractional comparison used below the calculation checks that the required budget stays within the list. Locate it by bracketing the target between prefix sizes using integer products.

**Coverage and precision.** The [calculation](#record-intervals-certificate) uses the middle support and [single crossing](#OPT.THM001) to restrict both sublists recursively. A singleton list fixes an entire range. For each tested support the winning score's lower endpoint exceeds every other candidate's upper endpoint. The 24,243 score evaluations yield consecutive ranges from 13 through 9,999,991 with no gaps. The calculation bounds the primorial between two integers times one power of two, rounding down and up after each block of 128 primes to keep about 128 leading bits. It applies [outward rounding](#BLOCK.PROP002) at 34 decimal digits to logs, sums, products and quotients. The 731 tests at each end have strictly positive slack. Dividing by the respective first-digit gain, the smallest slacks exceed $0.0003818$ at $p=6486941$ on the narrower side and $0.0000837$ at $p=1673183$ on the wider side.

A single price gives a weaker test. On the [earlier 2,579 supports](#OPT.EX001), allow any separator between the last bought and first omitted optional rates that also lies between the two neighbouring first rates. It certifies 2,347 supports. At $p=71$ the lowest rate among the purchased digits is below the first rate at 73. The wider rival must release $\log 73$ of size, more than the size of that purchase. At $t=3326400$ this releases the digits $(11,2)$ and $(5,3)$, then the fraction $\log(73/55)/\log2$ of $(2,7)$. The gain lost exceeds the gain at 73 by more than $14\%$ of that gain. On the other side the extra purchases are $(2,8)$, $(3,5)$ and $\log(71/6)/\log13$ of $(13,2)$.

**Open question.** Must every support optimum for $p\ge13$ set an ordinary record? The shifted record property excludes smaller competitors with the same first layer. The two barriers in [BLOCK.THM001](#BLOCK.THM001) still need control when the competing layer changes. The adjacent comparisons suffice throughout the finite range. It is unknown here if they always suffice. The reverse implication already fails at [1,441,440](#CH26.COR008).

## How much changes when the next prime enters? {#optimal-changes}

At each support through a prime $p\ge13$, choose **any** optimum $n_p=P_i t_p$. At its successor $r=p_{i+1}$ there are two changes to distinguish. First append $r$ with exponent one. Then move the old columns to the new optimum. The new column stays at one by [the support restriction](#OPT.LEM001).

For the [hidden prime experiment](#EXCHG.THM004), write $I_k(p)$ for the total variation between the laws of $k$ replies on $r n_p$ and $n_r$. These two lists of primes agree. All differences come from **old** columns. If $d_p$ of them change, $I_\infty(p)=\lim_{k\to\infty}I_k(p)=d_p/(\pi(p)+1)$. The distance from $n_p$ itself to $n_r$ in that limit adds $1/(\pi(p)+1)$. At finite length use the two separate experiments directly.

### OPT.THM003 · The sum of changes on the old primes {#OPT.THM003}

Uniformly for positive integers $k$, as $X\to\infty$,
$$
 \boxed{\sum_{p\ge X} I_k(p)
 \sim\frac{2\sqrt2}{\sqrt X}
       \int_0^1\left(1-e^{-k t^2/(2X)}\right)\,dt.}
$$
This includes $k=\infty$ with integral one. For $k=o(X)$ the equivalent is $\sqrt2 k/(3X^{3/2})$. With unlimited questions, the contributions from the new primes have divergent sum by the harmonic series. The changes to old columns have a convergent sum. Neither calculation assumes independence across supports or that all optima are records.

**Proof. Count the purchases.** By [single crossing and divisibility](#OPT.THM001), the residuals grow by divisibility. Put $s_p=\log n_p$, $D_p=s_p\log s_p$. Since $\log t_p\sim\sqrt{2p}$ by [the optimal cost](#CH26.THM013), we have
$$
 s_r-s_p=\log r+\log(t_r/t_p)=o(\sqrt p),\qquad D_r/D_p=1+o(p^{-1/2}).
$$
A new optional digit has $D_p<f_j(q)<D_r$ by [the tangent comparison](#ROB.PROP005). The [separation estimates](#CH26.COR011) give $f_{j+1}(q)>q f_j(q)$ and logarithmic derivative at least $6/7$ in the base. At any one height the possible bases lie in an interval of log length $o(p^{-1/2})$. All are $O(\sqrt p)$ by the square cutoff. Eventually each step therefore buys at most one digit per height and at most one per column. There are at most $(1+o(1))\log p/\log\log p$ changes in a step. Indeed put $z=\log p/\log\log p$. Primes through $z$ account for $o(z)$ columns and for the others $q^j\log q<D_r$ forces $j\le(1+o(1))z$.

Let $A(x)$ count purchases of squares on the steps $13\le p\le x$. Telescoping to the first prime above $x$ and applying the [fixed cutoffs](#ROB.PROP005) gives
$$
 A(x)\sim\pi(\sqrt{2x})\sim2\sqrt{2x}/\log x .
$$
Purchases at heights at least three number $O(x^{1/3})$ in total. Only $O(x^{1/3}/\log x)$ columns reach three, each with $O(\log x)$ digits by the same tangent bound.

**Compare the words.** At a square purchase $q\sim\sqrt{2p}$ by the cutoffs on both sides. Its hit rate drops from $u=q^{-2}$ to $v=q^{-3}$. Before dividing by $\pi(p)+1$, use the two bounds
$$
 (1-v)^k-(1-u)^k,\qquad 1-(1-u+v)^k .
$$
The first is a lower bound for the whole change, since every altered column increases the probability of zero hits. The second bounds the contribution from this square by coupling the two tests with the same uniform draw at every question. For $k/p$ bounded both are asymptotic to $1-e^{-k/(2p)}$. When $k/p\to0$, expand to first order with error $O((k/p)^2)$. Away from zero use the exponential approximation. For $k/p\to\infty$, obtain a lower bound using only the first $\lfloor Cp\rfloor$ answers for fixed $C>0$, then let $C$ increase. The upper bound is at most one. These cases prove uniform relative precision by subsequences.

Every higher purchase had old hit probability $q^{-j}<2g(q,j)<2\log q/D_p=O(1/p)$, by the geometric sum and the old tangent price. Its contribution before division is $O(\min(1,k/p))$. After division the sum of all higher contributions on $Y\le p<2Y$ is
$$
 O(Y^{-2/3}\log Y\min(1,k/Y)).
$$
Summing over $Y=2^i X$ gives $o(X^{-1/2}\min(1,k/X))$. This also covers steps without squares. At infinite length each altered column contributes exactly its mixing weight.

**Sum the square contributions.** Since $1/(\pi(p)+1)\sim\log p/p$, integrate $w_k(x)=(\log x)(1-e^{-k/(2x)})/x$ against $dA(x)$ on $[X,\infty)$. Replace $A(x)$ by $A_0(x)=2\sqrt{2x}/\log x$. For large $x$ we have $\lvert w_k'(x)\rvert\le2w_k(x)/x$. Both $A_0(X)w_k(X)$ and the integral of $A_0\lvert w_k'\rvert$ are $O(X^{-1/2}\min(1,k/X))$. The relative error of $A$ tends to zero uniformly on this tail. Partial summation therefore gives an error of smaller order, including a possible single endpoint weight. With $A_0'(x)\sim\sqrt2/(\sqrt x\log x)$ the main term is
$$
 \sqrt2\int_X^\infty(1-e^{-k/(2x)})x^{-3/2}\,dx.
$$
Already $[X,2X]$ gives the required order. Substitution $t=\sqrt{X/x}$ proves the formula. ∎

## Discrepancy blowout charts

| Test | Window | Reference | Log term | Budget | Forced comparison |
|---|---|---|---|---|---|
| [Outside primes](#chart-opt-free) | $p\ge13$ | $W_2$ | $\log q$ | $s<p^2/2$ | All winners supported below $p$ |
| [Returning residual](#chart-opt-return) | $y>1$ | $D(y,t)$ | $h$ | One switch per pair | Return impossible |
| [Margin between switches](#chart-opt-value) | Fixed $t$ | $V(y)$ | $s=y+\log t$ | $dy$ | Slope $-1/(s\log s)$ |
| [Simultaneous search](#chart-opt-search) | $K$ supports | $M$ candidates | $\log(2K)$ | Ordered scan | $O(M\log(2K)+K)$ evaluations |
| [Global records](#chart-opt-finite) | Through 23,159 | All earlier $R$ | $\log R$ | 81 residuals | 2,579 records |
| [Tangent test](#chart-opt-price) | Same | First-digit rates | $\log p$ | One price | Certifies 95 |
| [Unbounded supports](#chart-opt-open) | All $p\ge13$ | Best earlier $R$ | $\log R$ | Two barriers | Global strictness open |
| [Two fractional comparisons](#chart-opt-adjacent) | One optimal residual | Integer first layer | $U_2(\log t)$ | Adjacent prime on either side | Weak inequalities certify strict records |
| [Which support optima set records through ten million?](#chart-opt-million) | $13\le p\le10^7$ | Strict ordinary records | Log gain | 731 intervals, 1462 endpoint checks | All 664,574 winners |
| [What changes on old columns?](#chart-opt-inherited) | Successive optima from $X$ | Freeze old heights first | $k$ questions | Sum of word distances | Equivalent to $2\sqrt{2/X}\int_0^1(1-e^{-kt^2/(2X)})dt$ |
| [Can the changes accumulate indefinitely?](#chart-opt-unlimited) | Same supports | Directing laws | Harmonic series | Unlimited questions | Fresh sum diverges, old tail $\sim2\sqrt{2/X}$ |
