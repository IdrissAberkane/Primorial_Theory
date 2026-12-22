# Two experiments with Robin’s margin

[The harmonic experiment](../Chapters/Harmonics.md#harmonic-swap) draws a uniform address. [The band experiment](../Chapters/Bands.md#BAND.LEM002) observes the actual counts of primes between consecutive squares. Each gives a different answer to the question of what may be exchanged. The first has an exact test at a single integer. The second requires a statement at arbitrarily late scales.

## The checks at 10080

For a covering prime $p\ge5$, draw $x$ uniformly modulo $M=n\cdot p\#$ and put $d=\gcd(x,M)$. Set $X=1$ when $d$ is a power of two, including 1. Set $B=1$ when $d\mid n$. This is the finite version of [HARM.PROP001](../Chapters/Harmonics.md#HARM.PROP001). The valuations stop at the first disallowed digit. On $B=1$ every $d\mid n$ has $\varphi(M/d)=\varphi(M)/d$ representatives, since all the primes of $M$ still divide $M/d$. Thus conditioning gives exactly the projective harmonic law of [Chapter 26](../../Chapters/CH26.md). The odd first digits alone determine $X$ and give the waiting probability of [Chapter 27](../../Chapters/CH27.md#robin-continuity).

Direct enumeration grouped the residues by their gcd and checked the weight of each divisor individually. These are counts before thinning or conditioning.

| $n$ | $p$ | $00$ | $10$ | $01$ | $11$ |
|---|---|---:|---:|---:|---:|
| 5040 | 7 | 114768 | 15120 | 459792 | 468720 |
| 10080 | 7 | 214704 | 15120 | 934416 | 952560 |
| 10080 | 11 | 4263840 | 151200 | 9344160 | 9525600 |
| 8192 | 5 | 114688 | 8 | 0 | 131064 |

The row at 5040 lies outside Robin’s strict range. Adding eleven at 10080 gives ten copies of the old table and one extra full row of failures. Knowing that at least one test passed removes the effect of this extra prime exactly. With binary support alone, $B=1$ already implies $X=1$.

At 10080 retain $B$ with probability $h$ using a fresh independent coin. In units of $1/700$ the nonzero masses become $320-315h,309h,315h$. At the tie $h=20/39$ the three conditional numerators are $103,103,105$ out of 311. The divisor law gives $1-9/13$ for the fraction of passes of the second test divisible by three. All of these lie in the $01$ cell, accounting for $208(1-9/13)=64$ units. The two opposite displacements thus total $128/311$. This verifies [the retained information](../Chapters/Harmonics.md#HARM.THM007) without assuming exchangeability of the prime axes.

**The actual rate crosses a boundary.** Equation (88) in Chapter 27 gives $0.50554<h<0.50556$ on dividing its threshold by $156/175$. Hence $a=63h/64<1/2$ and $4a>1+39h/20$. In the notation of [HARM.THM008](../Chapters/Harmonics.md#HARM.THM008),
$$
 b_0=\frac{a}{2-a}<\frac13<\frac{a}{1+39h/20-a}=b.
$$
After the fair shuffle the measured pair extends to three positions. The benchmark pair cannot. The two prices use **different** branches of [HARM.LEM002](../Chapters/Harmonics.md#HARM.LEM002). This orders them strictly at 10080. Eventually on records neither pair extends to three positions, so that binary extension test alone cannot recover the sign in general. The signed costs still distinguish a strict difference.

The [harmonic half-window](../Chapters/Robin.md#ROB.PROP002) expresses the same margin because the cut on a record lies entirely within occupied cells. Endpoints are inclusive for that condition. For an arbitrary integer restore the missing length divided by $R(n)$ before using the comparison. The first missing smooth label, the maximum discrepancy from removing caps on that same smooth law and the maximum against the continuous Dickman law are three separate quantities. In [HARM.THM002](../Chapters/Harmonics.md#HARM.THM002) the identity $(C_j-A)/\delta_j=C_j-E_j$ precedes the inverse-logarithmic approximation. Using that approximation on $C_j-A$ before division would lose the smaller effect.

A separate divisor-sum sieve through 10080 found the unique winners $180,210,168,126$ through 210 with neither, the first, the second or both of the exclusions $4\nmid n$ and $5\nmid n$, respectively. At 10080 the unrestricted and odd winners are $10080$ and $3465$. Their half-cuts lie strictly inside the second cell and the corresponding log price is $\log((39/10)/(832/385))=\log(231/128)$. These finite costs check [the omission examples](../Chapters/Harmonics.md#HARM.THM005). The limiting near-record prices have separate hypotheses.

## A check for arbitrary finite length

[HARM.THM009](../Chapters/Harmonics.md#HARM.THM009) uses only lengths three and four. Here is an independent way to recover those formulas and compare them with the infinite price. Let $N_k(b)$ be the minimum negative mass of a signed exchangeable extension to $k\ge2$ positions. Put $z=(1-b)/2$.

**Proof at every length.** Exchangeability assigns equal weights to all words with the same number $I$ of zeros. Summing within each class preserves total negative mass. The required two-position marginal is equivalent to total mass one and $\mathbb E I=\mathbb E I^2=v=k(1-b)/2$. For $v\le1$ use masses $1-v,v$ on 0 and 1. Otherwise put $r_*=\lceil k/2\rceil$ and $c_l=lk/(k+l-1)$. For $c_l\le v\le c_{l+1}$ with $1\le l<r_*$, use the three masses on $l,l+1,k$ given by
$$
 \frac{(l+1)k-(k+l)v}{k-l},\qquad
 \frac{(k+l-1)v-kl}{k-l-1},\qquad
 -\frac{l(2v-l-1)}{(k-l)(k-l-1)} .
$$
Substitution gives the stated moments. The first two weights are nonnegative, and $c_l\ge(l+1)/2$ makes the third nonpositive. The polynomial $(I-l)(I-l-1)/((k-l)(k-l-1))$ lies in $[0,1]$ at every integer from 0 to $k$. Its expected value equals the third mass for every admissible law, proving minimality of the negative mass.

For $v\ge c_{r_*}$ take mass $P=(k-1)v/(r_*(k-r_*))$ at $r_*$, mass $(v-r_*P)/k$ at $k$ and the remaining weight at zero. Both endpoint masses are nonpositive. The polynomial $I(k-I)/(r_*(k-r_*))$ takes values in $[0,1]$ and has forced expectation $P$, proving optimality of the cost $P-1$. The formulas at lengths three and four follow by substitution.

The prices increase weakly with length by taking marginals. They converge to [the signed mixture price](../Chapters/Harmonics.md#HARM.LEM002). Indeed for $0<z\le1/3$ the intermediate branch eventually applies with $l/k\to z/(1-z)$ by the inequalities for the knots. Its cost tends to $z^2/(1-2z)$. For $z>1/3$ the final branch eventually applies and $P-1\to4z-1$. At $z=0$ every cost is zero.

An independent rational calculation checked 12,033 pairs of parameters. For $2\le k\le100$ the grid of $(1-b)/2$ comprised $i/192$ for $0\le i\le96$, the knots $c_l/k$ through $r_*$ and $103/311$, removing duplicates. Both moments, the signs, the polynomial on every integer and the match between the lower bound and attained cost were checked. These finite extension results concern the shuffled pair. The sign at every integer above 5040 follows separately from RH and Robin’s criterion.

## Swapping the counts inside a band

The eight actual counts at $(s,n,t)=(14,18,22)$ are $(4,6,7,5,6,6,7,7)$. In [the triangular reading](../Chapters/Bands.md#BAND.LEM002) write $T=V-\sum b_iN_i$, with $V$ the contribution of the lengths $2i+1$. Swapping positions 17 and 21 changes $T$ by $-2(b_{17}-b_{21})$. The total remains 48 while $T$ goes from $0.1017204950$ to $-0.0926852194$.

As a reference, permute all eight positions uniformly. Each coordinate has mean 6 and variance 1. The fixed sum forces covariance $-1/7$ between distinct coordinates. This rules out a ninth exchangeable coordinate, since the variance of nine such coordinates summed together would be negative. Under the finite reference,
$$
 \mathbb ET=V-6\sum b_i\simeq0.0861876130,\qquad
 \operatorname{Var}T=\frac87\sum (b_i-\bar b)^2\simeq0.0104862431.
$$
There are $8!/(3!3!)=1120$ equally likely distinct arrangements. Exactly 246 give a negative reading. This is a calculation on the permutation orbit. The actual counts occupy one prescribed arrangement.

**[Reproducing the signs](../Checks/band_exchange.py).** The floors of $10^{12}V$ and then of $10^{12}b_i$ in order of increasing index are

~~~text
2993830894175
19863277107 54574813892 83872537436 108917446237
101092378102 67048179760 37523991998 11714588990
~~~

For each logarithm reduce its argument to $2^j y$ with $1\le y<2$. For both $\log y$ and $\log2$, use $u=(y-1)/(y+1)$ with the appropriate argument and sum $2\sum_{k=0}^{15}u^{2k+1}/(2k+1)$. The nonnegative remainder is bounded by $2u^{33}/(33(1-u^2))$. Rational lower and upper endpoints in the triangle formula give the same displayed floors. Over the 1120 arrangements, subtract the dot product of the counts and the eight integer coefficients from the first integer and call the result $D$. Then $D-48\le10^{12}T\le D+1$. The largest negative upper bound was $-228836974$ and the smallest positive lower bound was $298144419$.

## Averaging the starts of bands

Here the positions **inside** each band remain fixed. A consequence of [the chord estimate](../Chapters/Bands.md#BAND.LEM001) strengthens the exception count in [BAND.THM001](../Chapters/Bands.md#BAND.THM001).

Suppose RH fails. Choose either sign $\sigma$. At each sufficiently late excursion $\sigma L_m\ge c_0m^\alpha\log m$ let $D=\lfloor c_1m^{(1+\alpha)/2}\rfloor$, with $c_1>0$ small. On **one whole side** $[m-D,m]$ or $[m,m+D]$, every integer $k$ satisfies $\sigma L_k\ge(c_0/2)m^\alpha\log m$. Otherwise choose a violating point on each side. Their distances from $m$ may differ. The chord between them stays below half the original threshold, yet its error at $m$ is $O(c_1^2m^\alpha\log m+m^{-1/5}\log^3 m)$. Choosing $c_1$ small gives a contradiction.

This also allows probability averages with long tails. At increasing integer starts $m_j$ with gaps at most $m_j^{1/2+o(1)}$, let $K_j\ge2$ be any integer-valued variable satisfying $\mathbb E[(K_j-m_j)^2]\le m_j^{1+o(1)}$. Then $\mathbb E L_{K_j}$ retains both limiting edges of $L_m$.

To check the tails, take $u=\mathbb E K_j$. For $U$ in BAND.LEM001, the derivative oscillation estimate there gives
$$
 |U(k)-U(u)-U'_+(u)(k-u)|
 \ll (1+|k-u|)^2\log(u)/u .
$$
For $|k-u|\le u/3$ integrate the oscillation over the interval, extending a subunit interval to length one. Farther away use $U(k)=O(k)$ and $U'_+(u)=O(1)$. Indeed each integral over $[v^2,4v^2]$ costs $O(1/\log v)$ and its one-sided derivative costs $O(1/(v\log v))$ by $\theta(t)=O(t)$. The factors in BAND.LEM001 give the claimed bounds. Averaging cancels the linear term. Since $L_k-U(k)=O(1)$ and $u\sim m_j$, we get $\mathbb E L_{K_j}=L_{\lfloor u\rfloor}+O(m_j^{o(1)})$.

Under failure choose a start near the midpoint of the forced side. Both the sampling gap and $|u-m_j|$ are $m^{1/2+o(1)}$ or smaller, so $\lfloor u\rfloor$ stays inside. The average retains a power excursion of each sign. Under RH the marks are bounded and equal up to $o(1)$ to a uniformly continuous function of log position by Chapter 26, equation (258). Since $K_j/m_j\to1$ in probability, $\mathbb E L_{K_j}-L_{m_j}\to0$. Apply BAND.THM001. Thus the **eventual** one-sided bound by one on the averages still tests RH. The argument gives no verdict on RH from finite data.

The [harmonic](../Checks/harmonics.py), [band](../Checks/bands.py) and [Chapter 27](../Checks/ch27.py) finite checks passed separately. The direct gcd counts and interval enumeration above were independent recalculations. The limiting statements use the analytic inputs in the chapters.
