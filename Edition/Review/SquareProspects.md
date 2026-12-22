# Can the frozen wheel reach seven square roots?

**Unregistered proposal for independent verification.** Keep [the registered result](../Chapters/Sieve.md#SIEVE.THM004) at six pending review. The calculation below suggests that every half-open interval of sufficiently large real length $x$ retains at least $3x/(20\log^2 x)$ sites after at most one class at each prime through $7\sqrt x$ is deleted. This would give a bound $\lceil p^2/49\rceil$ for gaps between successive units of the primorial through a sufficiently large $p$. No statement about twins or about lengths of order $p$ follows. The proposed changes concern only the singleton upper estimate before the shifted induction.

## What exchangeability measures on this wheel

Use [the notation of the signed argument](SquareAudit.md#check-the-wheel-before-bounding-the-square). For an intersection of parameter length $t=m+\alpha$, $0\le\alpha<1$, the observation is a pair $Y=(j,r)$ giving the start modulo $W$ and the number $r\in\{m,m+1\}$ of sites. The count $N(Y)$ is the number of units. For a reference observation $Y'$ take an independent uniform start on the wheel and choose the longer length with probability $\alpha$ independently. Its law $\pi_t$ has mean count $Vt$ by complete turns. A law $\nu$ of $Y$ may have arbitrary dependence between its two entries.

Consider swapping $Y,Y'$ with the intersection fixed. Put $\Delta=\operatorname{TV}(\nu\otimes\pi_t,\pi_t\otimes\nu)$. Then
$$
 \mathbb E_\nu N-Vt
  =\tfrac12\int (N(u)-N(v))\,d(\nu\otimes\pi_t-\pi_t\otimes\nu)(u,v),
 \qquad
 |\mathbb E_\nu N-Vt|\le D_m\Delta.
$$
The difference changes sign under the swap and is bounded in absolute value by $D_m$. This identifies a precise use of the same widths even when a law on placements is available.

For example, if on a fixed finite union of length intervals $I$ all these defects are at most $\delta<1/2$, the mean square estimate may charge $\delta D_m$ there. On the other lengths keep $D_m/2$ and the signed centre. The centre to cancel is then $c(t)\mathbf 1_{t\notin I}$, still bounded with bounded variation on compact intervals. Linearity of expectation suffices. No independence between different intersections is needed. The selection of $I$ must preserve this cancellation. Choosing freely according to each observed sign would require a separate argument.

On a deterministic placement $\nu$ is a point mass and $\Delta=1-\pi_t(\{Y\})\ge1-1/W$. The unconditional calculation below therefore uses the midpoint everywhere. Its gain is forced by the wheel geometry and the distribution of divisor intersections, with no small-defect assumption.

## A different taper and the three ways a prime can appear

Take
$$
 W=9699690=\prod_{p\le19}p,\quad V=\varphi(W)/W,\quad
 k=3/2,\quad y=k\sqrt x,\quad h(n)=(1-\sqrt{n/y})_+ .
$$
For $z\ge\sqrt x$ apply [the same square](SquareAudit.md#orthogonal-weights-and-their-mass) to squarefree indices coprime to $W$, supported on primes below $z$. In the estimates of its coefficients one can first allow all primes outside $W$. Every unavailable product below $y$ must itself be a prime since $k<2$. Removing those primes changes $G_i$ by $O(1/\log x)$, and the vector $A_d$ by $O(y/\log x)$ in absolute sum, exactly as in the earlier linear taper. Since the total mass is $O(y)$ and the width and centre are bounded, this changes either quadratic error by $o(y^2)$. The interval count itself is always bounded with the available support.

Keep $c_W,A,Z,g,A_d,G_i$ as in [the audit](SquareAudit.md), recalculated at this wheel. With $h_0(u)=(1-\sqrt u)_+$, partial summation gives
$$
 \begin{aligned}
 G_1&=V(\log y+c_W-2)+o(1),&
 G_2&=V(\log y+c_W-3)+o(1),\\
 \sum_d|A_d|&=(VA+o(1))y/3.
 \end{aligned}
$$
Indeed $-h_0'(u)=1/(2\sqrt u)$ and $-(h_0^2)'(u)=1/\sqrt u-1$ on $(0,1)$, with logarithmic moments $-2,-3$. Both are integrable even against $|\log u|$. The integral of $h_0$ is $1/3$. The [signed cancellation](SquareAudit.md#why-the-signed-term-is-small) uses only boundedness and monotonicity of the inserted taper on each fixed multiple.

Write $B(d)=d g(d)$. Expand both absolute weights **before** charging the widths,
$$
 |A_d A_e|=
 \sum_{\substack{s,t\ge1\\(s,d)=(t,e)=1}}
 B(d) B(e)g(s)g(t)h(ds)h(et).
$$
Here $s,t$ denote complementary divisors. For one summand put $r=(d,e)$, $u=ds/y$, $v=et/y$. The intersection length becomes
$$
 x/[d,e]=\frac{rst}{k^2uv}.
$$
Each summand receives one and only one mark $q=rst$. We may save the narrower width on any disjoint list of marks, since every summand is nonnegative. At $q=1$ the limiting measure in units $V^2y^2$ is $Z h_0(u)h_0(v)\,du\,dv$ by [the coprime calculation](SquareAudit.md#which-pairs-pay-less-than-the-maximum).

For a prime $p>19$ there are three ways to have $q=p$. Each contributes exactly $1/(p^2-1)$ times the limiting measure for $q=1$.

| $(r,s,t)$ | Rule at $p$ | Local mass |
|---|---|---|
| $(p,1,1)$ | Both $d$ and $e$ contain $p$ | $p^{-2}$ |
| $(1,p,1)$ | $d$ omits $p$, $e$ free | $(1-1/p)g(p)/p=p^{-2}$ |
| $(1,1,p)$ | $e$ omits $p$, $d$ free | $(1-1/p)g(p)/p=p^{-2}$ |

To see the scale in the last two rows, the variable $u=pd/y$ or $v=pe/y$ contributes the extra $1/p$ in the mesh density. The mean of $B$ restricted to $p\mid d$ is $V/p$, and the complementary mean is $V(1-1/p)$. All other primes retain the coprime test. Dividing by the unmarked local factor $1-p^{-2}$ gives the stated ratio. The fixed-pattern limit and tail bound from the coprime calculation continue to apply, since only one fixed prime and one fixed rescaling have changed.

## Integrating the widths

Let $P(a)=0$ for $a\ge1$. On $0<a<1$, direct integration gives
$$
 P(a)=\iint_{uv\ge a} h_0(u)h_0(v)\,du\,dv
     =\frac19+3a-\frac{28}9 a^{3/2}
          +\left(a+\frac23a^{3/2}\right)\log a
$$
over the unit square. For example, integrating in $v$ first gives the inner mass $1/3-a/u+(2/3)(a/u)^{3/2}$ when $u\ge a$. This $P$ already includes both tapers. Its limiting value at zero is $1/9$.

The maximum width is at most 34 by the prefix deviations below. For $m\ge1$ put $P_{m,q}=P(4q/(9m))$ and set $P_{0,q}=0$. Define
$$
 J_q=\sum_{m=0}^{4095}(34-D_m)(P_{m+1,q}-P_{m,q}),\qquad
 J=J_1+3\sum_{23\le p\le71}\frac{J_p}{p^2-1}
$$
where $p$ runs over primes. The width sum before the midpoint factor of $1/2$ is at most
$$
 V^2 y^2\left(\frac{34A^2}{9}-ZJ+o(1)\right).
$$
Indeed mark 1 and the twelve prime marks use the exact limiting weights just calculated. All other marks and all lengths of at least 4,096 are charged the full width 34. All boundaries are finitely many hyperbolas of area zero. This argument takes the limit with wheel, marks and number of widths fixed.

Substituting the mass formulas, the upper square has main term $2x/\ell$ and saving $(C+o(1))x/\ell^2$, with $\ell=\log x$ and
$$
 C=4\left(c_W+\log(3/2)-1-\frac98\left(\frac{34A^2}9-ZJ\right)\right).
$$
The certificate below gives $A<1.0109$, $Z>.9892$, $c_W>3.3813$, $\log(3/2)>.4054$ and $J>3.1646$. Thus $C>7.86108$. The [shifted induction](SquareAudit.md#the-same-parameter-after-every-strike) with $b=3.93$ would apply, since $2b=7.86<C$. At $a=7$ one has $4b-8\log7>.1527>3/20$. This uses the strict margin in the upper estimate on every sufficiently large child length.

## Checking all 4,096 widths efficiently

Write $u_i$ for the increasing list of unit positions, extended cyclically by $u_{i+N}=u_i+W$, where $N=1658880$. Let $d_j^-$ and $d_j^+$ be the least and greatest differences $u_{i+j}-u_i$. Then
$$
 U_{m+1}=\#\{j\ge0:d_j^-\le m\},\qquad
 L_m=\#\{j\ge0:d_j^+\le m\}-1.
$$
An interval achieving the largest count can be chosen to start at a unit. To minimize the count of an $m$-run one can start just after a unit, since moving the start back through vacant positions cannot increase the count. The last subtraction omits the zero span. Both span lists increase strictly, so one can stop at the first lower span above all target lengths.

Write $C(j)$ for the number of units among $0,\ldots,j-1$. The prefix deviation $W C(j)-Nj$ has extrema just before or just after units. I obtained $-83991240$ and $82332360$, giving a width at most 34 by the prefix argument. The 4,096 widths sum to 83,814, their sum weighted by $m+1$ is 180,901,741, and their maximum is 26. I independently checked 16 lengths by direct prefix differences over all starts.

For the rational calculation let $S=10^{14}$. The 16-term logarithm sum on $[1,2]$ has tail at most $2(1/3)^{33}/(33(1-1/9))<1/S$. Flooring the scaled partial sum thus loses less than two units. Use the same rule for each factor of two. For $a<1$, the displayed expression for $P(a)$ decreases with either $\sqrt a$ or $\log(1/a)$ when $a$ itself is held fixed. This justifies the outward rounding in the code. I obtained lower bounds $J_1>3.1228516395$ and $J>3.1646919162$. The computation uses the earlier $c_0>1.3318$. For $Z$ after 2000 use $\prod_{n>2000}(1-n^{-2})=2000/2001$, and for $A$ use its reciprocal since $1+n^{-2}\le (1-n^{-2})^{-1}$.

The Python check below uses NumPy solely for integer arrays. The prefix values use 64-bit arithmetic. Unit spans and positions including the appended prefix fit in signed 32 bits. All transcendental bounds use integer arithmetic and rational fractions. The finite computations leave the limiting arguments above for separate review.

```python
from math import isqrt, prod
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np

wheel = (2, 3, 5, 7, 11, 13, 17, 19)
W = prod(wheel)
N = prod(p-1 for p in wheel)
M = 4096
units = np.ones(W, dtype="uint8")
for p in wheel:
    units[::p] = 0
u = np.nonzero(units)[0].astype("int32")
assert len(u) == N
R = W*np.arange(N, dtype="int64") - N*u.astype("int64")
hi = int(R.max()) + W - N
lo = int(R.min())
assert (lo, hi) == (-83991240, 82332360)
assert (2*(hi-lo) + N)//W == 34
del R

u = np.concatenate([u, u[:M] + W])
dmin, dmax = [0], [0]
for k in range(1, M+1):
    d = u[k:k+N] - u[:N]
    dmin.append(int(d.min()))
    dmax.append(int(d.max()))
    if dmin[-1] > M:
        break
assert dmin[-1] > M
m = np.arange(M)
upper = np.searchsorted(dmin, m, side="right")
lower = np.searchsorted(dmax, m, side="right") - 1
D = (upper - lower).tolist()
assert (sum(D), sum((j+1)*v for j,v in enumerate(D)), max(D)) == (83814, 180901741, 26)
del u, d

# Direct check of 16 specified widths
prefix = np.empty(W+M+1, dtype="int32")
prefix[0] = 0
np.cumsum(units, dtype="int32", out=prefix[1:W+1])
prefix[W+1:] = N + prefix[1:M+1]
for m in (0, 1, 7, 10, 35, 39, 69, 101, 158, 285, 487, 910, 1211, 2294, 3207, 4095):
    high = int((prefix[m+1:W+m+1] - prefix[:W]).max())
    low = int((prefix[m:W+m] - prefix[:W]).min())
    assert high - low == D[m]
del prefix, units

S = 10**14
assert Q(2, 3**33*33)*Q(9,8) < Q(1,S)
L2 = sum(Q(2, 3**j*j) for j in range(1,33,2))*S//1

@lru_cache(None)
def loglo(n):
    b = n.bit_length()-1
    t = Q(n-(1<<b), n+(1<<b))
    assert 0 <= t <= Q(1,3)
    z = sum(2*t**j/j for j in range(1,33,2))
    return (z*S//1) + b*L2

def loghi(n):
    return loglo(n) + 2*n.bit_length()

def bounds(q, m):
    a, b = 4*q, 9*m
    if a >= b:
        return 0, 0
    t = isqrt((a*S*S)//b)
    L = loglo(b) - loghi(a)
    H = loghi(b) - loglo(a)
    assert L > 0

    def scaled(t, L):
        z = (b+27*a)*S*S - 28*a*t*S - (9*S+6*t)*a*L
        return z//(9*b*S)

    return scaled(t+1, H), scaled(t, L)+1

def saving(q):
    previous, total = 0, 0
    for m, width in enumerate(D):
        low, high = bounds(q, m+1)
        total += (34-width)*(low-previous)
        previous = high
    return Q(total, S)

ps = [i for i in range(20,2001) if all(i%d for d in range(2,isqrt(i)+1))]
J1 = saving(1)
J = J1 + sum(3*saving(p)/(p*p-1) for p in ps if p <= 71)
A = prod(1+Q(1,p*p) for p in ps)*Q(2001,2000)
Z = prod(1-Q(1,p*p) for p in ps)*Q(2000,2001)
c = Q(13318,10000) + sum(Q(loglo(p),S*p) for p in wheel)
u = Q(loglo(3)-loghi(2),S)
C = 4*(c+u-1-Q(9,8)*(34*A*A/9-Z*J))
residual = 4*Q(393,100) - 8*Q(loghi(7),S)
bill = 34*Q(10109,10000)**2/9 - Q(9892,10000)*Q(31646,10000)
coarse = 4*(Q(33813+4054,10000)-1-Q(9,8)*bill)
assert A < Q(10109,10000) and Z > Q(9892,10000)
assert c > Q(33813,10000) and u > Q(4054,10000)
assert J1 > Q(31228516395,10**10) and J > Q(31646919162,10**10)
assert C > coarse > Q(786108,100000) > 2*Q(393,100)
assert residual > Q(1527,10000) > Q(3,20)
print("PASS", [int(v*10**10) for v in (J1, J, C, coarse, residual)])
```
