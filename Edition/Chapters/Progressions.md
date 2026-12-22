# Which step makes a long empty row possible?

Take five clocks of sizes $3,7,31,127,2047$. They are the Mersenne numbers at the first five prime indices. Permit one forbidden residue per clock. In seven consecutive positions beginning at zero, delete $0,3,6$ with the first clock and $1$ with the second. The three large clocks can remove $2,4,5$. The row is empty.

Eight positions cannot be erased. On $0,\ldots,7$ a class modulo 3 hits at most three sites. The only two-hit class modulo 7 consists of $0,7$, and each three-hit class modulo 3 meets it. The two clocks therefore remove at most four sites together. Each larger clock removes at most one more.

Now require at least two thirds of the full period to pass. Using the first clock alone consumes the whole allowance. Without it, one residue in each of the four other clocks can remove four consecutive sites but cannot remove five. These four prohibitions satisfy the floor since $1/7+1/31+1/127+1/2047<1/3$. With the first clock alone we cannot even remove two consecutive sites.

<!-- rates-lab -->

The distinction persists on arbitrarily large lists. First we need to see what the progression step can change.

## Returning to the original integers

### RATE.PROP001 · Which reductions can a single step buy? {#RATE.PROP001}

Let $m_1,\ldots,m_N\ge2$ be pairwise coprime integers. Use $x=a+bt$ with a nonzero integer step $b$. On axis $i$ let $h_i=\gcd(b,m_i)$ and $n_i=m_i/h_i$. The [Euclidian pullback](#TARIFF.LEM001) uses only the $n_i$ residues $a\bmod h_i$ on that axis. Subtract $a$, divide by $h_i$, then invert $b/h_i$ modulo $n_i$. A frozen axis with $n_i=1$ must pass for any survivor to exist.

For any prescribed divisors $n_i\mid m_i$, the least positive step giving exactly these effective moduli is
$$
 b_0=\prod_i(m_i/n_i).
$$
All other steps with the same reductions are $b_0v$ with $\gcd(v,\prod_i n_i)=1$. At fixed $a$ and any such step, when the original menus can be chosen freely, every list of forbidden parameter sets $T_i\bmod n_i$ can be realized without extra classes.

**Proof.** Each required gcd must divide $b$ and these divisors are coprime. On dividing out $b_0$ all factors from other axes are units on the current axis. Thus $\gcd(b,m_i)=(m_i/n_i)\gcd(v,n_i)$. For the last assertion forbid exactly $[a+bt]_{m_i}$ for $t$ in $T_i$, using the least nonnegative remainder. The accessible map is one-to-one on parameter residues. ∎

On $1+6t\bmod12$, reducing the two forbidden values $1,7$ directly modulo 2 gives the single residue 1. In fact **both** parameter residues fail. Relative to the full circle the accessible origin is as important as the step. On a pool of origins use [the retained multiplicities](#STEP.LEM001) before averaging.

### RATE.LEM001 · One prime divisor selected at each prime index {#RATE.LEM001}

At each prime $q$ we may select one prime $r_q$ with $r_q\equiv1$ or $-1\bmod q$, or skip the index. Uniformly over these selections,
$$
 \boxed{\quad\sum_{q>Y}\frac1{r_q}
 \ll\frac{\log\log Y}{\log Y}\qquad(Y\ge 16).\quad}
$$

**Proof.** On $T<q\le2T$ write $r_q=kq\pm1$. The indices with $k>(\log T)^2$ contribute $O((\log T)^{-3})$ by the prime number theorem, since at most one prime is taken per index.

For a fixed $k$ up to that cutoff, the number of primes in this band with $kq\pm1$ also prime is
$$
 \ll \frac{T}{(\log T)^2}\,\frac{k}{\varphi(k)} .
$$
Indeed use [the cap-two upper estimate](#CH25.LEM002) on the integer variable in the band, taking $T$ an integer and testing odd primes through $z=T^{1/(2B(2))}$. Both prime values exceed $z$ for large $T$. At a tested prime $\ell\nmid k$ there are two distinct forbidden residues, and at $\ell\mid k$ there is one. The local factor is at most $(1-1/\ell)^2$ in the first case and equals $1-1/\ell$ in the second. Mertens' product gives the bound including the factor $k/\varphi(k)$.

Each hit contributes at most $2/(kT)$. For $K\ge2$,
$$
 \sum_{k\le K}\frac1{\varphi(k)}
 \le (1+\log K)\prod_{\ell\ \mathrm{prime}}
       \left(1+\frac1{\ell(\ell-1)}\right).
$$
Expand $k/\varphi(k)=\prod_{\ell\mid k}(1+1/(\ell-1))$, divide by $k$ and sum over multiples of each squarefree divisor. The product converges by comparison with the sum of inverse squares. Thus both signs together cost $O(\log\log T/(\log T)^2)$ on this band. Sum the geometric bands starting at $\lfloor Y\rfloor$ and compare the resulting series with the integral of $(\log t)/t^2$. ∎

### RATE.THM001 · A uniform density floor for unrestricted steps {#RATE.THM001}

Fix a positive integer cap $U$. On each of a sequence of pairwise coprime clocks $m_i\ge2$, allow at most $U$ accessible prohibitions and require **properness**, meaning at least one reachable label passes. Allow arbitrary nonzero steps, origins and menus on any finite prefix. Let $r_i$ be the least prime divisor of $m_i$. Define
$$
 f_i=\min_{\substack{n\mid m_i\\n>1}}\left(1-\frac{\min(U,n-1)}n\right).
$$
The infimum of all the joint passing densities is
$$
 \boxed{\quad \delta=\prod_i f_i,\qquad
                  \delta>0\ \Longleftrightarrow\ \sum_i 1/r_i<\infty .\quad}
$$
With one prohibition $f_i=1-1/r_i$. For a fixed unit step use $n=m_i$ alone in $f_i$ and replace $r_i$ by $m_i$ in the criterion.

**Proof.** Each nonfrozen factor achieves its minimum at the largest allowed proper menu for that reduction. All reductions can be combined by [RATE.PROP001](#RATE.PROP001), so the finite infimum is the product of those minima. Eventually $r_i>2U$ because the prime divisors at different indices are disjoint. On this tail $f_i=1-U/r_i$, and $x\le-\log(1-x)\le2x$ for $0\le x\le1/2$. This proves the equivalence. The unit-step case uses the same argument. ∎

**Four sequences.** At prime indices $q>5$, every prime factor of each of the following terms is $\pm1\bmod q$.

* For $2^q-1$ the order of 2 gives the positive sign by [TARIFF.PROP003](#TARIFF.PROP003).
* For Fibonacci numbers use [the two splitting types](#CH25.LEM025).
* For Lucas and Pell numbers the [quotient of the two characteristic roots](#TARIFF.PROP008) has order $2q$ and $q$, respectively.

Treat each family separately. Omit terms equal to one after checking constant tests. Coprimality within each family was proved in [TARIFF.PROP003](#TARIFF.PROP003). By [RATE.LEM001](#RATE.LEM001) **all four have a uniform positive floor even for unrestricted variable steps**. Beyond index $Y$ the total additional loss in density is $O_U(\log\log Y/\log Y)$. This uses just one least prime divisor per term. There is no summation here over every possible divisor of every term.

For general strong divisibility a floor of this kind can fail. The [prime powers in the thin example](#TARIFF.THM010) have least prime divisors $q$ whose reciprocals have divergent sum. Their rapid growth alone cannot buy a uniform floor.

| Problem | Window | Density | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Prescribed reductions](#chart-rate-cost) | Effective turn | Product | $\log b_0$ | One step | All allowed menus attainable |
| [Collapsing labels](#chart-rate-pull) | $1+6t\bmod12$ | Actual zero | None | Two prohibitions | One projected label loses a failure |
| [Prime divisors in two classes](#chart-rate-rank) | Prime indices $q>Y$ | One choice per index | $\log Y$ | Two signs | Reciprocal tail $O(\log\log Y/\log Y)$ |
| [All-step floor](#chart-rate-floor) | Every prefix | $\prod f_i$ | $-\log\delta$ | Cap $U$ | Criterion $\sum_i1/r_i<\infty$ |
| [Unit step](#chart-rate-unit) | Every prefix | Proper factors | Same | No reduction | Criterion $\sum_i1/m_i<\infty$ |
| [Mersenne reductions](#chart-rate-mersenne) | Any $b\ne0$ | Uniform positive | $\log Y$ | Cap $U$ | Tail $O_U(\log\log Y/\log Y)$ |
| [Fibonacci reductions](#chart-rate-fibonacci) | Same | Uniform positive | Same | Both signs | Same tail |
| [Lucas reductions](#chart-rate-lucas) | Same | Uniform positive | Same | Order $2q$ | Same tail |
| [Pell reductions](#chart-rate-pell) | Same | Uniform positive | Same | Order $q$ | Same tail |
| [Rapid growth alone](#chart-rate-thin) | General sequence | May vanish | $\log\log p$ | Prime-power axes | No uniform floor |

## The scale of the longest gap

Keep the cap $U$ fixed. Use the first $N$ clocks in a sequence as above. At clock $i$ let $\mathcal N_i$ be a fixed nonempty set of allowed divisors of $m_i$. It can be the full list of divisors, or just the modulus left by one prescribed nonzero step. The choices must be independent across clocks, in the sense that any finite list of allowed reductions can be used together. The original menus may be chosen freely subject to the cap and properness.

Use $\rho_i=\min\{n\in\mathcal N_i:n>1\}$. Remove clocks that are always frozen before counting $N$. Assume
$$
 \sum_{i=1}^{\infty}\frac1{\rho_i}<\infty .
$$
Let $d$ be the full passing fraction, $S$ the number of survivors among $L$ consecutive parameter values, $R$ the number of accessible prohibitions and $\Delta=S-Ld$. For a cut after $J$ clocks write $d_J$ for the passing fraction there and $R_{>J}$ for the number of later prohibitions. Put $C_J=(1+U)^J-1$ and $e_J=U\sum_{i>J}1/\rho_i$.

### RATE.LEM002 · The two sides of the error have different scales {#RATE.LEM002}

For $0\le J\le N$,
$$
 Ld_J-C_J-R_{>J}-Le_J\le S\le Ld_J+C_J,
 \qquad 0\le d_J-d\le e_J .
$$
Thus the excess is at most $C_J+Le_J$. A deficit can be larger by at most another $R_{>J}$. In particular as $N\to\infty$, uniformly in the allowed reductions, origins and menus,
$$
 L/N\to\infty\quad\Longrightarrow\quad S/(Ld)\to1 .
$$

**Proof.** The count before the cut has absolute error at most $C_J$ by [inclusion and exclusion](#TARIFF.THM002). Each later class hits at most $1+L/\rho_i$ sites, by division with remainder. The union bound also controls its loss of full-period mass. The floor is positive by the [product argument](#RATE.THM001). Divide by $L$, use $R_{>J}\le UN$, take the limit with $J$ fixed and then send $J$ to infinity. ∎

For example, on any of the four prime-index lists above, $N\le\pi(p/2)$. Lengths growing faster than $p/\log p$ suffice for uniform relative accuracy however the nonzero step varies. This is a statement about **mask survivors** on the progression. A term with a single genuine divisor candidate need not have many actual divisors.

### RATE.THM002 · The sharp number of survivors at linear length {#RATE.THM002}

Prescribe $0\le d_0<1$ and require $d\ge d_0$. Let $\mathcal D$ be the set of densities achievable by finitely many allowed clocks, taking no prohibitions elsewhere. The empty choice gives one. Define
$$
 e=\inf\{v\in\mathcal D:v\ge d_0\},\qquad
 \eta=\inf\{v\in\mathcal D:v>d_0\}.
$$
These are positive. Allow all permitted choices and let $S_{\min}(N,L)$ be the minimum survivor count. For $L/N\to\alpha$ with $0<\alpha<\infty$,
$$
 \boxed{\quad \frac{S_{\min}(N,L)}{N}
       \longrightarrow \min\{\alpha e,\ (\alpha\eta-U)_+\}.\quad}
$$
In the absence of a density requirement, $e=\eta$ equals the infimum of the products of the allowed local factors. In particular with arbitrary steps this is $\delta$ from [RATE.THM001](#RATE.THM001).

**Proof of the lower estimate.** At any fixed cut $J$, if no later class is used then $d_J=d\ge e$ and $S\ge Le-C_J$. Otherwise the proper multiplicative factors imply $d_J>d\ge d_0$ and hence $d_J\ge\eta$. In that case [the two-sided estimate](#RATE.LEM002) gives
$$
 S\ge\max(0,L\eta-C_J-U(N-J)-Le_J).
$$
Take the lower limit of the smaller bound after division by $N$, then let $J$ grow.

**Proof of attainability.** Fix any finite configuration of density $v\ge d_0$. Leaving every later clock unused gives $vL+O_v(1)$ survivors, with a constant depending on the chosen finite configuration. Approaching $e$ gives the first upper bound.

For the other upper bound begin with a fixed finite configuration of density $v>d_0$. Extend its list by unused clocks to a fixed $J$ so large that $e_J<v-d_0$ and $\rho_i>U$ thereafter. At each new clock pick a nonfrozen reduction, choose up to $U$ still surviving sites and forbid their parameter residues. This erases those sites. Coincidences can save prohibitions. Each chosen residue is available by [the pullback](#RATE.PROP001). Even charging the entire remaining tail leaves density above $d_0$. Thus the remaining count is at most
$$
 \max(0,Lv+C_J-U(N-J)).
$$
First take the upper limit divided by $N$, then approach $\eta$ from the allowed set. ∎

### RATE.COR001 · The exact linear price of an empty row {#RATE.COR001}

Let $G_N$ be the longest empty consecutive row obtainable with the stated floor. For a prescribed length $L$ write $R_{\min}(N,L)$ for the least number of accessible prohibitions needed to empty it. Then
$$
 \boxed{\quad \frac{G_N}{N}\longrightarrow\frac U\eta,\qquad
 \frac{R_{\min}(N,L)}L\longrightarrow\eta
 \quad\text{if }L\to\infty,\quad \limsup L/N<U/\eta .\quad}
$$
These are extrema over the permitted menus. A step and a list of forbidden values already fixed by the arithmetic need not achieve either optimum.

**Proof.** For $\alpha>U/\eta$ the [survivor minimum](#RATE.THM002) is eventually positive at length $\lceil\alpha N\rceil$. For $\alpha<U/\eta$ choose the finite density $v>d_0$ in its construction with $\alpha v<U$. The maximum bounding the remaining count is eventually exactly zero, which is stronger than a vanishing fraction. This proves the gap limit.

For any growing void and any fixed $J$, the first $J$ clocks cannot account for the whole loss since $Ld_J-C_J$ grows without bound. At least one later prohibition occurs. Hence $d_J\ge\eta$ and $R\ge L(\eta-e_J)-C_J$. For the reverse inequality choose $v$ arbitrarily close to $\eta$ with $v\limsup L/N<U$. The construction deletes at least one current survivor per new prohibition. It uses at most $UJ+vL+C_J$ classes, and the number of clocks suffices by the strict inequality. Take the limits in that order. ∎

### RATE.EX001 · A jump at two thirds {#RATE.EX001}

Take one prohibition at most per Mersenne modulus $2^q-1$ in increasing prime order, with unit step. Write
$$
 A=\prod_{q\ge3,\ q\ \mathrm{prime}}\left(1-\frac1{2^q-1}\right).
$$
The sum of the reciprocal moduli on this tail is at most $\tfrac87\sum_{n\ge3}2^{-n}=2/7$, so $A\ge5/7>2/3$. With no floor the asymptotic gap per clock is $3/(2A)$. At $d_0=2/3$ the two infima in [RATE.THM002](#RATE.THM002) are $e=2/3$ and $\eta=A$. Indeed a single mark on the first clock leaves precisely two thirds. To have any margin for later marks one must leave it untouched. The limiting gap per clock is therefore $1/A$.

In fact the gap rate jumps at that floor. As the floor approaches two thirds from below, $\eta$ is squeezed between the floor and two thirds by the first mark alone. The rate tends to $3/2$. Exactly at the threshold it falls to at most $7/5$. The seven-site and four-site rows at the opening are finite examples of this change. ∎

| Problem | Window | Density | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [One-sided prices](#chart-rate-tail) | $L$ sites | $d_J$ at cut | $J\log(1+U)$ | $R_{>J}$ | Excess at most $C_J+Le_J$ |
| [Long rows](#chart-rate-long) | $L/N\to\infty$ | $d>0$ uniformly | None | $UN$ | Relative error tends to zero |
| [Linear survivor count](#chart-rate-linear) | $L\sim\alpha N$ | $d\ge d_0$ | None | $U$ per axis | Minimum per clock $\min(\alpha e,(\alpha\eta-U)_+)$ |
| [Longest gap](#chart-rate-gap) | $N$ clocks | Strict infimum $\eta$ | None | $U$ per axis | $G_N/N\to U/\eta$ |
| [Fewest actual prohibitions](#chart-rate-classes) | Below the gap threshold | Same | None | $R_{\min}$ | $\eta$ per site in the limit |
| [Five clocks](#chart-rate-five) | Initial Mersenne list | Proper | None | Five classes | Seven empty sites at most |
| [Five clocks at two thirds](#chart-rate-four) | Same | $d\ge2/3$ | None | One per axis | Four empty sites at most |
| [A jump in the price](#chart-rate-jump) | Growing Mersenne list | Floor rises to $2/3$ | None | One per axis | Rate falls from $3/2$ to $1/A$ |
