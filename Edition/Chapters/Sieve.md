# The price of a nearly empty sieve

Between 10 and 19 there are ten integers. Three give prime values of $n^2+1$. If we slide the inputs around the wheel of the four relevant primes, only four starts in 2,210 leave the window empty. Prescribe the original phase at 2 and 5, and **none** of the remaining 221 choices leaves it empty.

The distinction matters on much larger wheels. We shall let an adversary prescribe the phases up to a constant times the square root of the length. A void can still cost at least that many bits **after** the prescription. Two estimates make this possible. One counts the sites the early primes must leave. The other limits how often a later prime can find a class containing far more of those sites than its share.

## What changes when a phase is read?

### SIEVE.EX001 · Ten sites and three ways to shift them {#SIEVE.EX001}

In the first two experiments keep $10\le n<20$ and take $u$ uniform modulo $30030$. Test the displayed integer against the primes through 13. In the third experiment test $(n+u)^2+1$ against the primes through 20. Among these primes only $2,5,13,17$ can divide such an integer, so the active period is $2210$. Count a site once if it passes every test. Here is the full distribution with the number of survivors across the top.

| Integer tested | 0 | 1 | 2 | 3 | 4 | Mean count | Void cost in bits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $n+u$ | 768 | 7848 | 14868 | 6168 | 378 | $57600/30030$ | $\log_2(30030/768)$ |
| $n+u^2$ | 754 | 8807 | 14283 | 5558 | 628 | $56559/30030$ | $\log_2(30030/754)$ |
| $(n+u)^2+1$ | 4 | 246 | 1176 | 784 | 0 | $4950/2210$ | $\log_2(2210/4)$ |

The entries can be reproduced by Euclidean division. For each column prime $q$, reduce $u$ before forming the displayed expression. Cross out a row on its first zero. Add one vote to the count of rows still present, then advance $u$ by one. In the quadratic experiment the empty starts are exactly $835,836,1345,1346$. The values at $u=0$ that survive are $101,197,257$. [The least-factor test](#CH25.LEM008) certifies primality in that placement. At an arbitrary shift a surviving integer can be composite.

<!-- sieve-lab -->

The square in the second row acts on the **start**. A prime strikes just one class of $n$, with a nonuniform distribution on classes. The square in the third row acts on the **input**. A prime can now strike two classes together. The same proof below treats both features.

## How many sites must the early primes leave?

For each prime $q$ fix a size $0\le\nu_q<q$, with $\nu_q\le\kappa$ for a fixed $\kappa$. Say that the list has dimension one with a logarithmic remainder if for every fixed $A>0$
$$
 \sum_{q\le y}\nu_q\log q=y+O_A\big(y/(\log y)^A\big). \tag{S1}
$$
This holds for one forbidden class per prime by the prime number theorem with logarithmic remainder. For $n^2+1$ the sizes at odd primes are two on $1\bmod4$ and zero on $3\bmod4$. Thus the same condition follows from the [prime progression estimate used in Chapter 21](#CH21.PROP007) at modulus four. Changing finitely many sizes preserves (S1). For a general polynomial we shall specify this input separately.

Use the strict cutoff $q<z$. Take any real half-open interval of length $x$, and for each prime independently specify **which** $\nu_q$ classes of its integers to delete. No randomness is required here. Write $S(x,z)$ for the remaining count, suppressing the placements, and put
$$
 V(z)=\prod_{q<z}(1-\nu_q/q),\qquad
 \mathfrak S=\prod_q\frac{1-\nu_q/q}{1-1/q}.
$$
By partial summation of (S1) and the ordinary prime number theorem, $\sum_q(\nu_q-1)/q$ converges in increasing order with tail $O_A((\log z)^{-A})$ for each fixed $A$. Higher powers are absolutely summable. Thus $\mathfrak S>0$ and $V(z)=\mathfrak S e^{-\gamma}/\log z+O_A((\log z)^{-A})$, using Mertens' product for the constant and the same partial summation for the ordinary remainder.

### SIEVE.LEM001 · A square with a bounded total rounding error {#SIEVE.LEM001}

For $z\ge\sqrt x$,
$$
 S(x,z)\le\frac{2\mathfrak S x}{\log x}
                  +O\!\left(\frac{x}{(\log x)^2}\right). \tag{S2}
$$
The constants here and below may depend on the size sequence and its bounds in (S1), uniformly over all placements.

**Proof.** On square-free products of primes with $\nu_q>0$ put
$$
 a(q)=\nu_q/q,\qquad g(q)=\frac{a(q)}{1-a(q)},\qquad
 G(y)=\sum_{d\le y}g(d)
$$
with multiplicative extension and value one at 1. We first prove
$$
 G(y)=\mathfrak S^{-1}\log y+O(1).
$$
The Euler product gives $G(y)\ll1+\log y$. In $\sum_{n\le y}g(n)\log n$ mark one prime $q\mid n$ and write $n=dq$. The sum of $g(q)\log q$ through $v\ge1$ is $\log v+O(1)$ by (S1). Dropping $q\nmid d$ costs at most $G(y)\sum_qg(q)^2\log q$. Thus
$$
 \sum_{n\le y}g(n)\log n=\sum_{d\le y}g(d)\log(y/d)+O(G(y)).
$$
For $J(t)=\int_0^t G(e^v)\,dv$ this says $tG(e^t)=2J(t)+O(1+t)$. Hence $(J(t)/t^2)'=O(t^{-2})$ almost everywhere above one. Integration gives $J(t)=bt^2+O(t)$ and then $G(e^t)=2bt+O(1)$. To identify $2b$, multiply $\sum_d g(d)d^{-s}$ by $s$ and let $s\downarrow0$. Partial summation gives $2b$. Factoring off $\zeta(1+s)$ gives $\prod_q(1+g(q))(1-1/q)=1/\mathfrak S$, with $g(q)=0$ on omitted primes. Indeed the only conditionally convergent linear term in the logarithm is $\sum_q(\nu_q-1)q^{-1-s}$, whose limit follows by partial summation.

Take $y=\sqrt x/2$. Let $J_d(n)$ indicate hits on every prime of $d$. On products up to $y$ choose
$$
 Y_k=\mu(k)g(k)/G(y),\qquad
 a(d)\lambda_d=\sum_{d\mid k,\ k\le y}\mu(k/d)Y_k ,
$$
where $\mu$ is the Möbius function. Then $\lambda_1=1$ and $\sum_{d\le y,\,k\mid d}a(d)\lambda_d=Y_k$. The square $(\sum_d\lambda_d J_d(n))^2$ dominates the survival indicator. Its full-period mean is
$$
 \sum_{d,e}\lambda_d\lambda_e a([d,e])
   =\sum_k\frac{Y_k^2}{g(k)}=\frac1{G(y)}
$$
since $[d,e]$ is the least common multiple and $1/a((d,e))=\sum_{k\mid(d,e)}1/g(k)$.

In the interval, counting $J_l$ has error at most $\nu(l)=l a(l)$ by the Chinese remainder theorem. As $\nu([d,e])\le\nu(d)\nu(e)$, the total error is at most the square of
$$
 \sum_{d\le y}|\lambda_d|\nu(d)
 \le\frac1{G(y)}\sum_{d\le y}d\,g(d)G(y/d)\ll y/\log y.
$$
Indeed the $g$-mass of $y/2^{j+1}<d\le y/2^j$ is bounded, so the numerator is $O(y\sum_{j\ge0}(1+j)2^{-j})$. Combining the mean and error proves (S2). ∎

### SIEVE.THM001 · The two sides of the linear sieve near a square {#SIEVE.THM001}

Write $s=\log x/\log z$, $T=\log\log x$. For $1\le s\le T$ let
$$
 U(s)=s\omega(s)+\rho(s-1),\qquad
 L(s)=s\omega(s)-\rho(s-1),\qquad
 W(s)=\exp(-(s-3)_+).
$$
Here $\omega$ is [Buchstab's function](#CH22.THM005) and $\rho$ is the Dickman density of [CH22.THM003](#CH22.THM003) divided by $e^{-\gamma}$, with $\rho(0)=1$. Then uniformly
$$
 \boxed{\quad L(s)-O\!\left(\frac{W(s)}{\log x}\right)
 \le \frac{S(x,z)\log x}{\mathfrak S x}
 \le U(s)+O\!\left(\frac{W(s)}{\log x}\right).\quad} \tag{S3}
$$
In particular on $2\le s\le3$ the lower term is $2\log(s-1)$ and the upper term is 2. A nonzero lower term can be used as soon as its size exceeds the rounding allowance.

**Proof.** For $1\le s\le2$ the two functions are 2 and 0, so (S2) and positivity suffice. For $s>2$, [Buchstab’s equation](#CH22.PROP005) and [the Dickman law](#CH22.THM003) give
$$
 U'(s)=L(s-1)/(s-1),\qquad L'(s)=U(s-1)/(s-1).
$$
Indeed $t\rho(t)=\int_{t-1}^t\rho(v)\,dv$ for $t\ge1$ by (20) of Chapter 22, hence $t\rho'(t)=-\rho(t-1)$. In particular $\rho$ decreases beyond one and $\rho(t)\le\rho(t-1)/t$. This and [the factorial bound for $\omega$](#CH22.PROP005) give $U(T),L(T)=e^{-\gamma}T+O((\log x)^{-5})$ for sufficiently large $x$.

Set $y=x^{1/T}$. At $y$ the same estimate holds for the middle expression in (S3). In fact [CH22.THM004](#CH22.THM004) at fixed cap gives relative error smaller than $(\log x)^{-7}$, since $T\log T$ eventually exceeds every constant times $T$. Use the actual integer count $x+O(1)$ and the prime cutoff $\lceil y\rceil-1$. Its primorial exceeds $x$ eventually. The estimate for $V(y)$ then gives the assertion.

**First strikes.** For $2<s\le T$ partition the removals from $y$ to $z$ by the smallest new prime that strikes. Each of its $\nu_q$ classes selects a real half-open interval of length $x/q$ in its progression parameter, with the earlier menu sizes unchanged because $q$ is a unit at every earlier prime. Thus
$$
 S(x,z)=S(x,y)-\sum_{y\le q<z}\sum_{a=1}^{\nu_q} S_{q,a}(x/q,q).
$$
Put $v=\log x/\log q$. The new exponent is $v-1$, which lies between 1 and $\log\log(x/q)$ because $v\le T$ and $x/q\ge\sqrt x$. In the normalization of (S3) each child carries the multiplier $v/(q(v-1))$.

For any of the functions $F(v)=vU(v-1)/(v-1),vL(v-1)/(v-1)$ or $v^2 W(v-1)/(v-1)^2$, (S1) gives
$$
 \sum_{y\le q<z}\frac{\nu_q}{q}F\!\left(\frac{\log x}{\log q}\right)
   =\int_s^T F(v)\frac{dv}{v}+O((\log x)^{-5}).
$$
Indeed the prime measure has cumulative error $O((\log y)^{-9})$ on this range by partial summation. The three functions have supremum plus total variation $O(1+T^2)$ by the displayed derivatives and piecewise definitions. This also accounts for a prime at either endpoint. The two main integrals give precisely the differences from $s$ to $T$ in the delay equations.

**Control of the accumulated error.** On $1\le v-1\le2$ the propagated errors from (S2) and positivity are $O(1/\log x)$ with a fixed constant. They occur only when $s\le3$, where $W(s)=1$. On the rest of the range suppose the two child errors are bounded on their respective sides by $C W(v-1)/\log(x/q)$. Subtraction exchanges upper and lower bounds. The propagated error from this second range is at most
$$
 \frac C{\log x}\left(\int_{\max(2,s-1)}^\infty W(w)\frac{w+1}{w^2}\,dw
                           +O((\log x)^{-5})\right).
$$
Use the same prime measure estimate restricted to $v\ge3$. The second factor $v/(v-1)$ in the last choice of $F$ comes from the child's shorter logarithm.

For $s\ge2$ the integral is at most $(49/50)W(s)$. Put $a=\max(2,s-1)$. For $a\ge3$ the integral is $e^{3-a}/a$, with ratio $e/a$. For $2\le a\le3$ the ratio is
$$
 e^{a-2}\big(\log(3/a)+1/a\big).
$$
The derivative has the sign of $\log(3/a)-1/a^2$, which decreases on $[2,3]$ and is negative at $13/5$ since $\log(15/13)\le(15/13-13/15)/2<25/169$. At a critical point the ratio equals $e^{a-2}(1/a+1/a^2)$. This last expression is increasing for $a\ge2$. It is therefore below $(11/6)(90/169)<49/50$, using $e^{3/5}<11/6$ by the exponential series. The endpoints satisfy the bound directly.

As $W(s)\ge1/\log x$ on this range, the prime measure remainder inside the parentheses costs less than $W(s)/100$ for large $x$. All other errors together are $O(W(s)/\log x)$ independently of $C$. Choose $C$ large enough to absorb them in the remaining hundredth. This gives induction on $\lfloor x\rfloor$ since $x/q\le x/2$. Fix the starting threshold first, sufficiently large for all the preceding estimates. Enlarge $C$ on the bounded initial interval, where $S(x,z)\le x+1$. This proves (S3). ∎

### SIEVE.COR001 · The cost of reaching a square {#SIEVE.COR001}

Write $\ell=\log H$ for an integer length $H$. There are constants $r_0\ge1$ and $b>0$ such that at every sufficiently large $H$, uniformly for
$$
 r_0\le r\le\ell/10,\qquad w=\sqrt H\,e^{-r},
$$
any placement of the classes through $w$ leaves at least
$$
 \boxed{\quad b\,r H/\ell^2\quad} \tag{S4}
$$
sites. Indeed use $z=\lfloor w\rfloor+1$ in (S3) to include every prime at most $w$. Then $2<s\le5/2$ and $s-2\gg r/\ell$. Hence $2\log(s-1)\gg r/\ell$. A sufficiently large fixed $r_0$ absorbs the error of (S3). Dropping any tests preserves this lower bound.

In particular **no** interval of length $H\ge C z^2$ can be covered by these classes through $z$, with a sufficiently large constant $C$. For singletons the Chinese remainder theorem writes the forbidden classes as the zeros of a single translate. This gives an $O(z^2)$ bound on the largest gap between successive units of the primorial through $z$. The constant in (S4) gives no exclusion at $H=z^2$ itself.

## How much can a single forbidden class erase?

Give the demon one residue at every prime and let it choose them all. For a large interval of length $x$, **even all primes through $6\sqrt x$ together cannot empty it**. In fact at least $x/(16\log^2 x)$ sites remain. We shall use the complete wheel through thirteen to prove this for *every* placement. The square in this argument is a nonnegative weight. It is unrelated to squaring the start in the [ten-site experiment](#SIEVE.EX001).

The proof has three steps. Keep the first six prime tests together while counting the intersections of the others. Measure how far that small wheel can move the count as we change the start. Then use an upper estimate on each removed class to obtain a lower estimate on the whole interval.

### SIEVE.PROP001 · Exchanging a window with a unit vote {#SIEVE.PROP001}

Keep a small wheel $W$ fixed. For an integer $m\ge0$ form all $K=2W$ labelled windows, one of length $m$ and one of length $m+1$ at every start. These are the two possibilities when a real interval of length $m+1/2$ moves. Let $n_i$ count the units in window $i$. Draw one window uniformly. Independently, draw one vote uniformly among all incidences of a unit in a window and keep its window label.

Every unit contributes $2m+1$ votes, so the total is $S=(2m+1)\varphi(W)$. The ordered pair $(i,j)$ has probability $n_j/(KS)$. Exchanging its labels changes that probability by $(n_i-n_j)/(KS)$. Thus the width $D_m=\max n_i-\min n_i$ is exactly $KS$ times the largest absolute change of a pair probability. If $h_r$ windows have $r$ votes, the total variation under exchange is
$$
 \frac{\sum_{r>s}(r-s)h_r h_s}{KS}\le\frac{KD_m}{4S}.
$$
Indeed, across each integer threshold the number of ordered pairs with the first count above it and the second at or below it is at most $K^2/4$. Sum over the $D_m$ thresholds.

On the wheel through thirteen take $m=14$. The numbers of windows with zero through five votes are $122,3714,18675,25468,10833,1248$. The swap defect is about $17.157\%$. A window chosen by a vote never has zero units. Those same empty windows have positive mass when the start and length are chosen uniformly.

![Two windows on the wheel through thirteen give zero and five votes. The plot measures the width at each of 512 lengths.](../Figures/widths.svg)

<!-- width-lab -->

**The shuttle to arithmetic.** The total variation averages many exchanges. To control a placement picked by the demon we keep the largest pair difference. It bounds the range of counts on *every* interval whose length has integer part $m$. The smallest count occurs among windows of $m$ sites and the largest among those of $m+1$.

### SIEVE.LEM002 · The two errors on one small wheel {#SIEVE.LEM002}

Fix a squarefree $W$ and put $V=\varphi(W)/W$. If a half-open interval has real length $t$, write $m=\lfloor t\rfloor$. On the circle of $W$ integers let $L_m$ and $U_m$ be the smallest and largest counts of units in $m$ consecutive positions. Define
$$
 D_m=U_{m+1}-L_m,\qquad
 F(t)=\frac{U_{m+1}+L_m}{2}-Vt .
$$
The extra position allows either integer count in an interval of real length $t$. Even at an integer we may keep this allowance. The width $D_m$ is periodic in $m$ and the midpoint error $F$ is periodic in $t$, with bounded variation on one period.

Take one forbidden class at every prime below $z\ge\sqrt x$, with $x$ large enough to include the prime factors of $W$. Write $y=\sqrt x$. In this lemma sums over $d,e,n$ use squarefree numbers coprime to $W$. Set
$$
 g(n)=1/\varphi(n),\qquad h(n)=(1-n/y)_+,\qquad
 G_i=\sum_n g(n)h(n)^i\quad(i=1,2),
$$
$$
 A_d=\mu(d)d\sum_{d\mid n}g(n)h(n).
$$
Then uniformly over all placements,
$$
 G_1^2 S(x,z)
 \le VxG_2+\frac12\sum_{d,e}|A_d A_e|D_{\lfloor x/[d,e]\rfloor}+o(y^2).
$$

**What the wheel conserves.** The [square inversion](#SIEVE.LEM001) on the primes outside $W$ with $Y_k=\mu(k)g(k)h(k)/G_1$ gives $G_1\lambda_d=A_d$. Only products $n<y$ contribute. Weight the square by the indicator that all tests on $W$ pass. A survivor has weight one. The full-period mean of the weighted square is $VG_2/G_1^2$.

For an intersection on $l=[d,e]$, the struck integers form a single progression. The length in its parameter is $t=x/l$ and $l$ is a unit modulo $W$. Each old forbidden class pulls back to one class. CRT therefore makes the permitted parameters a translate of the units on $W$. Full turns conserve their count. A partial turn has between $L_m$ and $U_{m+1}$ votes. Subtract $Vt$ and multiply by $A_d A_e$. This costs at most
$$
 A_d A_e F(t)+|A_d A_e|D_m/2 .
$$
The first term does not know which translation the demon chose. This separation is what permits cancellation.

**Why the midpoint disappears.** We prove $\sum_{d,e} A_d A_e F(x/[d,e])=o(y^2)$. We give the details because an absolute bound on this term could change the sign of the final result.

The expansion $d/\varphi(d)=\sum_{r\mid d}\mu(r)^2/\varphi(r)$ gives $\sum_{d\le u} d/\varphi(d)\ll u$ even without the support restrictions, since $\sum_r1/(r\varphi(r))$ converges. Thus $|A_d|\ll(d/\varphi(d))(1+\log(y/d))$ for $d\le y$. The total absolute mass is $O(y)$. By dyadic subdivision, the part below $\epsilon y$ is $O(\epsilon y(1+\log(1/\epsilon)))$. Restrict both indices to $[\epsilon y,y]$ for fixed $0<\epsilon<1$.

For every fixed integer $r\ge1$ the partial sums of $A_e$ on multiples of $r$ in this range are $o_{\epsilon,r}(y)$ uniformly in the upper endpoint. Indeed write $n=eb$ in $A_e$. There are finitely many $b\le1/\epsilon$. After $e=rj$ the nonzero terms require $r$ squarefree and coprime to $bW$. Apart from constants and the monotone factor $h(rjb)$ we sum
$$
 f(j)=\mu(j)\frac j{\varphi(j)}\,\mathbf{1}_{(j,rbW)=1}.
$$
Write $f=\mu*a$ by Dirichlet convolution. Then $a=f*1$ has $a(p^i)=-1/(p-1)$ for $p\nmid rbW$, and $a(p^i)=1$ otherwise, $i\ge1$. Thus $\sum |a(n)|/n<\infty$. The prime number theorem in the form $\sum_{j\le u}\mu(j)=o(u)$ gives $\sum_{j\le u}f(j)=o(u)$ by splitting the convolution at a fixed large index. Partial summation inserts $h$. The little-oh estimate on initial intervals is uniform up to $y$ in units of $y$.

Here is a derivation of the Möbius estimate from the usual prime count. Write $\psi(t)=\sum_{p^j\le t}\log p$. Convolution gives $\sum_{n\le u}\mu(n)\log n=-\sum_{d\le u}\mu(d)\psi(u/d)$. Replacing $\psi(u/d)$ by $u/d$ gives $O(u)$ by $\sum_{d\le u}\mu(d)\lfloor u/d\rfloor=1$. The replacement costs $o(u\log u)$ by splitting at $u/K$, using $\sup_{t\ge K}|\psi(t)/t-1|$ on the first part and $O(u(1+\log K))$ on the second, then increasing $K$. Replacing $\log n$ by $\log u$ costs $O(u)$.

Finally replace $(d,e)$ in $F(x(d,e)/(de))$ by the product of its prime factors through a fixed $B$. The cost is
$$
 \ll_\epsilon\sum_{p>B}\left(\sum_{\substack{\epsilon y\le e\le y\\p\mid e}} |A_e|\right)^2
 \ll_\epsilon y^2\sum_{p>B}(p-1)^{-2}.
$$
For the second inequality use $\varphi(pj)\ge(p-1)\varphi(j)$. On every remaining divisibility pattern the substituted product is fixed. For fixed $d$ the function of $e$ inside the sum has bounded variation depending only on $\epsilon,B,W$, since its argument is monotone and bounded there. Inclusion and exclusion for the pattern, followed by partial summation on fixed multiples, gives $o(y)$ uniformly for this inner sum. The outer absolute mass is $O(y)$. Take $y$ to infinity, then $B$ to infinity and finally $\epsilon$ to zero. This proves the midpoint estimate. ∎

### SIEVE.LEM003 · Giving each intersection its own width {#SIEVE.LEM003}

From now on take $W=30030=2\cdot3\cdot5\cdot7\cdot11\cdot13$, with $5760$ units. Two adjacent lengths suffice for each width. For example an interval of length $14.5$ holds fourteen or fifteen integers. We need the least count in fourteen and the greatest in fifteen. The price of this observation is much smaller than the largest width over the whole wheel.

With the notation of the preceding lemma put
$$
 c_0=\gamma+\sum_p\frac{\log p}{p(p-1)},\qquad
 M=\sum_{p\mid W}\frac{\log p}{p},\qquad
 A=\prod_{p\nmid W}(1+p^{-2}),\qquad Z=\prod_{p\nmid W}(1-p^{-2}).
$$
We shall use the bounds
$$
 \begin{aligned}
 G_i&=V(\log y+c_0+M-H_i+o(1)),\quad H_1=1,\quad H_2=3/2,\\
 \sum_{d,e}|A_d A_e|D_{\lfloor x/[d,e]\rfloor}
 &\le (V y/2)^2\big(13 A^2-7.5712 Z+o(1)\big).
 \end{aligned}
$$

**The mass of the square.** The full sequence $\mu(n)^2/\varphi(n)$ is the convolution of $1/n$ with the multiplicative sequence having local polynomial $1+(X-X^2)/(p(p-1))$. For $p\mid W$ replace this polynomial by $1-X/p$ to exclude $p$. The second factor has absolutely summable logarithmic moment, mass $V$ and logarithmic moment $-V(c_0-\gamma+M)$ by differentiation of the local factors. Summing the harmonic sequence through $y/d$ gives the constant by dominated convergence. The discarded part of the logarithmic main term is bounded by the tail of the absolute logarithmic moment. Partial summation with $(1-t)^i$ on $[0,1]$ subtracts $H_i$ in the parentheses.

By summing over divisors of $n$ we also have
$$
 \sum_d |A_d|=\sum_n g(n)\sigma(n)h(n)=(V A+o(1))y/2 .
$$
Indeed, remove the constant-one convolution factor from the sequence $g(n)\sigma(n)$ on our support. The remaining local polynomial is $(1-X)(1+(p+1)X/(p-1))$ for $p\nmid W$, and $1-X$ on $W$. The sum of the absolute coefficients divided by their indices converges. Averaging the convolution gives its Euler product at $X=1/p$, and integration of $1-t$ gives the half.

**Which pairs can claim a smaller width?** The maximum width is at most thirteen. To check it form the prefix counts $C(j)$ on $0,\ldots,j-1$. The periodic sequence $W C(j)-5760j$ ranges from $-106530$ to $100770$. Comparing two prefix differences for lengths $m+1$ and $m$ gives
$$
 D_m\le\left\lfloor\frac{2(106530+100770)+5760}{30030}\right\rfloor=13 .
$$
Start with the bound thirteen on every pair. On coprime pairs alone subtract the guaranteed improvement. Use just the term $n=d$ in $|A_d|$, giving $b(d)h(d)$ with $b(d)=d/\varphi(d)$ on the support and zero elsewhere.

On the unit square the measures putting mass $y^{-2} b(d)b(e)\mathbf{1}_{(d,e)=1}$ at $(d/y,e/y)$ for $d,e\le y$ tend to $V^2 Z$ times area. To see this, remove the two constant-one convolution factors as before. For $p\nmid W$ the remaining polynomial is
$$
 (1-X)(1-Y)\left(1+\frac p{p-1}(X+Y)\right).
$$
At $X=Y=1/p$ this equals $1-p^{-2}$. The sum of its absolute nonconstant terms there is $O(p^{-2})$. On $W$ just use $(1-X)(1-Y)$. Thus the convolution proves the limit first for rectangles by counting multiples in each variable, then for every bounded Riemann integrable test by bracketing.

For coprime $d,e$, the length of the intersection is $1/(uv)$ where $u=d/y$, $v=e/y$. In units of $(Vy/2)^2 Z$ the limiting lower weight of lengths at most $m$ is
$$
 P_m=\iint_{uv\ge1/m}4(1-u)(1-v)\,du\,dv
     =1+4/m-5/m^2-(4/m+2/m^2)\log m\quad(m\ge1)
$$
on the unit square, by integration first in $v$. Set $P_0=0$. The boundary curves have zero area. For the first 512 unit intervals of lengths the [finite calculation](#width-certificate) gives
$$
 \sum_{m=0}^{511}(13-D_m)(P_{m+1}-P_m)>7.5712 .
$$
Use $U_{m+1}=\max_{0\le j<W}(C(j+m+1)-C(j))$ and the corresponding minimum for $L_m$. The widths sum to $4528$ and $\sum(m+1)D_m=1222432$. For the logarithms reduce by powers of two to $1\le u\le2$. Put $t=(u-1)/(u+1)$, sum $2\sum_{i=0}^{14}t^{2i+1}/(2i+1)$ and allow $2t^{31}/(31(1-t^2))$ for the tail. Subtracting these contributions from the uniform estimate proves the second bound. ∎

### SIEVE.THM004 · A positive count beyond the square root {#SIEVE.THM004}

Suppose there is one forbidden residue at every prime. Write $\ell=\log x$. For arbitrary classes, uniformly for $1\le a\le6$ and $z\le a\sqrt x$,
$$
 \boxed{\quad S(x,z)\ \ge\left(\frac{72}5-8\log a-o(1)\right)\frac{x}{\ell^2}.\quad} \tag{S4a}
$$
This includes the endpoint prime. At six the coefficient before the error exceeds $1/16$. Dropping any tests preserves the lower bound. In particular any $\lceil p^2/36\rceil$ consecutive integers contain a unit of the primorial through $p$ for all sufficiently large $p$. This bounds the gap between consecutive units by the same number. It gives no conclusion at length $2p$.

**Proof. First take the upper side.** For $z\ge\sqrt x$ apply [the midpoint cancellation](#SIEVE.LEM002) and [the measured widths](#SIEVE.LEM003). With $K=13A^2-7.5712Z$ they give
$$
 \begin{aligned}
 S(x,z)&\le\frac{VxG_2+(Vy)^2(K+o(1))/8}{G_1^2}\\
 &=\frac{2x}{\ell}-\big(4(c_0+M-1/2-K/8)+o(1)\big)\frac{x}{\ell^2}\\
 &\le\frac{2x}{\ell}-\frac{7.23x}{\ell^2}
 \qquad(x\ \text{sufficiently large}).
 \end{aligned} \tag{S4b}
$$
For the numerical sign use $c_0>1.3318$, $M>1.7279$, $A<1.0172$ and $Z>.983$. The [rational check](#width-certificate) uses the primes through 2000, the lower bound $\sum_{j=1}^{2000}1/j-\log2001$ for $\gamma$, and the same logarithm series as before. Bound the remaining product for $A$ by $\exp(1/2000)\le2000/1999$, and for $Z$ from below by the product of $1-1/n^2$ over all integers $n>2000$, equal to $2000/2001$.

**Keep the saving in every child.** Set $b=18/5$, $R=R(x)=\ell+b$, $T=\log R$ and $s=R/\log z$. We change the scale of the logarithm only. The physical length remains $x$. We claim that for $1\le s\le T$,
$$
 L(s)-O\big(W(s)/R^{1+1/100}\big)
 \le R S(x,z)/x
 \le U(s)+O\big(W(s)/R^{1+1/100}\big),
$$
where $W(s)$ again denotes the error weight of [the profile estimate](#SIEVE.THM001). For $s\le2$ the cutoff exceeds $\sqrt x$. The upper bound is at most two without any allowance by (S4b) since $2b<7.23$. The lower bound is zero.

At $z_0=\exp(R/T)$ the [small-prime sieve](#CH22.THM004) has ordinary parameter $\ell/\log z_0=T(1-b/R)$. Its factorial decay still absorbs any fixed inverse power of $R$. The main term in the new units uses $R/\log z_0=T$ exactly. The starting error on both sides is $O(R^{-5})$ as in (S3).

For $s>2$ remove the first strikes from $z_0$ up to $z$. At $v=R/\log q$ the identity
$$
 R(x/q)=R-\log q=R(v-1)/v
$$
gives the same child parameter $v-1$ and the same multiplier $v/(q(v-1))$ as before. Indeed $1\le v-1\le T-1\le\log R(x/q)$ and $x/q\ge e^{-b/2}\sqrt x$. Apply the same reciprocal-prime estimate to the functions of $v$ on $[s,T]$. The smooth cutoff now has $\log z_0=R/T$, so the integration errors remain $O(R^{-5})$.

Only children with $v>3$ need an error allowance. Relative to the contraction in (S3) their kernel gains the factor $(v/(v-1))^{1/100}\le(3/2)^{1/100}<201/200$. The product with $49/50$ is below $.985$. The prime measure remainder inside the contraction is at most $W(s)/200$ eventually, since $W(s)\ge1/R$. The starting and integration errors fit in the remaining margin. Enlarge the induction constant on the bounded initial interval as in (S3). This proves the claimed two bounds.

Finally take the strict cutoff $a\sqrt x+1$. Then $s$ approaches two from above uniformly since $2\log6<b$. With $g=b-2\log(a+x^{-1/2})$ we have $s-1=(R+g)/(R-g)$. Hence $L(s)=2\log(s-1)=4g/R+O(R^{-3})$. The new error is $o(1/R)$, so returning to counts proves (S4a) even with an inclusive cutoff. ∎

**Why the number of forbidden classes matters.** A unit step preserves a single forbidden class up to translation. With two forbidden classes the same step also changes their separation. The small wheel used for the widths would no longer describe every intersection. In particular this argument does not settle the [physical twin test](#ZERO.THM001).

## What must the later primes do?

### SIEVE.THM002 · Losing almost every site after a prescribed beginning {#SIEVE.THM002}

Keep (S1) and the parameters of (S4). Fix $A,B>0$. For each prime $q\le w$ prescribe at most the fixed $\nu_q$ forbidden residues of (S1). Conditional on this prescription, above $w$ and through any $z\le H^A$ choose sets of at most $\kappa$ forbidden residues independently across primes. Each residue at $q$ is selected with probability at most $B/q$. No independence between different residues of one prime is needed. Missing tests are allowed. Write $N$ for the final count. There are constants $c_1,c_2>0$ for which
$$
 \boxed{\quad
 \Pr\big(N\le c_1 r H/\ell^2\mid\text{prescription through }w\big)
       \le \exp(-c_2 w).
 \quad} \tag{S5}
$$
For omitted early tests, complete the early list arbitrarily to the prescribed sizes before applying the estimate. This only decreases the count. If $z\le w$, (S4) suffices. In particular with $r=r_0$ a void costs at least a constant times $\sqrt H$ bits even after the initial prescription.

**The singleton endpoint.** If the early tests have at most one class at each prime, the conclusion also holds with $w=6\sqrt H$ and $r=1$ in the count threshold. In this case complete to one exclusion at each early prime. The [count beyond the square root](#SIEVE.THM004) gives $m_0\ge H/(16\ell^2)$. In both cases $w\ge H^{2/5}$ and $m_0\gg rH/\ell^2$. The following proof uses only these facts about the starting parameters, the completed sizes and $r\ge1$.

**Proof.** We need two controls on heavy classes. First, for $w<q\le H^{3/4}$, a single class modulo $q$ contains at most
$$
 C H/(q\ell)
$$
early survivors. In fact its length in progression coordinates is $H/q\ge H^{1/4}$, and the early sieve includes all primes below $\sqrt{H/q}$, since $w\ge H^{2/5}$. Apply (S2) to this interval. Here we use the completed early list.

Second, for **any** remaining set $E$ in the interval, of size $m>0$, denote by $b_q$ the fraction of classes carrying more than $2m/q$ of its sites. For $Q\ge w$,
$$
 \sum_{Q<q\le2Q} b_q\ll (Q^2+H)/m. \tag{S6}
$$
The bound also holds for classes carrying less than $m/(2q)$. Indeed either deviation has size at least $m/(2q)$. Sum the squares of the deviations by the argument of [(H4)](#HORIZON.THM002). Translate the sites into $[1,H]$ before differentiating the trigonometric sum and use separation $1/(2Q)^2$. This gives the explicit bound $4(4Q^2+2\pi H)/m$.

**From $w$ through $H^{3/4}$.** Use consecutive bands $Q_i<q\le2Q_i$, $Q_i=2^i w$, stopping at the desired endpoint if it comes sooner. In one band freeze the set $E$ present at its start. With $Q=Q_i$, the total number of sites deletable by all chosen classes of size at most $2m/q$ is bounded by
$$
 2\kappa m\sum_{Q<q\le2Q}1/q\le C_0 m/\ell
$$
by the elementary prime count. This upper bound allows all overlaps. There are $O(\ell)$ bands. Thus multiplication by $1-C_0/\ell$ at each band leaves a fraction at least $a>0$ in total, for large $H$.

Write $m_0\ge brH/\ell^2$ for the initial size. Allow extra losses of at most $\epsilon\, 2^{-i/2}m_0$ from primes selecting a heavy class in band $i$, with $\epsilon>0$ fixed so their sum is at most $a m_0/2$. Until the first violation we have $m\ge a m_0/2$ at the start of every band, by iterating the preceding multiplicative bound and subtracting all earlier extra losses.

A violation requires at least
$$
 j=\left\lceil c\,2^{-i/2}r Q/\ell\right\rceil
$$
primes selecting a heavy class, for some sufficiently small fixed $c>0$, by the single-class cap and the bound of $\kappa$ classes per prime. Conditional on $E$, these selections at distinct primes are independent. Their probabilities sum to at most
$$
 M=B\sum_{Q<q\le2Q}b_q\ll \frac{(Q^2+H)\ell^2}{rH}.
$$
The union bound over $j$ primes gives probability at most $M^j/j!\le(eM/j)^j$. Uniformly for $w\le Q\le H^{3/4}$,
$$
 \frac Mj\ll\frac{\ell^3}{r^2}
       \left(\frac1{\sqrt{wQ}}+\frac{Q^{3/2}}{H\sqrt w}\right)
 \le H^{-1/20}
$$
eventually, since the larger possible power in the parentheses is $9/8-1-1/5=-3/40$. Hence the first violation in band $i$ has probability at most $\exp(-c'2^{i/2}r w)$. The sum is $O(\exp(-c' r w))$ after decreasing $c'$ if needed.

**Above $H^{3/4}$.** Each prime now deletes at most $D=\kappa(H^{1/4}+1)$ sites, even from the unfiltered interval. From a current count $X$ the loss $Y$ has conditional mean at most $BX/q$. For $0\le t\le1/D$ the chord of the exponential gives
$$
 \mathbb E(e^{-t(X-Y)}\mid\text{past})
 \le \exp\big(-t(1-(e-1)B/q)X\big).
$$
The product of these multipliers through $H^A$ is bounded below by some $a'>0$ by Mertens' estimate for reciprocal primes. Starting at $t=1/D$ and iterating backwards as in [CH25.THM002](#CH25.THM002), the chance of retaining at most $a'/2$ of the count $m_*$ entering this range is bounded by $\exp(-a'm_*/(2D))$. When the earlier budgets hold, $m_*\ge a m_0/2$ and $m_*/D\gg rH^{3/4}/\ell^2$. This proves (S5) after choosing the constants. ∎

**Why the factor $\log H$ in the count matters.** A reference count of order $H/\ell$ gives a threshold of order $1/\ell$ of that reference at fixed $r$. If the event is a fixed small fraction of the reference instead, take $r=\epsilon\ell$, $0<\epsilon\le1/10$. The guaranteed price is then of order at least $H^{1/2-\epsilon}$ bits. One cannot keep the same lower count from (S4) while changing the early cutoff freely.

### SIEVE.COR002 · A single start, a square start and a quadratic test {#SIEVE.COR002}

The following costs hold for all sufficiently large lengths. The first four rows allow prescription of every phase through $6\sqrt H$. The last two use $e^{-r_0}\sqrt H$. In each case a void requires a deficit of the entire comparison count. The probability bound holds also for counts below a sufficiently small constant times $H/(\log H)^2$.

| Problem | Integer window | Reference | Log term | Budget | Void price in bits |
| --- | --- | --- | --- | --- | --- |
| [Legendre, ordinary start](#chart-linear-legendre) | $x+j$, $1\le j\le H=2m$ | $HV_1(m)$ | $\log m$ | One class per prime through $m$ | $\gg\sqrt m$ |
| [Legendre, square start](#chart-linear-square) | $(m+u)^2+j$, same $j$ | Same comparison count | $\log m$ | One class, root multiplicity at most two | $\gg\sqrt m$ |
| [Proth](#chart-linear-proth) | $2^n(2j+1)+1$ for $0\le j<H=2^{n-1}$ | $2HV_1(2^n)$ | $n\log2$ | One class per odd prime | $\gg 2^{n/2}$ |
| [Plus and minus slices](#chart-linear-affine) | Affine values $k2^n\pm1$ in the [certified window](#TARIFF.PROP002) | $2HV_1(p)$ | $\log p$ | $H\asymp p$ successive odd $k$ | $\gg\sqrt p$ |
| [Landau](#chart-linear-landau) | $(n+u)^2+1$ for $H\le n<2H$ | $HV_Q(2H)$ | $\log H$ | Up to two classes through $2H$ | $\gg\sqrt H$ |
| [Polynomial values](#chart-linear-poly) | $f(n+u)$ in [the polynomial window](#CH25.PROP008) | $HV_f(z)$ | $\log H$ | Fixed degree, assuming (S1) | $\gg_f\sqrt H$ |

Here $V_1,V_Q,V_f$ use **inclusive** cutoffs as in Chapter 25. In the first two rows take the ordinary start $x$ or the root translation $u$ uniform modulo the primorial. The [two experiments](#CH25.LEM007) have different laws. One square class has at most two roots, so $B=2$ works for the square start. In the third and fourth rows translate the input index uniformly as in [the Proth test](#CH25.THM008). At odd primes multiplication by the step is a permutation. In the last two rows a uniform input shift moves the whole root set together and gives $B$ at most the degree. CRT gives independence between primes in each case. The simple pole in [CH25.PROP009](#CH25.PROP009) alone is not the quantitative input (S1). For Landau that input was verified at modulus four.

See [the exchange test after a long prescription](#CHOICE.THM004) for the first four rows. None of these probabilities rules out the prescribed integer $u=0$. Even a cost of $\sqrt H$ bits can leave many possible starts on a wheel with logarithm of order $H$.

## How many bits does agreement require without a prefix condition?

### SIEVE.THM003 · An unconditional price for the two prime lists {#SIEVE.THM003}

Return to the [common translation](#HORIZON.THM001) on $p<n\le p^2$. Let $D$ count the rows that pass the moving cutoff and fail the fixed cutoff. There are positive absolute $c,C,r_0$ such that for $r_0\le r\le(\log p)/10$,
$$
 \boxed{\quad \Pr\!\left(D\le c\,r\,p^2/(\log p)^3\right)
       \le \exp(-C p e^{-r}).\quad} \tag{S7}
$$
This remains true after prescribing the phases through $\sqrt{y^2-p}\,e^{-r}$, where $y=\lfloor p/2\rfloor$. With the phase unrestricted, a complete agreement costs **order $p$ bits**. More precisely,
$$
 -\log\Pr(D=0)\asymp p,\qquad
 -\log\Pr(D\le h)=p^{1+o(1)}
       \quad\text{for every }0\le h=o\!\left(\frac{p^2}{(\log p)^2}\right). \tag{S8}
$$

**Proof.** Use (S5) in the initial interval $p<n\le y^2$ of length $H=y^2-p$ with one class per prime through $y$. Apart from probability at most $\exp(-C' p e^{-r})$, the early survivors form a set of size $m\ge c' r p^2/(\log p)^2$. Every one of them passes the moving list. Any later strike on that set creates a disagreement.

Expose the $K=\pi(p)-\pi(y)\sim p/(2\log p)$ remaining primes in a uniform random order independent of the phases. At each of the first $k=\lfloor K/2\rfloor$ steps consider the **still unstruck** set. While its size stays at least $m/2$, the probability of striking fewer than $m/(4p)$ of its rows is at most
$$
 \frac{C''p^2}{m K}\ll\frac{(\log p)^3}{r p}.
$$
Indeed, the next prime is uniform among at least $K/2$ remaining primes, its residue is uniform, and the sum of fractions of exceptional classes over the remaining primes is $O(p^2/m)$ by (H4) applied afresh. A nonexceptional class has at least $(m/2)/(2q)$ sites.

If $D\le km/(16p)$ the size constraint holds at every step and at least half the steps must be exceptional. For any specified set of steps multiply the conditional bounds, counting a step only while the size constraint holds. Summing over choices costs at most $2^k$. This gives an upper probability $\exp(-c'' p)$. Since $km/(16p)\gg r p^2/(\log p)^3$, (S7) follows. Random ordering leaves the final event unchanged.

Take $r=r_0$ for zero changes. For the other assertion take $r=\max(r_0,h(\log p)^3/(c p^2))=o(\log p)$. For the reverse inequalities, the physical phase gives $D(0)=0$ and has probability $1/P$ with $\log P\sim p$. This proves (S8). ∎

**The leading price.** For the unrestricted phase, the singleton estimate (S4a) gives more. Uniformly along any sequence $0\le h=o(p^2/(\log p)^3)$,
$$
 \boxed{\quad -\log\Pr(D\le h)\sim p .\quad} \tag{S9}
$$
In particular exact agreement alone determines all but $o(p)$ bits, with no separate observation of the early count.

Fix $0<a<1$, $0<\delta<1$ and put $y=\lfloor ap\rfloor$. The interval $p<n\le y^2$ has length $x=y^2-p$ with $y/\sqrt x\to1$. Therefore (S4a) through $y$ leaves $m\gg_a p^2/(\log p)^2$ sites **at every phase**. With $K=\pi(p)-\pi(y)$, expose the first $\lfloor(1-\delta)K\rfloor$ remaining primes in a uniform random order. Under the event in (S9) at least half the sites survive during all these steps, since $h=o(m)$. The number of steps striking at least $m/(4p)$ fresh sites is at most $4ph/m=o(K)$. Each other step while the size constraint holds has conditional probability $O_{a,\delta}((\log p)^3/p)$ by (H4). Summing over choices of steps costs at most $2^K$. The negative logarithm of the resulting bound is at least
$$
 ((1-\delta)K-o(K))\big(\log p-O_{a,\delta}(\log\log p)\big)-K\log2
 =\big((1-\delta)(1-a)-o(1)\big)p .
$$
Let $\delta$ and $a$ decrease to zero, then use $D(0)=0$ for the opposite inequality. ∎

At $h=0$ the number of agreeing shifts is consequently $\exp(o(p))$. Whether the physical phase is eventually unique remains open. For a larger allowance $p^2/(\log p)^3\ll h=o(p^2/(\log p)^2)$, (S8) leaves the leading bit cost undetermined.
