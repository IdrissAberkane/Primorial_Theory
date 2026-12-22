# A fixed pair and the cost of changing its phase

A prime can remove a pair only once. The same pair can contribute to the largest residue class at many earlier primes. We keep the original divisibility tests throughout and measure both counts on the same sequence of populations.

Let $z$ be an integer, $X=z^2$, $l=\log z$, $L=\log X=2l$ and $\ell=1+\log L$. All logarithms here are natural. Take the $H$ consecutive integers
$$
 I=\left[\left\lfloor\frac{z+1}6\right\rfloor+1,
           \left\lfloor\frac{X-1}6\right\rfloor\right]\cap\mathbb Z .
$$
Thus $z<6k-1<6k+1\le X$ and $H\sim X/6$. This is the long [twin window](#CH25.PROP002) restricted to its only possible class modulo six for $z\ge5$. At each prime $5\le q\le z$, remove the endpoints divisible by $q$. Keep the other endpoint of a broken pair in the individual count until it too fails.

Write $R(t),N(t)$ for the numbers of intact pairs and live individual endpoints after tests through $t$. At prime $q$, use $R_q,N_q$ just before the test and $R'_q,N'_q$ just after it. In residue $a\bmod q$, let $E_q(a)$ count live endpoints and $F_q(a)$ count those belonging to intact pairs, both before the test. The endpoints of one pair differ by two, hence
$$
 R'_q=R_q-F_q(0),\qquad N'_q=N_q-E_q(0).
$$
The final count $T=T_z=R(z)$ counts actual twins by the least-prime-factor test. A shift in the residue argument of a histogram never changes this history.

Put
$$
 P_v=\prod_{5\le p\le v}p,\quad
 \rho_v=\prod_{5\le p\le v}(1-2/p),\quad
 \sigma_v=\prod_{5\le p\le v}(1-1/p),\quad
 \mu_z=H\rho_z,\quad D_z=\mu_z-T .
$$
Let $w$ be the largest prime with $P_w\le z$, $R_0=R(w)$, $N_0=N(w)$, $\beta=200/427$ and $x=\max(w,\lfloor z^\beta\rfloor)$. For the finite statements take $z\ge5$ and $R_0>0$. At each prime after $w$ with $R_q>0$ define
$$
 b_q(a)=F_q(a)/R_q,\qquad p_q(a)=E_q(a)/N_q,\qquad
 f_q(a)=b_q(a)-2p_q(a),\qquad
 m_q=\max_a b_q(a),\quad \chi_q=\max_a f_q(a).
$$
The histograms $b_q,p_q$ have sums two and one. Thus $f_q$ has sum zero and $\chi_q\ge0$. Stop the **charge** immediately after the first $q>w$ with
$$
 R'_q<g(q),\qquad g(q)=H\log q/q .
$$
Call this a crossing, including at the last prime. Write $Q$ for that prime or, if there is no crossing, the largest prime through $z$. The physical counts continue to $z$ in either case. Define
$$
 \Xi_z=\sum_{w<q\le Q}\chi_q,\qquad
 \Lambda_z=\sum_{w<q\le Q} f_q(0),\qquad
 \mathcal G_z=\Xi_z-\Lambda_z\ge0 .
$$
A superscript $\le y$ or $>y$ restricts these same sums. The first is a sum of maxima, the second is a signed sum at zero, and their difference measures the extra allowance for a fresh phase at each prime. These are dimensionless contrasts. In particular $\Xi_z$ is distinct from the [information price of a translated void](#PAIR.COR002).

### STOP.LEM001 · Control of the initial segment {#STOP.LEM001}

As $z\to\infty$ there is no crossing through $x$, and
$$
 \sum_{w<q\le x}\max_a|f_q(a)|=O(1).
$$
Uniformly through the physical history for $w<q\le z$,
$$
 F_q(a)\ll\frac{H}{q\log^2 q},\qquad E_q(a)\ll\frac{H}{q\log q},
 \qquad\max_a p_q(a)\ll 1/q .
$$
Through $x$ one has $R'_q\gg H/\log^2 q$ and $m_q\ll1/q$. On the charged part after $x$, $m_q\ll l^{-3}$.

**Proof.** By the prime number theorem $w\sim\log z$. Prescribing one orientation and one residue at $q$ leaves a progression of $H/q+O(1)$ indices, with $H/q\gg q$. Use [CH25.LEM002](#CH25.LEM002) through a sufficiently small fixed power of $q$. The step is invertible at those smaller primes. Mertens' product gives the two histogram bounds, since the number of exclusions is two for an intact pair and one for one endpoint. The same lemma on the whole interval gives the paired and individual lower bounds of orders $H/\log^2 q$ and $H/\log q$ through $H^\eta$ for a sufficiently small fixed $\eta>0$. Beyond this, $N_q\ge N(z)\sim X/(2l)\sim3H/l$. Indeed, except for at most two boundary points the final endpoints are the primes in $(z,X]$. This proves the claimed bound on $p_q$.

At $v=H^{100/427}$ the [two-class estimate](#PAIR.THM001) gives $R(v)>.003H\rho_v\gg H/l^2$. The cutoff $z^\beta$ can exceed $v$ by a constant factor. The histogram bound gives a total further loss through $x$ of order at most $H/l^3$, since $\sum_{v<q\le x}1/q\ll1/l$ by prime counting. Nesting proves the remaining paired lower bound. It exceeds $g(q)$ throughout, since $q/\log^3q$ tends uniformly to infinity for $q>w$. On the charged tail, monotonicity of $g$ and passage at the preceding test give $R_q\ge g(q)$. The histogram bound yields $m_q\ll l^{-3}$.

For the bounded sum one needs cancellation at small primes. For $w<q\le H^\eta$ the count after the primes $5\le r<q$ on either the full interval or one of the progressions above is its length times its product density, with relative error
$$
 O\big((\log q/\log H)^2\big).
$$
Here are details of uniformity. Use the [weighted square](#CH25.LEM003) with denominator $\log q$, $t=\log H/(4\log q)$ and coefficient $h(d)=(t-\log d/\log q)_+$. For the auxiliary divisor including each $r$ independently with probability $\nu_r/r$ ($\nu_r=1$ or $2$), the normalized logarithm has bounded mean and variance by partial summation. Hence $\mathbb E h\ge t/2$ for small enough $\eta$, and $\operatorname{Var} h=O(1)$ by comparing independent copies. With $W$ the square root of the weight and $W_+$ its value on passage, the survival indicator lies between $(1-\sum_r J_r)W^2/W_+^2$ and $W^2/W_+^2$, where $J_r$ indicates a hit. Orthogonality gives upper relative factor $\mathbb E(h^2)/(\mathbb E h)^2=1+O(t^{-2})$. Conditioning on a hit pairs the coefficients at $d,rd$, whose difference is bounded by $\log r/\log q$. The lower factor loses at most $\sum_r(\nu_r/r)(\log r/\log q)^2/(\mathbb E h)^2=O(t^{-2})$. The same CRT rounding calculation there costs $O(t^2 qH^{1/2}(\log H)^C)$ before dividing by $W_+^2$, since all divisors are at most $H^{1/4}$, there are at most $q$ extra hit terms and the two scalar coefficients cost at most $t^2$. The shortest length is $\gg H/q$, so $\eta<1/8$ makes this negligible even after allowing logarithmic factors.

Consequently $b_q(a)=(2/q)(1+O(t^{-2}))$ and $p_q(a)=(1/q)(1+O(t^{-2}))$, including the rounding of the progression lengths. Sum using $\sum_{q\le H}(\log q)^2/q=O(\log^2 H)$. From $H^\eta$ to $x$ the reciprocal sum is bounded. ∎

### STOP.THM001 · The signed cost up to the crossing {#STOP.THM001}

Write $C_2=\prod_{p>2}(1-(p-1)^{-2})$ and $C=4C_2/3$. Uniformly for $w\le y\le z$ put $v=\min(y,Q)$. Then
$$
 \Lambda_z^{\le y}=\log\frac{C N(v)^2}{4H R(v)}+o(1).
$$
On every crossing sequence,
$$
 \Xi_z\ge\Lambda_z=\log Q-3\log l+O(1)
 \ \ge\ \beta l-3\log l+\log\frac{9C}{4\beta}+o(1).
$$
On a sequence without crossing,
$$
 \Lambda_z=\log\frac{C_2 X}{2l^2 T}+o(1)
           =\log\frac{e^{2\gamma}\mu_z}{4T}+o(1).
$$
In particular [the strict quarter test](#chart-stop-quarter)
$\liminf\Xi_z/l<1/4$ would imply infinitely many twins. The strict inequality is open. The [prime endpoint argument](#STOP.THM006) below raises the necessary lower limit from $\beta$ to $1/2$ on the physical history.

**Proof.** The [initial estimates](#STOP.LEM001) give $\sum p_q(0)^2=o(1)$ and the same for $b_q(0)$ through $x$. Even a crossing leaves $R'_Q\ge g(Q)(1-O(l^{-3}))$, so $\sum b_q(0)\le\log(R_0/R'_Q)=O(l)$. Multiplying by the tail maximum $O(l^{-3})$ controls the remaining square sum. Thus replacing $f_q(0)$ by $\log((1-p_q(0))^2/(1-b_q(0)))$ costs $o(1)$ in total absolute error. The logarithms sum to $\log(R_0N(v)^2/(N_0^2R(v)))$. Complete periods through $w$ have length $\le z$, so $R_0\sim H\rho_w$, $N_0\sim2H\sigma_w$ and $\rho_w/\sigma_w^2\to C$.

At a crossing $R'_Q\sim H\log Q/Q$, while $N(z)\le N'_Q\ll H/l$ by keeping just a small fixed power of $z$ in the one-class upper estimate. Use $N(z)\sim3H/l$ and monotonicity of $Q/\log Q$ for the lower bound. Without a crossing substitute the final counts and $\rho_z\sim9Ce^{-2\gamma}/l^2$. In particular $\Xi_z\le(c-\epsilon)l$ for $0<c\le\beta$ and fixed $\epsilon>0$ excludes a crossing for large $z$ and forces $T\gg Xz^{-c+\epsilon}/l^2$. The lower endpoint tends to infinity. ∎

| Problem | Window | Reference | Log term | Required event | Discrepancy or charge |
|---|---|---|---|---|---|
| [Initial cost](#chart-stop-early) | $w<q\le x$ | Two live endpoints per pair | $\log q/\log H$ | True increasing tests | $\sum\max_a\lvert f_q(a)\rvert=O(1)$ |
| [First crossing](#chart-stop-cross) | Through $Q$ inclusive | $H\log Q/Q$ | $l=\log z$ | Cross below $g(Q)$ | $\Lambda_z\ge\beta l-3\log l+\log(9C/(4\beta))+o(1)$ |
| [Finish above the floor](#chart-stop-finish) | $H$ centres through $z$ | $\mu_z=H\rho_z$ | Signed natural log | No crossing | $D_z/\mu_z=1-e^{2\gamma-\Lambda_z+o(1)}/4$ |
| [A last pair](#chart-stop-quarter) | Every sufficiently late $z$ | $T=0$ | Divide $\Xi_z$ by $l$ | Must cross | At least $\beta$, strengthened to [one half](#STOP.THM006). Strict quarter open |

## Certifying many primes from a fixed population

### STOP.THM002 · Two counts per part {#STOP.THM002}

Partition the primes $w<q\le z$ into consecutive nonempty parts $J$, continuing the physical tests after any stop. At the entrance to $J$ keep its $R_J$ intact pairs. On these same pairs throughout $J$, let $U_q$ be the largest count of endpoints in any one residue modulo $q$. The second number stored is $A_J=\sum_{q\in J}U_q$.

With $h$ the number of primes from five through $w$, set
$$
 C_0=\lfloor2H\sigma_w\rfloor+2(2^h-1),\qquad V_J=C_0-R_0+R_J .
$$
If any $A_J\ge R_J$ put $P_0=P_2=0$. Otherwise put
$$
 P_0=\prod_J(1-A_J/R_J),\qquad
 P_2=\prod_J\frac{1-A_J/R_J}{(1-A_J/V_J)^2}.
$$
Here $P_0,P_2$ denote certificates, separate from the prime products $P_v$ at cutoffs $v\ge5$. With the usual empty product and $-\log0=+\infty$,
$$
 T\ge\lceil R_0P_0\rceil,\qquad
 0\le P_0\le P_2\le1,\qquad
 \Xi_z\le-\log P_2 .
$$
Refinement increases both certificates weakly. One may improve $P_2$ by replacing each $V_J$ by the actual individual count at entry.

**Proof.** In each orientation, inclusion and exclusion costs at most one unit per nonempty subset of early primes, since each subset fixes one residue. Hence $N_0\le C_0$. Every lost pair costs at least one endpoint, so the individual count at entry is at most $V_J$. In one part abbreviate $R=R_J,V=V_J,A=A_J$. No moving maximum exceeds $U_q$ and no more than $A$ pairs can depart. Multiply the retained fractions to obtain the first bound.

Assume $A<R$. The function
$$
 g_{R,V}(s)=\frac1{R-s}-\frac2{V-s},\qquad 0\le s<R,
$$
is nonnegative and increasing since $V\ge2R$. After $d$ true departures within the part, $R_q=R-d$, $N_q\le V-d$ and $E_q(a)\ge F_q(a)$. Thus each charged $\chi_q$ is at most $U_q g_{R,V}(d)$, where $d$ is at most the sum of the preceding $U_p$ in this part. The left sums, extended if necessary past the stop, cost at most
$$
 \int_0^A g_{R,V}(s)\,ds=-\log\frac{1-A/R}{(1-A/V)^2}.
$$
This integral lies between zero and $-\log(1-A/R)$. It decreases with a smaller valid $V$. If a part splits after an initial peak sum $A_1$ and $D\le A_1$ actual departures, the second part starts with $R-D$, at most $V-D$ endpoints and a peak sum at most $A-A_1$. Its integrand is at most $g_{R,V}(D+s)\le g_{R,V}(A_1+s)$. The two integrals fit inside the original one. Use the same argument with only the first reciprocal for $P_0$. An old zero certificate gives no restriction. ∎

**Locating the losses.** If the true entry counts are $R,N$, the exit counts are $R',N'$, $D=R-R'$ and $Z$ is the sum of the zero-phase counts on the unchanged entry pairs, then $D\le Z\le A$. For $A<R$ direct integration gives
$$
 \int_0^A g_{R,N}
 =\log\frac{R(N')^2}{R'N^2}+2\log\frac{N-D}{N'}
     +\int_D^Z g_{R,N}+\int_Z^A g_{R,N}.
$$
Only the first term can be negative. It telescopes over parts. The three nonnegative terms measure further individual losses, repeated hits and the change to best phases. This is a finite identity for the integral. The signed linear cost requires the error analysis in [STOP.THM001](#STOP.THM001).

One can also discard the intermediate counts after computing $P_0$. With $K=R_0P_0$,
$$
 P_2\ge P_0\left(\frac{C_0}{C_0-R_0+K}\right)^2 .
$$
Indeed, the lower population $k$ at each entry, formed by multiplying the previous certified fractions into $R_0$, is at most $R_J$. Substitute $k$ for $R_J$ in the increasing ratio $R_J/(C_0-R_0+R_J)$ inside $A_J/V_J=(A_J/R_J)(R_J/V_J)$, keeping $A_J/R_J$ fixed. The resulting correction factors telescope.

### STOP.EX001 · How much the second count saves {#STOP.EX001}

At $z=1000$, $H=166500$, $w=11$ and $C_0=207598$. Use right cutoffs $14,18,23,33,47,77,125,218,354,616,1000$. The two rows of data are
$$
\begin{aligned}
 R_J&=(58382,49400,43588,35604,31017,25480,21091,17474,13777,11065,8896),\\
 A_J&=(8984,5817,8395,4781,6020,4970,4142,4029,2972,2625,2000).
\end{aligned}
$$
They give $T\ge5667$ and $-\log P_2/\log z<0.249568$. In particular $z\,\mathrm{num}(P_2)^4>\mathrm{den}(P_2)^4$ in exact integers. The physical count is $8134$. The scalar bound alone gives a normalized upper bound above $1/4$ here.

The next chart shows all three upper prices divided by $\log z$ and rounded upwards. The raw price uses $P_0$. The scalar price uses just the final certified population before rounding and the initial counts. The last column uses both counts at each part by [STOP.THM002](#STOP.THM002). The count guaranteed in every case is $\lceil R_0P_0\rceil$.

| $z$ | Parts | Pairs guaranteed | Raw | Scalar | Two counts |
|---|---|---|---|---|---|
| [$1000$](#chart-stop-grid-1000) | 11 | 5,667 | 0.337661 | 0.252846 | 0.249568 |
| [$10000$](#chart-stop-grid-10000) | 15 | 325,229 | 0.295485 | 0.235648 | 0.233031 |
| [$30000$](#chart-stop-grid-30000) | 16 | 2,305,687 | 0.287149 | 0.232766 | 0.230308 |
| [$131040$](#chart-stop-grid-131040) | 19 | 33,483,957 | 0.263763 | 0.219203 | 0.217496 |

For reproduction, the remaining right cutoffs are as follows.

- $10000$ uses $20,26,33,42,54,70,74,109,173,331,630,1318,2511,5248,10000$.
- $30000$ uses $20,26,33,42,54,70,91,118,192,321,661,1361,3105,6390,14578,30000$.
- $131040$ uses $22,28,36,46,59,76,98,127,165,214,249,407,734,1674,3821,9807,22376,57436,131040$.

Give each site the least prime dividing either endpoint, or infinity if none is found through $z$. For every test in a part use just the sites whose least prime is at least the **first** prime of that part. Add the two endpoint histograms at each test before taking the maximum. Sum these maxima, form the rational products above and compare fourth powers. For the printed roundings one can use the [logarithm enclosure](#TERM.EX002). No conclusion on infinitely many windows follows from a strict inequality at these four sizes.

### STOP.THM003 · An equivalent product test {#STOP.THM003}

Fix $0<c\le\beta$ and a positive integer budget $m=z^{c+o(1)}$. There is an explicit partition with at most $m$ parts eventually, specified without reading a single pair, such that the following lower limits are either all at least $c$ or all equal and strictly smaller than $c$:
$$
 \liminf\frac{\Xi_z}{l},\qquad
 \liminf\frac{-\log P_2}{l},\qquad
 \liminf\frac{-\log P_0}{l}.
$$
The same holds for the best certificate of each kind with at most $m$ parts. Moreover on any sequence satisfying $\Xi_z\le(c-\epsilon)l$ for some fixed $\epsilon>0$, the explicit partition obeys
$$
 -\log P_0=\Xi_z+2\log\frac{\log z}{\log w}+O(1),
 \qquad 0\le\log(P_2/P_0)\ll 1/\log w .
$$

**Proof.** Give the primes through $m$ singleton parts. Beyond $m$ take the longest successive parts with reciprocal sum at most $4(1+\log(1/c))/m$. Every next prime fits by itself. The total remaining sum is $\log(1/c)+o(1)$ by Mertens. Two consecutive greedy parts together exceed the allowance, so there are at most $m/2+1$ such parts eventually, in addition to $o(m)$ singletons.

On the specified sequence [the signed bound](#STOP.THM001) excludes crossing and gives $X/(mT)\ll z^{-\epsilon+o(1)}$. Put $M_q=\max_a F_q(a)$. A missing site in a maximizing class on the entry population, compared with that class at $q$, must have failed at some earlier $p$ in its part. One phase at each prime specifies at most four progressions modulo $pq$ with at most $4\lceil H/(pq)\rceil\ll X/(pq)$ sites in total, since $pq\le X$. Therefore
$$
 \sum_J\left(A_J-\sum_{q\in J}M_q\right)
 \ll X\sum_{J\ \mathrm{after}\ m}\left(\sum_{q\in J}1/q\right)^2
 \ll_c X/m .
$$
Put $\theta_J=A_J/R_J$. On the greedy parts $\theta_J\ll_c X/(mT)$ since $U_q\le2\lceil H/q\rceil$. Throughout,
$$
 \sum_J\theta_J\le\sum_q m_q+O_c(X/(mT)).
$$
The sum on the right is $O(l)$ since $0\le m_q-\chi_q\le2\max_a p_q(a)$ and [STOP.LEM001](#STOP.LEM001) applies. Thus the sum of squares of $\theta_J$ on the greedy parts is $o(1)$. For the singletons through $x$ use $m_q\ll1/q$ and $w\to\infty$. On any remaining singletons use $m_q\ll l^{-3}$ and the $O(l)$ sum. In particular every $\theta_J<1$ eventually. Conversely $\sum_{q\in J}m_q\le\theta_J/(1-\theta_J)$ since each moving denominator is at least $R_J-A_J$. Hence
$$
 -\log P_0=\sum_J\theta_J+o(1)=\sum_q m_q+o(1).
$$
For $q\le H^\eta$, the small-prime estimate in STOP.LEM001 gives $m_q-\chi_q=2/q+O((\log q/\log H)^2/q)$. All larger primes contribute $O(1)$ to the difference by the individual bound. Mertens gives the asserted logarithm.

Finally $\sum M_q\ll H/(\log w)^2$ by the histogram bound and partial summation over primes. The entry excess costs $O_c(X/m)$ and $V_J\ge N_0-R_0\gg H/\log w$. This proves the correction estimate by summing $A_J/V_J$. Apply the finite bounds of [STOP.THM002](#STOP.THM002) on all paths and these reverse bounds on a subsequence realizing the first lower limit. Optimising each product can only narrow the bounds. ∎

If one uses only the primes after $x$, start with $R(x)$ and use the same singleton and greedy rule on that list. Then $\Xi_z\le-\log P_0^{>x}+O(1)$ on every path. On the specified sequence the difference is bounded in both directions. The missing initial charge is bounded and $\sum_{x<q\le z}1/q=O(1)$.

| Problem | Window | Reference | Log term | Budget | Discrepancy or charge |
|---|---|---|---|---|---|
| [Surviving population](#chart-stop-population) | All parts | Entry $R_J$ | None | $\sum_{q\in J}U_q=A_J$ | $T\ge\lceil R_0P_0\rceil$ |
| [Individual credit](#chart-stop-product) | Same parts | $N_J\le V_J$ | $-\log P_2$ | Two integers per part | $\Xi_z\le-\log P_2$ |
| [One scalar](#chart-stop-scalar) | Same parts | $K=R_0P_0$ | Natural | Retain $K$ and initial counts | $P_2\ge P_0(C_0/(C_0-R_0+K))^2$ |
| [Product equivalence](#chart-stop-parts) | $w<q\le z$ | Actual path | $l$ | $m=z^{c+o(1)}$ parts | Lower limits agree below $c$ |
| [Late product](#chart-stop-late) | $x<q\le z$ | Start at $R(x)$ | $-\log P_0^{>x}$ | Same rule | Bounded error if $\Xi_z\le(c-\epsilon)l$ |
| [Strict quarter](#chart-stop-quarter-product) | Unbounded $z$ | Explicit partition | $c=1/4$ | $m=\lceil z^{1/4}\rceil$ | Need $P_0\ge z^{-1/4+\epsilon}$ for some fixed $\epsilon>0$ |


## What can still disappear near the end?

### STOP.LEM002 · Counting possible last exits {#STOP.LEM002}

Let $a\to\infty$, $a=o(z)$ and $y=z-a$. Then
$$
 0\le R(y)-T\le(64C_2+o(1))a^2/\log^3 a,\qquad
 0\le N(y)-N(z)\ll a^2/\log^2 a .
$$
For $a\ge z/l^B$ with any fixed $B>0$ the first coefficient can be reduced from $64$ to $8$.

**Proof of the first bounds.** A lost endpoint is $ph$ with primes $z-a<p\le z$, $p\le h\le z^2/p$, since $y^3>X$. A lost pair can be assigned to the first such endpoint to fail. The other endpoint $ph-2\sigma$ with $\sigma=\pm1$ has no prime divisor through $y$. At $p=z-t$ the vertical width in $h$ is $2t+t^2/(z-t)$. The area is $a^2+O(a^3/z)$.

We use two upper estimates on an interval of $M$ consecutive indices. There are at most $(2+o(1))M/\log M$ primes if the interval is above $\sqrt M$. With two distinct forbidden classes at every prime from five through $\sqrt M$ there are at most $(96C_2+o(1))M/\log^2 M$ survivors. Indeed use [PAIR.LEM001](#PAIR.LEM001) at exponent two. By [the initial density of the divisor law](#CH22.THM003), its distribution at one for one and two copies is $e^{-\gamma}$ and $e^{-2\gamma}/2$, respectively. Multiply their reciprocals by the corresponding Mertens products $e^{-\gamma}/\log\sqrt M$ and $12C_2 e^{-2\gamma}/\log^2\sqrt M$ to leading order. Both estimates are uniform in the starting point.

The prime bound in both variables gives the individual estimate. For intact pairs split $0\le t\le a$ into $K$ equal pieces with fixed $K$. Piece $j$, numbered from one, contributes at most $(2+o(1))a/(K\log a)$ choices of $p$. For each sign $h$ lies in one residue modulo six. Enlarge its parameter interval to length
$$
 M_j=\left\lceil(2ja/K+a^2/(z-a))/6\right\rceil+2 .
$$
Every prime $5\le r\le\sqrt{M_j}$ forbids two distinct classes, one each for $h$ and $ph-2\sigma$, since $p$ exceeds this cutoff. Apply the paired estimate. The two signs, the prime factor two and the paired coefficient divided by six give $64C_2$. The upper sum for area has relative excess $1/K+o(1)$, which vanishes in successive limits.

**A stronger estimate with progression information.** Suppose $a\ge z^\delta$ for a fixed $\delta>0$. On intervals $J$ of length comparable to $a$ within $[z-3a,z+3a]$, assume the primes have total $(1+o(1))|J|/l$ and every nonprincipal primitive character of conductor at most $l^B$ has sum over these primes $O_{A,B}(a/l^A)$ for all fixed $A,B>0$. Uniformity is required for each fixed comparison of lengths. Then
$$
 R(y)-T\le(8C_2+o(1))\frac{a^2}{l^2\log a}.
$$
These inputs hold for $a\ge z/l^{B_0}$ with fixed $B_0$, by subtracting the [prime progression estimate](#CH21.PROP007) at the two endpoints, increasing the error exponent to pay for classes and the ratio $z/a$.

To prove this claim, use outer grid rectangles $P\times J$ of side $a/K$ covering the factor region. The extra area is $O(a^2/K)$ because both boundary slopes stay bounded. Fix $K$ first. Let $A_0,B_0'$ count primes in the two intervals, put $s=\log a$, $D=a e^{-\sqrt s}$ and let $E_m$ be the maximum, over units $b\bmod m$, of the absolute difference between the number of ordered prime pairs with $ph\equiv b\bmod m$ and $A_0B_0'/\varphi(m)$. For all fixed $A,r>0$,
$$
 \sum_{m\le D}\tau(m)^r E_m\ll_{A,r}a^2/s^A ,
$$
where $\tau(m)$ is the divisor count.

Indeed all factors are primes exceeding $D$. Character expansion leaves only the nonprincipal characters. Group lifts by primitive conductor $d$ and use $\sum_{k\le D/d}1/\varphi(dk)\ll s/\varphi(d)$ by the Euler product for the harmonic totient sum. Up to $s^B$ use the assumed character bound with arbitrary saving. In a larger band $M<d\le2M$ the [primitive character large sieve](#EARLY.THM005) and Cauchy bound the sum of absolute products before the factor $O(s/\varphi(d))$ by $O((a+M^2)a)$. With $1/\varphi(d)\ll s/M$, this costs $O(s^2a(a/M+M))$. Sum dyadically, choosing $B$ large. This proves the unweighted claim. Trivially $E_m\ll s a^2/m$ by fixing one prime. Use the unweighted estimate at $\tau(m)\le s^F$ and the bound $\sum_{m\le a}\tau(m)^j/m\ll_j(1+s)^{2^j}$ for integer $j>r$ on the complement, with $F$ large. The latter follows from the Euler product since the first-order coefficient is $2^j$.

For either sign sieve $ph-2\sigma$ by the odd primes up to $\sqrt D$. The local excluded mass is $1/(r-1)$ and the discrepancy for each square-free modulus $m$ is at most $E_m$. The [upper square](#SIEVE.LEM001) with this mass has denominator
$$
 G(Y)=\sum_{\substack{d\le Y\\d\ \mathrm{odd,\ squarefree}}}
        \prod_{r\mid d}\frac1{r-2}
       \sim \frac{\log Y}{2C_2},\qquad Y=\sqrt D .
$$
Indeed, removing the harmonic series factor from the Dirichlet series leaves an absolutely convergent product at zero with value $\frac12\prod_{r>2}(1-1/r)(1+1/(r-2))=1/(2C_2)$. The residual local coefficients have total absolute size $O(1/r^2)$, so convolution with the harmonic sum gives the equivalent. In the square, $|\lambda_d|\le\prod_{r\mid d}(r-1)/(r-2)\ll s^{O(1)}$ by the inversion formula there. Each modulus appears at most $\tau(m)^2$ times. Thus the remainder is negligible by the preceding estimate. Per sign the result is at most $(4C_2+o(1))A_0B_0'/s+O_A(a^2/s^A)$. The test at three already enforces the required sign. Sum over the two signs and rectangles and then let $K$ grow. ∎

### STOP.LEM003 · The last charge at a site {#STOP.LEM003}

Consider a consecutive segment of tests taking $r$ pairs down to $t>0$. From any subset of the tests choose one phase each. Let $B_q$ be the pairs hit at the chosen phase, $d(v)$ the number of these hits at site $v$, and $S=\sum_q|B_q|/R_q$ on the chosen tests. Then
$$
 S^2\le(2/t-1/r)\sum_v d(v)^2 .
$$
For a segment after $y$ with $y^2>H$, containing at most $m$ selected tests,
$$
 S\le\min\left\{
  \log(r/t)+1+\sqrt{(2/t-1/r)\,4m(m-1)},
  \frac{r+\sqrt{r^2+16rm(m-1)}}{2t}
 \right\}.
$$

**Proof.** Give a departing site weight $1/R_q$ at its true departure and a final site weight $1/t$. Earlier charges at that site are at most its weight. A group of $b$ departures from $u$ contributes $b/u^2\le1/(u-b)-1/u$ to the sum of squared weights. Add $1/t$ for the final sites and use Cauchy. Alternatively the last occurrence at each site costs at most $\log(r/t)+1$ altogether by $b/u\le\log(u/(u-b))$. The remaining multiplicity squared is at most $d(v)(d(v)-1)$. Two distinct primes above $y$ specify at most four sites in the interval by CRT, hence $\sum_v d(v)(d(v)-1)\le4m(m-1)$. This proves the first alternative. For the second set $U=\sum_v d(v)$ and use $U^2\le r(U+4m(m-1))$ together with $S\le U/t$. ∎

### STOP.THM004 · A test before the last prime {#STOP.THM004}

Let $a=z^{\alpha+o(1)}$, $1/2<\alpha<1$, $y=z-a$ and $0<c\le\min(\beta,2-2\alpha)$. Then
$$
 \liminf\Xi_z/l<c
 \quad\Longleftrightarrow\quad
 \liminf\Xi_z^{\le y}/l<c .
$$
The lower limits agree when strict. In particular one may omit the last $z^{7/8}$ of the cutoff range for the strict quarter question.

**Proof.** Suppose $\Xi_z^{\le y}\le(c-\epsilon)l$ along a sequence with fixed $\epsilon>0$. There has been no crossing by $y$ by [STOP.THM001](#STOP.THM001). By [the last-exit bound](#STOP.LEM002), $N(y)\sim X/(2l)$. The signed formula gives
$$
 \Lambda_z^{\le y}=\log\frac{C_2 X}{2l^2 R(y)}+o(1),
 \qquad R(y)\gg z^{2-c+\epsilon}/l^2 .
$$
Since $R(y)-T\ll a^2/\log^3 a$, we have $T\sim R(y)$ and the number $m$ of primes above $y$ through $z$ satisfies $m^2=o(T)$. Choose phases maximizing $F_q$ on the remaining charged tests. By [STOP.LEM003](#STOP.LEM003), $0\le\Xi_z-\Xi_z^{\le y}\le1+o(1)$, even if charging ends before the physical tests. The opposite implication is monotonicity of the charge. Pass to a subsequence realizing the smaller lower limit. ∎

At $z=1000$ the cutoff $\lfloor z-z^{7/8}\rfloor$ equals $578$. Of the $9106$ pairs still intact there, $972$ depart later and $8134$ finish. The two parts of $\Xi_z/\log z$ are about $0.019710$ and $0.013173$. The corresponding signed terms are both negative, about $-0.000129$ and $-0.000356$. Even inside a single finite row, the arithmetic phase and the best phases answer different questions.

**A necessary cost with its constant.** At $a=z^{7/8}$, if $T=0$, then
$$
 \Xi_z^{\le y}\ge\Lambda_z^{\le y}
 \ge \tfrac14 l+\log l+\log\!\left((7/8)^3/128\right)+o(1).
$$
Indeed a crossing by $y$ gives a stronger bound. Otherwise substitute $R(y)\le(64C_2+o(1))a^2/\log^3 a$ in the signed formula. With the additional short-interval prime hypotheses of STOP.LEM002 at this length the constant improves to $\log(7/128)$. Neither version supplies an upper bound at the physical origin.

| Problem | Window | Reference | Log term | Budget | Discrepancy or charge |
|---|---|---|---|---|---|
| [Space for departures](#chart-stop-area) | $z-a<q\le z$ | Factor region of area $\sim a^2$ | $\log^3 a$ | First failing factor | $R(y)-T\le(64C_2+o(1))a^2/\log^3 a$ |
| [Progressions on both sides](#chart-stop-area-strong) | Same | Two prime variables | $l^2\log a$ | Prime and character input on each box | Coefficient $8C_2+o(1)$ over this denominator |
| [Repeated phases](#chart-stop-tail) | $y^2>H$ | $r$ pairs down to $t>0$ | $\log(r/t)$ | $m$ selected clocks | Additional cost above the log at most $1+2\sqrt2\,m/\sqrt t$ |
| [Prefix equivalence](#chart-stop-prefix) | Through $z-z^{7/8}$ | Same inclusive stop | $l$ | Strictly below $1/4$ in lower limit | Lower limits then agree |
| [Empty final row](#chart-stop-prefix-loss) | Same prefix | $T=0$ | $l/4+\log l$ | Signed physical phase | At least this log plus $\log((7/8)^3/128)+o(1)$ |


### STOP.COR001 · A sufficient population for the strict quarter {#STOP.COR001}

For a cutoff $x\le y\le z$ with $R(y)>0$, uniformly,
$$
 \frac{\Xi_z^{\le y}}l\le o(1)+
 \sqrt{(2048 C_2+o(1))\frac{X\ell}{R(y)L^4}} .
$$
Thus $\limsup T L^4/(X\ell)>32768 C_2$ suffices for the strict quarter. So does
$$
 \limsup\frac{R(y)L^4}{X\ell}>32768 C_2,\qquad
 y=z-cz\sqrt{\ell/L},\qquad 0<c\le16\sqrt2
$$
for a fixed $c$. Both population hypotheses remain open.

**Proof.** Use [STOP.LEM001](#STOP.LEM001) through $x$. On the later charged clocks through $y$ choose phases maximizing $F_q$. In the notation of [STOP.LEM003](#STOP.LEM003),
$$
 \sum_v d(v)^2=\sum_q|B_q|+\sum_{q\ne r}|B_q\cap B_r| .
$$
The diagonal costs $O(H/l^2)$ by the histogram bound. Put $u=\log(z/q)$, $v'=\log(z/r)$ and $s=u+v'$. Each of the four orientations of two clocks gives a progression with $M=H/(qr)+O(1)$ indices still subject to all paired tests below $\min(q,r)$. Their step $qr$ is invertible there. A small fixed power of $M$ is available for [CH25.LEM002](#CH25.LEM002), giving
$$
 |B_q\cap B_r|\ll H/(qr(1+s)^2).
$$
For bounded $M$ this follows from $H/(qr)\gg1$. If $s\to\infty$ with $s\le\eta l$ for a small fixed $\eta>0$, both clocks exceed $\sqrt M$ and $\log M=s-\log6+o(1)$. The paired upper estimate of [STOP.LEM002](#STOP.LEM002) improves this to $(384 C_2+o(1))H/(qr s^2)$.

Group $u,v'$ into unit bands with integer lower ends $i,j$. Each band has reciprocal prime sum $O(1/l)$ by prime counting, and at most $(1+o(1))/((1-\eta)l)$ for indices through $\eta l$ by partial summation of the prime number theorem. The latter is uniform because even the lowest prime range grows as a fixed power of $z$. The bands with bounded $i+j$ or $i+j>\eta l-2$ cost $O_\eta(H/l^2)$ for a fixed lower cutoff. On the rest there are $k+1$ ordered index pairs with $i+j=k$ and $\sum_{1\le k\le\eta l}(k+1)/k^2=\log l+O_\eta(1)$. Taking the lower cutoff large, then $z$ large and finally $\eta$ small gives
$$
 \sum_v d(v)^2\le(384 C_2+o(1))H\ell/l^2 .
$$
Multiply by the squared-weight bound $2/R(y)$ and divide by $l^2$. Since $H\sim X/6$ and $L=2l$, the constant becomes $2048$.

For the specified earlier cutoff the stronger area bound applies unconditionally since $z-y\ge z/l$ eventually. It gives $R(y)-T\le(64c^2 C_2+o(1))X\ell/L^4$. On a subsequence with a fixed positive margin in the population hypothesis, $64c^2\le32768$ implies $T\gg X\ell/L^4$ and $R(y)/T=O(1)$. There are $O((z-y)/l)$ remaining primes by [the prime progression estimate](#CH21.PROP007) at modulus one. STOP.LEM003 gives an additional charge $O(1+\sqrt L)=o(l)$. This proves sufficiency without adding the two required populations. ∎

| Problem | Window | Reference | Log term | Budget | Discrepancy or charge |
|---|---|---|---|---|---|
| [Two-clock energy](#chart-stop-energy) | $x<q\le y$ | Pairs still present at each test | $\ell/l^2$ | One selected residue per clock | $\sum d(v)^2\le(384C_2+o(1))H\ell/l^2$ |
| [Terminal criterion](#chart-stop-terminal) | Through $z$ | Actual twins | $L^4/\ell$ | $\limsup TL^4/(X\ell)>32768C_2$ | Suffices for the strict quarter |
| [Earlier population](#chart-stop-reserve) | Through $z-cz\sqrt{\ell/L}$ | $0<c\le16\sqrt2$ | $L^4/\ell$ | Same strict margin with $R(y)$ | Same conclusion |

## Combining the individual and paired readings

### STOP.THM005 · Two calibrated sums on one history {#STOP.THM005}

Take $R(x)>0$ and list the primes $x<q\le z$ as $q_1,\ldots,q_m$. For this section put $r_0=R(x)$ and $r_j=R'_q$ at $q=q_j$. Keep the original $R_0=R(w)$ distinct. Write $L_q(a),U_q(a)$ for the separate counts of individual left and right endpoints before the test, so $E_q=L_q+U_q$. The two references are
$$
 c_q^0(a)=2E_q(a)/N_q,\qquad
 d_q(a)=\frac{2(L_q(a-2)+U_q(a+2))}{N_q}-\frac2q,\qquad
 c_q^1=c_q^0+d_q .
$$
Here $N_q>0$ is required. A left endpoint at $a-2$ would have its right partner at $a$, and a right endpoint at $a+2$ would have its left partner at $a$. Both references sum to two. The second can be negative.

Choose either reference, suppressing the superscript, and assume $\tau_j=1-c_q(0)>0$ throughout. Starting from $B_0=r_0$, put
$$
 B_j=\tau_j B_{j-1},\qquad
 k_j(t)=\frac{F_q(t)-r_{j-1} c_q(t)}{B_j},\qquad
 K(t)=\sum_{j=1}^m k_j(t).
$$
When all pairs have disappeared take subsequent columns to be zero. Every column has mean zero and
$$
 \frac{r_j}{B_j}=1-\sum_{i\le j} k_i(0),\qquad
 K(0)=1-\frac{T}{B_m}.
$$
Indeed $r_j=\tau_jr_{j-1}-B_j k_j(0)$. These two expressions for the terminal deficit describe the same physical count.

Define $a_j=\max_t k_j(t)$, $b_j=-\min_t k_j(t)$ and $A_*=\sum_j a_j$. Put $\delta_j=0$ in the first reference and $\delta_j=\max_t d_q(t)$ in the second, with $D_*=\sum\delta_j$. All are nonnegative. Then if $A_*<1$,
$$
 T\ge B_m(1-A_*),\qquad
 \Xi_z^{>x}\le D_*+\max(1,\max_j\tau_j)\log\frac1{1-A_*},
$$
where the coefficient is one for an empty list. More precisely, given any upper bound $M$ on $K$ on a range containing zero, put
$$
 u_j=\min\left(\sum_{i<j}a_i,\ M+\sum_{i\ge j}b_i\right).
$$
When $u_j<1$ on the charged indices one has
$$
 \Xi_z^{>x}\le\sum_{\substack{1\le j\le m\\ q_j\le Q}}
 \left(\delta_j+\frac{\tau_j a_j}{1-u_j}\right).
$$

**Proof.** At a charged test the maximum of $F_q/r_{j-1}-c_q$ is $B_j a_j/r_{j-1}$. The original contrast adds $d_q$ in the second reference, hence the **plus** sign before $\delta_j$. The partial sum before $j$ is bounded above both by its column maxima and by the final value at zero minus the least possible remaining sum. Substitution gives the second inequality. With the first bound alone and $A_*<1$, use the left sums for the increasing function $1/(1-u)$ on $[0,A_*]$. The terminal identity gives the population bound. ∎

By [STOP.LEM001](#STOP.LEM001) both references have $\tau_j=1+O(1/q)$ uniformly, so eventually the positivity conditions hold, $D_*=O(1)$ and $B_m\asymp r_0$. Either law satisfying $A_*\le1-z^{-1/4+\epsilon}$ on an unbounded sequence for fixed $0<\epsilon<1/4$ would give the strict quarter. This is a sufficient condition. At $T=0$, both full sums have $K(0)=1$, so $A_*\ge1$. On a full CRT period the separate maxima can always be attained together. A restricted range containing zero need not include that simultaneous choice.

### STOP.PROP001 · A least feasible sequence for both references {#STOP.PROP001}

Keep superscripts $e=0,1$ on the data of [STOP.THM005](#STOP.THM005). Suppose we retain the two lists of extrema and scales and the observed stop. Consider only the following constraints on integer counts $s_0,\ldots,s_m$:
$$
 s_0=r_0,\qquad 0\le s_j\le s_{j-1},\qquad
 \tau_j^e s_{j-1}-B_j^e a_j^e\le s_j
 \le\tau_j^e s_{j-1}+B_j^e b_j^e\qquad(e=0,1).
$$
Insert any known coordinate bounds, including $s_m\ge B_m^e(1-M^e)$ from each available common-range bound. At each late test charged without crossing insert $s_j\ge\lceil g(q_j)\rceil$, and at a late crossing insert $s_j\le\lceil g(q_j)\rceil-1$. Require $s_{j-1}\ge1$ at every charged test. The actual history satisfies all these conditions.

There is a coordinatewise least feasible integer vector $s^*$. Consequently
$$
 \Xi_z^{>x}\le
 \sum_{\substack{1\le j\le m\\ q_j\le Q}}
 \min_{e=0,1}\left(\delta_j^e+
          \frac{B_j^e a_j^e}{s^*_{j-1}}\right).
$$
The right side is the largest possible value of this displayed bound under the retained constraints. No assertion is made that the least vector is realized by a divisibility history.

**Proof.** Start with the coordinate lower bounds, rounding up. Propagate each lower inequality forward by raising $s_j$ to the ceiling if needed. Propagate each upper inequality backward by raising $s_{j-1}$ to at least $\lceil(s_j-B_j^e b_j^e)/\tau_j^e\rceil$, and also to at least $s_j$. Repeat until stable. Every update is monotone, so by induction the vector stays below every feasible vector, including the physical one. It can increase only finitely often. At stability it satisfies all inequalities, including the coordinate ceilings. This proves leastness. Each summand decreases weakly in the preceding population. Apply the per-test bound from STOP.THM005. ∎

**A finite comparison.** At $z=43$ the original stop is never reached and $x=w=7$. The initial population of $127$ pairs is tested at the ten primes from $11$ through $43$. Use all shifts $-43\le t\le43$ for the bounds $M^e$. The two terminal lower bounds $\lceil B_m^e(1-M^e)\rceil$ are $45$ and $47$. With both references the least feasible row is
$$
 (127,104,87,75,65,57,52,49,47,47,47).
$$
For comparison the actual counts are
$$
 (127,104,88,76,66,60,55,53,51,51,50).
$$
For each prime these numbers can be checked by listing the two endpoints of every remaining pair modulo that prime and the live endpoints separately. Use the resulting extrema to propagate the intervals. With only the ordinary reference the normalized upper bound on $\Xi_z/\log z$ is below $0.097616$. With only the partner reference, including its correction, it is below $0.132985$. The two together give $0.093050$ as an upper bound, while the actual value is about $0.088927$. The smaller corrected range by itself would overstate what has been certified about the original contrast.

| Problem | Window | Reference | Log term | Budget | Discrepancy or charge |
|---|---|---|---|---|---|
| [Ordinary calibration](#chart-stop-kernel) | $x<q\le z$ | $2E_q/N_q$ | None | $B_m$ | $K(0)=1-T/B_m$ |
| [Partner correction](#chart-stop-partner) | Same | $2E_q/N_q+d_q$ | $-\log(1-A_*)$ | Add $\sum\max d_q$ | Same identity with its own $B_m$ |
| [A common range](#chart-stop-common) | Shifts including zero | $K\le M$ there | None | Use $u_j$ from both ends | $r_{j-1}\ge B_{j-1}(1-u_j)$ |
| [Both references](#chart-stop-joint) | One observed stop | Common integer counts | None | Propagate the two intervals | Sharp upper expression for the retained constraints |
| [Quarter from maxima](#chart-stop-kernel-quarter) | Unbounded $z$ | Either calibrated sum | $l$ | $A_*\le1-z^{-1/4+\epsilon}$ | Sufficient for $\liminf\Xi_z/l<1/4$ |

## A longer initial segment using one prime endpoint

### STOP.THM006 · The physical half-exponent bound {#STOP.THM006}

For every fixed $0<\theta<1/2$ one has
$$
 R(z^\theta)\gg_\theta X/l^2 .
$$
Here the origin and the increasing tests are essential. In particular a crossing sequence satisfies
$$
 \liminf\frac{\log Q}{l}\ge\frac12,\qquad
 \liminf\frac{\Lambda_z}{l}\ge\frac12 .
$$
A last pair would force $\liminf\Xi_z/l\ge1/2$. These statements give no upper estimate below $1/4$. The proof uses the classical prime progression input in [CH21.PROP007](#CH21.PROP007). No effective starting threshold is asserted.

**The prime input.** Put $Y=X/3$, fix a smooth nonnegative function $\psi$ of positive integral $c_\psi$ supported inside $(1,2)$ with $\psi(t)\le1/t$ for $t>0$, and weight primes $n$ by $\psi(n/Y)\log n$. Write $D=Y^{1/2-\delta}$ for fixed $0<\delta<1/2$. For every fixed $A,r>0$ the errors
$$
 E_d=\max_{(b,d)=1}
 \left|\sum_{\substack{n\ \mathrm{prime}\\ n\equiv b\bmod d}}
 \psi(n/Y)\log n-\frac{c_\psi Y}{\varphi(d)}\right|
$$
satisfy $\sum_{d\le D}\tau(d)^r E_d\ll_{A,r,\delta,\psi}Y/(\log Y)^A$, where $\tau$ counts divisors. We give the changes of parameters needed in the [smoothed progression proof](#EARLY.THM005), since an error merely of order $Y$ would be too large.

Write $u=\log Y$. For the unweighted sum replace the small-conductor cutoff there by $u^{A+12}$, and use the prime progression input with modulus exponent $A+13$ and error exponent $5A+100$. Partial summation costs $O_\psi(u)$ per class before summing over at most $d$ classes for each character. With the outside factor $O(u)$ and weight $1/\varphi(d)$ per primitive character, this gives $o(Y/u^A)$, including the principal term. The prime-power and short-factor errors are $O(D\sqrt Y\,u^3+Y^\delta D^2u^3)$ as in that proof. For each dyadic conductor band above the cutoff the bound per long box before the outside factor is
$$
 O_\psi\left(Yu\left(M^{-1}+Y^{-\delta/4}+M/\sqrt Y\right)\right)
 \qquad(M<d\le2M).
$$
Start the bands at the cutoff and truncate the last at $D$. Even after $O(u)$ boxes and $O(u)$ bands the required saving remains. The estimates precede the choice of reduced class. Finally $E_d\ll Yu^{O(1)}/d$ by direct counting. Split at $\tau(d)=u^F$, use the unweighted bound with exponent $A+Fr$ on the first part, and use $\sum_{d\le Y}\tau(d)^j/d\ll_j(1+u)^{2^j}$ with an integer $j>r$ and sufficiently large $F$ on the rest.

**Transferring the linear lower bound.** The events to sieve are $p\mid n+2$ at odd primes $p<Z$. On a square-free product $d$ of these primes, the intersection is a single reduced residue, of reference mass $1/\varphi(d)$. Consider independent indicator variables $J_p$ with these local masses $1/(p-1)$. Put
$$
 V(Z)=\prod_{2<p<Z}(1-1/(p-1))\sim\frac{\mathfrak S e^{-\gamma}}{\log Z},
 \qquad \mathfrak S=2C_2 .
$$
This product follows by dividing by the Mertens product, including the omitted prime two. Let $s=\log D/\log Z$. For $s$ in a fixed closed subinterval of $(2,3)$, and any fixed $\epsilon>0$, we construct a pointwise lower polynomial in the hits supported on $d\le D$, with expectation at least
$$
 \frac{\mathfrak S}{\log D}\big(2\log(s-1)-\epsilon\big).
$$
Its coefficients in the monomials $J_d=\prod_{p\mid d}J_p$ are bounded by $O_\epsilon((1+\log D)^C\tau(d)^2)$ for an absolute $C$. This support and coefficient assertion is what permits the prime input to be used.

Here are the construction details. Use the functions $U(s),L(s),W(s)$ of [SIEVE.THM001](#SIEVE.THM001), where $L(s)$ is the lower profile. Normalize polynomial expectations by $\log D/\mathfrak S$. Fix a large constant $B>4$ and work on $1\le s\le B$.

* On $1\le s\le2$ use zero below and the [upper square](#SIEVE.LEM001) above with local hit weights $1/(p-1)$ and divisor cutoff $\sqrt D/2$. The denominator $\sum_{d\le t}\prod_{p\mid d}1/(p-2)$ on odd square-free integers is $\sim\log t/(2C_2)$ by the convolution in [STOP.LEM002](#STOP.LEM002). Hence the normalized bounds are $0$ and $2+o(1)$ as required. At a recursion depth limit one can use this same pair for all $s$ with cutoff $\min(\sqrt D,Z)/2$, giving bounds of size $O(B)$. The square has support through $D$ and coefficients $\ll(1+\log D)^C\tau(d)^2$ by the same inversion.
* At $Y_0=D^{1/B}$ one can approximate both sides with normalized error $O(\exp(-c_0 B\log B))+o(1)$ for some $c_0>0$. Group the odd primes below $Y_0$ into blocks with log endpoints $2^{-i-1}\log Y_0,2^{-i}\log Y_0$ for $i\ge0$. Use even inclusion and exclusion through $m+2i$ for an upper polynomial $U_i$ on block $i$, and one extra degree for a lower polynomial $L_i$, taking $m$ the largest even integer at most $B/4$. The bounds are $\prod U_i$ and $\prod U_i-\sum_i(U_i-L_i)\prod_{j\ne i}U_j$, by telescoping nonnegative upper factors against true pass indicators. Each block has bounded total hit mass and pass product bounded away from zero by Mertens. Thus the relative expected gap costs at most a constant times $\sum_{j\ge m}C_0^j/j!$ for large $m$, by independence and the elementary symmetric sum bound. The support is at most $Y_0^{2m+6}\le D$, and coefficients have absolute value at most one by the disjoint degree conditions. The normalization costs $O(B)$. Also $U(B),L(B)=e^{-\gamma}B+O(\exp(-c_1B\log B))$ by the factorial estimates used in SIEVE.THM001.
* For $2<s\le B$ start at $Y_0$ and subtract first strikes in increasing order for $Y_0\le p<Z$. Each strike is $J_p$ times the pass indicator below $p$. Replace that indicator by the opposite polynomial bound with budget $D/p$ and cutoff $p$. This preserves the pointwise inequalities. At every step the primes introduced are strictly decreasing. Thus at fixed depth $k$ a given monomial can arise at most once per stopping depth, since the preceding primes must be its largest prime factors. Support stays within $D$, and coefficient bounds cost at most an additional factor $k+1$.

For completeness, the error from limiting the recursion tends to zero in the required order of limits. At fixed $B,k$ all residual budgets tend to infinity, being at least $D^{2^{-k}}$. In the independent expectation the child at $v=\log D/\log p$ carries weight $v/((v-1)(p-1))$. By Mertens the sum against any fixed bounded piecewise continuous profile on this range converges uniformly in the integration endpoint to the integral with weight $dv/(v-1)$. The delay identities $U'(s)=L(s-1)/(s-1)$ and $L'(s)=U(s-1)/(s-1)$ therefore give the correct parent profiles. On child exponents in $[1,2]$ any excess over the desired one-sided bounds is $o(1)$. On the rest, a one-sided error bounded by $E W(t)$ at child exponent $t$ propagates by at most
$$
 E\int_{\max(2,s-1)}^\infty W(t)\frac{dt}{t}
 \le (49/50)E W(s),
$$
using the stronger integral bound with $(t+1)/t^2$ in SIEVE.THM001. These assertions apply to both sides, since subtraction interchanges them. Taking upper limits in $D$ at each fixed depth, the maximum positive error divided by $W$ is therefore bounded after $k$ levels by
$$
 O\big((49/50)^k B e^B\big)+
 O\big(e^B\exp(-c_2 B\log B)\big)
$$
for some $c_2>0$. The first term uses the crude depth-limit bound and the second sums the starting errors geometrically. Choose $B$ large, then $k$ large at that fixed $B$. This proves the claimed polynomial bound, since $L(s)=2\log(s-1)$ on this range.

**Physical interpretation.** Set $Z=\lfloor z^\theta\rfloor+1$ and choose $\delta$ with $(1-2\delta)/\theta$ strictly between two and three. Such a choice exists for every $0<\theta<1/2$. Now $s$ tends to that interior value. Choose $\epsilon$ less than half its positive lower profile. Summing the lower polynomial over the weighted primes gives at least a constant times $Y/\log Y$, since its expectation is multiplied by $c_\psi Y$ and the coefficient bound allows the total error to be $o(Y/\log Y)$. Each prime carries weight $O(\log Y)$, so there are $\gg_\theta X/l^2$ actual prime endpoints $n$ with $n+2$ passing through $z^\theta$. The test at three forces $n\equiv-1\bmod6$. Both endpoints are in the required window for large $z$.

Between $x$ and $z^\theta$ for $\theta>\beta$, every paired population is at least this large by nesting, while $g(x)=o(X/l^2)$. There is no earlier crossing by [STOP.LEM001](#STOP.LEM001). Apply [STOP.THM001](#STOP.THM001) and then let $\theta$ increase to $1/2$. In [the product equivalence](#STOP.THM003) one may consequently take $c\le1/2$, and in [the prefix equivalence](#STOP.THM004) one may use $c\le\min(1/2,2-2\alpha)$. In both proofs the only change needed is to exclude a crossing before applying the signed estimate, which the fixed strict margin permits. ∎

| Problem | Window | Reference | Log term | Budget | Discrepancy or charge |
|---|---|---|---|---|---|
| [One prime endpoint](#chart-stop-anchor) | $X/3<n<2X/3$ | $n$ prime | $l^2$ | Test $n+2$ through $z^\theta$, fixed $\theta<1/2$ positive | $R(z^\theta)\gg_\theta X/l^2$ |
| [Physical crossing](#chart-stop-half) | Any unbounded sequence of crossings | Actual $Q$ | Divide by $l$ | Must pass every fixed earlier exponent below $1/2$ | $\liminf\Lambda_z/l\ge1/2$ |
