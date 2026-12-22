# How far can one prescribe the prime tests?

[The stopped grid](../Chapters/Static.md) · [Terminal charges](../Chapters/Terminal.md) · [One direction](../Chapters/Shifts.md) · [Alignment](../Chapters/Alignment.md) · [Reuse](../Chapters/Reuse.md) · [Variance at zero](../Chapters/Zero.md)

This is the independent physical-window audit for [Session 094](../../Sessions/094.md). The last two sections are proposals for a second reading. They are outside the registered results of this checkpoint.

## What changes with the exponent

The input from [PAIR.PROP001](../Chapters/Prices.md#PAIR.PROP001) is an eventual bound for every proper menu of at most two exclusions per prime. In the $N=6000$ calculation at $s=64/15$ we have $1-L(s)>.000018428$ and $1+U(s)<1.680908525$. Use the weaker strict thresholds $.000018$ and $1.681$. The [extra band](../Chapters/Scans.md#SCAN.THM003) reaches $\delta_*=15/64+2^{-21}$ with lower threshold $.000006$. The allowance $.003$ at $s=4.27$ and the threshold $1/1000$ in [the coding argument](../Chapters/Encoding.md) require their own rows. The latter uses $400/1707+2^{-25}$ with a strict lower threshold $.0010002$. In particular the new upper estimate does not give $1.680$ at $s=64/15$.

| Observation | Consequence of the prefix bound | Separate input |
|---|---|---|
| $H$ consecutive centres, $H=p^2-p-2$ | Test through $H^{\delta_*}$. At two the two roots coincide. | At the actual origin one prime endpoint gives a lower bound through each fixed $X^a$, $X=p^2$, $0<a<1/4$. |
| $H$ consecutive indices of centres $6k$, $H\sim z^2/6$ | The early estimate reaches $H^{\delta_*}$. Reaching $z^{2\delta_*}$ costs a bounded ratio in the prime cutoff. | The original terminal price uses the split at $z^{200/427}$, with the initial primorial restriction also imposed. |
| A side of length $J$ near an anchor | The same uniform estimate uses $J$ in place of $H$. | Deletions by the old family require a bound on the same side. The global prime-endpoint estimate gives no such local guarantee. |
| A specified history at zero | Any additional tests can delete only rows they strike. | The conserved sum comes from the three possible degrees after arithmetic filtering. Its sign depends on the twin count. |

In every case the physical strike remains divisibility at zero. A choice of the phase at which to read a histogram keeps the earlier physical decisions. Replacing those decisions by fresh uniform prime phases would change the experiment.

## The entry split and the seven grids

Set $l=\log z$, $X=z^2$, $\beta_0=200/427$, $\beta_*=2\delta_*=15/32+2^{-20}$ and let $w$ be the initial primorial cutoff in [STOP.LEM001](../Chapters/Static.md#STOP.LEM001). Put $x_i=\max(w,\lfloor z^{\beta_i}\rfloor)$. For the passage to $x_*$ take $v=H^{\delta_*}$ on the $k$ indices. Use empty menus at two and three. The count through $v$ is $\gg H/l^2$. The ratio $z^{\beta_*}/v$ tends to $6^{\delta_*}$. Each additional prime removes $O(H/(q l^2))$ by the histogram bound in STOP.LEM001, proved before using the early lower bound. Prime counting gives $\sum_{v<q\le x_*}1/q=O(1/l)$. Thus the remaining cost is $O(H/l^3)$, smaller than the available count. At the base split $z^{15/32}$ one can alternatively use the sequential sieve bound since $\log H/\log(z^{15/32})\to64/15$. The exact inequality $x_*\le H^{\delta_*}$ is unnecessary and generally false.

Nesting and the short initial estimates give $R'_q\gg H/\log^2 q$ through $x_*$, excluding any crossing there since $q/\log^3q\to\infty$ uniformly for $q>w$. Between $x_0$ and $x_*$ the paired peaks divided by the population are $O(1/q)$. All signed maxima, clipped readings and absolute signed readings on that segment together cost $O(1)$ for each choice of phases. The entering paired populations are both $\asymp H/l^2$. Hence changing the analytical split changes the physical log loss, extra demand price and separate local shortage by at most $O(1)$ each, keeping the same tie choices on the shared tail. The stop $Q$ and the total $\Xi_z$ themselves are unchanged. In a crossing argument the two-class bound now gives
$$
 \log Q\ge \beta_* l,\qquad
 \Lambda_z\ge \beta_* l-3\log l+\log\!\left(\frac{9C}{4\beta_*}\right)+o(1)
$$
by the same monotonicity of $Q/\log Q$ as in [STOP.THM001](../Chapters/Static.md#STOP.THM001). For [TERM.THM004](../Chapters/Terminal.md#TERM.THM004) with a quarter of residual charge, the two-class argument alone yields $\beta_*/8=15/256+2^{-23}$ in place of $25/427$. One can drop the initial $O(1)$ from the old selections, keeping the same polynomial on the remaining incidences.

The physical [prime-endpoint argument](../Chapters/Static.md#STOP.THM006) already gives the stronger lower limit $1/2$ in the crossing test and $1/16$ in the corresponding address example of [TERM.COR002](../Chapters/Terminal.md#TERM.COR002). First fix an exponent strictly below $1/2$, then take the lower limit, then increase that exponent. Neither route produces a lower bound at cutoff $\sqrt z$ itself. The permitted endpoint $c=1/2$ of the product equivalence uses a strict saving on the subsequence being tested.

**Finite arithmetic.** The table shows the two floors before taking the maximum with $w$. I checked $j^{427}\le z^{200}<(j+1)^{427}$ and $k^{32}\le z^{15}<(k+1)^{32}$ by integer arithmetic. For these sizes $\log z<12$, so $z^{2^{-20}}\le(1-12\cdot 2^{-20})^{-1}$. In fact $z^{15}2^{672}<((k+1)(2^{21}-36))^{32}$ holds in every column. Thus $k$ remains the floor even after increasing $15/32$ by any amount through $3\cdot2^{-21}$, covering both $\beta_*$ and the wider band proposed below. These are the seven [terminal experiments](../Checks/static_scan.py), plus the other two sizes in [the four frozen-entry experiments](../Checks/static_products.py).

| $z$ | 43 | 250 | 1000 | 5000 | 8192 | 10000 | 30000 | 100000 | 131040 |
|---|---|---|---|---|---|---|---|---|---|
| $j$ | 5 | 13 | 25 | 54 | 68 | 74 | 125 | 219 | 249 |
| $k$ | 5 | 13 | 25 | 54 | 68 | 74 | 125 | 220 | 250 |

Neither 220 nor 250 is prime. All nine splits therefore have the same prime initial segment under either convention. Retain the supplied cutoffs and the original replay code. This check compares the lists of prime tests only. It does not rerun or replace the frozen-entry and moving-entry enumerations. In [STOP.THM005](../Chapters/Static.md#STOP.THM005) any recalibration must also use the specified split in the initial populations and the normalizing factors. Here the entering populations also agree because the lists agree.

## Alignment, reuse and the conserved variance

Write $X=p^2$, $H=X-p-2$, $L=\log H$ and $M=H/L^2$ in this section. Distinguish the exponent $a$ for the global prime cutoff $w=H^a$ from the exponent $b$ for a local list of length $J$. The tilt of [EXCH.THM002](../Chapters/Exchange.md#EXCH.THM002) is still $L/16$.

* At $a=\delta_*$ the elementary entry proof of EXCH.COR001 gives $V_Q\to(2a)^2$ and $\lambda=\log(1/(2a))/8$. The lower exponents on the surviving sites and the number of names are $1-\lambda$ and $a-\lambda$, before vanishing errors. The mean exceptional fraction is at most $H^{2\lambda-a+o(1)}$. In particular the earlier rounded exponents still work. The eight-label upper bound uses $5a>1$. Under a physical void each site must have at least one label. Thus $1\le D\le8$, and the seven positive moments plus total mass still determine the law of $D$. This statement uses uniform repeated queries of a hidden site, with replacement.
* The global arguments of [ALIGN.LEM001](../Chapters/Alignment.md#ALIGN.LEM001) through ALIGN.THM001 work for any **fixed** $15/64\le a<1/4$. Choose $\epsilon<1/4-a$ sufficiently small in the prime-endpoint supply. The resulting $\gg_\epsilon M$ sites with at most three labels above $X^{1/4-\epsilon}$ pass through $w$. Hence $N\gg_a H/L^5$ for a maximizing set $R$, $\sum_{q\in R}1/q\gg_a L^{-3}$, $|R|\gg_a H^a/L^3$ and the mean exceptional fraction is $O_a(L^6/H^a)$. The displacement bound still uses diameter $\exp(H^a/L^9)$. If the early bound is used here with $a>\delta_*$, one must replace its invocation by the same prime-endpoint supply. The constants may depend on $a$. A different $w$ may select different anchors, so one cannot assert simultaneous bounds on a single maximizing set for every $a$.
* Preserve the distinct supply at $X^{3/20}$ in ALIGN.THM003. For a transfer to the earlier maximum, a sole private label $q$ of a new site must exceed the **chosen** $w$. Neither the count of such labels nor their separation from $X^{3/20}$ implies this. The lower-cutoff alternative in ALIGN.COR003 remains necessary.
* In [REUSE.THM002](../Chapters/Reuse.md#REUSE.THM002) the variable in the formula $1-(b/u)^2$ is the **local** exponent, because the probability uses the actual sites passing through $J^b$. Keeping $b=100/427$ preserves the current [illustration](../Figures/reuse.svg) and [rational checks](../Checks/reuse.py). At $b=15/64$, the square-root limit, adjacent limit, mean fraction of earlier levels and first-name allocation fraction for $k=o(n)$ would instead be $799/1024$, $3871/4096$, $2401/4096$ and $225/4096$. At $b=\delta_*$ the corresponding exact formulas are $1-4b^2$, $1-b^2$, $(1-b)^2$ and $b^2$. The concentration and named-prime estimates still use $5J<w$ on the intermediate levels. The long-scale argument for one fixed population needs the additional check below.
* In [REUSE.THM005](../Chapters/Reuse.md#REUSE.THM005) and [ZERO.COR002](../Chapters/Zero.md#ZERO.COR002) choose $\epsilon>0$ small enough to ensure $1/4-\epsilon>\max(a,b)$ when using both cutoffs. The tests in $R$ cost $O(M/L)$ on the filtered population. Each such site passes through the local cutoff for every shell, and each aligned anchor is outside the filtered set under a void. The fixed shell conclusion uses its own positive reciprocal allowance. It gives no lower bound for arbitrary histories. The degree argument itself needs only $0<\epsilon<1/20$ and the stated filter. Every removed site has degree one or three, so the unnormalized variance excess in [ZERO.THM001](../Chapters/Zero.md#ZERO.THM001) remains exactly $3T$ at every history. It is also $3T$ if the early list or the maximizing set changes and the new filter retains all twins. The normalized excess is defined only for nonempty populations. No multiplication of these identities proves $T>0$ beyond the finite ranges already certified.

## Proposal for independent review · An explicit replacement exponent

The following stronger calibration is outside the reader for this checkpoint. Use the same argument as [SCAN.THM003](../Chapters/Scans.md#SCAN.THM003) and set
$$
 b_0=15/64,\quad b=b_0+2^{-21},\quad
 \gamma=2^{-23},\qquad b'=b+2\gamma=b_0+3\cdot2^{-22}.
$$
With $J$ consecutive sites and any proper menus of cap two, write $V(t)$ for their product density through $t$. At $J^{b_0}$ the guaranteed count exceeds $.000018\,J V(J^{b_0})$. In either of the progressions struck at a further $q\le J^{b'}$, keep the tests through $J^{.179}$. The progression has length $J/q+O(1)$ and the step is a unit through this cutoff. Since $4.27\cdot .179<1-b'$, the upper bound $1.680$ at $4.27$ applies uniformly. By Mertens, summing over $J^{b_0}<q\le J^{b'}$ costs in units of $J V(J^{b_0})$ at most
$$
 2\cdot1.680(b_0/.179)^2\log(b'/b_0)+o(1)
 \ \le\ \frac{590625}{33597423616}+o(1)<.0000176 .
$$
The rational bound uses $\log(1+t)\le t$. At least $.0000004\,J V(J^{b_0})$ sites therefore survive the enlarged band for all sufficiently large $J$. Their proportion in the smaller reference $J V(J^{b'})$ is at least as large. The constants here need only the registered millionth bounds from PAIR.PROP001.

**Apply this to [ALIGN.THM002](../Chapters/Alignment.md#ALIGN.THM002) and [REUSE.LEM001](../Chapters/Reuse.md#REUSE.LEM001).** Take $a=b$ for the global cutoff. At every dyadic length in the respective ranges the guaranteed count is at least $2cJ/\log^2 J$ through $J^{b'}$, with an absolute $c>0$. Count bad starts where the primes of $R$ remove more than $cJ/\log^2 J$ of those sites. Use the existing upper square through $J^{\varepsilon/48}$, which still lies below both $J^{b'}$ and $H^a$. Hence every progression modulus in the expanded square is coprime to every member of $R$, even if the longer local test itself meets some of $R$. The same bound $O_\varepsilon(H\sigma/J^{1-\varepsilon})$ holds. Summing over signs and dyadic scales still leaves $o(N)$ bad anchors. For reuse, outside the additional maximal-function exception, the inner distance $J^{b+\gamma}$ contains $O(J^{b+\gamma}\log L)$ possible old names. Above $J^{b'}$ they can together remove at most
$$
 O\left(J^{b+\gamma}\log L\,(J^{1-b'}+1)\right)=o(J/\log^2 J)
$$
by division into turns. Indeed $J\ge L^{4+\delta}$ for fixed $\delta>0$ and $b'-b-\gamma=\gamma>0$. Even $J^{b+\gamma}$ further names have insufficient capacity. Under a void, more than this many distinct new names are needed on each side. The neighbourhood statement dispenses with the inner-distance count. No assertion of disjointness between adjacent scales follows.

**A single global population across long scales.** The same calculation accommodates each fixed $b\le a<b'$. Choose $0<\eta<1/10$ with $a/(1-\eta)<b'$. For every $J\ge H^{1-\eta}$, $J^b\le H^a\le J^{b'}$ when $J\le H$. The preceding lower bound leaves $\gg J/L^2$ sites passing through $H^a$. On a prescribed residue at $q\in R$, the interval has length $J/q+O(1)\gg H^{.39}$ in its progression parameter. Sieve at a sufficiently small fixed power of $H$ to get $O(J/(qL^2))$ sites. Deleting all of $R$ therefore costs only $O(J/L^3)$. This gives the common population needed by [REUSE.THM003–004](../Chapters/Reuse.md#REUSE.THM003). For a larger global exponent below $1/4$ those local arguments can still use the common population through $H^b$ passing $R$. Its assignments are guaranteed above $H^b$ only. The global prime-endpoint supply alone cannot move that guarantee to $H^a$.

## Proposal for independent review · Where a large terminal cost must occur

Use the notation of [TERM.LEM002 and TERM.COR001](../Chapters/Terminal.md#TERM.LEM002) on the physical grid. Fix a sequence with
$$
 \liminf \frac{U L^4}{X\ell}\ge p_0>0,\qquad
 X=z^2,\quad l=\log z,\quad L=2l,\quad \ell=1+\log L.
$$
This is an additional population hypothesis. In fact it already excludes an eventual crossing on this sequence, since a crossing gives $U<g(Q)\le g(x)=o(X\ell/L^4)$. Put $A=512C_2/p_0$. Write $\Phi_A$ for the piecewise bound of TERM.COR001, so that
$$
 \Phi_A(t)=
 \begin{cases}
 0 & t=0,\\
 t(2+\log(A/t^2)) & 0<t<\sqrt A,\\
 2\sqrt A & t\ge\sqrt A .
 \end{cases}
$$

At each $x<q\le Q$ choose **one** phase and any subset $B_q$ of its paired incidences just before the test. Each site is counted at most once at this test. Let $n_v$ count the selected incidences at centre $v$ and $E_B=\sum_q |B_q|/R_q$. Suppose a nonzero integer polynomial $P$ of degree $d=o(l^3)$ has $q\mid P(v)$ at every selected incidence. Allow this polynomial to depend on $z$. With $\mathcal H_X(P)=\sum_j|c_j|X^j$ for its coefficients $c_j$, put
$$
 \lambda=\limsup\frac{\log\mathcal H_X(P)}{l^2}.
$$
Then the proposed sharpened estimate is
$$
 \limsup E_B/l\ \le\ \Phi_A(\lambda).
$$
In particular when all extra charges just after each test satisfy this hypothesis, it gives $\limsup\Xi_z/l\le\Phi_A(\lambda)$ by (T1), since $\log(R/U)=O(\log l)$. For an address covering just a selection of terminal sites it bounds only the price of that selection. The distinction between these two incidence families is essential.

**Proof.** Rank the $R$ initial sites in reverse order of departure, with the $U$ terminal sites first. A centre at rank $j$ contributes at most $1/\max(j,U)$ per selected incidence. The sum of the squares of these weights is at most $2/U$. This applies also to a site that leaves on the test in question. Any one integer root of $P$ costs at most $\sum_{x<q\le Q}1/R_q=O(l^{-2})$ by the stop. Roots thus contribute $o(l)$ altogether.

Fix $\beta_0<\theta<1$. For the selected incidences through $z^\theta$ the sum of squared degrees is $O_\theta(H/l^2)$. The diagonal follows from the one-class histogram bound and bounded reciprocal prime sum above $x$. For $q\ne r$ the four progressions have length $H/(qr)+O(1)\gg z^{2-2\theta}$. All sites pass the primes from five through $x$, so testing through a sufficiently small fixed power of $z$ on these progressions gives $O_\theta(H/(qr\,l^2))$ by [CH25.LEM002](../../Chapters/CH25.md). Again the reciprocal sums are bounded. By Cauchy these early charges cost $O_\theta(\sqrt{H/(Ul^2)})=O_\theta(l/\sqrt{\ell})=o(l)$ in all. This is where the population assumption matters.

For the remaining primes, every nonroot site has at most $D_\theta=\lfloor\log\mathcal H_X(P)/(\theta l)\rfloor$ charges by divisibility. The squared degrees have the same allowance $V=(384C_2+o(1))H\ell/l^2$ as in [STOP.COR001](../Chapters/Static.md#STOP.COR001). That proof uses the stable arithmetic prefix of each intersection and a single phase at each prime, so applies to arbitrary selected phases. Apply the integral optimization in (T7) on the common ranks with $V/(2Ul^2)\le A+o(1)$ and $\limsup D_\theta/l\le\lambda/\theta$. This gives $\Phi_A(\lambda/\theta)$ at every fixed $\theta$. Let $\theta$ tend to one by continuity. If no height bound is available, retain the unrestricted $2\sqrt A$. There is no estimate uniform up to the moving endpoint in the earlier two-prime bound.

The numerical example $t=1/64$ of TERM.COR001 now permits $\lambda\le1/64$, or $\limsup\log(1+|r|)/l^2\le1/128$ for a simultaneous address using $P(v)=(v-r)^2-1$. The strict population threshold remains $p_0>2097152 e^{-14}C_2$ in that example. The bound without the displayed population hypothesis stays as in TERM.COR002.

**How many different primes can carry this price?** Let $\mathcal Q$ be any subset of the late primes supporting the chosen incidence sets. It can depend on the observed arithmetic. Write $i(q)=\lfloor\log(z/q)\rfloor$, $I=\{i(q):q\in\mathcal Q\}$ and
$$
 \nu_z=\frac{l}{\ell}\sum_{q\in\mathcal Q}\frac{1}{q(1+i(q))},
 \qquad \rho_z=\frac1\ell\sum_{\substack{i\in I\\1\le i\le l}}\frac1i .
$$
Then $\nu_z\le\rho_z+o(1)\le1+o(1)$. One can replace $A$ by $\nu A$ in the bound for $E_B/l$, where $\nu=\limsup\nu_z$. At $\nu=0$ the normalized price tends to zero even without a height bound.

To compare the two weights, fix small $\eta>0$. Each integer band with $0\le i\le\eta l$ has reciprocal prime sum at most $(1+o(1))/((1-\eta)l)$ by partial summation of the prime number theorem. The bound is $O(1/l)$ on the remaining bands above the entry prime. Their total contribution to $\nu_z$ is $O_\eta(1/\ell)$, as is that of $i=0$. Letting $\eta$ decrease to zero proves the comparison.

In [the ordered two-prime calculation](../Chapters/Static.md#STOP.COR001), restrict the first prime to $\mathcal Q$. Bounded $i+j$ and $i+j>\eta l-2$ still cost $O_\eta(H/l^2)$ for fixed lower cutoff. In the remaining range the paired estimate has coefficient $384 C_2+o(1)$ as the lower cutoff tends to infinity. For $i\ge1$ the sum of $(i+j)^{-2}$ over all $j\ge0$ is at most $1/i+1/i^2$. The terms with $i=0$, $j\ge1$ have bounded sum. Pay the bound $(1+o(1))/((1-\eta)l)$ for the reciprocal sum of the **second** prime in each band. For the first prime use its actual weight $1/q$. Replacing $1/i+1/i^2$ by $1/(1+i)$ adds an error $O(1/i^2)$, summable over $i\ge1$ at cost $O(1/l^2)$ after both prime sums. Thus the squared degrees cost at most $(384C_2\nu+o(1))H\ell/l^2$ on letting $\eta$ decrease to zero. Apply the same rank bound.

In particular $o(\log l)$ dyadic groups $2^j\le\log(z/q)<2^{j+1}$, with or without the final interval $\log(z/q)<1$, supply only $o(l)$ price. Each group costs at most a constant in the harmonic sum. If $E_B\ge(c-o(1))l$ with $c>0$, set $\kappa=c^2p_0/(2048 C_2)$. The unrestricted bound applied on a subsequence realizing the smallest weight gives $\nu_z\ge\kappa-o(1)$, so $\kappa\le1$. For every fixed $0<\delta<\kappa$, eventually
$$
 |\mathcal Q|>z\exp\!\left(-l^{1-\kappa+\delta}\right).
$$
Indeed set $h=l^{1-\kappa+\delta}$. If there are at most $ze^{-h}$ names, primes above $ze^{-h/2}$ contribute at most $(l/\ell)e^{-h/2}=o(1)$ to $\nu_z$. For the rest the harmonic sum starts at $\lfloor h/2\rfloor$, giving at most $(\log l-\log h+O(1))/\ell=\kappa-\delta+o(1)$. This contradicts the required weight. The assertion counts selected prime tests under the given population hypothesis. It asserts no comparable supply of actual physical departures in a void.

**Shuttle to signed and clipped readings.** Let $m$ integers $t_j$ be available, chosen even after inspecting all physical histograms. At each test choose any one of them. Use
$$
 P(v)=\prod_{j=1}^m ((v-t_j)^2-1),\qquad
 \log\mathcal H_X(P)\le 2\sum_{j=1}^m\log(1+X+|t_j|).
$$
The norm bound follows by submultiplicativity. Every paired incidence of the selected phases is covered. Apply the estimate to **all** of those incidences. Each clipped reading is bounded by the paired count divided by $R_q$. A signed reading has the same upper bound, and the negative contributions sum in magnitude to $O(1)$ by the individual histogram bound for $q>x$ and the early absolute bound for $q\le x$. If $\sum_j\log(1+X+|t_j|)=o(l^2)$ then $m=o(l)$, and both total readings are $o(l)$ uniformly. This includes any $m=o(l)$ directions of polynomial size.

Consequently, if a partition of the whole tested list into $o(l)$ disjoint consecutive blocks is available in [SHIFT.THM001](../Chapters/Shifts.md#SHIFT.THM001) and the permitted integer directions have polynomial size, its unrounded disjoint price differs from $\Xi_z$ by $o(l)$. Indeed each block can choose its own maximizing direction and the preceding estimate applies to those choices jointly. The statement changes no prior strike and requires no equality between the signed and paired maximizing residues. It makes no prediction of $\Xi_z$ on sequences failing the population hypothesis.
