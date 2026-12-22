# Signed and clipped directions on the stopped twin grid

This is a second calculation for the proposals in [the prefix review](PhysicalPrefix.md#proposal-for-independent-review--where-a-large-terminal-cost-must-occur) and [the physical audit](PhysicalAudit.md#keeping-both-prime-weights). Read it with [the physical history](../Chapters/Static.md#STOP.LEM001), [the rank comparison](../Chapters/Terminal.md#TERM.LEM002) and [the direction experiment](../Chapters/Shifts.md#SHIFT.LEM001). All statements below use natural logarithms. The optional assumption on the population begins only in the second part.

## 1. Which symmetries survive a change of residue?

Write $X=z^2$, $l=\log z$, $L=2l$, $\ell=1+\log L$. Keep the $H\sim X/6$ centres $v=6k$ with both endpoints in $(z,X]$. At each test $q$ we remove the endpoints divisible by $q$. A broken pair's remaining endpoint continues in the individual count. In the notation of the book, take
$$
 f_q(a)=F_q(a)/R_q-2E_q(a)/N_q,\qquad
 C_q(a)=[f_q(a)]_+,\qquad \chi_q=\max_a f_q(a).
$$
A column $F_q(a)$ counts intact pairs meeting residue $a$ at either endpoint, just before that test. There is no double count since $q>2$. The column $E_q(a)$ counts live endpoints at the same instant. Write $G_q$ for $f_q$ or $C_q$ throughout one calculation. We read one entry $a_q$ per prime, leaving the full physical history unchanged. Use the inclusive charge stop $Q$ and the original split $x=\max(w,\lfloor z^{200/427}\rfloor)$. Call $x<q\le Q$ late. On the full list $w<q\le Q$ put $S=\sum G_q(a_q)$ and $\Xi_z=\sum\chi_q$.

At any one clock, uniform sampling gives mean zero for $f_q$ since both terms have total mass two. This finite identity does not claim that the actual histogram is constant. By STOP.LEM001 the early absolute sum for **every** selector costs $O(1)$. On the late list,
$$
 0\le C_q(a)-f_q(a)\le 2E_q(a)/N_q\ll1/q,\qquad
 0\le C_q(a)\le F_q(a)/R_q\ll l^{-3}.
$$
Thus the difference between signed and clipped totals is uniformly $O(1)$, even for a selector chosen with all the histograms in hand. A product Haar address $T$ on the tested clocks gives independent uniform digits. Its mean clipped total is $O(1)$ since the late expectation is at most $2\sum_{x<q\le z}1/q$. Earlier signed cancellation is needed here, since the reciprocal sum from $w$ alone need not stay bounded.

### A variance bound for the moving populations

Unconditionally, on these frozen physical histograms,
$$
 \sum_{x<q\le Q}\operatorname{Var}_{a\bmod q}G_q(a)
 \ll l/x.
$$
This is a statement about sampling the columns, separate from the variance across sites in [the actual filter](../Chapters/Zero.md#ZERO.THM001).

**Proof.** Use either list of endpoints. On the paired list keep both endpoints as long as the pair stays intact. The lengths $m_q$ just before $q$ are respectively $2R_q$ and $N_q$. In each list sort by reverse true exit time, breaking ties arbitrarily. Every population tested is a prefix of that same ordering. At $r<q\le2r$ on the charged tail both lengths exceed a fixed multiple of $Xl/r$ by the stop. This uses $g(q)=H\log q/q$, its monotonicity and the passage at the preceding test. At a crossing the pretest length, rather than the smaller post-test count, enters the calculation.

For a fixed set $B$ of distinct endpoints let $T_B(u)=\sum_{n\in B}\exp(2\pi i n u)$. The fractions $h/q$, $1\le h<q$, for the different test primes through $z$ are distinct and separated on the circle by at least $1/X$. On a centred interval of length $1/X$ the value of $|T_B|^2$ at the centre is bounded by its average plus the integral of the absolute derivative. Sum over the disjoint intervals and use Cauchy and orthogonality. Since all endpoints are at most $X$,
$$
 \sum_{q,h}|T_B(h/q)|^2
 \le X\|T_B\|_2^2+2\|T_B\|_2\|T_B'\|_2
 \le(1+4\pi)X\,|B|.
$$

Group the lengths into dyadic ranges $M\le m_q<2M$. For each such group split the first $2M$ positions of the sorted list into the binary interval tree, padding with empty positions as necessary. A prefix is a disjoint union of at most one node per level. Apply Cauchy to its Fourier sum, costing $O(l)$ for the number of levels. For each node apply the preceding inequality on the subset of frequencies using that node. Each level has total node cardinality at most $2M$. Thus the sum of squared Fourier sums with these varying prefixes is $O(X M l^2)$.

If $D_q(a)$ is the endpoint histogram of this list, finite Fourier orthogonality gives
$$
 \operatorname{Var}_{a\bmod q}\frac{2D_q(a)}{m_q}
 =\frac4{q^2m_q^2}\sum_{h=1}^{q-1}|T_{\mathrm{prefix}(m_q)}(h/q)|^2.
$$
The sum on a single group is consequently $O(Xl^2/(r^2M))$. Sum geometrically from $M\gg Xl/r$, giving $O(l/r)$ for this prime band. The dyadic prime bands from $x$ give $O(l/x)$. Combine the two variances with a factor two. Clipping is a contraction, so the independent-copy formula for variance transfers the same bound to $C_q$. ∎

### How little of the master modulus can see a large score?

For any fixed $c>0$, either choice of $G_q$ satisfies
$$
 \Pr_{\mathrm{Haar}}\{S\ge cl\}\le\exp(-\Omega_c(l^5)).
$$
Indeed, test the clipped sum on the late coordinates, since the early absolute contribution is bounded. Let its mean be $\mu=O(1)$. Put $B=C/l^3$ with a fixed sufficiently large $C$, and $V=\sum\operatorname{Var} C_q\ll l/x$. For $s\ge0$ expand the exponential after centring each bounded variable. Its absolute moments of order $k\ge2$ cost at most its variance times $B^{k-2}$. By independence and $\log(1+u)\le u$,
$$
 \log\mathbb E\exp\left(s\left(\sum C_q-\mu\right)\right)
 \le V\,\frac{e^{sB}-1-sB}{B^2}.
$$
Set $s=(\log x)/(2B)\asymp l^4$. The right side is $O(l^7/\sqrt x)=o(1)$. Markov's inequality at $cl-O(1)$ proves the claim. Any law supported on the high readings has relative entropy from Haar at least $\Omega_c(l^5)$ by pooling this event and its complement. The [physical prime-endpoint estimate](../Chapters/Static.md#STOP.THM006) allows a smaller variance bound. For fixed $200/427<\theta<1/2$ take the lists through $z^\theta$ to have length $\gg_\theta X/l^2$. On this part the dyadic calculation costs $O_\theta(l^4/x^2)$, with the remaining bands costing $O(l/z^\theta)$. A slightly larger fixed exponent below $1/2$ on the splitting point absorbs the logarithm in the latter term. The address zero is prescribed and may itself belong to the rare set. All these probabilities refer to readings of the same histograms. They do not measure the effect of resieving a translated block.

### A conditional exchange test in every order

Use any law $P$ of the selectors and reveal the late primes one by one in any predictable order. At a given history let $\mu_q$ be the conditional reply law, $U_q$ uniform, and
$$
 A_q=\operatorname{TV}(\mu_q\otimes U_q,U_q\otimes\mu_q)
 \ge \operatorname{TV}(\mu_q,U_q)
$$
by projection, as in [the two-window experiment](../Chapters/Choices.md#CHOICE.THM003). For fixed $0<\epsilon<1$ and $c>0$,
$$
 P\left\{S\ge cl,\quad\sum_{x<q\le Q}\chi_q A_q\le(1-\epsilon)cl\right\}
 \le \exp(-\Omega_{c,\epsilon}(l^4)).
$$
In particular a law forcing this score needs cumulative exchange defect $\gg_{c,\epsilon} l^4$ outside that exceptional set, for each fixed rule for asking the questions. This assertion also holds for a signed score since the clipped total dominates it.

**Proof.** At each question, for $s>0$,
$$
 \log\mathbb E_{\mu_q}e^{sC_q}
 \le \log\mathbb E_{U_q}e^{sC_q} + A_q(e^{s\chi_q}-1).
$$
The integrand takes values in $[1,e^{s\chi_q}]$. The uniform expectation is at least one. Take $s=c_\epsilon l^3$ with $c_\epsilon$ small enough that the last factor is at most $(1+\epsilon/2)s\chi_q$. The sum of the uniform log moments is $O(s)$ because $\sum\mathbb E_{U_q}C_q=O(1)$ and $sB$ stays bounded. The product of $e^{sC_q}$ divided at each step by its conditional expectation has mean one by successive conditioning. On the indicated event its logarithm is at least
$$
 s(cl-O(1))-(1+\epsilon/2)s(1-\epsilon)cl-O(s)
 \gg_{c,\epsilon}l^4 .
$$
Apply Markov's inequality. This argument uses the one-clock cap alone. It does not need the Fourier variance calculation. ∎

### A conserved mass and its changes under a mirror

For a uniform product on nonempty allowed residue sets let $D=\Xi_z-S\ge0$ be the price missed by an address, using either the complete list or a specified sublist throughout. Let $P$ denote the product law, $\mu=\mathbb E_P S$ and assume $m=\Xi_z-\mu>0$. Bias $P$ by the missed price to get $P^*(a)=P(a)D(a)/m$. Any involution $g$ preserving $P$ gives an exchangeable pair $(T,gT)$ under $P$ and has exact graph-reversal defect under the biased law
$$
 \operatorname{TV}(P^*,g_*P^*)=\frac{\mathbb E_P|S(T)-S(gT)|}{2m}.
$$
In fact the two edge weights at $(a,ga)$ are $P(a)D(a)/m$ and $P(a)D(ga)/m$. Also
$$
 \operatorname{TV}(P^*,P)=\frac{\mathbb E_P|S-\mu|}{2m}
 \le\frac{\sqrt{\operatorname{Var}_P S}}{2m}.
$$
With all residues allowed on the late list, if $\Xi_z\ge cl$ for the original full list, then $m\ge cl-O(1)$. By independence and the variance bound the latter distance is $O_c(1/\sqrt{lx})$ and the reversal defect is at most twice that. In particular this holds on a crossing sequence by [STOP.THM001](../Chapters/Static.md#STOP.THM001). Including the early clocks in the bias would require their variance too. The statements concern loss-biased sampling, which favours addresses that miss the peaks. Conditioning on a high score has the opposite effect.


## 2. A height bound allowing exceptional primes

From here assume a specified unbounded sequence with
$$
 \liminf \frac{U L^4}{X\ell}\ge p_0>0
$$
for the count $U$ after the inclusive stop. This is a strong additional hypothesis. At a crossing $U<g(Q)\le g(x)=o(X\ell/L^4)$, so it already guarantees that eventually $U=T_z$ on this sequence. The question is how much of the sum of separate peaks can then be collected by restricted readings.

At each late prime take a subset $B_q$ of paired centres counted at a single chosen phase before the test. Write $E_B=\sum |B_q|/R_q$. Let $\mathcal Q$ contain its prime support. Let $\mathcal E\subseteq\mathcal Q$ be a set of exceptions. For these two sets write $K_z$ as in [the two-weight calculation](PhysicalAudit.md#keeping-both-prime-weights), with the sum over ordered distinct primes. Assume
$$
 A\ge(512 C_2/p_0)\limsup K_z(\mathcal Q),\qquad
 A_E\ge(512 C_2/p_0)\limsup K_z(\mathcal E).
$$
Suppose an integer polynomial $P\ne0$ satisfies $q\mid P(v)$ for every selected incidence with $q\notin\mathcal E$, and
$$
 \limsup\log\mathcal H_X(P)/l^2\le t<\infty,\qquad
 \mathcal H_X(P)=\sum_j|c_j| X^j,\quad P(v)=\sum_j c_jv^j .
$$
The polynomial may depend on the observation and on $z$. Its degree is automatically $O(l)$ since $\mathcal H_X(P)\ge X^{\deg P}$. In the absence of a polynomial use only the unrestricted total bound below.

Define
$$
 F(y)=
 \begin{cases}
 1 & y=0,\\
 1-y+y\log y & 0<y<1,\\
 0 & y\ge1 .
 \end{cases}
$$
This symbol is separate from the histogram $F_q$. The joint upper bound is
$$
 \boxed{\displaystyle
 \limsup E_B/l\le
 \inf_{b>0}\left\{\frac Ab+b-
 \frac{\left(b\sqrt{F(t/b)}-\sqrt{A_E}\right)_+^2}{b}\right\}.}
$$

**Where the two restrictions meet.** Fix $200/427<\theta<1$. The contribution from $q\le z^\theta$ is $o(l)$. Indeed the diagonal of the incidence square is $O(H/l^2)$ by the single-clock estimate and the bounded reciprocal mass on the late list. Two distinct such primes impose one of four progressions with lengths $\gg z^{2-2\theta}$. A sieve through a sufficiently small fixed power of $z$ below $x$ on each progression gives $O_\theta(H/(qr\,l^2))$ by [CH25.LEM002](../../Chapters/CH25.md). Thus this whole square costs $O_\theta(H/l^2)$. Cauchy with the squared rank weights $\le2/U$ gives $O_\theta(l/\sqrt\ell)=o(l)$. The estimate uses the hypothesis on $U$.

Remove the integer roots of $P$. Each costs at most $\sum 1/R_q=O(l^{-2})$ by the stop and prime counting, even when charged on every late prime. On a remaining site the product of its distinct nonexceptional primes divides a nonzero integer of absolute value at most $\mathcal H_X(P)$. Each of these primes exceeds $z^\theta$. Thus their multiplicity is at most $Dl$ for any fixed $D>t/\theta$ and all sufficiently large $z$.

Order all sites at entry by reverse departure time. The $U$ terminal sites come first. Put their remaining selected degrees on consecutive unit intervals $(j-1,j]$, followed by the remaining selected degrees of the departing sites. Give removed sites degree zero. Extend this function $n$ by zero after the last interval. Its cost is at most $\int wn$ for $w(u)=1/\max(U,u)$, since the rank $j$ never exceeds the population before a test charging that site. By the two-weight bound on the full and exceptional lists,
$$
 \int n^2\le(2A+o(1))U l^2,\qquad
 \int(n-Dl)_+^2\le(2A_E+o(1))U l^2 .
$$
The second inequality holds because the exceptional multiplicity dominates $(n-Dl)_+$ site by site. The common factor is
$384 C_2 H\ell/l^2$ divided by $2Ul^2$, bounded above by $512 C_2/p_0+o(1)$ as $H\sim X/6$. The [independent two-prime review](TerminalWeights.md#keeping-the-two-reciprocal-factors) keeps both reciprocal weights uniformly over selected lists. The two square budgets overlap. We retain both upper bounds on the **same** degree function.

**Two penalties.** For $\lambda>0$, $s\ge0$, at each rank
$$
 \max_{a\ge0}\left\{wa-\lambda a^2-s\lambda(a-Dl)_+^2\right\}
 =\frac{w^2}{4\lambda}
 -\frac{s}{1+s}\frac{(w-2\lambda Dl)_+^2}{4\lambda}.
$$
Writing $v=w/(2\lambda)$, the maximizing value is $v$ through $v=Dl$ and $(v+sDl)/(1+s)$ thereafter. For $\lambda=1/(2Ubl)$, use
$$
 \int w^2=2/U,\qquad
 \int(w-y/U)_+^2=(2/U)F(y).
$$
For $0<y<1$ the first segment to $U$ contributes $(1-y)^2/U$. The integral from $U$ to $U/y$ contributes $(1-y^2+2y\log y)/U$. The endpoints follow directly. Dividing by $l$, taking the upper limit, then decreasing $D$ to $t/\theta$ and increasing $\theta$ to one gives
$$
 \limsup E_B/l\le (A+sA_E)/b+b-\frac{s}{1+s}bF(t/b).
$$
Minimize over $s\ge0$. At positive $A_E$ take $s=(b\sqrt{F(t/b)/A_E}-1)_+$. At $A_E=0$ let $s$ tend to infinity **after** the upper limit. This proves the displayed joint bound for every $b>0$.

**Checks at the edges.** Taking $s=0$ gives the unrestricted $2\sqrt A$ even if no polynomial is given. If $A_E=0$ and $0<t<\sqrt A$, take $b=A/t$ to recover $t(2+\log(A/t^2))$. For $t\ge\sqrt A$ take $b=\sqrt A$ when $A>0$. At $t=0$ let $b$ tend to infinity, giving $2\sqrt{A_E}$. These steps recover the former envelope and the bound on a list outside a cheap polynomial. When $A=0$, the unrestricted bound already gives zero.

**Sharpness for these two budgets alone.** Rescale the rank by $U$ and the degree by $l$. Write $h(u)=1/\max(1,u)$ on the positive half-line. The continuous problem is to maximize $\int h a$ over nonnegative functions with
$$
 \int a^2\le2A,\qquad \int (a-t)_+^2\le2A_E .
$$
The infimum above gives exactly this maximum. For $A=0$ the zero function suffices. For $t=0$ one has just one effective square constraint. Take $a=\sqrt{\min(A,A_E)}\,h$, using the two edge bounds above. For $A,t>0$ the unrestricted optimizer $\sqrt A\,h$ is feasible if $A_E\ge A F(t/\sqrt A)$.

Otherwise $t<\sqrt A$. Take $b\ge\sqrt A$ and
$$
 \rho=\frac{\sqrt{A_E}}{b\sqrt{F(t/b)}},\qquad
 a_b=\min(bh,t)+\rho(bh-t)_+ .
$$
Then $0\le\rho<1$, since $F(t/b)$ is positive and nondecreasing in $b$ here. The second budget holds with equality by the integrated formula for $F$. The first integral is continuous in $b$ by domination on each compact interval by a constant times $h^2$. It starts at most $2A$ and tends to infinity because $\int\min(bh,t)^2=2bt$. Some $b$ therefore realizes both budgets with equality. For $A_E>0$ this profile attains the pointwise upper bound with $s=1/\rho-1$. For $A_E=0$ take $b=A/t$ and integrate $\min(bh,t)h$ to get $t(2+\log(A/t^2))$. This verifies the optimum in every case. The profile need not be a realizable arithmetic incidence pattern.

**A numerical consequence.** Suppose $p_0\ge31250 C_2$, $\limsup K_z(\mathcal E)\le1/16$, $t\le8/125$. Take $a=16/125$, $A=a^2$, $A_E=a^2/16$, $b=4a/3$. Then $t/b\le3/8$ and
$$
 F(t/b)\ge F(3/8)=5/8-(3/8)\log(8/3)>1/4
$$
since $e>8/3$ by its first five Taylor terms. The new bound is strictly below
$$
 a(3/4+4/3-25/192)=(125/64)a=1/4 .
$$
Here $2a>1/4$, and even the sum of the two separate estimates $a((2+\log4)/2+1/2)$ is larger than the quarter. To conclude this upper bound for $\Xi_z/l$ the selection must cover all extra places as in [TERM.LEM001](../Chapters/Terminal.md#TERM.LEM001), or all paired hits at one maximizing phase for each late prime. In the first case $\log(R/U)=O(\log l)$ under the hypothesis. In the second the total individual credit is $O(1)$. A bound on selected terminal incidences alone does not control the whole price.

## 3. Addresses as roots of a common polynomial

Let $G\ne0$ be any integer polynomial on the directions. At prime $q$ choose one phase $a_q$ with $G(a_q)\equiv0\bmod q$, allowing exceptional primes as above. Then
$$
 P(v)=G(v-1)G(v+1),\qquad
 \mathcal H_X(P)\le\mathcal H_{X+1}(G)^2 .
$$
Indeed, the binomial theorem gives $\mathcal H_X(G(v\pm1))\le\mathcal H_{X+1}(G)$, and the coefficient norm is submultiplicative. A paired hit at residue $a_q$ means $v-1$ or $v+1$ equals that residue modulo $q$. The polynomial restriction thus holds on the whole pretest paired class. This permits independent changes of root between primes. Linear factors $bt-a$ include rational directions at primes not dividing $b$.

The signed score is at most the clipped score. The latter is at most $E_B+O(1)$ by choosing these whole pretest classes. The signed score is bounded below by $-O(1)$ even for the worst selector. Consequently if $\log\mathcal H_{X+1}(G)=o(l^2)$ and $K_z(\mathcal E)=o(1)$, **all** these readings are $o(l)$. Conversely, if $S\ge(c-o(1))l$ on the sequence for a fixed $c>0$, then for each such cheap polynomial, even chosen after examining the scores,
$$
 \liminf K_z\{q:x<q\le Q,\ G(a_q)\not\equiv0\bmod q\}
 \ge \kappa=\frac{c^2p_0}{2048C_2}.
$$
To see this take a subsequence realizing the lower limit and apply the $t=0$ conclusion to it. In particular $\kappa\le1$. By [the harmonic comparison](PhysicalAudit.md#keeping-both-prime-weights) the exceptional primes must then occupy order $\log l$ dyadic groups in $\log(z/q)$, allowing one final group below one. For each fixed $0<\delta<\kappa$ they must eventually number more than $z\exp(-l^{1-\kappa+\delta})$. Indeed if $h=l^{1-\kappa+\delta}$ and at most $ze^{-h}$ names were exceptional, those above $ze^{-h/2}$ would contribute at most $(l/\ell)e^{-h/2}=o(1)$ to the reciprocal weight $\nu_z$. The remaining harmonic sum starts at $\lfloor h/2\rfloor$ and costs at most $\kappa-\delta+o(1)$. These statements count residual readings outside the polynomial, without asserting a supply of departures at zero.

For $G(t)=\prod_j(t-t_j)$ the condition follows from $\sum_j\log(1+X+|t_j|)=o(l^2)$. In particular $o(l)$ polynomial-sized addresses suffice, regardless of how often the chosen index changes. Under a small fixed number of polynomial-sized directions one even gets $O(\log l)$ by imposing the divisibility count at $x$ on all nonroot sites and integrating the rank weights only to $R$. The degree cap is then bounded and $1+\log(R/U)=O(\log l)$. For [SHIFT.THM001](../Chapters/Shifts.md#SHIFT.THM001) one available partition of the entire tested list into $o(l)$ consecutive blocks with polynomial-sized integer choices therefore gives disjoint price $\Xi_z+o(l)$. Choose the best address separately in each block. This gives a lower bound from that family of blocks, and any common permitted choice bounds the price above by $\Xi_z+O(1)$. If a floored certificate is substituted, retain the $m/S$ error from that theorem with $m$ the **number of tests**.

### Restricting the conditional test to the largest clocks

Under the same population assumption one can strengthen the probability in [the conditional order test](../Chapters/Readings.md#READ.COR001), retaining a lower bound specifically on the largest clocks. Write $A_0=512 C_2/p_0$, fix $c>0$ with $\kappa=c^2/(4A_0)\le1$ and fix $0<\delta<\kappa$. Set
$$
 h=l^{1-\kappa+\delta/2},\qquad y=z e^{-h},\qquad B_z=z\exp(-l^{1-\kappa+\delta}).
$$
For any law on late selectors and every predictable order of disclosure, eventually
$$
 P\left\{S\ge cl,\ \sum_{q>y} A_q^2\le B_z\right\}\le\exp(-B_z)
$$
where the sum ends at $Q$. This also holds if $S$ includes any earlier readings, because their absolute total is bounded. If $\kappa>1$ the score is itself impossible eventually under the assumption.

**Proof.** On $x<q\le y$ the reciprocal band sum starts at $\lfloor h\rfloor$. The kernel weight is therefore at most $\kappa-\delta/2+o(1)$ by [the two-prime comparison](TerminalWeights.md#keeping-the-two-reciprocal-factors). The unrestricted bound applied to all pretest paired peaks in this range gives
$$
 \sum_{x<q\le y}\chi_q\le\big(2\sqrt{A_0(\kappa-\delta/2)}+o(1)\big)l .
$$
Choose a fixed $\gamma>0$ strictly below the gap between $c$ and the coefficient on the right. To reach the high event, the remaining clipped score must be at least $\gamma l$. On $q>y$, using $R_q\ge U$ and the histogram bound gives
$$
 \chi_q\ll H/(q l^2 U)\ll l^2/(y\ell).
$$
Repeat the conditional exponential argument above with $s=c' y\ell/l^2$, choosing the constant $c'$ small enough to have $e^{s\chi_q}-1\le(3/2)s\chi_q$. Questions at smaller primes have multiplier one and the same past remains available for choosing the order. The event that the clipped score from the remaining clocks reaches $\gamma l$ with $\sum_{q>y}\chi_q A_q\le\gamma l/2$ has probability at most $\exp(-\Omega(y\ell/l))$. On exceeding this weighted defect, the cap and Cauchy over at most $O(z/l)$ primes give
$$
 \sum_{q>y}A_q^2\gg (y\ell/l)^2\,l/z
 =z e^{-2h}\ell^2/l.
$$
Both $y\ell/l$ and $z e^{-2h}\ell^2/l$ exceed $B_z$ by factors tending to infinity. This proves the claimed probability. Like [the marginal entropy consequence](TerminalWeights.md#from-prices-to-entropy-on-the-actual-late-clocks), this estimate depends on a strong population condition which precludes a crossing. ∎

## 4. A finite exchange at forty-three

Take $G(t)=(t^2-2)(t^2-3)(t^2-6)$. It has no rational root. Every prime $q>3$ has two or six roots since if two and three are both nonsquares, their product is a square. The three pairs of potential roots are disjoint. In the original ten charged tests at $z=43$ the prime 23 alone has six roots. There are $6\cdot2^9=3072$ possible words. All ten charged tests here are late.

Negating every digit is an involution on this product. A uniform word paired with its negative is exchangeable. At eleven the two digits are five and six, with signed readings approximately $-.00336$ and $-.01609$. Thus individual readings change although their joint comparison law is exactly symmetric. Reweighting the words by the missed total price visibly breaks this symmetry. The table gives truncations toward zero to six decimal places.

| Reading | Minimum | Maximum | Largest absolute change on negation | Mean | Variation after bias | Reversal defect after bias |
|---|---:|---:|---:|---:|---:|---:|
| Signed | $-.128670$ | $.133275$ | $.238179$ | $.004481$ | $.059568$ | $.115290$ |
| Clipped | $.029221$ | $.137126$ | $.107905$ | $.078965$ | $.041996$ | $.082530$ |

The separate unrestricted maximum is $.334471\ldots$ by [SHIFT.EX001](../Chapters/Shifts.md#SHIFT.EX001). The [finite check](../Checks/terminal_directions.py) reconstructs the physical counts, all root words and the missed-price defect. It tests 21,600 two-penalty inequalities with equality at the stationary point, the rational step at the quarter and 1,701 fresh-reply moment comparisons. It does not check the moving-list asymptotic, prime counting or population hypothesis.

## 5. The price of every change of partners

[The group calculation](../Chapters/Partners.md#PART.COR002) has a uniform quantitative form. Take $m$ independent pairs of scales with the symmetric law $p$ of [the partner comparison](../Chapters/Partners.md#PART.THM002). Draw the old and new pairings on the same positions. Their union consists of alternating cycles, with a doubled edge for each preserved pair. Suppose $k$ old pairs have changed partners and they form $r$ cycles of lengths at least four. With $N$ available scales and $\Delta_\sigma$ the variation distance after the permutation, we have
$$
 N^{r-k}\le 1-\Delta_\sigma
 \le \left(\operatorname{tr} M^4\right)^{k/2},
 \qquad M_{ab}=\sqrt{p_{ab}}.
$$

On a cycle of length $2j$ require all even positions to show the same scale. Then both products of pair masses agree, and the original probability of the requirement is $\sum_b\mu_b^j\ge N^{1-j}$. Multiply across cycles for the lower bound. For the upper bound replace the minimum of the two product masses by their geometric mean. The resulting affinity factors over cycles. On a cycle of length $2j$ summing the products of the $2j$ entries of $M$ around the cycle gives exactly $\operatorname{tr}M^{2j}$. A preserved pair contributes one. For $j\ge2$ the real eigenvalues of $M$ give $\operatorname{tr}M^{2j}\le(\operatorname{tr}M^4)^{j/2}$.

The geometric mean estimate in the partner comparison already proves $\operatorname{tr}M^4\ll H/(Ul^2 S^2)$. Under its population hypothesis and $S\ge cl$ for fixed $c>0$, the overlap is therefore at most $(C/\ell)^{k/2}$ uniformly in $m$. For disjoint switches of two pairs at a time the lower bound is $N^{-k/2}$, matching the exponent since $N=O(\ell)$. This quantifies the loss outside the wreath product for the sampled scales. The population hypothesis still excludes a void.
