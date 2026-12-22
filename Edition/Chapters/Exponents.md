# The price of a missing exponent

In the integer $10080=2^5 3^2\cdot5\cdot7$, the four first omitted prime powers are $64,27,25,49$. The prime five gives the smallest of them. If we keep only columns already containing a square, three gives the smallest omission. A narrow question about the next digit leads to a broader one. How much of the entire loss is due to the first available layer, and when do several layers have to be counted together?

On a large record with largest prime $p$, the transition takes place around height $\sqrt{\log p}$. At a height asymptotic to this scale, roughly $1-e^{-1}$ of the remaining geometric loss comes from the first layer under consideration. At much greater heights the fraction can tend to zero. To locate that transition we first quantify how closely actual purchases follow a common price.

## Paying almost exactly for a fractional digit

Use natural logarithms. A record is a superabundant integer, a strict record for $R(n)=\sigma(n)/n$ as $n$ increases. A digit $(q,j)$ raises the exponent of a prime $q$ from $j-1$ to $j$. Its cost in log size and its [gain in $\log R$](#ROB.LEM002) are
$$
 \log q,\qquad g(q,j)=\log\left(1+\frac1{q+\cdots+q^j}\right).
$$
Write $f_j(q)=\log q/g(q,j)$ for the inverse rate. For real $x\ge2$ the same formula gives the increasing function
$$
 f_j(x)=x^j\log x\,(1+O(1/x))
$$
uniformly in $j\ge1$, by [the geometric bounds](#CH26.THM014).

Order all digits by increasing inverse rate, breaking ties arbitrarily. At log budget $s$, take a prefix of whole digits followed by a fraction of the next digit exactly filling the available space. Let $U(s)$ be the resulting gain, $D$ the inverse rate of that next digit, and $\mathcal I$ the whole prefix. Use the right-hand rate at a boundary. For any integer $n$ of log size at most $s$, with digit set $\mathcal J$, the [exact price identity](#RECORD.THM001) is
$$
 D(U(s)-\log R(n))=s-\log n+
  \sum_{(q,j)\in\mathcal I\triangle\mathcal J}
      \lvert Dg(q,j)-\log q\rvert.
$$
Every term is nonnegative. Put $D=e^v v$. The relation $D\sim s\log s$ from the same result implies $v\sim\log s$.

### EXCHG.LEM001 · An exchange with growing order {#EXCHG.LEM001}

For large $v$ put $h=\lfloor\sqrt v/6\rfloor$. For $t>0$ define $z(t)>0$ by $e^{t z(t)}z(t)=D$. Then
$$
 b=\sum_{i=0}^h(-1)^i\binom hi z(h+i)
   =\frac{v}{h\binom{2h}h}
      \left(1+O\left(\frac{h\log h}{v}\right)\right)>0 .
$$
The alternating sum uses $2^h$ terms counted with multiplicity. Its size is of order $v4^{-h}/\sqrt h$. Estimating the terms separately to a relative precision of order $1/v$ would lose this small difference.

**Proof.** Write $w(t)=t z(t)$. It satisfies
$$
 w=v+\log t-\log(w/v).
$$
We need the derivative of order $h$, so estimates at each fixed order would not suffice. For any $x\in[h,2h]$ consider the complex disc $\lvert t-x\rvert\le x(1-1/h)$. It lies in the right half-plane with $1\le\lvert t\rvert\le4h$. Use principal logarithms. For large $h$, the right side of the equation maps the disc $\lvert w-v\rvert\le 5\log h$ into itself and has derivative in $w$ of modulus at most $2/v$. Indeed $\lvert\log t\rvert\le\log(4h)+\pi/2$ and $\lvert\log(w/v)\rvert\le 10\log h/v$. Iteration from $w=v$ converges uniformly to an analytic solution in the interior, agreeing with the positive real solution on the positive real interval there.

On the disc, $\lvert z(t)-v/t\rvert\le 5h\log h/x$. Cauchy's derivative estimate, taking radii up to $x(1-1/h)$, gives
$$
 (-1)^h z^{(h)}(x)=\frac{v h!}{x^{h+1}}
    \left(1+O(h\log h/v)\right),
$$
since $(1-1/h)^{-h}$ is bounded. Integrate at $x=h+u_1+\cdots+u_h$ over the unit $h$-cube. Repeated use of the fundamental theorem of calculus gives the stated alternating difference. The main term is the same difference applied to $v/t$, namely
$$
 v\int_0^1 y^{h-1}(1-y)^h\,dy
 =v\frac{(h-1)!\,h!}{(2h)!}.
$$
The relative error is uniform and the main integrand is positive. Stirling's formula gives the order. ∎

**Numerical check.** For $h=8$, $v=2304$, the signed sum is approximately $0.022374907578$, or $0.999878682404$ times the beta-integral main term. This evaluates the smooth difference alone. The availability of all required primes is an asymptotic assertion.

### EXCHG.THM001 · An exponential bound in the square root of the log scale {#EXCHG.THM001}

For all sufficiently large real budgets $s$,
$$
 \boxed{0\le D\left(U(s)-\max_{\log n\le s}\log R(n)\right)
       \ll \exp\left(-\tfrac15\sqrt{\log s}\right).}
$$
This bounds the unused log budget and the **sum** of the absolute pricing errors simultaneously.

**Prime input.** Use Huxley's short-interval prime number theorem in the form given in [SHORT.THM002](#SHORT.THM002). Uniformly for $x^{2/3}\le l\le x$ as $x\to\infty$,
$$
 \theta(x+l)-\theta(x)=(1+o(1))l,\qquad
 \theta(x)=\sum_{q\le x}\log q .
$$
Here and below sums over $q$ are over primes. The von Mangoldt form gives this statement after removing higher powers at cost $O(\sqrt x\log(2x))$. Indeed each base at most $\sqrt{2x}$ contributes at most $\log(2x)$.

**Proof.** Use $h,b,z$ from [the growing-order exchange](#EXCHG.LEM001). Put $\delta=e^{-5h}$. At each height $h\le j\le2h$, take primes in the two bands
$$
 \delta<\log q-z(j)<2\delta,\qquad
 -2\delta<\log q-z(j)<-\delta.
$$
For real $h\le t\le 2h$, $w(t)=t z(t)\ge v$ by its equation. Thus $z(t)\ge v/(2h)\ge18h$. Also $z(t)=O(h)$ and
$$
 -z'(t)=\frac{w(t)^2}{t^2(1+w(t))}\gg v/h^2 .
$$
The bands at distinct heights are disjoint. Each has ordinary length asymptotic to $e^{z(j)}\delta$, greater than the two-thirds power of its starting point. The prime input supplies $\gg e^{13h}/h$ primes per band, even omitting endpoints.

In these bands
$$
 \log(f_j(q)/D)=j(\log q-z(j))+
     \log\left(\frac{\log q}{z(j)}\right)+O(1/q).
$$
Its sign is that of $\log q-z(j)$, and its magnitude is $O(h\delta)$. The neighboring rates differ by factors asymptotic to $q$. Thus each upper-band prime has exactly $j-1$ copies in the whole prefix and each lower-band prime has exactly $j$. Altering the last copy as prescribed below incurs mismatch $O(v\delta)$ per digit.

For even $i$ add one digit on each of $\binom hi$ distinct upper-band primes at height $h+i$. For odd $i$ remove one from each of as many lower-band primes. The change in log size is $b+O(2^h\delta)$, between $b/2$ and $2b$ for large $h$. Each altered column remains legal because only the last copy is removed or the immediate successor is added. Use fresh primes for each repetition.

The initial room is $O(v)$ since the next digit has $q\log q\le D$. While the room is at least $2b$, one more exchange fits. At most $O(v/b)=O(\sqrt h\,4^h)$ exchanges are needed. Their total number of altered digits is $O(\sqrt h\,8^h)$, within even the supply in a single band. The final room is less than $2b$. The exact price identity bounds the loss by
$$
 2b+O(v\sqrt h\,8^h e^{-5h})=O(v4^{-h}/\sqrt h).
$$
Since $h\sim\sqrt{\log s}/6$ and $(\log 4)/6>1/5$, the stated estimate follows. ∎

### EXCHG.COR001 · How close the next record must be {#EXCHG.COR001}

Write $p$ for the largest prime divisor of a record $n>1$, $\lambda=\log p$ and $P=p\lambda$. For the next record $n'$,
$$
 \log(n'/n)\ll e^{-\sqrt{\log\log n}/5}.
$$
Consequently $(X,eX]$ contains $\gg \exp(\sqrt{\log\log X}/5)$ records for all large $X$. Uniformly for every prime $q$ and positive integer $j$, including unused columns, there is an absolute constant $C$ such that
$$
 \begin{aligned}
 j\le a_q &\ \Longrightarrow\quad P/f_j(q)\ge1-Ce^{-\sqrt\lambda/6},\\
 j>a_q &\ \Longrightarrow\quad P/f_j(q)\le1+Ce^{-\sqrt\lambda/6},
 \end{aligned}
 \qquad a_q=v_q(n).
$$

**Proof.** For $\log n\le s<\log n'$ the integer $n$ realizes the maximum. Bound its unused room by [the fractional loss](#EXCHG.THM001) and let $s$ increase to $\log n'$. Within $[\log X,\log X+1]$ each piece between successive records, including the first partial piece, has length at most a constant times $\exp(-\sqrt{\log\log X}/5)$ by applying the same room bound at its right limit. This proves the count.

At $s=\log n$ any digit on the wrong side of the threshold contributes its mismatch to the price identity. Divide by $\log q\ge\log2$ to obtain the displayed comparisons with $D$ in place of $P$ and error $O(e^{-\sqrt{\log s}/5})$. The [two record costs](#ROB.THM002) give $s\sim p$. Test the bought first digit at $p$ and the omitted first digit at the next prime. The short-interval estimate gives that prime as $p+O(p^{2/3})$. Using $f_1(t)=t\log t\,(1+O(1/t))$ squeezes $D/P$ to $1+O(e^{-\sqrt\lambda/6})$, proving the result. ∎

**Why this matters for Robin's score.** The gaps above are between records of $R$, irrespective of the sign of a change in $F(n)=\log R(n)-\log\log\log n$. At a common-price pair $m,mp$ from [ROB.THM003](#ROB.THM003), $\log m\sim p$. The interval between those endpoints now contains $\gg(\log p)\exp(\sqrt{\log p}/6)$ consecutive steps by dividing its log width by the bound just proved. A net change across the pair cannot be read as a single consecutive change.

## Reading many small columns at once

### EXCHG.THM002 · One floor per selected column on almost every support {#EXCHG.THM002}

Let $c_q=(1-1/q)/\log q$. At a prime support through $p$ try the simultaneous predictions
$$
 a_q=\left\lfloor\log_q(c_q P)\right\rfloor,
 \qquad q\le\exp(\sqrt\lambda/12).
$$
Call the support exceptional if **any** record on it disagrees at **any** indicated prime. For large $X$ the number of exceptional primes $p\in[X,2X]$ is
$$
 \ll X\exp(-\sqrt{\log X}/12).
$$
Uniformly for $X\exp(-\sqrt{\log X}/24)\le Y\le X$, the fraction among primes in $[X,X+Y]$ is $O(\exp(-\sqrt{\log X}/30))$. The union of the log cells $[\log p,\log r)$ of exceptional supports, where $r$ is the successor prime, has finite length.

This concerns records with specified support. The floors use a **different coefficient for each prime**. The assertions count prime supports or their widths, without giving each record one vote.

**Proof.** By [the elementary exchanges](#ROB.LEM003), $q^{a_q+1}>p/2$ and hence $q^{a_q}\ge\max(q,p/(2q))\ge\sqrt{p/2}$ for $q\le p$. At heights $a_q$ and $a_q+1$ we may use the geometric formula
$$
 g(q,j)=(1-1/q)q^{-j}(1+O(q^{-j}))
$$
uniformly. Substitution in [the column prices](#EXCHG.COR001), with $\varepsilon=e^{-\sqrt\lambda/6}$, yields
$$
 (1-O(\varepsilon))c_q P/q\le q^{a_q}\le(1+O(\varepsilon))c_q P.
$$
Thus a wrong floor at $q$ requires
$$
 \operatorname{dist}(\lambda+\log\lambda+\log c_q,(\log q)\mathbb Z)
 \le C_0\varepsilon
$$
for a fixed constant $C_0$. This last test involves the support prime alone.

Put $v=\log X$. On $[v,v+\log2]$ the derivative of $u+\log u$ is between one and two. The lattice spacing $\log q\ge\log2$ therefore leaves a bounded number of possible lattice points per $q$. Each contributes an interval of length $O(e^{-\sqrt v/6})$ in $u$, containing $O(Xe^{-\sqrt v/6}+1)$ possible integers $p$ after exponentiation. The number of primes to check is at most $O(e^{\sqrt v/12})$. Summation proves the first assertion. Divide by the short-interval prime count $\gg Y/\log X$ as in [EXCHG.THM001](#EXCHG.THM001) to prove the second. For log length, enlarge each of the intervals in $u$ on its right by $O(X^{-1/3})$ to cover the successor cells, using the same prime input. This costs $O(e^{-\sqrt v/12})$ in total including the original intervals. Sum over $X=2^m$. ∎

**The two endpoints.** On every sufficiently large nonexceptional support **both** $C=1/(2\log2)$ and $C=1/\log2$ give
$$
 a_q\in\{\lfloor\log_q(CP)\rfloor-1,\lfloor\log_q(CP)\rfloor\}
 \quad\text{for all }q\le p .
$$
Indeed at two we have the exact floor at $c_2 P$, and doubling that scale adds exactly one. For every $q\ge3$ use $c_q\le c_3<c_2$ and $q c_q\ge3c_3>2c_2$ by the monotonicity in [the common-scale test](#RECORD.THM004). The uniform inequalities above give $q^{a_q}\le CP<q^{a_q+2}$ throughout this closed range of constants. The lower endpoint does fail on arbitrarily late records by that same test. Whether the upper one works on **every** late record remains open here.

| Test | Window | Reference | Scale | Budget | Discrepancy or price |
|---|---|---|---|---|---|
| [Alternating exchange](#chart-exchg-difference) | Heights $h$ through $2h$ | Smooth log costs | $h=\lfloor\sqrt v/6\rfloor$ | $2^h$ terms | Increment $\sim v/(h\binom{2h}h)$ |
| [Fractional price](#chart-exchg-rounding) | All log budgets $s$ | $U(s)$ | Inverse rate $D$ | Whole digits | Scaled loss $\ll e^{-\sqrt{\log s}/5}$ |
| [Consecutive records](#chart-exchg-spacing) | $n<n'$ | $\log n$ | $\log\log n$ | Next record | $\log(n'/n)\ll e^{-\sqrt{\log\log n}/5}$ |
| [Number of records](#chart-exchg-count) | $(X,eX]$ | Unit log length | $\log\log X$ | All records | $\gg e^{\sqrt{\log\log X}/5}$ |
| [One new prime](#chart-exchg-pair) | Common-price pair $m,mp$ | Width $\lambda$ | $\lambda=\log p$ | Consecutive steps | $\gg\lambda e^{\sqrt\lambda/6}$ |
| [Digit prices](#chart-exchg-prices) | All $(q,j)$ | Unit threshold | $P/f_j(q)$ | One record | Wrong-side error $\ll e^{-\sqrt\lambda/6}$ |
| [Many floors](#chart-exchg-floors) | $X\le p\le2X$ | All records on a support | $q\le e^{\sqrt\lambda/12}$ | Disagreement at any $q$ | $\ll Xe^{-\sqrt{\log X}/12}$ exceptional supports |
| [Short support band](#chart-exchg-band) | $[X,X+Y]$ | Uniform among primes | $Y\ge Xe^{-\sqrt{\log X}/24}$ | $Y\le X$ | Exceptional fraction $\ll e^{-\sqrt{\log X}/30}$ |
| [Common endpoints](#chart-exchg-endpoints) | Both endpoint constants | All columns | $CP$ | Nonexceptional support | Two choices suffice throughout |

## Moving the depth of the observation

From now on allow either a record or **any** integer maximizing $F$ among numbers with all primes through $p$ present and no others. Call the latter a support optimum. We use $p\to\infty$ in both experiments. Write $x_j$ for the largest prime whose column has height at least $j$, or one if there is none. Write $s_j$ for the next prime after $x_j$. In both experiments the columns have nonincreasing heights, by the [exchange argument](#ROB.LEM002) or the [strict tangent rule](#CH26.THM011).

For real $t\ge1$ put
$$
 Y(t)\log Y(t)=tP,\qquad z(t)=\frac{\log Y(t)}t,\qquad r_j=e^{z(j)} .
$$
Here $z$ uses the common scale $P=p\log p$ in place of the earlier fractional scale $D$. Thus $r_1=p$ and $r_j^j\log r_j=P$.

### EXCHG.LEM002 · Uniform radii and separation {#EXCHG.LEM002}

As long as $j\ge2$ and $r_j$ is sufficiently large, for every fixed $A>0$ the two prime endpoints satisfy
$$
 \log(x_j/r_j),\ \log(s_j/r_j)
     =O_A\left(\frac{\lambda^{-A}}j+r_j^{-1/3}\right).
$$
For records the term $\lambda^{-A}$ can be replaced by $e^{-\sqrt\lambda/6}$. In particular $x_j\sim r_j$ whenever $j=o(\lambda)$, even if $j$ exceeds every fixed power $\lambda^{1-\eta}$ with $0<\eta<1$.

For the remaining results use the explicit range
$$
 2\le j\le J=\left\lfloor\frac{\lambda}{100\log\lambda}\right\rfloor.
$$
Uniformly for $2\le e\le3J$ we have
$$
 x_e^e,\ s_e^e=Y(e)(1+O(\lambda^{-8})),\qquad s_e<x_{e-1}.
$$
Every layer in this range is present. Among columns with at least $j-1$ digits the smallest first omitted power is exactly $s_j^j$.

**Proof.** In both cases the comparisons at every optional digit have threshold $P/f_j(q)=1$ with error $O_A(\lambda^{-A})$. For records this was proved in [EXCHG.COR001](#EXCHG.COR001). For an optimum replace $P$ by the exact threshold denominator $(\log n)\log\log n$ of [CH26.THM011](#CH26.THM011). Its ratio to $P$ is $1+O_A(\lambda^{-A})$ since $\log n=\theta(p)+O(\sqrt p)$ by [the optimal cost](#CH26.THM013), and $\theta(p)=p+O_A(p\lambda^{-A})$ by [the prime estimate](#CH26.LEM009).

Set $\xi=\lambda^{-A}$, or $e^{-\sqrt\lambda/6}$ for records. At the two points $u=r_j\exp(\pm\delta)$,
$$
 \log(f_j(u)/P)=\pm j\delta+\log(\log u/\log r_j)+O(1/r_j)
$$
when $0<\delta<1/2$. Choose $\delta=C(\xi/j+r_j^{-1/3})$ with $C$ sufficiently large. The middle term has the same sign as the first, so all primes below the lower point have the digit and none above the upper point has it. Monotonicity of $f_j$ justifies this transfer. The two comparison points are below $p$ for large $p$ since $r_j\le r_2\sim\sqrt{2p}$. The [short-interval prime estimate](#EXCHG.THM001) places a prime within $O(r_j^{2/3})$ below the lower point and another within that distance above the upper point. This proves both estimates without requiring $j\delta$ to be small.

For the explicit range put $w(t)=\log Y(t)$. Its equation $w+\log w=\lambda+\log\lambda+\log t$ yields
$$
 \lambda\le w(t)\le\lambda+\log t,\qquad
 w'(t)=\frac{w(t)}{t(1+w(t))},\qquad
 -z'(t)=\frac{w(t)^2}{t^2(1+w(t))}.
$$
In particular $\log r_e\ge(100/3)\log\lambda$ through $3J$. Multiplying the log errors by $e$ and taking $A=10$ proves the power estimates. Consecutive log radii are separated by at least a constant times $\lambda/e^2$, larger than the errors, giving $s_e<x_{e-1}$. Thus $s_j$ has exactly $j-1$ copies.

If $j<e<3j$, a prime $q$ of height $e-1$ satisfies $q^e>x_e^e$. Integrating $w'$ shows $Y(e)/Y(j)\ge1+c(e-j)/j$ for some absolute $c>0$, so $x_e^e>s_j^j$. For any $e\ge3j$ the omitted digit test and $g(q,e)>1/(2q^e)$ give
$$
 q^e\log(q^e)>\frac{eP}{2(1+o(1))}.
$$
Here $g(q,e)>1/(1+q+\cdots+q^e)>1/(2q^e)$ by integrating $1/t$ over a unit interval. Consequently $q^e\ge1.4s_j^j$ for large $p$, since $Y(j)\log Y(j)=jP$. These estimates prove the minimum and, in fact, give a factor at least $1+c'/j$ above it for every deeper layer, with an absolute $c'>0$. ∎

### EXCHG.LEM003 · One layer of an inverse power sum {#EXCHG.LEM003}

For $2\le e\le3J$ put
$$
 B_{e,k}=\sum_{x_e<q\le x_{e-1}}q^{-ek}.
$$
The primes in this interval have first omitted digit at height $e$. For positive integers $k$ with $ek=o(x_e^{1/3})$,
$$
 B_{e,k}\sim\frac{x_e^{1-ek}}{(ek-1)\log x_e}.
$$
In particular this holds uniformly through $k\le\lambda^3$ and all the indicated heights. For $ek/s_e\to\infty$ one has $B_{e,k}\sim s_e^{-ek}$.

**Proof.** Write $x=x_e$, $a=ek$ and $\delta=(x^{-1/3}/a)^{1/2}$. Then $\delta\ge x^{-1/3}$ eventually and $a\delta=o(1)$. Partition $(x,\infty)$ into successive blocks $(u,u(1+\delta)]$. On every such block the prime log mass is $(1+o(1))\delta u$ by the [short-interval input](#EXCHG.THM001), uniformly because $u\ge x$. The function $t^{-a}/\log t$ varies there by a relative $o(1)$. Thus the entire tail is asymptotic to
$$
 \int_x^\infty\frac{dt}{t^a\log t}
  =\frac{x^{1-a}}{(a-1)\log x}
      \left(1+O\left(\frac1{(a-1)\log x}\right)\right)
$$
by integration by parts. The same estimate applies above $x_{e-1}$. The ratio of this latter tail to the first is $O(\exp(-c\lambda/e))=o(1)$ by [the separation of radii](#EXCHG.LEM002), since $(a-1)\log(x_{e-1}/x_e)\gg\lambda/e$. The claimed uniform polynomial range follows from $x_e^{1/3}\gg\lambda^{100/9}$. For the last assertion sum over all integers beyond the first prime, bounding their contribution by $s_e^{1-a}/(a-1)$. ∎

## Which layer pays the loss?

### EXCHG.THM003 · A geometric distribution across heights {#EXCHG.THM003}

For $q\le p$ put $u_q=q^{-a_q-1}$. For $2\le j\le J$ and **every integer** $k\ge1$ set
$$
 A_{j,k}=\sum_{\substack{q\le p\\ a_q\ge j-1}}u_q^k,\qquad
 \rho=\rho_{j,k}=\frac{\lambda}{j^2}+\frac{k}{j}.
$$
Then uniformly over these choices and both types of profiles,
$$
 \boxed{ A_{j,k}=(1+o(1))\frac{B_{j,k}}{1-e^{-\rho}}. }
$$
More precisely choose one of the eligible columns with probabilities proportional to $u_q^k$. The distribution of $a_q+1-j$ differs by $o(1)$ in total variation from
$$
 \Pr(R=r)=(1-e^{-\rho})e^{-\rho r},\qquad r=0,1,\ldots .
$$
The input for the scale of $B_{j,k}$ is the actual prime sum. The two estimates of [EXCHG.LEM003](#EXCHG.LEM003) evaluate it for two different ranges of moment orders. A uniform smooth approximation for every $k$ would require control of individual prime gaps.

**Proof.** It suffices to show
$$
 \sum_{r\ge0}\left|\frac{B_{j+r,k}}{B_{j,k}}-e^{-\rho r}\right|
   =o\left((1-e^{-\rho})^{-1}\right),
$$
where $B_{e,k}$ beyond $3J$ is still the sum over columns of height $e-1$, zero for absent layers. Indeed summing gives the first assertion, and normalizing both lists yields the second.

If $k>\lambda^3$, [the separation of omitted powers](#EXCHG.LEM002) bounds the total ratio from deeper layers by $p(1+c'/j)^{-k}=o(1)$, using just $s_j^{-jk}$ in the denominator. The geometric comparison also has negligible mass beyond zero.

Suppose $k\le\lambda^3$. For heights $e\ge3j$ there are at most $x_{3j-1}$ eligible primes, each contributing at most $(1.4s_j^j)^{-k}$. Dividing by the [one-layer estimate](#EXCHG.LEM003) gives a total ratio
$$
 \ll k\lambda\,1.4^{-k}\frac{x_{3j-1}}{x_j}
 \ll k\lambda\,1.4^{-k}\exp(-\lambda/(2j))=o(1).
$$
For the second inequality use $\log x_i=(\lambda+O(\log i))/i+O(\lambda^{-8})$ and $1-j/(3j-1)\ge3/5$.

It remains to compare $j\le e<3j$. By the one-layer estimate and the power accuracy of [EXCHG.LEM002](#EXCHG.LEM002),
$$
 \frac{B_{e,k}}{B_{j,k}}
 =(1+o(1))
 \frac{(jk-1)\log r_j}{(ek-1)\log r_e}
 \exp\big(z(e)-z(j)-k(w(e)-w(j))\big),
$$
where $w(t)=\log Y(t)$. The exponent error from replacing prime endpoints by smooth radii is $O(k\lambda^{-8})=o(1)$. The prefactor is bounded because $(ik-1)\log r_i=(k-1/i)w(i)$ for $i=e,j$. The derivative formulas give
$$
 -z'(t)+kw'(t)\asymp\rho\qquad(j\le t\le3j).
$$
This bounds the ratio by $C e^{-c\rho(e-j)}$. If $\rho\to\infty$, the entire tail beyond zero is negligible. Otherwise take a sequence with $\rho$ bounded. Then $j\to\infty$ and $\rho j=\lambda/j+k\to\infty$. For any fixed $H>0$ and $0\le e-j\le H/\rho$, one has $e/j=1+o(1)$ uniformly, the prefactor tends to one and $-z'(t)+kw'(t)=(1+o(1))\rho$ throughout $[j,e]$. Thus the ratios are $(1+o(1))e^{-\rho(e-j)}$ on this range. The remaining terms from $e<3j$ have total at most $O(e^{-cH}/(1-e^{-\rho}))$, as do the remaining geometric terms after decreasing $c$ if necessary. Let $H$ tend to infinity. Every sequence of parameters has a subsequence in one of these two regimes, giving uniformity. ∎

At $j=2$ this recovers the concentration on omitted squares in [the geometric remainder](#RECORD.THM006). Applied with $k=o(p^{1/6})$, it gives the explicit formula
$$
 A_{2,k}\sim\frac{x_2^{1-2k}}{(2k-1)\log x_2}.
$$
It is important here to keep the true last prime $x_2$ in the power. A small relative error in its location can be amplified by a large moment order.

**Interpreting the transition.** If $j/\sqrt\lambda\to t\in(0,\infty)$ and $k/j\to b\ge0$, the first layer takes fraction $1-e^{-1/t^2-b}+o(1)$. If $j/\sqrt\lambda\to\infty$ and $k=o(j)$, then $\rho\to0$. In this case $\rho(a_q+1-j)$ converges in law to an exponential variable of mean one, by taking tails of the geometric comparison. A fixed number of layers sees vanishing mass.

### EXCHG.COR002 · The two costs separate above the second layer {#EXCHG.COR002}

Pay only for copies at heights $j$ and above. Their total log size and size charge are
$$
 L_j=\sum_{i\ge j}\theta(x_i),\qquad
 C_j=\log\log(\log n)-\log\log(\log n-L_j).
$$
Measure the geometric loss still present in the columns reaching height $j-1$ by
$$
 T_j=-\sum_{\substack{q\le p\\ a_q\ge j-1}}\log(1-u_q).
$$
For $2\le j\le J$, uniformly on records and support optima,
$$
 \boxed{ L_j\sim \frac{x_j}{1-\exp(-\lambda/j^2)},\qquad
          C_j\sim\frac{L_j}{P},\qquad
          (j-1)T_j\sim C_j .}
$$
In particular the [equal leading charges](#ROB.THM002) at $j=2$ become a ratio of two at $j=3$, and a ratio asymptotic to $j$ as $j$ grows. $C_j$ is the price of copies present, and $T_j$ measures absent powers in the indicated columns.

**Proof.** Each column has total log size $O(\lambda)$ by [the exchange bound](#ROB.LEM003) at records. At an optimum the same follows from $q^{a_q}\log q\le (\log n)\log\log n$ for an optional last digit by [the tangent rule](#CH26.THM011), and from $q\le p$ for a compulsory one. Thus terms of $L_j$ at $i\ge3j$ cost $O(\lambda x_{3j-1})=o(x_j)$. For $j\le i<3j$, the prime number theorem gives
$$
 \theta(x_i)/x_j=(1+o(1))\exp(z(i)-z(j))
$$
uniformly, since all these endpoints tend to infinity. The proof of [the geometric comparison](#EXCHG.THM003) now applies with decay $\lambda/j^2$ alone. The bound is $O(\exp(-c(i-j)\lambda/j^2))$ and the exponent equals $-(1+o(1))(i-j)\lambda/j^2$ on any bounded number of decay lengths when $\lambda/j^2$ is bounded. This proves the first assertion.

We have $L_j\le L_2=O(\sqrt p)$ and $\log n\sim p$. The derivative of $\log\log t$ on the relevant segment is uniformly $(1+o(1))/P$. For the last assertion the maximum $u_q$ is $o(1)$ by [the first omitted power](#EXCHG.LEM002), so $T_j\sim A_{j,1}$. In the leading layer use $x_j^j\log x_j\sim P$ to obtain
$$
 B_{j,1}\sim\frac{x_j}{(j-1)P}.
$$
The factor $1-\exp(-\lambda/j^2-1/j)$ is asymptotic to $1-\exp(-\lambda/j^2)$ uniformly, since the relative difference is at most $(1/j)/(\exp(\lambda/j^2)-1)\le j/\lambda=o(1)$. This proves the claimed ratio. ∎

### EXCHG.COR003 · A repeated divisibility experiment {#EXCHG.COR003}

Keep $q\le p$ with $a_q\ge j-1$. Draw $k$ independent uniform integers modulo the product of their first omitted powers. A column is marked if its omitted power divides **every** draw. For all $2\le j\le J$, $k\ge1$ and both profiles, the probability of at least one mark is
$$
 \begin{aligned}
 P_{j,k}
 &=1-\prod_{a_q\ge j-1}(1-u_q^k)
 \sim A_{j,k},\\
 -\log_2 P_{j,k}
 &=-\log_2 B_{j,k}+\log_2(1-e^{-\rho})+o(1).
 \end{aligned}
$$
Conditioned on a mark occurring, there is exactly one with probability $1-o(1)$. Given exactly one mark its excess height over $j$ has the geometric approximation of [EXCHG.THM003](#EXCHG.THM003) in total variation. The error in the corresponding logarithmic truncation also has a uniform expression,
$$
 T_j-\sum_{i=1}^{k-1}A_{j,i}/i\sim A_{j,k}/k .
$$

**Proof.** The [CRT product law](#TENSOR.THM001) on the prime powers makes the marks independent with probabilities $u_q^k$. Their expected number is $A_{j,k}\le A_{2,1}=o(1)$. The expected number of marked pairs is at most $A_{j,k}^2/2$, bounding both the multiple-mark probability and the difference between the expectation and the probability of any mark. The probability of a unique mark at $q$ is $u_q^k\prod_{\ell\ne q}(1-u_\ell^k)$ on the eligible list, uniformly $u_q^k(1+O(A_{j,k}))$. Normalize and use the geometric comparison. Lastly the remaining logarithmic series lies between $A_{j,k}/k$ and $A_{j,k}/(k(1-\max u_q))$ by summing a geometric majorant at each column. ∎

**Finite reading.** At $10080$, take $j=3$ and $k=2$. Only the binary and ternary columns are eligible. The mean number of marks is $1/4096+1/729$. The probability of at least one is
$$
 \frac1{4096}+\frac1{729}-\frac1{4096\cdot729}
 =\frac{4824}{2985984}.
$$
The probability of two marks is $1/2985984$. In this case the ternary mark is at height three and the binary mark is three layers deeper. These are exact finite prices. The stated uniform asymptotics concern $p\to\infty$.

## Hide the name of the prime {#hidden-exponent}

The exponents $5,2,1,1$ at $10080$ can be rearranged without changing their histogram. Exchange the heights at two and three to get $34020$. An observer who draws a uniform prime and hears only its height cannot distinguish the two integers. A single divisibility question has a different law.

### EXCHG.THM004 · Hearing the changed columns {#EXCHG.THM004}

For $n$ supported on **all** primes through $p\ge3$, put $m=\pi(p)$, $d_q=q^{a_q+1}$ and $M=\prod_{q\le p}d_q=n\cdot p\#$. Draw a uniform prime $Q$ through $p$ **once**. At each question draw a fresh Haar residue modulo $M$ and report divisibility by $d_Q$. The answers are exchangeable with directing law giving each $1/d_q$ weight $1/m$. In the notation of [the repeated experiment](#EXCHG.COR003),
$$
 m\,P(1^k)=A_{2,k},\qquad T=m\sum_{k\ge1}P(1^k)/k .
$$
The reduced denominator of $mP(1)$ is exactly $M$. With $p$ known, the exact one-bit probability determines $n$.

When the next prime is adjoined and $d$ old exponents change, the total variation between the two laws of $k$ replies tends to $(d+1)/(m+1)$ as $k\to\infty$. At fixed support, changing $d$ columns gives limit $d/m$.

**Proof.** Given the prime, the hits are independent and have the same probability $1/d_Q$. Average and sum the logarithmic series for [the geometric cost](#ROB.THM002). In $M A_{2,1}=\sum M/d_q$ exactly one summand is nonzero modulo any prime through $p$. This proves the denominator assertion. Observing one bit does not give its exact probability.

Distinct prime powers give distinct rates. With the new prime present, the two directing laws share $m-d$ atoms with common weight $1/(m+1)$ each. Producing the word cannot increase their distance. In the reverse direction choose the nearest rate in the union of both lists to the empirical hit frequency. At these fixed supports the least separation is positive. Conditional variance at most $1/(4k)$ gives vanishing classification error. This recovers the directing distance, including the fixed-support case. ∎

### EXCHG.PROP001 · One interval detects the inversion {#EXCHG.PROP001}

Suppose primes $q<t$ carry heights $a<b$. Sorting those two columns decreases **every** $P(1^k)$, $k\ge1$. At each word length, the hit counts more probable after sorting form one nonempty interval of integers.

**Proof.** The drop in $A_{2,k}$ is $f(q)-f(t)$ for $f(x)=x^{-k(a+1)}-x^{-k(b+1)}$. Its derivative is negative on $x\ge2$ because $x^{k(b-a)}>(b+1)/(a+1)$. Both $T$ and the log size decrease. The prime product stays fixed.

Order the four affected hit rates as $u_1<\cdots<u_4$ and put $w_i=u_i/(1-u_i)$. The old pair gives the extremes. Thus the old probability minus the sorted probability, multiplied by $m$, for a particular word with $l$ hits is
$$
 D(l)=\sum_{i=1}^4\epsilon_i(1-u_i)^k w_i^l,\qquad
 (\epsilon_1,\epsilon_2,\epsilon_3,\epsilon_4)=(1,-1,-1,1).
$$
Differentiate $D(l)/w_2^l$ at real $l$. After division by $(w_4/w_2)^l$ the derivative becomes $C-A(w_1/w_4)^l-B(w_3/w_4)^l$ for positive $A,B,C$. This increases strictly from a negative to a positive value. The negative set of $D$ is therefore an interval. It contains an integer from zero through $k$ since $D(k)>0$ and the sum weighted by $\binom kl$ vanishes. Adding $-\binom kl D(l)/m$ over this interval gives the total variation. ∎

For $34020$ versus $10080$, the one-bit distance is $3439/186624$. At 32 questions the counts favouring $10080$ are exactly one and two. The distance is about $0.1804333$ and tends to $1/2$ as the length increases. The order of the questions stays exchangeable throughout. Sorting the heights changes the mixing law.

## Discrepancy blowout charts for omitted powers

Write $b_{j,k}=B_{j,k}/A_{j,k}$ for the proportion of moment mass on the first eligible layer. For the hidden-prime rows one name is drawn for the whole word. In the repeated divisibility experiment every column is inspected on the same draws.

| Test | Window | Reference | Scale | Budget | Discrepancy or price |
|---|---|---|---|---|---|
| [Growing heights](#chart-exchg-radii) | $j\ge2$ | Smooth $r_j$ | $r_j\to\infty$ | Endpoints $x_j,s_j$ | Log error $O_A(\lambda^{-A}/j+r_j^{-1/3})$ |
| [First omission](#chart-exchg-first) | $2\le j\le J$ | Columns of height at least $j-1$ | $Y(j)$ | Least absent power | $s_j^j=Y(j)(1+O(\lambda^{-8}))$ |
| [One layer](#chart-exchg-layer) | $x_j<q\le x_{j-1}$ | $q^{-jk}$ per prime | $jk=o(x_j^{1/3})$ | Order $k$ | $B_{j,k}\sim x_j^{1-jk}/((jk-1)\log x_j)$ |
| [Single prime](#chart-exchg-single) | Same | First prime $s_j$ | $jk/s_j\to\infty$ | Order $k$ | $B_{j,k}\sim s_j^{-jk}$ |
| [All moments](#chart-exchg-moments) | All eligible columns | $u_q^k$ | $\rho=\lambda/j^2+k/j$ | Every $k\ge1$ | $b_{j,k}\sim1-e^{-\rho}$ |
| [Omitted squares](#chart-exchg-squares) | $j=2$ | $u_q^k$ | $k=o(p^{1/6})$ | Use actual $x_2$ | $A_{2,k}\sim x_2^{1-2k}/((2k-1)\log x_2)$ |
| [Transition](#chart-exchg-transition) | $j\sim t\sqrt\lambda$ | Moment mass | $k/j\to b$ | First layer | $b_{j,k}\to1-e^{-1/t^2-b}$ |
| [Many layers](#chart-exchg-many) | $j/\sqrt\lambda\to\infty$ | Moment mass | $k=o(j)$ | Height times $\rho$ above $j$ | Mean-one exponential limit |
| [Log size](#chart-exchg-logs) | Every height from $j$ | $\theta(x_i)$ | $\lambda/j^2$ | Sum all costs | $L_j\sim x_j/(1-e^{-\lambda/j^2})$ |
| [Two charges](#chart-exchg-costs) | $2\le j\le J$ | Geometric loss $T_j$ | $P=p\log p$ | Size charge $C_j$ | $C_j\sim(j-1)T_j$ |
| [Repeated divisibility](#chart-exchg-mark) | $k$ draws | Independent columns | Bits | Any mark | Probability $\sim B_{j,k}/(1-e^{-\rho})$ |
| [Unique witness](#chart-exchg-witness) | Given a mark | Weight $u_q^k$ | Excess height $r$ | Exactly one mark | Conditional mass $\sim1$, height law geometric in TV |
| [Logarithmic remainder](#chart-exchg-tail) | After $k-1$ terms | $T_j$ | Positive series | All eligible columns | Remainder $\sim A_{j,k}/k$ |
| [Hiding one prime](#chart-exchg-hidden) | Full support through $p$ | Uniform name held fixed | $T$ | One exact hit probability | Denominator of $mP(1)$ is $n\cdot p\#$ |
| [Add one prime](#chart-exchg-new) | $m$ primes then $m+1$ | Hidden column | Hit frequency | $d$ old exponents change | Limiting TV $(d+1)/(m+1)$ |
| [Which words detect a sorted pair?](#chart-exchg-sort) | Swap two inverted heights | Same height histogram | $A_{2,k}$ | $k$ fresh residues | One nonempty interval of favourable hit counts |
