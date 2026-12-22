# Which prime divisors must appear?

A prime index can play two different roles. In an auxiliary sieve it labels a clock such as $2^q-1$. In a factor search it labels an integer $N_p$ whose prime divisors must be found. A position left open by the first experiment still has to pass an actual divisibility test.

For a positive integer $N>1$ put $R=\lfloor\sqrt N\rfloor$. A list of primes through $R$ that contains every prime divisor in range decides compositeness by testing divisibility. The endpoint matters. The seventh Pell number is $169=13^2$. For a candidate class $\ell=hk+\epsilon$ with $h>2$, $\epsilon=\pm1$ and $k\ge1$, the final admissible index is $\lfloor(R-\epsilon)/h\rfloor$. A smaller upper limit can lose the only witness.

In the translation experiment below keep the lists fixed and replace every target $N$ by $N+t$ using **one** uniform residue $t$ modulo the product of all distinct trial primes. Write $\lambda=\sum_{\ell}1/\ell$ on an individual list. The expected number of hits is $\lambda$, by counting residues. At zero, a requirement of $k$ distinct hits forces count excess at least $k-\lambda$. A matching requires different primes for all requested hits, including those on different rows.

## Two related sequences on the same list of indices

### WIT.PROP001 · Two coprime factors at a doubled prime index {#WIT.PROP001}

Fix an integer $a\ge1$ and use the recurrence $S_{n+2}=aS_{n+1}+S_n$ with initial pairs $(0,1)$ for $U$ and $(2,a)$ for $V$. Put $D=a^2+4$. For primes $p>\max(5,D)$ define
$$
 A_p=U_p,\qquad C_p=V_p/a .
$$
All these integers, including both entries of any one pair, are pairwise coprime. For a prime divisor $\ell$ of either one, let $\alpha,\beta$ be the two roots of $X^2-aX-1$ over a splitting field modulo $\ell$. The roots are distinct and nonzero. We have the following tests.

| Target | Order of $\alpha/\beta$ | Required classes |
|---|---|---|
| $A_p$ | $p$ | $\ell\equiv1\bmod4$ and $\ell\equiv\pm1\bmod 2p$, with plus precisely for split roots |
| $C_p$ | $2p$ | $\ell\equiv1\bmod 2p$ and split roots |

Conversely, for $\ell\nmid 2aD$, the exact order in each line is sufficient for divisibility. Splitting alone is a cheaper preliminary test.

**Proof.** The addition identity in [TARIFF.PROP003](#TARIFF.PROP003) holds for every $a$ by the same recurrence. Consecutive terms are coprime by backward substitution, so Euclidean reduction in the addition identity gives strong divisibility for $U$. The root formulas give $U_{2n}=U_n V_n$ and
$$
 V_n^2-DU_n^2=4(-1)^n.
$$
Modulo $a^2$ the even $V_{2j}$ equal 2 and the odd $V_{2j+1}$ equal $(2j+1)a$ by induction. In fact $V_{2j+1}/a\equiv 2j+1\bmod a^2$, by successively adding $V_{2j}$ to the preceding odd quotient. Thus $C_p$ is integral and coprime to $a$. Also $U_p\equiv1\bmod a$. If $a$ is even both targets are odd by these reductions. If $a$ is odd both recurrences modulo two have period three and vanish exactly at multiples of three. The displayed identity now gives $\gcd(A_p,C_p)=1$. At distinct prime indices $p,r$,
$$
 \gcd(A_p C_p,A_r C_r)=\gcd(U_{2p},U_{2r})/a=U_2/a=1 .
$$
For an odd prime dividing $D$ the repeated root $a/2$ gives $U_p=p(a/2)^{p-1}$ modulo that prime, by the recurrence. This is nonzero. The displayed identity excludes such a divisor of $V_p$ too.

The formulas $U_p=(\alpha^p-\beta^p)/(\alpha-\beta)$ and $V_p=\alpha^p+\beta^p$ prove the order tests. The ratio is neither $1$ nor $-1$. Frobenius fixes the ratio for split roots and inverts it otherwise. At a divisor of $C_p$, the relation $DU_p^2=4$ modulo $\ell$ forces splitting. At a divisor of $U_{2j+1}=U_{j+1}^2+U_j^2$, consecutive coprime terms give a square root of $-1$. These facts give all the classes in the table. $\square$

The factor $a$ can really matter. For $a=2$ the companion terms $V_5=82$ and $V_7=478$ share two. Their quotients are $41$ and $239$. At index seven the two targets are $169$ and $239$. The prime $13$ in the first list has the negative sign modulo $14$.

For comparison, [Mersenne trials](#CH25.PROP018) use the order of $2$ itself. Every **prime** divisor of $M_p=2^p-1$ at an odd prime index is $1\bmod 2p$. Multiplication then gives this class for every positive divisor, even though Euler's totient at a composite divisor need not equal that divisor minus one. For instance $M_{11}=23\cdot89$ has totient $1936$. On the other hand $79$ passes both the progression and [the extra filter](#CH25.LEM026) at index $13$ and leaves remainder $54$ on dividing $8191$. Eligibility is strictly weaker than a hit.

### WIT.THM001 · The joint cost of Fibonacci and Lucas witnesses {#WIT.THM001}

Take $a=1$ or $2$, $X\ge\max(5,D)$ and both targets at each prime $X<p\le2X$. There are $m$ such indices. Through each inclusive square root use all primes in the classes of the preceding table, omitting divisors of $2aD$. For $a=1$ the targets are Fibonacci and companion Lucas numbers. For $a=2$ they are Pell numbers and the companion quotients.

At zero all $2m$ targets are composite exactly when there is a matching of one hit per target. The matching probability under the single translation satisfies
$$
 \boxed{\quad -\log_2\Pr(\text{matching})
 =2\sum_{X<p\le2X}\log_2\frac{2p}{\log p}+o(m)
 \ \sim\ \frac{2X}{\log2} .\quad}
$$
The companion Lucas sequence can also have prime values at composite indices. Its power-of-two indices have the separate test in [TARIFF.THM008](#TARIFF.THM008).

**Proof.** For $a=1$ splitting is equivalent to $\ell\equiv\pm1\bmod5$, and for $a=2$ to $\ell\equiv\pm1\bmod8$, by [CH25.LEM026](#CH25.LEM026). In the first case each list consists of four classes modulo $20p$. In the second each consists of two classes modulo $8p$. Indeed the first target always imposes $1\bmod4$ and assigns a sign modulo $p$ to each remaining class. The companion assigns the positive sign to every split class. Both targets have logarithm comparable with $p$ by the real root formulas. The reciprocal progression argument of [CH25.THM020](#CH25.THM020) therefore gives
$$
 \lambda_{A,p}\sim\lambda_{C,p}\sim \frac{\log p}{2p}
$$
uniformly on the block. The matching bound of [CH25.THM021](#CH25.THM021) gives the upper probability bound $\prod_p\lambda_{A,p}\lambda_{C,p}$ and the equivalence at zero by [WIT.PROP001](#WIT.PROP001).

For the lower bound first discard primes up to $X^5$. Their weight per target is $O(\log\log X/X)$ by [the early-prime estimate](#CH25.LEM027). Next discard primes shared with any **different index**. For a fixed $p,r$ the shared primes occupy at most four reduced classes modulo $2pr$. In each class and dyadic interval $Y<\ell\le2Y$, $Y\ge X^5$, there are $O(Y/(pr\log Y))$ primes. Apply [CH25.LEM002](#CH25.LEM002) to the $O(Y/(pr))$ progression positions with one taboo per prime up to a small fixed power of the number of positions, omitting divisors of $2pr$. The omitted Mertens factors are bounded and $\log(Y/(pr))\gg\log Y$. Summing through $\exp(O(X))$ costs $O(\log X/(pr))$ in reciprocal weight. Summing over $r$ costs $O(1/X)$.

At the same index the two lists can overlap substantially. Remove primes dividing $A_p-C_p$. The difference is nonzero because $V_p=aU_p+2U_{p-1}$. Its logarithmic size is $O(X)$, so above $X^5$ this removes weight $O(X^{-4})$. Every remaining shared prime now makes two **incompatible** requests on the one translation.

Within an index choose one prime for each target, keeping the choices distinct. Writing $\lambda'_A,\lambda'_C$ for the remaining means, the sum of pair probabilities is at least $\lambda'_A\lambda'_C-X^{-5}\lambda'_A$, by dropping the diagonal. For each pair require in addition that all other primes miss both targets. Independence on unused primes costs a factor at least $1-\lambda'_A-\lambda'_C$. The two chosen primes cannot cross-hit, so these events for different pairs are disjoint. Thus each index supplies a matching with probability at least $(1-o(1))\lambda_{A,p}\lambda_{C,p}$. Different indices now have disjoint prime sets. Multiply and take logarithms to get the formula, using the prime number theorem for the last equivalent. $\square$

## An elliptic sequence with compulsory witnesses

Use the curve and point
$$
 E:\ y^2=x^3-576x,\qquad P=(25,35).
$$
Write $O$ for the identity. For a finite rational point $R$ write $x(R)=A/B^2$ in lowest terms with $B>0$. Indeed at a prime where $x$ has negative valuation the cubic term dominates, so $2v(y)=3v(x)$. Put $B_n(R)=B(nR)$ when $nR$ is finite and $N_n=B_n(P)$. We use the usual chord and tangent group law on nonsingular cubics. All height and prime estimates needed for this particular sequence are proved below.

### WIT.PROP002 · Four coprime factors from one point {#WIT.PROP002}

The four rational points
$$
 Q_1=(-12,-72),\quad Q_2=(-8,64),\quad
 Q_3=(48,-288),\quad Q_4=(72,576)
$$
all double to $P$. The point $P$ has infinite order. For every $n>1$ coprime to six,
$$
 \boxed{N_n=\prod_{j=1}^4 B_n(Q_j)}
$$
with pairwise coprime factors, **at least three greater than one**. For distinct primes $p,r>3$ the integers $N_p,N_r$ are coprime too. Thus every prime-index term past three is composite. These assertions concern the denominator sequence for this point and model.

**Reduction at a prime.** For $\ell>3$ the three roots $0,24,-24$ are distinct modulo $\ell$, so reduction gives a nonsingular cubic. Reduce a rational point with nonintegral $x$ to $O$. Then
$$
 \ell\mid N_n\quad\Longleftrightarrow\quad
 \operatorname{ord}(\overline P)\mid n
$$
for finite $nP$. Here order is in the group of the reduced curve. In particular a prime divisor of $N_p$ at a prime index has order exactly $p$, since $P$ is integral.

For clarity, reduction of a multiple of an integral point $S=(u,v)$ follows directly by adding $S$ repeatedly. At distinct reduced abscissae the chord formula reduces as written. For a coincident abscissa use the two expressions for the slope
$$
 \frac{y-v}{x-u}=\frac{x^2+ux+u^2-576}{y+v}
$$
where defined, and the tangent formula at $S$. At equal reduced points with $2v$ a unit the second expression gives the reduced tangent. At opposite points the slope has negative valuation or the sum is $O$. When both reduce to a point of order two, the numerator on the right is a unit by nonsingularity, with the same conclusion. If $(x,y)$ reduces to $O$, take $t=-x/y$, of positive valuation. Then $t^{-2}=x-576/x$, so $x=t^{-2}+O(t^2)$ and the slope is $-t^{-1}-ut-vt^2+O(t^3)$. Here $O(t^j)$ means valuation at least $jv_\ell(t)$. The new coordinates reduce to $(u,v)$ since they are $u+2vt+O(t^2)$ and $v+O(t)$. This proves the reduction rule for all the integral starting points used here.

At 2 and 3 we need only $S=P$. Modulo two the reduction is $(1,1)$, where the right numerator above is odd and $2v=0$ in the residue field. The reductions thus alternate between this point and $O$. Modulo three the successive reductions are $(1,2),(1,1),O$ and repeat, by the same formulas. Thus $N_n$ has no factor two or three for the stated indices.

Modulo five $P$ has order two and modulo eleven it has order three, by doubling. Were its rational order finite it would be even. Its cyclic group would contain a point of order two, one of $(0,0),(\pm24,0)$. Each stays nonidentity modulo eleven, impossible in a reduced cyclic group of order three. This proves infinitude of the order.

**Factorization.** Doubling verifies $2Q_j=P$ and uses
$$
 x(2R)=\frac{(x^2+576)^2}{4x(x^2-576)} .
$$
Substitution of $x=A/B^2$ shows $B(R)\mid B(2R)$ since the cleared numerator $(A^2+576B^4)^2$ is a unit at every prime of $B$. At odd primes of $B$ the valuation of the denominator root is unchanged, as the remaining denominator factors $4A(A^2-576B^4)$ are units there.

Fixing one of the four halves, its differences from the others and itself give precisely the four points killed by doubling. These differences remain distinct at every $\ell>3$ by the explicit roots. If $\ell\mid N_n$, the four reductions of $nQ_j$ are killed by doubling and distinct since $n$ is odd. Exactly one is $O$. The valuation calculation proves the product with no repeated prime between factors. Distinct prime indices have disjoint support by the order test.

**Nontrivial factors.** For each $Q_j$ the square class of $x(nQ_j)$ at odd $n$ equals that of $x(Q_j)$. Indeed intersect the chord or tangent through $kQ_j,Q_j$ with the cubic and evaluate the monic intersection polynomial at zero. The product of its three root abscissae is the square of the line's intercept. No multiple involved is torsion. Induction gives the square class assertion.

Thus $x(nQ_1)$ and $x(nQ_2)$ stay negative. The only possible negative integral abscissae of nontorsion points are $-12,-8$, checked by testing $-23\le x\le-1$ for a square $x^3-576x$. Their square classes differ, and repetition of either starting abscissa would give $nQ_j=\pm Q_j$. Hence both denominators exceed one.

The last two points differ by $(24,0)$. Translation by that point gives, at odd $n$,
$$
 (x(nQ_3)-24)(x(nQ_4)-24)=1152 .
$$
Both abscissae exceed 24 since their square classes are positive and they are nontorsion. If both were integral, $x(nQ_3)=24+d$ with $d\mid1152$, $d>0$, would be three times a square. Testing $d=2^i3^j$ with $0\le i\le7$, $0\le j\le2$ leaves $27,48$. The former has $27^3-576\cdot27=4131$, between consecutive squares. The latter repeats the initial abscissa. This proves the third nontrivial factor. $\square$

At $p=5$ the four factors, computed by repeated addition of the four halves, are
$$
 40573,\quad44897,\quad52487,\quad23183 .
$$
Their product is $2216541307731009701$. The first factor is $13\cdot3121$. In particular the divisor $13$ is neither $1$ nor $-1$ modulo five. An elliptic denominator cannot simply inherit the signed progression test for Fibonacci numbers.

### WIT.THM002 · Quadratic denominator growth with a bounded exceptional count {#WIT.THM002}

There is a constant $\gamma>0$ such that at $n>1$ coprime to six,
$$
 \frac{3\gamma}{8}n^2-O(1)\le\log N_n
 \le\frac{\gamma}{2}n^2+O(1).
$$
Every factor in [WIT.PROP002](#WIT.PROP002) is at most $\exp(\gamma n^2/8+O(1))$, hence below $\sqrt{N_n}$ for all sufficiently large $n$. On $X<n\le2X$ all four factors exceed one except on $O(1)$ indices. For **any** subset $\mathcal Q$ of primes $3<q\le X$,
$$
 \boxed{\quad \sum_{q\in\mathcal Q}\log N_q
 =\frac{\gamma}{2}\sum_{q\in\mathcal Q}q^2+O(X^2).\quad}
$$
For the full set the log of the product is therefore asymptotic to $\gamma X^3/(6\log X)$ by partial summation of the prime number theorem. The error for a sparse subset can exceed the main term.

**An elementary height calculation.** Set $h(R)=\log\max(|A|,B^2)$. Uniformly for nontorsion rational points,
$$
 |h(2R)-4h(R)|\le C .
$$
Indeed the two homogeneous forms at $(A,B^2)$ in the duplication formula are $(A^2+576B^4)^2$ and $4AB^2(A^2-576B^4)$. As forms in $(A,B^2)$ they have degree four and no common projective zero, even over the complex numbers. On the compact real unit square boundary in the maximum norm, the maximum absolute value of the two forms is bounded above and bounded away from zero. The numerical common divisor is bounded too. In either affine chart the two polynomials are coprime over the rationals. A polynomial Bézout identity after clearing denominators and homogenizing expresses a fixed nonzero integer times a power of the chosen chart coordinate in their ideal. Use both coordinates and $\gcd(A,B^2)=1$.

It follows by summing a geometric tail that
$$
 g(R)=\lim_{k\to\infty}4^{-k}h(2^k R)
      =h(R)+O(1),\qquad g(2R)=4g(R).
$$
This is positive. If zero, all doubles have bounded height although distinct up to sign, impossible since bounded numerator and denominator allow only finitely many rational points.

To see $g(nR)=n^2g(R)$ we need only the upper addition inequality. For distinct abscissae $x,u$ of two points $R,S$, the abscissae of $R\pm S$ are the roots of
$$
 (x-u)^2 Z^2-2(x+u)(xu-576) Z+(xu+576)^2=0 ,
$$
by the chord formulas. Clear denominators in bidegree $(2,2)$. The coefficients have size at most $C'\exp(2h(R)+2h(S))$. An integral quadratic with rational roots factors as an integer times their primitive linear factors by Gauss's lemma. The product of the two root heights before taking logs is at most twice the largest absolute coefficient. For two roots both of magnitude at most one or both of magnitude at least one use the leading or constant coefficient. For one of each, the larger absolute root is at most one plus the absolute sum of the roots. Thus
$$
 h(R+S)+h(R-S)\le2h(R)+2h(S)+O(1).
$$
Apply this to $2^k nR,2^k R$ for $n\ge2$ and pass to the limit after division by $4^k$. The sequence $g(nR)-n^2g(R)$ has nonincreasing first differences and vanishes at every power of two. It must vanish everywhere, since a negative first difference would prevent later returns to zero.

Take $\gamma=g(P)$. Then $g(Q_j)=\gamma/4$. For each of these points $S$,
$$
 2\log B_n(S)=n^2g(S)-\log\max(1,|x(nS)|)+O(1).
$$
For odd $n$ the two negative abscissae are bounded in magnitude by 24. At least one positive abscissa is at most $24+\sqrt{1152}$ by the product formula for the two translates. The four-factor identity proves both growth bounds.

**Counting the large real abscissae.** For fixed $S$ among the five points put $w_n=\log\max(1,|x(nS)|)$. If $w_n,w_m\ge t>\log 48$ and $m\ne n$, both abscissae $x,u$ are positive. The quadratic above has two positive roots. The smaller is at least their product divided by their sum, hence at least
$$
 \frac{(xu+576)^2}{2(x+u)(xu-576)}\ge\frac{\min(x,u)}4 .
$$
In particular $g(S)(n-m)^2+O(1)\ge t-\log4$. For sufficiently large $t$ there are at most $O(1+X/\sqrt t)$ such indices up to $X$, by spacing. Also $w_n=O(X^2)$ there. Integrating the count over $t$ gives $\sum_{n\le X} w_n=O(X^2)$. Use $S=P$ for the subset estimate. If a half-point denominator is one at $X<n\le2X$, the corresponding $w_n$ is at least $\gamma X^2/4-O(1)$, allowing only $O(1)$ such indices for each half. $\square$

## Locating the elliptic witnesses

### WIT.LEM001 · A progression and a Gaussian norm {#WIT.LEM001}

Let $p>3$ be prime. Use Gaussian integers $z=s+it$ with $\operatorname{N}(z)=s^2+t^2$. Take
$$
 \pi_p=\begin{cases}
 p,&p\equiv3\bmod4,\\
 \text{any Gaussian integer of norm }p,&p\equiv1\bmod4 .
 \end{cases}
 \qquad w_p=\operatorname{N}(\pi_p).
$$
Every prime divisor $\ell$ of $N_p$ belongs to one of the following two lists before imposing the square-root cutoff.
$$
 \begin{array}{ll}
 \ell\equiv3\bmod4:& \ell\equiv-1\bmod 4p,\\
 \ell\equiv1\bmod4:& \ell=\operatorname{N}(2\pi_p z-1)
 \quad\text{for some }z\in\mathbb Z[i]\setminus\{0\}.
 \end{array}
$$
In the second list $\ell\ge(2\sqrt{w_p}-1)^2$. In particular for $p\equiv3\bmod4$ this gives a quadratic lower bound on that whole list. The necessary test has a finite search through $R$ since $2\sqrt{w_p}|z|\le\sqrt R+1$.

**Proof.** By [WIT.PROP002](#WIT.PROP002), $\overline P$ has order $p$ modulo $\ell>3$. Together with the four rational points killed by doubling this gives $4p\mid\#E(\mathbb F_\ell)$. Write $\phi$ for the quadratic character, extended by zero. Counting ordinates gives
$$
 \#E(\mathbb F_\ell)=\ell+1+\sum_x\phi(x)\phi(x^2-576).
$$
For $\ell\equiv3\bmod4$ the summands cancel in pairs at $x,-x$.

For $\ell\equiv1\bmod4$ choose a character $\chi$ of order four on the cyclic multiplicative group, also extended by zero. The sum of $\phi(x)$ over $x^2=t$ is $\chi(t)+\overline{\chi(t)}$. Changing $t$ to $576u$ therefore gives
$$
 \#E(\mathbb F_\ell)=\ell+1+J+\overline J,\qquad
 J=\chi(576)\phi(-576)\sum_u\chi(u)\phi(1-u).
$$
Here $J$ is a Gaussian integer of norm $\ell$. To check the norm, let $G(\psi)=\sum_x\psi(x)e^{2\pi i x/\ell}$ for a nontrivial multiplicative character. In $|G(\psi)|^2$ put $x=vy$ with $y\ne0$. The inner sum over $y$ is $\ell-1$ for $v=1$ and $-1$ otherwise, giving $\ell$ by character orthogonality. In $G(\chi)G(\phi)$ group terms by $x+y$. The zero group vanishes since $\chi\phi$ is nontrivial. Scaling the others by $x+y$ gives $G(\chi\phi)\sum_u\chi(u)\phi(1-u)$, proving the norm formula.

Thus $4p\mid\operatorname{N}(1+J)$, so both coordinates of $1+J$ are even. For $p\equiv3\bmod4$, $-1$ is a nonsquare modulo $p$, forcing both coordinates divisible by $p$. For $p\equiv1\bmod4$ the same character calculation at $p$ supplies a Gaussian integer of norm $p$. Gaussian integers admit Euclidean division by rounding both coordinates. Thus $\pi_p$ is prime by its prime norm and divides $1+J$ or $1+\overline J$. Conjugate $J$ if necessary. In either case $2\pi_p$ divides $1+J$ after that choice, proving the representation. The reverse triangle inequality proves the lower bound. $\square$

### WIT.LEM002 · The cost of the norm restriction {#WIT.LEM002}

Count each rational prime only once. For $y\ge2$,
$$
 \boxed{\quad\sum_{\substack{\ell\le y\\\ell\text{ on the norm list}}}
 \frac1\ell\ll\frac{1+\log\log(3y)}{w_p}.\quad}
$$
Moreover, choose **one** prime divisor $r_p$ of each $N_p$, with omissions allowed. Uniformly in the choices,
$$
 \sum_{p>Y}\frac1{r_p}\ll\frac{\log\log Y}{\log Y}
 \quad(Y\text{ sufficiently large}).
$$
Thus the [criterion for arbitrary progression steps](#RATE.THM001) applies to these pairwise coprime clocks with bounded proper accessible menus.

**One norm.** Write $\pi_p=a+ib$, $w=w_p$. In a dyadic shell $H\le\max(|s|,|t|)<2H$, $H\ge1$, the norm has order $wH^2$. We bound the number of prime values by $O(H^2/\log(2H))$. For fixed $t$ use
$$
 w\operatorname{N}(2\pi_p(s+it)-1)
 =(2ws-a)^2+(2wt+b)^2 .
$$
For each prime $r\equiv1\bmod4$, $r\nmid w$, this has two roots in $s$ unless $2wt+b=0\bmod r$, when there is one. Test the interval $|s|<2H$ up to $x=H^\eta$ for a sufficiently small fixed $\eta>0$ using [CH25.LEM002](#CH25.LEM002) with cap two. Every prime value in the shell exceeds $x$ for large $H$. The product of $1-2/r$ over the tested primes is $O(1/\log x)$, since $\sum_{r\le x,\ r\equiv1\bmod4}1/r=\tfrac12\log\log x+O(1)$ by partial summation of the fixed-modulus prime estimate of [CH21.PROP007](#CH21.PROP007). Omitting the single prime dividing $w$ changes the bound by a bounded factor.

The exceptional factors cost at most $\prod_{r\mid 2wt+b}(1+1/(r-2))$ over tested primes. This product has bounded mean over $|t|<2H$, including a possible zero of the integer expression. Indeed expand over squarefree products $d$ of tested primes. The mean of their divisibility indicators is $O(1/d+1/H)$ by CRT. The $1/d$ terms give a convergent product and the $1/H$ terms cost at most $O((\log x)^2/H)$ by Mertens' estimate. This proves the shell count. Summing its reciprocal weight $O(1/(w\log(2H)))$ over dyadic shells up to $O(\sqrt y)$ proves the first assertion.

**Two norms.** For the tail bound, [RATE.LEM001](#RATE.LEM001) handles the primes $r_p\equiv-1\bmod4p$. Norms at $p\equiv3\bmod4$ contribute $O(1/Y)$ by [WIT.LEM001](#WIT.LEM001). For $X<p\le2X$ with $p\equiv1\bmod4$, write each selected norm as
$$
 p=a^2+b^2,\qquad r_p=\operatorname{N}(2z(a+ib)-1).
$$
The second quantity is comparable with $X\operatorname{N}(z)$. Taking $\max(|\Re z|,|\Im z|)>\log X$ costs $O(1/\log^2 X)$ in the block, even counting $X$ indices.

Fix any remaining $z\ne0$. We count possible pairs $(a,b)$ in the box $|a|,|b|\le\sqrt{2X}$. Modulo a prime $r\equiv1\bmod4$ not dividing $\operatorname{N}(z)$, choose $i_r^2=-1$ and put $z_\pm=\Re z\pm i_r\Im z$. For both norms to be prime we must avoid, at small $r$, the four equations
$$
 a\pm i_r b=0,\qquad a\pm i_r b=(2z_\pm)^{-1}.
$$
For each slope the two forbidden values differ. Intersections across the two slopes affect at most four residues of $b$. Outside them there are four forbidden values of $a$. Test up to $x=X^\eta$ with $\eta$ decreased if needed for [CH25.LEM002](#CH25.LEM002) with cap four. Both prime norms sought exceed $x$. The product with all four prohibitions has order $(\log x)^{-2}$ before omissions. Omitting primes dividing $\operatorname{N}(z)$ costs at most
$$
 C\prod_{\substack{r\mid\operatorname{N}(z)\\r\equiv1\bmod4}}(1-4/r)^{-1}
 \ll (\log(3\operatorname{N}(z)))^4 ,
$$
by expanding the logarithm and Mertens' estimate, absorbing $r=5$ into the constant.

For clarity, the remaining correction at a bad residue of $b$ is at most $1+4/(r-4)$. On expanding the product its $d$th indicator has mean $O(4^{\omega(d)}(1/d+1/\sqrt X))$ for squarefree $d$ by CRT, where $\omega(d)$ counts its distinct prime factors. The reciprocal terms give $\prod_r(1+16/(r(r-4)))=O(1)$ over the tested primes. The other terms give at most $O((\log x)^{16}/\sqrt X)$. This proves the bound
$$
 \#\{(a,b)\}\ll X\frac{(\log(3\operatorname{N}(z)))^4}{(\log X)^2}.
$$
For each dyadic shell of $z$ the sum of $1/\operatorname{N}(z)$ is bounded by counting lattice points in a square. Thus the small $z$ contribution to the block is $O((\log\log X)^5/(\log X)^2)$.

One can remove four powers of $\log\log X$ here. In each shell $H\le\max(|\Re z|,|\Im z|)<2H$, the omitted-prime product has bounded mean. To see this, write $z=s+it$. For a squarefree $d$ made of primes $r\equiv1\bmod4$, at most $2^{\omega(d)}$ residues of $s\bmod d$ solve $s^2+t^2=0\bmod d$ for fixed $t$. Expand only over primes through $8H^2$, which include every divisor prime in question. Averaging over the enclosing box, the same computation gives a convergent product from $2^{\omega(d)}/d$ and $O((\log(3H))^8/H)$ from the endpoint errors. This bounds the mean uniformly. We may therefore sum the omitted-prime product divided by $\operatorname{N}(z)$ at cost $O(1)$ per shell. The block contribution is $O(\log\log X/(\log X)^2)$. Sum over $X=2^jY$ to obtain the asserted tail. $\square$

### WIT.THM003 · Pricing three or four actual divisors {#WIT.THM003}

Give $N_p$ the two prime lists of [WIT.LEM001](#WIT.LEM001) through $R_p=\lfloor\sqrt{N_p}\rfloor$, with no repetitions. Put
$$
 k_p=\#\{j:B_p(Q_j)>1\},\qquad
 \lambda_p=\sum_{\ell\text{ on either list}}\frac1\ell .
$$
For all sufficiently large $p$ there are at least $k_p$ different actual hits, where $k_p\ge3$. The reference means satisfy
$$
 \lambda_p\asymp\frac{\log p}p,\qquad
 \lambda_p\sim\frac{\log p}p\quad(p\equiv3\bmod4).
$$
For any nonempty collection $\mathcal B$ of $m$ prime indices in $(X,2X]$, require $k_p$ hits on each row with **all** the primes distinct. Let $E_{\mathcal B}$ denote this event under the common translation. Uniformly as $X$ grows,
$$
 -\log_2\Pr(E_{\mathcal B})
 =\sum_{p\in\mathcal B}
   \left(k_p\log_2(1/\lambda_p)+\log_2(k_p!)\right)+o(m).
$$
For the entire prime block this is asymptotic to $4X/\log2$ bits. The event actually holds at zero. The large price is compatible with a deterministic identity forcing the event.

**Actual hits and the first moment.** By [WIT.THM002](#WIT.THM002), for sufficiently large $p$ each nonunit half-point denominator supplies a divisor in range, with all witnesses distinct by [WIT.PROP002](#WIT.PROP002). Also $\log R_p\asymp p^2$. The progression $-1\bmod4p$ contributes asymptotically $\log p/p$. Indeed above $\exp(p^\delta)$ for fixed $0<\delta<1$, [CH25.THM020](#CH25.THM020) gives
$$
 \frac{(2-\delta)\log p+O(1)}{2(p-1)}+O_\delta(p^{-5}) .
$$
Below that point [CH25.LEM027](#CH25.LEM027) bounds the contribution by $O((1+\delta\log p)/p)$. Let $\delta$ decrease to zero after $p$ grows. The norm list contributes $O(\log p/w_p)$ by [WIT.LEM002](#WIT.LEM002). This gives both estimates without requiring an asymptotic formula for primes represented by a translated Gaussian lattice.

**Primes belonging to a single row.** Discard primes through $X^6$. The same bounds give a loss $O(\log\log X/X)$ per row. For distinct $p,r$ in the block the two progression lists can only meet in $-1\bmod4pr$, costing $O(\log X/(pr))$ above $X^6$ by the dyadic sieve in [WIT.THM001](#WIT.THM001), now summed through $\exp(O(X^2))$. A progression list and a norm list are disjoint modulo four.

For two norm lists any representations of the same prime differ by conjugation and a Gaussian unit, by unique factorization. Hence in one fixed orientation the Gaussian integer of norm $\ell$ lies in one of a bounded number of classes modulo $\pi_p\pi_r$ or $\pi_p\overline{\pi_r}$. Indeed it equals $-1$ modulo $\pi_p$ and a unit modulo one of the two second factors, which are coprime to $\pi_p$. Each class has the form $c+\Pi z$ with $\operatorname{N}(\Pi)=w_pw_r\le16X^4$.

On $Y<\ell\le2Y$, $Y\ge X^6$, enclose the possible $z$ in a translated square of side comparable with $H=\sqrt{Y/(w_pw_r)}$. The number of primes is $O(H^2/\log H)$. To verify the sieve step, write $\Pi=a+ib$, $w=\operatorname{N}(\Pi)$ and $\overline\Pi c=u+iv$. Then
$$
 w\operatorname{N}(c+\Pi(s+it))=(ws+u)^2+(wt+v)^2 .
$$
The one-norm proof of [WIT.LEM002](#WIT.LEM002) applies in this square, omitting at most two primes dividing $w$. Each exceptional condition still specifies one residue of $t$, independently of the starting point. Since $\log H\gg\log Y$, the reciprocal cost summed over these dyadic intervals is $O(\log X/(w_pw_r))$. Summing both types of overlaps over $r$ costs $O(1/X)$ per row. We retain disjoint prime sets of means $\lambda'_p=(1-o(1))\lambda_p$ uniformly.

**Matching.** For the upper probability bound count all assignments of distinct primes. As in [CH25.THM021](#CH25.THM021), each assignment has probability the product of its reciprocal primes. Dropping distinctness in the ordered sum and dividing by $\prod_p k_p!$ gives $\prod_p\lambda_p^{k_p}/k_p!$.

For a lower bound use only retained primes. Within a row the sum over ordered distinct choices is $(1-o(1))(\lambda'_p)^{k_p}$, since the fraction of weight lost to repeated choices is at most $\binom{k_p}{2}X^{-6}/\lambda'_p$. Require all other retained primes in that row to miss, costing a factor at least $1-\lambda'_p$. After division by $k_p!$ the events are disjoint. Multiply the resulting probabilities over the independent retained sets. Taking logarithms proves the formula. Finally $k_p=4$ on all but $O(1)$ indices by [WIT.THM002](#WIT.THM002). The prime number theorem gives the full-block equivalent. $\square$

## The same point used as a clock

### WIT.COR001 · From an averaged height to a discrepancy chart {#WIT.COR001}

Now take the denominators $m_q=N_q$ for primes $3<q\le p/2$ as clocks. Write $c=\gamma/2$, $j=2$ and $W=\log X\asymp p^2$ in [the fluctuation experiment](#fluctuations). For example take $X=\lfloor\sqrt{N_p}\rfloor$. On a progression let frozen axes pass and put one accessible prohibition on each unfrozen axis. Here $P_*=W^{1/3}/(\log W)^{2/3}$ denotes the scale called $P$ there.

* At **every** nonzero step, proper menus of any fixed cap have a positive uniform density floor. With free reductions and positions the [linear gap rate](#RATE.COR001) applies.
* If $\log(2|b|)=o(W)$, then $\log K(X)\sim B_1 P_*$. For almost all lengths through $X$ the two square means over starts are asymptotic to $dK(X)/6$ and $dK(X)/2$. For the maximum individual count error $E(X)$ over starts and lengths, the lower and upper limits of $\log E(X)/P_*$ lie between $B_1/2$ and $B_1$.
* Under $\log|b|\le\lambda W$ the minimum and upper bound in [NOISE.THM002](#NOISE.THM002) apply with this $c$. Attainment of its upper constant by this particular sequence would require further information about the divisors of $N_q$.

**Proof.** Coprimality is [WIT.PROP002](#WIT.PROP002), and [WIT.LEM002](#WIT.LEM002) supplies the summable reciprocal tail. The subtlety is the size of the terms. The [height estimate](#WIT.THM002) gives
$$
 a_q=\log m_q\asymp q^2,\qquad
 \sum_{3<q\le T}|a_q-cq^2|\ll T^2
$$
over primes. Indeed the positive errors are individually bounded, and the total signed error is $O(T^2)$. This suffices without a pointwise equivalent.

Set $Y=(W\log W)^{1/3}$, so $P_*Y^2=W$. On $q\le AY$ for fixed $A$, replacing $a_q/Y^2$ by $c(q/Y)^2$ in a sum of any fixed Lipschitz function changes that sum by $O_A(1)=o(P_*)$. This applies to the log product, tilted mean and variance in [the prime-index counting argument](#CUT.COR001) after scaling each cost by $Y^2$. The tails beyond $AY$ divided by $P_*$ tend uniformly to zero as $A$ increases, by $a_q\asymp q^2$ and the exponentially decreasing bounds on unit strips in $q/Y$. The tilt and concentration proof thus gives the same log count. The small-step comparison only uses coprimality and the lower growth bound. The [band argument](#NOISE.LEM002) needs, in addition, many costs in a small fixed interval of positive multiples of $Y^2$, which follows from both growth bounds. Now [NOISE.THM001](#NOISE.THM001) and [NOISE.COR001](#NOISE.COR001) give the two coefficients. Apply [the two inequalities for the maximum](#CUT.THM005) using the uniform floor and $\log(1+R)=O(\log p)$.

For the larger step budget, sort by actual size. For fixed $s>0$ the set $a_q\le cs^2Y^2$ differs from $q\le sY$ on $o(P_*)$ indices. Indeed all affected indices are within some $AY$ by the lower growth bound. Outside $[(s-\epsilon)Y,(s+\epsilon)Y]$ each error in membership costs at least a fixed positive multiple of $Y^2$, so there are $O_{s,\epsilon}(1)$ by the absolute sum. The strip itself has $O(\epsilon P_*)$ indices for fixed small $\epsilon$ and large $Y$ by the prime number theorem. Let $\epsilon$ decrease to zero. Each changed entry costs $O_s(Y^2)$, so the complete prefix through that log size costs $(cs^3+o(1))W$. Bracket the affordable prefix with $s$ just below and above $(\lambda/c)^{1/3}$ when $\lambda>0$. This gives the same limiting tilted sums on the remaining tail. The finite rank and convexity arguments are unchanged. At $\lambda=0$ no deletion occurs. $\square$

The auxiliary parameter can range through the same number of sites as the actual trial list before filtering. The compulsory witnesses above depend on the four rational halves. Neither square mean provides that factorization.

## Discrepancy blowout charts for prime witnesses

| Problem | Window | Reference | Log term | Budget | Required change |
|---|---|---|---|---|---|
| [Can a strict cutoff decide Pell compositeness?](#chart-wit-endpoint) | $U_7=169$ | Primes below 13 | Counting only | One divisor needed | Zero hits below 13 |
| [Does an eligible Mersenne prime trial suffice?](#chart-wit-mersenne) | $M_{13}=8191$ | Filtered trial 79 | None | Divisibility required | Remainder 54 |
| [Coprimality after doubling an index](#chart-wit-normal) | Fixed recurrence parameter $a$ | $p>\max(5,a^2+4)$ prime | Counting only | Divide companion by $a$ | No shared prime across either target |
| [Distinguishing first and companion divisors](#chart-wit-order) | Prime $\ell\nmid2aD$ | Root ratio | None | Exact order | $p$ and $2p$ respectively |
| [Joint Fibonacci and Lucas hits](#chart-wit-paired) | $X<p\le2X$ | One shift, two lists | $\lambda\sim\log p/(2p)$ | Two distinct hits per index | Matching price $\sim2X/\log2$ bits |
| [Joint Pell and companion hits](#chart-wit-pell) | $X<p\le2X$ | One shift, companion divided by two | $\lambda\sim\log p/(2p)$ | Two distinct hits per index | Matching price $\sim2X/\log2$ bits |
| [Denominator at a multiple of $(25,35)$](#chart-wit-four) | $n>1$ coprime to six | $y^2=x^3-576x$ | None | Four rational halves | At least three coprime nonunit factors |
| [Can elliptic trials use just two signs?](#chart-wit-not-signed) | $p=5$ | Signed classes modulo five | Counting only | Retain every divisor | Prime 13 would be lost |
| [Growth of actual denominator clocks](#chart-wit-growth) | $n>1$ coprime to six | Height coefficient $\gamma$ | Natural logs | Three bounded real abscissae | $\log N_n\ge3\gamma n^2/8-O(1)$ |
| [Product over prime labels](#chart-wit-period) | $3<q\le X$ | Full original clocks | Natural logs | Coprime factors | $\log\prod N_q\sim\gamma X^3/(6\log X)$ |
| [Missing fourth half-point factor](#chart-wit-exception) | $X<n\le2X$ coprime to six | Distinct rational multiples | Height growth | A unit denominator | At most $O(1)$ exceptional indices |
| [Position of elliptic prime witnesses](#chart-wit-norm) | $p>3$ prime | Primes through $\sqrt{N_p}$ | None | Keep all divisors in range | $-1\bmod4p$ or a Gaussian norm |
| [Cost of the norm list](#chart-wit-shell) | Primes through $y$ | Reciprocal weight | $1+\log\log(3y)$ | Gaussian modulus norm $w_p$ | Weight $O((1+\log\log(3y))/w_p)$ |
| [Uniform choice of one prime factor](#chart-wit-tail) | Prime indices $p>Y$ | Any $r_p\mid N_p$ prime | Natural logs | Omissions allowed | $\sum1/r_p\ll\log\log Y/\log Y$ |
| [Required elliptic divisor count](#chart-wit-hits) | Large prime $p$ | $\lambda_p\asymp\log p/p$ | Natural logs | $k_p$ nonunit factors | Count excess $\ge k_p-\lambda_p$ |
| [Cost of all compulsory elliptic hits](#chart-wit-price) | $X<p\le2X$ | Single translation | Bits | Three or four distinct hits per row | Matching price $\sim4X/\log2$ bits |
| [Denominator gaps](#chart-wit-gap) | Free reductions, first $n$ clocks | Strict infimum $\eta$ | None | Fixed cap $U$ | $G_n/n\to U/\eta$ |
| [Averaged height](#chart-wit-average) | Products through $X$ | $\log X\asymp p^2$ | $\log(2\lvert b\rvert)=o(W)$ | Singleton masks | $\log K\sim B_1 P_*$ |
| [Elliptic square means](#chart-wit-squares) | Typical $L\le X$ | Uniform start | Same | Same | $dK/6$ and $dK/2$ |
| [Elliptic peak](#chart-wit-peak) | Maximum through $X$ | Individual errors | Same | Same | Log rate between $B_1/2$ and $B_1$ |
| [Step budget on denominators](#chart-wit-step) | $\log X\asymp p^2$ | Uniform lengths and starts | $\lambda W$ | Singleton masks | Log rates from $B_-$ to at most $B_+$ |
