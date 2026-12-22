# How fast the prime mask loses precision

Take a prime cutoff $p$ and let $q$ be the next prime. A survivor in $[2,X)$ has all its prime factors at least $q$. The [first false positive](#PARK.THM002) is $q^2$. A survivor chosen at random from a much deeper window is almost certainly composite. We will measure the loss of precision even when the number of possible factors has no fixed bound.

Count factors with multiplicity. For $X=q^u$ write $B_k(q,X)$ for the number of survivors with exactly $k$ factors. The [fixed-exponent formula](#PARK.THM006) has coefficients $c_k(u)$. We will control the **sum of the absolute errors** over all $k$. This controls every grouping of the layers, even a grouping selected after the counts are known.

**Count the factors at one small cutoff.** With $p=3$, $q=5$ the exact recursion of [PARK.THM002](#PARK.THM002) gives the following counts on $[2,5^u)$. The right endpoint is excluded. Including it would add one product with $u$ factors.

| $u$ | Survivors | Primes | Two factors | Three | Four | Five | Six | Seven |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 40 | 28 | 12 | 0 | 0 | 0 | 0 | 0 |
| 4 | 207 | 112 | 81 | 14 | 0 | 0 | 0 | 0 |
| 5 | 1040 | 443 | 457 | 125 | 15 | 0 | 0 | 0 |
| 6 | 5207 | 1819 | 2329 | 892 | 152 | 15 | 0 | 0 |
| 7 | 26040 | 7669 | 11523 | 5431 | 1234 | 168 | 15 | 0 |
| 8 | 130207 | 33116 | 55835 | 31094 | 8514 | 1457 | 176 | 15 |

At $u=5$, two-factor products already outnumber primes. At $u=8$ products with three factors alone account for 31,094 of the 97,091 false positives. A bound for the first layer would miss much of the discrepancy here.

## The continuous layer counts

### LAYER.LEM001 · Marking one factor by its logarithm {#LAYER.LEM001}

Define $J_0(v)=1$ for $v\ge0$. For $j\ge1$ put
$$
 J_j(v)=\frac{1}{j!}
 \int_{\substack{t_i\ge1\\\sum t_i\le v}}\prod_{i=1}^j\frac{dt_i}{t_i}.
$$
For $u\ge1$ take $c_1(u)=1$ and extend $c_k(u)$ by zero at $1\le u\le k$ for $k\ge2$. Then
$$
 c_k(u)=J_{k-1}(u-1),\qquad
 G(z,u)=\sum_{k\ge1}z^kc_k(u),\qquad
 \omega(u)=G(1,u)/u .
$$

Indeed in the integral of [PARK.THM006](#PARK.THM006), let $t_k=u-\sum_{i<k}t_i$. Write its numerator $u$ as $\sum t_i$. Each summand cancels one factor in the denominator. The $k$ integrals are equal since interchanging $t_i$ and $t_k$ preserves the absolute Jacobian. This yields the identity. The same symmetry on slices of fixed total $v$ gives $vJ_j'(v)=J_{j-1}(v-1)$ for $v>1$. Thus
$$
 G(z,u)=z\quad(1\le u\le2),\qquad
 \partial_u G(z,u)=z\,G(z,u-1)/(u-1)\quad(u>2).
$$
In particular $1/2\le\omega(u)\le1$. Starting from $1/u$ on $[1,2]$, integrate the derivative one unit at a time. The value of $\omega$ on the next unit interval is a weighted average of an endpoint and preceding values. This is the [Buchstab function](#CH22.THM005).

For an absolutely summable power series $A(z)=\sum a_jz^j$ use $\|A\|=\sum |a_j|$. Multiplication is submultiplicative for this norm. Write $\ell=\log q$ throughout.

### LAYER.THM001 · A single error bound for all the layers {#LAYER.THM001}

For every prime cutoff and every real $u\ge2$,
$$
 \boxed{\quad
 \left\|\frac{\log X}{X}\sum_{k\ge1}B_k(q,X)z^k
              -A_q(z)G(z,u)\right\|\ll\frac1\ell .
 \quad} \tag{L1}
$$
The implied constant is absolute. The factor $A_q$ depends only on the cutoff. With $r$ always prime set
$$
 \begin{aligned}
 b_1&=\lim_{y\to\infty}
 \left(\sum_{q\le r\le y}\frac1r-\log\frac{\log y}{\ell}\right),\\
 b_m&=\frac1m\sum_{r\ge q}r^{-m}\quad(m\ge2),\qquad
 A_q(z)=\exp\!\left(\sum_{m\ge1} b_m z^m\right).
 \end{aligned}
$$
Here $A_q(1)=e^\gamma\ell\prod_{r<q}(1-1/r)$, where $\gamma$ is Euler's constant. This follows by taking logarithms in Mertens' product theorem. The coefficients of $A_q$ can have signs.

In particular for **any** fixed $N\ge1$ and uniformly in $u\ge2$,
$$
 \boxed{\quad
 \sum_{k\ge1}\left|\frac{\ell}{X}B_k(q,X)-\frac{c_k(u)}u\right|
 \ll_N \frac{1}{u\ell}+\ell^{-N} .
 \quad} \tag{L2}
$$
The analytic input is the logarithmic prime number theorem remainder used in [Chapter 20](#CH20.THM004). The constants in (L2) may depend on $N$. This is an absolute error in units of $X/\ell$. For example, a layer just entering at $q^k$ can begin with a single product. The estimate gives no relative accuracy on that scale.

**Proof. Step 1. Reciprocal weights.** Put $\tau_r=\log r/\ell$. Write $\delta_t$ for unit mass at $t$. For measures on the nonnegative line use convolution, which adds the locations and multiplies their weights. Define
$$
 \begin{aligned}
 D&=\sum_{r\ge q}\sum_{m\ge1}\frac{z^m}{m r^m}\delta_{m\tau_r},\\
 V&=z\,1_{[1,\infty)}(t)\frac{dt}{t}
        +\left(\sum_{m\ge1}b_mz^m\right)\delta_0,\qquad
 R(v)=(D-V)([0,v]).
 \end{aligned}
$$
For each $N\ge1$,
$$
 \|R(v)\|\ll_N \ell^{-N}(1+v)^{-2}\quad(v\ge0),\qquad
 \sum_{m\ge1}|b_m|\ll_N\ell^{-N}. \tag{L3}
$$
For $m=1$ integrate $1/t$ against the prime counting function. Subtract the integral against $dt/\log t$. With $\pi(t)-\operatorname{li}(t)=O_B(t/\log^B t)$, the remaining tail from $y\ge q$ is $O_B((\log y)^{1-B})$ by integration by parts. The lower endpoint contributes at most an extra $1/q$. This proves convergence, the estimate on $b_1$ and the tail bound at $y=q^v$ for $v\ge1$ by choosing $B\ge N+3$. Below one the discrepancy is just $-b_1$. For $m\ge2$ the omitted mass for $r^m>q^v$ is at most
$$
 q^{-v/4}\sum_{n\ge q}\sum_{m\ge2}n^{-3m/4}\ll q^{-v/4-1/2}.
$$
This proves (L3), including the bound on all higher $b_m$. Exponentiation gives $\|A_q-1\|\ll_N\ell^{-N}$.

Write $\exp_*D=\sum_{j\ge0}D^{*j}/j!$, with term $\delta_0$ at $j=0$. On any bounded interval these series converge in absolute mass since all measures are supported on the nonnegative line. At each prime the exponential sums the geometric series. Consequently, with $\Omega(b)$ denoting the number of factors with multiplicity,
$$
 (\exp_*D)([0,v])
 =\sum_{\substack{b\le q^v\\r\mid b\Rightarrow r\ge q}}
        \frac{z^{\Omega(b)}}{b},\qquad
 (\exp_*V)([0,v])=A_q(z)\sum_{j\ge0}z^jJ_j(v).
$$
The integer one is included. Replacing the first expression by the second costs $O_N(\ell^{-N})$ in coefficient norm **independently of $v$**.

To see the uniformity, first bound the integer mass at $z=1$ through $v$. Allowing all products of primes from $q$ to $q^v$ gives $O(1+v)$ by Mertens' product theorem, also for $v<1$. The mass of each unit interval in logarithmic coordinates is actually $O(1)$. Indeed multiply the measure $\exp_*D$ by its coordinate $t$. The result is $(tD)*\exp_*D$, by distributing the sum of the coordinates in each convolution. At $z=1$ the mass of $tD$ on every unit interval is bounded. For the first powers this follows from $\sum_{r\le y}(\log r)/r=\log y+O(1)$ as proved in [CH20.PROP006](#CH20.PROP006), and the higher powers have bounded total first moment. Apply the convolution identity on $[v,v+1]$ for $v\ge1$ and divide the $O(1+v)$ bound by $v$.

The same bounds hold uniformly for the absolute masses of
$$
 W_s=\exp_*\big(sD+(1-s)V\big),\qquad 0\le s\le1 .
$$
Indeed replace the zero atom by its coefficient norm and set $z=1$ in the positive parts. The cumulative mass of the exponent before exponentiation is at most $\log(1+v)+O(1)$ by (L3). Its first moment on each unit interval is bounded by the two endpoint bounds. The preceding convolution argument therefore applies without change. Now differentiate $W_s$ in $s$ and integrate from zero to one. The cumulative difference is
$$
 \int_0^1\int_{[0,v]} R(v-t)\,W_s(dt)\,ds.
$$
Partition by unit intervals of $v-t$. The sum of the bounds in (L3) converges. This proves the claimed uniformity.

**Step 2. Returning to integer counts.** First count through $X$, including the endpoint if integral. Give each surviving integer $n$ weight $z^{\Omega(n)}\log n$. Write $\vartheta(y)=\sum_{r\le y}\log r$. Summing the log of each prime once for every power dividing $n$, the total weight is
$$
 z\sum_{\substack{b\le X/q\\r\mid b\Rightarrow r\ge q}}
 z^{\Omega(b)}\big(\vartheta(X/b)-\vartheta(q^-)\big)
 +O(X\ell/q)
$$
in coefficient norm. The error accounts for powers $m\ge2$ by $X\sum_{r\ge q}\sum_{m\ge2}(\log r)/r^m$.

We may replace $\vartheta(X/b)$ by $X/b$ with total error $O(X/\ell^2)$. The logarithmic remainder for $\vartheta$ follows by partial summation from that for $\pi$. Group the $b$ by $j\le\log_q(X/b)<j+1$ for integers $j\ge1$. Their reciprocal mass is bounded independently of $j$, so the errors sum to $O(X\sum_{j\ge1}(j\ell)^{-2})$.

For clarity, the count $N(y)$ of positive survivors through $y$, including one, satisfies $N(y)\ll1+y/\ell$. For $y\ge q$, the weighted calculation before subtracting $\vartheta(q^-)$ gives an upper bound $O(y\log_q y)$ on the sum of their logarithms by the cumulative reciprocal bound. Those above $\sqrt y$ thus number $O(y/\ell)$, and $\sqrt y\ll y/\ell$ as well. Below $q$ only one survives. Consequently the subtracted term costs $O(q+X/\ell)$, and replacing $\log n$ by $\log X$ for $n>1$ costs $\int_1^X(N(y)-1)\,dy/y\ll X/\ell$. For $X\ge q^2$ the term $q$ is absorbed. The endpoint change costs at most $\log X\ll X/\ell$.

Divide by $X$. The remaining term is $z$ times the cumulative reciprocal series at $v=u-1$. Step 1 and [the marking identity](#LAYER.LEM001) prove (L1). Divide by $u$, use $\|G\|\le u$ and (L3) to obtain (L2). ∎

### LAYER.COR001 · The precision of a mask at arbitrary depth {#LAYER.COR001}

Write $\rho(p)=\prod_{r\le p}(1-1/r)$ and let $S$ count the survivors of $[2,X)$. Let $F$ count the composite survivors. Summing (L1) and subtracting the primes gives, throughout $X\ge q^2$,
$$
 \begin{aligned}
 S&=e^\gamma\rho(p)X\omega(u)+O\!\left(\frac{X}{u\ell^2}\right),\\
 F&=e^\gamma\rho(p)X\omega(u)-\frac{X}{\log X}
       +O\!\left(\frac{X}{u\ell^2}\right).
 \end{aligned} \tag{L4}
$$
Indeed the prime count is $X/\log X+O(X/\log^2 X+q/\ell)$ by the prime number theorem, and $u\ell/q^{u-1}$ is bounded. By the [contraction of successive unit intervals](#CH22.PROP005), $|\omega(u)-e^{-\gamma}|\le1/(\lfloor u\rfloor+1)!$. Thus if $q$ and $u$ both tend to infinity at **any relative rate**, the prime fraction among survivors is asymptotic to $e^\gamma/u$. At fixed $q$ and $u\to\infty$ the fraction is asymptotic to $1/(\rho(p)\log X)$, also seen by counting complete turns.

At the first boundary, $u=2$, the precise composite count is zero. At $u=3$ the limiting precision for growing $q$ is $1/(1+\log2)$. At large $u$ nearly all permissions are false positives. A discrepancy calculation for permission alone must account for this loss before it can count primes.

## The shape of the error across all factor counts

One can ask for more than the total number of false positives. Are two and three factors still typical deep into the window? Which counts have more mass than predicted by a Poisson law? The following estimate measures even the first systematic departure from that law.

### LAYER.THM002 · The first correction to a Poisson count {#LAYER.THM002}

Choose a survivor uniformly on $[2,q^u)$ and read $K=\Omega(n)$. Put
$$
 \lambda=\log u,\quad
 a_q=b_1+\sum_{r\ge q}\frac1{r(r-1)},\quad
 w=\lambda+a_q,\qquad
 h_q=\sum_{j\ge1}\frac1{j^2}-\sum_{r\ge q}\frac1{(r-1)^2}.
$$
The second sum defining $h_q$ is over primes. In particular $h_q$ is positive and bounded away from zero since $r-1$ omits 3. Let $P_k=e^{-w}w^k/k!$ for $k\ge0$, and $P_k=0$ for $k<0$. Here $u$ tends to infinity, the estimates are uniform in $q$, and $w>0$ for all sufficiently large $u$.

Then
$$
 \boxed{\quad
 \sum_{k\ge0}\left|\Pr(K=k)-P_k+
 \frac{h_q}2(P_k-2P_{k-1}+P_{k-2})\right|
 \ll \lambda^{-5/4}.
 \quad} \tag{L5}
$$
In particular, with $\phi(x)=e^{-x^2/2}/\sqrt{2\pi}$,
$$
 \left\|\mathcal L(K)-\operatorname{Poisson}(w)\right\|_{\mathrm{TV}}
 =\frac{h_q\phi(1)+o(1)}{w}. \tag{L6}
$$
To first order the **central counts** $(k-w)^2<k$ give the entire surplus. Their complement pays the same deficit. The comparison parameter $w$ includes the arithmetic correction $a_q$. Replacing it by $\lambda$ without controlling the effect may change the leading error.

**Proof. The series on the unit circle.** From (L1) the probability generating function differs in coefficient norm by $O(1/(u\ell))$ from
$$
 \frac{A_q(z)}{A_q(1)}\frac{G(z,u)}{G(1,u)} .
$$
Indeed $G(1,u)\ge u/2$ and $A_q(1)$ is bounded away from zero. The same lower bound and (L3) control normalization even for the signed coefficients.

We first compute $G$ near $z=1$. For $|z|\le1$ one has $|G|\le u$ and $|\partial_u G|\le1$ off the junction at 2. Hence for $u\ge3$,
$$
 \left|\partial_u(u^{-z}G(z,u))\right|
 =\left|zu^{-z}\left(\frac{G(z,u-1)}{u-1}-\frac{G(z,u)}u\right)\right|
 \le C u^{-1-\operatorname{Re}z}.
$$
For $\operatorname{Re}z\ge1/2$ integration to infinity gives
$G(z,u)=C(z)u^z+O(1)$ uniformly. For $\operatorname{Re}z\le1/2$ integrate from 3 to $u$ and use $(u/t)^{\operatorname{Re}z}\le(u/t)^{1/2}$ to obtain $G=O(\sqrt u)$.

To identify $C(z)$ for $\operatorname{Re}z\ge1/2$, use the Laplace integral of the simplex series. For $s>0$ this gives
$$
 \int_1^\infty e^{-su}G(z,u)\,du
 =\frac{z e^{-s}}s
  \exp\left(z\int_1^\infty e^{-st}\frac{dt}t\right).
$$
Absolute convergence follows from the same series at $z=1$. The integral inside the exponential is $-\log s-\gamma+o(1)$ at zero. Indeed its sum with $\log s$ has derivative $(1-e^{-s})/s$ and hence a finite limit. Setting $z=1$ above and using $\omega(u)\to e^{-\gamma}$ from [CH22.PROP005](#CH22.PROP005) identifies the limit as $-\gamma$. Multiplying by $s^{1+z}$ and scaling the left integral now gives
$$
 C(z)\Gamma(1+z)=z e^{-\gamma z},\qquad C(z)=e^{-\gamma z}/\Gamma(z).
$$
Here $\Gamma(z)=\int_0^\infty t^{z-1}e^{-t}dt$. For the expansion at one, approximate $e^{-t}$ by $(1-t/n)^n$ on $[0,n]$, zero elsewhere. Dominated convergence and integration by parts give
$$
 \Gamma(z)=\lim_{n\to\infty}\frac{n^z n!}{z(z+1)\cdots(z+n)}.
$$
This product is nonzero for $\operatorname{Re}z>0$ since after subtracting the first harmonic terms the logarithm converges locally uniformly. Expanding the normalized product at $1+y$ gives
$$
 \log\Gamma(1+y)=-\gamma y+
 \frac{y^2}2\sum_{j\ge1}j^{-2}+O(|y|^3).
$$

**The arithmetic term.** The first and second derivatives of $\log A_q(z)$ at one are $a_q$ and $\sum_{r\ge q}(r-1)^{-2}$ by the geometric series. The third derivatives are uniformly bounded on a fixed neighbourhood by absolute convergence. The two linear terms from $C$ cancel. Consequently, writing $y=z-1$, for $z$ on the unit circle near one,
$$
 \frac{A_q(z)}{A_q(1)}\frac{G(z,u)}{G(1,u)}
 = e^{wy}\left(1-\tfrac12 h_q y^2+O(|y|^3)\right)+O(u^{-1}).
$$
The differential estimate and the integral formula for $C$ bound the left side off any such fixed neighbourhood by $O(u^{-\delta})$ for some $\delta>0$. The displayed Poisson expression decays there as well.

**From values to coefficients.** For $z=e^{it}$, $-\pi\le t\le\pi$, the error of the probability generating function relative to $e^{wy}(1-h_qy^2/2)$ is bounded by
$$
 C\left(|t|^3e^{-c\lambda t^2}+u^{-\delta}\right)
$$
with absolute $c,\delta>0$. By Parseval the square root of the sum of squared coefficient errors is $O(\lambda^{-7/4})$, since the integral of $t^6e^{-2c\lambda t^2}$ is $O(\lambda^{-7/2})$. Cauchy–Schwarz through $k\le3\lambda$ gives $O(\lambda^{-5/4})$ in absolute sum.

The remaining tail is exponentially small in $\lambda$. In fact $c_k(u)\le\lambda^{k-1}/(k-1)!$ by dropping the simplex constraint while keeping every $t_i\le u$. Thus $G(2,u)\le2e^{2\lambda}$. Also $\sum_j|[z^j]A_q|2^j$ is uniformly bounded because $q\ge3$ and $\sum_{m\ge2}2^m b_m$ converges even at $q=3$. Divide by $G(1,u)\ge u/2$ and by $2^{3\lambda}$. The factor $e^\lambda/2^{3\lambda}$ tends to zero exponentially. The same argument applies to the Poisson series and its two shifts. The $O(1/(u\ell))$ coefficient error is already negligible. This proves (L5).

**Which counts pay?** For $k\ge0$ the second difference is
$$
 P_k-2P_{k-1}+P_{k-2}
 =P_k\,\frac{(k-w)^2-k}{w^2}.
$$
If $Y$ has probabilities $P_k$ then $(Y-w)/\sqrt w$ tends in law to a standard normal $Z$. This follows by expanding its characteristic function $\exp(w(e^{it/\sqrt w}-1-it/\sqrt w))$. The fourth standardized moment is $3+1/w$ by the same expansion. Thus the squared standardized variables are uniformly integrable, and $Y/w\to1$ in mean square. It follows that
$$
 \frac1w\mathbb E\big|(Y-w)^2-Y\big|\longrightarrow
 \mathbb E|Z^2-1|=4\phi(1).
$$
Integrate $(1-x^2)\phi(x)=(x\phi(x))'$ on $[-1,1]$ for the last equality. Taking half the sum of the absolute errors from the Poisson law in (L5) proves (L6). Summing on the negative part of the second difference proves the central-event assertion. ∎

**Why the cutoff matters.** For growing $q$, $a_q$ tends to zero faster than any fixed negative power of $\log q$. At fixed $q$ it is constant. The term $h_q$ tends to $\sum_{j\ge1}j^{-2}$ as $q$ grows. The interval contributes one count per integer, including a product with repeated factors only once. The geometric series at each prime in (L1) accounts for exactly that convention.

The [prime mask](#PARK.THM002) can also be applied to an interval beginning far from 2. The cumulative law here uses the actual sizes of the products. For a translated interval, subtract two cumulative estimates only if their combined error is small enough on the scale of that interval. The [short-window theorem](#CH21.COR008) describes the separate roles of the stride, the length and the accessible coordinates.
