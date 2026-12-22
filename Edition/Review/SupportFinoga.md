# FINOGA · What a first hit certifies

This review separates three sampling rules. In [Cells](../Chapters/Cells.md) the early strikes stay fixed while we draw one surviving site. In [Prices](../Chapters/Prices.md) the sites stay fixed while we draw a translation. In [Orders](../Chapters/Orders.md) we may permute the tests on the physical sites. A conclusion about one draw needs a separate argument before it applies to another. The [fixed-origin review](PhysicalPrefix.md) traces the last two experiments into the stopped charges and the variance test.

**Session 095.** The $1.03$ threshold below is the original baseline for this review. [The independent audit](SquareAudit.md) verifies the stronger proof through $6\sqrt x$ in the current chapter. For CELL.COR001 use the exact half-open length $H/D$ in the progression parameter. The original proposals below are kept for comparison.

## Reading an untouched coordinate

For [CELL.LEM001](../Chapters/Cells.md#CELL.LEM001) take at most $j$ distinct new primes and any previously tested subset disjoint from them. Every prime is at most $Y=H^{1/(s+j)}$, with $s>1$ and fixed $j$. For any path let $D$ be its new product. Its length $N$ in progression coordinates is either $\lfloor H/D\rfloor$ or $\lceil H/D\rceil$ and it tends uniformly to infinity. Here is an integer check at the boundary. For the largest prime $P$ of both lists set $B=\lceil P^s\rceil$ and $W=P^j$. Then $W(B-1)<H$, so $N\ge B-1$.

* If the largest prime has just been queried, the largest earlier prime $y$ satisfies $y^s\le(P-1)^s\le P^s-1\le B-1$.
* If $P$ was already tested, $PD\le(P-1)W$ even for a shorter path. Hence $BD\le(B-1)W$ by $B\ge P$ and $D\le W$. This gives $N\ge B$.

Thus every earlier prime lies through $N^{1/s}$. The step is a unit on just those axes. The [certificate](../Chapters/Prices.md#PAIR.PROP001) gives strict uniform slack at each fixed row, enough to replace $N$ by $H/D$ in the reference count. Absent axes use empty menus. The argument uses no random phase. For cap two the row $s=64/15$ gives both compulsory first hits in the physical twin test at every odd prime through $H^{15/79}$, irrespective of test order within this range. They strike disjoint populations. A row selected to give a very small positive guaranteed count need not give a small exchange defect.

For [CELL.THM001](../Chapters/Cells.md#CELL.THM001) each exact reply at an untested prime refines just one cell by CRT. Its reference mass is divided by that prime. This proves the leaf law even with early stopping and adaptive axis choice. No information about the sampled site other than the replies may be used. The tests that selected the starting population precede the draw.

Suppose a leaf has mass $1/D$ in the reference $U$ and $n$ surviving sites. Write $a=nD/(HV)$ and $m=\mathbb E_U a$, with $V$ the product density of the starting tests. An envelope $l\le a\le u$, $0\le l<u$, $m>0$ gives
$$
 \operatorname{TV}(P,U)\le\frac{(u-m)(m-l)}{m(u-l)}.
$$
This follows by integrating the chord majorizing $(a-m)_+$. The gap from the maximum over $m$ is $(m-\sqrt{ul})^2/[m(u-l)]$. For a permutation preserving $U$, bound $(a-a\circ\pi)_+$ both by $a-l$ and by $u-a\circ\pi$. Their expectations give the stated exchange bound. Permuting leaves with different products changes even the reference. At $s=8$ the strict allowances $.997,1.003$ give the claimed $.001501$ and $.003$.

The [enumeration](../Checks/cells.py) checked 11,610 integer endpoint inequalities, 5,775 histories, 11,385 first-hit counts, 17,820 joint tables and 5,292 adaptive trees. On centres $73$ through $90$ or $111$, keeping the multiples of three and reading five or seven according to parity gives respective Haar distances $17/35$ and $6/65$. Enumerating the relabellings inside each branch gives maxima $5/6$ and $1/13$. The [Lean declarations](../Checks/cells.lean) check the integer rounding steps, the two envelopes after clearing denominators and the leaf histograms and deficits. These examples use empirical envelopes and do not supply a starting threshold for the asymptotic sieve.

## Two forms of dimension one

[EARLY.THM003](../Inserts/CH25.THM006.md) assumes the qualitative root sum (64) of [Chapter 25](../../Chapters/CH25.md#CH25.PROP009) for a fixed bounded proper size list. The argument passing from (68) to (69) uses a test function with a single jump of zero limiting mass. Subtract the ordinary prime identity to obtain convergence of the signed reciprocal sum, hence (65). This supplies the limiting measure on each fixed compact interval of logarithmic exponents. The delay induction takes the length limit at fixed upper exponent $T$ before increasing $T$. It cannot absorb a loss of order $1/\log H$ near the zero of the lower profile.

For [CELL.COR001](../Chapters/Cells.md#CELL.COR001) use $Y=H^\alpha$ with $\alpha<1/(j+2)$. In the progression parameter, complete the missing menus through $N^\delta$ with any fixed $\alpha/(1-j\alpha)<\delta<1/2$. This includes every earlier test once $H$ is large. Completion can include divisors of $D$ because it puts new restrictions directly on the parameter. The resulting lower bound $\gg N/\log N$ holds before completion too. For a singleton at each prime the [square estimate](../Chapters/Sieve.md#SIEVE.THM004) permits $Y=(1.03^2H)^{1/(j+2)}$ with a weaker count $\gg N/\log^2 N$. At the endpoint the slack replacing $P$ by $P-1$, or replacing $P^j$ by $(P-1)^j$, absorbs the floor even after division by $1.03^2$.

For an ordinary translated interval the early fraction at $w=H^\delta$ is at least $b_\delta-o(1)$ in reference units, $b_\delta=e^\gamma\delta L(1/\delta)$, for each fixed $0<\delta<1/2$. Given $\eta<b_\delta$, the [change estimate](../Chapters/Prices.md#PRICE.THM001) with $t=(b_\delta-\eta)/2$ gives a conditional cost $\gg H^\delta\log H$ bits for a final count at most $\eta HV_f(z)$ when $w\le z\le H^A$. This sharpens the price from the binary comparison alone. The fixed gap also activates [CHOICE.COR001](../Chapters/Choices.md#CHOICE.COR001) with $r=(b_\delta+\eta)/2$, yielding $\gg H^{\delta+2\epsilon}\log H$ bits even after the indicated further disclosures. Take $\epsilon$ small enough to keep $\delta+2\epsilon<1/2$. This uses the uniform input translation of all the roots at a prime together. The near-square bound for a polynomial with the stronger weighted prime remainder (S1) instead uses [SIEVE.THM002](../Chapters/Sieve.md#SIEVE.THM002). It reaches a constant multiple of $\sqrt H$ bits for sufficiently small counts of order $H/\log^2 H$. The simple pole in CH25.PROP009 supplies no rate for (S1). Moving the start by a square changes the law too.

## A prime already present at the physical origin

The polynomial in [STOP.THM006](../Chapters/Static.md#STOP.THM006) is a polynomial in hit indicators. Its support is the list of **divisor products** whose progression errors must be summed. The input sequence consists of primes $n$ with smooth weight on $X/3<n<2X/3$, $X=z^2$. The odd tests $p\mid n+2$ have independent model mass $1/(p-1)$ and every squarefree intersection selects one reduced class. The singular factor $2C_2$ includes omission of two.

1. With level $D=(X/3)^{1/2-\delta}$ the upper square uses divisors at most $\sqrt D/2$. Their least common multiples are at most $D$. Each coefficient after squaring sums at most $\tau(d)^2$ products at $d$ and each factor is bounded by a fixed power of $\log D$ by inversion. At the depth limit replace the divisor cutoff by $\min(\sqrt D,Z)/2$ so that every variable is available.
2. Take $B\ge12$ sufficiently large. At $Y_0=D^{1/B}$ the upper and lower block truncations cost at most $\sum_{i\ge0}(m+2i+1)2^{-i}=2m+6\le B$ in units of $\log Y_0$. A correction involves one block of the extra degree and so cannot coincide with another correction. The factorial tail beats $e^B$ as $B$ tends to infinity. Each recursive first strike introduces the largest remaining prime $p$ and divides the budget by $p$. At fixed depth the remaining budgets still diverge. There is only one possible preceding chain for a fixed product at each depth. Thus both support and coefficient bounds survive summation.
3. At fixed $B$ and depth pass to the large-level limit in the reciprocal-prime sums. The propagated error is controlled by the smaller kernel $W(t)/t$ inside the [contraction estimate](../Chapters/Sieve.md#SIEVE.THM001). For any desired accuracy choose $B$ large, then the depth large at that $B$. The required power of the logarithm in the progression error can be paid first using [the smoothed estimate](../Inserts/CH25.THM016.md#EARLY.THM005) with the strengthened small-conductor cutoff of STOP.THM006. The short-factor total saves a factor $Y^{-\delta}$ up to logarithms with $Y=X/3$, and the long boxes save a power except at the logarithmic conductor cutoff. The latter is chosen after specifying the target logarithmic error.
4. For $Z=\lfloor z^\theta\rfloor+1$ the parameter tends to $(1-2\delta)/\theta$. Fix $0<\theta<1/2$, then choose $\delta>0$ to put this strictly between two and three. The lower profile is positive there. At $\theta=1/2$ the limiting parameter is below two for every such $\delta$. Letting $\theta$ approach the endpoint **after** the lower limit yields a crossing charge of at least one half in units of $\log z$. It does not yield a positive uniform lower count at $\theta=1/2$.

## Marking one prime and counting actual strikes

In [ROTATE.THM001](../Chapters/Orders.md#ROTATE.THM001) sieve $p+2$ for a prime $p$ in $(X/2+2,X-2]$. Here $1/8\le a\le3/20$ and $(1-a)/3\le u\le1/3$. The starting lower parameter approaches $1/(2a)$ from below. It lies in $(2,4]$. In a marked band $(X^v,X^{w'}]$ with $a\le v<w'\le u$, take $q$ from that band and $d$ from the sieve below or through $X^a$. Then
$$
 qd\le X^{w'}X^{1/2-w'-\delta}=X^{1/2-\delta}.
$$
The unique prime above $X^a$ in $qd$ identifies $q$. There is no factor equal to the number of possible marks in the progression errors. The model weight is $1/((q-1)\varphi(d))$ and $\tau(d)^2\le\tau(qd)^2$. Replacing the predicted total of the marked sequence by its actual count costs at most the prime-distribution error multiplied by a fixed power of $\log X$. For all sufficiently small fixed $\delta>0$ the upper parameter $(1/2-w'-\delta)/a$ lies in $(1,3]$ uniformly in these bands. Multiplication by the half charge leaves the integral of $1/[t(1/2-t)]$.

For four or more distinct factors at least two lie in the marked band taken as a whole, since $a+3u\ge1$ and all factors exceed $X^a$. For three factors with exactly one mark the remaining charge is one half. With none, all three choices of distinguished factor are counted and each costs one third. This last band ends at $X^{1-2u}$. It is empty at $u=1/3$. Restrict both axes to integers coprime to the lifting factor in the rectangle estimate. Moving from the reduced principal term to full mass uses the lower bound $X^a$ on all factors. The switched sieve parameter tends to $5/2$. The [directed left sums](../Checks/rotor.py) give more than $.15128041$ at $(.13,.30)$ and $.01862305$ at $(.15,.285)$ in units of $C_2 X/\log^2 X$. I rechecked both along with the other three margins. The resulting positive supply includes permanent sites. A claim of many forced one-label departures needs the void hypothesis, or a further bound on the permanent count.

The [distinct-strike argument](../Chapters/Prices.md#PAIR.COR001) applies whenever a fixed prefix $w=H^\delta$ leaves a fraction $r>\eta$ in reference units. For $w<q\le H^{\delta+2\epsilon}$ the per-class bound $O(HV_w/q)$ uses the uniform estimate in a shorter progression. Fix its constants before choosing $\epsilon$. For larger primes use only the integer bound $H/q+1$. Thus even $H^{\delta+\epsilon}$ such primes cannot erase the remaining fixed margin. This last argument has no restriction on the final cutoff. [The stronger explicit exponents](../Chapters/Scans.md#SCAN.THM003) price a void and the coding threshold separately. They do not determine the original start on the wheel.

## Proposal for independent review · Halving the singleton rounding allowance

This calculation is separate from the registered bounds and the numerical tests above. It concerns a fixed list with **one forbidden class at each prime**. I propose strengthening (S4a) to arbitrary placements through $1.27\sqrt x$ with coefficient greater than $1/25$ in units of $x/\log^2 x$. It needs independent checking before use in place of (S4a).

### A signed error at each divisor

Use [the square from SIEVE.LEM001](../Chapters/Sieve.md#SIEVE.LEM001) at $y=k\sqrt x$ with $k=2/3$. For the upper estimate assume the prime cutoff is at least $\sqrt x$. Put
$$
 G(y)=\sum_{d\le y}\frac{\mu(d)^2}{\varphi(d)},\quad
 G_e(t)=\sum_{\substack{b\le t\\(b,e)=1}}\frac{\mu(b)^2}{\varphi(b)},\quad
 A_e=G(y)\lambda_e=\mu(e)\frac e{\varphi(e)} G_e(y/e).
$$
The formula follows by inversion, with zero weights off the squarefree integers. For a pair $d,e$ the joint hit indicator selects one class modulo $[d,e]$. Its count differs from $x/[d,e]$ by either $-\theta$ or $1-\theta$, where $\theta=\{x/[d,e]\}$. At an integer only the first value occurs. The signed error multiplied by $A_d A_e$ is bounded above by
$$
 \frac{|A_d A_e|}{2}+ A_d A_e(1/2-\theta).
$$
The first half pays for either direction of interval rounding. I claim the sum of the second terms is $o(y^2)$. This assertion involves no placement variables.

### Cancellation of the second terms

First, $\sum_{e\le t}e/\varphi(e)\ll t$ by expanding $e/\varphi(e)=\sum_{r\mid e}\mu(r)^2/\varphi(r)$, since $\sum_r 1/(r\varphi(r))$ converges. Thus the absolute sum of $A_e$ over $e\le\epsilon y$ is $O(\epsilon y(1+\log(1/\epsilon)))$ by dyadic subdivision and $G(y/e)\ll 1+\log(y/e)$. The whole absolute sum is $O(y)$. It suffices to prove cancellation on $d,e\ge\epsilon y$ for each fixed $0<\epsilon<1$.

For fixed $m$ the partial sums of $A_e$ on multiples of $m$ in $[\epsilon y,y]$ are $o_{\epsilon,m}(y)$ uniformly in the upper endpoint. Expand $G_e(y/e)$ over $b\le1/\epsilon$, requiring $(b,e)=1$ and $e\le y/b$. Expand $e/\varphi(e)$ as above. Truncating at $r\le R$ costs $O_\epsilon(y\sum_{r>R}1/(r\varphi(r)))$. For each retained term the sum is of $\mu(e)$ on multiples of the fixed $[m,r]$ coprime to $b$. It vanishes identically if the multiple has a squared prime factor or meets $b$. Otherwise it reduces to a fixed sign times a sum of $\mu(n)$ with $(n,b[m,r])=1$.

Here is a short justification of this last cancellation from the ordinary prime number theorem. With $\psi(t)=\sum_{p^j\le t}\log p$, one has
$$
 \sum_{n\le t}\mu(n)\log n=-\sum_{d\le t}\mu(d)\psi(t/d)
$$
by convolution. Replacing $\psi(t/d)$ by $t/d$ gives $O(t)$ since $\sum_{d\le t}\mu(d)/d=O(1)$ by summing $\mu(d)\lfloor t/d\rfloor$. For $d\le t/K$ the total error is at most $O(t\log t)\sup_{v\ge K}|\psi(v)/v-1|$. For $d>t/K$ it is $O(t(1+\log K))$. Take $t$ large first, then $K$ large. Replacing $\log n$ by $\log t$ costs $O(t)$, hence $\sum_{n\le t}\mu(n)=o(t)$. To omit a fixed list of primes, convolve $\mu$ with the indicator of integers supported on that list. Their reciprocal sum is finite. Splitting this convolution at a fixed large integer proves the same cancellation. These estimates give the required partial sum bound, since $o(t)$ on initial intervals is uniformly $o(y)$ for $t\le y$.

For each pair put $f(a)=1/2-\{xa/(de)\}$. Expand the dependence on the common divisor as
$$
 1/2-\theta=f((d,e))
 =\sum_{m\mid d,\,m\mid e}\sum_{a\mid m}\mu(m/a)f(a).
$$
The terms with $m>R$ have total absolute charge at most
$$
 O_\epsilon\left(y^2\sum_{m>R}\frac{\tau(m)}{\varphi(m)^2}\right).
$$
Indeed, on $e\ge\epsilon y$ the absolute sum on multiples of $m$ is $O_\epsilon(y/\varphi(m))$ by writing $e=mn$ and using $\varphi(mn)\ge\varphi(m)\varphi(n)$. The tail tends to zero after division by $y^2$ since the local Euler factors of the series are $1+O(p^{-2})$.

For fixed $m\le R$, $a\mid m$ and $d\ge\epsilon y$, the function $f(a)$ of $e\in[\epsilon y,y]$ has total variation $O_{a,\epsilon}(1)$ uniformly in $d$. Its unrounded argument is monotone and at most $a/(k^2\epsilon^2)$. Partial summation over multiples of $m$ thus gives $o_{a,\epsilon,m}(y)$ for the inner weighted sum over $e$. The absolute sum over $d$ costs $O(y)$. Let $y$ tend to infinity, then $R$ tend to infinity and finally $\epsilon$ decrease to zero. This proves the claimed $o(y^2)$ estimate.

### Consequence if the cancellation is retained

The two asymptotics in [SIEVE.THM004](../Chapters/Sieve.md#SIEVE.THM004) give $G(y)=\log y+c_0+o(1)$ and $\sum |A_d|=(A_0+o(1))y$. Thus the upper square at any cutoff at least $\sqrt x$ costs at most
$$
 \frac{x}{G(y)}+
 \frac{\tfrac12(A_0^2+o(1))y^2}{G(y)^2}
 =
 \frac{2x}{\log x}
 -\left(4\big(c_0+\log k-A_0^2 k^2/2\big)+o(1)\right)\frac{x}{\log^2 x}.
$$
With $k=2/3$, [the rational bounds](../Checks/sieve_constant.py) $c_0>1.3318$, $A_0<1.5205$ and $\log(3/2)<.40547$ give a strict saving above $41/25$. No rate in the signed cancellation is needed, since the numerical threshold is strict. The stronger one-sided induction in SIEVE.THM004 uses only the sign of that saving on the short side. In its final first-strike calculation retain $41/25$ on the children with $2\le v\le3$. Use the same estimate on the cost of the new primes through $1.27\sqrt x$, now $8\log(1.27)$ in the second-order coefficient. The resulting lower coefficient before $o(1)$ is at least
$$
 \frac{41}{25}\big(\log 2+1/2\big)-8\log(1.27)>\frac1{25}.
$$
For the last comparison $\log 2>.69314$ and $\log(1.27)<.23902$ suffice. I checked the logarithms using the rational series with fifteen terms in the same file. The proposed implied spacing bound is $\lceil (100p/127)^2\rceil$ for all sufficiently large prime cutoffs. This is a singleton statement. The joint hit at a divisor with several possible classes no longer has the two-point rounding description used above.

## Further proposal for independent review · A tapered square and a shifted logarithm

The following two improvements can be checked separately. Neither changes the registered bound in Session 094.

### Change the weights before taking the square

Take $y=k\sqrt x$ with $k=4/3$, $h(d)=(1-d/y)_+$ and $g(d)=\mu(d)^2/\varphi(d)$. For the available squarefree products of primes below $z$, put $G_i=\sum_d g(d)h(d)^i$ for $i=1,2$. Use $Y_d=\mu(d)g(d)h(d)/G_1$ in the inversion of SIEVE.LEM001. It gives $\lambda_1=1$, mean square $G_2/G_1^2$ and
$$
 A_d=G_1\lambda_d=\mu(d)\frac d{\varphi(d)}
      \sum_{(b,d)=1} g(b)h(db),
$$
where $b$ is available too. Take $A_d=0$ on unavailable indices. For $z\ge\sqrt x$ the excluded products through $y$ are just primes because $k<2$. Thus passing from full support to available support changes the $G_i$ by $O(1/\log x)$, and the vector $A$ by $O(y/\log x)$ in absolute sum. Indeed the lost prime $p$ contributes only at $1,p$ with total absolute mass $(1+p)h(p)/(p-1)$. The prime number theorem suffices.

On full support partial summation of the two asymptotics in SIEVE.THM004 gives
$$
 G_1=\log y+c_0-1+o(1),\qquad G_2=\log y+c_0-3/2+o(1),\qquad
 \sum_d|A_d|=\sum_{n\le y}g(n)\sigma(n)h(n)=(A_0+o(1))y/2.
$$
The logarithmic shifts are the integrals of $\log t$ on $(0,1)$ against $1$ and $2(1-t)$ respectively. The signed cancellation above continues to hold. The small-index and common-divisor tails only decrease. In the proof on fixed multiples, for each fixed $b\le1/\epsilon$ insert the bounded monotone factor $h(eb)$ by partial summation. The final change of support costs $o(y^2)$ even in absolute value against the bounded kernel.

Thus the upper bound becomes
$$
 \frac{xG_2+(A_0^2/8+o(1))y^2}{G_1^2}
 =\frac{2x}{\ell}-(C+o(1))\frac{x}{\ell^2},\qquad
 C=4\left(c_0+\log(4/3)-1/2-A_0^2(4/3)^2/8\right)>2.4228880.
$$
Here $\ell=\log x$. Using only the last step of SIEVE.THM004 gives a proposed factor $1.42$ since $2.42(\log2+1/2)-8\log(1.42)>.08216$.

### Keep the saving at every first strike

There may be a simpler and stronger propagation. For **any** uniform upper saving $C>0$ at $z\ge\sqrt x$ choose $0<b<C/2$ fixed. Run the entire proof of (S3) with
$$
 R=\log x+b,\quad T=\log R,\quad y=\exp(R/T),\quad s=R/\log z,
 \qquad\text{and normalized count}\qquad RS(x,z)/x .
$$
The actual length remains $x$. At $1\le s\le2$ the cutoff is at least $\sqrt{x e^b}$, so the normalized upper bound is at most $2$ eventually by the strict inequality $2b<C$. The lower bound there is zero. At $y$ the fundamental estimate still gives $e^{-\gamma}T+O(R^{-5})$ by using $\log x/\log y=T(1-b/R)$ in its error estimate and $R/\log y=T$ in the main term.

The identity that makes this useful is $R(x/q)=R-\log q$. Thus the child at $v=R/\log q$ has parameter $v-1$, multiplier $v/(q(v-1))$ and $v-1\le T-1\le\log R(x/q)$ since $v\ge2$. Also $x/q\ge e^{-b/2}\sqrt x$. The same prime measure proof applies to $v$ and every contraction estimate uses just the ratio $R/R(x/q)$. With no short-side loss the allowance on the remaining range is $O(W(s)/R^{1+1/100})$ by the strengthened induction of SIEVE.THM004.

Take $z=a\sqrt x+1$, $2\log a<b$. Then $s$ approaches two from above. Substitution of $L(s)=2\log(s-1)$ would give the inclusive lower bound
$$
 S(x,z)\ \ge\ (4b-8\log a-o(1))\,x/\ell^2.
$$
For $b=1.21$ and $a=1.82$ the coefficient before the error exceeds $.0493079$. The same logic would allow any fixed $a<\exp(C/4)$ with a suitable positive coefficient. The spacing conclusion at $a=1.82$ would be $\lceil (50p/91)^2\rceil$ for all sufficiently large prime cutoffs. The singletons, the common logarithmic shift on all descendant lengths and the strict margin in the initial upper estimate are essential to this proposal. No twin void is excluded by this calculation.
