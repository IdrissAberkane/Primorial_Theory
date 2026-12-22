# What a missing harmonic cell costs

A prime power can be missing in two ways. A record with largest prime factor $p$ contains no prime above $p$. Even among the integers composed only of primes through $p$, its divisors stop at finite exponents. The first loss of a label and the largest loss of probability need not occur near one another.

There is also a converse question. If the ratio of the divisor sum to the integer is almost a record at that size, how much of the initial harmonic interval must it cover? The answer depends on the accuracy with which the integer approaches the record. At the half-window there is even a distinction at the exact leading threshold.

## One experiment on two scales

Let $R(n)=\sigma(n)/n$, $\tau_n=\log\log n$ for $n\ge3$, and $c=e^{-\gamma}$. Use natural logarithms. Write $H_0=0$ and $H_d=\sum_{i=1}^d1/i$. Spread a positive integer label $d$ over its harmonic cell by taking
$$
 W(d,U)=H_{d-1}+U/d,\qquad 0\le U<1,
$$
where $U$ is independent and uniform. For the [projective divisor law](#ROB.PROP004), the label $D_n$ has mass $1/(dR(n))$ at $d\mid n$. Its distribution function on the normalized line is $G_n(t)=\Pr(W(D_n,U)\le t\tau_n)$.

### HARM.PROP001 · Conditioning the same geometric digits {#HARM.PROP001}

Take $p$ at least as large as every prime dividing $n$, put $\lambda=\log p$ and $\mathcal M_p=\prod_{q\le p}(1-1/q)^{-1}$. On one probability space take independent exponents with
$$
 \Pr(J_q=i)=(1-1/q)q^{-i}\quad(i=0,1,\ldots),\qquad
 Q=\prod_{q\le p}q^{J_q}.
$$
Thus $Q$ gives each $p$-smooth integer $d$ probability $1/(d\mathcal M_p)$. Write $a_q=v_q(n)$ including zeros. The condition $Q\mid n$ has probability
$$
 B_p(n)=\prod_{q\le p}(1-q^{-a_q-1})=R(n)/\mathcal M_p .
$$
Conditioning on it gives $D_n$. When $p\ge5$ is the $k$th odd prime, the [variation and waiting probability](#CH27.COR013) satisfy
$$
 \omega_F(1/M_k)=\Pr(\tau_0>k)=2/\mathcal M_p,\qquad M_k=p\#/2 .
$$
Here the subscript of $\omega_F$ denotes the code map of Chapter 27. The waiting probability uses the odd-prime reading in that chapter. Combining the formulas gives the exact comparison
$$
 \frac{\Pr(\tau_0>k)}{2cB_p(n)/\tau_n}
 =\frac{\tau_n}{cR(n)}
 =\frac{G_n(t)}{ct}
$$
for $t>0$ whenever all cells below $t\tau_n$ are occupied, allowing a missing cell to **start** at the cut. For a general cut add the missing length divided by $R(n)$ to $G_n(t)$ before taking this ratio, by [CH26.PROP005](#CH26.PROP005). At $n>5040$ the strict Robin comparison requires the resulting ratio to exceed one. Raising $p$ adds equal factors to the numerator and denominator of the first quotient.

More generally, impose any subset of the exponent caps $J_q\le a_q$. If the event has probability $1-\delta$, the total variation from the unrestricted law equals $\delta$ and the divergence of the conditioned law from the unrestricted one equals $-\log(1-\delta)$. Both statements hold on labels and on their harmonic cells on **one common scale**. At a raw cut $s$, let $A(s)$ be the unrestricted distribution function, $C(s)$ the conditioned one and $E(s)$ the distribution function conditional on failure, when $\delta>0$. Then
$$
 \boxed{\quad 0\le C(s)-A(s)=\delta\big(C(s)-E(s)\big)\le\delta.\quad}
$$

**Proof.** Multiply the geometric probabilities and divide the allowed masses by their sum. The odd-prime product has omitted the factor $1/2$ at two. Each occupied harmonic cell has density $1/R(n)$ under the full cap condition, proving the comparison. For any partial condition the successful labels form a set of unrestricted mass $1-\delta$. Its union of cells has that same mass, and on it the density is multiplied by $1/(1-\delta)$. This proves both distance statements. The equality at a cut follows by splitting over success and failure. For the sign, the conditioned exponents remain independent. Draw each by inverting its distribution function at the same uniform coordinate as before conditioning. Truncation can only decrease each exponent. Use the same $U$ since $W(d,U)$ is increasing in $d$. $\square$

For $n=10080$ and $p=7$, $B_p(n)=156/175$ by [CH27.COR007](#CH27.COR007). The harmonic law loses $19/175$ in total variation on imposing the caps. At the half-window the lost labels occur entirely beyond the cut. The increase of the distribution function is therefore exactly $(19/175)G_n(1/2)$. Dividing the increase by the total variation gives about $0.284768$, the [occupied mass](#ROB.PROP002) itself.

## Read two answers on the same integer {#harmonic-swap}

At $10080$ we can make two yes rates exactly equal. Exchange the positions of the answers. No observer of that pair can tell the difference. Now show the observer one more bit, the divisibility of the sampled integer by three. The very same exchange moves more than two fifths of the probability.

### HARM.THM007 · Which prime reveals the exchange? {#HARM.THM007}

Keep the [geometric experiment](#HARM.PROP001) and a covering prime $p\ge5$. It can be run on independent Haar digits. Read $J_q$ as the number of initial zero digits on axis $q$. The two arithmetic tests need only a single uniform address modulo $n\cdot p\#$. On the event $Q\mid n$, the greatest common divisor of the address and that modulus equals $Q$. The two reports below use the same address. Multiplication by units preserves each valuation. For $0<h\le1$ compare the two reports
$$
 X=\mathbf{1}_{Q\text{ is a power of two}},\qquad
 Y=\mathbf{1}_{Q\mid n}\,\mathbf{1}_{U<h},
$$
including $1$ as a power of two and using a fresh independent uniform $U$ on $[0,1)$. Thus $X$ is [still waiting for the first odd zero](#CH27.COR013). The parameter $h$ sets the fraction of passes reported by the second test. For a finite CRT count a rational $h$ needs only an extra uniform finite draw.

Retain the trials giving at least one yes. Put
$$
 u=1-2^{-v_2(n)-1},\qquad r=hR(n)/2,\qquad a=hu,\qquad Z=1+r-a.
$$
The retained law on $10,01,11$ is
$$
 \frac1Z(1-a,\ r-a,\ a).
$$
Hence $P(10)-P(01)=(1-r)/Z$ and the total variation under exchange is its absolute value. With $n>5040$ choose $h=2e^{-\gamma}/\tau_n$, which is in $(0,1)$. Then
$$
 r=e^{F(n)-\gamma},\qquad
 \boxed{F(n)<\gamma\quad\Longleftrightarrow\quad P(10)>P(01).}
$$
This is a directional test. At exact exchangeability the strict comparison already fails.

Let $S$ be any subset of the odd primes through $p$ and keep their divisibility indicators for $Q$ alongside the pair. Exchange only $X,Y$. For $R_S=\prod_{q\in S}R_q(v_q(n))$, the resulting distance is
$$
 \boxed{d_S=\frac{\lvert1-r/R_S\rvert+r-r/R_S}{Z}.}
$$
One bit telling if **any** of those primes divides $Q$ gives exactly the same distance. At any fixed number of revealed odd primes on a record, taking the smallest ones maximizes it.

**Proof.** Write $w=2/\mathcal M_p$. The three probabilities of $X=1$, $Y=1$ and both are $w,wr,wa$. In the intersection all odd exponents vanish and the binary cap succeeds with probability $u$. This proves the law and the sign by [the divisor identity](#CH27.THM008). A new absent prime multiplies these three masses by the same factor $1-1/q$. It can turn both answers off, and cannot change the retained law.

Partition by the revealed indicators. Within each part, the exchange fixes both constant words. The displacement equals the absolute difference of the two one-sided masses. Only the part with all revealed exponents zero allows $X=1$. In that part $Y=1$ has unconditioned mass $wr/R_S$ by deleting those local sums. Every remaining part contributes with the same sign. Sum and divide by $wZ$. The answer increases weakly with $R_S$. On a record the [ordered exponents](#ROB.LEM002) make the local sums decrease with the prime. ∎

### HARM.COR002 · A visible defect at a vanishing margin {#HARM.COR002}

With the Robin choice of $h$, along records with largest prime $p$ tending to infinity,
$$
 d_S=1-\prod_{q\in S}(1-1/q)+o(1)
$$
**uniformly over all** $S$, including sets chosen after inspecting the record. The empty set gives a vanishing distance, three alone gives a limit of $1/3$, and revealing all odd primes gives a limit of one.

**Proof.** By [the two record costs](#ROB.THM002), $r\to1$, $a\to0$, $Z\to2$ and $T\to0$. Use $R_S\ge1$ in the distance formula. Replacing $1/R_S$ by the product in the statement costs at most $e^T-1$ for every subset by the geometric factors. The product over all odd primes tends to zero by Mertens' theorem. ∎

### HARM.LEM002 · The exact signed cost when two no answers are excluded {#HARM.LEM002}

Hide the prime indicators. Shuffle the two retained reports by a fair coin. Write $b=P(11)$ and $z=(1-b)/2$. The shuffled law has weights $z,z,b$ on $10,01,11$. For $0\le b\le1$ its least negative mass in a [signed mixture of independent repetitions](#FTR.LEM001) is
$$
 N(b)=
 \begin{cases}
 1-2b&0\le b\le1/3,\\
 z^2/b&1/3\le b\le1 .
 \end{cases}
$$
A positive exchangeable extension to length $k\ge2$ exists exactly when $kz\le1$.

**Proof.** In any such extension no two positions can both be zero. The expected number of zeros is $kz$. Conversely use one uniformly placed zero with probability $kz$ and all ones otherwise. This also explains the [pair criterion](#SCAN.LEM001) at this boundary.

Let $t$ denote the yes probability in the independent model. Its disagreement probability $2t(1-t)$ cannot exceed $1/2$. Producing disagreement $1-b$ therefore needs negative mass at least $1-2b$. Use weight $2(1-b)$ at $1/2$, subtract $(1-b)/2$ at zero and $(1-3b)/2$ at one. This realizes the first branch, including its endpoint.

For $b\ge1/3$ take $t_*=b/(b+z)\ge1/2$. The polynomial $(1-t/t_*)^2$ takes values in $[0,1]$. Its integral is forced by the first two moments $b+z,b$ to be $-z^2/b$. This lower bound is attained by weight $(b+z)^2/b$ at $t_*$ and weight $-z^2/b$ at zero. ∎

### HARM.THM008 · Robin's sign after a fair shuffle {#HARM.THM008}

The shuffle erases the order. The price of extending the retained pair still decides the sign. Use the Robin choice of $h$ and let
$$
 b=\frac{a}{1+r-a},\qquad b_0=\frac{a}{2-a}.
$$
The comparison price $N(b_0)$ requires just the size and binary exponent of $n$. For every $n>5040$,
$$
 \boxed{F(n)<\gamma\quad\Longleftrightarrow\quad N(b)<N(b_0).}
$$
On records tending to infinity, only length two is eventually possible. With $m=\gamma-F(n)$, the signed difference satisfies
$$
 N(b_0)-N(b)=(e^{-\gamma}+o(1))\frac{m}{\log p}.
$$
Thus the discrepancy can be smaller by an entire logarithm even though the comparison is exact.

**Proof.** The function in [the signed cost lemma](#HARM.LEM002) is strictly decreasing. At fixed $a>0$, $b>b_0$ exactly when $r<1$, giving the equivalence by [the exchange test](#HARM.THM007). The benchmark holds $a$ fixed. Changing the retention rate to make the two actual frequencies equal would change $a$ as well.

On records $m\to0$, $\tau_n\sim\log p$ by [the two costs](#ROB.THM002) and $u\to1$ by [the column bound](#ROB.LEM003). Thus $a\sim2e^{-\gamma}/\log p$ and both arguments eventually lie on the linear branch. Also $z\to1/2$, excluding a third position. Subtract the two linear expressions to obtain
$$
 N(b_0)-N(b)=\frac{2a(1-e^{-m})}{(1+e^{-m}-a)(2-a)}.
$$
The expansion follows, including equality at zero. This transfers the [scaled margin on records](#ROB.COR003). The identity alone supplies no independent lower bound. ∎

### HARM.THM009 · Four positions recover the sign at every integer {#HARM.THM009}

How much of the infinite mixture do we need to see the sign? Fix the same shuffled pair. Let $N_k(b)$ be the minimum total negative mass of a **signed exchangeable law on $k$ bits** whose first pair has the given distribution. Here the atoms are finite words. At three and four positions the answers are
$$
 N_3(b)=\max\{0,(1-3b)/2\},\qquad
 N_4(b)=\max\{N_3(b),(1-2b)/3\}.
$$
Four is the least fixed length for which the strict comparison
$$
 \boxed{N_k(b)<N_k(b_0)\quad\Longleftrightarrow\quad F(n)<\gamma}
$$
holds for **every** $n>5040$ with the Robin rate. This equivalence gives a finite test at each integer. The assertion that its left side always holds is equivalent to RH by [Robin’s criterion](#robin).

**Proof.** Write $I$ for the number of zeros and $v=k(1-b)/2$. Exchangeability makes each word with the same $I$ equally weighted, even for signed laws. Specifying the pair is equivalent to total mass one and
$$
 \mathbb E I=\mathbb E I^2=v,
$$
since the probability of two zeros is zero. When $v\le1$ place weights $1-v,v$ at $0,1$. For $v>1$ a function of $I$ taking values in $[0,1]$ has signed expectation between $-N$ and $1+N$ if the negative mass is $N$.

* At three, $I(3-I)/2$ gives the lower bound $v-1$. Put masses $3-2v,3(v-1),1-v$ at $1,2,3$.
* At four, $(I-1)(I-2)/6$ gives $(v-1)/3$ and $I(4-I)/4$ gives $3v/4-1$. For $1<v\le8/5$ put masses $(8-5v)/3,2(v-1),-(v-1)/3$ at $1,2,4$. For $8/5\le v\le2$ use $1-5v/8,3v/4,-v/8$ at $0,2,4$.

Each list satisfies both moment equations and attains the larger applicable lower bound. This proves the formulas. For $n>5040$ we have $\tau_n>2$, $e^{-\gamma}<2/3$, so $a\le h<2/3$ and $b_0<1/2$. The four-position cost decreases strictly up to $1/2$ and then vanishes. Apply [the comparison after shuffling](#HARM.THM008).

Two positions cost zero throughout. At [the binary example](#CH27.THM008) $8192=2^{13}$, $r=a$ and $b=a$. Here $1/2<a<1$ since $u=1-2^{-14}$, $2.19<\log\log8192<2.20$ and $0.56<e^{-\gamma}<0.57$. Thus $r<1$, yet $b>b_0>1/3$. Both three-position costs vanish. ∎

On large records the two finite costs agree and their difference between benchmark and observation is exactly three quarters of the corresponding difference for $N$. Both finite costs use their common linear branch once $b,b_0<1/5$.

### HARM.EX001 · A tie broken by one bit at 10080 {#HARM.EX001}

At seven use $n=10080=2^5 3^2\cdot5\cdot7$. Before thinning and before discarding $00$, the counts on $00,10,01,11$ are proportional to $71,5,309,315$, with sum 700. For instance $w=16/35$ and $u=63/64$, giving $wa=315/700$ at $h=1$. In the actual CRT count multiply all four integers by $3024$.

Set $h=20/39$ for a tie. After conditioning the weights on $10,01,11$ are $103,103,105$ out of 311. Keeping the ternary flag gives $R_S=13/9$. In the $01$ column exactly 64 of the 103 units have this flag. The other 39 remain opposite all 103 units of $10$. The equal totals conceal a distance of $(64+64)/311$. Keeping all odd flags gives $206/311$. With the flags erased this pair extends to three positions since $3\cdot103=309\le311$. A fourth is impossible. The least signed negative mass is $103^2/(311\cdot105)$.

![At 10080 the two unequal answers each have weight 103 out of 311. Recording divisibility by three splits the second into 39 and 64 and gives a swap distance of 128 out of 311.](../Figures/robin-exchange.svg)

Use the actual Robin rate $h\simeq0.505548$ instead. Now $10$ leads $01$ by about $0.009529$ after conditioning. Revealing three brings the exchange distance to about $0.417183$. The [rational bounds at this integer](#CH27.COR007) imply $0.50554<h<0.50556$. Thus $4a>1+r$ and $2a<1$, giving $b>1/3>b_0$. Here three positions already certify the sign. The [cost of changing the waiting law](#LOGICFLOW.PROP002) keeps the threshold fixed. Here the two readings come from the same draw.

<!-- robin-exchange-lab -->

## The labels discarded at each height

From now until the size-budget calculation let $n$ run through superabundant records and $p$ be its largest prime factor. Fix an integer $j\ge2$ independently of $p$. Keep only the caps at primes with $a_q\ge j-1$. Write $\delta_j$ for their failure probability, $C_j,E_j$ for their two conditional distributions and
$$
 x_j=\max\{q:a_q\ge j\},\qquad
 \sigma=\frac{j-1}{j},\qquad b=\log(x_j^j/p).
$$
We work far enough along the records for $x_j$ to exist. Here $\sigma$ without an argument denotes an exponent. By [ROB.THM001](#ROB.THM001), $b\to\log j$. The case $j=2$ keeps **all** the caps and $C_2(s)=G_n(s/\tau_n)$.

Write $H(t)$ for the limiting distribution in [CH26.LEM008](#CH26.LEM008), distinguished from $H_d$ by its argument. Its density on $t\ge0$ is $c\rho(t)$, where $\rho$ is the Dickman function. Put $H(t)=0$ for negative $t$.

### HARM.THM001 · The law of a lost label {#HARM.THM001}

For every fixed $j\ge2$,
$$
 \delta_j\sim\frac{j^{1/j}}{j-1}\frac{p^{-\sigma}}{\lambda},
 \qquad
 \sup_{t\in\mathbb R}
 \left|\frac{C_j(\lambda t)-A(\lambda t)}{\delta_j}
       -H(t)+H(t-1)\right|\longrightarrow0.
$$
Thus a single initial interval can recover asymptotically the fraction $c$ of the full variation. Every maximizing cut $s$ satisfies $s/\lambda\to1$.

**Proof.** Write $x_1=p$. Primes in $(x_j,x_{j-1}]$ have forbidden power $q^j$ by the ordering of exponents. At $q\le x_j$ the forbidden power has exponent at least $j+1$ and exceeds $p/2$ by [ROB.LEM003](#ROB.LEM003). The total failure probability at those smaller primes is
$$
 \ll p^{-1}p^{1/(j+1)}+\sum_{m>p^{1/(j+1)}}m^{-j-1}
 \ll_j p^{-j/(j+1)}.
$$
Extending $\sum_{x_j<q\le x_{j-1}}q^{-j}$ to all primes above $x_j$ costs $O_j(p^{-1})$. Distinct failures are independent, so replacing their union by a sum costs at most half the square of the sum of their probabilities. Put
$$
 T_j(v)=\sum_{q>v,\ q\ \mathrm{prime}}q^{-j}.
$$
Partial summation of the prime number theorem gives $T_j(v)\sim v^{1-j}/((j-1)\log v)$. The errors above show, for some $\eta_j>0$,
$$
 \delta_j=T_j(x_j)\big(1+O_j(p^{-\eta_j})\big).
$$
Substitution of $x_j^j\sim jp$ gives the leading constant.

Conditional on $q^j\mid Q$, the law of $Q$ is that of $q^j Q'$ for an independent copy $Q'$, by the geometric probabilities. For any event the preceding error bounds also control its intersection with failure. Thus the failed law can be replaced, at total variation cost $O_j(p^{-\eta_j})$, by choosing $q>x_j$ with probabilities $q^{-j}/T_j(x_j)$ and forming $q^jQ'$ with the same independent spreading coordinate. The extra primes beyond $x_{j-1}$ are only part of this approximation.

In this mixture $\log(q^j)/\lambda\to1$ in probability by the tail estimate for $T_j$. Also $0\le W(d,U)-\log d\le1$. By [CH26.LEM009](#CH26.LEM009) and [CH26.THM008](#CH26.THM008), or their coupling, $W(Q',U)/\lambda$ has limiting distribution $H$. Adding the shift shows $E_j(\lambda t)\to H(t-1)$. The law $C_j(\lambda t)$ tends to $H(t)$ since its change from $A$ is at most $\delta_j\to0$. These limits are uniform since the limiting distribution functions are continuous, by partition into finitely many intervals of small limiting mass. Apply [HARM.PROP001](#HARM.PROP001).

The function $H(t)-H(t-1)$ increases strictly from zero to $c$ on $[0,1]$ and decreases strictly thereafter, since $\rho$ is positive and strictly decreasing above one by [CH26.THM009](#CH26.THM009) and [CH26.COR006](#CH26.COR006). It vanishes at both infinities. This proves the assertion about maxima. $\square$

The restriction to a common scale matters here. Replacing $\tau_n$ by $\lambda$ in just one member of a difference can introduce an error larger than $\delta_j$. In the formulas below the two laws are always compared at the **same raw cut**.

### HARM.LEM001 · Resolving the first missing multiples {#HARM.LEM001}

Move the raw cut to $s=\lambda+y$ with $0\le y\le\lambda/2$. Define
$$
 Z=e^{y-b-\gamma},\qquad
 J_0(Z)=\sum_{m\le Z}\frac{1-(m/Z)^\sigma}{m},
 \qquad
 J_1(Z)=\sum_{m\le Z}\frac{(m/Z)^\sigma\log(Z/m)}m .
$$
An empty sum is zero. Uniformly on this range,
$$
 E_j(\lambda+y)=\frac{c}{\lambda}
 \left(J_0(Z)+\frac{J_1(Z)}{\lambda}
                 +O_j(\lambda^{-2})\right).
$$
For instance, on $1<Z<2$ only $m=1$ contributes. At height two, increasing the label cutoff from $x_2^2$ to $3x_2^2/2$ gives leading failed mass $c(1-\sqrt{2/3})/\lambda$ **conditional on failure**.

**Proof.** Use the mixture in [HARM.THM001](#HARM.THM001). Replace the fractional cut by the convention $\log d+\gamma\le\lambda+y$. These two conventions differ only at the cell meeting the cut, by $H_{d-1}<\log d+\gamma<H_d$. Under the original failed law any such cell has probability at most $1/(d\mathcal M_p\delta_j)$ and $d\ge\exp(\lambda+y-1)$. Thus the replacement costs less than any fixed inverse logarithmic power, including the mixture error.

For a cofactor $m=Q'$ the enlarged label $m q^j$ meets the new cut just when $q\le x_j(Z/m)^{1/j}$. Only $m\le Z$ matter, and all are $p$-smooth since $Z=O_j(\sqrt p)$. Up to the preceding errors we obtain
$$
 \mathcal M_p E_j(\lambda+y)
 =\sum_{m\le Z}\frac1m
 \left(1-\frac{T_j(x_j(Z/m)^{1/j})}{T_j(x_j)}\right).
$$

For $v\ge x_j$ the prime number theorem with the remainder used in [CH26.LEM009](#CH26.LEM009) gives
$$
 T_j(v)=\int_v^\infty\frac{du}{u^j\log u}
              +O_{A,j}\big(v^{1-j}(\log v)^{-A}\big)
$$
for every fixed $A$, by partial summation. Write $a=j\log x_j=\lambda+b$ and $t=\log(Z/m)$. Substituting $u=x_j e^{(t+h)/j}$ into the integral for the numerator gives
$$
 x_j^{1-j}e^{-\sigma t}
       \int_0^\infty\frac{e^{-\sigma h}}{a+t+h}\,dh .
$$
Divide by the expression at $t=0$. Expanding $a/(a+t+h)$ as $1-(t+h)/a$ with remainder bounded by $(t+h)^2/a^2$ gives the ratio
$$
 e^{-\sigma t}\left(1-\frac t\lambda
             +O_j\!\left(\frac{1+t^2}{\lambda^2}\right)\right).
$$
The weighted sum of the errors stays of order $\lambda^{-2}$ since
$\sum_{m\le Z}m^{-1}(m/Z)^\sigma(1+\log^2(Z/m))=O_j(1)$. Indeed group $m$ by $h\le\log(Z/m)<h+1$ for integers $h\ge0$. Each group has bounded harmonic length and the resulting series converges. Finally $\mathcal M_p^{-1}=c\lambda^{-1}(1+O_A(\lambda^{-A}))$ and $J_0(Z)=O(1+\lambda)$. This proves the expansion. $\square$

### HARM.THM002 · The optimal interval grows past the first missing power {#HARM.THM002}

For $0<\sigma<1$ define the positive constant
$$
 L_\sigma=\sum_{m\ge1}
 \left(\int_{m-1}^m u^{\sigma-1}\,du-m^{\sigma-1}\right).
$$
At the fixed height $j$, let $y_*$ be the unique positive solution of
$$
 y_*=\sigma\lambda L_\sigma e^{\sigma(b+\gamma-y_*)}.
$$
Every raw cut maximizing $C_j(s)-A(s)$ satisfies
$$
 \boxed{\quad s=\lambda+y_*+o(1),\qquad
 y_*=b+\gamma+
 \frac{\log\lambda-\log\log\lambda+\log(\sigma^2L_\sigma)}{\sigma}+o(1).\quad}
$$
In particular the label at this cut, with either adjacent label allowed at a boundary, is asymptotic to
$$
 jp\left(\frac{\sigma^2 L_\sigma\log p}{\log\log p}\right)^{1/\sigma}.
$$
At height two the first missing supported label is asymptotic to $2p$ by [ROB.COR002](#ROB.COR002). The best cut for seeing the effect of those caps goes farther by a factor asymptotic to $(L_{1/2}\log p/(4\log\log p))^2$.

For the height of the maximum, retain the actual $b$ and $y_*$ in the following formula. Use the function $\Phi$ and constant $a_\infty$ from [CH26.THM010](#CH26.THM010) and [CH26.COR006](#CH26.COR006), namely
$$
 \Phi(y)=\tfrac12(y_+)^2-\sum_{m\ge1}\frac{(y-\gamma-\log m)_+}{m},
 \qquad a_\infty=\lim_{y\to\infty}\Phi(y).
$$
Then
$$
 \frac{\max_s(C_j(s)-A(s))}{c\delta_j}
 =1+\frac{b+1/\sigma}{\lambda}
 -\frac{y_*^2/2+y_*/\sigma+1/\sigma^2-a_\infty+o(1)}{\lambda^2}.
$$

**Proof.** Put $\beta(z)=(1+z)\log(1+z)-z$. The centered comparison of [CH26.THM010](#CH26.THM010) at $t=1+y/\lambda$, uniformly for $0\le y\le\lambda/2$, yields
$$
 \frac{C_j(\lambda+y)}c
 =1+\frac y\lambda-\beta(y/\lambda)
   +\frac{\Phi(y)}{\lambda^2(1+y/\lambda)}+O_j(\lambda^{-3}).
$$
Indeed the limiting density divided by $c$ is $1-\log t$ on $[1,2]$, and the factor $\rho(t-1)$ in the correction equals one. At this step only, the comparison to the limiting law needs just inverse logarithmic precision. Replacing $G_n(t)$ first by $A(\lambda t)$ costs $O_A(\lambda^{-A})$ by [CH26.LEM009](#CH26.LEM009), and then passing to $C_j$ costs at most $\delta_j$. Neither error has to be divided by $\delta_j$ because the exact difference divided by $\delta_j$ is $C_j-E_j$.

For $Z=e^{y-b-\gamma}$ write
$$
 D_b(y)=b+1/\sigma-y+J_0(Z).
$$
This is positive and strictly decreasing to zero. Indeed where the derivative exists,
$$
 \frac{d}{dy}J_0(Z)=\sigma Z^{-\sigma}\sum_{m\le Z}m^{\sigma-1}<1
$$
by comparison with the integral from zero to $Z$, and the joining terms at integers are zero. The defining series for $L_\sigma$ has positive terms of order $O_\sigma(m^{\sigma-2})$ after the first. Its tail estimate gives
$$
 \sum_{m\le Z}m^{\sigma-1}
 =Z^\sigma/\sigma-L_\sigma+O_\sigma(Z^{\sigma-1}).
$$
Together with $H_{\lfloor Z\rfloor}=\log Z+\gamma+O(1/Z)$ this gives
$$
 D_b(y)=L_\sigma e^{\sigma(b+\gamma-y)}+O_j(e^{-y})\quad(y\to\infty).
$$
Also $J_1(Z)$ tends to $1/\sigma^2$. It is a right-endpoint sum of mesh $1/Z$ for the decreasing integrable function $u^{\sigma-1}\log(1/u)$ on $(0,1]$. The part near zero is bounded by the corresponding integral.

Now maximize the discrepancy by minimizing
$$
 \begin{aligned}
 \mathcal L(y)
 &=\lambda^2\left(1+\frac{b+1/\sigma}{\lambda}
        -\frac{C_j(\lambda+y)-A(\lambda+y)}{c\delta_j}\right)\\
 &=\lambda D_b(y)+\lambda^2\beta(y/\lambda)
    +J_1(Z)-\frac{\Phi(y)}{1+y/\lambda}+O_j(\lambda^{-1}),
 \end{aligned}
$$
where the expansion on the second line uses [HARM.LEM001](#HARM.LEM001). A maximum exists by continuity and decay of the difference at both ends. By [HARM.THM001](#HARM.THM001) every maximizing $y$ is $o(\lambda)$. No $y\le0$ can improve on the cut $y=0$, since the first failed label is larger than $p$ eventually by [ROB.COR002](#ROB.COR002) and $H_p>\lambda$. At zero $\mathcal L(0)$ has order $\lambda$.

The equation for $y_*$ has one solution by monotonicity. Taking logs gives first $y_*\sim(\log\lambda)/\sigma$, then the more precise expression in the statement. Here $\mathcal L(y_*)=O_j((\log\lambda)^2)$, proving that maximizing cuts have $y>0$. At any of them, since $\beta(z)\gg z^2$ for $0\le z\le1/2$ and $\Phi$ is bounded, we have
$$
 y=O_j(\log\lambda),\qquad
 D_b(y)\ll_j(\log\lambda)^2/\lambda .
$$
Thus $y\to\infty$ and $e^{-\sigma y}\ll_j(\log\lambda)^2/\lambda$. Since $\sigma<1$, this implies $\lambda e^{-y}=o(1)$. The same bounds hold at $y_*$. At all these points we can consequently write
$$
 \mathcal L(y)=
 \lambda L_\sigma e^{\sigma(b+\gamma-y)}+\frac{y^2}2
   +\frac1{\sigma^2}-a_\infty+o(1).
$$
The first two terms have second derivative at least one and derivative zero at $y_*$. Comparison with $y_*$ forces $(y-y_*)^2/2=o(1)$. Substitution gives the stated maximum, and a label at the cut is asymptotic to $\exp(s-\gamma)$ by harmonic summation. $\square$

The maximizing cut here measures the discrepancy created by **finite digit caps** relative to the unrestricted smooth law. For comparison with the continuous Dickman distribution, [CH26.COR006](#CH26.COR006) locates the largest discrepancy near label $p$. That comparison includes the loss of primes above $p$.

## The converse problem at a size budget

Let $S>1$ be a budget in natural logarithms and $\ell=\log S$. The largest allowed integer is $\lfloor e^S\rfloor$. Set
$$
 B(S)=\max_{1\le n\le e^S}\log R(n),\qquad
 e_S(n)=B(S)-\log R(n)\quad(n\le e^S).
$$
A near-record at tolerance $\epsilon$ has $e_S(n)\le\epsilon$. Ties are allowed. For the earliest maximizer $m$ and any $n$ in the budget, the [common endpoint identity](#CH27.THM008) gives
$$
 e_S(n)=\log\frac{B_p(m)}{B_p(n)}
$$
on taking any prime $p\ge5$ covering both supports. This compares two acceptance probabilities. The corresponding events need not be nested.

When $m,n>5040$ the strict margin of $n$ is
$$
 \gamma-F(n)=\gamma-F(m)+e_S(n)+
                     \log\frac{\tau_n}{\tau_m},
 \qquad F(n)=\log R(n)-\log\tau_n .
$$
In particular for $m\le n$ a positive margin at $m$ transfers to $n$. An almost maximal $R$ alone does not determine the sign, because the size term also matters. The following calculations price defects in the initial interval of the harmonic reading.

### HARM.THM003 · An additive price for prescribed omissions {#HARM.THM003}

Take a set $\mathcal D$ of prime powers $q^e$, $e\ge1$, with at most one per prime. Require every $d\in\mathcal D$ to **fail** to divide $n$. Write $P_S(\mathcal D)$ for the least attainable $e_S(n)$ under these requirements. Use the fractional digit list of [RECORD.THM001](#RECORD.THM001). In decreasing order of
$$
 \frac{g(q,i)}{\log q},\qquad
 g(q,i)=\log\frac{1-q^{-i-1}}{1-q^{-i}},
$$
buy the longest whole prefix within $S$, breaking ties arbitrarily. Write $1/D$ for the rate of the next digit. Here $D$ denotes an inverse rate, distinct from the label $D_n$ above. Define
$$
 L_S(q^e)=\sum_{i\ge e}\left(g(q,i)-\frac{\log q}{D}\right)_+ .
$$
Only finitely many summands are positive. For any fixed $A,B>0$, uniformly for $|\mathcal D|\le\ell^B$,
$$
 \boxed{\quad P_S(\mathcal D)
 =\sum_{d\in\mathcal D}L_S(d)
             +O_{A,B}\!\left(\frac1{D\ell^A}\right),\qquad
 D=S\ell\big(1+O_A(\ell^{-A})\big).\quad}
$$
A witness achieving the stated precision can be taken with $0\le S-\log n=O_{A,B}(\ell^{-A})$.

**Proof.** Write $U(S)$ for the fractional optimum. If $I$ is the whole prefix and $J$ the digit set of an integer $n$ in budget, the difference identity in [RECORD.THM001](#RECORD.THM001) gives
$$
 D(U(S)-\log R(n))=S-\log n+
    \sum_{(q,i)\in I\triangle J}|Dg(q,i)-\log q|.
$$
Every forbidden digit in the prefix contributes its entire positive mismatch. Since $U(S)-B(S)=O_A(1/(D\ell^A))$, this proves the required lower bound.

For the precision of the rate let $y\log y=D$, $v=\log y$. We have $D\sim S\ell$ by the same theorem. At height one the inverse rate is $q\log q(1+O(1/q))$. Thus for every fixed $A$ the cutoff lies between $y(1-v^{-A})$ and $y(1+v^{-A})$ up to the nearest primes, by monotonicity and the prime estimate of [CH26.LEM009](#CH26.LEM009). Its log expense is $y+O_A(y/v^A)$ by that estimate with additional powers to spare. Higher digits in the prefix have $q^i\log q\le D$ by $g(q,i)\le q^{-i}$. They cost altogether $O(\sqrt D\log D)$, counting even all possible integer bases. The unspent amount is $O(\log D)$ by the same bound at the next digit. Hence $S=y+O_A(y/v^A)$ for every $A$, which proves the rate formula.

For the upper bound remove from the whole prefix the forbidden digits and every digit above them in their columns. This incurs exactly $D\sum L_S(d)$ in mismatches, including zero-cost ties. Each affected column releases at most $\log(D/\log2)$ in log size. The remaining room is $O_B(\ell^{B+1})$.

We justify that this larger amount can still be spent to the required precision. The construction in the proof of [RECORD.THM001](#RECORD.THM001) offers the following operations on fresh prime bases. For any fixed positive integer $a$, one operation increases log size by an amount comparable with $v^{-a-1}$ and costs $O_a(v^{-2a-9})$ in the mismatch sum. It changes a bounded number of columns by one digit each, respecting the order of digits in each. Indeed the finite difference there uses heights from $\lfloor v^{1/4}\rfloor$ through $\lfloor v^{1/4}\rfloor+4a+7$ with log-radius displacements $O(v^{-2a-10})$. Each mismatched digit costs $O_a(v\cdot v^{-2a-10})$ and the displacements are negligible compared with the positive finite difference. Every required prime band contains more than any fixed power of $v$ usable primes. Omitting all prescribed bases and every previously used base therefore allows any fixed polynomial number of repetitions.

Take $a>A+B+3$. While the room is at least a fixed upper bound $C_a v^{-a-1}$ for one operation, perform another. At most $O_{a,B}(v^{A_0})$ operations suffice, where $A_0=B+a+2$. The remaining room and the added mismatch sum are both $O_{A,B}(\ell^{-A})$, since $v\sim\ell$. The difference identity proves the assertion. $\square$

The subtraction in $L_S$ accounts for the value of the released space. For fixed $e\ge1$ and moving primes with $q^e/S\to\alpha>0$ the price has the simple limit
$$
 S P_S(\{q^e\})\longrightarrow
                 \left(\frac1\alpha-\frac1e\right)_+ .
$$
Indeed $Sg(q,e)\to1/\alpha$ and $S\log q/D\to1/e$, while all higher digits have total gain $O(q^{-e-1})$. At $e=2$ the change occurs at $2S$, in agreement with the square cutoff.

**Small budget.** At $e^S=210$ the unrestricted maximum occurs at $180$ with $R=91/30$. Requiring $4\nmid n$ gives a winner $210$ with $R=96/35$. Requiring $5\nmid n$ gives $168$ with $R=20/7$. Requiring both gives $126$ with $R=52/21$. Thus the three costs are $\log(637/576)$, $\log(637/600)$ and $\log(49/40)$. They are not exactly additive at this budget. Each finite maximum can be checked by adding $d$ to the divisor sum of every multiple of $d$ through $210$ and comparing the resulting ratios by cross multiplication.

### HARM.THM004 · The cheapest way to open the initial interval {#HARM.THM004}

Let $m_n=\min\{d\ge1:d\nmid n\}$ and
$$
 P_S^*(y)=\min_{\substack{n\le e^S\\m_n\le y}} e_S(n)
 \qquad(y\ge2).
$$
Write $v(y)$ for the largest prime power at most $y$ and $l(d)=-\log(1-1/d)$. Uniformly for $2\le y\le S$,
$$
 l(v(y))-\frac{1+o(1)}{S}\ \le\ P_S^*(y)\ \le\ l(v(y)).
$$
For each fixed $0<\alpha<1$ and every fixed $A>0$,
$$
 \boxed{\quad S P_S^*(\alpha S)
 =\frac1\alpha-1-\frac{\log\alpha}{\ell}
              +O_{\alpha,A}(\ell^{-A}).\quad}
$$
At this scale the least expensive omission can be realized by a prime to the indicated precision. A higher prime power of comparable size releases less useful space.

**Proof.** The first nondivisor is a prime power by [CH26.COR004](#CH26.COR004), so minimize the singleton prices in [HARM.THM003](#HARM.THM003) over $d=q^e\le y$. For the exact upper bound start with the record in budget and, if necessary, lower the exponent at $v(y)=q^e$ to $e-1$. The sum of all removed gains is at most $\sum_{i\ge e}g(q,i)=l(q^e)$.

For the lower bound take the least integer $h\ge0$ with $dq^h\ge S\ell$. Then
$$
 L_S(d)\ge l(d)-l(dq^h)-\frac{h\log q}{D}.
$$
Indeed sum the first $h$ terms before taking positive parts. Here $l(dq^h)=O(1/(S\ell))$ and $h\log q\le\log(S\ell/d)+\log q\le\log(S\ell)$. This proves the uniform claim.

At $y=\alpha S$ a prime $q$ immediately below the cutoff satisfies $q=\alpha S(1+O_{\alpha,A}(\ell^{-A}))$ for every $A$ by the prime estimate of [CH26.LEM009](#CH26.LEM009). Only its first digit contributes. Expanding $S(g(q,1)-\log q/D)$ gives the displayed formula, and monotonicity in $q$ proves the lower bound over all prime choices. Prime powers $d\le\alpha S/2$ are more expensive by the uniform estimate. For $e\ge2$ and $\alpha S/2<d\le\alpha S$ the sharper bound $h\log q\le\ell/2+O_\alpha(\log\ell)$ gives $S L_S(d)\ge1/\alpha-1/2-o(1)$. This separates them by a fixed positive amount on the scaled axis. $\square$

### HARM.COR001 · The guaranteed length for a near-record {#HARM.COR001}

For any nonnegative tolerances $\epsilon_S\to0$, consider all integers $3\le n\le e^S$ with $e_S(n)\le\epsilon_S$. Then
$$
 \boxed{\begin{aligned}
 \min m_n&\sim \frac{S}{1+S\epsilon_S},\\
 \ell\min\frac{H_{m_n-1}}{\tau_n}
   &=\log\frac{S}{1+S\epsilon_S}+\gamma+o(1).
 \end{aligned}}
$$
The second minimum measures how far **every** such harmonic distribution remains exactly linear. For example, tolerance $1/(\sqrt S\log S)$ protects unscaled harmonic length $\tfrac12\log S+\log\log S+\gamma+o(1)$.

**Proof.** Put $Y=S/(1+S\epsilon_S)$, so $Y\to\infty$. At $y=(1-\delta)Y$ for fixed $0<\delta<1$, [HARM.THM004](#HARM.THM004) gives $P_S^*(y)\ge1/y-(1+o(1))/S>\epsilon_S$. This proves the lower label bound.

For the reverse inequality pass to subsequences where $S\epsilon_S$ has a limit in $[0,\infty]$. If it diverges, use a prime just below $(1+\delta)Y$. By the prime number theorem its logarithmic price before any reuse of the released space is at most $(1+o(1))/((1+\delta)Y)<\epsilon_S$. The witness of [HARM.THM003](#HARM.THM003) also fits this tolerance. If the limit is $u\in(0,\infty)$, choose $\alpha$ slightly larger than $1/(1+u)$ and smaller than one. The second estimate of [HARM.THM004](#HARM.THM004) gives the desired witness at $\alpha S$. Both constructions have $\log n=S+o(1)$.

When the limit is zero take the earliest maximizer $m$ in the budget. Its largest prime $p$ satisfies $p\sim S$. Indeed $\log m\sim p$ by [ROB.THM002](#ROB.THM002), and multiplying by the next prime would improve the ratio, so $S-\log m=O(\log p)$. Its first nondivisor is asymptotic to $p$ by [ROB.COR002](#ROB.COR002). Taking the adjustable constants to their endpoints proves the first assertion. In all constructions $\tau_n=\ell+o(1)$, while $\tau_n\le\ell$ for every admissible integer. Use $H_{d-1}=\log d+\gamma+O(1/d)$ to obtain the second assertion. $\square$

### HARM.THM005 · When does a fixed cut first lose mass? {#HARM.THM005}

Fix $0<t\le1$. Call an integer $n\ge3$ defective at this cut when $G_n(t)<te^{-F(n)}$, equivalently
$$
 H_{m_n-1}<t\tau_n .
$$
Equality at the endpoint is still safe. Let $J_S(t)$ be the minimum $e_S(n)$ for a defective integer up to $e^S$, using $+\infty$ when there is none. For $0<t<1$,
$$
 J_S(t)\sim e^\gamma S^{-t}.
$$
At $t=1$ the first correction is visible and for every fixed $A>0$,
$$
 S J_S(1)=e^\gamma-1+\frac{\gamma}{\ell}+O_A(\ell^{-A}).
$$
In particular all integers within $(e^\gamma-1)/S$ of the best log ratio eventually have an intact unit cut.

For the half-window the critical tolerance is $e^\gamma/\sqrt S$. At this **exact** tolerance there are arbitrarily large budgets at which every eligible integer has an intact cut, and arbitrarily large budgets at which a defective integer qualifies. The same two outcomes occur at $e^\gamma S^{-t}$ for each $1/3\le t\le1/2$. For $0<t<1/3$ the exact tolerance is eventually safe.

**Proof of the scales.** Insert $\epsilon_S=C S^{-t}$ in [HARM.COR001](#HARM.COR001). For $t<1$ the guaranteed length multiplied by $\ell$ becomes $t\ell+\gamma-\log C+o(1)$. Choose constants $C$ on either side of $e^\gamma$. For $t=1$, a missing label $d$ before the cut satisfies $d\le e^{-\gamma}S+O(1)$ by harmonic summation. The estimate for $P_S^*(\alpha S)$ in [HARM.THM004](#HARM.THM004) is uniform for $\alpha$ in any compact subinterval of $(0,1)$, as the proof shows. It gives the lower bound with $\alpha=e^{-\gamma}+O(1/S)$. For the reverse bound choose a prime just below $e^{-\gamma}S(1-\ell^{-A-2})$ and use the nearly full budget witness from [HARM.THM003](#HARM.THM003). The prime estimate of [CH26.LEM009](#CH26.LEM009) places this prime within relative $O_A(\ell^{-A-2})$ of $e^{-\gamma}S$. The strict shortfall of its cell start below $\ell$ is at least $\ell^{-A-2}$, whereas $\ell-\tau_n=O_A(1/(S\ell^{A+1}))$. Thus its omission produces a defect. Substituting $\log\alpha=-\gamma+O_A(\ell^{-A-2})$ gives the formula.

**The exact tolerance below one.** The comparison at equality uses
$$
 H_{d-1}=\log d+\gamma-\frac1{2d}-\frac1{12d^2}+O(d^{-3}),
 \qquad
 l(d)-\exp(\gamma-H_{d-1})=\frac{1}{8d^3}+O(d^{-4}).
$$
For the first identity subtract consecutive terms of $H_{d-1}-\log d+1/(2d)+1/(12d^2)$. Expanding $\log(1+1/d)$ gives a difference $O(d^{-4})$, and the limit is $\gamma$. For the second, the cubic coefficient in the exponential is $1/12+1/8$ whereas that in $l(d)$ is $1/3$.

If a defect occurs with $d=m_n$, then $\exp(\gamma-H_{d-1})>e^\gamma S^{-t}$ and $d=O(S^t)$. By [HARM.THM004](#HARM.THM004), $e_S(n)\ge l(d)-(1+o(1))/S$. Bounded $d$ already requires a positive cost bounded away from zero. For growing $d$ and $t<1/3$ the positive cubic term dominates $1/S$. This proves safety.

For safe budgets up to $t=1/2$ take any large prime $q$ and $S=(e^\gamma q)^{1/t}$. The tolerance is $1/q$. Since $H_q>\gamma+\log q=t\ell$, a defect requires $d\le q$. But
$$
 l(q)-\frac{1+o(1)}S>\frac1q,
$$
using $e^{-2\gamma}<1/2$ when $t=1/2$.

For defective budgets take a large prime $q$ and set
$$
 t\log S=H_{q-1}+\frac1{100q^2}+q^{-1/t}.
$$
Omit $q$ with the nearly full budget witness. Its cell start still lies strictly below $t\tau_n$ since $S\asymp_t q^{1/t}$ and $\ell-\tau_n=o(1/S)$. When $1/3<t<1$ the difference $l(q)-e^\gamma S^{-t}$ is $O(q^{-3}+q^{-1-1/t})=o(1/S)$. Yet the first digit alone releases $\log q/D\sim t/S$ in the price formula of [HARM.THM003](#HARM.THM003), since its gain exceeds that amount. This proves a defect within tolerance. At $t=1/3$ the difference is $(1/8+1/100+o(1))/q^3$. Now the first three digits all have gains exceeding $\log q/D$, since $g(q,3)\sim q^{-3}$ and $S\sim e^{3\gamma}q^3$. They release $3\log q/D\sim e^{-3\gamma}q^{-3}$, enough because $e^{-3\gamma}>1/8+1/100$. This proves both asserted subsequences. $\square$

At the finite budget $e^S=10080$ the right end of the half-window sits in cell two. A defective integer in budget must therefore be odd. Scanning the divisor sums through $10080$ gives the best odd value at $3465$, with $R=832/385$. Its own cut passes $H_1=1$, so $J_S(1/2)=\log(231/128)$ exactly.

**Tests between one half and one.** For $1/2<t<1$ write $X=e^{-\gamma}S^t$. One can decide the following two cases at the exact tolerance $1/X$. For each fixed $0<\eta<1-t$ and all sufficiently large budgets,
$$
 \begin{aligned}
 v(X+1)\le X-(1+\eta)X^2/S&\ \Longrightarrow\ \text{every eligible cut is intact},\\
 v(X)\ge X-(1-t-\eta)X^2/S&\ \Longrightarrow\ \text{a defective integer qualifies}.
 \end{aligned}
$$
In the first case any first missing power that causes a defect must be at most $X+1$ by harmonic summation. Its reciprocal then exceeds $1/X$ by at least $(1+\eta)/S$, so [HARM.THM004](#HARM.THM004) applies. In the second case put $d=q^e=v(X)$. Then $l(d)\le1/X+(1-t-\eta+o(1))/S$ since $1/X^2=o(1/S)$. All digits $i\ge e$ with $q^i\le S/4$ have $g(q,i)>1/(2q^i)>\log q/D$ for large $S$. Their total released price is at least $\log(S/(4d))/D=(1-t+o(1))/S$. The witness of [HARM.THM003](#HARM.THM003) is within tolerance and its cut passes $H_{d-1}$, since $\ell-\tau_n=o(1/S)$ and $\log d+\gamma-H_{d-1}\sim1/(2d)$. These sufficient tests leave intermediate spacings undecided.

### HARM.THM006 · The transition governed by gaps between prime powers {#HARM.THM006}

Fix $1/2<t<1$. Write $X=e^{-\gamma}S^t$, $a=2-1/t$ and
$$
 \nu=\limsup_{k\to\infty}
       \frac{\log(p_{k+1}-p_k)}{\log p_k},\qquad
 \nu_*=\limsup_{k\to\infty}
       \frac{\log(d_{k+1}-d_k)}{\log d_k},
$$
where $p_k$ lists primes and $d_k$ lists all prime powers, including primes, in increasing order. The exact tolerance $1/X$ has a transition at $t=1/(2-\nu_*)$.

* If $a>\nu_*$ a defective integer qualifies at **every sufficiently large budget**. If $a>\nu$ we have the sharper formula
$$
 J_S(t)=\frac1X-\frac{t+o(1)}S .
$$
* If $a<\nu_*$ both defective and safe budgets occur arbitrarily late. Along some safe budgets $S(J_S(t)-1/X)$ tends to $+\infty$.

We have $\min(\nu,1/2)\le\nu_*\le\nu\le7/12$. In particular the two-term formula holds for $12/17<t<1$. Eventual defects at the exact tolerance for **every** fixed $1/2<t<1$ are equivalent to consecutive prime gaps being $p_k^{o(1)}$. This equivalence leaves the universal assertion open. At $a=\nu_*$ the gap exponent alone gives no classification here.

**Proof.** The relevant spacing is $X^2/S=e^{-\gamma/t}X^a$. First bound the savings from reusing a column. For $d=q^e$ between $X/2$ and $X+1$, the [omission price](#HARM.THM003) satisfies
$$
 l(d)-L_S(d)=\sum_{i\ge e}\min\big(g(q,i),\log q/D\big)
 \le \frac{\log d}D+l(d^2)=\frac{t+o(1)}S.
$$
Use the price $\log q/D$ on the $e$ terms through $2e-1$, then sum the entire gain tail. The last error is small precisely because $2t>1$. Every defect requires a missed $d\le X+1$ by harmonic summation. Smaller $d<X/2$ cost at least $2/X-(1+o(1))/S$ by [the first-label bound](#HARM.THM004). Since $1/(X+1)=1/X+o(1/S)$ this proves the required lower bound for $J_S(t)$.

If $a>\nu$, choose a prime $q$ immediately below or at $X$. Then $X-q=o(X^2/S)$ by the definition of the upper limit. In the first missing digit the gain exceeds the price, and all later gains together are $O(X^{-2})$. Consequently
$$
 L_S(q)=\log(1+1/q)-\log q/D=1/X-(t+o(1))/S
$$
for large $S$. Use the near-full witness from [HARM.THM003](#HARM.THM003). Its cut passes $H_{q-1}$ since $\log q+\gamma-H_{q-1}\sim1/(2q)$ while $\ell-\tau_n=o(1/S)$. This proves the matching upper bound. Even without a gap bound, choosing $X$ itself prime gives defective budgets arbitrarily late.

For $a>\nu_*$ the last power before $X$ is at distance $o(X^2/S)$. The second spacing test of [HARM.THM005](#HARM.THM005) gives the defect. For $a<\nu_*$ take $a<b<\nu_*$. Infinitely many successive powers $d,d'$ have $d'-d>d^b$. Set $X=d+d^b/2$ and choose $S$ accordingly. Every defect must omit a label no later than $d$ since $X+1<d'$. Thus [HARM.THM004](#HARM.THM004) gives
$$
 S(J_S(t)-1/X)\ge S(1/d-1/X)-1-o(1)\longrightarrow+\infty.
$$

Adding powers can only divide prime gaps. Conversely for any $0<b<\min(\nu,1/2)$ infinitely many intervals $(p,p+p^b)$ contain no prime. Each exponent $e\ge2$ accounts for at most one integer power there, since consecutive such powers are separated by at least $\sqrt p$. There are $O(\log p)$ exponents. Some interval of length $\gg p^b/\log p$ therefore misses every prime power. Its preceding prime power is at least $p$ and asymptotic to $p$, so $\nu_*\ge b$. This proves the lower comparison and the equivalence at exponent zero by letting $a$ run over $(0,1)$.

Finally use [Huxley's short-interval prime theorem](#SHORT.THM002) with any fixed exponent $7/12+\delta<1$, $\delta>0$. The total von Mangoldt weight in that interval starting at $p$ is asymptotic to its length. Higher powers contribute $O(\sqrt p\log p)$, so a prime occurs. Let $\delta$ decrease to zero to obtain $\nu\le7/12$. $\square$

The defect measured throughout this section is the loss of a literal stretch of occupied cells. The [strict Robin sign](#CH26.COR007) is a different question. At a defective cut the missing length must be restored before that sign can be read.

## Discrepancy blowout charts for harmonic cuts

| Problem | Window | Reference | Log term | Budget | Required change |
|---|---|---|---|---|---|
| [Read the strict margin on a common endpoint](#chart-harm-shared) | $n>5040$ with covering prime $p\ge5$ | Odd-prime waiting law | Natural log of the ratio | Threshold $2cB_p(n)/\tau_n$ | Ratio $\tau_n/(cR(n))$ |
| [Cost of imposing digit caps](#chart-harm-caps) | One raw harmonic line | Independent geometric digits | Divergence $-\log(1-\delta)$ | Failure probability $\delta$ | TV $\delta$, cut increase between zero and $\delta$ |
| [Half-window after imposing the caps at 10080](#chart-harm-ten) | Primes through seven | Unrestricted smooth law | TV $19/175$ | Cut takes part of cell two | Increase $(19/175)G_n(1/2)$ |
| [How much is lost at each fixed height?](#chart-harm-loss) | Records with largest prime $p$ | Cap only at $a_q\ge j-1$ | $\lambda=\log p$ | Fixed $j\ge2$ | $\delta_j\sim j^{1/j}p^{-(j-1)/j}/((j-1)\lambda)$ |
| [How much variation can a single cut see?](#chart-harm-interval) | Raw cut $\lambda t$ | Conditional versus unrestricted | Fixed height $j$ | TV $\delta_j$ | Maximum increase $\sim e^{-\gamma}\delta_j$ |
| [Which missing multiples contribute?](#chart-harm-cofactor) | Raw cut $\lambda+y$ | Conditional on failure | $0\le y\le\lambda/2$ | $Z=e^{y-b-\gamma}$ | Mass $c(J_0(Z)+J_1(Z)/\lambda+O_j(\lambda^{-2}))/\lambda$ |
| [Best cut for detecting the caps](#chart-harm-peak) | Any fixed height $j\ge2$ | Raw harmonic line | $\sigma=(j-1)/j$ | $b=\log(x_j^j/p)$ | $s=\lambda+y_*+o(1)$ |
| [How far past the first missing square?](#chart-harm-square) | All caps on a record | First supported loss near $2p$ | $\lambda=\log p$ | One initial interval | Best label larger by a factor $\sim(L_{1/2}\lambda/(4\log\lambda))^2$ |
| [Second correction to maximum mass](#chart-harm-height) | Raw cuts over all labels | Maximum divided by $c\delta_j$ | Fixed $j$ | Keep actual $b,y_*$ | Subtract $(y_*^2/2+y_*/\sigma+1/\sigma^2-a_\infty+o(1))/\lambda^2$ from $1+(b+1/\sigma)/\lambda$ |
| [Price of prescribed missing powers](#chart-harm-prescribed) | $\log n\le S$ | Best log ratio | $\ell=\log S$ | At most $\ell^B$ distinct prime columns | $\sum L_S(d)+O_{A,B}(1/(D\ell^A))$ |
| [Omit one power of specified height](#chart-harm-one) | $q^e/S\to\alpha>0$ | Fixed $e$ | Loss of log ratio | One forbidden digit and its successors | Scaled price tends to $(1/\alpha-1/e)_+$ |
| [Are two exact finite omission prices additive?](#chart-harm-budget) | $e^S=210$ | Best ratio $91/30$ | Natural logs | Require both 4 and 5 missing | Joint cost $\log(49/40)$ |
| [Earliest missing label within a tolerance](#chart-harm-first) | $3\le n\le e^S$ | Best log ratio | $\epsilon_S\to0$ | Loss at most $\epsilon_S$ | Minimum label $\sim S/(1+S\epsilon_S)$ |
| [Cheapest missing cell before a fixed fraction of log size](#chart-harm-scale) | $m_n\le\alpha S$ | $0<\alpha<1$ | $\ell=\log S$ | Price times $S$ | $1/\alpha-1-(\log\alpha)/\ell+O_{\alpha,A}(\ell^{-A})$ |
| [Lose a fixed harmonic cut](#chart-harm-fixed) | $0<t<1$ | Near-record tolerance | Log budget $S$ | Missing cell starts before $t\tau_n$ | Least loss $\sim e^\gamma S^{-t}$ |
| [Lose the unit cut](#chart-harm-unit) | $t=1$ | Best log ratio | $\ell=\log S$ | Price times $S$ | $e^\gamma-1+\gamma/\ell+O_A(\ell^{-A})$ |
| [Is the exact leading tolerance always safe?](#chart-harm-border) | $1/3\le t\le1/2$ | Log budget $S$ | Tolerance $e^\gamma S^{-t}$ | Intact cut for every qualifying integer | Both outcomes occur arbitrarily late |
| [Decide a cut by nearby powers](#chart-harm-spacing) | $1/2<t<1$ | $X=e^{-\gamma}S^t$ | Tolerance $1/X$ | Spacing scale $X^2/S$ | Two sufficient tests with a gap between them |
| [First defect at budget 10080](#chart-harm-exact) | $t=1/2$ | Best ratio $39/10$ | Defective integers are odd | Best odd ratio $832/385$ | Exact loss $\log(231/128)$ |
| [Prime-power gaps](#chart-harm-transition) | $1/2<t<1$ | $a=2-1/t$ | Gap exponent $\nu_*$ | Tolerance $1/X$ | Eventual defects if $a>\nu_*$, both outcomes if $a<\nu_*$ |
| [Price past the transition](#chart-harm-second) | $a>\nu$ | Prime gaps | $D\sim S\log S$ | Omit a prime near $X$ | Price $1/X-(t+o(1))/S$ |
| [All cuts above one half](#chart-harm-universal) | Each fixed $t$ | Prime gap exponent | $1/2<t<1$ | Exact tolerance | Eventual defects for each cut equivalent to $\nu=0$ |
| [Boundary gaps](#chart-harm-boundary) | $a=\nu_*$ | Last prime power | Spacing $X^2/S$ | Exact tolerance | General outcome unknown |
| [Which report wins alone?](#chart-harm-swap) | $n>5040$ | Retain at least one yes | $r=e^{F(n)-\gamma}$ | Robin retention | $P(10)-P(01)=(1-r)/Z$ |
| [Keep one odd divisibility flag](#chart-harm-flag) | Records tending to infinity | Same pair | $T$ | Any set $S$ of odd primes | TV $1-\prod_{q\in S}(1-1/q)+o(1)$ |
| [A pair with no double no](#chart-harm-shuffle) | Shuffle after selection | Independent mixture | $b=P(11)$ | Signed weights | Least negative mass $1-2b$ or $(1-b)^2/(4b)$ |
| [How much of the margin survives the shuffle?](#chart-harm-precision) | Records with largest prime $p$ | Benchmark $b_0$ | $m=\gamma-F(n)$ | Signed mixture | $N(b_0)-N(b)=(e^{-\gamma}+o(1))m/\log p$ |
| [Four positions at each integer](#chart-harm-four) | $n>5040$ | Shuffled pair | $b_0=a/(2-a)$ | Signed extension to four | Strict price comparison equivalent to $F(n)<\gamma$ |
| [Are three positions sufficient everywhere?](#chart-harm-three) | 8192 | Same two rates | $r=a$ | Signed extension to three | Both prices zero despite the strict sign |
| [A tie at 10080](#chart-harm-tie) | Keep at least one yes | $h=20/39$ | Weights out of 311 | Keep divisibility by three | TV rises from zero to $128/311$ |
