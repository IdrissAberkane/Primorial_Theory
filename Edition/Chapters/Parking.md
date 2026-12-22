# Parking and the gap between permission and occurrence

On the wheel of 30 the units in order are

$$
1,\ 7,\ 11,\ 13,\ 17,\ 19,\ 23,\ 29 .
$$

Read the final step back to 1 as a step to 31. The gaps are $6,4,2,4,2,4,6,2$. Adjoining the prime 7 kills the copy of the unit 7 at its own position. Now 1 and 11 are neighbours. One deletion has merged two gaps to make a gap of length 10. Several of the old six-step gaps survive elsewhere.

![Adjoining the prime 7 merges adjacent gaps of lengths 6 and 4, while a different six-step gap survives intact.](../Figures/parking.svg)

*The unit mask from 1 through 31. The second row is a segment of the longer period of 210.*

Three questions govern the arithmetic. Which patterns survive the local divisibility tests? On what interval does survival certify primality? How much does a missing pattern in that interval have to cost? The answers use different features of the same wheel.

## Permission and certification

### PARK.LEM001 · The unit mask and its children {#PARK.LEM001}

Write $U_D=\{x\bmod D:\gcd(x,D)=1\}$, $\varphi(D)=\#U_D$. For squarefree $D$ the mask accepts all nonzero residues on every prime axis of $D$. It has size $\prod_{r\mid D,\ r\ {\mathrm{prime}}}(r-1)$. For any prime $q\nmid D$ the lifts $x+jD$, $0\le j<q$, of an old unit have exactly one multiple of $q$. Each surviving class therefore has $q-1$ children. Above a nonunit there are none.

**Proof.** These statements follow by the coordinate product and invertibility of $D$ modulo $q$. If instead a prime $r$ already divides $D$, all $r$ lifts of a unit are units modulo $rD$, since every prime divisor was tested earlier. In both extensions each unit has the same number of children and a nonunit has none. Factoring $N/D$ into primes and iterating, each unit for any $D\mid N$ has exactly $\varphi(N)/\varphi(D)$ descendants. Multiplication by a unit permutes the classes, preserves the unit set and commutes with negation. In particular $0,q,\ldots,(D-1)q$ hit every class modulo $D$ once.

Negation pairs each unit with its negative when $D>2$. A fixed point would satisfy $2x=0\bmod D$, forcing $D\mid2$. Each pair of representatives sums to $D$, so the mean angle of units is $1/2$. This also holds at $D=2$ by inspection. Reduction commutes with negation. A class and its mirror therefore have equally many permitted descendants. ∎

For instance each of the two units modulo 6 has five children modulo 30 before sieving. The multiples of five remove 25 from the children of 1, and 5 from those of 5. The remaining four children of each are precisely the eight units displayed at the start.

For a finite set of offsets $\mathcal H$, the test that every $x+h$ be coprime to a squarefree $D$ has density

$$
d_{\mathcal H}(D)=\prod_{r\mid D,\ r\ {\mathrm{prime}}}
 (1-\nu_r/r),\qquad \nu_r=\#\{[h]_r:h\in\mathcal H\}.
$$

Indeed precisely the negatives of these $\nu_r$ residues are forbidden. A zero factor excludes the pattern everywhere. When all factors are positive, each full turn contains $Dd_{\mathcal H}(D)$ starts. On a shorter interval one must still locate the allowed residues in the remaining arc.

### PARK.THM001 · Strict growth of the circular unit-gap support {#PARK.THM001}

Let $\mathcal G(D)$ be the set of lengths between consecutive integers coprime to $D$ on the periodic line, including gaps across the cut of a period. Write $G(D)=\max\mathcal G(D)$. For $D>2$ and every odd prime $q\nmid D$,

$$
 \mathcal G(D)\subsetneq\mathcal G(Dq),\qquad G(Dq)>G(D).
$$

Consequently the number of different lengths grows at every step of the primorial sequence from 6 onward. Every positive even length eventually occurs, and thereafter persists. The mean gap is $D/\varphi(D)$ because the gaps add up to a full period.

**Proof of persistence.** Fix an old gap with endpoints $a<b$. In its $q$ copies from $a+jD$ to $b+jD$ at most one left and one right endpoint are deleted. There are at least $q-2$ untouched copies. An old open gap contains no old unit, so every untouched copy is still a gap.

**Proof of strictness.** Choose $b-a=G(D)$ and take the unique copy whose left endpoint is deleted. On the infinite periodic line, let $u$ be the last surviving unit strictly before $a+jD$ and $v$ the first surviving unit at or beyond $b+jD$. They exist since the new mask is periodic and nonempty. They are consecutive, as the copied left endpoint is gone and the open gap was already empty. Hence $v-u>b-a$. If $D$ is even all units are odd and the increase is at least two.

**Proof of eventual occurrence.** Fix an even $h\ge2$. For each $1\le i<h$ assign a different prime $r_i>h$ and impose $x\equiv-i\bmod r_i$. Neither endpoint $x,x+h$ vanishes modulo $r_i$. Take an initial menu containing all assigned primes and at every unassigned prime $r$ choose $x$ outside the two classes $0,-h$. This is possible even at 2 because the classes coincide there. CRT assembles the choices. Every interior point is barred and both endpoints are units. Persistence completes the proof. ∎

| $D$ | Units | Gap lengths |
| ---: | ---: | --- |
| 6 | 2 | 2, 4 |
| 30 | 8 | 2, 4, 6 |
| 210 | 48 | 2, 4, 6, 8, 10 |
| 2,310 | 480 | Even lengths from 2 through 14 |
| 30,030 | 5,760 | Even lengths from 2 through 18, also 22 |
| 510,510 | 92,160 | Even lengths from 2 through 26 |

The jump over 20 shows why the set of lengths deserves its own count. Reflection makes the list of nonwrapping gaps a palindrome and the wrap gap from $D-1$ to $D+1$ has length two. Neither feature forces every shorter even length to occur. To impose *consecutive prime* gaps, an interior divisor must be proper and both endpoints must be prime. The progression in [CH25.LEM006](#CH25.LEM006) retains those requirements.

### PARK.THM002 · The exact point at which the mask starts accepting composites {#PARK.THM002}

Let $p$ be prime, $P=p\#$ and $q$ the next prime. For $n\ge2$, survival modulo $P$ means that every prime factor is at least $q$. Thus

$$
 \{n\in[2,q^2):\gcd(n,P)=1\}=\{r\text{ prime}: p<r<q^2\}.
$$

The first composite survivor is $q^2$. Below $q^3$ each composite survivor is a product $rs$ of primes $q\le r\le s$. For an integer $X\ge2$ an exact count of composite survivors below $X$ is

$$
 F_p(X)=
 \sum_{D\mid P}\mu(D)\left\lfloor\frac{X-1}{D}\right\rfloor
 -1-\max\{0,\pi(X-1)-\pi(p)\},
$$

where $\mu(D)=(-1)^{\#\{\text{prime divisors of }D\}}$ for these squarefree divisors and $\pi(t)$ counts primes at most $t$.

**Proof.** A composite surviving integer has at least two prime factors with multiplicity, each at least $q$. Three such factors cost at least $q^3$. Inclusion and exclusion count all positive survivors below $X$ in the displayed sum. Remove 1 and the surviving primes. ∎

A second exact procedure sorts the factors. Let $B_j(y,x)$ count nondecreasing products of $j$ primes at least $y$ and strictly below $x$, meaning that the **product** is below $x$. Then

$$
 B_0(y,x)=\mathbf1_{\{x>1\}},\qquad
 B_j(y,x)=\sum_{\substack{r\text{ prime},\ r\ge y\\ r^j<x}}
 B_{j-1}(r,x/r).
$$

Selecting the least factor gives the recursion, including repeated factors. Hence $F_p(X)=\sum_{j\ge2}B_j(q,X)$ with zero terms once $q^j\ge X$. It is a finite count for each cutoff. The [uniform layer estimate](#LAYER.THM001) gives a single error bound after all factor counts are included.

| $p$ | $q$ | Survivors in $[2,q^2)$ | Survivors in $[q^2,q^3)$ | Primes in that layer | Composites in that layer |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 7 | 12 | 78 | 53 | 25 |
| 7 | 11 | 26 | 277 | 187 | 90 |
| 11 | 13 | 34 | 419 | 288 | 131 |
| 13 | 17 | 55 | 887 | 595 | 292 |
| 17 | 19 | 65 | 1,171 | 810 | 361 |

### PARK.THM006 · A density law for the successive layers {#PARK.THM006}

There is a useful range in which the precision of the mask has a limit. Let $q$ tend to infinity through the primes immediately following the cutoff $p$. Take $X=q^u$ with a fixed real $u>1$. Let $B_k(q,X)$ count the survivors below $X$ with exactly $k$ prime factors, repeated factors counted with multiplicity. Define $c_1(u)=1$. For $k\ge2$ set

$$
 c_k(u)=\frac{u}{k!}\int_{\substack{t_i\ge1\\ t_1+\cdots+t_{k-1}\le u-1}}
 \frac{dt_1\cdots dt_{k-1}}
 {t_1\cdots t_{k-1}(u-t_1-\cdots-t_{k-1})}.
$$

The integral is zero at $u\le k$. Then, using the prime number theorem,

$$
 B_k(q,X)=\big(c_k(u)+o(1)\big)\frac{X}{\log X}.
$$

In particular the fraction of primes among the survivors in $[q^2,q^3)$ tends to $1/(1+\log 2)$, about $0.5906$. These limits concern a growing cutoff with fixed exponent.

**Proof.** Write $\pi_{<}(y)$ for the number of primes strictly below $y$. For $k=1$ the count is $\pi_{<}(X)-\pi_{<}(q)$ and the prime number theorem gives the assertion. For $k\ge u$ the count vanishes, since even the smallest product with $k$ factors is at least $X$. For $2\le k<u$, first count ordered lists. Fix the first $k-1$ primes $r_i\ge q$, write $R=\prod_i r_i$, and restrict to $R<X/q$. The number of choices for the last prime is $\pi_{<}(X/R)-\pi_{<}(q)$. The prime number theorem applies with a relative error tending uniformly to zero at arguments $\ge q$.

For $1\le a\le b\le u$, partial summation gives

$$
 \sum_{q^a\le r<q^b,\ r\ \mathrm{prime}}\frac1r
 =\log(b/a)+o(1).
$$

Indeed the two endpoint terms $\pi_{<}(y)/y$ are $O(1/\log q)$, and the integral of $\pi_{<}(y)/y^2$ equals the integral of $1/(y\log y)$ up to $o(1)$. In particular the total reciprocal mass is bounded at fixed $u$. The number of ordered choices with $R<X/q$ is $O_u(X/(q\log q))$. To see this, fix the first $k-2$ factors of product $R'$, bound the last by $\pi_{<}(X/(qR'))\ll X/(qR'\log q)$ whenever that range is nonempty, and sum reciprocals. Hence subtracting $\pi_{<}(q)$ costs only $O_u(X/(\log q)^2)$.

After division by $X/\log X$ the main ordered count is therefore

$$
 \sum_{R<X/q}\frac{1}{R}
 \frac{u}{u-\sum_i t_i}+o(1),\qquad t_i=\frac{\log r_i}{\log q}.
$$

The displayed weight apart from $1/R$ is bounded by $u$. The reciprocal estimate on intervals gives convergence on any fixed rectangular partition of $[1,u]^{k-1}$ by multiplication. Refine the partition. Boxes meeting the bounding hyperplane have total limiting mass tending to zero since the limiting density $1/\prod_i t_i$ is bounded on this cube. The remaining integrand is uniformly continuous on the closed simplex. This proves convergence to the stated integral before division by $k!$.

Products with repeated factors are negligible. Their number is bounded by $X\sum_{n\ge q}n^{-2}=O(X/q)$ and each has at most $k!$ orderings. Unique factorisation now gives the factor $1/k!$. At $u=3$ only the first two layers contribute, with $c_2(3)=(3/2)\int_1^2dt/(t(3-t))=\log 2$. Removing the lower interval $[2,q^2)$ affects at most $q^2=o(q^3/\log q)$ terms. This proves the claimed precision. ∎

**Discrepancy reading.** In $[q^2,q^3)$ every excess of the permission count over the number of primes is a semiprime. The size of that excess is asymptotic to $(\log 2)q^3/\log(q^3)$. It is a cost of using a shallow mask for a deep window even with the true, fixed arithmetic phase.

**All later layers at a fixed exponent.** Let $C(u)=\sum_{1\le k<u}c_k(u)$, so $C(u)\ge1$. There are finitely many layers at this fixed $u$. Summing their estimates and dividing by the total gives a [composite share](#chart-later-layers) tending to $1-1/C(u)$ among the survivors of $[2,q^u)$. The excess of the mask count over the prime count **above the cutoff** is $(C(u)-1+o(1))q^u/\log(q^u)$. When [the exponent grows](#chart-growing-layers), both the dimension of the integrals and the number of terms can increase. [Marking one factor by its logarithm](#LAYER.LEM001) gives a uniform estimate. If both $q$ and $u$ tend to infinity the [prime fraction](#LAYER.COR001) is asymptotic to $e^\gamma/u$.

### PARK.PROP001 · Three mirror tests {#PARK.PROP001}

**Permission.** Let $D>2$, $D\mid P$, and $r\in U_D$. On an integer interval of length $L$ the counts in $r,-r\bmod D$ differ by at most one. A complete turn contributes the same count to each and each occurs at most once in the last arc.

**Certification.** Restrict to an interval $W=[a,a+L)\subseteq[2,q^2)$. Put $A_r=\{x\in U_P:[x]_D=r\}$. By PARK.LEM001 and PARK.THM002, the certified primes in class $r$ have count

$$
 \lfloor L/P\rfloor\frac{\varphi(P)}{\varphi(D)}
 +\#(A_r\cap E),\qquad E=\{[a+j]_P:0\le j<[L]_P\}.
$$

Subtract the analogous formula for $-r$. Only the edge at the **full** mask remains. For $P=210$ in $[2,121)$ there are 12 primes above 7 congruent to 1 modulo 6 and 14 congruent to 5. Their difference exceeds one in absolute value. Counting 5 or 7 would change the experiment.

**Actual primes.** Reflection $x\mapsto P-x$ preserves coprimality within $1,\ldots,P-1$. At $P=210$ it sends $23$ to $187=11\cdot17$ and $41$ to $169=13^2$. These are permitted composites. Even the question of an asymptotically small relative imbalance needs specified windows with enough primes. For a fixed $D$, suppose the counts in both classes up to $t$ equal a common main term $M(t)$ with absolute errors bounded by $e(t)$. In $(a,b]$ the imbalance is at most $2(e(a)+e(b))$ by subtraction. If $e(a)+e(b)=o(M(b)-M(a))$ and the main increment is positive, the ratio of counts tends to one. This is a conditional transfer for moving intervals. A small global error may be large relative to a short increment. ∎

### PARK.THM007 · How close can the boundary return to a divisor intersection? {#PARK.THM007}

The zero positions of a collection $S$ of prime rows occur every $D_S=\prod_{r\in S}r$ steps. Take the next prime $q$ after the cutoff $p$. Neither $q$ nor $q^2$ is itself a zero on an old row. Nearness has two distinct regimes, even when it means just one step.

**Fixed intersection.** For any prescribed, nonempty finite set $S$ of primes there are infinitely many stages at which **both** $q-1$ and $q^2-1$ are multiples of $D_S$. In particular the number of simultaneous old rows agreeing one step before the boundary can be arbitrarily large.

**Positive fraction.** Fix an integer radius $B\ge0$. At stage $q$ and exponent $j=1$ or $2$, the number of old rows $r<q$ with some multiple of $r$ within $B$ of $q^j$ is at most

$$
 (2B+1)\log_2(q^j+B),\qquad q>B .
$$

This is a vanishing fraction of the old rows by the prime number theorem. The bound even permits different shifts on different rows.

**Proof.** For the first assertion set $D=D_S>1$. Let $\Phi_D$ be the monic polynomial whose roots are the complex roots of unity of exact order $D$. Grouping roots by order gives $x^D-1=\prod_{e\mid D}\Phi_e(x)$. Induction by monic long division gives integer coefficients. Evaluating at 0 gives $\Phi_D(0)=1$ for $D>1$, starting from $\Phi_1(x)=x-1$.

Given any finite exclusion list of primes, choose a large positive integer $t$ divisible by $D$ and every prime on the list. Then $\Phi_D(t)>1$ and is congruent to 1 modulo each of these primes and every divisor prime of $D$. Let $q$ divide $\Phi_D(t)$, with $q$ prime. The order of $t$ modulo $q$ divides $D$. A proper order $e$ would give a common root of $\Phi_D$ and $x^e-1$ modulo $q$. Both occur as disjoint factors in $x^D-1$, which has no repeated roots there because $q\nmid D$ and its derivative is $Dx^{D-1}$. Thus the order is $D$, which divides $q-1$ by the finite group law. This supplies arbitrarily large primes $q\equiv1\bmod D$ and hence the simultaneous returns.

For the second assertion, at each shift $a$ with $|a|\le B$ the product of the distinct primes dividing the positive integer $q^j+a$ is at most $q^j+B$. Each factor is at least 2. Add the resulting bounds on the number of factors over all $2B+1$ shifts. ∎

Thus even a recurrent alignment with an increasing collection of divisors need not involve an appreciable share of the prime rows. A claim about persistence in a neighbourhood must specify its radius, the number of axes and whether their offsets must agree.

The [two-boundary calculation](#SCOPE.THM001) distinguishes a common offset from two separate ones and computes the joint limiting share for fixed positive radii.

## The price of disturbing a divisor tile

Let $N=\prod_{r\in\mathcal P}r$ for distinct primes. Regard time $m$ as a point of the cyclic block $B_N$ and write $s(m)$ for the label it receives in $G=\prod_r\mathbb Z/r\mathbb Z$. An **arrangement** is a bijection. The canonical one is $s_0(m)=([m]_r)_r$. Every arrangement gives the same uniform distribution on the full block. By assigning labels arbitrarily, one can empty any $L$-site window of an eligible set $E$ whenever $L\le N-\#E$. The cost depends on what else must be preserved.

For $S\subseteq\mathcal P$ put $D_S=\prod_{r\in S}r$. The tile $J_S(a)$ consists of $D_S$ successive sites starting at $a$. We count **marked starts**, even when a full turn has the same underlying set for every start. Let $L_S(a,x)$ be the number of visits to a particular $S$-label $x$ on this tile. The total parking bill is

$$
 \mathcal B=\sum_S\sum_{a\bmod N}\sum_x |L_S(a,x)-1|.
$$

The canonical arrangement has zero bill since a complete $D_S$-turn hits every $S$-label. For a product test $E=\prod_r E_r$ define a second bill. A tile sees membership in $E_S=\prod_{r\in S}E_r$ on just the selected axes. Write $T_S(a)$ for this count and put

$$
 \mathcal B_E=\sum_S\sum_{a\bmod N}|T_S(a)-\#E_S|.
$$

These absolute values are taken **after** adding the contributions on a tile. The second bill can miss compensating movements visible in the first.

### PARK.THM003 · What a zero bill means {#PARK.THM003}

1. $\mathcal B=0$ exactly when $s_r(m)=\phi_r([m]_r)$ for a permutation $\phi_r$ of each residue alphabet.
2. $\mathcal B_E=0$ exactly when for each $r$ there is an $F_r$ of size $\#E_r$ such that $\mathbf1_{E_r}(s_r(m))=\mathbf1_{F_r}([m]_r)$ everywhere.
3. The Peano law $s(m+1)=s(m)+\mathbf1$ holds exactly for translations of the canonical arrangement. If every $E_r$ is nonempty and proper, the only such translation preserving **which individual sites** pass $E$ is the identity.

**Proof.** In a singleton tile of length $r$, slide the start from $a$ to $a+1$. The departing and arriving labels must agree if both histograms are identical. Thus $s_r(a+r)=s_r(a)$. Each period contains all labels once, giving the permutation. For a zero product bill the same subtraction gives periodicity of the **membership bit** with exactly $\#E_r$ successes per period. Conversely, in either case CRT counts each selected residue tuple once on any $D_S$ successive sites. This proves both converses.

Iterating the Peano law gives $s(m)=s(0)+s_0(m)$. For labelled membership to be preserved the translation must stabilise $E$, hence each $E_r$ by projection. A nonzero translation modulo a prime generates the full group. A nonempty proper subset cannot be invariant under it. ∎

**Why the label condition matters.** A translate can move an empty interval onto a designated start with both bills zero. More generally, each choice of the $F_r$ in part 2 is realised by coordinate permutations taking $F_r$ to $E_r$. The freedom to move one forbidden pair to another pair of different separation can alter window counts even when every projected tile is paid for.

### PARK.LEM002 · Raw changes and net cost {#PARK.LEM002}

A site lies in $D_S$ tiles at scale $S$. Change its label on a nonempty set $H$ of axes. Exactly the scales meeting $H$ detect a change of projected label. Thus a single replacement makes

$$
 2\sum_{S\cap H\ne\varnothing}D_S
 =2\left(\prod_{r\in\mathcal P}(1+r)-\prod_{r\notin H}(1+r)\right)
$$

individual histogram updates, one loss and one gain per affected tile. The identity follows by expanding the two products. A replacement alone generally destroys bijectivity. For a move from a successful point to a failed one the analogous raw product count omits the factor two and takes $H$ to be the failed axes.

**Exact cancellation for a swap.** Swap two labels in the canonical arrangement at cyclic distance $t\le N/2$. On each scale detecting an altered label, the contribution to $\mathcal B$ is exactly

$$
 4\min(t,D_S,N-D_S).
$$

Indeed the two sets of starts covering the two positions are arcs of size $D_S$. A start covering both gives no change. If $D_S\le N/2$, the symmetric difference has size $2\min(t,D_S)$ by comparing the two arcs. For $D_S>N/2$ apply the same argument to the complementary arcs. Every surviving start has two unit changes. The contribution to $\mathcal B_E$ is half this amount when the two projected membership bits differ, and zero otherwise. ∎

On the wheel of 30, swap the labels at 11 and 12. Every prime axis changes. For the twin-centre test below, 11 fails all three local tests and 12 passes all three. The six nonempty proper axis subsets each contribute four to the histogram bill and two to the product bill. The full turn contributes zero, giving totals 24 and 12. Adding the two raw prices would miss that cancellation.

### PARK.THM004 · A stability bound from singleton tiles {#PARK.THM004}

Let $I$ be any $L$ consecutive sites, $1\le L\le N$. For each prime $r$ write

$$
 b_r=\sum_{a\bmod N}|T_{\{r\}}(a)-\#E_r|,\qquad
 b^{\mathrm{full}}_r=\sum_{a\bmod N}\sum_x|L_{\{r\}}(a,x)-1|.
$$

Let $M(L)$ be the minimum hit count on $I$ among **all** product tests with prescribed local sizes $\#E_r$. The minimum is independent of the start since translating all local sets is permitted. For any arrangement, with $C_E(s,I)=\#\{m\in I:s(m)\in E\}$, one has

$$
 \boxed{M(L)-C_E(s,I)\le
 \sum_{r\in\mathcal P}\left\lceil L/r\right\rceil b_r
 \le \frac12\sum_{r\in\mathcal P}\left\lceil L/r\right\rceil b^{\mathrm{full}}_r.}
$$

**Proof.** Write $v(m)=\mathbf1_{E_r}(s_r(m))$ and $t(a)=T_{\{r\}}(a)$. Each sliding difference $t(a+1)-t(a)$ equals $v(a+r)-v(a)$. Subtract the same constant $\#E_r$ from both counts and sum absolute values. Thus

$$
 \sum_{a\bmod N}|v(a+r)-v(a)|\le 2 b_r .
$$

On any residue class modulo $r$, successive $r$-steps run through a cycle of length $N/r$. A nonconstant binary record on this cycle has at least two transitions. At most $b_r$ classes are nonconstant.

There are exactly $(N/r)\#E_r$ ones globally because the labels form a bijection. Hence at most $\#E_r$ classes are constantly one, and at most $r-\#E_r$ constantly zero. Keep the constant classes and assign values on the nonconstant classes to form a periodic bit with exactly $\#E_r$ ones per turn. The number of positions where the old bit and this periodic bit can differ on $I$ is at most $\lceil L/r\rceil b_r$. The product can change only where some bit changes. Summing bounds the difference from a genuine product test, whose count is at least $M(L)$.

Finally the discrepancies of all labels on a single tile sum to zero. The absolute discrepancy on any subset of labels is at most half the sum of their absolute discrepancies over the whole alphabet. Summing proves the second inequality. ∎

**In plain English.** Zero cost permits different choices of local residues. A positive deficit even against their *best possible evacuation* forces a measurable loss of periodicity. The bound is one-sided. When $M(L)=0$, a void may be possible at zero cost. No positive lower bound on program length follows from a positive bill. The swap of 11 and 12, for example, has a fixed short description.

**A second test for boundary pressure.** Divide $L=hD_S+s$. On the $h$ consecutive complete tiles of this particular decomposition, the sum of deviations from $\#E_S$ equals

$$
 C_{E_S}(s_{\mathrm{arr}},I)-h\#E_S-C_{E_S}(s_{\mathrm{arr}},I_{\mathrm{end}}),
$$

where $s_{\mathrm{arr}}$ denotes the arrangement and $I_{\mathrm{end}}$ the last $s$ sites. Its absolute value is bounded by the bill at scale $S$. This tests a proposed explanation by the edge without treating a complete-tile change as an edge effect. If $D_S\mid D_T$, then $[L]_{D_T}\equiv[L]_{D_S}\pmod{D_S}$. Both the lengths and the starting phases of the edges must come from the same interval. At $D_S>L$ the entire interval belongs to the edge, so this test alone cannot preclude a void.

## Twin centres as a test of the bills

### PARK.PROP002 · From a complete wheel to the physical interval {#PARK.PROP002}

Let $p\ge5$ be prime and $P=p\#$. The strict twin-centre test requires

$$
 c\equiv0\pmod6,\qquad
 c\not\equiv\pm1\pmod r\quad(5\le r\le p,\ r\text{ prime}).
$$

It is exactly the joint permission test on $c-1,c+1$. The full inventory and density are

$$
 A_p=\prod_{5\le r\le p}(r-2),\qquad
 d_p=\frac{A_p}{P}=\frac16\prod_{5\le r\le p}(1-2/r),
$$

with products over primes. On $[0,p^2)$ the mean over translated origins is $H_p=p^2d_p$. At the next prime $q$,

$$
 \frac{A_q}{A_p}=q-2,\qquad
 \frac{d_q}{d_p}=1-\frac2q,\qquad
 \frac{H_q}{H_p}=\frac{q(q-2)}{p^2}>1.
$$

These follow by multiplying the local sizes and using $q\ge p+2$. The growing quantity is a mean over all placements. For $p=5,7,11,13,17,19,23,29$ these means to three decimal places are $2.500,3.500,7.071,8.357,12.610,14.093,18.856,27.910$. The origin 0 itself passes the congruences but represents the pair $(-1,1)$.

For the physical count use

$$
 I_p=[p+2,p^2),\qquad L_p=p^2-p-2.
$$

Both neighbours then lie in $(p,p^2]$. Every prime there passes all tests and each composite has a prime divisor at most $p$. Thus the number of successes on $I_p$ is exactly the number of twin-prime pairs with both endpoints in that range. Subtracting one from each centre gives the starts in [CH25.PROP002](#CH25.PROP002). Conversely among strict centres in $[0,p^2)$ only zero lies outside this physical interval. Indeed any positive passing centre is a positive multiple of six, so $c-1>1$ and avoiding the small primes forces $c-1>p$.

The permitted multiples $c=6k$ reduce the remaining tests to $k\not\equiv\pm6^{-1}\pmod r$. The count of multiples of 6 in $I_p$ is

$$
 H_6=\left\lfloor\frac{p^2-1}6\right\rfloor-
      \left\lfloor\frac{p+1}6\right\rfloor .
$$

The reference mean with these two axes fixed is $6H_6d_p$. With all axes translated it is $L_pd_p$. For $p=7$ the physical centres are $12,18,30,42$. The three means $H_p,6H_6d_p,L_pd_p$ are respectively $7/2,3,20/7$. They answer three different questions.

**Count before comparing.** At $p=13$ we have $P=30030$, $A_p=1485$ and $d_p=9/182$. The [nominal cut](#chart-pivot-nominal) $[0,169)$ has ten strict centres including zero. The physical cut $[15,169)$ contains precisely
$$
 18,\ 30,\ 42,\ 60,\ 72,\ 102,\ 108,\ 138,\ 150 .
$$
Each centre certifies a pair. The three averages can be reproduced without moving any of these nine centres.

| Observation | Mass under comparison | Mean |
| --- | ---: | ---: |
| Translate the nominal cut | 169 places | $117/14$ |
| Translate the physical cut | 154 places | $99/13$ |
| Freeze the tests at two and three on the physical cut | 26 multiples of six | $54/7$ |

The first two use density $9/182$ and the third uses conditional density $6\cdot9/182$. The [experiment through nineteen](#WIDE.EX001) changes the sampling law in another way by assigning weights to individual integers. ∎

### PARK.THM005 · Computing the two zero-cost minima {#PARK.THM005}

For the strict test, let $M(L)$ denote the zero-bill minimum of PARK.THM004. Let $M_{\mathrm{tr}}(L)$ denote the minimum over Peano translations. Put $H=\lfloor L/6\rfloor$. Compute on $[0,H)$, starting with this entire set. For each prime $r$ from 5 through $p$ erase two distinct residue classes modulo $r$.

- For $M(L)$ allow any pair.
- For $M_{\mathrm{tr}}(L)$ allow the pairs $\{v-6^{-1},v+6^{-1}\}\bmod r$ for any $v\bmod r$.

Branch over the allowable choices, retain every distinct resulting set and take the smallest final cardinality. This gives the two minima exactly.

**Proof.** For the axes 2 and 3, independent one-class choices select one class modulo 6. At least $H$ such positions occur, and an appropriate choice gives exactly $H$. Write the selected positions in order as $c_0+6k$. A longer list cannot lower the optimum because restricting to its first $H$ retains the same admissible family of tests. Each remaining prime sees a bijection of local residues in the parameter $k$. Free pairs therefore give all pairs. Translated physical tests have the indicated separations, and every combination of their centres is attained together with the desired class modulo 6 by CRT. Induction on the processed primes shows that the retained sets are exactly the possible surviving subsets of indices. Equal sets admit identical further choices, so duplicate removal is exact. ∎

| $p$ | $L_p$ | $H$ | $M(L_p)$ | $M_{\mathrm{tr}}(L_p)$ | Physical count |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 18 | 3 | 1 | 1 | 2 |
| 7 | 40 | 6 | 1 | 1 | 4 |
| 11 | 108 | 18 | 2 | 4 | 7 |
| 13 | 154 | 25 | 1 | 3 | 9 |

At $p=11$ even the cheapest independent relabelling leaves two centres. Keeping the Peano law forces at least four. These finite minima do not establish growth or even strict positivity for unbounded $p$. At the physical phase the infinite twin-prime assertion is equivalent to positive counts for unbounded prime cutoffs. For the forward implication take a twin pair with lower endpoint $\ell$ and a prime $p$ between $\ell/2$ and $\ell$ by Bertrand's postulate. For large $\ell$ this gives $p^2\ge\ell+2$. The reverse implication follows from the rising lower endpoint. For a route to the forward implication without a prime-gap input, use the larger window $[2,q^2)$ of PARK.THM002 and choose $q=\ell$.

The [conditional mean](#SCOPE.THM003) still grows after freezing a small common set of prime axes. The [actual change](#SCOPE.PROP001) instead counts whole pairs entering and leaving the two ends of the interval. Even when all the product tests agree, a [labelled-site comparison](#SCOPE.THM004) can detect exchanges across that boundary.

## Discrepancy blowout charts for the masks

Each entry specifies the obstruction under discussion. A lower bound in a row measures a necessary cost **if** the obstruction occurs. A dash in the logarithm column denotes exact arithmetic, with no logarithmic multiplier.

| Problem | Window | Density | Log term | Required budget | Implied discrepancy |
| --- | --- | --- | --- | --- | --- |
| [Missing constellation permission](#PARK.LEM001) | $L$ sites | $d_{\mathcal H}(D)>0$ | — | $L<D$ and all $L$ edge sites barred | $Ld_{\mathcal H}(D)$ |
| [Interior of a unit gap $h$](#PARK.THM001) | $h-1$ sites | $\varphi(D)/D$ | — | Interior must be covered by primes of $D$ while endpoints survive | $(h-1)\varphi(D)/D$ |
| [Failure of strict support growth](#PARK.THM001) | $q$ copies of one old maximum | One left deletion per $q$ | — | Would require zero left deletions, impossible | Shortfall of one compulsory deletion |
| [Composite passing the mask](#PARK.THM002) | $[2,X)$ | $\varphi(P)/P$ permission | — | At least two factors $\ge q$, so $X>q^2$ | At least one excess permission over the surviving prime count |
| [Semiprime excess](#PARK.THM006) | $[q^2,q^3)$ | Prime density $\sim1/\log(q^3)$ | $\log(q^3)$ | Two factors $\ge q$ per false positive | $\sim(\log2)q^3/\log(q^3)$ extra permissions |
| [Repeated alignment](#PARK.THM007) | One shift of $q$ and $q^2$ | $1/D_S$ at a uniform site | $\log D_S$ | $D_S\mid q-1$ at shift $-1$ | $1-1/D_S$ excess at each hit, recurrent for fixed $S$ |
| [Many rows near a boundary](#PARK.THM007) | $2B+1$ sites | $1/r$ per row | $\log_2(q^j+B)$ | Each distinct hit row at a fixed site costs at least one bit of factor size | Any positive fraction of old rows exceeds the budget eventually |
| [Permission mirror imbalance](#PARK.PROP001) | Any $L$ | $1/D$ per class | — | Only the final arc can differ | At most one count |
| [Certified mirror imbalance](#PARK.PROP001) | Within $[2,q^2)$ | $\varphi(P)/(P\varphi(D))$ per class | — | An imbalance $b$ requires at least $\lvert b\rvert$ unmatched edge sites | $\lvert b\rvert$ counts at the full mask |
| [Moving prime mirror test](#PARK.PROP001) | $(a,b]$ | Common main increment $m=M(b)-M(a)>0$ per class | — | A class void requires $e(a)+e(b)\ge m$ | $m$ counts, conditional on the reference |

For the gap interior in the second row, $h-1$ consecutive barred sites require $\sum_{r\mid D,\ r\ {\mathrm{prime}}}\lceil(h-1)/r\rceil\ge h-1$ by the union bound. The condition alone need not suffice. The support row refers to a contradiction under the actual prime refinement, independently of any stochastic model.

| Problem | Window | Density | Log term | Required budget | Implied discrepancy |
| --- | --- | --- | --- | --- | --- |
| [Moving all eligible labels out](#PARK.THM003) | $L\le N$ | $d=\#E/N$ | — | At least $L$ forbidden labels in the block, sufficient for arbitrary permutations | $Ld$ |
| [Swapping labels at distance $t$](#PARK.LEM002) | Tiles of length $D_S$ | $1/D_S$ per label | — | $2\min(t,D_S,N-D_S)$ starts changed on a detecting scale | Twice that many unit histogram changes |
| [Emptying a product test](#PARK.THM004) | $L\le N$ | $d=\prod_r(\#E_r/r)$ | — | $\sum_r\lceil L/r\rceil b_r\ge M(L)$ | $Ld$ from Haar, $M(L)$ from best relabelling |
| [Zero-bill twin evacuation](#PARK.THM005) | $L_p$ | $d_p$ | — | Requires $M(L_p)=0$, or $M_{\mathrm{tr}}(L_p)=0$ under Peano | $L_pd_p$ |
| [Physical twin-prime void](#PARK.PROP002) | $[p+2,p^2)$ | $d_p$ | — | $2\pi(p)-1$ fixed forbidden residues must cover all sites | $L_pd_p$, or $6H_6d_p$ with 2 and 3 fixed |

A positive budget need not grow with the number of primes. Conversely a positive *mean* need not force a hit at a chosen start. The next step is to bound what a collection of forbidden residues can do when the test, the phase and the window are all specified.
