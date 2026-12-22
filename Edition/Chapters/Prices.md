# How many prime phases can a discrepancy buy?

An empty interval forces a loss of its entire reference count. Its price depends on **where the lost votes went**. They might disappear in a few small columns of the primorial matrix. Or the early columns might leave a large population, forcing costly deviations at many later primes.

We will see that a budget of $w/\log 2$ bits buys, to first order, the most favourable arrangement of the columns through prime cutoff $w$. The conclusion applies to both low and high counts. A second calculation gives numerical lower bounds on what those early columns must leave. For example, with at most two forbidden residues per prime, every sufficiently long window retains at least half the early reference count through $H^{1/4.86}$.

## Twelve ways to lose the last pair

### PRICE.EX001 · Sixty-five starts on the twin wheel

Take $H$ consecutive candidate starts $u,\ldots,u+H-1$. Strike a candidate $n$ if either $n$ or $n+2$ vanishes modulo any prime through 13. The full period has 30,030 starts and 1,485 passing positions. For $H=65$ the reference count is $65\cdot1485/30030$. Only twelve starts give a complete loss. At length 66 none do.

| Quantity | Through 7 | Through 11 | Through 13 |
| --- | --- | --- | --- |
| Period | 210 | 2,310 | 30,030 |
| Smallest count on 65 sites | 2 | 1 | 0 |
| Number attaining it | 1 | 6 | 12 |
| Number of voids | 0 | 0 | 12 |

These numbers can be checked by successive Euclidean divisions. At each cutoff form the indicator $f(n)$ of passage on one turn. Start with $\sum_{j=0}^{H-1}f(j)$, then add $f(u+H)-f(u)$ to advance from $u$ to $u+1$. The unique minimum through 7 starts at 72. Its 143 lifts to the last wheel give zero, one and two survivors with frequencies $8,72,63$. Their mean is $198/143=2(9/11)(11/13)$. Of the twelve empty starts, four went through an early count of **three**. Reading only the single worst early start would miss them.

<!-- prices-lab -->

The unconditional price of emptiness is $\log_2(30030/12)$ bits. Prescribing $72\bmod210$ first costs $\log_2 210$ bits and leaves a conditional price of $\log_2(143/8)$ bits. The sum buys a more specific event. The extra cost is $\log_2(3/2)$ bits.

**The FINOGA question.** A translation permutes the residue labels at each prime. Averaging the normalized count over the last residue recovers its preceding value. Yet knowing an earlier label changes the distribution of the next count. To measure that change, we must specify which observations the demon has already made. We first use the natural order of primes. Then we will let the demon [choose the order and even replace answers](#choices).

## How much can later primes change?

For every prime $q\le z$ take a proper set of $\nu_q\le k$ forbidden residues, with $k$ fixed. The sets may depend on the integer length $H$. Allow absent tests by putting $\nu_q=0$. After the [progression reduction](#TARIFF.LEM001) use one uniform translation $u$ of $H$ consecutive parameters. On each prime this translates the entire local set, independently between primes. Write
$$
 V_y=\prod_{q\le\min(y,z)}(1-\nu_q/q),\qquad
 X_y=\#\{\text{sites passing through }y\},\qquad
 R_y=\frac{X_y}{HV_y},\qquad R=R_z .
$$
Take $u$ uniform modulo the primorial through $\max(w,z)$, with empty menus beyond $z$. Let $\mathcal F_y$ give the residues of $u$ through $y$ for $y\le\max(w,z)$. Then $\mathbb E(R\mid\mathcal F_y)=R_y$. The identity follows by summing the remaining passage probability $V_z/V_y$ over the $X_y$ sites. Every logarithm without a base in this chapter is natural.

### PRICE.LEM001 · A single late class and a whole band

Fix $0<a<b<1$ and $A>0$. Assume $H^a\le w\le H^b$, $z\le H^A$. Put $M=HV_w$, $\ell=\log H$ and $d=(1+b)/2$. For all sufficiently large $H$, uniformly over the early placements,
$$
 X_w\ll M,\qquad V_z\gg V_w\gg\ell^{-k},\qquad
 \max_r\#\{\text{early survivors in }r\bmod q\}\ll M/q
 \quad(w<q\le H^d). \tag{P1}
$$
Constants in this section may depend on $a,b,A,k$. For any subset $E$ of the early survivors of size $m$, let $b_q$ be the fraction of all classes with
$$
 \left|\#\{n\in E:n\equiv r\bmod q\}-m/q\right|>\xi M/q.
$$
For $Q\ge w$ and $\xi>0$,
$$
 \sum_{Q<q\le 2Q} b_q\ll \frac{H+Q^2}{\xi^2 M}. \tag{P2}
$$

**Proof.** The product estimates follow from Mertens' theorem with the fixed cap. Choose $0<e<a$ so small that $eB<1-d$ with $B$ as in [CH25.LEM002](#CH25.LEM002). Test only through $H^e$. The full window and each indicated progression have length at least $H^{eB}$ for large $H$. Their steps are units at the tested primes. The count is at most $3/2$ times the corresponding reference. Since $V_{H^e}\ll V_w$, this proves (P1).

For (P2) use [the separated frequencies in (H4)](#HORIZON.THM002). With $m_{q,r}$ the class counts, discrete Parseval gives
$$
 \sum_{Q<q\le 2Q} q \sum_{r\bmod q}(m_{q,r}-m/q)^2
 \le (4Q^2+2\pi H)m.
$$
Translate the sites into $[1,H]$ before applying the estimate. The left side is at least $\xi^2 M^2\sum b_q$. Use $m\le X_w\ll M$. ∎

### PRICE.THM001 · Concentration after any early prescription

With the same parameters, there is $c>0$ such that at **every** early address, uniformly for $t\ge1/\ell$,
$$
 \boxed{\quad
 \Pr\big(|R-R_w|\ge t\mid\mathcal F_w\big)
       \le \exp(-c\,t\,w\ell).
 \quad} \tag{P3}
$$
The early count may be zero. There is no lower hypothesis on it. The estimate concerns changes in units of the reference count.

**Proof.** By (P1), $R,R_w$ are bounded, so restrict $t$ to a fixed bounded range. If $z\le w$ there is nothing to prove. First process the primes from $w$ through $\min(z,H^d)$ in successive bands
$$
 Q_i<q\le 2Q_i,\qquad Q_i=2^i w,
$$
cutting off the last band as necessary. Within each band expose its primes in an independent uniformly random order. The final count is independent of this choice of order.

**Good steps.** Given the history, the current set $E$ has size $m$. Let $Y$ be the number of these sites struck by the next prime $q$. The count normalized by the product so far changes by
$$
 \frac{m\nu_q/q-Y}{H V_{\mathrm{prev}}(1-\nu_q/q)},
$$
where $V_{\mathrm{prev}}$ includes only the tests processed before this prime. Its denominator is at least $HV_z\gg M$. Call a step bad if a selected residue belongs to one of the exceptional classes in (P2), with $\xi=c_0 t$. Otherwise the absolute change is at most $C k\xi/q$. As $\sum_{w<q\le z}1/q\ll1$, a sufficiently small fixed $c_0$ keeps the combined good changes below $t/4$.

**Bad steps.** Every step in band $i$ costs at most $C'/Q_i$ in absolute value by (P1). Fix $\lambda=(1-d)/2>0$. If the total of the absolute bad changes reaches $t/4$, some band must contain at least
$$
 j_i=\left\lceil c_1 t Q_i 2^{-\lambda i}\right\rceil
$$
bad steps, by summing the geometric series with $c_1$ sufficiently small. In one such band write $Q=Q_i$. With $r$ unused primes remaining in that band, the conditional probability of a bad step is at most
$$
 \frac{C''(H+Q^2)}{r\,\xi^2 M}.
$$
Indeed the next prime is uniform among the $r$ choices. At that prime the probability of selecting any bad residue is at most $k b_q$ by the union bound. Apply (P2) **to the current set**, including only the remaining primes in its nonnegative sum.

Multiply the conditional bounds at any prescribed step positions. Sum over $j_i$ positions. The sum of products of the distinct factors $1/r$ is at most $(\sum_r 1/r)^{j_i}/j_i!$, since each choice occurs in all $j_i!$ orders in the expanded power. Thus the probability is at most $(eD/j_i)^{j_i}$, where
$$
 D\ll\frac{(H+Q^2)\ell}{\xi^2 M},\qquad
 \frac{D}{j_i}\ll\ell^{k+4}\left(\frac1Q+\frac QH\right)(Q/w)^\lambda .
$$
The first term in parentheses after multiplication is at most $1/w$, and the second is at most $H^{d-1+\lambda}$. Hence $eD/j_i\le H^{-c_2}$ eventually for some $c_2>0$. Summing over bands costs at most $\exp(-c_3 t w\ell)$, since $j_i\gg t w 2^{(1-\lambda)i}$.

**The final primes.** Above $H^d$ expose in increasing order. The normalized changes $Z$ have conditional mean zero. Each loss satisfies $0\le Y\le k(H^{1-d}+1)$, with conditional mean $\nu_q m/q$. Therefore
$$
 |Z|\le C_4 H^{-d}\ell^k=:L,\qquad
 \sum_q\mathbb E(Z^2\mid\text{past})\le C_5 L .
$$
For the second bound use $Y^2\le k(H^{1-d}+1)Y$, divide by the squared denominator and sum $1/q$. Constants are uniform over histories. For $0\le u\le1/L$ use $e^x\le1+x+x^2$ on $[-1,1]$ to bound each conditional exponential moment for either sign by $\exp(u^2\mathbb E(Z^2\mid\text{past}))$. Iterating after subtracting these predictable exponents gives a bound $\exp(C_5u^2 L)$ on the moment of the signed sum. Take $u=c_6t/L$ with $c_6$ sufficiently small. The chance of an absolute change at least $t/2$ is at most $2\exp(-c_7t^2/L)$. Here $t/L\gg H^d/\ell^{k+1}\gg w\ell$. Combining the three estimates proves (P3). ∎

### PRICE.THM002 · The extreme counts at a prescribed information budget

Let $m_w$ and $M_w$ be the minimum and maximum of $R_w$ over the early phases. For the uniform translation law $U$ define
$$
 l(w)=\min\{r:U(R\le r)\ge e^{-w}\},\qquad
 h(w)=\max\{r:U(R\ge r)\ge e^{-w}\}.
$$
These are the furthest attainable lower and upper thresholds at a price of at most $w/\log 2$ bits. Let $D$ denote relative entropy in natural units. Uniformly under the hypotheses of (P1),
$$
 \boxed{\begin{aligned}
 l(w)&=m_w+O(1/\ell),&
 \inf_{D(Q\Vert U)\le w}\mathbb E_Q R&=m_w+O(1/\ell),\\
 h(w)&=M_w+O(1/\ell),&
 \sup_{D(Q\Vert U)\le w}\mathbb E_Q R&=M_w+O(1/\ell).
 \end{aligned}} \tag{P4}
$$
Thus the same early extrema control two different experiments. One seeks a sufficiently large event. The other may redistribute probability across all starts.

**Proof.** Write $Z=|R-R_w|$. By (P3) and integrating the tail above $1/\ell$, for $\tau=cw\ell/2$,
$$
 \mathbb E_U e^{\tau Z}
 \le e^{\tau/\ell}+\int_{1/\ell}^\infty \tau e^{-\tau t}\,dt
 \le 2e^{\tau/\ell}.
$$
Nonnegativity of the divergence from the law with density $e^{\tau Z}/\mathbb E_U e^{\tau Z}$ gives
$\tau\mathbb E_Q Z\le D(Q\Vert U)+\log\mathbb E_U e^{\tau Z}$. Consequently every allowed mean lies in $[m_w-O(1/\ell),M_w+O(1/\ell)]$. Conditioning on any event of probability at least $e^{-w}$ is allowed by [the event price identity](#CH25.LEM001). This gives the outer bounds for both thresholds as well.

Fix an address attaining $m_w$ and prescribe its phases only through $w/2$. This costs at most $\sum_{q\le w/2}\log q\sim w/2$ by the prime number theorem. The deterministic change between $R_{w/2}$ and $R_w$ is $O(\sum_{w/2<q\le w}1/q)=O(1/\ell)$ by the class bound (P1) applied with initial cutoff $w/2$. We may decrease $a$ slightly for this application. Thus the conditional mean is within $O(1/\ell)$ of $m_w$. By (P3) at $w/2$, a conditional fraction tending to one has $R\le m_w+O(1/\ell)$. Its unconditioned mass exceeds $e^{-w}$. Repeat at the maximum. ∎

**Locating the change of scale.** Suppose some lower count threshold $\eta$ lies a fixed distance below $m_{H^\alpha}$ and a fixed distance above $m_{H^\beta}$, where $0<\alpha<\beta<1$. Then
$$
 c H^\alpha\log H\le -\log U(R\le\eta)\le H^\beta .
$$
Use (P3) on the first side and (P4) on the second. If such a separation holds for every $\alpha,\beta$ bracketing the same exponent in $(0,1)$, the logarithm of the price divided by $\log H$ converges to that exponent. For a literal void the second hypothesis cannot hold. A zero early minimum, when available, supplies an upper bound by fixing that prefix.

## A positive count after two forbidden classes per prime

### PAIR.THM001 · What must the early columns leave?

Take $H$ consecutive sites, arbitrary proper menus at the primes through $w$, and at most $k$ forbidden classes per prime. All the following bounds hold at **every** phase for all sufficiently large $H$. For example, with $k=2$ and $w\le H^{1/4.27}$,
$$
 .003<R_w<1.680 . \tag{P5}
$$
With $w\le H^{1/5}$ the interval narrows to $.578<R_w<1.393$. There are also three useful choices near the point where our positive guarantee becomes very small.
$$
 \begin{array}{c|c|c}
 \text{range of }w&\text{lower bound on }R_w&\text{upper bound on }R_w\\ \hline
 w\le H^{15/64} & .000018 &1.681\\
 w\le H^{400/1707}& .001001&1.681\\
 w\le H^{2000/8539}& .003356&1.680
 \end{array}
$$
All bounds are strict. The **cutoff** can reach the displayed power. For a void the first line suffices. For [a count as small as one thousandth](#CODE.COR001) the second line gives the required margin. These statements concern every placement, with no sampling of the origin.

| Cap $k$ | $R_w>.003$ | $R_w>1/4$ | $R_w>1/2$ | $R_w>9/10$ |
| --- | --- | --- | --- | --- |
| 2 | 4.27 | 4.52 | 4.86 | 6.11 |
| 3 | 6.65 | 6.96 | 7.40 | 9.00 |
| 4 | 9.09 | 9.45 | 9.93 | 11.75 |
| 5 | 11.55 | 11.95 | 12.50 | 14.50 |
| 6 | 14.03 | 14.46 | 15.10 | 17.30 |

**Read each entry $s$ as $w\le H^{1/s}$.** Menus need not be fixed as $H$ changes. In particular two residues can coincide at a changing set of primes. An absent prime simply has an empty menu. The proof uses two estimates. A square bounds excess counts. Each strike on an interval of the original length is itself a shorter interval problem, which turns excesses into deficits and conversely.

### PAIR.LEM001 · A square priced by a sum of independent divisors

Let $Y$ have the [limiting logarithmic divisor law](#CH22.THM003), and let $F_k$ be the distribution function of a sum of $k$ independent copies. For any fixed cap $k\ge1$, along every sequence with $\log H/\log w\to s>0$,
$$
 \limsup (R_w-1)\le U_0(s):=\frac1{F_k(s/2)}-1 . \tag{P6}
$$

**Proof.** Use the orthogonal variables $Y_d$ of [the weighted square](#CH25.LEM003), which are unrelated to the limiting variable $Y$ except through the auxiliary divisor. Write $p_q=\nu_q/q$. Form a random square-free divisor $D$ by including $q\le w$ independently with probability $p_q$. In that square choose coefficient one on $d\le H^{1/2-\epsilon}$ and zero elsewhere, with $0<\epsilon<1/2$. Write $P$ for the probability that $D$ meets this cutoff. At every passing site the square is $(P/V_w)^2$. Over a full period its mean is $P/V_w$ by orthogonality. Over the interval the total differs from $H$ times this mean by at most
$$
 O_k\big(H^{1-2\epsilon}(\log H)^{O_k(1)}\big).
$$
Indeed, the sum of absolute values over each local factor of $Y_dY_e$ is bounded in terms of $k$. Each joint residue costs at most one unit of rounding. Sum as in the interval error following (13) of CH25.LEM003, with no extra prime. The square majorizes zero everywhere, so $R_w\le 1/P+o(1)$ provided $P$ stays bounded below.

For the smallest possible $P$, raise each inclusion probability to $\min(k,q-1)/q$. Compare these independent indicators with the numbers of successes in $k$ independent trials of probability $1/(q-1)$ at each prime. Match the first indicator as closely as possible to the presence of at least one success. The mismatch probability and the expected number of further successes are $O_k(q^{-2})$ by the binomial expansion. Hence the expected absolute difference of logarithms is $O_k(\sum_q(\log q)/q^2)=O_k(1)$. After division by $\log w$ the difference tends to zero in probability. Equation (19) in Chapter 22 gives the limit $F_k$, continuous and positive at every positive argument. Thus $\liminf P\ge F_k((1/2-\epsilon)s)$. Let $\epsilon$ decrease to zero. ∎

### PAIR.LEM002 · Exchanging the upper and lower errors

Say that $U(s),L(s)$ bound the limiting excess and deficit at exponent $s$ when along every sequence as in (P6) the upper limits of $R_w-1$ and $1-R_w$ are at most $U(s)$ and $L(s)$ respectively. Use nonnegative piecewise continuous bounds with finitely many jumps on each compact interval. Put
$$
 (\mathcal T g)(s)=\frac{k}{s^k}\int_s^\infty v^{k-1}g(v-1)\,dv,\qquad s>1 .
$$
Each bound can be decreased independently according to
$$
 L\ \gets\ \min(L,\mathcal T U),\qquad
 U\ \gets\ \min(U,\mathcal T L). \tag{P7}
$$
An infinite integral gives no improvement. One can start with (P6) and $L=1$.

**Proof.** Start at $y=H^{1/B}$ for fixed $B>s$ and partition further losses by first strike. Each forbidden class at $y<q\le w$ leads to a progression of $H/q+O(1)$ parameters, testing primes strictly below $q$. Each earlier size is unchanged. Set $v_q=\log H/\log q$. At any limiting $v_q\to v$ the child exponent tends to $v-1>0$. The reference amounts telescope exactly by the product law, using length $H/q$ before rounding. Subtract the references and divide by $HV_w$. The parent deviation equals the starting deviation multiplied by $V_y/V_w$ **minus** the child deviations, each weighted by
$$
 \frac{V_{q^-}}{qV_w},\qquad V_{q^-}=\prod_{r<q}(1-\nu_r/r).
$$
The sum of rounding errors here is $o(1)$ because $w=H^{1/s+o(1)}$, $s>1$, and $1/V_w\ll(\log H)^k$. This also follows by charging at most one unnormalized site per class.

By comparison with the full cap product and Mertens' estimate,
$V_{q^-}/V_w\le(1+o(1))(v_q/s)^k$ uniformly on the fixed range. There are at most $k$ children per prime. The measure assigning mass $1/q$ to $v_q$ converges on this range to $dv/v$, again by Mertens. Thus a bound $g$ on the opposite sign contributes at most $k s^{-k}\int_s^B v^{k-1}g(v-1)\,dv$ in the limit. To justify the upper sum, first use a fixed finite partition. A violation of the supremum bound on a closed subinterval would have a converging subsequence of child exponents in it. The uniform boundedness on compact subintervals follows in the same way from (P6) and positivity. Refine the partition. Individual endpoints have limiting mass zero.

The initial deviation multiplied by $V_y/V_w$ tends to zero in the successive limits $H\to\infty$ and $B\to\infty$. Otherwise choose $B_j\to\infty$ and then arbitrarily large $H_j$ witnessing a nonvanishing error. Require $y_j\to\infty$ and the whole primorial through $y_j$ to exceed $H_j$, retaining unused primes with empty menus. The multiplier is $O_s(B_j^k)$ whereas [CH22.THM004](#CH22.THM004) at exponent $B_j$ makes the relative error smaller than any inverse power of $B_j$. This contradiction proves (P7). ∎

### PAIR.PROP001 · A rational certificate for the table

The [integer calculation](#pair-certificate) verifies (P5) and the table. They specify the rounding directions because a lower estimate close to zero can change sign under an uncontrolled integration error.

**Distribution.** Write $F=F_k$, extended by zero on the negative axis. By convolution of the initial densities and the size identity (20) of Chapter 22,
$$
 F(t)=e^{-k\gamma}t^k/k!\quad(0\le t\le1),\qquad
 tF'(t)=k(F(t)-F(t-1))\quad(t>0). \tag{P8}
$$
For the second formula, weight by the sum of the $k$ independent variables. Weighting each summand in turn convolves the same sum law with the uniform law on $[0,1]$. The resulting density is $k(F(t)-F(t-1))$.

Compute the smaller solution obtained by replacing $e^{-\gamma}$ in the first formula by $c=56145/100000$. It is a constant multiple of $F$. Indeed $\gamma<.57722$ follows from $H_{512}-9\log 2-1/(2\cdot513)$ as an upper bound, with $H_n$ the harmonic sum. For the subtracted term use $\log(1+1/n)\ge 2/(2n+1)$ and telescope the differences $\log(1+1/n)-1/(n+1)\ge1/(2(n+1)(n+2))$. For $\log2$ take the lower sum $\sum_{j=1,3,\ldots,15}2/(j3^j)$. The Taylor sum of degree nine for $\exp(-.57722)$ exceeds $c$.

On $t=(m+x)/2$, $0\le x\le1$, use polynomials $A_m(x)$ of degree at most 110. On $m=0,1$ use $c^k(m+x)^k/(2^k k!)$ exactly. Thereafter take $a_0=A_{m-1}(1)$ and, writing $b_j$ for the coefficients of $A_{m-2}$, round down
$$
 a_{j+1}=\frac{(k-j)a_j-k b_j}{m(j+1)},\qquad 0\le j<110
$$
to the lattice of mesh $10^{-60}$ divided by the reduced denominator of $c^k/(2^k k!)$. Calculate the sum $D_m$ of the absolute coefficients of $(m+x)A_m'-k A_m+k A_{m-2}$. Start with $e_0=e_1=0$. Round **up** on that lattice
$$
 e_m=\left(\frac{m+1}{m}\right)^k
       \left(e_{m-1}+\frac{k e_{m-2}+D_m}{m}\right).
$$
The error is at most $e_m$ by integrating the derivative of the error divided by $(m+x)^k$. The forcing term before division by $(m+x)^{k+1}$ has size at most $k e_{m-2}+D_m$. This includes the highest-degree residual. Evaluate $A_m-e_m$ by nested multiplication rounded down at $x=i/N$ for $0\le i<N$, through $m=2(k+3)-1$. Round the answers down to multiples of $10^{-32}$ and take successive maxima with zero and all preceding answers. Beyond the grid keep the last lower bound. These are lower bounds on $F(s/2)$ at $s=m+i/N$.

**Tail.** For $s\ge5k+1$, $U_0(s)\le 2^{5k+1-s}$. In fact $\mathbb E 4^{\sum Y_i}\le e^{3k}$ by $4^v-1\le3v$ on $[0,1]$ in the exponential moment formula from (19). To justify the positive argument directly, use the independent divisor model in Chapter 22. Its one-copy logarithmic moment is $\sum_q\log(1+b_q(4^{x_q}-1))\le3\sum_q b_qx_q=3+o(1)$ in the notation there. Pass to the limiting law first with bounded truncations of the exponential and then by monotone convergence. Markov's inequality and $e^3<32$ give the assertion.

Put $B=16k+14$. For $s\ge B$ the transform of $g(s)=2^{5k+1-s}$ is at most $g(s)$, since
$$
 \frac{\mathcal T g(s)}{g(s)}
 \le\frac{2k}{s(\log2-(k-1)/s)}<1
$$
by $(1+t/s)^{k-1}\le e^{(k-1)t/s}$. Thus the integral from $B$ onwards in either update, including $k$ but before dividing by $s^k$, can be charged $B^k g(B)$. For clarity, $U\le g$ already on $[B-1,\infty)$. The first lower-error update gives $L\le g$ there too, using the same displayed inequality at $B-1$. Later minima preserve both estimates.

**Finite updates.** Take $s_i=i/N$, $n=BN$. On the upper grid from $s=3$ use (P6) with the computed lower denominator, also taking the smaller bound $2^{5k+1-\lfloor s\rfloor}$ when $s\ge5k+1$. Start $L=1$. From $s=4$ update the lower-error bounds, then from $s=5$ the upper-error bounds. For each update take the minimum with
$$
 \frac{n^k g(B)+\sum_{j=i}^{n-1}((j+1)^k-j^k)\,g_{j-N}}{i^k}, \tag{P9}
$$
where $g_{j-N}$ denotes the opposite error bound at that index. Round the tail numerator $n^k g(B)$ and all error bounds up to multiples of $10^{-32}$. Use the left grid value on each cell. The integral divided by $s^k$ is nonincreasing for nonnegative integrands, justifying the left endpoint even at the last update.

For caps $2,3,4,5,6$ use respectively $N=6000,200,200,200,200$ and $28,40,56,66,80$ pairs of updates. Finish with one lower-error update. For $k=2$ the following strict bounds on the limiting allowances result.

| $s$ | 4.27 | 4.30 | 4.50 | 4.52 | 4.86 | 5 | 6 | 6.11 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1-L$ exceeds | .003 | .037 | .239 | .257 | .502 | .578 | .884 | .901 | .979 | .997 |
| $1+U$ below | 1.680 | 1.664 | 1.571 | 1.562 | 1.436 | 1.393 | 1.114 | 1.096 | 1.021 | 1.003 |

On the same grid the following additional inequalities use **millionths**. For example $s=64/15$ gives the integer index $25600$. With $S=10^{32}$ the integer inequalities tested there are $10^6(S-L_i)>18S$ and $10^6(S+U_i)<1681000S$, where $L_i,U_i$ now denote the stored integers.
$$
 \begin{array}{c|r|r|r}
 s&i&10^6(1-L)\text{ exceeds}&10^6(1+U)\text{ below}\\ \hline
 64/15&25600&18&1681000\\
 4.267&25602&411&1681000\\
 4.2675&25605&1001&1681000\\
 4.268&25608&1590&1681000\\
 4.2695&25617&3356&1680000\\
 4.27&25620&3944&1680000
 \end{array}
$$

The same recurrence gives the four strict lower bounds in the first table for each of the other caps. The bounds apply at all larger exponents by monotonicity of the integral updates and the starting bounds. Alternatively pad the list up to the indicated cutoff with empty menus. The strict margins in the finite calculation turn the limiting bounds into the claimed eventual inequalities. This completes the proof of (P5). ∎

## Discrepancy blowout charts for the late primes

### PAIR.COR001 · The two costs of losing the early count

Choose any certified exponent $s$ with positive lower bound $r$ in [the early estimates](#PAIR.THM001) or [their certificate](#PAIR.PROP001) and put $\delta=1/s$. For a fixed $0\le\eta<r$, any placement through $w=H^\delta$ forces a subsequent deficit of at least $(r-\eta)HV_w$ in the early units if the final count is to fall to $\eta HV_z$ or below. Under uniform translation with $z\le H^A$, (P3) gives
$$
 -\log_2\Pr(R\le\eta\mid\mathcal F_w)\gg H^\delta\log H . \tag{P10}
$$
This prices the event even after **any** prescription through $w$. At $k=2$ the stronger strict bounds in the second table permit $\eta=1/4,1/2,9/10$ at $s=4.52,4.86,6.11$, respectively. The same proof in the other direction prices excesses, for instance $R\ge1.40$ at $s=5$.

There is also a deterministic price. The event requires more than $H^{\delta+\epsilon}$ distinct striking primes above $w$ for some $\epsilon>0$ depending on the fixed parameters. This assertion has no upper restriction on $z$.

**Proof.** For $z>H$ apply the early class bound in (P1) with cutoff $H$. This leaves the early survivors and $M$ unchanged. We only need $V_z\le V_w$ for the original cutoff. By (P1) each class at $w<q\le H^{\delta+2\epsilon}$ strikes at most $C M/q$ early survivors. Fix the constants first with any fixed $b\in(\delta,1)$, then take $\epsilon$ small enough that $\delta+2\epsilon<d$. The total charged by all these primes is at most
$$
 C k M\big(\log(1+2\epsilon/\delta)+o(1)\big)<(r-\eta)M/2
$$
for sufficiently small $\epsilon$, by Mertens. Above that range even $H^{\delta+\epsilon}$ primes can delete at most $kH^{\delta+\epsilon}(H^{1-\delta-2\epsilon}+1)=o(M)$ by a direct Euclidian count. But $X_w-X_z\ge(r-\eta)M$ since $V_z\le V_w$. ∎

**The same margin buys additional information.** The proof actually leaves more than $(r+\eta)M/2$ sites through $w'=H^{\delta+2\epsilon}$. This is at least the same fraction of $HV_{w'}$. Thus for polynomial $z$ one can also use (P3) at $w'$ to obtain a price $\gg H^{\delta+2\epsilon}\log H$ even after prescribing those extra phases. This gain depends on the fixed gap $r-\eta$. The [two-class calculation](#SCAN.THM003) gives explicit choices for a void and for a small positive count. It also bounds the [longest spacing](#chart-pair-spacing) on the whole wheel.

### PAIR.COR002 · Prime pairs, consecutive gaps and tuples

In the chart below $H$ counts eligible starting sites before the tests. The logarithm in the fourth column comes from the information price in (P3). The last column is in **bits**. A void also has the exact count deficit in the fifth column. The density symbols are those of [the certified pair windows](#TARIFF.PROP001).

| Problem | Window | Density | Log term | Missing count | Price of a void at least of order |
| --- | --- | --- | --- | --- | --- |
| [Twin primes](#chart-twins) | $z<n\le z^2-2$ | $d_2$ | $\log z$ | $H d_2$ | $z^{15/32+2^{-20}}\log z$ |
| [Sophie Germain](#chart-sophie) | $z<n\le(z^2-1)/2$ | $d_2$ | $\log z$ | $H d_2$ | $z^{15/32+2^{-20}}\log z$ |
| [Fixed difference](#chart-gap) | $z<n\le z^2-h$ | $d_h$ | $\log z$ | $H d_h$ | $z^{15/32+2^{-20}}\log z$ |
| [Consecutive gap](#chart-polignac) | Same interval | $D_h$ | $\log z$ | $H D_h$ | $z^{15/32+2^{-20}}\log z$ |
| [Goldbach core](#chart-goldbach) | $0\le j<b-\lceil\sqrt{2b}\rceil$ | $d_G$ | $\log b$ | $H d_G$ | $b^{\delta_*}\log b$ |
| [Fixed admissible tuple](#chart-tuples) | $z<n\le z^2-h_{\max}$ | $V$ for $k$ shifts | $\log z$ | $HV$ | $z^{2/s_k}\log z$ |

Here $h$ is fixed, positive and even, and $s_k$ is the first numerical entry of row $k$ for $3\le k\le6$. For $k=2$ use $s_2=1/\delta_*$, where $\delta_*=15/64+2^{-21}$. For larger fixed $k$ use [the cap estimate (15a)](#CH25.THM002) followed by (P3) with any fixed $\delta<1/(2k+\sqrt{k/2}+1)$, $\delta>0$, giving $z^{2\delta}\log z$ bits. The initial estimate needed for that argument is (13a).

**Proof.** The prime-coordinate menus are proper and $H\asymp z^2$ or $H\asymp b$ as appropriate. For product voids with cap two use [the extra band](#SCAN.THM003). The exponent on $z$ is twice $\delta_*$ because $H\asymp z^2$ in the first four rows. For larger caps apply (P10) directly. The Goldbach row allows the two residues to merge at a changing set of primes. An integer failure would also need every edge representation to fail. The price here is for a translated core.

For the consecutive test take the [reserved progression](#CH25.LEM006) which kills every interior and allows both endpoints at its fixed primes. Once those phases are given, the progression in starting indices has length $\asymp_h H$. All other primes still act by independent uniform translations of at most two residue classes on the progression parameter. A void on the original interval entails a void there. Apply the same cap-two void estimate on those parameters and average the conditional bounds. The same implication gives the deterministic late-prime cost on that progression.

For a **fractional** threshold $\eta<r$ in a consecutive-gap count, take a fixed $B$ such that $D_h(B)/d_h(B)>\eta/r$ as in [(46)](#CH25.THM004). Retain every class through $B$ with interior already excluded and both endpoints eligible. The sum of their late reference counts divided by $HD_h(z)$ tends to $D_h(B)/d_h(B)$ by (47). Thus some retained class must fall below a fixed fraction $\eta'<r$ of its own reference. Use (P10) on each progression, then take a union bound over the fixed number of classes. Shared phases cause no difficulty. ∎

**Which bills add?** For product windows with lengths $H_i$ and cutoffs $z_i$, the lower bounds (P10) add on a common uniform address if $z_{i-1}\le H_i^\delta$ and the cutoffs increase. All preceding outcomes are determined by the prescribed columns at step $i$. For a fixed consecutive gap replace $H_i$ here by the shortest retained progression length. At nearby cutoffs the same missing votes may be seen twice.

The same addition holds for cap-two voids with $\delta=\delta_*$. The [shared information estimate](#SCAN.THM002) accounts for overlapping portions of the prime list.

These are costs of exceptional translations. The charts do not rule out the integer phase zero. Even the twin price $z^{15/32+2^{-20}}\log z$ is of smaller order than the cost $\log_2(z\#)\sim z/\log 2$ of prescribing an entire address.
