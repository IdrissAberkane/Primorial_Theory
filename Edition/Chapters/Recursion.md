# How long does a record last?

Start with $10080=7\#\cdot48$. Keep the 48 and advance the primorial through the primes. Which of the resulting integers set new records for the sum of the reciprocals of their divisors? There are two ways to lose. A smaller integer may use **more** different primes, or it may devote more of its size to **repeated** primes. As we move along the primes the first danger can disappear, the second can arise. Once the second wins, the same residual can never win again.

The discrepancy of interest is the logarithmic gain over the best smaller integer. A positive gain puts the integer on the list of places at which [a first Robin failure](#ROB.LEM001) could occur. A second comparison, this time with Euler's constant, decides the sign at each of those places.

## Separate the layers

Write $p_i$ for prime number $i$, $P_i=\prod_{\ell\le i}p_\ell$ and $P_0=1$. The first layer of an integer with nonincreasing prime exponents is a primorial. After we divide it out, the gain from a further copy of 2 changes from $3/2$ to $7/6$. So the residual has its own record law. At height $j\ge1$ put
$$
 W_j(t)=\prod_{q\mid t}\frac{R_q(j-1+v_q(t))}{R_q(j-1)},\qquad
 G_j(i)=W_j(P_i)=\prod_{\ell\le i}\exp g(p_\ell,j),
$$
where $R_q(a)=\sum_{b=0}^a q^{-b}$ and $g$ is [the gain of a digit](#ROB.LEM002). Thus $W_1=R=\sigma/n$. Records are strict, starting at 1. The Euclidian layer reads each column by stripping its trailing zeros in base $q$. Reading the same array by rows produces the primorials.

### BLOCK.LEM001 · Every slab is a record {#BLOCK.LEM001}

A record for $W_j$ has nonincreasing exponents, including the final zeros. In its primorial factorization take any $d$ consecutive rows beginning $b$ rows below the first. Their product sets a record for $W_{j+b}$ among integers with exponents at most $d$. For a whole remaining tail the exponent cap can be dropped.

**Proof.** The exchange for [ordinary records](#ROB.LEM002) works with every gain shifted by $j-1$. A list of row widths $i_0,i_1,\ldots$ of finite support has size $\prod_h P_{i_h}$ and assigned gain $\prod_h G_{j+h}(i_h)$. Allow a width to exceed its predecessor. Interchanging an inverted adjacent pair leaves size unchanged. Every prime in the longer row alone moves to a strictly more profitable height. Sorting therefore increases the gain strictly unless the list is already ordered. The sorted gain is the actual $W_j$ of the product.

A smaller rival for the slab with at least the same gain can first have its own exponents put in decreasing order, by repeated digit exchanges that decrease size and increase gain. Insert its rows in the vacated places, padding with zeros. Sort the whole list. This contradicts the record property. A terminal replacement may use any number of rows. $\square$

The result gives an exact recursion. For $X\ge2$ write $A_j(X)=\max_{t\le X} W_j(t)$. Then
$$
 A_j(X)=\max_{1\le i,\ P_i\le X}G_j(i)A_{j+1}(X/P_i),
 \qquad A_j(X)=1\quad(1\le X<2).
$$
The first layer of a maximizing record attains equality. Every proposed concatenation gives at most the true gain after sorting. No support condition on the tail is needed here.

## Two barriers

### BLOCK.THM001 · An interval of winning supports {#BLOCK.THM001}

Fix $t$ with ordered exponents. Among widths $i$ at least the number of its distinct prime factors, those for which $P_i t$ sets a $W_j$ record form a finite interval of integers, possibly empty.

**Proof.** Divide each smaller challenger's gain by $G_j(i)W_{j+1}(t)$. Form two maxima of these relative gains, taking zero over an empty set. In the first allow challengers with at most $i$ distinct primes. In the second allow at least $i$. Taking both covers the entire comparison.

The first maximum cannot decrease with $i$. Append one missing prime among the first $i+1$ to the challenger. Its size increases by a factor at most $p_{i+1}$ and its gain by a factor at least $\exp g(p_{i+1},j)$. In the reverse direction, from a challenger with at least $i+1$ distinct primes remove one copy of its largest prime. This divides size by at least $p_{i+1}$ and gain by at most $\exp g(p_{i+1},j)$. Thus the second maximum cannot increase.

Both must be strictly below one. Finally $2P_{i-1}t<P_it$ for $p_i>2$, and the extra copy of 2 eventually earns more than the first copy of $p_i$. This closes the interval. $\square$

### BLOCK.COR001 · A short lifetime on the prime scale {#BLOCK.COR001}

If $p\# t$ and $p'\# t$ are ordinary records with largest primes $p\le p'$ respectively and $p$ large, then
$$
 \frac{p'}p=1+O(e^{-\sqrt{\log p}/6}).
$$
The number of different residuals required to represent all records whose largest prime lies in $[X,2X]$ is $\gg e^{\sqrt{\log X}/6}/\log X$.

**Proof.** The last prime $q$ of the square layer is fixed by $t$. Write $r$ for the next prime. We have $q\sim\sqrt{2p}$ by [the cutoff theorem](#ROB.THM001). The [short-interval prime estimate](#SHORT.THM002) gives $r/q=1+O(q^{-1/3})$. The inverse rates $f(x)=\log x/g(x,2)$ have $f(r)/f(q)=1+O(q^{-1/3})$ since $f(x)=x^2\log x(1+O(1/x))$. Now [the price bounds](#EXCHG.COR001) give
$$
 (1-O(e^{-\sqrt{\log p}/6})) f(q)\le p\log p
 \le p'\log p'\le (1+O(e^{-\sqrt{\log p}/6})) f(r).
$$
This proves the ratio estimate. There is [at least one record on each support](#ROB.THM003). The interval $[X,2X]$ has order $X/\log X$ primes and a single residual spans at most $O(Xe^{-\sqrt{\log X}/6})$ integers. Divide the counts. $\square$

## Enumerating without visiting every exponent profile

### BLOCK.PROP001 · A finite ceiling for each row {#BLOCK.PROP001}

Given $X\ge2$ choose $K$ with $P_K\le X<P_{K+1}$ and put $r=p_{K+1}$. Cap row one at $K$. At each height $j\ge2$ start with the preceding cap and scan widths $i$ from one up to that cap. At the first successful exclusion below, reduce the cap to $i-1$ and end the scan.

* Exclude if $p_i^j\ge r(r+1)$.
* Moving left from $p_i$, take the shortest consecutive run $B$ of primes ending there whose product exceeds $r$, if such a run exists. Exclude if
$$
 \prod_{q\in B}\exp g(q,j)\le 1+1/r.
$$

Stop at cap zero. Every ordinary record through $X$ survives.

**Proof.** The first rule follows from [the upper exponent bound](#ROB.LEM003) since the next absent prime is at most $r$. For the second, width at least $i$ would let us remove one copy of each prime in $B$. Each loss factor is at most the one displayed. Buy the smallest absent prime with the released size. This gives a strictly smaller integer with at least the original ratio. The first rule alone eventually excludes even 2. $\square$

### BLOCK.THM002 · Two binary searches per residual {#BLOCK.THM002}

With the preceding caps compute records from the last row upwards. At any level keep only the pairs of size and gain that strictly beat every smaller size, coalescing equal sizes by maximum gain. Begin below the last row with the single pair $(1,1)$. The following procedure gives precisely the ordinary records through $X$ when it reaches the top.

For each retained tail $(t,v)$ take possible current widths $i$ from the support size of $t$ through the row cap, stopping at $P_i t\le X$. The candidate gain is $G_j(i)v$. To challenge it, choose a different width $i-h$ or $i+h$ within the cap, allowing zero. Let $z$ be the product of the intervening $h$ primes and $c$ the product of their height-$j$ gain factors. In each test use the **last** retained tail $(u,w)$ satisfying the indicated strict size test. No such tail means no loss.
$$
\begin{array}{c|c|c}
 \text{challenger width}&\text{size test}&\text{candidate loses if}\\ \hline
 i-h&u<zt&w\ge cv\\
 i+h&zu<t&cw\ge v
\end{array}
$$
Search for the first $i$ with no loss to a wider challenger and the first $i$ that loses to a narrower one. Keep the widths from the former up to but excluding the latter. An absent boundary is one past the end.

**Proof.** Nonincreasing caps survive sorting. At most the first $b$ rows can exceed the cap on row $b+1$. Thus an unordered list is a valid test even when the tail protrudes beyond its proposed first row. Conversely each restricted record has a sorted representation and its tail must be a restricted record by the replacement argument. A discarded tail can always be replaced by an earlier retained one at least as good. At equal width no smaller tail can beat or tie the candidate. At different widths cancelling the common factors gives exactly the two tests.

For fixed $h$ a slide to the right increases $z$ and decreases $c$. The first loss becomes easier and can apply at more values of $h$. The second becomes harder and can apply at fewer. These are the two monotone predicates required by binary search. Truncation at $X$ never removes a smaller challenger. At the top any spurious survivor would be beaten or tied by a smaller integer, hence by the first maximizer up to that smaller size. That maximizer is a genuine record, which survives all caps. $\square$

### BLOCK.EX001 · Holes in the other direction {#BLOCK.EX001}

The opening example has $W_2(48)=91/64$ and wins exactly at $i=4,5,6$ by the finite test below. To check both ends independently, [enumerate ordered exponents](#record-intervals-certificate) through $48P_7=24504480$. There are 597 profiles including one and 39 records. At width three, $1440$ loses to $1260$. At seven the same residual loses to $21621600$. These two losses exclude every width outside the three wins by [the interval property](#BLOCK.THM001). Equality also matters. The smaller $332640$ ties $360360$ at $R=48/11$, so the latter loses.

Three further residuals $1440,2160,2880$ win on $[7,12],[7,11],[8,12]$ respectively. At support width 12 the middle one fails even though it wins elsewhere. The challenger $P_{11}\cdot60480$ is smaller than $P_{12}\cdot2160$ since $60480<37\cdot2160$. After cancelling the common first layer, the gains compare as
$$
 \frac{1211573}{774144}>\frac{38}{37}\frac{26257}{17280}.
$$
The two neighbors are records 95 and 97. The challenger is record 96. A vertical slice across the intervals need not be an interval in residual order.

![Support intervals for the first 8,436 records in ascending order of the residual](../Figures/records.svg)

**Reading the figure.** The horizontal axis counts primes. Each mark at column $i$ in the row of $t$ represents $P_it$. The highlighted row is $t=134012601306010484774196480000$, from $i=172$ through $274$. The right edge is cut by the size ceiling. A clipped endpoint need not be the last win without that ceiling.

### BLOCK.PROP002 · Two finite censuses {#BLOCK.PROP002}

Through $10^{1200}$ there are 8,436 records. Through $10^{10000}$ there are 79,161. All integers $5040<n\le10^{10000}$ satisfy the strict Robin inequality. At consecutive records the support width sometimes changes by two, in either direction.

**Finite proof.** Apply [the two searches](#BLOCK.THM002) with integer products and rational cross multiplication. With the smaller ceiling the first two width caps are 408 and 21. There are 372 retained tails at row two, of which 257 win at least once. With the larger ceiling the caps start at 2,584 and 47. There are 929 tails and 741 win. The [calculation](#recursion-certificate) also convolves every allowed width directly against every retained tail at each height above the first, without binary search. The smaller census reproduces every integer in the [record plot](#robin), in order.

**Cross-check by columns.** For the smaller census, grow ordered exponents from left to right, using the single-prime bound in [ROB.LEM003](#ROB.LEM003). At most one prime above $\sqrt{2r}$ can occur twice. Otherwise remove one copy of each of two such primes and buy the first absent prime. This reduces size and improves the gain since $(1+1/(2r+1))^2<1+1/r$. At each support keep only prefixes beating all smaller prefixes of that support. This pruning is valid because the same later prime factors would multiply both ratios by the same amount, even if the competing exponents then ceased to be ordered. The 240,865 retained prefixes including 1 give the same 8,436 final records and divisor sums.

For every pair $(i,t)$ after record 19 evaluate
$$
 F(P_it)=\sum_{\ell\le i}\log(1+1/p_\ell)+\log W_2(t)
 -\log\log\left(\sum_{\ell\le i}\log p_\ell+\log t\right).
$$
Order integers by bit length and leading 80 bits, retaining all bits on short inputs. Check that the keys strictly separate successive entries, so no truncated tie can affect the order. Use 34 significant decimal digits, taking the predecessor of each rounded lower endpoint and the successor of each upper endpoint after addition, subtraction or a correctly rounded logarithm. Each final interval has width below $10^{-27}$. The largest score above 5040 in the larger census, at rank 79,139, lies strictly between $0.5766524579596$ and $0.5766524579597$. This is below $0.57720<\gamma$, the latter inequality obtained by summing $H_{100000}-\log(100001)$ with each reciprocal rounded down to 15 decimal places. Apply [first failure](#ROB.LEM001). The extremum of the cumulative score from 3 would be useless for this test, since $F(5040)>\gamma$ remains in every longer prefix.

In the smaller census the successive changes of width are $-1,0,1$ with counts $1212,5614,1609$. In the larger census the changes $-2,-1,0,1,2$ have respective counts $676,17414,39906,21003,161$. The first two-step retreat goes from 3,067 to 3,049 in largest prime at rank 9,719 to 9,720. The first two-step advance goes from 5,351 to 5,387 at rank 18,975 to 18,976. These are comparisons of consecutive records in increasing integer order. They do not predict a largest jump beyond the census. $\square$

<!-- records-lab -->

## Discrepancy blowout charts

| Test | Window | Reference | Log term | Budget | Forced comparison |
|---|---|---|---|---|---|
| [Slab replacement](#chart-block-slab) | $d$ rows | Shifted gains | $\log W_j$ | Same height | Every smaller rival loses |
| [Independent recursion](#chart-block-recur) | $t\le X$ | Maximal ratio | $\log G_j$ | One row | Exact maximum |
| [Lifetime](#chart-block-life) | Vary $i$ | Best earlier gain | Log ratio | Two barriers | One finite interval |
| [Distinct residuals](#chart-block-many) | $[X,2X]$ | All supports | $\log X$ | One row per $t$ | More than any log power |
| [Width caps](#chart-block-caps) | $n\le X$ | First absent prime | $\log(1+1/r)$ | Drop a run | Exclude whole widths |
| [Binary searches](#chart-block-search) | Capped rows | Smaller pairs | None needed | Two searches per tail | Exact census |
| [Vertical holes](#chart-block-hole) | $p=37$ | Three residuals | $\log W_2$ | One rival | Middle one loses |
| [Full plot](#chart-block-plot) | $10^{1200}$ | $R$ records | $\log R$ | 257 intervals | 8,436 records |
| [Strict sign](#chart-block-sign) | $5040<n\le10^{10000}$ | $\gamma$ | $F$ | 79,142 scores | Gap above $0.00054$ |
| [Width jump](#chart-block-jump) | Adjacent records | Support width | None | One step | Both signs of two |
| [Both neighbours of the winning interval](#chart-block-endpoints) | Residual 48 | Strict $R$ records | $\log W_2$ | Widths three and seven | Losses to 1260 and 21621600 |
