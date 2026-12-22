# Robin’s inequality and the layers of a primorial

At $10\,080$ the sum of the divisors is $39/10$ times the number. At $15\,120$ the ratio is larger. Both are records. Yet after allowing for the increase in size, the second is farther from Robin’s upper bound. This distinction between a record and its distance from the bound will matter even for arbitrarily large records.

Throughout this chapter logarithms are natural, $\gamma$ is Euler’s constant, and

$$
R(n)=\frac{\sigma(n)}n=\sum_{d\mid n}\frac1d,\qquad
F(n)=\log R(n)-\log\log\log n\quad(n\ge3).
$$

[Robin’s criterion](https://webdocs.cs.ualberta.ca/~zacharyf/papers/superabundant.pdf) says that the Riemann hypothesis, abbreviated RH, is equivalent to

$$
R(n)<e^\gamma\log\log n,
\qquad\text{or equivalently}\qquad F(n)<\gamma,
\qquad\text{for every integer } n>5040.
$$

[Levent Alpöge and Claude](https://alpo.ge/remark.pdf) proved RH and formalized their proof in Lean. The [independent verification](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) establishes the external input we use here. By Robin’s criterion the strict bound holds at every integer above 5040. We keep both directions of each equivalence to show exactly what a direct argument would have to control.

We shall compute the leading cost of truncating the local divisor sums on the entire sequence of records. A separate fluctuation of the prime product decides which side of the bound the score occupies. The [discrepancy blowout charts](#robin-charts) give the size and direction required of that fluctuation.

**The FINOGA experiment.** Take one uniform address modulo $10080\cdot210$. Read its first nonzero digit at each prime, stopping on each axis at the depth of its first omitted power. Multiplication by a unit preserves these tests. Ask first if the address is coprime to 105, then if it avoids all four omitted powers. Both yes counts and their intersection come from this same volume. At a [calibrated rate](#HARM.EX001) the two reports become exchangeable. Keeping one divisibility bit breaks the symmetry. At the Robin rate the [cost of a fourth exchangeable position](#HARM.THM009) tells us which side of the bound we occupy.

**Reading order.** Sort the exponents and [price each new digit](#ROB.LEM002). Then [hide the prime name](#EXCHG.THM004) and measure the changes when a prime enters. To search the integers, remove the first primorial and [change the gains on what remains](#BLOCK.LEM001). Compare a [record of the ratio](#BLOCK.THM002) with an [optimum of the score](#OPT.THM002). The same divisor weights lead to [harmonic cells](#harmonics). A separate [local prime count](#bands) reads the limiting sign.

## From all integers to records

### ROB.LEM001 · The first failure would be a record {#ROB.LEM001}

A **superabundant number** is an integer $n$ such that $R(n)>R(m)$ for all positive $m<n$. These are the records in this chapter. The [Akbary–Friggstad reduction](https://webdocs.cs.ualberta.ca/~zacharyf/papers/superabundant.pdf) allows us to test Robin’s inequality only at records $n\ge10080$.

**Proof.** The entrance matters because $5040$ is itself a record. The following finite calculation gives the requisite comparisons.

$$
\max_{5041\le n<10080}R(n)=R(7560)=\frac{80}{21}
   <e^\gamma\log\log 5041,\qquad
R(10080)=\frac{39}{10}>\max_{m<10080}R(m).
$$

Here is a short reproducible certificate. Start with $s_1,\ldots,s_{10080}=0$ and, for $1\le d\le10080$, add $d$ to every $s_{jd}$ with $1\le j\le\lfloor10080/d\rfloor$. Each divisor contributes once. Test $21s_n\le80n$ on the first range and $10s_m<39m$ on the second. For the strict comparison one may use $\gamma>0.57720$ and $\log(80/21)-\log\log\log5041<0.57720$. Bounds $H_m-\log(m+1)<\gamma<H_m-\log m$ with $m=100000$ suffice, where $H_m=\sum_{j=1}^m1/j$.

For $n\ge10080$, take the first maximizer of $R$ up to $n$. It is a record $m\ge10080$. If $n$ fails the test, then $R(m)\ge R(n)\ge e^\gamma\log\log n\ge e^\gamma\log\log m$, so $m$ fails as well. A first failure must equal $m$. $\square$

### ROB.LEM002 · The price of a digit {#ROB.LEM002}

Write $a_q=v_q(n)$ for each prime $q$. In the Euclidian layer, $a_q$ counts the zero digits at the low end of the base-$q$ representation of $n$. One tests them by successive divisions with remainder. The primorial matrix sees the first such test. The primorial tensor contains all the digits. Each zero at that end buys a **one** in a different expansion, the local divisor sum

$$
R_q(a)=1+q^{-1}+\cdots+q^{-a}=(1.\underbrace{11\ldots1}_{a})_q.
$$

Indeed $R(n)=\prod_{q\mid n} R_q(a_q)$ by unique factorization. Raising $a_q$ from $j-1$ to $j$ adds $\log q$ to $\log n$ and

$$
g(q,j)=\log\frac{R_q(j)}{R_q(j-1)}
       =\log\left(1+\frac{1}{q+q^2+\cdots+q^j}\right)
$$

to $\log R$. This gain strictly decreases with either argument. At a record the exponents are nonincreasing with $q$. Otherwise, for $q<t$ with $a_q<a_t$, replacing one copy of $t$ by $q$ decreases the number and gains $g(q,a_q+1)-g(t,a_t)>0$. This proves the ordering of [Alaoglu and Erdős](https://users.renyi.hu/~p_erdos/1944-03.pdf), including the absence of gaps in the prime support.

Let $p$ be the largest prime divisor, $p\#=\prod_{q\le p}q$, and $\theta(x)=\sum_{q\le x}\log q$. For any positive exponents on the primes through $p$ define the expense beyond the first layer by

$$
L=\sum_{q\le p}(a_q-1)\log q=\log(n/p\#).
$$

For **nonincreasing exponents** each height is an initial segment of the primes. At height $j$ let $x_j$ be the largest prime $q$ with $a_q\ge j$, or $1$ for an empty layer. Counting every occurrence once then gives

$$
n=\prod_{j\ge1}x_j\#,\qquad
\log n=\theta(p)+L,\qquad
L=\sum_{j\ge2}\theta(x_j).
$$

We set $1\#=1$. At $10080=2^5 3^2\cdot5\cdot7$, the layers are $7\#,3\#,2\#,2\#,2\#$. Thus the first layer alone weighs $210$ and the remaining product is $48$. The ordering condition matters. At $18=2\cdot3^2$ the second layer contains 3 alone. Its product is 3, whereas $3\#=6$.

### ROB.LEM003 · Two exchanges that bound every column {#ROB.LEM003}

For a record with largest prime $p$, let $r$ be the next prime. For every $q\le p$,

$$
q^{a_q+1}>1+p/2,\qquad q^{a_q}<r(r+1).
$$

**Proof.** For $q<p$, the smaller integer $nq/p$ gives $g(q,a_q+1)<g(p,a_p)\le\log(1+1/p)$. Hence $q+\cdots+q^{a_q+1}>p$. Sum the geometric progression to obtain the first bound. For $q=p$ it follows from $a_p\ge1$.

Let $b$ be the least positive integer with $q^b>r$. If $a_q<b$ the second bound already holds. Otherwise compare $nr/q^b$ with $n$. The record property yields

$$
(1+1/r)(1-q^{-(a_q-b+1)})<1-q^{-(a_q+1)},
$$

so $q^{a_q+1}+r<(r+1)q^b$ and $q^{a_q}<(r+1)q^{b-1}\le r(r+1)$. $\square$

Thus each prime contributes $O(\log p)$ to the logarithm, since $r<2p$ by Bertrand’s postulate. Only finitely many records can share any fixed support. There are infinitely many records because even $R(p\#)=\prod_{q\le p}(1+1/q)$ diverges by Mertens’ product theorem and convergence of $\prod_q(1-q^{-2})$ to a positive number.

There is a common scale for all the prime columns. At $Y=p\log p$ each sufficiently late record has exponent $\lfloor\log_qY\rfloor$ or one less at **every** $q\le p$. The [two-choice rule](#RECORD.THM004) explains why both options matter. The [frequency of the choices](#RECORD.THM005) depends on how the records are sampled.

## The exact first-order cost

### ROB.THM001 · Each fixed layer has a cutoff {#ROB.THM001}

For every fixed integer $j\ge2$, along all superabundant numbers as $p\to\infty$,

$$
\boxed{x_j\sim(jp)^{1/j}},\qquad
\sum_{i>j}\theta(x_i)=O_j(p^{1/(j+1)}).
$$

**Proof.** We use the comparison of batches of primes in [Alaoglu and Erdős, §2, proof of Theorem 4](https://users.renyi.hu/~p_erdos/1944-03.pdf). For the leading term at fixed height, a fixed number of exchanges and the ordinary prime number theorem suffice. Every fixed interval $(uX,vX)$ with $0<u<v$ contains arbitrarily many primes as $X\to\infty$. For fixed $j$ we also have $g(q,j)\sim q^{-j}$.

Suppose along a subsequence that $x_j\le a p^{1/j}$ with $0<a<j^{1/j}$. Choose $a<b<j^{1/j}$, then fix an integer $m$ so large that $jm-1>mb^j$. Choose $jm-1$ distinct primes between $a p^{1/j}$ and $b p^{1/j}$. Each has room for a digit at height at most $j$. Add one copy of each and remove one copy of each of the $m$ largest primes through $p$.

The product added is $O(p^{m-1/j})$, whereas the product removed is asymptotic to $p^m$. The two prime lists are disjoint for large $p$. The log gain is at least $(jm-1)(1+o(1))/(b^jp)$, and the loss is at most $m(1+o(1))/p$. Thus the new integer is smaller and its ratio is larger, an impossibility.

Conversely, suppose $x_j\ge b p^{1/j}$ with $b>j^{1/j}$. Take $j^{1/j}<a<b$ and fix $m$ with $jm+1<ma^j$. The $jm+1$ primes we select in the same interval now have exponent at least $j$. Remove one copy of each and add the next $m$ primes beyond $p$. The product removed is at least $a^{jm+1}p^{m+1/j}$ and the product added is asymptotic to $p^m$. The log loss is at most $(jm+1)(1+o(1))/(a^jp)$, below the gain $m(1+o(1))/p$. This contradiction proves the cutoff.

Apply the cutoff at the fixed height $j+1$. Every higher digit belongs to one of $\pi(x_{j+1})=O_j(p^{1/(j+1)}/\log p)$ columns. The preceding exchange bound limits each column to $O(\log p)$ log size. This proves the remainder estimate without summing a nonuniform asymptotic over $j$. $\square$

**In plain English.** At height two, a batch of roughly two squares can be traded against one new prime. Using one fewer or one extra square in a large fixed batch forces the size comparison in the desired direction. The gain then decides the leading cutoff. For instance, if all squares stopped before $1.2\sqrt p$, three extra digits just above that point could eventually replace two large primes, since $3/1.2^2>2$.

### ROB.THM002 · Two equal costs on every record {#ROB.THM002}

Put $\theta=\theta(p)$ and assume $p\ge3$. Define

$$
\begin{aligned}
h(s)&=\log\log s\quad(s>1),&
K_p&=\sqrt p\log p,\\
V_p&=\prod_{q\le p}(1-1/q),&
E_p&=-\log V_p-\gamma-h(\theta),\\
T&=-\sum_{q\le p}\log(1-q^{-a_q-1}),&
B&=h(\theta+L)-h(\theta).
\end{aligned}
$$

For any positive exponents on the primes through $p$, $L=\log(n/p\#)$ and the geometric product gives the exact identity

$$
\boxed{\gamma-F(n)=T+B-E_p.}
$$

Here $T>0$ measures the loss from terminating the geometric sums. The size cost $B\ge0$ pays for all digits above the first layer. On the sequence of records,

$$
L\sim\sqrt{2p},\qquad K_pT\longrightarrow\sqrt2,\qquad K_pB\longrightarrow\sqrt2.
$$

**Proof.** The formula for $L$ follows from the preceding theorem at height two and $\theta(x)\sim x$. Since $h'(s)=1/(s\log s)$, the mean value theorem gives $B\sim L/(p\log p)$.

Write $x=x_2$. For the primes through $p^{1/3}$, the first absent power exceeds $p/2$ by [the exchange bound](#ROB.LEM003). Their contribution to $T$ is $O(\pi(p^{1/3})/p)$, using $-\log(1-u)\le2u$ for $0\le u\le1/2$. For $p^{1/3}<q\le x$ each contribution is at most $2q^{-3}$, and the sum even over all integers in this range is $O(p^{-2/3})$. Both bounds are $o(1/K_p)$.

All primes above $x$ through $p$ occur once. Partial summation gives

$$
\sum_{q>u}q^{-2}=-\frac{\pi(u)}{u^2}+2\int_u^\infty\frac{\pi(t)}{t^3}\,dt
\sim\frac1{u\log u}.
$$

Indeed the integral without its factor 2 is asymptotic to $\int_u^\infty dt/(t^2\log t)\sim1/(u\log u)$ by the prime number theorem and integration by parts. The quadratic remainder in $-\log(1-q^{-2})$ sums to $O(x^{-3})$. Removing $q>p$ costs $O(1/(p\log p))$. Consequently $T\sim1/(x\log x)$, and $x\sim\sqrt{2p}$ yields the stated limit. $\square$

**What the limit decides.** Mertens’ product theorem gives $-\log V_p=\gamma+\log\log p+o(1)$ and the prime number theorem gives $h(\theta)=\log\log p+o(1)$. Hence $F(n)\to\gamma$ along the records. The same constant is the upper limit over all integers, by comparison with the earliest maximizing record up to each integer. For the strict sign one needs $E_p<T+B$ at each record $n>5040$. Both quantities can be small at once.

For a finer reading of $T$, the [positive remainder after the linear approximation](#RECORD.THM006) is asymptotic to $1/(6\sqrt{2}\,p^{3/2}\log p)$. Its sign alone gives no comparison with $E_p-B$.

## What the record plot measures

![Robin scores below Euler’s constant for 8,417 terms of A004394. Enlargements of the beginning and the end show rises and falls.](../Figures/robin.svg)

**Figure.** All 8,417 terms with indices 20 through 8,436 in the [OEIS A004394 table](https://oeis.org/A004394/b004394.txt) have $F(n)<\gamma$. The vertical scales in the two enlargements differ. There are 3,867 increases and 4,549 decreases between consecutive entries. The first three values are approximately $0.562933$, $0.553056$ and $0.537944$ at $10080$, $15120$ and $25200$. The maximum in this sample is about $0.575081$ at index 8,430.

The finite calculation evaluates the Euler factors from the prime powers and encloses the logarithms by outward rounding. An independent enumeration of the 32,749 ordered exponent profiles up to $10^{18}$ recovers all 108 records through that limit. The [primorial recursion](#BLOCK.PROP002) independently recovers the complete list through $10^{1200}$ and extends the strict sign check through $10^{10000}$.

### ROB.THM003 · Infinitely many rises and falls {#ROB.THM003}

Along consecutive superabundant numbers, $F$ increases infinitely often and decreases infinitely often. Both assertions hold without assuming RH.

**Proof.** First build two records at a common price. At each prime $p$ put

$$
\epsilon_p=\frac{\log(1+1/p)}{\log p}.
$$

Buy every digit $(q,j)$ for which $g(q,j)>\epsilon_p\log q$ and let $m$ denote the resulting integer. Only finitely many digits qualify, since the first gain per unit of log size decreases to zero with $q$, and each subsequent gain decreases to zero with $j$. The strict rule buys the first digit at all primes below $p$ and none at $p$ or beyond. At $p$ the first digit has exact equality. Therefore $m$ and $mp$ both maximize $R(t)/t^{\epsilon_p}$ over all positive integers. This is the extremal construction behind [colossally abundant numbers](https://users.renyi.hu/~p_erdos/1944-03.pdf). Other ties may be omitted. For either maximizer $z$ and every $t<z$, we have $R(t)\le R(z)(t/z)^{\epsilon_p}<R(z)$. Thus both are records.

Take $p\ge5$ from now on, so $m\ge6$ and both scores are defined. By [the cost theorem](#ROB.THM002), $\log(mp)=\theta(p)+\sqrt{2p}(1+o(1))$. Writing $s=\log m$, the mean value theorem gives

$$
F(mp)-F(m)=\log(1+1/p)-\frac{\log p}{\xi\log\xi},
\qquad s<\xi<s+\log p.
$$

The second term has the same leading size as the first. Its sign after subtraction depends on where $\xi$ lies. If $s+\log p\le p$ the difference is negative, since $\log(1+1/p)<1/p$. If $s\ge p+1$ the difference is positive, since $\log(1+1/p)>1/(p+1)$.

[Littlewood’s oscillation theorem, as recorded by Platt and Trudgian in (2)–(3)](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf), gives arbitrarily large positive and negative values of $(\theta(x)-x)/\sqrt x$. Indeed the corresponding excursions for $\psi(x)-x$ have an extra factor $\log\log\log x$ and $\psi(x)-\theta(x)=O(\sqrt x)$. At a positive excursion take the largest prime $p\le x$. Then $\theta(p)-p\ge\theta(x)-x$. At a negative excursion take the next prime $p>x$. Then $\theta(p)-p\le\theta(x)-x+\log p$, with $p\sim x$. Both unbounded excursions therefore persist along primes. In particular $\theta(p)-p<-3\sqrt p$ infinitely often and $\theta(p)-p>3\sqrt p$ infinitely often. The expansion of $\log(mp)$ now gives both of the preceding sufficient conditions infinitely often.

For $p>2$ the endpoints cannot themselves be consecutive records. In fact $2m<mp$ and $R(2m)>R(m)$, so an intervening record exists. The sum of the consecutive changes between the endpoints equals their total change. A strict drop requires at least one strict drop in the interval, and likewise for a rise. The left endpoints tend to infinity. $\square$

**In plain English.** A new prime raises the unnormalized ratio. The cost of the extra size can still be greater than the gain. The [distribution of adjacent changes](#RECORD.PROP001) gives intervals with many rises and others with many falls. Neither statement implies a crossing of Euler’s constant.

## Where the strict sign lives

### ROB.PROP001 · A finite recursion over primorial blocks {#ROB.PROP001}

Let $p_k$ be the $k$th prime, $P_k=p_k\#$, and $P_0=1$. For a real bound $X\ge1$ put

$$
A(X)=\max_{n\le X}R(n),\qquad
A_k=\max_{n<P_k}R(n)\quad(k\ge1).
$$

For the interval $P_k\le n<P_{k+1}$, the only possible new records have at most $k$ prime factors counted without multiplicity. For a finite recursion, list triples $(n,R,a)$ starting from $(1,1,+\infty)$. At depth $i-1$, extend each by

$$
(n,R,a)\longmapsto
(n p_i^j, R\,R_{p_i}(j), j),
\qquad 1\le j\le a,\qquad n p_i^j<P_{k+1}.
$$

Every node, including an internal node, is a candidate. Filter to $P_k\le n<P_{k+1}$, sort by $n$ and keep each strict improvement over the running maximum, initialized at $A_k$. The final running maximum is $A_{k+1}$.

**Proof.** Each edge increases $n$ by a factor at least two, so the search is finite. The ordering in [ROB.LEM002](#ROB.LEM002) places every record on a unique path, and the product of $k+1$ distinct primes is at least $P_{k+1}$. A discarded integer cannot hide a prior maximum because the first integer attaining any maximum is a record. This proves the recursion, including the case of a block without an improvement. $\square$

On the first layer itself, for $p\ge3$ the exact score satisfies

$$
F(p\#)=-\log V_p+\sum_{q\le p}\log(1-q^{-2})-h(\theta(p))
\longrightarrow\gamma-\log\zeta(2).
$$

The product identity $\prod_q(1-q^{-2})=1/\zeta(2)$ follows by expanding the absolutely convergent geometric products. The nonzero constant loss explains why evaluating only the left endpoints misses the record envelope.

### ROB.PROP004 · The arithmetic volume of a digit {#ROB.PROP004}

For each prime power $q^a$ exactly dividing $n$, form the set of lines through the origin in $\mathbf F_q^{a+1}$. On each line choose the unique vector whose first nonzero coordinate is 1. Index positions from 0 to $a$ and call the position of this first 1 $J_q$. Choose the lines independently and uniformly. Put $D=\prod_{q\mid n}q^{J_q}$, and call $D=1$ the affine chart.

The product space $X_n$ has $\sigma(n)$ points. Its uniform law $H$ satisfies

$$
\Pr_H(D=d)=\frac1{dR(n)}\quad(d\mid n).
$$

For $m\mid n$, truncate each vector to its first $1+v_q(m)$ entries, omitting a factor of dimension zero after checking that its one retained entry is nonzero. This projection exists exactly when $D\mid m$, with probability $R(m)/R(n)$. Given existence, the image is uniform on $X_m$.

**Proof.** After position $j$ there are $q^{a-j}$ free suffixes. Summing from $j=0$ to $a$ gives $\sigma(q^a)$ points and multiplying gives $\sigma(n)$. At label $d$ the count is $\prod q^{a-v_q(d)}=n/d$. Reading each suffix as digits, least significant first, and applying the Chinese remainder theorem identifies these points with the residues modulo $n/d$. This is a bijection of sets. Truncating at $b=v_q(m)$ is possible exactly for $J_q\le b$ and leaves $q^{a-b}$ independent choices for the deleted digits. Every target point has $n/m$ lifts. Counting them gives $\sigma(m)n/(m\sigma(n))=R(m)/R(n)$. $\square$

For $n=12$, the labels $1,2,3,4,6,12$ have counts $12,6,4,3,2,1$. Truncation to $m=6$ excludes the labels 4 and 12. Each of the 12 points for $m$ has two lifts. In general, dropping just the last digit of $q^j$ costs $g(q,j)$ in negative log probability.

If $\mu$ is the uniform law on the affine chart, the density ratio $\mu/H$ there is $R(n)$. Thus its total variation distance from $H$ is $1-1/R(n)$ and its relative entropy is $\log R(n)$ in natural units. Indeed the mass missing outside the chart is $1-1/R(n)$, and the log density ratio is constant inside it. Any other law $\nu$ on the chart has relative entropy to $H$ equal to $\log R(n)+D_{\mathrm{KL}}(\nu\Vert\mu)$ by splitting the logarithm. The second term is nonnegative, with equality only at $\mu$, by $\log t\le t-1$. Robin’s test is exactly that this minimum cost stay below $\gamma+\log\log\log n$ for every $n>5040$.

### ROB.COR001 · Which sequences reach the upper limit? {#ROB.COR001}

For any sequence of integers $n\to\infty$, $F(n)\to\gamma$ if and only if

$$
v_q(n)\to\infty\text{ for every fixed prime }q,
\qquad
\sum_{\substack{q\le\log n\\q\nmid n}}\frac1q\to0.
$$

**Proof.** Let $u=\log n$. In one period modulo $\prod_{q\le u}q^{a_q+1}$, the proportion of residues nonzero at all these prime powers is $W=\prod_{q\le u}(1-q^{-a_q-1})$. Include $a_q=0$ when $q\nmid n$. The exact product for $R(n)$ gives

$$
F(n)=\log W-\log V_u-\log\log u+\sum_{\substack{q>u\\q\mid n}}\log R_q(a_q).
$$

Here $V_u$ uses all primes through the real cutoff $u$. At most $u/\log u$ primes above $u$ divide $n$. Each contributes at most $1/(u-1)$ by the geometric series. Mertens’ product theorem now gives $F(n)=\gamma+\log W+o(1)$. Since $t\le-\log(1-t)\le2t$ on $[0,1/2]$, convergence to $\gamma$ is equivalent to $\sum_{q\le u}q^{-a_q-1}\to0$. This forces both displayed conditions. Conversely, for present primes the summands are bounded by $q^{-2}$. The summable tail and pointwise decay suffice, and the missing primes are covered by the second condition. $\square$

**Example.** For $U_y=\operatorname{lcm}(1,\ldots,y)$ we have $\log U_y=\sum_{j\ge1}\theta(y^{1/j})\sim y$. Indeed the terms from $j=2$ on contribute $O(\sqrt y\log y)$ by the prime number theorem. The exponents of fixed primes grow, and any missing primes through $\log U_y$ lie between $y$ and $(1+o(1))y$. Thus $F(U_y)\to\gamma$. At $U_y2^{\lfloor y^c\rfloor}$ for fixed $c>1$ the gain in $\log R$ is $o(1)$ because the binary geometric sum already tends to 2. But $\log\log n\sim c\log y$, so the score tends to $\gamma-\log c$.

### ROB.PROP002 · A fixed harmonic window {#ROB.PROP002}

Let $H_0=0$ and give each divisor $d\mid n$ probability $1/(dR(n))$. Spread this mass uniformly on $[H_{d-1},H_d)$ and give every other cell mass zero. The resulting density on occupied cells equals $1/R(n)$. Let $G_n(t)$ measure the mass up to $s=t\log\log n$ for $t\ge0$ and $n\ge3$. Then

$$
R(n)G_n(t)=s-\sum_{d\nmid n}\min\{1/d,\max(0,s-H_{d-1})\}.
$$

Each term subtracts the part of a missing cell inside the cut. Only finitely many terms are positive since $H_d\to\infty$. The difference from $s$ is zero exactly until the left endpoint of the first missing cell, inclusive. For every record $n>5040$,

$$
\frac{G_n(1/2)}{e^{-\gamma}/2}=e^{\gamma-F(n)}.
$$

**Proof.** Every integer up to $k=\lfloor p/2\rfloor$ divides $n$ by [ROB.LEM003](#ROB.LEM003). The same lemma implies $p\ge5$, for $p\le3$ would give $n<30^2$. As $r<2p$ and $\pi(p)\le(p+1)/2$,

$$
\log n<(p+1)\log(2p)<\frac{e^2(p+1)^2}{16}\le e^{2H_k}.
$$

For the middle inequality use $\log(2p)<7(p+1)/16$ at 5 and compare derivatives thereafter. For the last, $H_k\ge1+\log((k+1)/2)$ by integration. Hence $\tfrac12\log\log n<H_k$, and the entire cut lies in occupied cells. The probability is $\log\log n/(2R(n))$. Division by $e^{-\gamma}/2$ proves the formula. $\square$

At $10080$ the cut takes all of cell 1 and about $22.12\%$ of cell 2. Counting only the first cell would give $10/39$, below the threshold of approximately $0.280730$. Retaining the fractional cell yields $0.284768\ldots$, above it.

### ROB.COR002 · The first missing label on a record {#ROB.COR002}

Let $n$ run through superabundant numbers, let $p$ be the largest prime divisor and write $a_q=v_q(n)$. Let $r$ be the next prime after $p$ and $s$ the next prime after the square cutoff $x_2$. For all sufficiently large records,

$$
\min_{q\le p,\ q\ \mathrm{prime}}q^{a_q+1}=s^2\sim2p,
\qquad \min\{d\ge1:d\nmid n\}=r.
$$

Thus among integers composed of primes through $p$ the first missing label is $s^2$. Among all integers the first missing label is a prime.

**The same question at every fixed height.** For each fixed $j\ge2$ let $s_j$ be the prime after $x_j$. On all sufficiently large records,

$$
\boxed{\min_{\substack{q\le p\\a_q\ge j-1}}q^{a_q+1}=s_j^j\sim jp.}
$$

**Proof.** By [ROB.THM001](#ROB.THM001) and the prime number theorem, $s_j\sim x_j$ and $s_j<x_{j-1}$ eventually, where $x_1=p$. Thus $a_{s_j}=j-1$. Fix $j<C<j+1$, an integer $\ell>2C$, and $\delta>0$ small enough that

$$
\frac1{2C}+\frac{\ell-1}{\ell+\delta}>1 .
$$

Suppose $q^{e}\le Cp$ with $e=a_q+1\ge j$. If $q>p^{1/(\ell+1)}$ then $e\le\ell+1$ for large $p$. Each fixed $e\in\{j+1,\ldots,\ell+1\}$ is excluded by $q>x_e$ and $x_e^e\sim ep$. For $e=j$ one has $q\ge s_j$.

If $q\le p^{1/(\ell+1)}$, choose $\ell-1$ distinct primes $u$ with $(\ell+\delta/2)p<u^\ell<(\ell+\delta)p$. The prime number theorem supplies these primes, which exceed both $q$ and $x_\ell$ but are smaller than $p$ eventually. Remove one copy of $p$ and add $q$ and one copy of each $u$. The size ratio is $O(p^{-1/(\ell(\ell+1))})$ because $1/(\ell+1)+(\ell-1)/\ell-1=-1/(\ell(\ell+1))$. By [the price of a digit](#ROB.LEM002),

$$
g(q,e)>\frac1{1+q+\cdots+q^e}>\frac1{2q^e}\ge\frac1{2Cp}.
$$

Each $u$ carries at most $\ell-1$ copies, so its next digit adds at least $g(u,\ell)=(1+o(1))u^{-\ell}$. The removed digit costs at most $\log(1+1/p)<1/p$. The net gain in $\log R$, multiplied by $p$, is therefore at least

$$
\frac1{2C}+\frac{\ell-1}{\ell+\delta}-1+o(1)>0 .
$$

This contradicts strict superabundance and proves the formula. The result is pointwise in $j$. For any finite set of heights the conclusions hold simultaneously by taking the largest of the finitely many starting thresholds.

At $j=2$ choose $C=21/10$, $\ell=5$ and $\delta=1/5$. The gain coefficient is at least $5/21+10/13-1+o(1)=2/273+o(1)$. The smallest omitted power on the support must be $s^2$. Every nondivisor has a first omitted prime power as a factor, and $r\sim p<s^2$ eventually. This proves both conclusions. $\square$

**Why the size condition matters.** At the record $25\,200=2^4 3^2 5^2 7$ the smallest unsupported power among the present primes is $27$. Here $x_2=5$ and $s^2=49$. The argument gives no effective starting threshold.

**The harmonic cut.** The line $G_n(t)=t e^{-F(n)}$ therefore extends exactly through $t=H_{r-1}/\log\log n$ for large records. Its next cell is empty. With $\lambda=\log p$ the endpoint is

$$
1+\frac{\gamma}{\lambda}+O_A(\lambda^{-A})
$$

for every fixed $A>0$. Indeed the prime number theorem with remainder $\theta(x)=x+O_B(x/\log^B x)$ gives $r/p=1+O_B(\lambda^{-B})$ for each fixed $B$ by subtraction at $p$ and $p(1+\lambda^{-B})$ using exponent $B+2$. Use $H_{r-1}=\log r+\gamma+O(1/r)$ and $\log n=\theta(p)+O(\sqrt p)$ from [ROB.THM002](#ROB.THM002). This locates the end of the exact straight line. The location of the largest distributional discrepancy requires a separate argument in [CH26.THM010](#CH26.THM010) and [CH26.COR006](#CH26.COR006).

### ROB.PROP003 · The least cost on one prime support {#ROB.PROP003}

For each prime $p\ge13$ fix the support to be all primes through $p$ and put

$$
C_p=\min_{a_q\ge1}\{T+B\},\qquad
\mathcal G_p=C_p-E_p.
$$

The minimum exists, and $\mathcal G_p$ is the least value of $\gamma-F(n)$ on this support. Moreover,

$$
\boxed{\mathrm{RH}\iff \mathcal G_p>0\text{ for every prime }p\ge13},
\qquad
K_p C_p\longrightarrow 2\sqrt2.
$$

**Proof.** The first profile $p\#$ gives a finite cost. Once $B$ alone exceeds that value we may stop, since $T>0$ and $B\to\infty$ with $n$ at fixed $p$. This proves attainment. The margin identity follows from [ROB.THM002](#ROB.THM002).

Every integer under consideration is at least $13\#=30030$. For the reverse implication of the equivalence, [ROB.LEM001](#ROB.LEM001) reduces a failure to a record at least $10080$. If $p\le11$ then $R(n)<2310/480$ by the infinite geometric products. This gives $F(n)<\gamma$ for $n\ge3\,000\,000$. Below this cutoff the recursion in [ROB.PROP001](#ROB.PROP001), with at most five primes and $10080\le n<3\,000\,000$, gives 272 ordered profiles. All have $F(n)<0.57720$. For a direct check, iterate over the five exponents in decreasing order allowing zeros at the end. Use the same cutoff on the partial products and compare $\log R-h(\log n)$ with $0.57720$ by outward rounding. This leaves only supports $p\ge13$.

For the upper asymptotic bound, [ROB.THM003](#ROB.THM003) constructs a record $mp$ on each support. Its cost tends to $2\sqrt2$ after scaling by $K_p$. To prove the lower bound take a minimizer. An inversion of exponents would allow [the digit exchange](#ROB.LEM002) with both primes still present. Thus it has ordered layers. Boundedness of $K_p B$ gives

$$
\log(1+L/\theta)=(e^B-1)\log\theta=O(p^{-1/2}),
$$

so $L=O(\sqrt p)$ and $K_pB=L/\sqrt p+o(1)$. Write $x=x_2$. Then $\theta(x)\le L$ implies $x=O(\sqrt p)$. Also $x\to\infty$, since otherwise a fixed prime of exponent one would keep $T$ away from zero. The tail estimate of [ROB.THM002](#ROB.THM002) yields $T\ge(1+o(1))/(x\log x)$, hence $x\gg\sqrt p$. With $t=x/\sqrt p$ bounded above and away from zero we obtain

$$
K_p(T+B)\ge t+\frac{2}{t}+o(1)
=2\sqrt2+\frac{(t-\sqrt2)^2}{t}+o(1).
$$

This proves the limit and forces $x\sim\sqrt{2p}$ for every minimizer. $\square$

For example, $C_{13}$ is attained at $720720=24\cdot13\#$. The geometric bound $R(n)<1001/192$ excludes $n\ge10^{10}$ even when compared to this one candidate, and 220 ordered profiles remain below the cutoff. Here $C_{13}\simeq0.254166$, $E_{13}\simeq0.226842$, and $\mathcal G_{13}\simeq0.027324$.

### ROB.PROP005 · Which optional digits belong to an optimum? {#ROB.PROP005}

Write $s=\log n$ at any minimizing profile on the support through $p\ge13$. For an optional digit $j\ge2$,

$$
j\le a_q\iff \frac{g(q,j)}{\log q}>\frac1{s\log s}.
$$

Equality is impossible. All minimizers, even across different supports, are comparable under divisibility. For each fixed $j\ge2$ they have $x_j\sim(jp)^{1/j}$.

**Proof.** The function $h$ is strictly concave. For any competing profile with log size $s'$ and truncation cost $T'$, unique factorization gives $s'\ne s$. Then

$$
T+h(s)\le T'+h(s')<T'+h(s)+h'(s)(s'-s).
$$

Consequently the optimum uniquely minimizes the linear cost $T+h'(s)L$ at this particular price. Compare with deletion of the last optional digit and addition of the first omitted one. Strictly decreasing gains give the claimed inequalities. A profile satisfying those inequalities still needs comparison with other candidate profiles to establish global optimality.

If $n$ and $m$ are optimizers on supports through $p\le r$, put $d=\gcd(n,m)$ and $b=\operatorname{lcm}(n,m)$. These have the same respective supports and $R(d)R(b)=R(n)R(m)$, since the local exponents are merely reordered. Under incomparability both $\log n$ and $\log m$ would be strictly inside $[\log d,\log b]$ and their sum would equal the sum of its endpoints. Strict concavity would then give $F(d)+F(b)>F(n)+F(m)$, contradicting optimality on the two supports.

This gives a finite list sorted by rate. Indeed, comparison with the first layer gives $s\le S=\theta(p)^{\exp(T_0)}$, where $T_0$ is the cost of truncation at $p\#$. Since $g(q,j)<q^{-j}$, each bought optional digit satisfies $q^j\log q<S\log S$. List all such pairs in decreasing order of $g(q,j)/\log q$. Every optimum takes a prefix ending between equal-rate groups. The empty prefix is allowed. Test the actual score at the candidate profiles.

Finally $s\sim p$ by [ROB.PROP003](#ROB.PROP003). At $q\sim c(jp)^{1/j}$ the ratio $g(q,j)s\log s/\log q$ tends to $c^{-j}$. For fixed $c$ on either side of one the prime number theorem supplies primes asymptotic to these points, proving the cutoff by monotonicity. $\square$

**The half-window at an optimum.** Even without the record property, [the harmonic identity](#ROB.PROP002) holds for each optimizer. To see it, compare with $p\#$. Its truncation cost $T_0$ satisfies $e^{T_0}\le\zeta(2)<5/3$, so $B\le T_0$ gives $s\le\theta(p)^{5/3}$. For an integer $v\ge1$, $\theta(v)\le2(v-1)\log2$ by induction. At $v=2k$ the primes in $(k,2k]$ divide $\binom{2k}k\le2^{2k}$. At $v=2k+1$ the primes in $(k+1,2k+1]$ divide $\binom{2k+1}k\le2^{2k}$ by equality of the two central terms. Add the respective bounds at $k$ and $k+1$. Thus $s<(3p/2)^{5/3}<p^2$.

The smallest missing divisor is a prime power $d=q^{a_q+1}$, because some first omitted power divides each missing label. If $d\le\sqrt s$, then $q<p$ and the digit is optional. Its exclusion forces $s\log s<\log q/g(q,a_q+1)$. Yet $\log(1+1/u)>1/(u+1)$ for $u>0$ yields $\log q/g(q,a_q+1)<2d\log q\le d\log s<s\log s$. Hence $H_{d-1}\ge\log d>\tfrac12\log s$ as required.

### ROB.THM004 · The scaled margin on records and optimal profiles {#ROB.THM004}

Let $\beta=2+\gamma-\log(4\pi)$. Both the minimum over a support and the full sequence of records have the same lower limit after scaling,

$$
\boxed{
\liminf_{p\to\infty}K_p\mathcal G_p
=\liminf_{\substack{n\to\infty\\ n\ \mathrm{superabundant}}}K_{p(n)}(\gamma-F(n))
=\begin{cases}
2\sqrt2-2-\beta & \text{under RH},\\
-\infty & \text{if RH fails}.
\end{cases}}
$$

Here $p(n)$ is the largest prime divisor. If RH fails, both upper limits are $+\infty$. In particular the eventual strict inequality on all records is itself equivalent to RH.

**Proof.** We use the two separate analytic results of [Nicolas, Theorem 1.1 and (1.10)](https://www.impan.pl/shop/en/publication/transaction/download/product/83792). Under RH his theorem gives

$$
\limsup_{n\to\infty} c(n)=e^\gamma(2+\beta),
\qquad c(n)=\left(\frac n{\varphi(n)}-e^\gamma\log\log n\right)\sqrt{\log n},
$$

where $\varphi$ is Euler’s totient. For $P=p\#\le n<Pr$, $r$ the next prime, the distinct factors of $n$ are at most $\pi(p)$ in number. The factors $q/(q-1)$ decrease, so $n/\varphi(n)\le1/V_p$. It follows that $c(n)\le c(P)\sqrt{\log n/\log P}$ and the square root tends to 1 uniformly in the block. The positive upper limit therefore persists on primorials. Since

$$
E_p=\log\left(1+\frac{c(P)}{e^\gamma\sqrt\theta\log\theta}\right),
$$

taking positive subsequences and using $\theta\sim p$ gives $\limsup_p K_pE_p=2+\beta$.

If RH fails, Nicolas gives both signs of excursions of size at least a constant times $x^{-b}$, for some $0<b<1/2$, for the logarithm of $e^\gamma\log\theta(x)\prod_{q\le x}(1-1/q)$. Between $p$ and the next prime this logarithm is exactly $-E_p$, and $p/x\to1$. Thus $K_pE_p$ has upper and lower limits $+\infty$ and $-\infty$ respectively.

For every record the scaled cost $K_p(T+B)$ tends to $2\sqrt2$ by [ROB.THM002](#ROB.THM002). Every prime support occurs among records by the construction in [ROB.THM003](#ROB.THM003). For the minimum cost the same limit follows from [ROB.PROP003](#ROB.PROP003). Subtracting $K_pE_p$ in each case proves the formulas. Under RH the finite lower limit is about $0.782236>0$, whereas failure produces arbitrarily late violations. $\square$

### ROB.COR003 · The entire scaled margin passes to the records {#ROB.COR003}

Let $\mathcal D_p=K_p(C_p-E_p)$ be the optimized margin on the support through $p\ge13$. For every record $n$ on this support,

$$
0\le K_p(\gamma-F(n))-\mathcal D_p=K_p(T+B-C_p)=o(1)
$$

uniformly over those records as $p\to\infty$. Indeed [ROB.THM002](#ROB.THM002) and [ROB.PROP003](#ROB.PROP003) give the same leading cost on every sequence of such records and on the optimizers. A violation of uniformity would select a sequence contradicting those limits. Every support occurs by [ROB.THM003](#ROB.THM003).

Consequently the finite subsequential limits coincide. If RH fails they fill the real line by [CH26.PROP015](#CH26.PROP015). Under RH they form the interval in [CH26.COR014](#CH26.COR014). For the logarithmic means in [CH26.THM021](#CH26.THM021), one may mark each prime cell by any **one** record on that support. Under RH the marks are bounded and their changes tend uniformly to zero on the tail, so the means, variances and fixed-frequency coefficients are unchanged. Weighting each record equally would define a different sampling law.

## Reading the sign from one band of square intervals

### ROB.THM005 · A test using prime counts alone {#ROB.THM005}

For $m\ge2$ an integer put $y=m^2$, $a(t)=1/(t\log t)$ and $K_t=\sqrt t\log t$. For $m\le k<4m$ count the primes

$$
N_k=\pi((k+1)^2)-\pi(k^2),\qquad z_k=(k+1/2)^2.
$$

Define a continuous weight on $[y,16y]$ by

$$
\lambda_m(t)=
\begin{cases}
\displaystyle (a(4y)-a(16y))\frac{a(y)-a(t)}{a(y)-a(4y)}
    & y\le t\le4y,\\
a(t)-a(16y)&4y\le t\le16y.
\end{cases}
$$

With these weights define the local discrepancy

$$
L_m=K_{4y}\sum_{m\le k<4m}\lambda_m(z_k)(2k+1-N_k\log z_k).
$$

Then **RH holds if and only if $L_m<1$ for every sufficiently large integer $m$**. Under RH its upper limit is at most $1/2+9\beta/4<0.605$. If RH fails it is unbounded above.

**Proof.** There are three steps. We transfer the prime product to an integral, cancel all primes below the band, then show that the counts retain the required accuracy.

**The integral.** Let $\omega=-a'$, $h(t)=\log\log t$ and

$$
I(u)=\int_u^\infty(t-\theta(t))\omega(t)\,dt,\qquad
J(u,z)=h(u)+a(u)(z-u)-h(z).
$$

The latter is nonnegative by concavity. Put $b(q)=-\log(1-1/q)-1/q$ and $H^+(u)=\sum_{q>u} b(q)$. Since $0<b(q)\le1/(q(q-1))$, the tail is $O(1/u)$. Extending $E_u$ to real $u\ge13$ by the same prime product and $\theta(u)$, one has

$$
E_u=I(u)+J(u,\theta(u))-H^+(u).
$$

To see this, integrate $a(t)\,d(\theta(t)-t)$ over $(u,X]$. At a prime the jump contributes $1/q$. Integration by parts gives $[a(t)(\theta(t)-t)]_u^X-\int_u^X(t-\theta(t))\omega(t)\,dt$. Mertens’ product theorem gives $\sum_{q\le X}1/q-h(X)\to\gamma-\sum_q b(q)$ and the prime number theorem makes the upper endpoint vanish. This proves convergence and the identity.

**An unconditional rate.** The classical prime number theorem with remainder $\theta(t)=t+O_A(t/\log^A t)$ for each fixed $A>0$ gives $I(u)=O_A((\log u)^{-A})$ by integration against $\omega(t)\ll1/(t^2\log t)$. Taylor’s theorem gives $J(u,\theta(u))=O_A((\log u)^{-2A-1})$. Thus [ROB.THM002](#ROB.THM002) yields $F(n)=\gamma+O_A((\log\log n)^{-A})$ along records, since $\log n\sim p$. Even this rate permits errors larger than $1/K_p$.

Under RH [Nicolas, (1.3), (1.12), (1.18)–(1.19), (2.16)](https://www.impan.pl/shop/en/publication/transaction/download/product/83792) gives $|K_u E_u-2|\le\beta+o(1)$ and $\theta(u)-u=O(\sqrt u\log^2 u)$. The first bound uses absolute convergence of the zero sum with coefficient mass $\beta$. Taylor’s theorem gives $J(u,\theta(u))=O(\log^3 u/u)$, so

$$
|K_u I(u)-2|\le\beta+o(1).
$$

If RH fails, the positive excursions of $K_pE_p$ from [ROB.THM004](#ROB.THM004) cannot disappear into the tangent term. Indeed, for any large $p$ and $u$,

$$
I(u)+J(u,\theta(p))-E_p-H^+(p)
=\int_p^u(\theta(t)-\theta(p))\omega(t)\,dt\ge0.
$$

This follows by differentiating between successive primes and using continuity at the jumps and equality at $p$. For $u<p$ both the sign and orientation reverse. Taking $u=\theta(p)\sim p$ removes $J$ and forces $K_uI(u)$ unbounded above. Restricting to squares retains these excursions. Moving $u$ by $O(\sqrt u)$ changes the integral by $o(1/K_u)$ since $t-\theta(t)=o(t)$ and $\omega(t)=O(1/(t^2\log t))$ there. The scale ratio tends to one.

**Cancellation.** Write $B_m^{\mathrm{int}}=K_y(I(y)-I(4y))$, $c_m=K_y(a(y)-a(4y))$ and $v_m=c_{2m}/c_m$. Then $c_m=m^{-1}(1-\log y/(4\log(4y)))$, so $0<v_m<1/2$ and $v_m\to1/2$. Integrating by parts on both bands gives

$$
B_{2m}^{\mathrm{int}}-v_m B_m^{\mathrm{int}}
=K_{4y}\left(\int_y^{16y}\lambda_m(t)\,dt
   -\sum_{y<q\le16y}\lambda_m(q)\log q\right).
$$

In fact $\lambda_m$ vanishes at both outer endpoints. Its derivative is $v_m K_y\omega(t)/K_{4y}$ on the first piece and $-\omega(t)$ on the second. Thus the initial value $y-\theta(y)$ makes no contribution.

**Retaining the counts.** On each smooth piece $|\lambda_m^{(i)}|\ll 1/(y^{1+i}\log y)$ for $0\le i\le2$. Each square interval lies in one piece. Its ordinary midpoint exceeds $z_k$ by $1/4$. Taylor expansion about $z_k$ therefore gives

$$
\int_y^{16y}\lambda_m(t)\,dt
=\sum_{m\le k<4m}(2k+1)\lambda_m(z_k)+O(1/(y\log y)).
$$

Indeed the integrated linear error per interval is $O(\sqrt y/(y^2\log y))$, and the integrated quadratic error is $O(y^{3/2}/(y^3\log y))$.

For a prime $q$ in the $k$th interval, set $\phi_q=\{\sqrt q\}-1/2$. Then $z_k-q=-2\sqrt q\,\phi_q+O(1)$. Put $f(t)=\lambda_m(t)\log t$. Taylor expansion on each piece gives

$$
f(z_k)-f(q)=-2\sqrt q\, f'(q)\phi_q+O(y^{-2}).
$$

The summed remainders are $O(1/y)$. By [Vinogradov’s theorem, as stated by Shubin in (1.3)](https://thesis.caltech.edu/14306/1/shubin_andrei_2021.pdf#page=12) at exponent $1/2$, the fractional parts $\{\sqrt q\}$ for primes are equidistributed, so $\sum_{q\le X}\phi_q=o(X/\log X)$. On either piece $\sqrt t f'(t)$ has size $O(y^{-3/2})$ and derivative $O(y^{-5/2})$. Partial summation separately on each gives $o(1/K_y)$ for the total linear error. We have proved

$$
L_m=B_{2m}^{\mathrm{int}}-v_mB_m^{\mathrm{int}}+o(1).
$$

Write $B_m^{\mathrm{int}}=K_{m^2}(I(m^2)-I(4m^2))$ and $B_m^{\mathrm{cnt}}=F_{m,2m}$ as defined in [CH26.COR013](#CH26.COR013). The centered replacement (229) at both endpoints gives

$$
B_m^{\mathrm{cnt}}-B_m^{\mathrm{int}}=o(1),
\qquad
L_m=B_{2m}^{\mathrm{cnt}}-v_mB_m^{\mathrm{cnt}}
    =B_{2m}^{\mathrm{int}}-v_mB_m^{\mathrm{int}}+o(1).
$$

The first equality for $L_m$ is exact because the initial deficit cancels among the counts. Moving each prime to the center of its square interval is what introduces the limiting error.

Under RH write $K_yI(y)=2+e(y)$ with $|e(y)|\le\beta+o(1)$. Using $K_y/K_{4y}\to1/2$ twice gives

$$
L_m=\tfrac12+\tfrac54e(4y)-\tfrac12e(y)-\tfrac12e(16y)+o(1),
$$

which proves the upper bound. Conversely, an eventual upper bound on $L_m$ would imply an upper bound on $B_m^{\mathrm{int}}$. To include odd indices observe that $B_{n+1}^{\mathrm{int}}-B_n^{\mathrm{int}}=o(1)$. The shift at either endpoint costs $o(1)$ after scaling by the square estimate above. The change in scale is $O(\log n)$ multiplying an unscaled integral $o(1/\log n)$ by the prime number theorem. Hence for $i=0,1$ there is some $A>0$ with $B_{2m+i}^{\mathrm{int}}\le A+\max(B_m^{\mathrm{int}},0)/2$ for all large $m$. Induction from the finite initial segment bounds every $B_m^{\mathrm{int}}$ above by some $D>0$. Finally $I(u)\to0$ and telescoping gives

$$
K_{m^2}I(m^2)=\sum_{j\ge0}\frac{K_{m^2}}{K_{4^jm^2}}B_{2^jm}^{\mathrm{int}}\le 2D.
$$

This contradicts the unbounded positive excursions if RH fails. $\square$

**Example.** At $m=7$ the 21 square intervals run from $49$ to $784$. The first seven contain 29 primes altogether and the other fourteen contain 93. Weighting each count individually gives $L_7\simeq0.746736$. The asymptotic threshold concerns all sufficiently large $m$. The [persistence bound](#RECORD.COR004) explains how many adjacent bands can be skipped while retaining a test for the same strict sign.

## Discrepancy blowout charts {#robin-charts}

The discrepancy in the Robin test is a **logarithmic** excess. The primorial density is $V_p=\varphi(p\#)/(p\#)$, and its reference value is $d_0=e^{-\gamma}/\log\theta(p)$. Thus $E_p=\log(d_0/V_p)$. The budget column gives the obstruction in the natural units of each test. The last column gives the resulting discrepancy or its scaled version. These budgets do not count forbidden residue classes. Each row is a separately testable problem.

| Problem or family | Safe window $L$ | Density $d$ | Log term | Budget $R_{\min}$ | Implied $K_{\min}$ scale |
| --- | --- | --- | --- | --- | --- |
| [Robin failure on a record](#ROB.THM002) | One record $n>5040$ with largest prime $p$ | $V_p$ against $d_0$ | $E_p$ | Exact cost $T+B$ | Failure requires $K_pE_p\ge K_p(T+B)=2\sqrt2+o(1)$. RH excludes every such failure |
| [RH by support](#ROB.PROP003) | All positive exponents through one $p\ge13$, every such $p$ tested | $V_p$ | $\log(d_0/V_p)$ | Attained minimum $C_p$ | Failure iff $K_pE_p\ge K_p C_p$ for some $p$. RH gives $E_p<C_p$ at every required prime |
| [Harmonic half-window](#ROB.PROP002) | $[0,(\log\log n)/2)$ at each record $n>5040$ | Occupied density $1/R(n)$ | $\log(2e^\gamma G_n(1/2))$ | Probability threshold $e^{-\gamma}/2$ | Failure iff the log ratio is nonpositive. RH gives strict positivity at every such record |
| [Eventual sign](#ROB.THM004) | Tail of the records or prime supports | $V_p$ | $K_p=\sqrt p\log p$ | Limiting scaled cost $2\sqrt2$ | RH gives the scaled lower limit $2\sqrt2-2-\beta>0$ |
| [One band of square intervals](#ROB.THM005) | $(m^2,16m^2]$, all large integers $m$ | Local prime reference $1/\log z_k$ | Weights $\lambda_m(z_k)\log z_k$ | Positive weighted deficit $1/K_{4m^2}$ | RH gives $\limsup L_m<0.605$, hence $L_m<1$ eventually |
| [Entropy of the affine chart](#ROB.PROP004) | All points of $X_n$, $n>5040$ | $1/R(n)$ | $-\log(1/R(n))$ | Failure needs $\log R(n)\ge\gamma+\log\log\log n$ | RH excludes this excess for every $n>5040$ |
| [Approach to the upper limit](#ROB.COR001) | All primes through $\log n$ as $n\to\infty$ | $W$ | $-\log W$ | Sum of first absent reciprocal powers | $F\to\gamma$ iff this budget tends to zero. Proved |
| [Support optimization](#ROB.PROP005) | Optional digits at primes through $p$ | Geometric factors $R_q$ | $g(q,j)/\log q$ | Price $1/(s\log s)$ | A rate on the wrong side excludes an optimum. Necessary condition proved |
| [Record cutoff at height $j$](#ROB.THM001) | Any fixed $j\ge2$, prime band $(ap^{1/j},bp^{1/j})$ | Prime density asymptotic to $j/\log p$ across the fixed band | Gains $g(q,j)$ | Exchange $jm\pm1$ digits for $m$ primes | A cutoff beyond the limiting band allows a gain of order $1/p$ at smaller size. Proved impossible |
| [Monotonicity of the Robin score](#ROB.THM003) | Records from $m$ to $mp$ at a common price | No sampling density, two exact endpoint values | $h(s+\log p)-h(s)$ | A drop needs this cost above $\log(1+1/p)$ | Infinitely many rises and falls proved. Prime excursions beyond $\pm3\sqrt p$ suffice for large $p$ |
| [Primorial block records](#ROB.PROP001) | $[P_k,P_{k+1})$ in increasing order | Exact divisor ratio $R(n)$ per integer | $\sum g(q,j)=\log R(n)$ | Beat the preceding running maximum $A(n-1)$ | New record iff $\log R(n)-\log A(n-1)>0$. Finite recursion proved |
| [First missing label](#ROB.COR002) | First missing cell $[H_{r-1},H_r)$ on large records | Covered density $1/R(n)$ | Harmonic length $1/r$ | No missing length below $H_{r-1}$ | Exact deficit $1/(rR(n))$ at $H_r$ |
| [First omitted power at fixed height](#ROB.COR002) | Axes with $a_q\ge j-1$, fixed $j\ge2$ | One forbidden multiple per $q^{a_q+1}$ integers | Exchange gains $g(q,j)$ | Earliest excluded supported power $s_j^j\sim jp$ | Its multiples alone have density $\sim1/(jp)$ |
| [Transfer to all records](#ROB.COR003) | One full support through $p$ | Primorial density $V_p$ | Excess $E_p$ | Least scaled margin $\mathcal D_p$ | Each record differs from it by a nonnegative $o(1)$ uniformly |

**The sign on each support.** The digit analysis supplies the cost $C_p$. Robin’s criterion and RH give $E_p<C_p$ at every prime $p\ge13$. Since $E_p=\log(d_0/V_p)$, the primorial density satisfies $V_p>d_0e^{-C_p}$ throughout this range.
