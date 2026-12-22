# If every exceptional set contains zero

Suppose a demon has emptied the Legendre window. On a suitable population of its centres every remaining prime strikes exceptionally hard at the physical midpoint zero. **How far can we move that midpoint and still see the same thing?** We shall count those displacements and then follow the centres that escape.

Keep two assertions distinct. An exceptional midpoint tells us that many sites fail a test. A void tells us that **every** site fails some test. We assume the void throughout the large-window argument. The displacement estimate itself will say exactly what it needs.

## The population we keep {#alignment-data}

Let $p$ be a sufficiently large prime. Use natural logarithms and write

$$
 X=p^2,\quad W=[p+2,X-1]\cap\mathbb Z,\quad H=X-p-2,\quad
 L=\log H,\quad M=H/L^2 .
$$

At centre $x$ the two integers are $x-1,x+1$. The physical test at $q$ strikes when $q$ divides either integer. Both integers exceed $p$ and are at most $X$. Passing all primes through $p$ is equivalent to finding a twin pair here.

Take $w=H^{1/4.27}$, $Q=\{q\text{ prime}:w<q\le p\}$ and $a=L/16$. Let $S_0$ denote the centres passing through $w$. For $x\in S_0$ and $U\subseteq Q$ put

$$
 D_x=\{q\in Q:q\mid x^2-1\},\qquad S(U)=\{x\in S_0:D_x\subseteq U\},
 \qquad V_U=\prod_{q\in U}v_q,\quad v_q=1-2/q .
$$

Choose **any** maximizer $R$ of $F(U)=|S(U)|V_U^a$. Write $S=S(R)$, $N=|S|$, $r=|R|$, $\sigma=\sum_{q\in R}1/q$. These sets stay fixed until we explicitly change the cutoff. The [maximum comparison](#EXCH.THM002) gives $|S(R\setminus T)|\le NV_T^a$ for every $T\subseteq R$. On $S$ read

$$
 h_q(u)=\#\{x\in S:x\equiv u\bmod q\},\qquad
 b_q(t)=h_q(t-1)+h_q(t+1),\qquad C(t)=\sum_{q\in R} b_q(t).
$$

Thus $C(t)$ counts incidences at $x-t$ with multiplicity. On a full turn $b_q$ has mean $2N/q$. At the physical address the [simultaneous excess](#EXCH.COR001) gives

$$
 b_q(0)>\frac{L}{17}\frac{2N}{q},\qquad
 N\le C(0)\le8N,\qquad \sigma<68/L .
$$

Indeed $1\le |D_x|\le8$ since $w^5>X$. Translating only the remaining tests uses the same $S$. To interpret $x-t$ as a new physical centre we must also check its other primes and its position in $W$.

## ALIGN.LEM001 · How many centres can carry the alignment?

For every such maximizer,

$$
 \boxed{\quad H/L^5\ll N\ll H/L^3,\qquad L^{-3}\ll \sigma<68/L,\qquad
 r\gg w/L^3 .\quad}
$$

**Averaging over the divisor hypercube.** Retain each prime of $Q$ independently in $U$ with probability $1/a$. A site contributes precisely when all of $D_x$ are retained. Factoring the expectation gives

$$
 \mathbb E F(U)=
 \prod_{q\in Q}\left(1-\frac1a+\frac{v_q^a}a\right)
 \sum_{x\in S_0}\prod_{q\in D_x}\frac{v_q^a}{a-1+v_q^a}.
$$

By convexity each outside factor is at least $v_q$. Their product is bounded below by a positive constant by the [twin product](#CH25.PROP002). Each inside factor is at least $(1-2/w)^a/a$, and $(1-2/w)^{8a}\to1$. Hence

$$
 N\ge F(R)\ge\mathbb E F(U)\gg\sum_{x\in S_0}a^{-|D_x|}.
$$

Already the [two-class lower bound](#PAIR.THM001) gives $\gg M/a^8$. We can save five powers of the logarithm by looking where one endpoint is prime.

**Finding many sites with at most three labels.** Fix a small $0<\epsilon<1/100$ and set $Z=X^{1/4-\epsilon}>w$. There are at least $c\epsilon M$ primes $n$ in $(X/3,2X/3)$ with $n+2$ free of primes below $Z$, for all sufficiently large $X$ depending on $\epsilon$, with an absolute $c>0$. Here the dependence on $\epsilon$ matters. In the [one-endpoint lower sieve](#STOP.THM006) take $Y=X/3$, level $Y^{1/2-\epsilon}$ and cutoff $Z$. The level ratio tends to $(1/2-\epsilon)/(1/4-\epsilon)>2$. The lower numerator $2\log(s-1)$ is bounded below by a constant times $\epsilon$. Choose the approximation error below half that bound for this fixed $\epsilon$. The weight has total mass comparable to $X$, each weight is $O(\log X)$ and the sieve denominator is comparable to $\log X$. This gives the stated count.

Four distinct labels would make $n+2$ exactly a product of four primes in $[Z,X/Z^3]$, since $Z^5>X$. Fix three with product $d$ and count the last prime $u\le X/d$ with $du-2$ prime. If a candidate exists, $X/d\ge Z$. Up to a sufficiently small fixed power of $X$ the forbidden residues for $u$ are $0,2/d$, distinct at odd primes and coincident at two. Both primes being counted exceed this cutoff. The [short upper sieve](#CH25.LEM002) bounds the count by $O(X/(d\log^2 X))$ uniformly. The reciprocal prime sum over this band tends to
$\log((1/4+3\epsilon)/(1/4-\epsilon))=O(\epsilon)$ by Mertens. Summing over the three choices costs $O(\epsilon^3 M)$ with an absolute constant. Choose $\epsilon$ small once. The remaining $\gg M$ centres $x=n+1$ have at most three labels, proving $N\gg M/a^3$.

**The price per prime.** In either class $x=t\pm1\bmod q$ the progression has length $H/q+O(1)\gg\sqrt H$. Its step is a unit through a small fixed power of $H$ below $w$. Retaining just these early tests gives $b_q(t)\ll M/q$ by the same upper sieve. Consequently $N\le C(0)\ll M\sigma$. This proves both bounds involving $\sigma$ and the upper bound for $N$. Finally $r\ge w\sigma$. $\square$

## ALIGN.PROP001 · What one loss can pay for

**Exchangeability.** Hide a uniform $x\in S$ and repeatedly ask independent uniform primes in $R$ whether they hit it. Given $x$, the answers are independent with parameter $D/r$, where $D=|D_x|$. The [directing law](#CH23.LEM009) of this experiment is recoverable from the first **seven** all-hit probabilities, together with the zeroth moment one. In fact for $1\le d\le8$,

$$
 \Pr(D=d)=\mathbb E\prod_{\substack{1\le j\le8\\j\ne d}}\frac{D-j}{d-j},
 \qquad \mathbb E D^k=r^k\Pr(\text{first }k\text{ draws hit}).
$$

The polynomial is the indicator of $d$ on the eight possible values. The chance of $k$ consecutive passes is at most $(1-1/r)^k$. Without the void zero would be a ninth possibility. Draw order is exchangeable. Named primes can have quite different hit counts.

**One payment per centre.** Each $x$ can be assigned to one prime of $D_x$ so that every $q$ receives at least $\lfloor b_q(0)/8\rfloor$ distinct centres. Indeed any subfamily $T$ hits at least $\sum_{q\in T}b_q(0)/8$ distinct sites. The [capacity theorem](#TERM.THM001) with site capacity one pays all the floors, then we assign the remaining sites freely. Even after rounding the quota exceeds $(L/137)(2N/q)$ eventually, since $N/q\gg\sqrt H/L^5$. Such an assignment need not be the first-hit rule of any single ordering.

**Forced subpatterns.** Colour the edge between two centres according as their assigned primes agree or differ. The largest class has at most $O(M/w)=O(NL^3/w)$ members by [the population bound](#ALIGN.LEM001). A uniform triple of distinct sites therefore has three distinct assigned primes with probability $1-O(L^3/w)$, by the union bound on its three pairs. At the same time every prime owns at least $\binom{\lfloor b_q(0)/8\rfloor}{3}$ triples of the other colour. This strengthens the [six-vertex guarantee](#chart-ramsey-six) for this particular colouring by using the sizes of its classes. Neither conclusion locates a twin.

**Signed balance and boundary.** Each $b_q$ sums to $2N$ over its cycle. The sum of its deficits below the mean equals the sum of its excesses. The latter includes the excess at zero. Moreover the two arcs from a maximum to a minimum in the [step-two cycle](#EXCH.LEM001) each pay at least their height difference. Thus

$$
 \begin{aligned}
 \sum_{q\in R}\sum_{t\bmod q}(2N/q-b_q(t))_+ &\ge C(0)-2N\sigma\ge N(1-2\sigma),\\
 \sum_{q\in R}\sum_{t\bmod q}|b_q(t+2)-b_q(t)| &\ge 2N(1-2\sigma).
 \end{aligned}
$$

These are two readings of the same excess. On the full primorial cycle the physical twin indicator has mean $d=V(p)$, the product of the local pass fractions including the factor $1/2$ at two. Its $H$ consecutive zeros force a net change $Hd$ across the boundary cuts. Any nearest-neighbour balancing flow has peak at least $Hd/2$ and total absolute work at least $d\lfloor(H+1)^2/4\rfloor$ by the [cycle flow theorem](#FLOW.THM001). That transport uses integer steps. It cannot be added to variation on prime cycles.

## ALIGN.THM001 · How many common addresses can remain?

Call $t$ aligned if $b_q(t)>(L/17)(2N/q)$ at **every** $q\in R$. In every ordinary interval of diameter at most

$$
 Y=\exp(w/L^9)
$$

there are at most $O(L^6)$ aligned integers. Only $O_\eta(L^4)$ integers there can strike a fixed fraction $\eta>0$ of $S$ in union. The latter estimate holds even if the primes divide the work very unevenly.

**Proof.** Write $d_q(u)=h_q(u)-N/q$. The [separated-frequency estimate](#EXCH.COR002) gives
$\sum_q q\sum_u d_q(u)^2\ll HN$. It holds for any chosen subset of $W$ with its own size in place of $N$. In particular the fractions $\beta_q$ of exceptional midpoints satisfy
$\sum_q\beta_q\ll H/(L^2 N)\ll L^3$ and their mean is $O(L^6/w)$.

Now choose a set $A$ of $m$ distinct integer shifts in the stated interval. Put $n_q(u)=\#\{t\in A:t\equiv u\bmod q\}$. Each nonzero difference has at most $\log Y/\log w$ prime divisors above $w$. Counting ordered pairs gives

$$
 \sum_q\frac1q\sum_u n_q(u)^2
 \le m\sigma+m^2\kappa,\qquad
 \kappa=\frac{\log Y}{w\log w}\ll L^{-10}.
$$

Apply Cauchy–Schwarz separately to the two signs in $\sum_{q,u}n_q(u)d_q(u\pm1)$. This gives the common estimate

$$
 \boxed{\quad\left|\sum_{t\in A}(C(t)-2N\sigma)\right|
 \ll\sqrt{HN(m\sigma+m^2\kappa)} .\quad}
$$

It uses the marked population, the sizes of the clocks and the spacing of distinct integers. It needs no independence of exceptional sets.

If every $t$ in $A$ has $C(t)\ge(2\sigma+\rho)N$, squaring gives
$m\rho^2\ll(H/N)(\sigma+m\kappa)$. For alignment take $\rho=2(L/17-1)\sigma\gg L^{-2}$. For union coverage $\eta N$ take $\rho=\eta-2\sigma\ge\eta/2$ eventually. In both cases $(H/N)\kappa\ll L^{-5}=o(\rho^2)$ by [the size bounds](#ALIGN.LEM001). Absorption gives respectively $m\ll L^3/\sigma\ll L^6$ and $m\ll_\eta L^5\sigma\ll_\eta L^4$. $\square$

The same argument allows any fixed positive fraction of the **reciprocal mass** of $R$ to meet the alignment threshold. Replace $L/17$ in the aggregate lower bound by that fraction times $L/17$. A short list can still include its simplest entry, zero.

## ALIGN.THM002 · The void must recruit other primes on both sides

Fix $\delta>0$. Apart from $o(N)$ centres $x\in S$, the following holds **simultaneously** to the left and right at every power of two $J$ with
$L^{4+\delta}\le J\le H/L^6$.

In the next $J$ integer positions on that side at least $cJ/\log^2 J$ centres pass every prime through $Z=J^{1/4.27}$ **and** every prime in $R$. To keep the window empty, more than

$$
 \boxed{\quad J^{1/4.27+\gamma}\quad}
$$

distinct primes in $(Z,p]\setminus R$ must strike those centres, for some absolute $\gamma>0$. The word “other” refers to $R$. Prime lists at different scales and on opposite sides may overlap. We first prove that some gain $\gamma$ is possible, then compute one that will also control reuse on disjoint intervals.

**Why reading only the total number of hits would lose information.** The centres passing through $Z$ already form a thin population. We have to measure how much of that population the old primes can remove. We do this by keeping the early sieve inside the sum over translations.

**A progression estimate.** Take any set $B\subseteq W$ of $m$ starting points. Fix either sign and write $y=x\pm j$ with $x\in B$, $1\le j\le J$. Put $g(y)=\sum_{q\in R}\mathbf1_{q\mid y^2-1}$. For any $d$ coprime to every prime of $R$ and any $v\bmod d$,

$$
 \sum_{x\in B}\sum_{j=1}^J \mathbf1_{y\equiv v\bmod d}g(y)
 =\frac{2mJ\sigma}d+O\left(m\sigma+\sqrt{HmJ\sigma}\right).
$$

For $x\equiv u\bmod d$ let $m_u$ be its class population and $T_u$ the number of allowed $j$. For any $q\in R$ the offsets run in a progression of step $\pm d$. Each complete turn gives the exact mean. In the remainder the offsets are distinct modulo $q$, so the sum of their squared multiplicities is at most $T_u$. Apply the separated-frequency and Cauchy argument of [the common-address estimate](#ALIGN.THM001) to this class of $B$ and the remainders, which can differ with $q$. The error is $O(\sqrt{Hm_u T_u\sigma})$. Sum using $\sum m_u=m$, $\sum T_u=J$. Replacing $T_u$ by $J/d$ in the main term costs at most $2m\sigma$.

**Keeping the early sieve.** Fix $0<\epsilon<1$, put $D=J^{\epsilon/8}$ and $z=D^{1/6}<Z$. We need a nonnegative majorant of passage through $Z$ with small complete-period mean and a short expansion in congruences. Here are the details of the [upper square](#PAIR.LEM001). For primes $\ell\le z$ let $I_\ell$ be the physical strike indicator at $y$, $p_\ell$ its complete-period mean and $V=\prod(1-p_\ell)$. Form

$$
 A(y)=\sum_{d\le D}\prod_{\ell\mid d}\frac{p_\ell-I_\ell(y)}{1-p_\ell},
$$

summing over squarefree products of these primes, including one. Select each prime independently with probability $p_\ell$ and let $P$ be the probability that their product is at most $D$. The expected logarithm is $(2+o(1))\log z$ by prime summation, so $P\ge1/2$ eventually. On passage $A=P/V$. Orthogonality on the full product gives mean square $P/V$, since each local variance after normalization is $p_\ell/(1-p_\ell)$. Therefore

$$
 U(y)=(VA(y)/P)^2\ \ge\ \mathbf1_{\text{pass through }Z},
 \qquad \overline U=V/P\ll_\epsilon 1/\log^2 J.
$$

Expand the factors into constants and single residue indicators. Each local sum of absolute coefficients is at most nine. For squarefree $d\le D$, $9^{\omega(d)}\le D^{o(1)}$ uniformly because a product of $k$ distinct primes is at least $k!$. Multiplication of two congruence indicators gives one congruence or zero. Hence the total absolute coefficient sum is at most $D^{2+o(1)}$, on moduli coprime to $R$. Applying the progression estimate term by term, with the signed coefficients retained in the mean, gives

$$
 \sum_{x\in B}\sum_{j=1}^J U(y)g(y)
 \ll_\epsilon \frac{mJ\sigma}{\log^2 J}
 + D^{2+o(1)}\left(m\sigma+\sqrt{HmJ\sigma}\right).
$$

**Use the bad starts themselves.** In any $J$ consecutive positions the [lower sieve](#PAIR.THM001) leaves at least $2cJ/\log^2 J$ through $Z$ for an absolute $c>0$. Take $B$ to consist of the starts leaving fewer than $cJ/\log^2 J$ after also testing $R$. The last display is at least $cmJ/\log^2 J$ because each lost centre contributes at least one. Since $\sigma=O(1/L)$, the first term and the term linear in $m$ inside the error can be absorbed for sufficiently large $H,J$. Squaring and cancelling gives

$$
 m\ll_\epsilon H\sigma D^{4+o(1)}\log^4 J/J
 \ll_\epsilon H\sigma/J^{1-\epsilon}.
$$

Sum over the two signs and the dyadic lengths in the statement. Choose $\epsilon$ so small that $(4+\delta)(1-\epsilon)>4$. The resulting exception count is $o(H/L^5)=o(N)$. Discard also the $O(H/L^6)$ starts near either edge so that every retained interval is physical.

**Why so many different primes?** Put $\alpha=1/4.27$. For $Z<q\le J^{\alpha+2\gamma}$ with $\alpha+2\gamma<1/2$, the early tests on either progression leave $\ll J/(q\log^2 J)$ sites by [the short upper sieve](#CH25.LEM002), with a uniform constant. By Mertens the sum of these bounds is at most $C(\log(1+2\gamma/\alpha)+o(1))J/\log^2 J$. Fix $\gamma$ small enough to spend less than half the guaranteed population. Above this band, $J^{\alpha+\gamma}$ primes could remove at most $2J^{\alpha+\gamma}(J^{1-\alpha-2\gamma}+1)=o(J/\log^2 J)$ centres by Euclidean division. This is the [deterministic price argument](#PAIR.COR001) after the old primes have been excluded. The void requires all these remaining centres to fail, proving the claim. $\square$

**Explicit cutoffs.** Keep the original $w=H^\alpha$ and the same $R,S$. By choosing the outer cutoff independently of the gain, we can take $\gamma=\beta-\alpha$ with

$$
 \alpha=\frac{100}{427},\qquad b_0=\frac{15}{64},\qquad
 \beta=b_0+3\cdot2^{-22},\qquad \beta_+=\beta+2^{-26}.
$$

In fact $\gg J/\log^2 J$ centres on each indicated side pass through $J^{\beta_+}$ and pass $R$. Under the void they need **more than $J^\beta$ different primes above $J^{\beta_+}$ outside $R$**. The gap between the last two exponents pays for repeated use of each prime.

To prove this, first work on any $J$ consecutive positions before testing $R$. Let $V(t)$ be the physical pass fraction on a full block through $t$. The [two-class bounds](#PAIR.THM001) with their [directed certificate](#PAIR.PROP001) leave more than $.000018\,J V(J^{b_0})$ positions through $J^{b_0}$. Extend the [extra-band argument](#SCAN.THM003) to $J^{\beta_+}$. Each root of an additional prime $q$ picks out a progression of length $T=J/q+O(1)$. Through $v=J^{.179}$ the step $q$ is a unit. The tests keep their menu sizes, and $4.27\cdot.179=.76433<1-\beta_+$ gives $v\le T^{1/4.27}$ for large $J$. Hence that root can remove at most $1.680\,T V(v)$ earlier survivors. Here the upper bound uses $4.27$ and the lower bound uses $64/15$.

By Mertens, $V(v)/V(J^{b_0})=(b_0/.179)^2+o(1)$. Summing over both roots and $J^{b_0}<q\le J^{\beta_+}$, the fraction lost in units of $J V(J^{b_0})$ is at most

$$
 \begin{aligned}
 3.36(b_0/.179)^2\log(\beta_+/b_0)+o(1)
 &\le \frac{3.36 b_0(\beta_+-b_0)}{.179^2}+o(1)\\
 &=\frac{9646875}{537558777856}+o(1)<.00001795
 \end{aligned}
$$

eventually. Thus more than $.00000005\,J V(J^{b_0})$ sites remain, enough for $2cJ/\log^2 J$ with a smaller absolute $c>0$.

Now count bad starts at this stronger cutoff. The same $U$ majorizes passage through $J^{\beta_+}$ since it already majorizes passage through $Z$. Its moduli use only primes through $J^{\epsilon/48}<w$. Thus they are coprime to every member of $R$ even when $R$ overlaps the longer list of tests. The same exception bound and dyadic sum apply. On a retained side, $J^\beta$ primes above $J^{\beta_+}$ could strike at most

$$
 2J^\beta(J^{1-\beta_+}+1)=o(J/\log^2 J)
$$

centres, proving the stronger claim. $\square$

The exceptional-set hypothesis alone would let those neighbours live. Here the demand for other primes comes from the **physical** void.

## ALIGN.THM003 · A second family with only three possible displacements

Return to **the same window** and now change the early cutoff to $y=X^{3/20}$. The population will change. Write $D'_x$ for the physical prime labels in $(y,p]$ and let $S'(U)$ consist of sites passing through $y$ with $D'_x\subseteq U$. Here we can force many different choices of $U$, without optimizing any of them.

There are constants $\delta_0,c_0>0$ and a set $G$ of primes between $w_*=X^{3/20+\delta_0}$ and $X^{1/2-\delta_0}$ with $\sum_{q\in G}1/q\gg1$ such that the following holds for **every** $U\subseteq G$ with

$$
 c_0/L\le s=\sum_{q\in U}1/q\le 2c_0/L .
$$

Write $S'=S'(U)$, $N'=|S'|$ and $B(t)=\{x\in S':q\mid (x-t)^2-1\text{ for some }q\in U\}$. Then $N'\asymp Ms$. At every $q\in U$ a proportion $1-O(1/L)$ of its physical strikes belong to that prime alone. Every subset $T\subseteq U$ strikes at least $N'(1-V_T^a)$ distinct centres at zero, with the original $a=L/16$. Yet

$$
 \boxed{\quad B(0)=S',\quad B(2)\cup B(-2)=S',\quad
 |B(2)\cap B(-2)|\ll N'/L .\quad}
$$

For every other integer $t$ with $|t|\le\exp(w_*/L)$ we have $|B(t)|\ll N'/L$. On the subpopulation with $x-1$ prime, of size $\gg N'$, the only two large losses are at $0,-2$. Both are complete. If we track the struck endpoint $x+1$ alone there, **only zero** remains.

**Proof of supply.** The [one-label estimate](#ROTATE.THM001) at exponent $3/20$ supplies $\gg M$ sites with $x-1$ prime and at most one label. Its proof counts this orientation alone. The void rules out no label. Let $h_q$ count these sites with sole label $q$. As in [the progression bound](#ALIGN.LEM001), $h_q\ll M/q$. Removing logarithmic bands of width $\delta_0$ at the two ends costs $O(\delta_0 M)+o(M)$ by reciprocal prime summation. Fix $\delta_0$ sufficiently small. Since the total reciprocal mass is bounded, discarding the primes with $h_q<c_1M/q$ for a sufficiently small fixed $c_1>0$ still leaves $\gg M$ sites. The remaining set $G$ has the asserted mass. Each summand is $o(1/L)$, so successive groups stopped upon reaching $c_0/L$ already produce $\gg L$ pairwise disjoint choices. Their site sets are disjoint because each site has a nonempty label set.

**Private and shared strikes.** Summing the disjoint $h_q$ from below and all physical strikes from above gives $c_1 Ms\le N'\le C Ms$. The same disjoint count gives at least $c_1 M\sum_{q\in T}1/q$ on $T$. Since
$1-V_T^a\le a(1-V_T)\le2a\sum_{q\in T}1/q$,
choosing $c_0$ small enough gives the subset assertion. For distinct $q,r\in G$ any two specified residues of $x$ leave at most $O_{\delta_0}(M/(qr))$ early survivors. Indeed their joint progression has length comparable to $X/(qr)\ge X^{2\delta_0}$ and we can keep a sufficiently small fixed power of $X$ in the [early sieve](#CH25.LEM002). Thus the strikes shared with any other prime at $q$ cost $O(Ms/q)$ altogether, compared with at least $c_1M/q$ private ones. In particular all but $O(sN')$ sites have just one label. Every order of the tests gives the same first culprit on those sites.

**The two roots.** Every site has a physical strike at some $r$. A shifted strike at $q\ne r$ costs $O(M/(qr))$ for each of the four pairs of signs, hence $O(Ms^2)$ in all. If $q=r$, the two conditions force $t\equiv0,2,-2\bmod q$. For $t\ne0,2,-2$ the cost of the same-prime terms is therefore at most

$$
 C M\sum_{\substack{q\in U\\q\mid t(t^2-4)}}1/q
 \ll M\frac{\log(2+|t|)}{w_*\log w_*}.
$$

This proves the stated range and shows more generally that a fixed positive fraction of loss away from the three shifts requires $\log(2+|t|)\gg w_*$. At $+2$ the two target residues of $x$ are $1,3$, and at $-2$ they are $-1,-3$. Between them they include both physical roots. The two sets are disjoint on the same large prime, so intersection costs $O(Ms^2)$ by the distinct-prime bound. On the prime-left subpopulation every physical hit has $x\equiv-1$. The argument then uses $t(t+2)$ and, if the sole test is $q\mid x+1-t$, just $t$. This proves both signed assertions. $\square$

## ALIGN.COR001 · The sites themselves must spread out

Although the damaging shifts are scarce, the second population realizes $\gg H$ **distinct ordinary differences**. This gives another way of asking what the demon can concentrate.

**Proof.** Write $J(t)=|S'\cap(S'+t)|$. For $0<|t|\le H$, $t\ne\pm2$, define
$K(t)=\prod_{\ell\ge5,\ \ell\mid t(t^2-4)}(1+C/\ell)$
over primes, with a large absolute $C$. Require a physical strike at $q$ for $x$ and at $r$ for $x-t$. For distinct primes the progression has step $qr$, and both sites pass all early tests. At each prime $\ell\ge5$ through a sufficiently small fixed power of $X$ we can exclude the four residues $\pm1,t\pm1$ in the original coordinate, pulled back by this invertible step. They are distinct except at the indicated divisors. The product of the generic factors $1-4/\ell$ is $O(L^{-4})$ by Mertens. A collision increases a factor by at most $1+C/\ell$. Ignoring two and three, the [upper sieve](#CH25.LEM002) with cap four gives $O(HK(t)/(qr L^4))$ per choice of signs. With $q=r$ the denominator uses $q$ alone and $q\mid t(t^2-4)$. Only $O(1)$ such primes exceed $w_*$. It follows that

$$
 J(t)\ll \frac{H K(t)}{L^4}(s^2+1/w_*)\ll K(t)\frac{(N')^2}{H}.
$$

At $\pm2$ there is no intersection since all centres are multiples of six. The mean of $K(t)^2$ is bounded. Indeed put $f(n)=\prod_{\ell\ge5,\ \ell\mid n}(1+C/\ell)$ for $n\ne0$. Expand $f(n)^6$ over squarefree divisors. Averaging over $1\le n\le H+2$ bounds the mean by $\prod_{\ell\ge5}(1+((1+C/\ell)^6-1)/\ell)<\infty$. Use Hölder on $f(t),f(t-2),f(t+2)$, omitting the three exceptional integers. Thus $\sum_t J(t)^2\ll (N')^2+(N')^4/H\ll (N')^4/H$. Since $\sum_t J(t)=(N')^2$, Cauchy–Schwarz proves the assertion. $\square$

The difference count and the three possible large displacements measure different events. A pair of surviving sites needs all the early permissions twice. A shifted loss only asks for one of the late exclusions.

## ALIGN.COR002 · A code that executes and a clock that recurs

Return to the original $R,S$ and let $E$ be the set of aligned integer addresses of [the common-address theorem](#ALIGN.THM001). For **any** progression $t=b+dj$ with $d$ a unit at every $q\in R$, at most $O(L^6)$ indices in any interval of diameter $Y$ land in $E$. In the collision proof, $q\mid d(j-j')$ reduces to $q\mid j-j'$. Thus the bound concerns the number of steps even when the integers traversed are much farther apart.

**Chinese chains and description length.** Starting at zero, $k$ binary updates $j\mapsto2j+e$, $e\in\{0,1\}$, enumerate $[0,2^k)$ once by [the chain formula](#TARIFF.PROP004). For $2^k\le Y$ a uniform word hits $E$ through the progression with probability $O(L^6/2^k)$. Given $p,R,b,d,k$ and a fixed decoder, a successful word has conditional prefix complexity at most $6\log_2 L+O(1)$ bits. To avoid a real-number comparison, enumerate the larger list obtained by replacing $L/17$ by $\lfloor\log_2 H\rfloor/26$. This smaller threshold is still comparable to $L$, so the same proof bounds the list. Its computable size fixes the rank length for the given data. Event surprisal under uniform words is at least $k-6\log_2 L-O(1)$ bits if the event occurs. Zero can have a very short description in either case.

**Gödel and execution.** If the same integer $t$ is required to carry $i$ preceding and $j$ following copies of an ACV word $u\mapsto(Au-f)/B$, the [execution criterion](#CH23.THM021) selects one class modulo $A^iB^j$ by requiring this modulus to divide $(A-B)t-f$. Here $A$ is a power of two and $B$ a power of three. The class therefore still has only $O(L^6)$ aligned members in any $Y$ consecutive opportunities. When the arithmetic host must be positive or meet further restrictions we intersect again. If paths have at most $m$ preimages per such member the path count is $O(mL^6)$. Under arbitrary path weights one must sum the actual masses of the successful fibres.

**ACV quasicrystallinity.** There is an exact infinite-scale statement too. Use the equally spaced **B-site index** $n$ on a fixed V ray above one as the address, with stopping signs $s_n$. For fixed $p,R$ and fixed positive lag $h$,

$$
 \lim_{T\to\infty}\frac1T\#\{0\le n<T:n\in E,\ s_{n+h}\ne s_n\}
 =\left(\prod_{q\in R}\beta_q\right)\frac{2}{3^{1+v_3(h)}} .
$$

Indeed $E$ is periodic modulo $\prod_{q\in R}q$ with the displayed product density by CRT. The [stopping colours](#CH07.THM010) are settled through level $k$ except on one class modulo $3^k$. For the two signs together the exceptional density is at most $2\cdot3^{-k}$. The truncated mismatch and $E$ have coprime periods, giving exact factorization over complete joint periods. Send $T$ to infinity, then $k$ to infinity, using the mismatch law. A single fixed ternary class also inherits the finite progression bound. This uses the declared B-site index. Substituting the numerical value of each host or evaluating just at zero would require a separate argument.

## ALIGN.COR003 · What the two cutoffs force together

Fix the original maximizing set $R$. In [the second family](#ALIGN.THM003) discard its primes from $G$, putting $G_0=G\setminus R$. We can choose $\gg L$ disjoint groups $U_i\subseteq G_0$ with the specified reciprocal masses. Their populations are disjoint from one another **and from the original $S$**. Together they contain $\gg M$ sites. There are $\gg H$ nonzero displacements each realized as an internal difference in $\gg L$ of these groups.

The position of $G_0$ relative to $w$ now gives a dichotomy.

* If even one $q\in G_0$ exceeds $w$, then on the **original** population $N\asymp H/L^3$ and $\sigma\asymp1/L$. The number of simultaneously aligned addresses in the original range is $O(L^2)$. The [two-sided conclusion](#ALIGN.THM002) starts already at $J=L^{2+\delta}$ for any fixed $\delta>0$.
* Otherwise all the chosen groups lie below or at $w$. The early tests alone must already remove $\gg M$ sites that passed through $X^{3/20}$, each with a single cause among all primes above $X^{3/20}$ through $p$.

**Proof.** Discarding $R$ costs at most $68/L$ of the fixed positive reciprocal mass. Group the remaining primes greedily as before. There are also $O(L)$ groups since their total reciprocal mass is bounded. A member of $S$ has a nonempty label set above $y=X^{3/20}$ contained in $R$ because it passes through $w$. A member of $S'(U_i)$ has all these labels in $U_i$. This proves disjointness. Sum the [distinct difference counts](#ALIGN.COR001) over the groups, dropping zero. There are $\gg HL$ incidences of groups with displacements, at most $2H$ possible displacements and $O(L)$ groups per displacement. Taking a sufficiently small fixed multiple of $L$ as threshold gives the assertion.

If $q\in G_0$ exceeds $w$, its $h_q\ge c_1 M/q$ private prime-left sites all pass through $w$ and survive when $R$ is enlarged by $q$. None belonged to $S$. Maximality on the original hypercube gives

$$
 (N+h_q)v_q^a\le N,\qquad
 c_1 M/q\le h_q\le N(v_q^{-a}-1)\ll NL/q ,
$$

since $a/q\to0$ uniformly. This gives $N\gg M/L$. Use [the original upper bounds](#ALIGN.LEM001) and $N\ll M\sigma$ for the reverse comparisons. In [the collision estimate](#ALIGN.THM001) the excess $\rho$ is now bounded below by a positive constant, so $m\ll (H/N)\sigma\ll L^2$. In the bad-start argument the loss relative to $N$ is $O_\epsilon(L^2/J^{1-\epsilon})$, summable over the stated scales with $\epsilon$ sufficiently small. In the other case sum the disjoint private counts $h_q$ over the chosen groups. Each of these sites is struck by its only label before the original early sieve ends. $\square$

## ALIGN.EX001 · Three centres and two ways to lose them

At $p=19$ keep just $168,318,360$. This is a deliberately restricted example inside $W$. The full window contains twins. These three sites pass through seven and their sole labels through nineteen are respectively $13,11,19$, all on $x+1$. Take $R=\{11,13,19\}$ and $a=2$. Retaining all three maximizes the score on this example. Removing one prime costs a third of the sites, while $1-(1-2/11)^2=40/121<1/3$. For several removals use $1-\prod v_q^2\le\sum(1-v_q^2)$.

![Each of three physical strikes is repeated at minus two. At thirteen, all three primes strike but one of the centres escapes.](../Figures/alignment.svg)

In $[-60,60]$ the shifts with at least one strike at every prime are
$-57,-44,-42,-2,0,13,57$. At $t=13$, both eleven and thirteen strike $168$, nineteen strikes $318$ and $360$ escapes. At zero each prime takes a different site. In both readings every prime strikes above its own mean $6/q$. A simultaneous exceptional list is a statement about columns. We must also inspect the rows.

## What survives each shuttle {#alignment-census}

| Layer | What it contributes on this window |
|---|---|
| Noether | [Signed balance](#ALIGN.PROP001) forces at least $N(1-2\sigma)$ of compensating deficits. |
| de Finetti | [Seven moments](#ALIGN.PROP001) recover the directing law for uniform prime draws. It forgets the names of the primes. |
| Euclidian | [Complete turns](#ALIGN.THM002) disappear exactly on every progression. Only distinct residues in each remainder enter the error. |
| Galois | The [marked site action](#EXCH.PROP001) fixes the active copy. [Root differences](#ALIGN.THM003) explain precisely $0,\pm2$ for a repeated prime. |
| Ramsey | The [assignment colouring](#ALIGN.PROP001) forces triples of both types and bounds the fraction with a repeated culprit. |
| Peano | On [both sides of an anchor](#ALIGN.THM002) the void requires more than $J^\beta$ primes outside $R$ above $J^{\beta_+}$. |
| Kolmogorov | [Rank in a computable list](#ALIGN.COR002) compresses a successful word given the declared data. |
| Gödel | [Execution](#ALIGN.COR002) selects a progression. The spacing argument survives restriction to that class. |
| Divisor hypercube | [Averaging over unread sets](#ALIGN.LEM001) counts each site with its true multiplicity of labels. |
| Chinese chains | [One integer on every clock](#ALIGN.THM001) makes differences pay for simultaneous collisions. |
| μ-arithmetics | [Ternary resolution](#ALIGN.COR002) gives a joint limiting frequency for ACV colours, with explicit order of limits. |
| Gauss–Green | [Boundary transport](#ALIGN.PROP001) gives work and peak in physical units. They measure the original void. |

**Where the argument stops.** On the original population a complete cover costs at least $N$ incidences. Our estimates make addresses with that cost very rare. At the physical address the [remaining question](#chart-align-open) is whether any site can escape **all** the tests. A sufficient certificate would be $C(0)<N$ on a nonempty residual population. Rarity over addresses cannot supply it. Even in the more rigid second family, zero is the address the arithmetic itself singles out.
