# Let the demon choose the sampling weights

Give Maxwell’s demon an extra freedom. Let it put any probability it likes on every integer in the Legendre window $p<n\le p^2$. It can even put all its weight on one integer. We keep the same $k=\pi(p)$ prime clocks on every row. At each prime $q\le p$, record a yes for an angle in the first half of a turn, meaning $2[n]_q<q$. Shuffle all $k$ names uniformly and show only the answers.

**What survives the shuffle?** The order disappears. The count $H$ of yeses remains. Rows with neighbouring counts can cancel one another in a test of independence. We will build a single test that keeps all their contributions positive, whatever weights the demon chooses.

Recall the [cost of finite exchangeability](#FTR.LEM001). Write $P$ for the answer law. Among all signed mixtures of independent repetitions with a common yes probability $t$, let $\tau_k(P)$ be the least total absolute mass needed to represent $P$. An ordinary probability mixture has cost one. Equivalently, a ticket pays $a_h$ on seeing $h$ yeses. Its expected payment at bias $t$ is

$$
 f(t)=\sum_{h=0}^k a_h \binom kh t^h(1-t)^{k-h}.
$$

If $|f(t)|\le 1$ for every $0\le t\le1$, its price under the actual law satisfies $|\mathbb E a_H|\le\tau_k(P)$. The largest such price in absolute value equals that cost. A [fixed count](#FTR.THM001) costs $C_{k,h}=\binom{2k}{2h}/\binom{k}{h}$.

## WIDE.EX001 · Three rows that cancel exactly

Take the primes through 19. Put respective weights $9/32,14/32,9/32$ on 30, 31 and 32. Their counts are five, four and three. We can see every yes before shuffling.

![Three consecutive integers give five, four and three first-half votes. The first ticket cancels. The second keeps all three contributions positive.](../Figures/wide.svg)

Put $U_j(t)=T_j(2t-1)$, where $T_j(\cos\theta)=\cos(j\theta)$. The ticket $U_8$ attains the largest absolute price on each row separately. On the mixture its price is **zero**. Compare two tickets written at the same degree eight.

| Count $h$ | $U_8$ | $U_6$ | $f=-U_8-30U_6$ |
| ---: | ---: | ---: | ---: |
| 3 | $-143$ | $0$ | $143$ |
| 4 | $1287/7$ | $-429/35$ | $1287/7$ |
| 5 | $-143$ | $0$ | $143$ |

For the middle column, multiply the degree-six expansion by $(t+(1-t))^2$. Thus the payment at $h$ is

$$
 \frac{1}{\binom8h}\sum_{i=0}^2\binom2i(-1)^{6-h+i}\binom{12}{2h-2i}.
$$

Both $U_j$ have modulus at most one, so $\|f\|_\infty\le31$, with equality at $t=1$. The price of $f/31$ is $1287/248>5$. Even if the demon redistributes the weights arbitrarily on these three rows, the price stays at least $143/31>1$. The [finite calculation](#wide-certificate) includes the residues and exact coefficients.

## WIDE.LEM001 · A common ticket for any list of counts

Here is how to find the test. The payment of $U_k$ has sign $(-1)^{k-h}$. We want to multiply that payment by its own sign on every occupied count. Give each count the address $x_h=2h-k$. Let $S\subseteq\{0,\ldots,k\}$ contain every possible count. We may include additional counts. Put $d=\#S-1$ and interpolate the real polynomial of degree at most $d$ satisfying

$$
 Q(x_h)=(-1)^{k-h}\qquad(h\in S).
$$

For $k\ge1$ put $M=\max_{|z|=k}|Q(z)|$ and $A_d=1+e\,d(d+1)/2$. There is a ticket with payments exactly $C_{k,h}$ on $S$ and expected payment polynomial of supremum norm at most $A_d M$. Consequently

$$
 \boxed{\quad \frac{\mathbb E C_{k,H}}{A_d M}
       \le \tau_k(P)\le\mathbb E C_{k,H},\qquad
       M\le\frac{(2k)^d}{d!}.\quad}
$$

**Proof.** Introduce an auxiliary variable $u$ and differentiate with respect to it using $D$. Set

$$
 F_t(u)=\left(\sqrt t\,e^{u/2}+i\sqrt{1-t}\,e^{-u/2}\right)^{2k},
 \qquad f(t)=\operatorname{Re}\big[(Q(D)F_t)(0)\big].
$$

Expand before evaluating. Odd powers of $i$ contribute no real part. Choosing $2h$ first factors gives an exponential $e^{x_hu}$, so applying $Q(D)$ multiplies that term by $Q(x_h)$. Thus $f$ is a real polynomial of degree at most $k$ with payment $(-1)^{k-h} C_{k,h}Q(x_h)$. On $S$ this is exactly $C_{k,h}$.

To bound $f$, write $u=v+iw$ and $s=2t-1$. The squared modulus inside the power is

$$
 \cosh v+s\sinh v+\sqrt{1-s^2}\sin w
 \le \cosh v+\sqrt{\sinh^2 v+\sin^2 w}
 \le e^{|u|}.
$$

The first inequality is Cauchy–Schwarz. For the second use $\sin^2w\le w^2$ and the series of $\sinh^2 x$, with nonnegative even coefficients and quadratic coefficient one. This gives $\sinh^2 v+w^2\le\sinh^2|u|$. Hence $|F_t(u)|\le e^{k|u|}$.

For $j\ge1$ the circle of radius $j/k$ gives
$$
 |F_t^{(j)}(0)|\le j!(ek/j)^j\le ej\,k^j .
$$
Indeed, averaging a power series on the circle against $e^{-ij\theta}$ extracts its $j$th coefficient times the radius to the $j$th power. The series here converges absolutely and uniformly there. The second bound uses $\log(j!)\le\int_1^j\log x\,dx+\log j$. At $j=0$ we have $|F_t(0)|=1$. Extracting coefficients of $Q$ on its own circle of radius $k$ gives $|[z^j]Q|\le M/k^j$. Multiplication and summation give $\|f\|_\infty\le A_d M$.

Divide the ticket by this bound to get the first inequality. The upper bound follows from the triangle inequality applied to the fixed-count functionals. Finally the Lagrange numerator at each node has $d$ factors of modulus at most $2k$. Number the nodes in increasing order from zero. The denominator at index $j$ has absolute value at least $2^d j!(d-j)!$ because the nodes are at least two apart. The sum of the reciprocal bounds is $1/d!$. This proves the estimate for $M$. $\square$

**Recovering the ticket at nineteen.** The three nodes are $-2,0,2$ and $Q(x)=1-x^2/2$. Set $\sqrt t=\cos\theta$ with $0\le\theta\le\pi/2$. At zero the expression inside the power defining $F_t$ is $e^{i\theta}$, its derivative is $e^{-i\theta}/2$ and its second derivative is $e^{i\theta}/4$. For $k=8$ this gives $\operatorname{Re} F_t''(0)=60U_6+4U_8$. Thus $Q(D)$ produces exactly the ticket in the table.

## WIDE.THM001 · Sparse counts can include distant outliers

Suppose only $o(k)$ distinct counts occur and some count $h=k/2+o(k)$ has probability at least $\exp(-o(k))$. Then

$$
 \log\tau_k(P)=k\log 2-o(k).
$$

**Proof.** Use just the occupied counts for $S$. With $d=o(k)$ the loss in the [common ticket](#WIDE.LEM001) has logarithm at most $\log A_d+d\log(2ek/d)=o(k)$ by the integral lower bound on $\log(d!)$. For $d=0$ the loss is zero. At the specified count, Stirling’s formula gives $\log C_{k,h}=k\log 2-o(k)$. Its contribution suffices because every other occupied payment is positive. The upper bound follows from the central maximum $\max_h C_{k,h}=O(2^k)$. $\square$

A uniformly central band carrying probability $\exp(-o(k))$ or more supplies such a count by taking its largest atom among at most $k+1$. The remaining probability may sit far from the centre. This is the reason to count distinct values of $H$ separately from the width of the interval they span.

## WIDE.LEM002 · The possible fractions on a fixed list

Return to the first-half votes through $p$ on $p<n\le p^2$. The limiting extremes are

$$
 \lim_{p\to\infty}\min_{n}\frac{H(n)}k=\frac52-3\log 2,\qquad
 \lim_{p\to\infty}\max_{n}\frac{H(n)}k=2-2\log 2 .
$$

In particular every row eventually lies in the band $0.420\le H/k\le 0.615$.

**Proof.** From any sequence of rows we can extract a subsequence on which $n/p\to\infty$ or $n/p\to c$ for some finite $c\ge1$. In the first case [the fixed-list estimate](#CH20.COR004) gives the limit $1/2$. In the second the [limiting angular law](#CH20.LEM004) gives the fractional part of $c/V$ with $V$ uniform on $(0,1]$. The endpoints of the half-turn carry zero limiting mass. Substituting $z=c/V$ gives the limiting fraction

$$
 A(c)=c\int_c^\infty \mathbf1_{\{\{z\}<1/2\}}\frac{dz}{z^2}.
$$

Here $\{z\}$ denotes fractional part. Both cited estimates use odd primes. Adding two changes a fraction by at most $1/k$.

On the first half of each unit interval $A'(c)=(A(c)-1)/c$ and on its second half $A'(c)=A(c)/c$. The integral is continuous at the endpoints. Hence the maxima occur at integers and the minima at half-integers. For $j\ge1$, $A(j)$ is a weighted tail average over $i\ge j$ of the fractions of the $z^{-2}$ mass of $[i,i+1]$ in its first half. Those fractions are $(i+1)/(2i+1)$, decreasing in $i$, so $A(j)$ decreases. For $A(j+1/2)$ use $[i+1/2,i+3/2]$. The accepted part is its second half and the fractions are $(i+1/2)/(2i+2)$, increasing in $i$. Thus the global extremes are

$$
 \begin{aligned}
 A(1)&=\sum_{i=1}^{\infty}\left(\frac1i-\frac1{i+1/2}\right)
       =2-2\log2<0.615,\\
 A(3/2)&=\frac32\left(A(1)-\frac13\right)
          =\frac52-3\log2>0.420.
 \end{aligned}
$$

The first sum follows by separating the even and odd harmonic sums. Both values are attained as limits, on $n=p+1$ and $n=\lfloor 3p/2\rfloor$ respectively. The subsequence argument applied to extremizing rows proves the two limits. $\square$

## WIDE.THM002 · No choice of weights makes the cost small

Uniformly over **every** probability distribution on $p<n\le p^2$, at all sufficiently large prime cutoffs $p$ the shuffled half-turn law satisfies

$$
 \boxed{\qquad \log\tau_k(P)\ \ge\ \frac{7}{50}k,\qquad k=\pi(p).\qquad}
$$

The weights may depend on $p$ and may be irrational. The bound is in natural logarithms. We use a polynomial that depends on the prime cutoff alone.

**Proof.** In the [common ticket](#WIDE.LEM001) include every integer from $a=\lceil 0.420k\rceil$ through $b=\lfloor 0.615k\rfloor$, using the [range lemma](#WIDE.LEM002). Now $d=b-a=0.195k+O(1)$. For every such count Stirling’s formula gives

$$
 \log C_{k,h}=k[-v\log v-(1-v)\log(1-v)]+O(1),\qquad v=h/k,
$$

uniformly because $v$ stays away from zero and one. Put $u=2v-1$, so $|u|\le0.23$. Expanding both logarithms gives a lower bound for the entropy,

$$
 \log2-\sum_{r\ge1}\frac{u^{2r}}{2r(2r-1)}
 \ \ge\ \log2-\frac{0.23^2}{2(1-0.23^2)}>0.665.
$$

The crude $(2k)^d$ numerator in the interpolation estimate now costs too much. We use the positions of all the nodes on **one and the same circle**. Put $Y_h=x_h/k$. For each omitted node $\ell$ and $|z|=k$,

$$
 \log\left|\prod_{h\in S\setminus\{\ell\}}(z-x_h)\right|
 \le d\log k+\left|\sum_{h\ne\ell}Y_h\right|
       +\tfrac12\sum_{h\ne\ell}Y_h^2 .
$$

Indeed $|z/k-Y|^2=1-2Y\operatorname{Re}(z/k)+Y^2$. Apply $\log(1+y)\le y$ and sum **before** taking the absolute value of the linear term.

The $Y_h$ are spaced by $2/k$ on $[-0.16,0.23]$. The mean and mean square of the continuous uniform law there are $0.035$ and $0.035^2+0.195^2/3$. In the sums the endpoint roundings and one omitted node cost $O(1)$ uniformly. For either polynomial the integration error on a cell of width $2/k$ is $O(k^{-2})$ by its bounded derivative. Summing and multiplying by $k/2$ justifies this error estimate. Thus the terms after $d\log k$ total at most

$$
 0.195k\left(0.035+\tfrac12(0.035^2+0.195^2/3)\right)+O(1)
 \le 0.0082k+O(1).
$$

The reciprocal Lagrange denominators again sum to $1/d!$. Since $\log A_d=O(\log k)$, the loss in log price is at most

$$
 \log(A_d M)\le
 \big[0.195(1+\log(1/0.195))+0.0082\big]k+O(\log k).
$$

For the numerical bounds, $0.6931<\log2<0.6932$ follows by summing $2\sum_{j\ge0}3^{-(2j+1)}/(2j+1)$ through $j=3$ and bounding the remaining geometric tail. The exponential series through degree six at $1.64$ already exceeds $1/0.195$. Subtracting the loss gives at least $(0.665-0.195\cdot 2.64-0.0082)k-O(\log k)=0.142k-O(\log k)$. This proves the claimed $0.14k$ bound. $\square$

**Why the sampling weights matter.** If the demon puts all its mass at $n=p+1$, the exact exponent tends to the binary entropy at $2-2\log 2$ by the fixed-count formula. That is strictly below $\log 2$ since this fraction differs from $1/2$. By contrast, the [complete uniform sample](#PREC.COR001) attains the full $\log 2$ rate. The difference comes from how often each count occurs.

The shuffled law retains the count of half-turn votes. To pass to a statement about missing twins one also needs the [joint observation of a named strike and the surviving population](#FTR.PROP002). The count alone has forgotten which prime cast each vote.
