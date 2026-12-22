# Robin’s inequality · What changes when a prime enters?

**Verdict.** The exchange and price arguments in [Robin](../Chapters/Robin.md) and [Exponents](../Chapters/Exponents.md) hold with their stated inputs. At a fixed support, permuting exponents keeps the primorial density and can change both costs. The new comparison below specifies a law for observing this change and estimates its accumulation across **support optima**. None of these estimates bounds the prime product from the required side.

## What the observer learns

Write $n=\prod_{q\le p}q^{a_q}$ with positive exponents, $p\ge3$ prime, $m=\pi(p)$, $d_q=q^{a_q+1}$ and $M=\prod d_q=n\cdot p\#$. Randomly permuting the exponents with equal weight gives an exchangeable list with a fixed multiset. The sorted profile generally has no such symmetry. Its exponent histogram survives a permutation. So does $E_p$ from [the margin identity](../Chapters/Robin.md#ROB.THM002).

**[Draw one hidden prime](../Chapters/Exponents.md#EXCHG.THM004).** On a fixed profile draw one prime $Q$ uniformly and keep it hidden. For each question take a fresh uniform residue modulo $M$ and report whether it is zero modulo $d_Q$. Conditional on $Q$ the bits are independent with the same success probability $u_Q=1/d_Q$. Unconditionally they are exchangeable. In [the notation for moments](../Chapters/Exponents.md#EXCHG.THM003),
$$
 m\,\Pr(1^k)=A_{2,k},\qquad
 T=m\sum_{k\ge1}\Pr(1^k)/k .
$$
The second equality follows by summing the positive logarithmic series. In the [multiple-mark experiment](../Chapters/Exponents.md#EXCHG.COR003), $A_{2,k}$ is the expected number of marks. It can exceed the probability of at least one mark.

The exact one-bit probability with known $m$ determines the profile. The integer $M A_{2,1}=\sum_q M/d_q$ has just one nonzero term modulo each $q\le p$. Thus the reduced denominator of $A_{2,1}$ is $M$. Divide by $p\#$ to recover $n$. This inversion assumes an exact rational law. A single observed bit carries much less information.

### Sorting lowers every all-hit probability

Suppose $q<t$ carry $a<b$. Exchange the two heights. The new integer is $(q/t)^{b-a}$ times the old one. The drop in $A_{2,k}$ is $f(q)-f(t)$ where
$$
 f(x)=x^{-k(a+1)}-x^{-k(b+1)}.
$$
This is positive since $x^{k(b-a)}\ge 2^{b-a}>(b+1)/(a+1)$ for $x\ge2$ and $a\ge1$, giving $f'<0$. So $T$ falls, and $B$ falls by monotonicity of $\log\log s$ at $s=\log n>1$. The margin $\gamma-F=T+B-E_p$ shrinks strictly. This is a whole-column exchange. The [single-digit proof](../Chapters/Robin.md#ROB.LEM002) also deals with gaps in support. When comparing failures one must still respect $n>5040$.

### The best decision from a word

For [this swap](../Chapters/Exponents.md#EXCHG.PROP001), the two old probabilities are the two extremes of the four changed values. In increasing order $u_1<\cdots<u_4$ their signs in old minus sorted are $+,-,-,+$. Distinct primes have distinct powers. For a particular word with $r$ hits, the signed probability difference times $m$ is
$$
 D_k(r)=\sum_{i=1}^4\epsilon_i(1-u_i)^k w_i^r,
 \qquad w_i=u_i/(1-u_i).
$$
The integer counts favouring the sorted profile form **one interval**. Divide by $w_2^r$ and differentiate in real $r$. After division by $(w_4/w_2)^r$, the derivative has the form $C-A(w_1/w_4)^r-B(w_3/w_4)^r$ with $A,B,C>0$. It increases strictly, so $D_k/w_2^r$ decreases then increases on the real line. Its strict negative set is an interval. This set contains an integer in $[0,k]$ because $D_k(k)>0$ and the differences sum to zero with binomial weights. The exact total variation is
$$
 -\frac1m\sum_{D_k(r)<0}\binom kr D_k(r) .
$$
Ties can be assigned either way. At $10080$ and its permutation $34020$, the success denominators at two and three are $(64,27)$ and $(8,729)$. The corresponding $A_{2,1}$ are $239347/2116800$ and $1334393/7144200$. The one-bit distance is $3439/186624$. At 32 questions the event favouring $10080$ is one or two hits, with distance about $0.1804333$. The limit is $1/2$.

## Adding one prime

Let $r$ now be the prime after $p$. If $d$ old exponents change, the total variation between the two laws of $k$ answers tends as $k\to\infty$ to
$$
 1-\frac{m-d}{m+1}=\frac{d+1}{m+1}.
$$
Indeed the two mixing laws have $m-d$ common atoms, each with shared mass $1/(m+1)$. Drawing a word contracts this distance. At a fixed pair of supports a nearest-atom test using the frequency of hits recovers the directing atom with error tending to zero, by the variance bound $1/(4k)$ and positive minimum separation. This proves equality in the limit. The same proof gives $2/m$ for a swap on a fixed support.

For arbitrary [records](../Chapters/Exponents.md#EXCHG.LEM002) on successive supports, the resulting distance is $O(p^{-1/2}\exp(-\sqrt{\log p}/6))$. Columns reaching height three on either side account for $O(p^{1/3}/\log p)$ primes. All other changes lie between the two square cutoffs. The log errors at height two are $O(\exp(-\sqrt{\log p}/6))$, and the smooth log radius moves by $O(p^{-1/3})$ since $r-p=O(p^{2/3})$ and $x^2\log x=p\log p$. A band of width $C\sqrt p\exp(-\sqrt{\log p}/6)$ covers both cutoffs. Its width exceeds the two-thirds power of its starting point, so the [short-interval input](../Chapters/Exponents.md#EXCHG.THM001) bounds the count by a constant times the width divided by $\log p$. Divide by $m+1\sim p/\log p$.

## The sum of the changes on old columns

Choose **any** optimum at each successive support from $p=13$ onward. Write $n_p=p\#\,t_p$. Compare the two laws of $k$ answers at $n_r$ and at $r n_p$. Both contain the same new column of height one by [the support restriction](../Chapters/Optima.md#OPT.LEM001). The second retains every old height. Let $I_k(p)$ be the total variation in this comparison. For $k=\infty$ use the limit. The preceding argument gives $I_\infty(p)=d_p/(m+1)$, where $d_p$ counts old columns that change. For finite $k$ one must make the comparison directly. Subtracting a universal charge for the new prime from the distance between successive optima would lack justification.

The following estimate uses only the ordinary prime number theorem for prime distribution. It is uniform in integers $k\ge1$ as $X\to\infty$ and includes the limiting experiment, with the integral interpreted as one there.
$$
 \sum_{p\ge X} I_k(p)
 \sim\frac{2\sqrt2}{\sqrt X}
       \int_0^1\left(1-e^{-k t^2/(2X)}\right)\,dt .
$$
For $k=o(X)$ this is $\sqrt2 k/(3X^{3/2})$. At infinite length the fresh charge $1/(\pi(p)+1)$ summed over successive primes diverges. The inherited changes have a summable tail. These are sums of distances along a path. They give no independence across steps.

**Step 1. Count the new digits.** By [the interval theorem](../Chapters/Optima.md#OPT.THM001), $t_p\mid t_r$. Each optional digit can be bought at most once. In fact for all large $p$ there is at most one purchase per column and at most one per height on each step. Put $s_p=\log n_p$ and $D_p=s_p\log s_p$. Since $\log t_p\sim\sqrt{2p}$ by [the optimal cost calculation](../../Chapters/CH26.md#CH26.THM013), we have
$$
 s_r-s_p=\log r+\log(t_r/t_p)=o(\sqrt p),\qquad D_r/D_p=1+o(p^{-1/2}).
$$
For $f_j(q)=\log q/g(q,j)$, a new optional digit has $D_p<f_j(q)<D_r$ by the [strict tangent rule](../Chapters/Robin.md#ROB.PROP005). The estimates in [the one-prime argument](../../Chapters/CH26.md#CH26.COR011), (194), give $f_{j+1}(q)>q f_j(q)$ and $d\log f_j(u)/d\log u\ge6/7$. The log width at any height is therefore $o(p^{-1/2})$. Since all new digits have $q=O(\sqrt p)$ by the square cutoff, this leaves at most one prime per height. A useful separate bound is
$$
 d_p\le(1+o(1))\frac{\log p}{\log\log p}.
$$
Indeed, primes through $z=\log p/\log\log p$ contribute at most $\pi(z)=o(z)$ columns. For the others $q^j\log q<D_r$ forces $j\le(1+o(1))z$.

In the steps indexed by $p\le x$, let $N(x)$ count purchases of squares. By monotonicity this telescopes to the size of the second layer at the first prime above $x$, less the initial size. Thus [the cutoff](../Chapters/Robin.md#ROB.PROP005) and the prime number theorem give
$$
 N(x)\sim\pi(\sqrt{2x})\sim2\sqrt{2x}/\log x .
$$
The purchases at heights at least three number $O(x^{1/3})$ in total. The layer-three cutoff is $O(x^{1/3})$, and each of its $O(x^{1/3}/\log x)$ columns has $O(\log x)$ digits by the tangent bound.

**Step 2. Compare the observed laws.** At a square purchase $q\sim\sqrt{2p}$ by the two endpoint cutoffs. The hit probability drops from $u=q^{-2}$ to $v=q^{-3}$. Its contribution before division by $m+1$ is bounded below using the increase in the probability of zero hits and above by coupling independent uniforms at each question. Every other change also increases the zero-hit probability. Use the same uniform draw under both laws at each question. The two bounds for the square are
$$
 (1-v)^k-(1-u)^k,\qquad 1-(1-u+v)^k .
$$
Both are asymptotic to $1-e^{-k/(2p)}$ uniformly for $1\le k\le A p$ for each fixed $A$. For $k=o(p)$ expand to first order, with remainder $O((k/p)^2)$. For $k/p$ bounded away from zero the exponential approximation has vanishing absolute error. If $k/p\to\infty$, use just the first $\lfloor Ap\rfloor$ answers for the lower bound and then let $A\to\infty$. The upper bound is at most one. This proves uniformity by subsequences, even when $k$ is so large that the zero-hit event for the entire word has lost its power.

By the triangle inequality each changed column at a higher layer contributes at most $O(\min(1,k/p))$ before division. Indeed for the old height $a$ the tangent rule gives $q^{-a-1}/2<g(q,a+1)<\log q/D_p=O(1/p)$, so the old hit probability is $O(1/p)$. This step uses no short-interval prime estimate. Use the same coupling and the union bound. Summing these higher-layer upper bounds over $Y\le p<2Y$ after division costs
$$
 O(Y^{-2/3}\log Y\min(1,k/Y)).
$$
The sum over $Y=2^i X$ is $o(X^{-1/2}\min(1,k/X))$. This comparison includes steps with no square purchase.

**Step 3. Sum the squares.** The leading sum is consequently the integral against $dN(u)$ on $[X,\infty)$ with weight
$$
 w_k(u)=\frac{\log u}{u}(1-e^{-k/(2u)}).
$$
Here $1/(m+1)\sim\log p/p$ uniformly on the tail. Replace $N(u)$ by $N_0(u)=2\sqrt{2u}/\log u$ by partial summation. To verify uniform relative precision, use $|w'_k(u)|\le 2w_k(u)/u$ for large $u$, the endpoint bound $N_0(X)w_k(X)\ll X^{-1/2}\min(1,k/X)$ and the same bound on $\int_X^\infty N_0|w'_k|$. The relative error of $N$ tends to zero uniformly on this tail. Including the lower endpoint changes at most one weight. As $N'_0(u)\sim\sqrt2/(\sqrt u\log u)$, the resulting integral is
$$
 \sqrt2\int_X^\infty (1-e^{-k/(2u)})\,u^{-3/2}\,du.
$$
Its portion on $[X,2X]$ alone has order $X^{-1/2}\min(1,k/X)$. Set $t=\sqrt{X/u}$ to obtain the formula.

## What the proof uses

* [The fixed cutoffs](../Chapters/Robin.md#ROB.THM001) compare fixed batches $jm\pm1$ with $m$ primes. The next fixed cutoff and a separate column cap control higher layers. The prime number theorem suffices. The two limiting charges $\sqrt2$ have the same sign in $\gamma-F$. The other term $-E_p$ is negative when the primorial density falls short of its reference.
* [The growing exchange](../Chapters/Exponents.md#EXCHG.THM001) needs the full short-interval prime estimate. The narrowest band starts at scale at least $e^{18h}$ and has relative width of order $e^{-5h}$, exceeding the required relative width $e^{-6h}$. The Cauchy estimate precedes the cancellation in the alternating sum. The accumulated error $O(v\sqrt h\,8^h e^{-5h})$ is lower order than $v4^{-h}/\sqrt h$ since $32<e^5$. The [simultaneous floors](../Chapters/Exponents.md#EXCHG.THM002) count supports and their widths. Sampling one record uniformly from a finite list gives different weights.
* [The moment law](../Chapters/Exponents.md#EXCHG.THM003) retains the discrete first layer. For $k\le\lambda^3$ its smoothing error in the exponent is $O(k\lambda^{-8})$. For larger $k$ the bound $p(1+c/j)^{-k}$ relies on separation alone. Replacing the leading discrete sum by one smooth estimate for all $k$ would require another argument.
* [Littlewood’s oscillations](../Chapters/Robin.md#ROB.THM003) give changes in either direction between records. The endpoints used there have intervening records. The [scaled margin](../Chapters/Robin.md#ROB.THM004) uses the separate analytic alternatives of Nicolas. [The square-band criterion](../Chapters/Robin.md#ROB.THM005) uses cancellation across adjacent bands and equidistribution of the fractional parts of square roots of primes. The unconditional calculations of query distances do not establish the strict Robin inequality, or that every support optimum sets an ordinary record.

**Finite checks.** I evaluated the two fractions and word sums above by exact rational arithmetic. For each pair among the six primes through thirteen, each pair of distinct heights from one through six and each $k$ from one through 24, the sign test gave a nonempty interval and the binomially weighted differences summed to zero. This covers 5,400 comparisons. For the numerical display at $k=32$, sum the two negative terms with their binomial factors and divide the absolute value by four.

## Independent check on the candidate intervals

The [adjacent comparisons](../Chapters/Optima.md#OPT.THM002) allow equality at a supremum because the rival has strictly less budget. At $t=r$ no wider rival is feasible. A relaxed comparison that fails strictly gives a fractional challenger by continuity. The monotone secants extend the checks to all narrower and wider layers.

For a separate numerical check of [the interval certificate](../Checks/record_intervals.py), I used an odd-only prime sieve and a longer list of 1,058 optional digits with rates above $1/(Y\log Y)$ for $Y=25\,000\,000$. I formed the upper envelope by adding residuals in size order. Against the last residual on the envelope, discard a new residual that loses at the final support. If the newcomer already wins where the last residual began, remove that last residual and repeat. Otherwise locate the switch by binary search. The comparisons use
$$
 \log\!\left(1+\frac{\log(1+\log(u/t)/s)}{\log s}\right),
 \qquad s=\theta(p)+\log t,\quad u>t ,
$$
for the difference of size costs. This independent search used floating point for the switches and 47-digit arithmetic for the endpoint slacks. It agrees in every endpoint and residual with the outward calculation repeated at 39 digits. The [34-digit certificate](RecordIntervals.md) provides the rigorous comparison.

The 731 runs cover 664,574 supports. From 13 to 9,999,991 the 730 changes of winner add 734 optional digits on 734 changed columns counted across steps, including 595 squares. The smallest relative slacks are about $0.00038188239$ at $6\,486\,941$ and $0.00008370015$ at $1\,673\,183$. I also checked the 597 profiles through $48P_7$ by listing products of primorials in nonincreasing width and pairing complementary divisors by trial division. There are 39 strict records. The only tie with a running maximum is $R(360360)=R(332640)=48/11$.
