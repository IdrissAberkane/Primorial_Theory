# Independent review of the Robin arguments

I checked [the reader chapter](../Chapters/Robin.md) against [the supplied manuscript](../../NextVersion/Robin_Superabundant_Sequence.tex), the linked proofs in [Chapter 26](../../Chapters/CH26.md) and the analytic inputs cited below. I found no counterexample or missing analytic hypothesis in ROB.THM001–005 or ROB.COR002–003. The strongest unconditional conclusions concern the cost on every record, the two signs of successive changes, and equivalent criteria for RH. None establishes the strict Robin inequality at all integers above 5040.

## Scope of the statements

1. **ROB.LEM002 and ROB.THM002.** Keep $L=\sum_{q\le p}(a_q-1)\log q=\log(n/p\#)$ for positive integer exponents on the support of all primes through $p$. Restrict $L=\sum_{j\ge2}\theta(x_j)$ and $n=\prod_j x_j\#$ to nonincreasing exponents. For $n=18$ the actual second layer is $\{3\}$, whose product is half of $3\#$. The separation in ROB.LEM002 addresses this issue.
2. **ROB.THM002, final paragraph.** Use “Robin’s test requires $E_p<T+B$ at each record $n>5040$.” A statement over all records would include $5040$, where $F(5040)=\log(19344/5040)-\log\log\log5040\simeq0.582759>\gamma$.
3. **ROB.PROP001, first-layer formula.** Introduce it with “For primes $p\ge3$ the first layer has score”. The recursion includes $2$, for which $F(2)$ and $h(\log2)$ are undefined.
4. **ROB.COR002.** Preserve “for all sufficiently large records”. At $25200=2^4 3^2 5^2 7$ the smallest omitted prime power among the present primes is $27$, well below $7^2$. No effective cutoff follows from the proof.
5. **ROB.THM005.** The count combination is exact and the integral approximation has an additive $o(1)$ error. Do not equate the two at a finite $m$. In one example below they differ by more than $0.03$.

## Checks of the record arguments

### ROB.THM001 and ROB.THM002

The exchange argument has the quantifier order needed for a fixed-height theorem. Fix $j$, the band endpoints and then the integer $m$ before taking $p$ large. In the lower-cutoff contradiction the batch has $jm-1$ distinct added primes. The size ratio is $O(p^{-1/j})$ and the coefficient of the gain on the scale $1/p$ is bounded below by $(jm-1)b^{-j}-m+o(1)>0$. If some new digit has height below $j$ its gain only increases. In the upper-cutoff contradiction the $jm+1$ removals cost at most $(jm+1)a^{-j}+o(1)$ on that scale, against a gain $m+o(1)$. The size ratio is again $O(p^{-1/j})$. Primes in a fixed band and the fixed number of primes adjacent to $p$ require only the ordinary prime number theorem. The new integer can have gaps or inverted exponents since the record comparison is against every smaller integer. The exchange is related to [Alaoglu and Erdős, §2, proof of Theorem 4](https://www.renyi.hu/~p_erdos/1944-03.pdf#page=5).

The tail above height $j$ uses at most $\pi(x_{j+1})$ columns. Their entire log sizes are individually below $\log(r(r+1))$ by ROB.LEM003. This justifies the remainder without a uniform asymptotic for growing heights. In particular, if the manuscript's proposed $Y\le Cp$ were an upper bound on every purchased prime power, a single fixed integer $j>C$ would contradict $x_j^j/p\to j$. The bound on a first absent power is a different inequality.

For $T$, the terms at $q\le p^{1/3}$ cost $O(p^{-2/3}/\log p)$ and the range from $p^{1/3}$ to $x_2$ costs $O(p^{-2/3})$ even if summed over integers. Both vanish after multiplication by $K_p$. With $x=x_2$, partial summation for the remaining terms has leading contributions $-1/(x\log x)$ at the lower endpoint and $2/(x\log x)$ from the integral. The tail above $p$ and the quadratic remainder in the logarithm are negligible. Thus $K_pT\to\sqrt2$. From $L=\theta(x)+O(p^{1/3})$ we have $L\sim\sqrt{2p}$ and $K_pB\to\sqrt2$ by the derivative at an intermediate argument asymptotic to $p$. The sign is fixed by $\log R=-\log V_p-T$, giving $\gamma-F=T+B-E_p$. These statements extend the cost calculation for optimizers in CH26.THM013 to every record. They do not assert that a record minimizes $T+B$ on its support.

### ROB.THM003

Decreasing gains within a column make the set of strict purchases a feasible initial segment. The first prime digit at $p$ is tied and can be added alone. The common-price argument makes both endpoints strict records for $R$ even in the presence of further ties. Labeling them consecutive would be wrong, since $m<2m<mp$ and $R(2m)>R(m)$ for $p>2$.

The oscillation input is exactly [Platt and Trudgian, equations (2)–(3)](https://arxiv.org/pdf/1407.1914#page=1). A positive excursion survives at the preceding prime. A negative excursion survives at the following prime because the step in $\theta$ is only $\log p$ while the change in the subtracted variable helps. The prime number theorem converts $\sqrt x$ to $(1+o(1))\sqrt p$ in both comparisons. No estimate for a gap smaller than $\sqrt p$ is needed.

At such primes $\log(mp)=\theta(p)+(\sqrt2+o(1))\sqrt p$ by the result for all records. Excursions exceeding $3\sqrt p$ in absolute value place the whole interval of log sizes either below $p$ or above $p+1$. The derivative comparison uses $1/(p+1)<\log(1+1/p)<1/p$. A strict endpoint change forces a consecutive change of that sign somewhere in the interval. The starting points diverge. This disproves the eventual monotonicity proposed in the manuscript without predicting any crossing of $\gamma$.

### ROB.COR002

For a supposed missing $q^e\le2.1p$ with $q>p^{1/8}$ we have $e\le8$ eventually. Since $q>x_e$, every fixed $e$ from 3 to 8 would give $q^e>(e+o(1))p$. For the complementary range the four fifth-layer primes are disjoint from $q,p$ and lie above $x_5$. The size ratio is $O(p^{-3/40})$ and the available log gain exceeds the loss at scale $1/p$ by at least $5/21+10/13-1+o(1)=2/273+o(1)$. The small positive slack survives because only four primes are used.

On the unrestricted integers the next prime $r\sim p$ is smaller than the first absent supported power $s^2\sim2p$. Therefore CH26.COR004 gives the exact end of the linear law at $H_{r-1}/\log\log n$. The expansion there requires the classical prime number theorem with a remainder smaller than every fixed reciprocal log power. It follows by partial summation, for instance, from [the prime-count remainder in Shubin, (1.2)](https://thesis.caltech.edu/14306/1/shubin_andrei_2021.pdf#page=12). Neither the location of a maximum discrepancy nor a sign past the first missing cell follows from this endpoint alone.

## Scaled margins and the square-band test

### ROB.THM004 and ROB.COR003

The two analytic inputs have opposite assumptions. [Nicolas, Theorem 1.1 and (1.3)–(1.10)](https://www.impan.pl/shop/en/publication/transaction/download/product/83792#page=2) gives the finite upper limit under RH and both signs of excursions of $\log f$ under failure. Here $E_p=-\log f(p)$. The exact log conversion in CH26.LEM019 (240) has the correct sign, as is also seen directly from $1/V_p=p\#/\varphi(p\#)$.

On the positive subsequence approaching the finite upper limit of $c(n)$, the bound in each primorial block implies $c(p\#)>0$, and the scale ratio is at most $\sqrt{1+\log r/\theta(p)}=1+o(1)$. Thus the positive upper limit persists on primorials. For the other hypothesis, passing from real $x$ to the prime at the left of its step preserves $E$ exactly. The scaled excursions grow in magnitude at least as a positive constant times $p^{1/2-b}\log p$ for some $b<1/2$. Negation swaps their signs.

The optimizer bound in ROB.PROP003 has no circular dependency on the sign theorem. An endpoint record on every support gives the upper bound. An optimum has ordered exponents by a single exchange. Bounded $K_pB$ implies $L=O(\sqrt p)$, hence $x_2=O(\sqrt p)$. Bounded $K_pT$ rules out bounded $x_2$ and then gives $x_2\gg\sqrt p$ by the reciprocal-square prime tail. The lower bound $t+2/t$ for $t=x_2/\sqrt p$ recovers $K_pC_p\to2\sqrt2$.

At each record the difference from the optimized scaled margin is exactly $K_p(T+B-C_p)$. The entire potentially unbounded term $K_pE_p$ cancels. Selecting one bad record per violating support would contradict the limit on all records. This proves uniformity even if RH fails. In CH26.PROP015 the rescaled adjacent difference tends to zero, which suffices at crossings of a fixed level without bounding the margins elsewhere. The conditional interval in CH26.COR014 uses a uniformly convergent cosine series. CH26.THM021 samples one mark per prime cell in log coordinates. Replacing that mark by any one record changes each bounded integrand by $o(1)$ on the tail, uniformly for the moving initial point. Equal weights on the individual records need a separate argument.

### ROB.THM005

I checked the continuous and discrete calculations separately against CH26.PROP012, THM018, PROP014, COR013, THM020 and COR014.

- Integrating $a\,d(\theta-t)$ over $(u,X]$ excludes a possible jump at $u$ and includes one at $X$. Its continuous part is $h(u)-h(X)$. Taking the limit gives $E_u=I(u)+J(u,\theta(u))-H^+(u)$. The omitted tail has a minus sign.
- The derivative of $I(u)+J(u,\theta(p))$ off the jumps is $(\theta(u)-\theta(p))\omega(u)$. The integral from $p$ is nonnegative in both directions. Setting $u=\theta(p)$ gives $I(u)\ge E_p+H^+(p)$ and $K_u/K_p\to1$, preserving positive excursions. Choosing a square $v$ within $O(\sqrt u)$ costs $K_u\lvert I(v)-I(u)\rvert=o(1)$ from the ordinary prime number theorem. The factor $K_v/K_u=1+o(1)$ preserves divergence. No absolute $o(1)$ claim for the effect of this ratio on an unbounded quantity is needed.
- Under RH [Nicolas, (1.12), (1.18)–(1.19) and (2.16)](https://www.impan.pl/shop/en/publication/transaction/download/product/83792) bounds $K_u E_u$ within $\beta+o(1)$ of 2. Here $K_u J(u,\theta(u))=O(\log^4u/\sqrt u)$ by the theta estimate, and $K_u H^+(u)=O(\log u/\sqrt u)$. This justifies the same bound on $K_uI(u)$.
- The weight vanishes at both outer endpoints. Its derivative on the first piece has positive sign and factor $v_mK_y/K_{4y}$. Integrating against the jumps of $t-\theta(t)$ therefore gives $B_{2m}^{\mathrm{int}}-v_m B_m^{\mathrm{int}}$. The continuous midpoint shift is $1/4$. The linear and quadratic Taylor errors integrated over one interval are each $O(y^{-3/2}/\log y)$. There are $3\sqrt y$ intervals.
- For the prime part the exact displacement is $-2\sqrt q\,\phi_q+\phi_q^2$. The total quadratic error after multiplying by $K_{4y}$ is $O(\log y/\sqrt y)$. [Vinogradov's distribution result in Shubin, (1.3)](https://thesis.caltech.edu/14306/1/shubin_andrei_2021.pdf#page=12) applies at exponent $1/2$. Equidistribution gives $\sum_{q\le X}\phi_q=o(X/\log X)$ by averaging the bounded centered fractional part. Uniformly for $X\in[y,16y]$ this is $o(y/\log y)$. The factor $\sqrt t f'(t)$ has size and total variation $O(y^{-3/2})$ on each smooth piece. Abel summation gives the required $o(1/(\sqrt y\log y))$. An estimate for the position of primes within each single square interval would be much stronger than needed.
- In the discrete identity of CH26.THM020, substitute $D_{2m}=D_m+\sum_{m\le k<2m}d_k$ in the second band. The coefficient of $D_m$ is $c_{2m}-v_mc_m=0$. Each early coefficient becomes $v_mK_y(a(y)-a(z_k))=K_{4y}\lambda_m(z_k)$ and each late coefficient is already $K_{4y}\lambda_m(z_k)$. This proves the count equality exactly, independently of any asymptotic replacement.
- For bounded normalized integrals under RH, the limiting coefficients on the three error terms are $-1/2,5/4,-1/2$, and the constant is $1/2$. The absolute coefficient sum gives $1/2+9\beta/4\simeq0.603931<0.605$. In the converse one must retain the varying ratio $v_m$. The factor in parentheses in $c_m$ decreases strictly to $3/4$, so $0<v_m<1/2$. The difference of adjacent normalized band integrals is $o(1)$ by the two endpoint estimates and the $O(\log m)$ change of scale multiplying $o(1/\log m)$. This controls odd indices as well as even ones. Strong induction bounds the integrals above. A finite telescoping sum followed by $I(u)\to0$ gives the contradiction, with no bound below required.

The equivalence is a test over the entire tail of integer $m$. No result here implies a prime in every individual square interval.

## Optional general form of the first supported gap

The small-prime argument yields a hierarchy using just the fixed-height cutoffs. For each fixed $j\ge2$ let $s_j$ be the prime after $x_j$. On all sufficiently large records,

$$
\boxed{\min_{\substack{q\le p\\a_q\ge j-1}}q^{a_q+1}=s_j^j\sim jp.}
$$

Indeed $s_j\sim x_j$ and $s_j<x_{j-1}$ eventually, where $x_1=p$. Thus $a_{s_j}=j-1$. Fix $j<C<j+1$, an integer $\ell>2C$, and $\delta>0$ small enough that

$$
\frac1{2C}+\frac{\ell-1}{\ell+\delta}>1 .
$$

Suppose $q^{e}\le Cp$ with $e=a_q+1\ge j$. If $q>p^{1/(\ell+1)}$ then $e\le\ell+1$ for large $p$. Each fixed $e\in\{j+1,\ldots,\ell+1\}$ is excluded by $q>x_e$ and $x_e^e\sim ep$. For $e=j$ one has $q\ge s_j$.

If $q\le p^{1/(\ell+1)}$, choose $\ell-1$ distinct primes $u$ with $(\ell+\delta/2)p<u^\ell<(\ell+\delta)p$. All exceed $x_\ell$ eventually. Remove one copy of $p$ and add $q$ and one copy of each $u$. The size ratio is $O(p^{-1/(\ell(\ell+1))})$ and the log gain, multiplied by $p$, is at least

$$
\frac1{2C}+\frac{\ell-1}{\ell+\delta}-1+o(1)>0 .
$$

This contradicts strict superabundance and proves the formula. The result is pointwise in $j$. For any finite set of heights the conclusions hold simultaneously by taking the largest of the finitely many starting thresholds.

The following chart rows give the corresponding obstructions. Here the harmonic deficit means the missing occupied probability relative to extension of the initial straight line.

| Problem | Window | Density | Log term | Budget | Required change |
| --- | --- | --- | --- | --- | --- |
| [First missing label](../Chapters/Robin.md#ROB.COR002) | First missing cell $[H_{r-1},H_r)$ on large records | Covered density $1/R(n)$ | None | First missing length $1/r$ | Exact deficit $1/(rR(n))$ at $H_r$ |
| [First missing supported power](../Chapters/Robin.md#ROB.COR002) | Large records, primes through $p$ | One forbidden multiple per $q^{a_q+1}$ integers on axis $q$ | Exchange gains $g(q,j)$ | Earliest excluded supported label $s^2\sim2p$ | Its multiples alone have density $1/s^2\sim1/(2p)$ |
| [Transfer to all records](../Chapters/Robin.md#ROB.COR003) | One full support through $p$ | Primorial density $V_p$ | Excess $E_p$ | Least scaled margin $\mathcal D_p$ | Each record differs from it by a nonnegative $o(1)$ uniformly |

## Numerical checks

The default [Robin checks](../Checks/robin.py) passed. I ran two additional independent computations. Neither computation is used to infer a limiting statement.

1. Enumerate ordered profiles by adding entire primorial layers of weakly decreasing lengths up to $10^{24}$. Start at $(n,\sigma,h)=(1,1,0)$. At depth $h$, multiplying by the primorial through the $k$th prime, with $k$ at most the preceding layer length, multiplies $\sigma$ by $\prod_{i\le k}(p_i^{h+2}-1)/(p_i^{h+1}-1)$. Require exact integer division. Sort by $n$ and compare ratios by cross-products. This gives 172,513 distinct profiles and 148 strict records, including 32,749 profiles and 108 records through $10^{18}$. Among the 129 records above 5040 there are 44 exceptions to the supported $s^2$ equality, 31 through $10^{18}$. The first missing unrestricted label is $r$ in each of these 129 cases. Numerical digit-price comparisons constructed pairs for every prime from 5 through 47. Both endpoints in each pair occur on the exact record list.
2. Sieve through $16\cdot256^2$ and use the square counts for every $2\le m\le256$. I compared the direct weighted sum with the difference of (243) at $m,2m$. In double precision the largest absolute difference was below $7\cdot10^{-16}$. I also integrated the continuous two-band expression by using the primitive $h(t)-t a(t)$ for $t\omega(t)$ and summing each prime jump at $q\in(u,v]$ with weight $a(q)-a(v)$ plus the starting value $\theta(u)(a(u)-a(v))$. The largest difference from integrating $\lambda_m$ directly and subtracting the individual prime weights was below $1.4\cdot10^{-12}$. At $m=7$ the count expression is approximately $0.7467360770$ and the continuous expression approximately $0.7132166437$.

Here is a short independent check for the finite profiles and gaps. It uses no files or libraries beyond Python's standard library.

```python
from math import isqrt

primes = [p for p in range(2, 120)
          if all(p % j for j in range(2, isqrt(p) + 1))]
rows = [(1, 1, ())]
for n, sigma, layers in rows:  # consume appended rows in breadth-first order
    h = len(layers)
    extent = layers[-1] if h else len(primes)
    m, numerator, denominator = n, sigma, 1
    for k, q in enumerate(primes[:extent], 1):
        m *= q
        if m > 10**24:
            break
        numerator *= q**(h+2) - 1
        denominator *= q**(h+1) - 1
        assert numerator % denominator == 0
        rows.append((m, numerator // denominator, layers + (k,)))
    assert m > 10**24 or extent < len(primes)

records, exceptions = [], []
top, base = 0, 1
for n, sigma, layers in sorted(rows):
    if sigma * base <= top * n:
        continue
    top, base = sigma, n
    records.append(n)
    if n <= 5040:
        continue
    r = primes[layers[0]]
    s = primes[layers[1] if len(layers) > 1 else 0]
    gap = min(q ** (1 + sum(k >= i for k in layers))
              for i, q in enumerate(primes[:layers[0]], 1))
    assert next(d for d in range(1, r+1) if n % d) == r
    assert r < gap <= s*s
    if gap < s*s:
        exceptions.append(n)

assert (len(rows), len(records), len(exceptions)) == (172513, 148, 44)
assert sum(n <= 10**18 for n in exceptions) == 31
assert exceptions[0] == 25200
```
