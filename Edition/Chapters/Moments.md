# How often must the same site be struck?

Suppose every site of an interval is struck. If a clock hits a site already struck, the second hit does nothing to empty the interval. We can measure the waste even when we cannot predict the location of a single collision.

Here is a test with a numerical answer. Keep at least $e^{-3/2}$ of a whole turn alive. Allow any pairwise coprime clocks and any placements. With **130 forbidden classes**, every interval of ten million sites contains **at least 17,878 survivors**. The first-moment bound gives zero in this example. We will use the intersections of two and three clocks as well.

## Discrepancy blowout chart

Use the [effective clocks](#TARIFF.LEM001) in the progression parameter. Clock $i$ has modulus $n_i\ge2$ and $t_i>0$ forbidden residues. Put $x_i=t_i/n_i$, $R=\sum_i t_i$, $d=\prod_i(1-x_i)$ and require $d\ge e^{-a}$ for a fixed $a>0$. Let $N$ be an upper bound on the number of active clocks. Write $L$ for the number of consecutive sites, $S$ for the surviving count. Every void loses $Ld$.

Here are **necessary** prices. The exponents come from polynomial tests on integer counts. Sharpness of a polynomial test does not guarantee that any actual menu attains its price.

| Problem | Window | Passing fraction | Log cost $a$ | Required classes $R$ at least of order | Loss |
|---|---|---|---|---|---|
| [One count](#chart-moment-one) | $L$ sites | $d\ge e^{-a}$ | $0<a<1$ | $L$ | $Ld$ |
| [First boundary](#chart-moment-edge) | Same | Same | $a=1$ | $\max\{L/N,\sqrt{L\log L}\}$ | $Ld$ |
| [Three moments](#chart-moment-cube) | Same | Same | $1<a<2$ | $L^{1/3}$ | $Ld$ |
| [Second boundary](#chart-moment-two) | Same | Same | $a=2$ | $\max\{(L/N)^{1/3},(L\log L)^{1/4}\}$ | $Ld$ |
| [Five moments](#chart-moment-five) | Same | Same | $2<a<b_2$, $b_2=3.117135\ldots$ | $L^{1/5}$ | $Ld$ |
| [All odd degrees](#chart-moment-law) | Same | Same | $b_{m-1}<a<b_m$ | $L^{1/(2m+1)}$ | $Ld$ |
| [At a boundary](#chart-moment-critical) | Same | Same | $a=b_m$, $r=2m+1$ | $\max\{(L/N)^{1/r},(L\log L)^{1/(r+1)}\}$ | $Ld$ |

Take $b_{-1}=0$. Denote the expression in the fifth column by $\mathcal R_a(L,N)$, omitting the $N$ term if there is no cap. The proof gives $b_m\ge m+1$. Thus for a bound needing no root calculation one may always use $R\gg_a L^{1/(2\lfloor a\rfloor+1)}$.

![Lower bounds for the power of the interval length in the required class count. The first three drops are at log costs one, two and about 3.117. Filled circles mark the separate boundary estimates.](../Figures/moments.svg)

## A finite bound, before any limit

### MOMENT.LEM001 · Count a strike with a positive random multiplicity {#MOMENT.LEM001}

A polynomial $F$ of degree $r\ge1$ is a test if $F(0)=1$ and $F(j)\le0$ at every positive integer. Write $\Delta F(j)=F(j+1)-F(j)$, and for $X$ of Poisson law with mean $a$ define
$$
 G_F(a)=\mathbb E F(X)
       =\sum_{j=0}^r\Delta^j F(0)\frac{a^j}{j!}.
$$
The equality follows by expanding in $\binom Xj$ and summing the Poisson series. Put $c=a/(1-e^{-a})$. With $[z^j]$ denoting a coefficient, define the polynomial in $R$
$$
 D_{F,a}(R)=\sum_{j=1}^r \lvert\Delta^j F(0)\rvert
 [z^j]\,e^{az}\left(\exp\left(cR\frac{e^{az}-1}{a}\right)-1\right).
$$
Then
$$
 \boxed{S\ge L G_F(a)-D_{F,a}(R).} \tag{M1}
$$
In particular, $G_F(a)>0$ forces $R\gg_{a,F} L^{1/r}$ in a void. Replacing $c$ by any larger number is safe.

**Proof.** Set $\lambda_i=-\log(1-x_i)$ and $\lambda_0=a-\sum_i\lambda_i\ge0$. At each site use the actual indicators $B_i$ of a strike. Independently give each struck clock a mark $Y_i$ of Poisson law of mean $\lambda_i$ conditioned to be positive. Include an independent ordinary Poisson count $Y_0$ of mean $\lambda_0$. Put
$$
 Z=Y_0+\sum_i B_iY_i.
$$
The marks only evaluate a polynomial. They never alter which physical sites survive. On a complete turn the $B_i$ are independent with means $x_i$ by CRT. Thus $B_iY_i$ restores the missing zero atom and $Z$ is exactly Poisson of mean $a$. On the interval, $F(Z)\le\mathbf1_{\{\text{site survives}\}}$ pointwise.

For any polynomial of degree at most $r$ the difference between the interval average of its marked value and the complete-turn expectation is at most $D_{F,a}(R)/L$ in absolute value, using its own differences in $D$. To see this, condition on the indicators. The generating function of the binomial moments is
$$
 \mathbb E[(1+z)^Z\mid B]=e^{\lambda_0z}
  \prod_i\left(1+B_i\frac{e^{\lambda_i z}-1}{x_i}\right).
$$
A monomial $\prod_{i\in J} B_i$ with $J$ nonempty counts $\prod_{i\in J}t_i$ disjoint classes modulo $\prod_{i\in J}n_i$. Euclidian division leaves a rounding error of less than one per class. Multiply that error by the corresponding nonnegative series coefficient. Since $\lambda_i/x_i\le c$ by monotonicity and $\lambda_i\le a$, each factor $(e^{\lambda_i z}-1)/x_i$ is bounded coefficient by coefficient by $c(e^{az}-1)/a$. In expanding the product, $\sum_{\#J=k}\prod_{i\in J}t_i\le R^k/k!$. The empty selection has zero error. Multiply by $\lvert\Delta^j F(0)\rvert$ and sum to get the claimed error, hence (M1). ∎

**Example.** Take $F(x)=(1-x)(1-x/3)(1-x/4)$. Only integer signs matter. The consecutive roots at three and four allow the polynomial to be positive between them. The first three differences at zero are $-1,5/6,-1/2$, so
$$
 G_F(a)=\frac{(2-a)(a^2-3a+6)}{12}.
$$
At $a=3/2$ this gives $5/32$ and we may use $c=2$ since $e^{3/2}>4$. Thus every such interval satisfies
$$
 \boxed{S\ge\frac{5L}{32}-\frac{2R^3}{3}-\frac{14R^2}{3}-\frac{67R}{8}.} \tag{M2}
$$
At $R=130$ the three deductions total $18535465/12$. The opening claim follows by rounding the lower bound up. At $R=131$ this particular test ceases to certify a survivor. That does not exhibit a void.

<!-- moments-lab -->

## How far does a fixed degree reach?

### MOMENT.THM001 · An explicit test at every odd degree {#MOMENT.THM001}

For any integer $m\ge0$ set
$$
 Q_m(x)=[z^m]e^{az}(1-z)^{x-2},\qquad
 F(x)=(1-x)\frac{Q_m(x)^2}{Q_m(0)^2}.
$$
Then $F$ is a test of degree $2m+1$ and
$$
 G_F(a)=\frac{m+1-a}{Q_m(0)},\qquad
 Q_m(0)=\sum_{j=0}^m(m+1-j)\frac{a^j}{j!}. \tag{M3}
$$
In particular $a<m+1$ forces $R\gg_a L^{1/(2m+1)}$ in a void when $m$ is chosen as a function of $a$.

**Proof.** The leading coefficient of $Q_m$ is $(-1)^m/m!$ and its value at zero is positive. For $X$ of Poisson mean $a$ the series for $\mathbb E[(1-X)Q_m(X)^2]$ comes from
$$
 \mathbb E[(1-X)e^{a(z+w)}(1-z)^{X-2}(1-w)^{X-2}]
 =\frac{e^{azw}(1-a(1-z)(1-w))}{(1-z)^2(1-w)^2}.
$$
Taking $[z^mw^m]$ gives $\sum_{j=0}^m((m+1-j)^2-a)a^j/j!$. Subtract $(m+1-a)Q_m(0)$. The two terms left inside the sum have coefficients $-j(m+1-j)$ and $a(m-j)$. They cancel by shifting the index. Divide by $Q_m(0)^2$ and apply (M1). ∎

### MOMENT.THM002 · Adjacent integer roots and the limiting degree {#MOMENT.THM002}

Let $b_m$ be the supremum of positive $a$ for which a test of degree at most $2m+1$ has nonnegative mean. Then
$$
 m+1\le b_m\le(\sqrt m+1)^2,\qquad b_m<b_{m+1}. \tag{M4}
$$
The best mean is positive below $b_m$ and zero at $b_m$. Allowing degree $2m+2$ changes neither optimum. At the boundary some optimal test has the form
$$
 F(x)=(1-x)\prod_{i=1}^m(1-x/h_i)(1-x/(h_i+1)),
 \qquad h_1\ge2,\quad h_{i+1}\ge h_i+2 \tag{M5}
$$
with integer $h_i$. For $m=0$ the product is empty.

**Proof.** At fixed $a>0$, the feasible tests with a prescribed degree cap and mean at least a fixed lower bound form a compact set if nonempty. Only the atom at zero contributes positively. Thus each negative contribution is bounded in absolute value, in particular at each integer up to the cap. Interpolation bounds all the coefficients, and all constraints are closed. Maximize the mean and choose an extreme maximizer, for instance by maximizing the squared coefficient norm on the maximizing face.

An even degree has negative leading coefficient, hence a negative real root $-u$. Division by $1+x/u$ strictly improves the mean. Any degree at most $2m-1$ can be improved by multiplying the test by $(1-x/h)(1-x/(h+1))$ for a sufficiently large integer $h$. Indeed $\mathbb E[XF(X)]<0$ and the quadratic coefficient is only $O(h^{-2})$. Thus the maximizing degree is $r=2m+1$ with either cap.

If there were fewer than $r$ distinct positive integer zeros, perturb in both directions by a small multiple of $x$ times the product of $x-j$ over those zeros. The perturbing polynomial has degree at most $r$. Its ratio to $F$ is bounded on the remaining positive integers, so both perturbations are feasible. Their average is maximal, so both are maximal, contradicting extremality. The first root must be one and every subsequent positive interval must lie between consecutive integers. This proves (M5).

Write $g(x)=\prod_i(x-h_i)$. A nonnegative mean in (M5) implies
$$
 \mathbb E[g(X)g(X-1)]\ge a\,\mathbb E[g(X)g(X+1)]
$$
by shifting the Poisson sum. In the Poisson square norm on polynomials of degree at most $m$, $\Delta$ has norm at most $u=\sqrt{m/a}$. Indeed the polynomials $C_j(x)=[z^j]e^{-az}(1+z)^x$ are orthogonal with squared norms $a^j/j!$, by taking the expected product of two generating functions to get $e^{azw}$. Also $\Delta C_j=C_{j-1}$ for $j>0$, and $\Delta C_0=0$. If $a>m$, the forward shift $I+\Delta$ has inner product with $g$ against $g$ at least $(1-u)\|g\|^2$. Its inverse has norm at most $1/(1-u)$ by the finite geometric series. Consequently $a(1-u)^2\le1$, giving the upper bound. For $a\le m$ it holds directly.

For each fixed test, $e^aG_F(a)=1-\sum_{j\ge1}\lvert F(j)\rvert a^j/j!$ decreases strictly from one to negative values. The lower bound follows from (M3). Interpolation as above is uniform for $a$ in a compact subinterval of $(0,\infty)$, so a sequence approaching the supremum yields an attaining test. Its mean must be zero by continuity. The extra pair of distant roots used above now gives strictly positive mean at the next degree. ∎

### MOMENT.PROP001 · Certifying a boundary by a law supported away from zero {#MOMENT.PROP001}

Let $D$ be the set of roots in (M5) and $P_D(x)=\prod_{j\in D}(j-x)$. Let $\rho$ be the unique positive root of $\mathbb E_\rho P_D(X)=0$, where the subscript specifies the Poisson mean. Then $\rho=b_m$ exactly when
$$
 w_j=\frac{\mathbb E_\rho P_{D\setminus\{j\}}(X)}
 {P_{D\setminus\{j\}}(j)}\ge0 \qquad(j\in D). \tag{M6}
$$

**Proof.** Uniqueness follows from the strict decrease after multiplication by $e^\rho$. Interpolate a polynomial of degree at most $r$ on these $r$ roots. The residual is a multiple of $P_D$, hence has zero expectation. The Lagrange basis gives precisely the weights in (M6). They sum to one by testing the constant. When nonnegative they therefore reproduce all $r$ moments with a law on positive integers. Every test of this degree cap has nonpositive mean and (M5) attains zero.

Conversely, if $\rho=b_m$, reduce the value of (M5) at $j$ by $\epsilon>0$ while fixing the values at zero and the other roots, using interpolation of degree at most $r$. The bounded ratio argument again makes this feasible for small $\epsilon$. The mean changes by $-\epsilon w_j$ by the interpolation identity on $D$. Maximality forces $w_j\ge0$. ∎

Here are the first boundaries, rounded down to six decimal places after the two exact integers. Each $h$ in the last column represents both $h$ and $h+1$. The root at one is always present.

| $m$ | Degree | $b_m$ | Lower members $h$ |
|---|---|---|---|
| 0 | 1 | 1 | — |
| 1 | 3 | 2 | 3 |
| 2 | 5 | 3.117135 | 3, 7 |
| 3 | 7 | 4.143770 | 3, 6, 11 |
| 4 | 9 | 5.238078 | 3, 6, 10, 14 |
| 5 | 11 | 6.291643 | 3, 6, 9, 13, 18 |
| 6 | 13 | 7.309039 | 3, 6, 9, 13, 17, 22 |
| 7 | 15 | 8.337581 | 3, 6, 9, 12, 16, 20, 25 |
| 8 | 17 | 9.319684 | 3, 6, 9, 12, 15, 19, 24, 29 |
| 9 | 19 | 10.323642 | 3, 6, 8, 11, 15, 18, 22, 27, 33 |
| 10 | 21 | 11.349467 | 3, 5, 8, 11, 14, 18, 22, 26, 31, 37 |

For instance at $a=2$ the law with probabilities $2/3,1/3$ at one and four matches the first three moments. At the next boundary the polynomial equation is
$$
 a^5-13a^4+82a^3-306a^2+672a-672=0.
$$
The [integer certificate](#moments-certificate) uses falling factorial coefficients. Multiplication by $h-x$ sends $p_j$ to $(h-j)p_j-p_{j-1}$. Replacing each falling factorial by $a^j$ then computes its Poisson expectation. Rational bisection and interval bounds verify (M6) without relying on the printed decimals.

## Why a boundary still costs classes

### MOMENT.THM003 · An extra strike at a root {#MOMENT.THM003}

Suppose a fixed test of degree $r$ has $G_F(a)=0$. Every void as $L\to\infty$ requires
$$
 R\gg_{a,F}\max\{(L/N)^{1/r},(L\log L)^{1/(r+1)}\}. \tag{M7}
$$
This distinguishes actual clocks from arbitrary laws matching finitely many moments.

**Proof.** A sequence contradicting the bound may be taken to have $R^r/L\to0$, since the displayed maximum is $O(L^{1/r})$. We have $R\to\infty$ by [the finite class expansion](#TARIFF.THM002). Choose a uniform site and use the marks in [MOMENT.LEM001](#MOMENT.LEM001). Since $Z\ge1$ throughout the void, polynomial transfer gives
$$
 0\le\mathbb E[-F(Z)]\ll R^r/L,\qquad
 \mathbb E[-F(Z+1)]\longrightarrow\mathbb E[-F(X+1)]>0.
$$
The last inequality uses full Poisson support. On positive integers $j$ with $F(j)\ne0$ the ratio $F(j+1)/F(j)$ is bounded. Hence a fixed positive probability lies in the finite set of roots $j$ with $F(j+1)<0$.

For any small fixed $\epsilon>0$, clocks with $x_i<\epsilon/N$ together hit at most $\epsilon L+R$ sites by Euclidian division. We can also discard all clocks with $n_i>CR$ at a cost of at most $L/C+R$ sites. Those with $n_i\le CR$ have distinct least prime divisors and number at most $\pi(CR)\ll_C R/\log R$. Among them, the clocks with $x_i<\epsilon\log R/R$ together hit at most $O_C(\epsilon)L+R$ sites. Choose $C$ large and then $\epsilon$ small. Outside these exceptional sites a positive part of the root probability remains. Select a struck clock there before observing any marks. Its $x_i$ is at least $\epsilon\max\{1/N,\log R/R\}$.

At each such site, increase the chosen mark by one. For an outcome with $Z=j$ this is an injection into outcomes with $Z=j+1$. The ratio of probabilities is $\lambda_i/(Y_i+1)\ge x_i/(j+1)$. Different roots have different targets. Thus the finite set of strictly negative target values gives
$$
 R^r/L\gg\mathbb E[-F(Z)]\gg\max\{1/N,\log R/R\}.
$$
The second term first gives $R^{r+1}\gg L$, then $\log R\gg\log L$. This proves (M7). ∎

At $a=1$ the linear test gives the first boundary in the chart. The [prime packing bound](#BUDGET.THM005) gives the more precise coefficient $2/3$ in front of $\sqrt{L\log L}$ to leading order.

## Exact averaging inside a short interval

### MOMENT.THM004 · The shortest law uniform on every clock {#MOMENT.THM004}

A probability law on consecutive sites that reads uniformly on each individual clock requires length at least
$$
 T=1+\sum_i(n_i-1).
$$
At that length it is unique up to translation. For a nonempty clock list and $L\ge T$ we have
$$
 S\ \ge\ \max\{L-T+1,\max_i n_i\}\left(1-\sum_i x_i\right)_+ . \tag{M8}
$$
In particular a void is impossible there when $a\le1$. In fact, by concavity of $1-e^{-x}$, padding with zero costs up to the integer cap $N$ gives
$$
 \sum_i x_i\le N(1-e^{-a/N})<a.
$$

**Proof.** Translate the support to start at zero. Its probability generating polynomial must vanish at every nontrivial $n_i$th root of unity by uniformity. The clocks are coprime, so all these roots are distinct. Their number bounds the degree below. Convolving independent uniform laws on $0,\ldots,n_i-1$ attains this degree, and normalization at one fixes the polynomial. Convolve also with the uniform law of length $L-T+1$. The largest atom is at most the smallest of the largest atoms of these factors, since convolution takes averages of translates. The union bound on the strikes now gives (M8). ∎

**Example.** On clocks three and five the weights on seven successive sites are $1,2,3,3,3,2,1$ divided by fifteen. For one forbidden tick on each, at least $\lceil5(1-1/3-1/5)\rceil=3$ sites pass. The comparison uses the whole weight of each struck site, even when two clocks strike together.

### MOMENT.COR002 · Removing the rounding error in several moments {#MOMENT.COR002}

With $s$ active clocks take $k=\min(r,s)$ and put
$$
 T_r=1+\sum_{\#J=k}\left(\prod_{i\in J}n_i-1\right).
$$
For $L\ge T_r$ every degree $r$ test gives $S\ge(L-T_r+1)G_F(a)$. Even at $G_F(a)=0$ there is a survivor.

**Proof.** Convolve one uniform law of length $\prod_{i\in J}n_i$ for each such $J$ and one of length $L-T_r+1$. The readings on every set of at most $r$ clocks are jointly uniform by CRT, because one factor already achieves this. In the proof of (M1) only such sets occur. Thus the marked mean is exactly $G_F(a)$ under these site weights, with largest atom at most $1/(L-T_r+1)$. In a void the marked value is nonpositive everywhere. At each site some struck clock has a positive mark of unbounded support and the polynomial is strictly negative at all sufficiently large integers. This makes its expectation strictly negative. ∎

### MOMENT.COR001 · Three exponential windows that cannot be emptied {#MOMENT.COR001}

Take $p$ a sufficiently large odd prime, any subset of prime indices $q\le p/2$, and the Fibonacci, Pell or companion Lucas clocks of [TARIFF.PROP003](#TARIFF.PROP003), with any progression reduction. At $L=\lfloor B^{p/2}\rfloor$, using the corresponding growth base $B$, every placement satisfies
$$
 S\gg_a L\quad(0<a<1),\qquad S\gg L/\pi(p/2)\quad(a=1). \tag{M9}
$$
There is **no** bound on the individual menu sizes beyond the common density requirement.

**Proof.** Step reduction only shortens the clocks. For the original lengths the index two costs $O(1)$. If no odd index remains there is nothing more to estimate. The odd indices are spaced at least two apart. For Fibonacci and Pell the recurrence formula gives
$$
 \frac{\sum_i n_i}{B^{p/2}}\le
 \frac{B^{-1/2}}{(B+1/B)(1-B^{-2})}+o(1)<0.58
$$
eventually, using $B=\varphi$ and $B=1+\sqrt2$ respectively. For Lucas, $V_q<\varphi^q$ at odd $q$. If the largest odd index $q$ is at most $(p-3)/2$, the ratio is at most $\varphi^{-3/2}/(1-\varphi^{-2})+o(1)<0.79$. Otherwise $p=2q+1$ forces $q\equiv2\bmod3$ for large primes. Then $q-2$ is composite. The ratio is at most
$$
 \varphi^{-1/2}\left(1+\frac{\varphi^{-4}}{1-\varphi^{-2}}\right)+o(1)<0.98 .
$$
Thus $L-T+1\gg L$. Apply (M8) with $N=\pi(p/2)$ and use $1-N(1-e^{-1/N})\sim1/(2N)$. ∎

The [shorter Mersenne window](#chart-mask-mersenne) needs its own length check. If $\sum_i(n_i-1)<L$ then (M8) still excludes a void at $a\le1$. At the other extreme one available clock of length at least $L/(1-e^{-a})$ suffices for a void with **exactly** $L$ prohibitions by covering those sites on that clock alone. Neither calculation tests whether an eligible integer divides the term.

| Problem | Window | Passing fraction | Log cost | Required budget or obstruction | Loss in a void |
|---|---|---|---|---|---|
| [Finite cubic test](#chart-moment-finite) | $10^7$ | $d\ge e^{-3/2}$ | $3/2$ | $R\ge131$ | $Ld$ |
| [Boundary certificate](#chart-moment-roots) | $L$ sites | $d\ge e^{-b_m}$ | $b_m$ | (M6) identifies the boundary for (M7) | $Ld$ |
| [Uniform reading](#chart-moment-short) | $L\ge T$ | $d\ge e^{-1}$ | $\le1$ | impossible | $Ld$ |
| [Several readings](#chart-moment-joint) | $L\ge T_r$ | $d\ge e^{-a}$ | $a\le b_m$, $r=2m+1$ | impossible | $Ld$ |
| [One long clock](#chart-moment-long) | $L$ | $d\ge e^{-a}$ | $a>0$ | $L$ suffices under the length condition | $Ld$ |
