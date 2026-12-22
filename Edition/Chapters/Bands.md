# How few prime bands can decide the Robin test?

Start at the fourth powers $j^4$. At each start one can test the counts between consecutive squares on a sequence of **shorter** overlapping bands. Each band can occupy a vanishing fraction of the interval from $j^4$ to $16j^4$. Even an error of one prime in **every** count can be allowed. The resulting eventual inequality is equivalent to the Riemann hypothesis (RH), just as the eventual strict sign of Robin’s margin is.

There are three separate issues. One is how far the starting point may move. Another is how short the individual readings can be. A third is the precision needed to reconstruct a numerical margin. The first two allow substantial losses of information. The last has a different error budget.

## Moving the starting point

Write $\theta(x)=\sum_{p\le x}\log p$ over primes, $a(x)=1/(x\log x)$, $\omega=-a'$, $K_x=\sqrt x\log x$ and
$$
 I(x)=\int_x^\infty(t-\theta(t))\omega(t)\,dt,\qquad
 E_p=-\gamma-\log\log\theta(p)-\sum_{q\le p}\log(1-1/q).
$$
Here $x\ge4$, $p\ge13$ is prime and the sum over $q$ runs through primes. Logs are natural and $\gamma$ is Euler’s constant. Put $G(u)=K_{u^2}I(u^2)$. The local count $L_m$ of [the prime-band test](#ROB.THM005) uses the numbers $N_k=\pi((k+1)^2)-\pi(k^2)$ for $m\le k<4m$. Its exact weights are given again below.

### BAND.LEM001 · Interpolating across a gap in the readings {#BAND.LEM001}

Put
$$
 B(u)=K_{u^2}\big(I(u^2)-I(4u^2)\big),\qquad
 c(u)=K_{u^2}\big(a(u^2)-a(4u^2)\big),\qquad
 U(u)=B(2u)-\frac{c(2u)}{c(u)}B(u).
$$
On $[x,x+h]$, $1\le h\le x/2$, the distance between either $G$ or $U$ and the straight line joining its two endpoint values is
$$
 O\left(\frac{h^2\log x}{x}\right).
$$
For $h=O(\sqrt x)$ the distance is $o(1)$. Both statements hold for $L_m$ on integer arguments and integer endpoints with an additional $O(x^{-1/5}\log^3 x)$ error.

**Proof.** Each term is of the form $f(u) I(bu^2)$ for $b=1,4,16$, with
$$
 f=O(x\log x),\quad f'=O(\log x),\quad f''=O(1/x).
$$
Indeed $c(u)=u^{-1}(1-\log u/(4\log(2u)))$, so the extra ratio is a bounded rational function of $\log u$ with bounded first two derivatives in that variable. Direct differentiation in $u$ gives the displayed estimates, since its first derivative in $\log u$ is $O((\log u)^{-2})$.

The term is absolutely continuous. Its derivative away from the jumps is
$$
 f'(u)I(bu^2)+g(u)\big(\theta(bu^2)-bu^2\big),\qquad
 g(u)=2bu f(u)\omega(bu^2).
$$
The first summand changes by $O(h/x)$, using boundedness of $I$ and $I'(t)=O(1/(t\log t))$ from the prime number theorem. We have $g=O(x^{-2})$ and $g'=O(x^{-3})$. The change due to $g$ alone therefore costs $O(h/x)$. On a segment of length $O(xh)$ near $bx^2$, even counting every integer gives a change $O(xh\log x)$ in $\theta(t)-t$. This bounds the oscillation of the derivative by $O(h\log x/x)$. The secant slope is its average. Integrating once proves the first assertion.

For $h=O(\sqrt x)$ the change in $\theta(t)-t$ is uniformly $o(x^{3/2})$. On lengths below $x^{7/5}$ count every integer as before. On longer lengths use [the short-interval prime number theorem quoted in Chapter 5](#SHORT.THM002), since $x^{7/5}>(bx^2+O(x^{3/2}))^{2/3}$ eventually. Prime powers above the first contribute $O(x\log^2 x)$ even on the whole range through $O(x^2)$, by summing the trivial counts for each exponent. The derivative oscillation is now $o(1/\sqrt x)$, as required.

Finally [the centered count estimate](#CH26.PROP014) at $m,2m,4m$ and [the exact cancellation](#CH26.THM020) give $L_m=U(m)+O(m^{-1/5}\log^3 m)$. Linear interpolation of the errors costs at most their largest absolute value. ∎

### BAND.THM001 · Fourth powers retain both edges {#BAND.THM001}

For any sequence of strictly increasing integer starts $m_j$ with gaps at most $m_j^{1/2+o(1)}$, both upper and lower limits are preserved. In particular
$$
 \begin{aligned}
 \limsup_j G(m_j)&=\limsup_{p\to\infty}K_pE_p,&
 \liminf_j G(m_j)&=\liminf_{p\to\infty}K_pE_p,\\
 \limsup_j L_{m_j}&=\limsup_m L_m,&
 \liminf_j L_{m_j}&=\liminf_m L_m .
 \end{aligned}
$$
Prime limits run through primes, and infinite limits are allowed. The choice $m_j=j^2$ uses cuts $j^4$ for the integral.

If RH fails there are $0<\alpha<1$ and $c_0>0$ such that, for **each** sign $\sigma=\pm1$,
$$
 \sigma L_{m_j}\ge c_0 m_j^\alpha\log m_j
$$
infinitely often. Thus $L_{m_j}<1$ eventually is still equivalent to RH. The same holds for $-L_{m_j}$. By [the strict record criterion](#ROB.THM004), either test is therefore equivalent to $\sigma(n)/n<e^\gamma\log\log n$ at every sufficiently large superabundant number $n$.

**Proof.** First compare both ends of the prime product with the integral. The [moving endpoint identity](#CH26.THM018) and [the positive tail](#CH26.PROP012) give, with $0<H_p^+\le 1/p$,
$$
 I(p)\le E_p+H_p^+\le I(\theta(p))
$$
for large primes. For $p\le y<r$ with $r$ the next prime, $I(y)\le E_p+H_p^+$. For a lower estimate instead choose $q$ with $\theta(q)\le y<\theta(q')$ for the next prime $q'$. The distance from $y$ to $\theta(q)$ is at most $\log q'$, giving
$$
 I(y)\ge I(\theta(q))-O(1/y)\ge E_q+H_q^+-O(1/y).
$$
Indeed $I'(t)=O(1/(y\log y))$ away from the jumps on this short segment. Both $p$ and $q$ are asymptotic to $y$ by the prime number theorem. The scale ratios therefore tend to one and the scaled additive errors vanish. Comparing in both directions gives both limits over real cuts. This argument requires no bound at the scale $1/K_p$ on the tangent gap at the fixed point $p$.

Now apply [BAND.LEM001](#BAND.LEM001). A chord takes its extreme values at the endpoints. Hence gaps $O(\sqrt{m_j})$ preserve the limits over all real cuts for $G$ and all integer cuts for $L$.

For the larger gaps the first interpolation bound alone costs at most $m_j^{o(1)}$. Under failure, [the two signed excursions](#RECORD.COR002) exceed this by a power at arbitrarily late indices of each sign. That proof gives excursions of order at least a constant times $m^\alpha\log m$ for $G(m)$ as well as for $L_m$. For either function one of the two neighboring sampled values must retain at least half the excursion, and its index is asymptotic to the original one. Decrease the constant once more to express the estimate at the sampled index. This preserves both infinite limits.

Under RH [the common oscillation](#CH26.LEM020) expresses both functions to $o(1)$ as bounded uniformly continuous functions of the logarithm of the argument. Each sampled log gap tends to zero, so both edges persist. Also [the two conditional edges for $L_m$](#CH26.COR014) lie strictly between zero and one. The argument by cases uses only the first interpolation bound, hence needs no short-interval prime number theorem. ∎

**A count of exceptions.** Under failure take an excursion $\sigma L_m\ge c_0 m^\alpha\log m$. For every integer $1\le h\le c_1m^{(1+\alpha)/2}$ apply the first interpolation estimate on $[m-h,m+h]$. With $c_1>0$ sufficiently small, at least one endpoint has $\sigma L_{m\pm h}\ge(c_0/2)m^\alpha\log m$. Different distances give different indices. Thus, for each sign, even
$$
 \#\{2\le m\le X:\sigma L_m\ge1\}=O(\sqrt X)
$$
would imply RH. Under RH this count is bounded. The proof does not require every intermediate reading to have the same sign.

On the first three fourth-power starts $m=4,9,16$ the observed $L_m$ are approximately $0.757147$, $0.664621$, $0.647741$. No finite initial group decides an eventual inequality.

### BAND.THM004 · An uncertain starting point {#BAND.THM004}

At every prescribed start $m_j$ of [the sparse test](#BAND.THM001), let a hidden integer $J_j\ge2$ choose the actual reading. Allow any law with
$$
 \mathbb E(J_j-m_j)^2\le m_j^{1+o(1)} .
$$
Then the sequence $\mathbb E L_{J_j}$ retains both the upper and lower limits of $L_m$. In particular the eventual bound $\sigma\mathbb E L_{J_j}<1$, for either fixed sign $\sigma$, is equivalent to RH. The assertion concerns the **means**. An individual sample can land far from its nominal start.

**Proof.** Under RH the readings are bounded and, by [the common oscillation](#CH26.LEM020), agree up to $o(1)$ with a uniformly continuous function of $\log m$. The moment bound gives $J_j/m_j\to1$ in probability. Hence each average differs from $L_{m_j}$ by $o(1)$.

Under failure choose one sign and an excursion $\sigma L_m\ge c_0 m^\alpha\log m$ as in [the sparse test](#BAND.THM001). Put $D=\lfloor c_1m^{(1+\alpha)/2}\rfloor$ with $c_1$ sufficiently small. On **one whole side**, $[m-D,m]$ or $[m,m+D]$, every reading has $\sigma L_l\ge(c_0/2)m^\alpha\log m$. Otherwise take one bad endpoint on each side. Their chord at $m$ would be too low by [the interpolation estimate](#BAND.LEM001) since the error is $O(c_1^2m^\alpha\log m+m^{-1/5}\log^3 m)$. The two distances need not be equal.

Choose a prescribed start within $m^{1/2+o(1)}$ of the midpoint of this good interval using the gap condition. The mean $u=\mathbb E J_j$ differs from that start by at most $m^{1/2+o(1)}$ too. Both integers bracketing $u$ belong to the interval. The same chord estimate for $U$, with $L_l=U(l)+O(1)$, gives $\sigma U(u)\ge(c_0/2)m^\alpha\log m-O(1)$.

For all integers $l\ge2$ we have
$$
 \lvert U(l)-U(u)-U'_+(u)(l-u)\rvert
 \ll (1+\lvert l-u\rvert)^2\frac{\log u}{u}.
$$
Within distance $u/3$ integrate the derivative oscillation estimate in [the interpolation proof](#BAND.LEM001), using length at least one. Farther away, the prime number theorem gives $I(t)=O(1/\log t)$ by integration with its usual logarithmic remainder. Hence $U(l)=O(l)$ and $U'_+(u)=O(1)$ from the derivative formula, enough for the same bound. Averaging at $l=J_j$ cancels the linear term. The remaining error is $m^{o(1)}$ at most by the moment bound, even with unbounded tails. Thus $\sigma\mathbb E L_{J_j}$ has arbitrarily large positive excursions for each sign. ∎

**Why the choice of law matters.** Given a hidden start, independent draws from the same observation law give exchangeability in time. Permuting the prime counts *within* a band is a different experiment. Even preserving their total can change the sign of a reading.

## Splitting a large band into short bands

For integers $2\le s<n<t$ let $a_j^*=a(j^2)$ and define
$$
 \lambda_{s,n,t}(z)=
 \begin{cases}
 (a_n^*-a_t^*)\dfrac{a_s^*-a(z)}{a_s^*-a_n^*},&s^2\le z\le n^2,\\
 a(z)-a_t^*,&n^2\le z\le t^2,\\
 0,&\text{otherwise}.
 \end{cases}
$$
With $z_k=(k+1/2)^2$ and $d_k=2k+1-N_k\log z_k$, write
$$
 T(s,n,t)=K_{n^2}\sum_{s\le k<t}\lambda_{s,n,t}(z_k)d_k.
$$
In this notation $T(m,2m,4m)=L_m$. Each side of the triangle is linear in **$a(z)$**. Its height is $a_n^*-a_t^*$.

### BAND.EX001 · One exchange reverses the reading {#BAND.EX001}

In the eight square intervals from $14^2$ to $22^2$ the actual counts are
$$
 (4,6,7,5,6,6,7,7).
$$
They give $T(14,18,22)\simeq0.1017205$. Exchanging the counts 5 and 7 at indices 17 and 21 keeps the total 48 and gives $-0.0926852$ to seven places. Indeed the count coefficients are $-b_i$ with $b_i=K_{18^2}\lambda_{14,18,22}(z_i)\log z_i$, so the change is $-2(b_{17}-b_{21})$.

Give all $8!/(3!3!)=1120$ distinct arrangements equal weight. Exactly 246 readings are negative. The [finite check](#band-exchange-certificate) bounds the logarithms by their positive series with a geometric remainder. It brackets all values away from zero by more than $0.00022$. The permutation law is exchangeable. Each count has mean six and variance one. The total is fixed, hence distinct counts have covariance $-1/7$. Extending this law to nine positions would give the sum variance $9-72/7<0$. These probabilities describe the chosen permutations. The primes supply one particular order.

### BAND.PROP001 · Exact positive subdivision {#BAND.PROP001}

Take any integer nodes $m=n_0<n_1<\cdots<n_l=4m$ including $2m$. Then
$$
 \boxed{\quad L_m=\sum_{i=1}^{l-1} w_i T(n_{i-1},n_i,n_{i+1}),\qquad
 w_i=\frac{K_{4m^2}\lambda_{m,2m,4m}(n_i^2)}
             {K_{n_i^2}(a_{n_i}^*-a_{n_{i+1}}^*)}>0 .\quad}
$$
The identity holds for any input counts. For an integer $q\to\infty$ with $q=o(m)$ choose $n_i=m+\lfloor im/q\rfloor$, $0\le i\le3q$. Then
$$
 \sum_i w_i\sim\tfrac76 q^2 .
$$

**Proof.** At each interior node only its own triangular function is nonzero. The displayed multiplier makes its weighted height equal to that of the original function including the scale. Both sides vanish at the outer endpoints. Between nodes both are affine in $a(z)$, since the bending point $2m$ was included. Hence the identity holds coefficient by coefficient.

Put $x=n_i/m$. Uniformly for $1\le x\le4$,
$$
 m^2\log(m^2)\,\lambda_{m,2m,4m}(x^2m^2)
 =\ell(x)+o(1),\qquad
 \ell(x)=\begin{cases}
 (1-x^{-2})/4,&x\le2,\\
 x^{-2}-1/16,&x\ge2.
 \end{cases}
$$
The denominator difference $a_{n_i}^*-a_{n_{i+1}}^*$ times $m^2\log(m^2)$ is $(2+o(1))/(qx^3)$ by differentiation, since each step is $(1+o(1))m/q$. The scale ratio is $2/x+o(1)$. Thus $w_i/q=x^2\ell(x)+o(1)$ uniformly. The two parts of the Riemann integral of $x^2\ell(x)$ have values $1/3$ and $5/6$. ∎

For $m=9,q=2$ the nodes are $9,13,18,22,27,31,36$. The five readings are approximately
$$
 (0.242215,0.130347,0.080308,0.066209,0.037038).
$$
Their multipliers are approximately $(0.781201,2.134430,1.374422,1.037703,0.488726)$. The positive sum recovers $L_9$. The multipliers do not sum to one.

### BAND.LEM002 · The cost of a miscount {#BAND.LEM002}

Let $h=n-s$ and $g=t-n$. Suppose $h\sim g$, $h\to\infty$ and $h=o(n)$. The largest possible absolute change in $T(s,n,t)$ per unit of **total** absolute count error and per unit of **maximum** absolute count error are respectively
$$
 \boxed{\quad
 (4+o(1))\frac{h\log n}{n^2},\qquad
 (4+o(1))\frac{h^2\log n}{n^2}.\quad}
$$
For $L_m$ the corresponding quantities are $(3/4+o(1))\log m/m$ and $(1+o(1))\log m$.

**Proof.** The exact answers are the maximum and sum of the positive numbers
$$
 b_k=K_{n^2}\lambda_{s,n,t}(z_k)\log z_k,\qquad s\le k<t.
$$
One added unit at the largest coefficient attains the first bound. One added unit at each position attains the second. On the short band $-\frac{d}{du}a(u^2)=(2+o(1))/(n^3\log(n^2))$ uniformly. The peak height $a_n^*-a_t^*$ is therefore $(2+o(1))g/(n^3\log(n^2))$. Dividing the weights by that height gives the triangle with slopes $1/h$ and $-1/g$ in $u=\sqrt z$, up to a uniform $o(1)$ in value. At $k+1/2$ its maximum tends to one and its sum is asymptotic to $(h+g)/2$. Multiplication by $K_{n^2}\log(n^2)$ gives the two constants. For the original band use [the function $\ell$](#BAND.PROP001). Its maximum is $3/16$ and its integral is $1/4$. The coefficients are $(4\log m/m)(\ell((k+1/2)/m)+o(1))$. ∎

For example the counts on $14\le k<22$ are $4,6,7,5,6,6,7,7$. At $(s,n,t)=(14,18,22)$ the largest cost of one error rounds to $0.108917$. Adding one to every count reduces $T$ from $0.101720$ to $-0.382887$. A coherent change has a much larger effect than an isolated one.

### BAND.THM002 · A strict test with errors on every square interval {#BAND.THM002}

At each $m=j^2$ choose an integer $q=q(m)\to\infty$, $q=m^{o(1)}$. Use the $3q-1$ short readings of [BAND.PROP001](#BAND.PROP001). Let $\widetilde T_i$ denote any reported readings obtained by adding real errors of magnitude at most $E_m$ per cell. Even separate changes in overlapping readings are allowed. Assume
$$
 \limsup_{j\to\infty}\frac{4 E_m\log m}{q^2}<1 .
$$
Then
$$
 \boxed{\quad \mathrm{RH}\quad\Longleftrightarrow\quad
     \lvert\widetilde T_i\rvert<1
     \text{ on every reading at all sufficiently late starts}.\quad}
$$
Either one-sided test alone also suffices. Under failure, for some $\alpha>0$ and each sign $\sigma$,
$$
 \max_i \sigma\widetilde T_i\gg m^\alpha\log m/q^2
$$
on an unbounded subsequence of the prescribed starts.

**Proof under RH.** For $s<n$ set
$$
 B_{s,n}=K_{s^2}\int_{s^2}^{n^2}(u-\theta(u))\omega(u)\,du,
 \qquad c_{s,n}=K_{s^2}(a_s^*-a_n^*).
$$
On the chosen triples $n/s,t/n\to1$ and $c_{n,t}/c_{s,n}\to1$ uniformly, by the derivative estimate above. The weighted sums $F_{s,n}$ of [CH26.COR013](#CH26.COR013) equal $B_{s,n}+o(1)$ uniformly by [the two endpoint replacements](#CH26.PROP014). Expanding the finite expression gives
$$
 T(s,n,t)=F_{n,t}-\frac{c_{n,t}}{c_{s,n}}F_{s,n}.
$$
Indeed the initial deficit cancels and the remaining coefficients on the first piece are proportional to $a_s^*-a(z_k)$. Under RH [CH26.LEM020](#CH26.LEM020) gives $G(s)=2+W(\log(s^2))+o(1)$ with bounded uniformly continuous $W$. Therefore $B_{s,n}=G(s)-(K_{s^2}/K_{n^2})G(n)=o(1)$, and likewise on the second piece. All true readings tend uniformly to zero.

With $x=n_i/m$ the maximum change allowed by the error budget is
$$
 (4+o(1))E_m\log m/(x^2 q^2)
$$
by [BAND.LEM002](#BAND.LEM002), uniformly in $i$. The hypothesis leaves a strict margin below one.

**Proof under failure.** On the subsequence of [BAND.THM001](#BAND.THM001) for a prescribed sign, the exact positive subdivision gives
$$
 \max_i \sigma T(n_{i-1},n_i,n_{i+1})
 \ge \frac{\sigma L_m}{\sum_i w_i}\gg m^\alpha\log m/q^2 .
$$
This tends to infinity since $q=m^{o(1)}$. The errors above are bounded. Hence neither one-sided inequality can persist. ∎

**A choice tolerant of unit errors.** Take $q=\lceil3\sqrt{\log m}\rceil$, ignoring the finite starts with $q>m$. Errors of one in every count cost at most $4/9+o(1)$ per short reading. Through $m\le M$ this uses $O(\sqrt{M\log M})$ readings. The overlapping bands together still use all counts in each large band. The saving concerns the number of statistics and the width of each one.

The constant four is sharp for this absolute-value test. Under RH set $q\sim C\sqrt{\log m}$ and add one to all counts. At the first interior node $x\to1$, so $\widetilde T_1\to-4/C^2$. For $C<2$ this breaks the test, even with mutually consistent perturbations across all starts. At $C=2$ this limit alone does not settle a strict inequality. The defective counts are an observation model and need not themselves come from another set of primes.

### BAND.COR001 · A distinction at the critical leading constant {#BAND.COR001}

With the fourth-power starts above let $l=\log m$ and
$$
 q_+=\lceil 2\sqrt l+l^{1/4}\rceil,\qquad
 q_-=\lfloor 2\sqrt l-l^{1/4}\rfloor.
$$
Both choices have $q\sim2\sqrt l$. With $q_+$ the absolute-value test in [BAND.THM002](#BAND.THM002) remains equivalent to RH for **every** observation sequence with errors bounded by one. With $q_-$, adding one to each count breaks that test even under RH.

**Proof.** We need a rate for the true readings under RH. Here is a direct modulus of continuity for the series in [CH26.LEM020](#CH26.LEM020). Each interval of length one at height $v\ge0$ contains $O(\log(2+v))$ zero ordinates counted with multiplicity. Indeed put $f(s)=(s-1)\zeta(s)$ and use
$$
 \zeta(s)=s/(s-1)-s\int_1^\infty \{u\}u^{-s-1}\,du .
$$
This follows by integrating the integer-part function for $\Re s>1$ and continuing to $\Re s>0$. On a disk of radius $R=15/8$ about $2+i(v+1/2)$ the formula gives $|f|\ll(2+v)^2$. At the center $|f|\ge1/4$ since $\sum_{k\ge2}k^{-2}\le1/4+\int_2^\infty t^{-2}dt=3/4$. The zeros in question are within radius $7/4$ under RH. In coordinates $z$ from the center divide out, with multiplicity, the factors
$$
 R(z-z_j)/(R^2-\overline{z_j}z)
$$
for those zeros. Their boundary moduli are one and their center moduli at most $14/15$. The maximum principle bounds $1/4$ by $O((2+v)^2)(14/15)^M$ for $M$ such zeros, proving the count.

For $0<r\le1/2$, bound each cosine difference by $\min(2,\eta r)$ at ordinate $\eta$. Summing first over unit intervals through $1/r$ and then over the tail gives
$$
 \sup_u |W(u+r)-W(u)|\ll r\log^2(2/r).
$$
The real-variable estimate for the log product in [CH26.LEM020](#CH26.LEM020), together with the RH tangent and tail bounds in [ROB.THM005](#ROB.THM005), gives $G(s)=2+W(\log(s^2))+O(1/\log s)$. Indeed the scaled tangent costs $O(\log^4 s/s)$ and the scaled tail costs $O(\log s/s)$. In the short differences above the two log arguments differ by $O(1/q)$ and the scale ratio is $1+O(1/q)$. With [the quantitative count replacement](#CH26.PROP014) we obtain
$$
 \max_i |T_i|\ll \log^2(2q)/q + 1/l
             =o(l^{-1/4})\qquad(q=q_\pm).
$$

For these choices the relative error in the count amplification at node $x=n_i/m$ is $O(1/q+1/l+q/m)$. To see this in [the triangle calculation](#BAND.LEM002), both widths equal $m/q+O(1)$, the derivative differs from $2/(n_i^3\log(n_i^2))$ in magnitude by a relative $O(1/q+1/l)$, and the linear triangle has exact midpoint sum $(h+g)/2$. The largest amplification over all nodes is therefore
$$
 \frac{4l}{q_\pm^2}(1+O(l^{-1/2}))
 =1\mp l^{-1/4}+O(l^{-1/2}),
$$
since $x\ge1$ and the first node has $x=1+O(1/q)$. With $q_+$ even the maximum error leaves enough room for the true readings. With $q_-$ the stated coherent perturbation exceeds one in magnitude there. Under failure the power excursions used in [BAND.THM002](#BAND.THM002) still dominate all bounded changes. ∎

## Recovering the size of the margin

A test of a sign and an estimate of a value have different sensitivities. In particular, adding the short readings back together can amplify their errors by order $q^2$. There is a second loss when recovering the margin from finitely many large bands. We can compute this loss exactly for a bounded three-term recurrence.

### BAND.THM003 · Sharp recovery with noisy or missing readings {#BAND.THM003}

Let $N\ge0$, $\beta>0$ and $|x_j|\le\beta$ for $-N-1\le j\le N+1$. The available readings are
$$
 y_j=(Ax)_j+\delta_j,\qquad
 (Ax)_j=\frac{5x_j-2x_{j-1}-2x_{j+1}}4,
 \qquad |\delta_j|\le e_j \quad (|j|\le N).
$$
Allow a missing reading by setting $e_j=\infty$ and imposing no condition there. No extra structure is assumed on $x$ or on the errors.

The smallest possible worst-case error of an estimate of $x_0$ is $v_0$, where $v$ is the unique solution of
$$
 v_{-N-1}=v_{N+1}=\beta,\qquad
 v_j=\min\!\left\{\beta,\frac45 e_j+
                 \frac25(v_{j-1}+v_{j+1})\right\}.
$$
At a missing site use $v_j=\beta$. If every error bound equals $e<\infty$, put $R=2^{N+1}$ and $\rho=2/(R+R^{-1})$. The exact answer is
$$
 \boxed{\quad v_0=\min\{\beta,\rho\beta+4(1-\rho)e\}.\quad}
$$

**Proof.** The iteration on the interior with the stated boundary values is increasing in its input coordinates and contracts maximum distance by at most $4/5$. Starting at zero it stays in $[0,\beta]$ and converges to the unique fixed point.

For any two signals consistent with the same observations, let $d$ be half their difference. Then $|d_j|\le\beta$ and $|(Ad)_j|\le e_j$ at each measured site. The triangle inequality makes $|d|$ no larger than its image under the iteration, including the boundary. Iteration gives $|d|\le v$. Estimate the center by the midpoint of the range of feasible center values. This compact interval exists for data arising in the model, since all constraints are closed and convex inside a bounded box. Its half-length is at most $v_0$.

Conversely, $0\le (Av)_j\le e_j$ at each measured site. At a site below the cap its value equals $e_j$. At a capped site its upper bound follows from the minimum and its lower bound is $\beta/4$ since the neighbors are at most $\beta$. Both $v$ and $-v$ can therefore produce zero readings. The center error cannot be smaller than $v_0$.

If $e\ge\beta/4$, the constant $\beta$ solves the system. Otherwise
$$
 v_j=4e+(\beta-4e)\frac{2^j+2^{-j}}{R+R^{-1}}
$$
has the required boundary values and stays below the cap in the interior. Substitution uses $A\mathbf1=\mathbf1/4$ and $A(2^{\pm j})=0$. ∎

With exact readings a missing site acts as an unknown boundary. If the nearest such sites, including the two outer boundaries, lie at $-l$ and $r$ with $l,r>0$, then
$$
 v_0=\beta\frac{2^l+2^r}{1+2^{l+r}}
$$
by solving the homogeneous recurrence between them. A missing center itself leaves error $\beta$. For three readings with none missing, $N=1$ gives $\rho=8/17$. At error $e=\beta/8$ the sharp radius is $25\beta/34$.

### BAND.COR002 · From fourth powers back to the records {#BAND.COR002}

Assume RH. Let $p$ be the largest prime divisor of a superabundant number $n$. Use $\beta=2+\gamma-\log(4\pi)$ and $d=2\sqrt2-2$. For fixed $N$ and $|j|\le N$ choose the square start
$$
 m_j=\left\lfloor\sqrt{2^{j-1}\sqrt p}\right\rfloor^2.
$$
Read $L_{m_j}-1/2$ with absolute errors at most $e$. Then the scaled record margin $K_p(\gamma-F(n))$, with $F(n)=\log(\sigma(n)/(n\log\log n))$, admits an estimate with error at most
$$
 \min\{\beta,\rho\beta+4(1-\rho)e\}+o(1)
$$
uniformly on the support. Here $p\to\infty$ after $N$ is fixed. With some readings missing and unequal errors, $v_0+o(1)$ holds with the preceding system.

**Proof.** The logarithms $\log(4m_j^2)$ differ from $\log p+j\log4$ by $o(1)$. By [the common oscillation](#CH26.LEM020), uniform continuity and the cosine addition formula, the centered readings equal $(Ax)_j+o(1)$ for
$$
 x_j=W(\log p+j\log4),\qquad |x_j|\le\beta .
$$
By [the uniform passage to records](#ROB.COR003) the requested quantity is $d-x_0+o(1)$. This uses the same fixed-support optimum as [the logarithmic spectrum](#CH26.THM021).

The unknown rate of the vanishing errors calls for a stable estimator defined even outside the set of feasible observations. At each measured site take the upper constraint
$$
 x_j\le\min\{\beta,\tfrac45(y_j+e_j)+\tfrac25(x_{j-1}+x_{j+1})\}.
$$
Iterate its right side with boundary $\beta$ and value $\beta$ at missing sites. Denote the fixed point by $U(y)$. The opposite bound is $-U(-y)$. For exactly feasible data the true signal lies between them by monotonicity. Moreover $(U(y)+U(-y))/2\le v$ by concavity of the minimum with a constant, followed by iteration. Thus $(U_0(y)-U_0(-y))/2$ achieves the stated error. Under a maximum change $\varepsilon$ of measured inputs the fixed points change by at most $4\varepsilon$ by contraction. Apply this to remove the $o(1)$ analytic errors and subtract the resulting estimate from $d$. ∎

**The spectrum with the same starts.** Under RH assign $L_{j^2}$ to its entire log cell $[\log(4j^4),\log(4(j+1)^4))$. These marks differ by $o(1)$ from the marks on the finer cells of [CH26.THM021](#CH26.THM021), since the new widths tend to zero and the same uniformly continuous series applies. Their logarithmic means, variances and coefficients at each fixed frequency are unchanged. Indeed the uniformly bounded differences on any finite initial segment have vanishing weight on long intervals, and all later differences can be made uniformly small. This also covers squares of the bounded marks.

The lower bounds for indistinguishable pairs in [BAND.THM003](#BAND.THM003) are exact for the bounded recurrence. Whether zeta zeros can realize those pairs is a different question. A finite list of readings with a limiting error estimate is not a certificate of a particular record's strict sign.

### BAND.PROP002 · When the two boundary phases are linked {#BAND.PROP002}

Assume RH and use the readings of [BAND.COR002](#BAND.COR002) with a common error bound $e$. Put $M=N+1$ and
$$
 B_M=\sum_{\eta>0} b_\eta\,\lvert\cos(M\eta\log4)\rvert
$$
with the positive coefficients of [the common oscillation](#CH26.LEM020). The scaled margin can be estimated with error at most
$$
 \min\{\beta,\rho B_M+4(1-\rho)e\}+o(1).
$$
If even one $M\eta\log4$ lies outside $\pi\mathbb Z$ and $e\le\beta/4$, this improves strictly on the limiting bound for arbitrary bounded signals.

**Proof.** Solve $Az=y$ with zero values at $\pm M$ and the centered noisy observations as right side. The contraction in [BAND.THM003](#BAND.THM003) without the cap gives uniqueness, positivity of the inverse and continuous dependence on these inputs. At the center, two boundary values $a,b$ contribute $\rho(a+b)/2$ by symmetry and the homogeneous solution $(2^j+2^{-j})/(2^M+2^{-M})$ for unit boundaries. Uniform forcing $e$ with zero boundaries contributes $4(1-\rho)e$ by subtracting the homogeneous correction from the constant $4e$. This bounds the absolute response to any errors of size at most $e$, and the analytic errors add $o(1)$.

For the actual signal the boundary average equals
$$
 \frac{x_{-M}+x_M}{2}=
 \sum_{\eta>0} b_\eta \cos(\eta\log p)\cos(M\eta\log4).
$$
Its absolute value is at most $B_M$. Estimate the margin by $d-z_0$, or simply by $d$ if that gives the smaller bound. A single nonresonant ordinate reduces $B_M$ by at least $b_\eta(1-\lvert\cos(M\eta\log4)\rvert)>0$. This argument needs no independence of the phases. $\square$

For example with just the middle reading ($N=0$), the zero-boundary estimate of $x_0$ is $4y_0/5$. The boundary term costs at most $4B_1/5$. The optimal error over actual zeta signals may be smaller still.

## Discrepancy blowout charts for the prime bands {#band-charts}

The start index $m$ corresponds to the physical starting square $m^2$. The short-band rows use adjacent widths $h\sim g$, growing and $o(n)$. The recovery rows use the bounded recurrence. The [verified Riemann hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) selects the positive branch of each equivalent test. The opposite branch records what a failure would force. Bounds on a weighted band still allow individual intervals to be empty.

| Problem | Window | Reference | Log term | Budget | Required change or bound |
|---|---|---|---|---|---|
| [Hidden excursion](#chart-band-chord) | Start gap $h$ at $x$ | Chord through endpoints | $\log x$ | Two readings | Error $O(h^2\log x/x+x^{-1/5}\log^3 x)$ |
| [Square-root spacing](#chart-band-huxley) | $h=O(\sqrt x)$ | Same chord | $K_{x^2}$ | Short-interval prime estimate | Error $o(1)$ |
| [Moving the cut](#chart-band-moving) | $m_j^2$ | Product error $E_p$ | $K_p$ | Start gaps $\le m_j^{1/2+o(1)}$ | Both limiting edges retained |
| [Fourth powers](#chart-band-fourth) | $j^4$ to $16j^4$ | Prime counts | $K_{4j^4}$ | One $L_{j^2}$ | Both limiting edges retained |
| [Sparse RH test](#chart-band-sparse) | Same start gap allowance | Either sign | $\log m$ | Eventual bound one | Failure forces excursions $\gg m^\alpha\log m$ |
| [Exception count](#chart-band-exceptions) | $m\le X$ | One prescribed sign | None | Even $O(\sqrt X)$ suffices for RH | Failure forces $\gg X^{(1+\alpha)/2}$ repeatedly |
| [Arbitrary nodes](#chart-band-nodes) | Include $m,2m,4m$ | Linear in $a(z)$ | $K_{n_i^2}$ | One reading per interior node | Exact positive sum |
| [Reconstruction cost](#chart-band-amplification) | $3q$ near-equal parts | $q\to\infty$, $q=o(m)$ | None | Unit reading errors | Amplification $\sim7q^2/6$ |
| [One wrong unit](#chart-band-single) | Short band | One count changed | $\log n$ | Total error one | Maximum $\sim4h\log n/n^2$ |
| [Coherent errors](#chart-band-coherent) | Short band | Same sign everywhere | $\log n$ | One per count | Maximum $\sim4h^2\log n/n^2$ |
| [Original band](#chart-band-large-error) | $m\le k<4m$ | All counts plus one | $\log m$ | One per count | Decrease $\sim\log m$ |
| [Shrinking width](#chart-band-thin) | $q=m^{o(1)}\to\infty$ | $3q-1$ readings | $\log m$ | True marks $o(1)$ under RH | Under failure $\gg m^\alpha\log m/q^2$ repeatedly for each sign |
| [Unit-error RH test](#chart-band-unit) | $m=j^2$ | $q=\lceil3\sqrt{\log m}\rceil$ | Natural logs | One per count | Change $\le4/9+o(1)$ |
| [Critical scale](#chart-band-critical) | $q\sim C\sqrt{\log m}$ | Counts plus one | Natural logs | $C<2$ | First mark tends to $-4/C^2$ under RH |
| [Two near-critical choices](#chart-band-border) | $q_+,q_-$ | $l=\log m$ | Natural logs | Unit count errors | Maximum $1\mp l^{-1/4}+O(l^{-1/2})$ |
| [Noisy recovery](#chart-band-noise) | $2N+1$ interior sites | Bound $\beta$ | $R=2^{N+1}$ | Uniform error $e$ | Exact radius $\min(\beta,\rho\beta+4(1-\rho)e)$ |
| [Unequal budgets](#chart-band-unequal) | Finite recurrence | Cap $\beta$ | None | Error bounds $e_j$ | Exact radius $v_0$ |
| [Missing readings](#chart-band-missing) | Nearest gaps $-l,r$ | Exact data elsewhere | Base two | Unknown boundaries | Radius $\beta(2^l+2^r)/(1+2^{l+r})$ |
| [Record margin](#chart-band-record) | One support through $p$ | Assume RH | $K_p$ | Fixed $N$ | Error $\le v_0+o(1)$ |
| [Linked boundaries](#chart-band-linked) | $N+1=M$ | Common log phase | $M\eta\log4$ | Uniform error $e$ | Boundary cost $\le\rho B_M$ |
| [Sharpness for actual zeros](#chart-band-sharp) | Finite centered readings | Assume RH | Phase orbit | Errors bounded by $e$ | Exact optimum unknown |
| [Spectrum](#chart-band-spectrum) | Fourth-power starts | Assume RH | Weight by log width | Fixed frequency | Coefficient unchanged |
| [Means at uncertain starts](#chart-band-average) | Sparse starts $m_j$ | Prime readings $L_l$ | $\log m_j$ | Mean square shift $\le m_j^{1+o(1)}$ | Both limiting edges preserved |
| [An exchange inside a band](#chart-band-shuffle) | Square indices 14 through 21 | All permutations | Eight weights | Fixed total 48 | 246 negative readings out of 1120 |
