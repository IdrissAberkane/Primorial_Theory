# Can the same primes cover every scale?

Suppose the demon has managed all the [compulsory replacements](#ALIGN.THM002). When a prime comes back at the next scale, we must ask what came back with it. An old prime can strike a new centre. A centre can also have several quite different prime divisors. We shall count each centre once and keep its alternatives visible.

There are three questions.

* **Can the prime be used again?** At intermediate scales there is a limiting curve for the fraction of centres with an earlier witness.
* **Must it be used again?** On those same scales most centres also have an unused witness. On long intervals even a free choice of witnesses requires extensive repetition.
* **Does every centre have a witness?** At the physical zero, a restriction preserving every twin reduces this last test to one-prime and two-prime counts.

## One origin and disjoint intervals {#reuse-setting}

Use the [same physical window and maximizing set](#alignment-data). Thus $p$ is prime,
$X=p^2$, $W=[p+2,X-1]\cap\mathbb Z$, $H=X-p-2$, $L=\log H$, $h=\log L$, $M=H/L^2$, $\alpha=1/4.27$ and $w=H^\alpha$. At a centre $y$ a prime $q$ strikes if $q\mid y^2-1$. Write

$$
 V(z)=\prod_{\ell\le z}(1-\nu_\ell/\ell),\qquad \nu_2=1,\quad \nu_\ell=2\ \ (\ell>2)
$$

over primes. The averaging in a complete CRT block is exact. The principal issue is transferring a statement to the centres selected by the demon.

Assume a void when using the aligned set $S$, the centres passing through $p$ except for tests in the maximizing list $R\subset(w,p]$. By [the population bound](#ALIGN.LEM001),

$$
 N=|S|\gg H/L^5,\qquad \sigma=\sum_{q\in R}1/q\le68/L.
$$

The local estimates only need these two inequalities and the indicated size and position of the primes. For a fixed $x\in S$, a power of two $J$ and a direction $\pm$, write

$$
 I_J^\pm(x)=\{x\pm j:J<j\le2J,\ j\in\mathbb Z\}.
$$

Work inside $W$. Call the two intervals at a given $J$ a shell. On each side form $A_J^\pm$ by keeping the sites passing through $J^\alpha$ and also passing all of $R$. These are the **candidates**. A possible replacement at $y\in A_J^\pm$ is any striking prime at most $p$. All are outside $R$ and above $J^\alpha$. The first replacement $Q(y)$ is the least such prime, with value $\infty$ when there is none. For finite $Q(y)>2$ record its root $e\in\{-1,1\}$ by $y\equiv e\bmod Q(y)$.

The old intervals $1\le j\le J$ were nested. Here no two sides or scales count the same integer. Throughout, “almost every anchor” means that one exceptional set of $o(N)$ choices of $x$ may be discarded, simultaneously for the stated scales. It does not mean that the physical tests are translated randomly. The estimates are asymptotic. In particular comparisons such as $5H^{1/h}<H^{1/500}$ are meant only for sufficiently large $H$.

## REUSE.LEM001 · How far must the demon look for a new prime?

Use the [explicit cutoffs](#ALIGN.THM002) $\beta=15/64+3\cdot2^{-22}$ and $\beta_+=\beta+2^{-26}$. Thus $\gamma=\beta-\alpha>0$. The candidates and the first replacement still use $\alpha=100/427$.

Fix $\delta>0$. At almost every anchor, simultaneously on both sides for
$L^{4+\delta}\le J\le H/(2L^6)$, we have $|A_J^\pm|\asymp J/\log^2 J$. At least $cJ/\log^2 J$ of these sites pass through $J^{\beta_+}$ and have **no** possible replacement appearing anywhere within distance $J^\beta$ of $x$. Even a prime seen on a rejected site counts as having appeared. Under the void, more than $J^\beta$ distinct new primes above $J^{\beta_+}$ must strike these sites on each side.

**Proof.** The proof of [the neighbourhood estimate](#ALIGN.THM002) works for any $J$ consecutive offsets. Translating the offset interval preserves the complete turns, the bound for the remainder and the identity $\sum_u T_u=J$. Use the same upper square for either cutoff $J^\alpha$ or $J^{\beta_+}$. For later use, if at least $\lambda J/\log^2 J$ sites passing that cutoff are lost to $R$, the number of such starts satisfies

$$
 m\ll_\epsilon H\sigma/(\lambda^2 J^{1-\epsilon})
 \qquad(\lambda\ge C_\epsilon/L,\ J\ge L^{4+\delta})
$$

for fixed small $\epsilon>0$. Indeed in the upper-square estimate there the mean is $O_\epsilon(mJ\sigma/\log^2 J)$. The rounding term $J^{\epsilon/4+o(1)}m\sigma$ is also absorbed. Squaring the remaining inequality gives the displayed bound. With $\lambda$ fixed small, sum over the two signs and the dyadic lengths as there, and omit the $O(H/L^6)$ edge starts. The [two-class bounds](#PAIR.THM001) give the size assertion at $J^\alpha$. By the stronger estimate in [the same neighbourhood proof](#ALIGN.THM002), $\gg J/\log^2 J$ sites still pass through $J^{\beta_+}$ and pass $R$.

Here is a bound on the number of old labels in a short inner interval. Let $d(y)=\omega(y-1)+\omega(y+1)$ on $W$ and zero outside, with $\omega$ counting distinct prime factors. Since $2^{\omega(n)}$ counts squarefree divisors,
$\sum_{n\le X}2^{\omega(n)}\le X(1+\log X)$. Cauchy gives $\sum_{y\in W}2^{d(y)/2}\ll HL$. Thus $\sum_{d(y)>C h}d(y)\ll H/L^9$ for large absolute $C$. Except at $O(H/L^9)$ starts, every centred interval has average of this tail at most one. To see it, choose one offending interval per bad start, retain disjoint intervals greedily in decreasing length, and triple their lengths about their centres. They now cover every bad start, and the sum of the retained lengths is at most the tail mass.

Consequently the interval of radius $J^\beta$ has $O(J^\beta h)$ labels. Only those above $J^{\beta_+}$ can strike a retained site. By division into turns, together they strike at most

$$
 O\big(J^\beta h(J^{1-\beta_+}+1)\big)=o(J/\log^2 J)
$$

sites on the new side, since $h\le\log J/(4+\delta)$ and $\beta_+>\beta$. Each further prime can strike at most $2(J^{1-\beta_+}+1)$ retained sites. Even another $J^\beta$ names cannot exhaust them. $\square$

In particular, choose successive dyadic lengths with $2J_i\le J_{i+1}^\beta$. Taking the smallest possible next length gives order $\log L$ such stages between the stated endpoints, by taking logarithms twice. At each stage the indicated sites require labels absent from **all** earlier stages. Adjacent dyadic scales allow much more reuse.

## REUSE.LEM002 · Transporting the first two moments to the physical interval

We need to read many short intervals about the actual anchors, even after an individual prime and root are specified. The useful objects to transport are a lower and an upper polynomial. Their averages over a complete block are close, and both fluctuate little in the physical sample.

Take any proper menus of at most two forbidden residues per prime through $z\le z_0=H^{1/500}$, with omissions allowed. Write $F$ for the passing indicator, $V$ for its product density, $\xi=(\log z)/L$ and take $z\ge2$. There are functions $B\le F\le U$, with $U\ge0$, whose full-block means satisfy

$$
 \overline B\ge V(1-C\xi^2),\qquad \overline U\le V(1+C\xi^2),\qquad
 \overline B\ge V/2
$$

for large $H$. For $P=B$ or $U$ and any $T$ consecutive offsets, define $P_T(b)$ as the mean of $P$ at these offsets from $b$. For $b$ uniform on **any** interval of length at least $H^{0.99}$,

$$
 \boxed{\quad\mathbb E_b |P_T(b)-\overline P|^2/V^2
       \ll L^{38}/T+H^{-1/2}.\quad}
$$

**Construction.** Use the [weighted square](#CH25.LEM003) with $D=H^{2/25}$, $g(d)=(1-\log d/\log D)_+$. At each tested prime put $p_\ell=\nu_\ell/\ell$ for its actual hit probability, $I_\ell$ for its hit indicator, $\theta_\ell=p_\ell/(1-p_\ell)$, and $Y_\ell=(p_\ell-I_\ell)/(1-p_\ell)$. For squarefree products of the tested primes put $Y_d=\prod_{\ell\mid d}Y_\ell$. Select a random divisor $D_*$ by independent inclusions with probabilities $p_\ell$. Set

$$
 A=\sum_d g(d)Y_d,\qquad a=\mathbb E g(D_*),\qquad
 U=(VA/a)^2,\qquad B=(1-\sum_\ell I_\ell)U .
$$

At a passing site $A=a/V$. Elsewhere $B\le0$. By prime summation,
$a\ge1-\sum p_\ell\log\ell/\log D\ge0.9$ eventually. Orthogonality gives $\overline U/V=\mathbb E g(D_*)^2/a^2$. The variance in the numerator is at most $\mathbb E(\log D_*/\log D)^2\ll\xi^2$, by expanding the second moment. At a hit, pairing $d$ and $\ell d$ in $A$ as in the weighted-square proof gives

$$
 \sum_\ell \overline{I_\ell U}/V
 \le a^{-2}\sum_\ell p_\ell(\log\ell/\log D)^2\ll\xi^2 .
$$

The last sum before division by $a^2$ is at most $(1+o(1))(\log z_0/\log D)^2$ by comparison with the full cap through $z_0$. This also proves the stated fixed lower bound.

**Why a short interval sees the means.** For a character of exact order $d>1$ on the squarefree product, the normalized Fourier coefficient obeys

$$
 |\widehat P|/V\ll L\prod_{\ell\mid d}3\theta_\ell .
$$

Indeed expand $A^2$ in pairs of divisors, take absolute values after integration at each prime, then remove the support restrictions on the pair. At a trivial local character only neither or both occurrences of $Y_\ell$ remain, costing $1+\theta_\ell$. At a nontrivial one the two single occurrences each cost at most $\theta_\ell$ by the explicit formula for $Y_\ell$, and the double occurrence costs at most $\mathbb E Y_\ell^2=\theta_\ell$. The product of all $1+\theta_\ell$ is $1/V$. An extra $I_\ell$ costs at most $4p_\ell$ at that prime since $Y_\ell=-1$ there. Relative to the preceding bounds the total extra factor is $O(1+\sum p_\ell+\omega(d))=O(L)$ since nonzero terms have $d\le D^2 z$.

For a uniform full-block start, Parseval and [the remainder identity](#CH25.THM001) now give relative variance at most

$$
 \frac{C L^2}{T}\prod_{\ell\le z}(1+9\ell\theta_\ell^2)\ll L^{38}/T .
$$

In fact at order $d$ the sum of squared unnormalized interval sums over primitive characters is at most $dT$. The product exponent is $36$ because $9\ell\theta_\ell^2\le36/\ell+O(1/\ell^2)$ away from the first primes.

For the transfer to physical starts, expand into congruence indicators. The absolute coefficient sum of $A$ is at most $D^{1+o(1)}$, since each local factor costs at most nine and $9^{\omega(d)}\le D^{o(1)}$ for $d\le D$. For $P$ the cost is at most $zD^{2+o(1)}$ up to an absolute constant. Translations and normalized averaging do not increase that cost. Products of congruences are single congruences or empty. Thus the mean of the squared deviation differs from its full-block value by $O(z^2D^{4+o(1)}H^{-0.99})$ by counting complete turns. Even after division by $V^2\gg L^{-4}$ this is $O(H^{-1/2})$. $\square$

## REUSE.THM001 · The first physical divisor on intermediate scales

Use the range

$$
 \exp(h^3)\le J\le H^{1/h}.
$$

In auxiliary calculations allow the lower endpoint $\exp(\alpha h^3/2)$ as well. At almost every anchor, on both sides and simultaneously throughout this enlarged dyadic range,

$$
 |A_J^\pm|=(1+o(1))J V(J^\alpha),\qquad
 \Pr_{y\in A_J^\pm}\{Q(y)>b\}
 =\left(\frac{\alpha\log J}{\log b}\right)^2+o(1)
$$

for $J^\alpha\le b\le5J$ uniformly. Probabilities here mean fractions of the actual sites. The symbol $\infty$ is allowed in the tail. For the recycling argument we need the names of the primes as well.

Fix a side and a root $e$. Let $n_{J,q,e}$ count the candidates having $Q(y)=q$ and $y\equiv e\bmod q$. Put $m_{J,q}=J V(q^-)/q$, where $V(q^-)$ stops just before $q$. On the range $J^\alpha<q\le J/L^{100}$ the following hold simultaneously,

$$
 \begin{aligned}
 \sum_q |n_{J,q,e}-m_{J,q}|&=o(J V(J^\alpha)),\\
 \sum_{q:\ n_{J,q,e}<m_{J,q}/2}1/q&\ll 1/L .
 \end{aligned}
$$

**Proof.** By [the shell estimate](#REUSE.LEM001) at threshold $C_\epsilon/L$, the tests in $R$ remove $O(J V(J^\alpha)/L)$ sites through the early cutoff at almost every anchor, simultaneously for these lengths. Indeed even a fixed small power of the shortest length beats every power of $L$. In this range $5J<w$ eventually.

First omit $R$. Apply [the two polynomials](#REUSE.LEM002) to the tests through $b$. The relative deviations of their averages from their respective means are at most $1/L$ in units of $V(b)$ except on a fraction $O(L^2(L^{38}/J+H^{-1/2}))$ of starts. Take the endpoints and integer powers of two between them for $b$ at every $J$. There are $O(L^2)$ choices. The union of the exceptions still has size $o(N)$ because $H/N\ll L^5$. Since $\log(5J)/L=o(1)$ the two means squeeze the count. The [twin product](#CH25.PROP002) and monotonicity fill the gaps between consecutive cutoffs. The deletion cost for $R$ gives the asserted probabilities.

Now fix $q,e$ and condition first on the residue of the anchor modulo $q$. In the required class the offsets give $T=J/q+O(1)$ consecutive progression parameters. As the anchor moves in its class, its quotient moves over $H/q+O(1)$ consecutive integers. The step $q$ is a unit at all smaller primes. Pulling the earlier menus back to the progression gives precisely the preceding polynomial estimate on these quotients, since $q\le H^{1/h}$ and the quotient interval eventually exceeds $H^{0.99}$. For either polynomial the mean absolute deviation of the count divided by $m_{J,q}$ from its predicted full-block value, allowing for rounding, is

$$
 \ll L^{19}\sqrt{q/J}+H^{-1/4}+q/J\ll L^{-30}.
$$

Average over the anchor classes. Sum absolute errors with weights $m_{J,q}$ **before** using Markov's inequality. These weights sum to at most $J V(J^\alpha)/2$ by telescoping the product. Except on $o(N)$ anchors the sum of the two polynomial errors is at most $J V(J^\alpha)/L^2$ for every side, root and scale. The full-block means differ from the prediction by a relative $O((\log J/L)^2)=o(1)$, uniformly. The first-hit sets are disjoint so the deletion cost for $R$ is paid once. This proves the first assertion. For the second, the lower polynomial mean is eventually at least $3m_{J,q}/4$ in count units. A shortfall to below half must therefore cost at least $m_{J,q}/4$ in deviations and deletions. Since $V(q^-)\gg V(J^\alpha)$ in this range, the second assertion follows. $\square$

## REUSE.THM002 · The exact fraction that can recycle

Fix either side at $J$ in the intermediate range, and take $y$ uniformly from its actual candidates. For dyadic $1\le K\le J/2$ put $u=\log K/\log J$. Consider two ways of claiming reuse.

* The strict test asks for the first prime of $y$ to occur as a first prime at scale $K$ on **both** sides and at **both** roots, in four possibly different witnesses.
* The generous test allows **any** prime striking $y$ to occur at **any** other multiple of six within distance $2K$ of $x$, even one that failed the early tests.

At almost every anchor, for all these $J,K$ at once, **both fractions** are

$$
 \boxed{\quad F(u)+o(1),\qquad
 F(u)=
 \begin{cases}
 0&0\le u\le\alpha,\\
 1-(\alpha/u)^2&\alpha<u\le1 .
 \end{cases}\quad}
$$

In particular the fraction is about $78.06\%$ at the square-root scale and tends to $94.52\%$ at the preceding dyadic scale. The strict test implies the generous one even for small $K$ because a first prime above three implies passage through two and three. The denominator counts sites in the current shell, on the chosen side. It does not count distinct prime names.

![The fraction of sites with a reusable witness increases from zero after the cutoff exponent to about 94.52 percent at the adjacent scale.](../Figures/reuse.svg)

**Lower bound.** Take $K\ge J^{\alpha/2}$. All first primes of the current shell in $(J^\alpha,K/L^{100}]$ are eligible for the earlier profile because $K^\alpha<J^\alpha$. Remove the primes deficient in any of the four readings at $K$ in [the named-prime estimate](#REUSE.THM001). The discarded reciprocal mass is $O(1/L)$. Even the union of the bad lists at every such $K$ has mass $O(1/h)$ since there are $O(L/h)$ scales. The current profile therefore loses $o(1)$ of its probability to these primes, by its absolute error bound and $V(q^-)\le V(J^\alpha)$. Every remaining prime in the interval supplies all four witnesses. The tail formula gives the lower bound since $100\log L/\log J=o(1)$. An empty interval gives zero, as required up to $o(1)$.

**Upper bound.** For $K\le J/L^{200}$ the entire inner interval supplies $O(KL)$ different physical primes, by the size of the two integer endpoints. Those exceeding $KL^{100}$ can cover at most
$O(KL(J/(KL^{100})+1))=o(J V(J^\alpha))$ current sites. Every other repeat requires $Q(y)\le KL^{100}$. The tail formula gives the upper bound, including zero when this cutoff is below $J^\alpha$. This also settles all $K<J^{\alpha/2}$.

For larger $K$ a repeated prime must divide

$$
 (y-y')(y-y'-2)(y-y'+2)
$$

for two distinct centres. Both are multiples of six. None of the three integer factors vanishes, and all have absolute value at most $4J+2$. Thus $Q(y)\le5J$ for a repeat. The tail law at $5J$ gives $1-\alpha^2+o(1)$, and $u=1+o(1)$ here. $\square$

**The lifetime of a name.** With the same denominator, let $D(y)$ be the number of earlier dyadic scales where its first prime occurs as a first prime on a specified side and root, and put $m=\log_2 J$. Take $D=0$ if $Q=\infty$. The mean fraction of earlier scales on which the name returns is

$$
 \frac{\mathbb E D}{m}=\int_0^1 F(u)\,du+o(1)=(1-\alpha)^2+o(1)
 \simeq 0.58646 .
$$

Indeed the indicated event lies between the two tests and we sum a uniform error over $m$ terms before dividing. Earlier shells of bounded size, if omitted, have negligible weight. This is a count of reappearances, with each scale counted once.

## REUSE.COR001 · How much reuse can be avoided?

At the same intermediate scales and on the same candidates, one can assign **different prime names to different sites**, across both sides and all these shells simultaneously at a fixed good anchor, leaving at most $O(J/L^2)$ candidates unassigned on each side. Thus the fraction that might require repetition is at most

$$
 O\left((\log J/L)^2\right)=o(1).
$$

This does not require the void. The reserve of unused alternatives explains why a high rate of first-prime recurrence need not indicate a shortage.

**Proof.** Every site having a prime divisor of $y^2-1$ in $(5J,z_0]$ can take one such prime. It lies below $w$, hence outside $R$. By the [three root differences](#REUSE.THM002) it cannot strike another centre in the current or any earlier shell. Comparing two uses at the larger of their scales proves injectivity across the whole assignment. The sites left over pass the mask through $J^\alpha$ and also throughout $(5J,z_0]$. Its density is

$$
 V(J^\alpha)V(z_0)/V(5J)\asymp L^{-2}.
$$

Apply [the upper polynomial](#REUSE.LEM002) to this mask and take the same union over starts and scales. The bound holds even before deleting sites struck by $R$. $\square$

**How many alternatives?** In fact for a fraction $1-o(1)$ of the candidates there are at least $(1-o(1))\lambda_J$ such primes, where

$$
 \lambda_J=\sum_{5J<q\le z_0}2/q=2\log\frac{\log z_0}{\log(5J)}+o(1)\longrightarrow\infty .
$$

Write $d(y)$ for their number. Keep the early tests compulsory and select each of these later tests independently with probability $1-t$. The average passing indicator is the early indicator times $t^{d(y)}$. The average of the corresponding upper polynomials majorizes this quantity. Its mean is $\ll V(J^\alpha)e^{-(1-t)\lambda_J}$ by the product law. Its deviation in mean square on physical intervals is $\ll V(J^\alpha)^2(L^{38}/J+H^{-1/2})$ by Jensen and [the same estimate](#REUSE.LEM002). There is only one averaged polynomial per chosen $J,t$. Thus on good anchors, taking $t=1-\lambda_J^{-1/3}$,

$$
 \mathbb E_{A_J^\pm}t^{d(y)}
 \ll e^{-(1-t)\lambda_J}+L^{-10}.
$$

The additional threshold $L^{-10}$ still costs $o(N)$ exceptional anchors since $J\ge\exp(h^3)$. For $d(y)\le(1-\lambda_J^{-1/4})\lambda_J$ divide this estimate by $t^{(1-\lambda_J^{-1/4})\lambda_J}$. The first term tends to zero since its logarithm is at most $-\lambda_J^{5/12}+O(\lambda_J^{1/3})$. The other does too since $\lambda_J=O(h)$. All these choices describe divisors already present at the physical origin. The randomization only evaluates their generating function.

## REUSE.THM003 · An exact order of cost for a limit on reuse

For a fixed anchor take a list of $n$ one-sided shells, counting the two sides separately. A partial assignment chooses at most one striking prime per candidate. Give a prime permission to serve at most $k$ of the $n$ intervals, with no restriction on how many of its own sites it serves in one interval. Let $P_k$ be the greatest attainable **minimum fraction assigned** among the $n$ intervals. We can also impose the first-prime rule, allowing a site to be omitted but never relabelled.

**Intermediate scales.** Take both sides of all dyadic $J$ with $\exp(L/(2h))\le J\le\exp(L/h)$. For every $1\le k=o(n)$, at almost every anchor,

$$
 \boxed{\quad P_k^{\mathrm{first}}=\alpha^2+o(1),\qquad P_k^{\mathrm{free}}=1-o(1).\quad}
$$

For the first rule keep the sites with $5J<Q\le z_0$. Their fraction is $\alpha^2+o(1)$ by [the first-divisor law](#REUSE.THM001) and [the alternatives bound](#REUSE.COR001), and each of those primes is unique across the assignment. For the upper bound allow all sites with $Q>J/L^{100}$, of fraction $\alpha^2+o(1)$. Below that cutoff the named-prime estimate bounds the fraction paid by any list of primes by $C\sum 1/q+o(1)$ on its interval. The error is uniform over lists because it is an absolute sum. All first primes in this lower range lie between $\exp(\alpha L/(2h))$ and $\exp(L/h)$, of bounded total reciprocal mass. Summing over the intervals costs $O(k)+o(n)$. Divide by $n$ and use the minimum no larger than the mean. Free assignment uses [the injective choice](#REUSE.COR001).

**Long scales.** We can take $\eta=1/1281$. On both sides of all dyadic

$$
 H^{1-\eta}\le J\le H/(2L^6)
$$

we have $n\asymp L$ and, under a physical void,

$$
 \boxed{\qquad P_k^{\mathrm{free}}\asymp P_k^{\mathrm{first}}\asymp k/n,\qquad 1\le k\le n .\qquad}
$$

This holds at every anchor with the indicated shells inside $W$. Every complete assignment requires a set of primes of reciprocal mass $\gg1$ each serving $\gg L$ intervals. A positive proportion of pairs of intervals share $\gg1$ reciprocal mass of assigned primes.

**Proof.** In any interval of length $J$ in this range, the [two-class lower bound](#PAIR.THM001) leaves $\gg J/L^2$ sites through $J^\alpha$. For $J^\alpha<q\le p$ a specified residue has length $J/q+O(1)\gg H^{0.39}$ in its progression. The [short upper sieve](#CH25.LEM002) through a small fixed power of $H$ inside the early tests leaves at most $C J/(qL^2)$ sites. Consequently deleting the strikes of $R$ costs $O(J/L^3)$.

To use one population at all lengths, also insist on passage through $w$. For sufficiently small $\eta$ this follows already from the progression estimate since the extra reciprocal mass is at most $\log(1/(1-\eta))+o(1)$. For the stated $\eta$ we have the exact identity $(1-1/1281)(15/64)=100/427$. Thus $J^\alpha\le w\le J^{15/64}$, so the two-class lower bound applies directly through $w$ before deleting $R$. The **same fixed population**

$$
 D=\{y\in W:y\text{ passes through }w\text{ and passes }R\}
$$

has $\gg J/L^2$ members in every one of these intervals. It is contained in the local candidates, which have size $O(J/L^2)$.

**Range of cutoffs on long scales.** Keep $S,R$ fixed. The same proof allows a local test through $J^u$ and one common test through $H^a$ for any fixed

$$
 \alpha\le u\le a<\beta_+,\qquad
 0<\eta<1/10,\qquad a/(1-\eta)<\beta_+ .
$$

Indeed $J^u\le H^a\le J^{\beta_+}$. Before deleting $R$, the [extended interval bound](#ALIGN.THM002) leaves $\gg J/L^2$ sites through $H^a$ in **every** such interval. The progression estimate still charges $R$ only $O(J/L^3)$. Hence

$$
 D_a=\{y\in W:y\text{ passes through }H^a\text{ and passes }R\}
$$

has $\gg J/L^2$ members per interval, all among the local candidates through $J^u$ passing $R$. Their total number is $O(J/L^2)$ by the upper bound at $J^\alpha$. This changes only the long-scale tests. The intermediate law and its figure retain $\alpha$.

**Cost of a permission.** For either choice of local cutoff, a prime $q$ can therefore serve at most a fraction $C'/q$ of an interval's candidates. All available primes exceed $H^{(1-\eta)\alpha}$ and their reciprocal mass is bounded. The sum of fractions paid with reuse limit $k$ is $O(k)$, proving the upper bound.

For the other direction, under coverage assign every candidate to its first prime. Independently for each prime choose a uniform $k$-subset of the intervals and retain only its assignments there. Each interval's retained fraction has mean $k/n$. Its variance is at most $(k/n)C'H^{-(1-\eta)\alpha}$, since the contributions for different primes are independent, with weights summing to one and each weight at most $C'H^{-(1-\eta)\alpha}$. Chebyshev and a union bound give positive probability that every fraction is at least $k/(2n)$. This random choice only partitions permissions. No independence of the physical strikes has been assumed.

Finally let $r_q$ count the intervals actually served by each prime in a complete assignment. Then $\sum r_q/q\gg n$ while $\sum 1/q=O(1)$ over the possible primes. Discarding $r_q<c n$ for a small constant $c$ leaves reciprocal mass $\gg1$. Summing $\binom{r_q}{2}/q$ gives $\gg n^2$. The pair assertion follows since each pair has bounded total mass. $\square$

## REUSE.THM004 · The same primes on consecutive scales

On the long scales fix **one** rule assigning each member of $D$ to a striking prime and its root, for example the least prime. Use the same rule throughout the window. Under the void, at almost every original anchor $x\in S$, there is a run of

$$
 \boxed{\qquad \gg L/\log L\quad\text{consecutive dyadic lengths}\qquad}
$$

and a single set of primes of reciprocal mass $\gg1$ such that each of them accounts for $\gg J/(qL^2)$ assigned sites on **each side at every length of the run**, with one fixed root per prime. Each of these primes is outside $R$ and above $w$. The run and the set may depend on the anchor. The exceptional set can depend on the assignment rule.

**Proof.** First discard anchors within $H/L^6$ of either endpoint, costing $O(H/L^6)=o(N)$. For each signed name $(q,e)$ put $f=qL^2$ at the sites assigned that name and zero elsewhere, extending by zero off $W$. All its averages on intervals of length at least $H^{3/4}$ are bounded by an absolute $B$. Indeed apply the same progression bound as above, retaining only a sufficiently small fixed power of the early tests. At each long side the sum of these averages weighted by $1/q$ is at least a constant $a>0$, by the lower bound on $D$. The total weight of all possible names is bounded by an absolute $b$. We show that the averages cannot keep changing for a typical anchor.

**Two grids.** Use the nested ordinary dyadic intervals on the integers, and a second copy translated by a fixed integer with alternating binary digits through all the required levels. At length $32J$ their boundaries are separated by more than $8J$ for large $J$, since the translation modulo that length divided by the length is within $1/(32J)$ of $1/3$ or $2/3$. Thus some cell of that length containing $x$ contains the whole interval $[x-2J,x+2J]$. It also contains the ordinary dyadic $J$-cell of $x$.

Fix a small $\tau>0$ and then a fixed integer $s$ so large that $4B\cdot32/2^s<\tau$. Call a cell at one of the tested lengths $32J$ bad for this name if any depth-$s$ subcell has average differing from the parent average by more than $\tau$. On a good containing cell both side averages and the ordinary $J$-cell average are within $2\tau$ of its average. Indeed all full subcells satisfy the bound and at most two partial subcells contribute at the ends. Nonnegativity bounds each partial sum by the full sum. Every subcell still has length above $H^{3/4}$ eventually.

**The cost of a change.** On either grid and inside any parent $P$, the sum of lengths of bad cells contained in it is at most $s2^s B^2|P|/\tau^2$. A bad cell $C$ spends at least $2^{-s}\tau^2|C|$ in the sum of squared deviations of depth-$s$ averages from its mean, weighted by subcell lengths. Expanding one level at a time telescopes this sum into the increases of squared averages. Each increase is counted at most $s$ times, and the final total is at most $B^2|P|$.

On the ordinary grid also track a reference average along each descending chain of $J$-cells. Begin with the largest, and reset the reference at the first cell whose average differs from it by more than $\tau$. Repeat from there. From any reset cell the mean number of further resets is at most $B^2/\tau^2$. Indeed divide into first-reset descendants and the terminal cells where no reset occurs. The increase in the length-weighted mean square pays at least $\tau^2$ times the proportion reset. Iterate until the terminal level.

Both counts have exponential tails. For the bad cells let $K$ bound the expected number of visits in any subtree by the preceding length sum. Markov bounds the chance of $\lceil 2K+2\rceil$ visits by $1/2$. Stop at that visit and apply the same estimate inside each disjoint stopping cell for the subsequent visits. Iteration gives a geometric bound. The same proof applies starting at each reference reset. A union bound combines the two grids and the reset count. The top cells meeting $W$ have total length $O(H)$ on either grid. Consequently, writing $Z_{q,e}(x)$ for the combined count of bad visits on both grids and resets, some absolute $c>0$ gives

$$
 \sum_{x\in W}\exp(cZ_{q,e}(x))\ll H .
$$

**Combining the names.** Add zero-valued dummy weight if necessary to normalize the weights $1/(bq)$ to a probability. By convexity of the exponential the same bound holds for their weighted mean. Since $N\gg H/L^5$, at all but $o(N)$ anchors

$$
 \sum_{q,e} Z_{q,e}(x)/q\ll \log L .
$$

Divide the long levels into $\lceil C\log L\rceil$ consecutive blocks of nearly equal sizes. For sufficiently large fixed $C$, one block has total cost below $a/(4B)$. Discard every name with a bad visit or reset in that block. The discarded mass is below $a/(4B)$. On one side at one reference level the remaining names with average at least $a/(4b)$ carry total weight at least $a/(2B)$, by the bounds $a,b,B$. On the whole block the ordinary averages for each retained name differ by at most $2\tau$ since its reference never resets there. Each side is within $4\tau$ of its ordinary average by the two-grid comparison. Choose $10\tau<a/(8b)$ at the outset. The selected names then have averages at least $a/(8b)$ on both sides throughout the block. Keeping one qualifying root per prime loses at most half the mass. $\square$

For each fixed $D_a$ in the [long-scale range](#REUSE.THM003), the same run conclusion holds with $D_a$ in place of $D$ and primes above $H^a$ in place of primes above $w$. The proof uses the common lower count on every long side, the same progression upper bound and one assignment on the entire population. The exceptional set may depend on this choice.

The result concerns the same tests at the actual origin. Passing from one length to another has not moved a forbidden residue.

## REUSE.THM005 · The remaining test at physical zero

Put the order of the shells aside. Even a prime seen a thousand times cannot cover a site where it divides neither endpoint. We now construct a large subpopulation on which the whole question of coverage is decided by the first **two** hit moments. This step preserves every actual twin in $W$.

Here we do **not** assume the void. Use any $R\subset(w,p]$ of reciprocal mass $\le68/L$, including the empty set. Choose a sufficiently small fixed $\epsilon>0$, set $z=X^{1/4-\epsilon}>w$ and put

$$
 \mathcal B=[z,X^{1/4+3\epsilon}].
$$

Keep centres $y\in W$ with $y-1$ prime and $y+1$ squarefree, passing the tests through $z$ and all tests of $R$. Exclude the following two arithmetic shapes for $y+1$.

* It has two distinct prime factors in $\mathcal B$.
* It is the product of two primes both at most $p$.

Call the remaining population $B$. Then $B\subseteq D$ for the population through $w$ passing $R$, and $|B|\gg_\epsilon M$. Every twin is retained. Every site in $B$ has exactly **zero, one or three** available prime labels through $p$.

Let $P$ be any list of previously used primes at most $p$. Delete from $B$ every site hit by $P$, obtaining $B_P$. For each prime $q\le p$ outside $P$ let $b_q$ count its sites in $B_P$, and $b_{qr}$ those hit by both $q,r$. Write $A_1=\sum_q b_q$ and $A_2=\sum_{q<r}b_{qr}$. Then the number $T$ of actual twins in the entire window satisfies, for **every** $P$,

$$
 \boxed{\quad T=|B_P|-A_1+\frac23 A_2 .\quad}
$$

Consequently complete coverage at zero requires equality $A_1-\frac23 A_2=|B_P|$ after every history. These equalities express the same count. They cannot be treated as independent chances of extinction.

**Proof of size.** In [the prime endpoint argument](#ALIGN.LEM001) the lower sieve before the four-factor subtraction supplies $\gg\epsilon M$ sites with $y-1$ prime and $y+1$ free of primes through $z$, with an absolute constant for small fixed $\epsilon$. A possible equality at the cutoff costs $O(X/z+1)$ sites. Repeated factors above $z$ cost $O(X/z)$ by summing $X/n^2$ for $n>z$. The tests of $R$ cost $O(M/L)$ by [the single-progression bound](#CH25.LEM002).

For two fixed primes in the band, the progression on which their product divides $y+1$ has length at least of order $X^{1/2-6\epsilon}$. On it, test both endpoints through a sufficiently small fixed power of $X$. The same upper sieve bounds its contribution by $O(M/(qr))$ with an absolute constant for small $\epsilon$. The reciprocal sum of the band is $O(\epsilon)$ eventually by Mertens. Thus the first exclusion costs $O(\epsilon^2 M)$. For the second, fix the first prime $q>z$. Count primes $r\le p$ for which $qr-2$ is prime. Both primes counted in the two tests are above $z$ on our sites, and the early menus on $r$ exclude $0,2/q$. A fixed small power of $p$ suffices for the bound $O(p/L^2)$ per $q$. There are $O(p/L)$ primes $q$, so the total is $O(M/L)$. Fix $\epsilon$ small before passing to large $p$. This proves the size.

**Proof of the three degrees.** All labels must divide $y+1$. Five factors are too many because $z^5>X$. Four force each factor into $\mathcal B$. If there are exactly two labels $q,r$, either $y+1=qr$ or another prime exceeds $p$. In the latter case $qr<p$, so $q,r<p/z=X^{1/4+\epsilon}$. Both cases have been excluded. Prime endpoints pass every restriction, and a composite integer at most $p^2$ has a prime divisor at most $p$.

Every site still present after deleting $P$ keeps its full set of labels. On the allowed degrees $d=0,1,3$ the exact indicator of zero is

$$
 \mathbf1_{d=0}=1-d+\frac23\binom d2.
$$

Summing proves the formula. Equivalently a prime earns $b_q-\frac13\sum_{r\ne q}b_{qr}$ sites. A private site pays one unit to its prime, a triple pays one third to each. Any sum over previously used names and new names must keep these shares on the same population. $\square$

**The de Finetti reading.** On nonempty $B_P$ hide a uniform site. Draw independently with replacement from a fixed list of $r>0$ remaining primes containing all its possible labels, and record hits. If $m_1,m_2$ are the probabilities of a hit and of two successive hits, [conditional independence](#CH23.LEM009) gives $r m_1=\mathbb E d$ and $r^2 m_2=\mathbb E d^2$. Therefore

$$
 \frac{3T}{|B_P|}=3-4r m_1+r^2m_2 .
$$

This experiment distinguishes the zero atom with only two moments. The filtering which makes that possible is arithmetic. It uses primality of the left endpoint and explicit factor restrictions on the right. Computing the moments remains a prime-counting problem.

## REUSE.EX001 · A triple paid once

At $p=23$ use the same centre interval $25\le y\le528$, take the early tests through three, $R$ empty, and keep the prime left endpoint and squarefree right endpoint. Remove right endpoints which are products of two primes at most 23. The thin-band exclusion is unnecessary here. Four factors would cost at least $5\cdot7\cdot11\cdot13$, and two labels with a further prime above 23 cost at least $5\cdot7\cdot29$.

Of the 36 retained sites, 21 pass, 14 have one label, and one has three. At $384$ the endpoints are $383$ and $385=5\cdot7\cdot11$. The 17 single incidences and three pair incidences give $36-17+2=21$. After using five, 29 sites remain with eight incidences and no shared hit, giving $29-8=21$. This finite example illustrates the exact accounting independently of the large-scale estimates.

## REUSE.PROP001 · What the code remembers

The [earlier alignment set](#ALIGN.THM001) $E$ concerns the exceptional midpoints of the original family $R$. A chain of replacement names is a separate observation. For the latter, in a long block of $n$ one-sided intervals with reuse cap $k$, the support of a named prime has at most $\sum_{i=0}^k\binom ni$ possibilities. Given $n,k$ and a fixed ordering, its rank needs at most the ceiling of the binary logarithm of that number in bits. With complete coverage the [recurrence bound](#REUSE.THM003) requires many large supports. Their actual descriptions may still be short.

Now require an integer address $t$ to lie in $E$, to admit a prescribed execution, and to be a mismatch of ACV stopping signs at lag $b>0$. Use the B-site ordinal on a fixed V ray above one for this last test. If the word $u\mapsto(Au-f)/B$ is required $i$ times behind and $j$ times ahead of $t$, the [execution criterion](#CH23.THM021) selects one class modulo $d=A^iB^j$, a product of powers of two and three. The [stopping colours](#CH07.THM010) are settled through level $v=v_3(b)$ outside one class modulo $3^v$. Both positions have the same residue at this level. A mismatch therefore requires that unresolved class. Incompatible conditions leave nothing. Otherwise put $d_*=\operatorname{lcm}(d,3^v)$.

In any $T_0$ consecutive nonnegative indices, the number meeting all three requirements is

$$
 \ll\min\left(1+T_0/d_*,\ L^6\left(1+\frac{T_0}{d_*\exp(w/L^9)}\right)\right).
$$

Indeed the two congruences give one progression of step $d_*$, a unit on $R$. Divide its opportunities into pieces of diameter at most $\exp(w/L^9)$ and use [the progression form of the collision bound](#ALIGN.COR002) on each. A repeated ternary restriction is paid once through the least common multiple. Different histories ending at one address require their actual multiplicities. This bound makes no identification between a B-site ordinal and the numerical value of its arithmetic host.

## The twelve layers after replacement {#reuse-census}

| Layer | What survives when a prime is used again |
|---|---|
| Noether | The [site shares](#REUSE.THM005) sum to one on a struck centre. Changing the list of previously used primes preserves $T$. |
| de Finetti | On the filtered population the [first two hit moments](#REUSE.THM005) determine the atom at zero. Prime draws are exchangeable under the declared law. |
| Euclidian | [Complete turns and remainders](#REUSE.LEM002) transfer polynomial means to actual intervals and progressions. |
| Galois | The two roots leave just $0,\pm2$ as [differences modulo a repeated prime](#REUSE.THM002). The physical class modulo six rules out a distinct centre at distance two. |
| Ramsey | [Counting pairs of intervals](#REUSE.THM003) forces a positive proportion with common prime mass. The consecutive run requires additional spatial control. |
| Peano | [Disjoint successive shells](#REUSE.LEM001) prevent paying twice for one neighbour. A prime seen within $J^\beta$ cannot count as new at $J$. |
| Kolmogorov | [Support rank](#REUSE.PROP001) gives a description conditional on the length and cap. Large support alone gives no lower bound on program length. |
| Gödel | [Execution](#REUSE.PROP001) imposes an actual residue condition on the address read as input. |
| Divisor hypercube | [Randomly retaining prime tests](#REUSE.COR001) computes a generating function for the unused choices on one site. |
| Chinese chains | On [one population at all long scales](#REUSE.THM003), the [two nested binary grids](#REUSE.THM004) control changes in assignments. A unit step preserves the collision test for coded addresses. |
| μ-arithmetics | The [unresolved ternary class](#REUSE.PROP001) combines with execution by a least common multiple. Host weights require a separate calculation. |
| Gauss–Green | On the [tree of intervals](#REUSE.THM004) the sum of variance increases equals the terminal squared averages minus the initial one, with lengths as weights. Only the two edge pieces of a side escape full-cell accounting. |

**The remaining inequality.** The demon can draw on a great many unused primes at intermediate scales. At long scales he must reuse a positive mass of names over and over. The decisive quantity at zero is [the corrected coverage](#chart-reuse-zero) on $B_P$. A strict inequality $A_1-\tfrac23 A_2<|B_P|$ for one history forces an actual twin. None of the scale estimates proves that strict inequality. Nor do they construct a complete cover of the physical window.
