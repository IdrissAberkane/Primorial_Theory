# The optimized Forest moment and the cost of distinct lengths

This review concerns [the unit experiment](../Chapters/Forest.md#MF.THM006), [the anonymous questions](../Chapters/Forest.md#MF.THM015) and [the optimization](../Chapters/Forest.md#forest-optimum). I checked the arguments locally, using the chapter's stated prime estimates. The sharper count below leaves the general [additive question](../Chapters/Forest.md#MF.OBS003) open.

## The entropy coefficient in the book

[MF.LEM011](../Chapters/Forest.md#MF.LEM011) includes a parameter $v$ of either sign. The calculation below verifies the half factor and the special case $\log t=o(yz)$ separately. The [full estimate](../Chapters/Forest.md#MF.THM024) lets $\lambda=a/z$ and $v=-A/z$ use two independent constants. Fix $A$ large first to control the exceptional large bases, and $a>0$ arbitrarily. The factor involving $F_v$ costs $O_{a,A,C_0}(y/z)$ including its coefficient. Splitting the Euler product for $F_u$ at $y/z^3$ costs $o(y)$ below the split, then at most $(C_0+o(1))y$ copies of $\log(1+e^{-a}+o(1))$. The term $(1-p)\log t/p$ is $O(z)$ when $\log t=O(yz)$. The remaining cost divided by $y$ is at most $a\alpha+C_0\log(1+e^{-a})+o(1)$.

For $0<\alpha<C_0/2$ the derivative vanishes at $\log(C_0/\alpha-1)$ and the objective is strictly convex. The endpoint $\alpha=0$ requires the limit at infinity. For $\alpha\ge C_0/2$ take the limit at zero. These limits occur after the large-support limit with fixed constants. The binary entropy uses nats. The [arithmetic check](../Checks/forest_lengths.py) verifies the finite Hölder comparison, the sign of the large donor cutoff and numerical examples of all three regimes. In the proof, the bound is on outgoing weight from each large ordinary base, including payments to other large bases. A cut alone would leave internal circulation uncontrolled.

## What the exchange recovers

* **MF.THM015.** Repeated choices are independent given the hidden board. Their conditional success probability depends on that board only through $\Theta$. All fixed finite answer laws therefore agree conditional on $\Theta$. Invariance of this sequence requires no symmetry of the original columns. At finite size each *exact* failed subset occurs once in (34). The upper bound uses avoidance of its union, then the product expansion. Strictly positive sampling weights are needed for (33) to recover every bit being one. Knowing only this endpoint mass does not identify a particular physical tuple.
* **MF.COR006.** Raising any rate by coupling increases every positive moment. The capped rates and the extra $\log s$ per question type make the singleton remainder at most one. For the shorter asymptotic horizon the large-$\Omega$ branch uses $s\log s=o(K)$. On the other branch the estimates behind (13w) give $\sum_{q\ge s} A_q=o(s)$. Below $\sqrt s$ the exceptional column at three still costs $O(\log s)$ since $M\le1+s(\log s)^2$. In the dyadic groups above $\sqrt s$ the reciprocal prime density gives the required $o(s)$ total positive logarithm. Hence the coefficient $-1$ in the extra exponent is justified.
* **MF.THM016.** The product law for the Laplace transform holds by bounded convergence and independence. Summation of the $O(1)$ error costs only $O(\log h)$ after truncating at $\lceil\log_3 h\rceil$, with tail at most one. For $L=\lfloor\log_6 h\rfloor$, both $2^L$ and $h3^{-L}$ have order $h^{\log 2/\log 6}$. The one-sided Laplace comparison uses sublinear log cost before discarding the large-deviation term. This is a limit in the number of questions for one fixed board law.
* **MF.THM018.** The derivative condition holds towards every vertex of the closed simplex. Averaging proves equality on the positive coordinates, including when another weight vanishes. The density proportional to $\Theta_*^{h-1}$ saturates Hölder, with $h/r=h-1$ giving exactly the Rényi term. The minimizing law in (37) need not have independent bits. The two-bit example has moment $7/32$, denominator $5/16$ and tilted marginals $7/10$.
* **MF.COR008.** In (47) the exponential moment is a product over the *original* independent bits. The exponent is increasing in $J$ before the minus sign, so a lower bound for $J$ suffices. At the endpoint the cubic term is positive in the log lower bound. For the equal-rate example the rounding error $O(K/s^2)$ is negligible compared with $K(sy/K)^{3/2}$. These abstract bits give no physical counterexample. In (48) the capped sum is $D$ and the residual is bounded by $s\exp(-(T_0-D)/s)\le s^2/K$. The positive-part operation explains why (48) does not itself produce a gain for $J>K$.

## Checking the arithmetic input

[MF.THM017 and MF.COR007](../Chapters/Forest.md#MF.THM017) use the [exceptional-donor audit](ForestInputs.md). The bound on the number of short complementary divisors depends on the number of distinct prime factors of a length. It does not impose a polynomial maximum. In (13ae), $m T$ accounts for large bases once across all exceptional receivers. Dividing by $m-1$ and retaining $-T/2$ later is essential. For the relative version the term $r\log P$ after clipping is $O(r\log J)=o(s)$ when $\log m>xy$, and $o(s)$ directly otherwise. The proof uses the ratio hypothesis in both the lifting bound and the count of small complementary divisors.

In [MF.LEM008](../Chapters/Forest.md#MF.LEM008), the power of $\ell$ taken from each length is a single copy. Condition $\ell\nmid kN$ excludes an identity payment in its repunit of length $\ell$. Thus its factors all lie in the complement of $I_\ell$ or the external allowance. The different cuts constrain a weighted sum. They cannot be treated as independent exclusions. In (39) one must remove the small primes before using the reciprocal budget $\log k+o(1)$. The threshold $Z^{1/k}$ spends this budget in the region of greatest weight, since the residual log weight there is positive. Extending the cut to every $\ell$ in the first case of (42) uses $M=o(s)$ and comparable exponents. Each offending recipient sends at least one unit to $\ell$, so the number is $o(s)$ uniformly. The positive-part bound on $\sum (L_q-V)_+$ then controls the total capacity of those recipients.

For [MF.THM019](../Chapters/Forest.md#MF.THM019) the exception count, divisor estimate and the cutoff $P_0=s^{2C+6}$ hold uniformly after increasing $C$ in the case of at most one exception. In the latter case $M\le1+sB$ converts the small-prime estimate $b\ll s^2\log(sM)$ to $M\le s^4$ eventually. At the remaining columns the shortening argument applies to all ordinary rows since no ordinary length is divisible by the receiving prime. Each exponent of $\ell$ in the missing order is paid once for each of its prime powers. For the exceptional share the $T$ term must be retained until division by a constant times $\log s$.

## Independent derivation of the improved group count

Use (40), assume $\mathcal L\ge-sy$, and take the set $Q$ after removing exceptional receivers and exceptional local contributions as in the chapter. Each of the $t$ ordinary lengths occurs $n_m$ times. Set $\theta_m=n_m/s$. For a retained prime $q$ write

$$
 g_m=\gcd(m,q-1),\qquad h_m=(q-1)/g_m,\qquad
 d_m=m/g_m,\qquad D=\min_m d_m,\qquad
 A_q^\circ=s\sum_m\theta_m/h_m.
$$

Here $D$ varies with $q$. By (13d), $A_q\le A_q^\circ+s^{-\delta/2}$. Including the diagonal in this upper bound only enlarges it. Choose $m_0=m_0(q)$ attaining the minimum, resolving ties deterministically. We have $\sum_m\theta_m m\le B+1\ll_C b+1$. Put

$$
 p=1-1/y,\qquad H=\sum_m\tau(m),\qquad
 Y_q=\min(\log D,p^{-1}\log H).
$$

For large $s$ we have $0<p<1$ and $\log H=o(x)$. The factor $1/p$ keeps the cutoff harmless after taking a fractional moment.

For any $g\mid m$ and $h=(q-1)/g$ at primes with $g_m=g$, the $j$th multiplier obeys $h\gg_C j\log(2j)/y$ by Brun–Titchmarsh and $g/\varphi(g)\ll_C y$. Thus

$$
 \sum_{q\in Q:g_m=g} h_m^{-p}
 \ll_C y^{O(1)} s^{1-p}/x^p.
$$

Up to $\sqrt{s}$ use $h\ge j$ and sum a power. Above $\sqrt{s}$ use $\log(2j)\gg x$. The first contribution is smaller since $s^{(1-p)/2}$ exceeds any fixed power of $x$. Also

$$
 \sum_{d\mid m}d^{-p}\ll_C y^{O(1)}.
$$

In the Euler product for this last bound, primes $\ell\le x$ contribute $O(\log y)$ to the logarithm since $\ell^{1/y}\le e$. Above $x$ use $O_C(x)$ factors with $\ell^{-p}\le e/x$. Both estimates are uniform for $m\le s^C$.

Fix $0<\lambda\le1/2$, let $u=\lambda/(1-\lambda)$, $v=1/u$, and put $F_u=\max_m\sum_{d\mid m}d^{-up}$. Using Hölder on the weights $\theta_m m$ and powers of $d_m^{-1}$ gives

$$
 \frac{A_q^\circ}{sD}
 \le\left(\sum_m\frac{\theta_m}{h_m d_m^u}\right)^{1-\lambda}
 \left(\frac{\sum_m\theta_m m}{(q-1)D^{1/\lambda}}\right)^\lambda
 \ll_C
 \left(\sum_m\frac{\theta_m}{h_m d_m^u}\right)^{1-\lambda}
 \left(\frac{1}{h_{m_0}D^v}\right)^\lambda.
$$

Indeed $m_0\ge b+1$ and $1+v=1/\lambda$. For the $p$th moment of the first parenthesis, subadditivity, the multiplier bound and $\sum_m\theta_m^p\le t^{1-p}$ give at most

$$
 y^{O(1)}\frac{s^{1-p}}{x^p} t^{1-p} F_u .
$$

For the second parenthesis the corresponding bound is $y^{O(1)}s^{1-p}t/x^p$ since $v\ge1$. Apply Hölder to their product when summing over $q$. For the part due to clipping, use
$e^{-Y_q}\le1/D+H^{-1/p}$ and
$\sum_q(A_q^\circ)^p\ll_C s y^{O(1)} H/x^p$ by subadditivity over the $H$ groups. The exceptional contribution $s^{1-\delta p/2}$ is negligible. Altogether

$$
 \sum_{q\in Q}(A_q e^{-Y_q})^p
 \ll_C \frac{s y^{O(1)}}{x^p}
 t^{(1-p)(1-\lambda)+\lambda} F_u^{1-\lambda}.
$$

Now $\#Q=s-o(s)$ as in the first count in the chapter. Applying Jensen to the logarithm costs $O(s\log y)+o(sy)$ including the ratio $s/\#Q$. The replacement for the term $s\log t$ of the direct count in (43), up to $o(sy)$, is therefore

$$
 s\left[\left(\lambda+\frac{1-p}{p}\right)\log t+
              \frac{1-\lambda}{p}\log F_u\right].
$$

For $\lambda=1/2$ this gives $(1/2+o(1))s\log t+o(sy)$ throughout (40). The error multiplying $\log t$ need not be $o(y)$ unless that term is controlled separately. In the bounded-$\log t/y$ regime the coefficient can simply be written $1/2$.

For $M\le\exp(Cyz)$, every fixed $\lambda>0$ above gives $\log F_u=o(y)$. Split at $\ell=\sqrt y$. The first primes contribute $O_\lambda(\sqrt y)$ in the logarithm, the others $O_{C,\lambda}(y^{1-u/4})$ since there are $O_C(y)$ prime factors counted with multiplicity above $\sqrt y$ and $p\ge1/2$. When $\log t=O(y)$, first take the large-$s$ limit and then let $\lambda$ decrease to zero. This removes the cost of the different groups on the $sy$ scale.

The remaining argument for (44) works with the displayed clipping since $Y_q\le\log d_m$ for every ordinary $m$ and $\max Y_q=o(x)$. The discarded small multipliers still contribute $o(s)$. The negative $-T/2$ absorbs the exceptional $o(1)T$. In the small-$M$ regime just considered, $\overline D\ll1+\log\log(3M)=o(y)$. Hence the full $(1-o(1))sy$ gain follows if $K/(sbV)$ is bounded on possible failures, for example when $M=O(b)$. With no such control, an $o(y)$ coefficient need not suffice after multiplication by the capacity ratio.

## Small maximum and many different lengths, without a capacity assumption

One can change the charge before the Hölder step. Under (40), assume

$$
 M\le\exp(Cyz),\qquad \log t=o(yz),\qquad z=\log y .
$$

Then $\mathcal L\le-(1-o(1))sy$ without imposing an extra bound on $M/b$ or $K/(sbV)$. The following argument uses only the actual payment allocations from (13k), with the original unit tests.

Fix a sufficiently large constant $A>0$, set $\lambda=A/z$, $u=\lambda/(1-\lambda)$ and take $v=-\lambda$. For large $s$, $0<\lambda<1/2$. For ordinary lengths let $r_m=m/(b+1)\ge1$. Replace the previous charge by

$$
 Y'_q=\min_m \lambda\big[(1-\lambda)\log d_m-\log r_m\big]_+ .
$$

It is uniformly $O_{A,C}(y)$, so no additional clipping is necessary. For $m_0$ attaining the minimum,

$$
 \frac{b+1}{q-1}\exp(-Y'_q/\lambda)
 \le \frac{m_0}{(q-1)d_{m_0}^{1-\lambda}}
 =\frac{1}{h_{m_0}d_{m_0}^{v}} .
$$

Hence the Hölder estimate above holds with $e^{-Y'_q}$ in place of $1/D$. The second parenthesis now costs an extra $F_v$ after taking its $p$th power. This is allowed even though $v<0$, since the terms are positive. We have $\log F_v\le\log\max_m\tau(m)+\lambda\log M=O_{A,C}(y)$ by the divisor bound in [MF.THM010](../Chapters/Forest.md#MF.THM010). Its coefficient in the log estimate is only $\lambda/p$.

For any $w\ge A/(2z)$ one has uniformly

$$
 \log\sum_{d\mid m}d^{-w}
 \le o_A(y)+O_C(y e^{-A/4}) .
$$

Primes up to $\sqrt y$ contribute $O_A(\sqrt y\log(2z))$ by the geometric series. Above that threshold there are at most $2Cy$ prime factors counted with multiplicity, and $\ell^{-w}\le e^{-A/4}$. A factor of exponent $a$ contributes at most $a\ell^{-w}$ in logarithm by the binomial theorem. This applies both to $up$ and to $\lambda$. Since $(\lambda+(1-p)/p)\log t=o_A(y)$, the resulting log estimate is

$$
 \mathcal L\le -sy+\sum_{q\in Q}Y'_q-T/2+
  O_C(e^{-A/4}sy)+o_{A,C}(sy).
$$

To charge $Y'_q$ it suffices to retain $q\ge\sqrt s$. The others cost at most $O_{A,C}(\sqrt s\,y)$. Every retained receiver has incoming weight at least $b x/2$. The total contribution $\sum w_{iq}Y'_q$ from exceptional donors is $O_{A,C}(b(s^{1-\delta}x+T)y+y\log k)$ by the same row sum argument as (44). The ordinary donors with $p_i\le P_0$ have total weight $O_C(s b x)$ and $Y'_q\le\log d_{m_i}$. Summing the prime powers in (13k) gives a charge $O_C(s b x(1+z)+\log k\log M)$ since $D(m)\ll1+\log\log(3M)\ll_C1+z$.

For each remaining ordinary donor $i$ with $p_i>P_0$ and length $m$, positive charges require $d_m^{1-\lambda}>r_m$. For each possible value $d=d_m$, (13k) for one row gives total weight at most $e_i L_i/d+\epsilon_i$, including every column with this precise complement. Summing the disjoint possibilities and using $1/d\le r_m^{-1}d^{-\lambda}$ in this range, the charge of this row is at most

$$
 O_{A,C}(y)\left((b+1)L_i\sum_{d\mid m}d^{-\lambda}
                          +\epsilon_i\tau(m)\right).
$$

Choose $A$ sufficiently large that the divisor sum above is at most $x^{1/2}$ eventually. All such rows together cost $O_{A,C}(yb T x^{1/2})+x^{O_{A,C}(1)}\log k$, since $\sum_i\epsilon_i=\log k$. Upon division by $b x/2$ the combined contributions give $\sum_{q\in Q}Y'_q=o_{A,C}(sy)+o_{A,C}(1)T$. Absorb the last term into $-T/2$. Taking $s\to\infty$ at fixed $A$ and then $A\to\infty$ proves the assertion. This argument bounds outgoing payments from large bases directly. An upper bound for transfers between two groups alone would not have controlled the total weight circulating within a group.

**Further range for the count, for review.** Keep $v=-A/z$ with $A$ sufficiently large but choose the outer $\lambda=a/z$ for any fixed $a>0$, using $Y'_q=\min_m\lambda[(1+v)\log d_m-\log r_m]_+$. The large-donor cutoff still gives $d^{-1}\le r_m^{-1}d^{-A/z}$, independent of $a$. Split the first divisor sum at $y/z^3$ instead. Below this threshold use the crude log divisor bound $O((y/z^3)\log(2+yz))=o(y)$. Above it, the multiplicity is at most $(C+o(1))y$ and each unit contributes at most $\log(1+\exp(-a)+o(1))$, since $up\log(y/z^3)\to a$. For $\log t\le(\alpha+o(1))yz$, the resulting upper bound for $\limsup \mathcal L/(sy)$ is $-1+a\alpha+C\log(1+\exp(-a))$. The infimum over $a>0$ is $-1+C H_2(\min(\alpha/C,1/2))$, where $H_2(u)=-u\log u-(1-u)\log(1-u)$ with zero terms omitted. This gives another way to recover the $\alpha=0$ limit using fixed $a$ before passing to the infimum.

## Local checks

The [finite checks](../Checks/forest_moment.py) passed on 539 cuts, 1,710 prime powers, 1,591 retained payment edges, 60 dual optima and 875 horizon cases. These computations do not check the asymptotic arguments or provide any odd solution.
