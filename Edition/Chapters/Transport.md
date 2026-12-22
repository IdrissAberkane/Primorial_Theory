# The cost of finite exchangeability

At 49 the strict list of primes below the square root still ends at five. At 50 the seven enters. If we see a change, how much came from seven, and how much came from moving the integer? FINOGA lets us perform the two experiments separately.

Look first at a [perfect mirror](#FINOGA.THM001). On the block of length 30 take the two sites 1 and 29. Their residues modulo five are 1 and 4. Ask whether the residue lies in the first half of the circle. Read **both sites in random order**. The answers are yes–no or no–yes, equally often. Swapping the two answers preserves every probability, yet after the first answer we know the second with certainty.

A mixture of independent repetitions with a fixed but unknown yes probability $t$ would give agreement probability at least $1/2$. Allowing signed weights makes the description exact. Use weight $2$ at $t=1/2$ and weight $-1/2$ at each endpoint. The two constant words then have weight zero and the two other words have weight $1/2$ each.

This is why the word **defect** needs an object. The mirror is exact. The two observations are exchangeable. What fails is extension to arbitrarily many exchangeable observations. We will measure the cost of describing the finite law by independent repetitions, then follow that cost across prime additions.

## FTR.LEM001 · Coherent prices and a canonical signed law

Suppose that $m$ binary answers have a joint law invariant under permutations of their positions. Let $P_h$ denote the probability of exactly $h$ yeses. Every word with $h$ yeses has probability $P_h/\binom mh$. On independent repetitions with parameter $t$, the count probabilities are

$$
 B_{m,h}(t)=\binom mh t^h(1-t)^{m-h}.
$$

Write a polynomial of degree at most $m$ uniquely as $f=\sum_h a_h B_{m,h}$. Define $L_P(f)=\sum_h a_h P_h$. This prices the payoff $a_h$ on seeing count $h$. The polynomials are a basis since their lowest nonzero powers are distinct. A signed measure $\sigma$ on $[0,1]$ represents the answer law precisely when $\int f\,d\sigma=L_P(f)$ for all these polynomials.

**What is conserved.** All representing measures have total mass one and the same moments through $m$. Their negative masses can differ. The intrinsic minimum of the negative mass, written $\nu_m^-(P)$, is

$$
 \boxed{\quad \nu_m^-(P)=\frac{\|L_P\|_m-1}{2},\qquad
 \|L\|_m=\max_{\deg f\le m,\ \|f\|_\infty\le1}|L(f)|.\quad}
$$

The supremum norm is on $[0,1]$. Write $\tau_m(P)=\|L_P\|_m$. The same norm on a difference of two functionals gives the least total absolute mass representing that difference. Forgetting positions restricts the functional to lower degree, so this norm contracts under forgetting.

**Proof.** Fix distinct nodes $u_0,\ldots,u_m$ in $[0,1]$. The cardinal polynomials $\ell_i(t)=\prod_{j\ne i}(t-u_j)/(u_i-u_j)$ interpolate every $f$ in the space. The weights $L_P(\ell_i)$ therefore give an exact signed law on the nodes. We use $u_i=(1+\cos(i\pi/m))/2$ for $m\ge1$ throughout. This fixes a canonical choice. At degree zero use the node $1/2$.

For the minimum, consider the convex hull of all vectors $\pm(B_{m,h}(t))_{h=0}^m$. It spans the space by interpolation and contains a neighbourhood of zero by symmetry. It is compact since any convex combination can be reduced to at most $m+2$ points. Indeed a longer list admits an affine dependence, along which we can adjust the weights until one vanishes. The smallest dilation of the hull containing a given vector $v$ gives a finite signed representation with that total absolute mass or less. A separating hyperplane for every strictly smaller positive dilation gives a linear test bounded by one on the original hull that exceeds the smaller scale at $v$. These tests are exactly the polynomials in the displayed maximum. Conversely integration against any representing measure bounds the maximum by its total absolute mass. This proves equality, including zero by inspection. For a law of total mass one, subtracting one and halving gives the negative mass. A marginal count payoff has the same iid expectation polynomial on the larger experiment, which proves contraction. $\square$

**Coherence.** An observer may buy or sell tickets for any real payoff on the finite words. [Absence of a sure loss](#CH23.LEM009) requires a probability law on those words. Negative interpolation weights are never the prices of observable events. For example a polynomial bounded by one under every iid model can have some count payoffs much larger than one. Its observed price above one refutes that class of models while remaining coherent. A positive representing measure exists exactly when $\nu_m^-=0$. Such a measure gives exchangeability at all lengths by sampling $t$ once. Conversely an infinite extension supplies a positive measure by the [binary representation argument](#CH23.LEM009).

**Partial exchangeability.** If the observations come in named groups, require invariance under independent permutations *within* groups. Then products of the count polynomials, with one parameter per group, give the same interpolation and convex hull proofs. A common menu of primes specifies which positions can be compared. A law on the observations must still justify the permutations. In the following experiment we ensure them by drawing the names in uniformly random order.

## FTR.THM001 · The exact cost of a complete row

Read all $k\ge1$ positions of a fixed binary row in uniformly random order. If the row has $h$ yeses, denote its functional by $L_{k,h}$. Then

$$
 \boxed{\quad C_{k,h}=\|L_{k,h}\|_k
   =\binom{2k}{2h}\Big/\binom kh .\quad}
$$

The canonical measure is the unique minimizer. For partial exchangeability with fixed group counts $h_i$ in groups of sizes $k_i$, the minimum total absolute mass is $\prod_i C_{k_i,h_i}$. The logarithms of these costs add.

**Proof.** Let $T_j(\cos\theta)=\cos(j\theta)$, a polynomial by the cosine recurrence. Expanding the real part of $(\sqrt t+i\sqrt{1-t})^{2k}$ gives

$$
 T_k(2t-1)=\sum_{h=0}^k(-1)^{k-h} C_{k,h} B_{k,h}(t).
$$

Thus the bounded polynomial on the left certifies the lower bound. To see equality, expand the numerator of $\ell_i$ by writing each factor as $(1-u_j)t-u_j(1-t)$. All terms contributing to index $h$ have sign $(-1)^{k-h}$ or vanish. The denominator has sign $(-1)^i$. Hence the interpolation weights for count $h$ have signs $(-1)^{k-h+i}$ wherever nonzero. The values of the test at the nodes are $(-1)^i$, so the absolute value of its integral equals the sum of absolute weights. Equality requires support where the test has modulus one, namely these same nodes. Interpolation there is unique.

Within each fixed count vector the product permutation group is transitive. Its uniform law is the product of the uniform arrangement laws. Multiplying the attaining measures and the bounded tests gives matching upper and lower bounds. $\square$

The quotient of successive costs is $(2k-2h-1)/(2h+1)$. The highest cost occurs at the most balanced counts. For an all-yes row the cost is one. The mirror pair at the opening has cost three. Thus the negative mass can be largest precisely when the observed first answer is fair.

## FTR.THM002 · How many readings can look independent?

Let $\alpha=h/k$ and reveal only the first $m\le k$ entries of the random ordering. Use $P^{(m)}$ for their law. For $1/4\le\alpha\le3/4$ there is an absolute $c>0$ such that

$$
 \nu_m^-(P^{(m)})\asymp \frac{m^2}{k}
 \qquad(2\le m\le c\sqrt k).
$$

Consequently the minimum negative mass tends to zero precisely when $m=o(\sqrt k)$ as $k\to\infty$ in this range of $\alpha$. Yet the total variation distance of the **observed words** from iid words of parameter $\alpha$ tends to zero throughout $m=o(k)$. These statements compare different tests. The signed norm bounds the polynomial on the iid parameter interval. Word distance bounds the actual payoffs on every word.

**The polynomial estimate.** Define the Bernstein operator

$$
 (\mathcal B_k f)(x)=\mathbb E f(Y),\qquad kY\sim\operatorname{Binomial}(k,x).
$$

It preserves the space of polynomials of degree at most $m$ by expansion of moments into products of at most $m$ distinct bits. On this space,

$$
 \|I-\mathcal B_k\|\le A m^2/k
$$

for an absolute $A$, using the supremum norm. Here are details. For $\|f\|_\infty\le1$ let $g(s)=f((1+\cos s)/2)$. This trigonometric polynomial of degree at most $m$ satisfies $|g(s+iu)|\le e^{m|u|}$ for real $s,u$. Indeed with $w=e^{i(s+iu)}$, multiplication by $w^m$ gives an ordinary polynomial bounded by one on the unit circle, so the maximum principle applies inside. Outside use the symmetry $w\leftrightarrow1/w$. Cauchy's estimates on a circle of radius $1/m$ bound $|g''(s)|$ by $2em^2$. Since $g'$ vanishes at both ends of $[0,\pi]$, dividing $g'$ by $\sin s$ bounds $|f'|$ by $O(m^2)$. A second differentiation gives $x(1-x)|f''(x)|\ll m^2$.

In the Taylor integral about $x$, a point $u=x+s(Y-x)$ satisfies $u(1-u)\ge(1-s)x(1-x)$ by concavity. The factor $1-s$ cancels the Taylor weight. The linear term averages to zero and $\mathbb E(Y-x)^2=x(1-x)/k$. This proves the estimate, with equality of the endpoint values automatic.

**Upper bound.** For $Am^2/k<1$ the inverse is the geometric series in $I-\mathcal B_k$. Since the coefficient at index $h$ of $\mathcal B_k f$ in degree $k$ equals $f(h/k)$, we have

$$
 L_{k,h}(f)=(\mathcal B_k^{-1}f)(\alpha),\qquad
 \|L_{k,h}\|_m\le (1-Am^2/k)^{-1}.
$$

The restriction to degree $m$ is the functional of the revealed word.

**Lower bound.** Set $r=2\lfloor m/2\rfloor$ and $f(x)=(-1)^{r/2}T_r(x-\alpha)=\cos(r\arcsin(x-\alpha))$. It is bounded by one and $f(\alpha)=1$. On $|Y-\alpha|\le1/(2r)$ we have $1-f(Y)\gg r^2(Y-\alpha)^2$ by the cosine inequality near zero. For $x=\alpha$, the second moment about $\alpha$ is at least $3/(16k)$. The fourth moment is $O(k^{-2})$ since in the fourth power of the sum of independent centred bits only a single index or pairs of repeated indices survive. The discarded part of the second moment is at most $4r^2\mathbb E(Y-\alpha)^4$. For sufficiently small $c$, this leaves $\gg1/k$ and gives

$$
 ((I-\mathcal B_k)f)(\alpha)\gg m^2/k.
$$

The inverse series after its linear term has norm $O(m^4/k^2)$, absorbed by decreasing $c$ once more. This proves the matching bound. For larger $m$ use contraction to the first $\lfloor c\sqrt k\rfloor$ positions. For a single draw the minimum negative mass is zero. Thus the threshold holds for fixed rows.

**Observed words.** For clarity, write $S_i$ for the sum after $i$ positions. The next probability is $u_i=(h-S_i)/(k-i)$. Distinct bits have covariance $-\alpha(1-\alpha)/(k-1)$ by the fixed sum, so

$$
 \mathbb E(u_i-\alpha)^2=\frac{i\alpha(1-\alpha)}{(k-1)(k-i)} .
$$

Factor the word likelihood into successive conditional probabilities. Taking the expected logarithm of its ratio to the iid likelihood sums the binary relative entropies, each bounded by $(u_i-\alpha)^2/(\alpha(1-\alpha))$ using $\log x\le x-1$. Thus the word relative entropy is at most $\sum_{i<m}i/((k-1)(k-i))$. It is at least twice the squared word distance in total variation. Indeed merging the words on each side of the likelihood comparison decreases relative entropy by convexity of $x\log x$. For the resulting binary probabilities, the second derivative in the first parameter is at least four and the minimum is zero at equality. Hence word distance is $O(m/k)$ for $m\le k/2$. $\square$

## FTR.THM003 · What survives pooling over a menu

For a fixed menu of $k$ primes, choose an integer with **any** probability law on a finite volume, then read the $k$ binary answers in random order. The hidden count $H$ can vary. The pooled functional is $\mathbb E L_{k,H}$, and its norm can be smaller than $\mathbb E C_{k,H}$ because opposite signs can cancel. Yet if *every* possible count satisfies $H=k/2+o(k)$ uniformly, the pooled law $P$ satisfies

$$
 \boxed{\quad \log \tau_k(P)= k\log 2-o(k).\quad}
$$

In this statement $\log$ is natural. The relative widths of the count bands may shrink arbitrarily slowly.

**Proof.** The possible counts lie in an interval of width $o(k)$, so there are only $o(k)$ of them. A largest atom has probability at least $1/(k+1)$ and is central. These are precisely the hypotheses of the [sparse count theorem](#WIDE.THM001). Its proof constructs a single bounded polynomial test that pays positively on every occupied row, with at most a subexponential loss relative to the separate optimal prices. The [three rows through nineteen](#WIDE.EX001) illustrate the cancellation this avoids. $\square$

**The Chinese Central Theorem.** Take consecutive primes $p,p_+$ and the strict menu

$$
 J_p=\{n:p^2<n\le p_+^2\},\qquad
 q<\sqrt n,\qquad
 X_q(n)=\mathbf1_{\{2[n]_q<q\}} .
$$

Here $[n]_q$ is the least nonnegative residue. There are $k=\pi(p)$ entries including two. The arc $[0,1/2)$ includes zero and excludes the half-turn. The [pointwise angular bound](#CH05.THM002) gives

$$
 \left|\frac{1}{k}\sum_{q\le p}X_q(n)-\frac12\right|
 \ll n^{-7/164}\log^{175/82}(2\sqrt n)
$$

uniformly on $J_p$, since including a prime at its own square changes the denominator by at most one. Hence the theorem applies under **any** prior supported there. It applies also with a single chosen integer per menu.

**Why the [short threshold](#FTR.THM002) needs a fixed count.** Take $k$ independent fair bits and condition on the count lying within $k^{7/8}$ of $k/2$. This gives a pooled exchangeable law with uniformly central support. The excluded probability $r$ is at most $2\exp(-2k^{3/4})$. Indeed the centred count has exponential moment $\cosh(s/2)^k\le\exp(ks^2/8)$, by comparing power series. Apply Markov's inequality at $s=\pm4k^{-1/8}$. For the prefix $m=\lfloor\sqrt k\rfloor$ the functional changes by at most $2r\max_h C_{m,h}=o(1)$ in norm. To see it, split the original prefix law over the retained and discarded events and apply the [fixed count bound](#FTR.THM001) to each conditional prefix. Thus its minimum negative mass tends to zero at this length even though at full length its norm is exponential. This example concerns abstract pooled rows. It makes no claim that a particular prime menu has these weights.

**Inside the Legendre window.** Keep all primes through $p$ on every row of $p<n\le p^2$ and restrict to $n\ge p\,\omega(p)$, where $\omega(p)\to\infty$ and $\omega(p)=o(p)$. This retains a fraction tending to one of the integers. The [fixed-list estimate](#CH20.COR004) gives uniform angular balance there, with adding two costing at most one vote. Hence the same exponential signed cost holds for any prior supported on this retained volume. A small probability can multiply a very large count payoff. On the [untrimmed window](#WIDE.THM002) every prior still has exponential cost, although the exponent can decrease. For uniform sampling the [integer multiplicities](#PREC.COR001) recover the full rate.

## FTR.THM004 · Adding a prime in either order

Keep the integer fixed. Append one entry $b\in\{0,1\}$ to a row of $k$ bits containing $h$ ones and randomize the order afresh. For every polynomial of degree at most $k+1$,

$$
 L_{k+1,h+b}(f)=L_{k,h}(A_{k,b}f),
 \qquad
 A_{k,b}f=f+\frac{b-t}{k+1}f'.
$$

This operator takes degree $k+1$ down to at most $k$. The old empirical law with the new name removed is unchanged. The new anonymous law includes the new name with probability $m/(k+1)$ in $m\le k$ readings. Thus its word distance from the old $m$-reading law is at most $m/(k+1)$.

**Proof.** For $f=t^j$ with $j\le k$, the price is the probability of $j$ successive ones. With probability $1-j/(k+1)$ the added entry is absent. Otherwise it must be one and the other $j-1$ must succeed in the old row. This is exactly the formula, taking the constant separately. For $j=k+1$ only $bt^k$ remains. The avoidance probability also proves the word bound by coupling random permutations.

Let $D_b=(b-t)d/dt$. The operators have commutator $D_bD_c-D_cD_b=(c-b)d/dt$. Nevertheless

$$
 A_{k,b} A_{k+1,c}=A_{k,c} A_{k+1,b}.
$$

On expansion the first-order difference $(D_b-D_c)/((k+1)(k+2))$ cancels the commutator term. Thus two additions act independently of order on these anonymous laws. The intermediate observations can distinguish the order. $\square$

**What shuttles between levels.** If the row and added bit are random, average the formula on their *joint* law. For $m\le k$ and $f$ of degree at most $m$, the difference in prices is exactly $\mathbb E L_{k,H}((b-t)f')/(k+1)$. The derivative estimate in [the short observation proof](#FTR.THM002) gives a norm bound $O(m^2/k)$ for $m\le c\sqrt k$, uniformly in the coupling. Already at one observation, for a fixed integer the change is $(b-h/k)/(k+1)$. On a CCT row to which the next prime is appended its magnitude is asymptotic to $1/(2(k+1))$, of order $\log p/p$ by [the prime count bounds](#CH05.PROP001).

## FTR.COR001 · The compulsory cost of transport

Use any sequence of exchangeable binary laws $P_j$ of lengths $j$ with every count in $j/2+o(j)$ uniformly. This includes successive strict CCT menus with any choice of prior at each level. Write $L_j$ for their functionals. We compare prefixes of the **anonymous order**. This projection forgets a random name, whereas the physical operation of removing a specified prime keeps all other names.

**Exact stationarity.** Suppose the support at length $k$ lies in $[a,b]\subseteq[1,k-1]$. If $P_k$ is the restriction of an exchangeable law of length $K\ge k$, then $K-k\le b-a$. Indeed, given any terminal count $h$ of positive price, every count from $\max(0,h-(K-k))$ to $\min(h,k)$ occurs on restriction. Neither endpoint can equal zero or $k$, so this interval has width $K-k$. Equality is possible as a support bound by taking $K=k+b-a$ and $h=b$.

**Quantitative obstruction.** Fix $\lambda>0$, set $K=\lceil(1+\lambda)k\rceil$. For the common first $k$ readings,

$$
 \boxed{\quad
 \max_{k\le j<K}\|L_{j+1}-L_j\|_k
       =2^{\,k+o(k)} .\quad}
$$

In other words, even if the menus are chosen to reduce the changes, every fixed relative stretch has a large signed displacement. No attribution of that displacement to a named prime is implied.

**Proof.** We first bound the norm of the restriction of **any** exchangeable law of length $K$. For $0<s<1$ put

$$
 \psi(s)=\tfrac12\big[(1+s)\log(1+s)+(1-s)\log(1-s)\big].
$$

Then $\|L_K\|_k\le(K+1)\exp(K\psi(k/K))$. To prove it, let $\deg f\le k$ and $\|f\|_\infty\le1$. The degree-$K$ Bernstein coefficient at index $h$ is the coefficient of $z^h$ in $(1+z)^K f(z/(1+z))$ divided by $\binom Kh$. End indices cost at most one. For an interior index use the circle $z=r e^{i\theta}$, $r=h/(K-h)$. The factor

$$
 \frac{(1+r)^K}{r^h\binom Kh}\le K+1
$$

is the reciprocal of the modal binomial probability at parameter $h/K$.

It remains to bound the maximum on this circle after dividing by $(1+r)^K$. Put $\xi=2\sqrt r\,|\sin(\theta/2)|/(1+r)$. Then $|1+z|/(1+r)=\sqrt{1-\xi^2}$. With $w=(\sqrt z+i)/(\sqrt z-i)$ or its reciprocal chosen so $|w|\ge1$, one has

$$
 \frac{z}{1+z}=\frac{2+w+w^{-1}}4,\qquad
 |w|^2=\frac{1+\xi}{1-\xi}.
$$

The unit-circle polynomial argument in [the short observation proof](#FTR.THM002) bounds $|f(z/(1+z))|$ by $|w|^k$. Thus the normalized maximum is bounded by the maximum of

$$
 (1+\xi)^{(K+k)/2}(1-\xi)^{(K-k)/2}
$$

on $[0,1]$, attained at $\xi=k/K$ by differentiation. At $z=-1$ take the continuous value of the whole polynomial. Cauchy's coefficient bound proves the assertion, including mixtures by averaging.

The function $\psi$ is strictly convex, with endpoint values $0,\log 2$, so $K\psi(k/K)\le(\log 2-c_\lambda)k$ for some fixed $c_\lambda>0$ and all large $k$. At the starting length [the pooling theorem](#FTR.THM003) gives $\|L_k\|_k=2^{k-o(k)}$. The triangle inequality gives

$$
 \sum_{j=k}^{K-1}\|L_{j+1}-L_j\|_k
 \ge \|L_k\|_k-\|L_K\|_k .
$$

Division by $K-k$ preserves the exponential rate. The reverse bound follows since any restriction to length $k$ is a mixture of fixed counts there, each costing at most $O(2^k)$ by [the complete row formula](#FTR.THM001). $\square$

A signed norm this large is possible because the polynomials bounded on the iid interval may have very large count payoffs. The total variation distance of the actual word probabilities never exceeds one.

## FTR.PROP001 · The old coordinates on the physical line

Return to two consecutive strict menu bands $J_{p_-}, J_p$, where $p_-$ is the prime before $p$. On each band choose the integer uniformly. Retain the same specified old primes on both bands, with product $d$. For a consecutive interval of length $N$ its residue vector on those primes has total variation distance

$$
 \delta(N,d)=\frac{r(d-r)}{dN},\qquad r=N\bmod d,
$$

from uniform. Indeed [CRT](#CH01.LEM001) identifies the vector with a residue modulo $d$. Euclidian division gives one extra visit on precisely $r$ classes and summing their positive deviations gives the formula.

Thus the projected laws on the two bands differ by at most

$$
 \delta(p^2-p_-^2,d)+\delta(p_+^2-p^2,d)
 \ll \min(1,d/p).
$$

For a fixed set of old primes this proves the $O_d(1/p)$ transport bound. If **all** old names are kept, the distance is eventually **one**. In fact $d=p_-\#$ eventually exceeds $p_+^2$ by [the size bounds for primorials](#CH05.PROP001). Those bounds give $\log d\gg p_-$ and bounded ratios between successive primes by comparing $\vartheta(Ax)$ and $\vartheta(x)$ for a sufficiently large constant $A$. The two disjoint intervals therefore remain disjoint modulo $d$. $\square$

## FTR.EX001 · The change at seven

On the primorial block of length $210$, compare the strict menus on $26,\ldots,49$ and $50,\ldots,121$. Project the second menu to $2,3,5$ **by name**, then shuffle the three answers. For $h=0,1,2,3$ yeses the two histograms are

$$
 (1,9,9,5)/24,\qquad (6,18,34,14)/72.
$$

These follow by counting the inequalities $2[n]_q<q$ for those three primes. In particular the variance of the old count **increases** from $11/16$ to $59/81$. The full old residue vector changes by $1/4$ in total variation, while the anonymous count changes by $5/36$. The new rows after retaining seven as well have count histogram $(3,10,25,26,8)/72$.

For the projected three-answer laws the [canonical measures](#FTR.LEM001) at $1,3/4,1/4,0$ have respective weights

$$
 (-1,8,8,-3)/12,\qquad (-20,84,20,-3)/81.
$$

They can be checked by multiplying each weight vector by the matrix of binomial probabilities $B_{3,h}(u_i)$. Their difference, new minus old, is $(-53,120,-136,69)/324$. The signs alternate, so $T_3(2t-1)$ certifies that its absolute mass $7/6$ is the **minimum** possible for a signed representation of this difference.

![At seven, count probabilities move by total variation 5/36 while the signed difference on four interpolation nodes has absolute mass 7/6.](../Figures/transport.svg)

The next two primorials separate the observations still further. In the table, the two distance columns compare the preceding and current menu bands using only the preceding names. The last column averages the minimum negative mass **before** pooling, now using the full current menu. The count histograms and exact fractions can be reproduced by the [integer checks](#transport-certificate).

| Primorial | Current integers | Old residues, TV | Old count, TV | Mean row $\nu_k^-$ |
|---|---|---|---|---|
| $210$ | $50$ to $121$ | $1/4$ | $5/36$ | $181/54$ |
| $2310$ | $122$ to $169$ | $1$ | $1/9$ | $59/8$ |
| $30030$ | $170$ to $289$ | $1$ | $19/240$ | $439/30$ |

For example, at 210 the mean row cost is obtained by weighting $(C_{4,h}-1)/2$ by the five count frequencies above. Each row has its own minimum. Averaging the rows first would permit additional cancellations. The finite table gives no monotonicity theorem.

## FTR.PROP002 · What a discrepancy bound still needs

For twins, keep one probability law on a fixed volume of centres $y$ and take the bit at $q$ to be a strike, $q\mid y^2-1$. Use an ordered list of distinct primes. The reference law is independent uniform residues on the accessible sets, with hit probabilities $\rho_i<1$. On the full block these are $1/2$ at two and $2/q$ on odd axes. On a progression use its complete accessible orbit, fixing the coordinates dividing the step. The free coordinates are independent by [CRT](#CH01.LEM001). A fixed coordinate struck everywhere makes the reference passing density zero and must be treated separately.

Let $H_0=S_0=1$, $H_{j+1}=H_j(1-\rho_{j+1})$ and let $S_j$ be the physical probability of surviving the first $j$ tests. For the count $h$ of hits so far and the next named hit $b$, put

$$
 D_j(f)=\mathbb E[(b-\rho_{j+1})L_{j,h}(f)],\qquad
 f_j(t)=(1-t)^j
$$

with the empty functional evaluating constants. The following identity transfers the signed laws to the [physical count](#FINOGA.THM002).

$$
 \boxed{\quad 1-\frac{S_k}{H_k}
       =\sum_{j=0}^{k-1}\frac{D_j(f_j)}{H_{j+1}}.\quad}
$$

In particular a void requires

$$
 1\le\sum_{j=0}^{k-1}
       \frac{\|D_j\|_j+D_j(1)}{2H_{j+1}} .
$$

**Proof.** The count coefficient of $f_j$ is one at zero and zero elsewhere. Consequently $D_j(f_j)$ is exactly the excess of the next strike on previously surviving sites over its reference share $\rho_{j+1}S_j$. Thus $S_{j+1}=(1-\rho_{j+1})S_j-D_j(f_j)$. Divide by $H_{j+1}$ and telescope. Since $|2f_j-1|\le1$, we have $2D_j(f_j)\le\|D_j\|_j+D_j(1)$. The [signed norm formula](#FTR.LEM001) identifies the numerator divided by two with the least positive mass in a signed representation of $D_j$. $\square$

**Combining the two tests.** At a free odd prime put $M_j=S_j\bar\eta_{j+1}$ using the [mean mirror defect](#FINOGA.THM001) on the actual survivors. Take $M_j=0$ after extinction. Put $B_j=(\|D_j\|_j+D_j(1))/2$. A void then requires

$$
 \sum_{j=0}^{k-1}\frac{\min(B_j,M_j)}{H_{j+1}}\ge1
$$

for any list of free odd primes. Indeed both quantities bound the **same** excess $D_j(f_j)$ from above.

Consider the six equally weighted centres $36,90,120,210,246,456$. All pass two and three. Test five, then seven. The two reference proportions left are $3/5$ and $3/7$. At five the two occupied residues have equal weights, so $M_0=3/5$ and $B_0=1/2-2/5=1/10$. The three remaining centres $90,120,210$ occupy three distinct residues at seven, giving $M_1=(1/2)(4/7)=2/7$. On the old count zero and one the signed weights at the next strike are respectively

$$
 \tfrac12(2/3-2/7)=4/21,\qquad
 \tfrac12(1-2/7)=5/14.
$$

Both weights are positive, so $B_1=23/42$. The mirror sum is $5/3$ and the signed sum of upper bounds is $13/9$. Neither clears the threshold. Taking the signed bound at five and the mirror bound at seven gives $1/6+2/3=5/6$. This proves survival. Directly, the centre 210 remains.

![The mirror and signed bounds each exceed one when used alone. Using the sharper bound at each prime gives five sixths and certifies a survivor.](../Figures/finoga-joint.svg)

On a complete Haar block every $D_j$ vanishes by independence, even though a fixed shuffled row can have high signed cost. A law supported on one all-struck row has zero minimum negative mass and no survivor. Thus a bound on negative mass alone cannot guarantee survival. The useful quantity is the joint price of the next named hit **and** the preceding count. Controlling the signed sum strictly below one on the unbounded physical Legendre windows remains [open](#chart-ftr-physical).

The FINOGA calculation keeps three facts together. A permutation makes the hidden count the orbit invariant. Its conservation forces the finite exchangeable law within that orbit. The new prime changes the predictions through its joint action with the old count. These statements also specify what information disappears when we erase the prime names.
