# Can the same centre pay twice?

At the prime $130639$ two different residues tie for the largest reading. Each asks for 793 extra places. Each can draw on 802 actual twin centres. Taken together they would be short by 424. At this prime a maximum requires just **one** of the two residues. The entire shortage disappears.

Two other primes, $4987$ and $4999$, each need 77 places in a smaller experiment. Neither has a choice of residue. Both need the centre $635730$, and one unit really does go unpaid. Later we will [draw two prime names at one centre](#partners) to see how much the reuse of that centre reveals.

![A single prime offers two tied classes. Different primes require two classes simultaneously. In the first example the common part has 442 sites and either class has room. In the second one common site forces a collision.](../Figures/terminal.svg)

## What is being charged?

Use the [fixed grid and the original stop](#static). Follow the centres $v=6k$ with $z<v-1<v+1\le z^2$, keeping a centre until a tested prime first divides either endpoint. At each tested prime $q$, let $F_q(a)$ be the number of endpoints of still intact pairs in residue $a$ before the test. The sites and their partners stay fixed. Only the residue being read varies.

### TERM.LEM001 · Departures and extra demand {#TERM.LEM001}

Write $R_q$ for the population just before $q$. On any consecutive final part of the charged list, let $R$ be its entering population and $U$ its leaving population. Denote the latter set of centres by $\mathcal C$. A stop at a crossing can leave sites which will disappear later. Only continued sieving to $z$ certifies true twins. Put
$$
 d_q=F_q(0),\qquad M_q=\max_a F_q(a),\qquad
 e_q=M_q-d_q,\qquad E=\sum_q e_q/R_q .
$$
Choose one maximizing phase $a_q$ per prime. At least $e_q$ of its centres survive the current test, since at most $d_q$ depart. At the end the possible places are
$$
 A_q=\{v\in\mathcal C:\ v-1\equiv a_q\ \text{or}\ v+1\equiv a_q\bmod q\}.
$$
We can omit the rows with zero demand. The demand uses **paired** maxima. It does not optimize the signed difference with the separate endpoint population.

For the late part $x<q\le Q$, where $x=\max(w,\lfloor z^\beta\rfloor)$, $\beta=200/427$, write $l=\log z$. Then
$$
 \boxed{\Xi_z=\log(R/U)+E+O(1).} \tag{T1}
$$
In particular the first term survives even if every extra demand can be met.

**Proof.** By [the initial estimates](#STOP.LEM001) the earlier signed maxima cost $O(1)$ in total, the late individual deductions are bounded in sum by $O(\sum_{x<q\le z}1/q)=O(1)$ and $d_q/R_q\ll l^{-3}$ throughout the late part. Thus $M_q/R_q-2\max_a p_q(a)\le\chi_q\le M_q/R_q$ gives the required comparison without identifying the two maximizing residues. Each $d_q$ counts centres, since $q>2$. Multiplying $1-d_q/R_q$ gives $U/R$. The error in replacing $\sum d_q/R_q$ by $\log(R/U)$ is $O(l^{-3}\log(R/U))=o(1)$, since $1\le U\le R\le z^2$ eventually. ∎

## Which sites can carry the extra units?

### TERM.THM001 · Exact capacity and the price of waiting {#TERM.THM001}

A row $i$ needs $e_i$ integer units from a set $A_i$. A site $v$ accepts at most $k_v$ units, and at most **one from each row**. Demands and capacities are nonnegative integers. For a finite row set $I$ define
$$
 h_J(v)=\#\{i\in J:v\in A_i\},\quad
 D(J)=\sum_{i\in J}e_i-\sum_v\min(k_v,h_J(v)),\quad
 W(I)=\max_{J\subseteq I}D(J).
$$
The minimum number of unpaid units is $W(I)$. For prices $0\le w_1\le\cdots\le w_m$ per unpaid unit set $w_0=0$ and $I_j=\{j,\ldots,m\}$. The minimum unpaid price is
$$
 W[w]=\sum_{j=1}^m(w_j-w_{j-1})W(I_j). \tag{T2}
$$
One assignment realizes the minima on every suffix.

**Proof.** The site sum bounds the number that can be paid to $J$. To attain the corresponding lower bound on shortages, start at all unsatisfied rows. Follow unused row-to-site edges and used site-to-row edges. If a site with remaining capacity is reached, reverse a simple path to it. Only the initial row gains a unit. The number of units is finite. At termination take $J$ to be the reached rows. Every reached site is full with payments to $J$ alone. At an unreached site every incident row of $J$ already receives a unit there. Thus exactly the site sum is paid to $J$. All other rows are satisfied.

Introduce rows in reverse order of price. An augmentation starting in the old suffix would increase its total even after deleting the new row, contradicting optimality on the suffix. Augmenting from the new row keeps every old total unchanged. The resulting assignment minimizes all suffix deficits. Paying the successive price increments on each suffix proves (T2). ∎

### TERM.THM002 · One cut and one assignment for every restriction {#TERM.THM002}

Introduce **all** the alternative rows, one for each maximizing residue of every prime with positive excess. Call the expanded list $\mathcal A$. Choose any cut $C$ attaining $D(C)=W(\mathcal A)$. Then
$$
 \boxed{ W(I)=W(I\cap C)\qquad(I\subseteq\mathcal A). } \tag{T3}
$$
This holds on every price suffix. More strongly, we can fix payments to **all rows outside** $C$ once and for all. They will be fully paid and will fit beside every feasible assignment inside $C$, including after any row deletions, demand decreases and site capacity increases.

**Proof.** In an optimal expanded assignment every row outside $C$ must be paid in full, since the total shortage is already forced on $C$. At each site the payment to $C$ must attain $\min(k_v,h_C(v))$, since these upper bounds sum to the amount paid to $C$. Retain the outside payments. They use at most $(k_v-h_C(v))_+$ positions at $v$. An arbitrary inside assignment at the old capacities therefore fits. For any restriction keep just the requested outside rows and delete any surplus payments on them. If capacity increases to $k'_v$, the inside payment is bounded by $\min(k'_v,h_C(v))$. This leaves at least as many places as before for the fixed outside payments. Thus an optimal inside assignment extends, and any assignment restricts. This proves both inequalities in (T3), including for arbitrary nonnegative prices. ∎

**Which cut is smallest?** At each site the incremental return from one additional row decreases as more incident rows are present. Thus
$$
 D(B\cap C)+D(B\cup C)\ge D(B)+D(C).
$$
Two maximum cuts therefore have maximum intersection and union. Their common intersection over all maximizers is the unique least cut. It consists exactly of the rows whose removal decreases $W$. Indeed removal costs nothing if a maximizer omits the row. The terminal search of [TERM.THM001](#TERM.THM001) finds this least cut. Every optimal cut contains all unsatisfied rows. From any row in that cut, an unused incident edge must lead to a site filled entirely by the cut, by equality in the site bounds. Hence reachability stays inside every optimal cut, and itself gives a maximizer.

### TERM.PROP001 · A simultaneous worst choice with unequal prices {#TERM.PROP001}

Group the alternative rows by prime, allowing exactly one choice from each group $G$. Give a site a trial price $y_v$ chosen from zero and the distinct row prices. For row $i$ form the list of $\min(y_v,w_i)$ for $v\in A_i$. If necessary pad the list to size $e_i$ with copies of $w_i$. Let $B_i(y)$ be the sum of its smallest $e_i$ entries. Then the **largest** optimal unpaid price over all choices is
$$
 \boxed{\max_y\left(\sum_G\max_{i\in G} B_i(y)-\sum_v k_v y_v\right).} \tag{T4}
$$
To use (T3) first, replace the alternatives outside $C$ by options of demand zero. A group with such an option still has a legal choice even if the cut omits it entirely.

**Proof.** For a fixed selection, consider the rows $I_t$ with $w_i\ge t>0$. By (T2) the unpaid price is $\int W(I_t)\,dt$. For any set of sites $S$,
$$
 W(I_t)=\max_{S}\left(\sum_{i\in I_t}(e_i-\#(A_i\setminus S))_+
                      -\sum_{v\in S} k_v\right).
$$
Indeed in $D(J)$ one may subtract either the capacity or the incidence count at every site and maximize. With $S$ the sites charged their capacities, the remaining maximization chooses the positive rows independently.

Setting $S=\{v:y_v\ge t\}$ and integrating gives a lower bound. Each row contributes $B_i(y)$, since at level $0<t\le w_i$ the number of its selected smallest entries reaching $t$ is exactly $(e_i-\#(A_i\setminus S))_+$. Equality can be attained simultaneously. The least maximizing row sets $J_t\subseteq I_t$ shrink with increasing $t$ by (T3) applied to nested lists and the least-cut property. For these sets take $S_t=\{v:h_{J_t}(v)>k_v\}$. This realizes equality in the site choice and the sets shrink too. They change only at row prices and are realized by the stated $y_v$, up to endpoints of integration. Finally, maximizing over both selections and prices permits either order, giving (T4). ∎

The same interchange can fail for a **best** selection. On four sites of capacity one take two groups with alternatives $\{1,2\},\{3,4\}$ and $\{1,3\},\{2,4\}$, each needing two units at price one. Any choice overlaps once, so the minimum unpaid price is one. But at each trial vector the cheaper row of each group costs at most half the sum of all four prices. Subtracting the site price gives a maximum of zero. These are abstract incidences. Arithmetic classes have additional restrictions.

| Problem | Window | Reference | Price | Budget | Deficit |
|---|---|---|---|---|---|
| [One assignment](#chart-term-capacity) | Rows $I$ | Terminal sets | Unit | Site capacities $k_v$ | Exactly $W(I)$ |
| [All suffixes](#chart-term-weight) | Ordered rows | Same | Nondecreasing $w_i$ | One assignment | (T2) |
| [Tied maxima](#chart-term-cut) | All restrictions | Expanded rows | Any nonnegative | One fixed outside assignment | (T3) |
| [Least obstruction](#chart-term-least) | All rows | Maximum shortage | Unit | One alternating search | Essential rows exactly |
| [Worst selection](#chart-term-worst) | One row per group | Trial site prices | $w_i$ | Charge $\sum k_v y_v$ | (T4) |
| [Best selection](#chart-term-best) | Four sites | Two partitions | One | Four single places | Minimum one, reversed bound zero |

## Seven windows and two sorts of obstruction

### TERM.EX001 · Finite shortages on the original history {#TERM.EX001}

Here all tests $w<q\le Q$ count. There is no crossing in these seven windows. Each row of the chart gives the total $e=\sum e_q$ with one choice per prime, the deficit with **all** tied rows present, the range with one choice per prime and the fraction of these choices having positive deficit. Each site has capacity one. With two places the entire expanded list fits in every case.

| $z$ | Terminal sites $U$ | Demand $e$ | Expanded deficit | Actual deficit | Fraction short |
|---|---|---|---|---|---|
| [$43$](#chart-term-grid-43) | 50 | 25 | 2 | 0 | 0 |
| [$250$](#chart-term-grid-250) | 814 | 318 | 0 | 0 | 0 |
| [$1000$](#chart-term-grid-1000) | 8,134 | 2,010 | 1 | 0 to 1 | $1/4$ |
| [$5000$](#chart-term-grid-5000) | 130,386 | 21,081 | 21 | 1 | 1 |
| [$8192$](#chart-term-grid-8192) | 309,384 | 44,014 | 1 | 0 to 1 | $1/2$ |
| [$100000$](#chart-term-grid-100000) | 27,411,455 | 2,726,044 | 0 | 0 | 0 |
| [$131040$](#chart-term-grid-131040) | 44,827,905 | 4,357,035 | 424 | 0 | 0 |

**How to reproduce the counts.** Give each pair its first failing prime by striking the two progressions $6k\equiv\pm1$ at each prime from five. Use infinity for a survivor. At $q>w$ retain exactly indices with first failure at least $q$. Count them by $6k-1\bmod q$ in a histogram $n$. Then $F_q(a)=n(a)+n(a-2)$ with cyclic indexing. Keep every maximizing residue. Verify $10q(R_q-d_q)\ge7H\lceil\log_2(q+1)\rceil$ at every step. This implies passage since $e^{7/10}>2$ by the first five terms of its series.

Enumerate the two progressions of each retained positive row among the terminal sites. Find payments by [augmenting paths](#TERM.THM001). Check each payment against the progression and both capacities, then check that the deficit equals demand minus available places on the reached rows. For every subset of these rows, compute the available places from the numbers of sites with each incidence pattern. For each choice of phases on the reached primes take the maximum deficit of any retained subset, including the empty set. All other primes multiply every frequency by the same factor by (T3). Thus choices are counted exactly even where there are more than $10^{100}$ of them.

**One cut at a time.** At $z=131040$ the expanded demand is $4511183$ and $4510759$ units fit. Only two rows are reached. At $q=130639$ we have $M_q=802$, $d_q=9$. Phases $76859,76861$ each contain 360 private sites and share 442. Their combined shortage is $2\cdot793-1162=424$. Either row alone fits.

At $z=5000$ two of four alternatives at $4679$ have 78 sites each, intersect in 44 and need 66 apiece. Together they account for 20 unpaid units. The other component consists of phases $2380$ and $856$ at $4987$ and $4999$. Their 77-site sets have union of size 153. They are compulsory and give the remaining unit.

At $z=1000$ the two rows at $(983,678)$ and $(997,140)$ require all their 27 and 28 places, respectively. Their common centre is $178602$. Replacing either phase suffices. At $z=8192$ phases $3120$ at $8161$ and $6447$ at $8179$ need 104 and 109 places and meet at $54118710$. Only the former has an alternative.

<!-- terminal-lab -->

These are finite calculations. They give no uniform bound on the number of places needed at a growing sequence of stops.

## From missing places to signed discrepancy

### TERM.THM003 · An exact threshold with sublogarithmic capacity {#TERM.THM003}

Return to $x<q\le Q$. Use the prices $w_q=1/R_q$ and constant integer capacity $k\ge1$. Write $W_k$ for unit deficit and $W_k[w]$ for its priced version, with minimization as in (T2). Then
$$
 0\le E-W_k[w]\le k,\qquad
 \boxed{\Xi_z=\log(R/U)+W_k[w]+O(1+k).} \tag{T5}
$$
In particular for $k=o(l)$ either expression gives the same lower limit after division by $l$, for any consistent tie choices. A sufficient condition for the [strict quarter](#STOP.THM001) along an unbounded sequence is
$$
 W_k[w]=o(l),\qquad \frac{\sum e_q-W_k}{k}\ge Rz^{-1/4+\epsilon}
$$
for a fixed $\epsilon>0$ and $k=o(l)$.

**Proof.** Each assigned unit costs at most $1/U$, and there are at most $kU$ of them. Use (T1). The second hypothesis gives $U\ge Rz^{-1/4+\epsilon}$. This proves the assertion and excludes a crossing eventually on that sequence. Conversely if twins end, eventually $T=0$, a crossing occurs and $U\sim H\log Q/Q$ by the negligible last loss. Since $R\asymp H/l^2$, even a perfect allocation then leaves $\log(R/U)\ge\beta l-3\log l-O(1)$. ∎

**Finite signed refinement.** On any final part with $U>0$ and entering individual population $N$, put $\psi(r)=1/r-2/(N-R+r)$. It is nonnegative and decreasing on $[U,R]$ because $N\ge2R$. At least one individual leaves for each lost pair. Hence $N_q\le N-R+R_q$ and $E_q(a)\ge F_q(a)$ give $\chi_q\le M_q\psi(R_q)$. Integrate the decreasing function over each departure interval to pay for $d_q$, then pay for $e_q$ by (T2) at prices $w'_q=\psi(R_q)$. This gives
$$
 \sum_q\chi_q\le\log(R/U)-2\log\frac{N}{N-R+U}
                  +W_k[w']+kU\psi(U).
$$
For a tighter finite estimate replace the last term by $\sum_j(w'_j-w'_{j-1})\min(kU,\sum_{i\ge j}e_i)$ with $w'_0=0$. Each suffix can pay at most that many units.

### TERM.EX002 · Three levels of information on the same seven grids {#TERM.EX002}

Keep the individual credit, enter just after $x$, and retain the exact early cost $A=\Xi_z^{\le x}$. Put $I=\log(R/U)-2\log(N/(N-R+U))$. Let $b$ be the **largest actual** unit deficit for one choice per prime at capacity one on the complete list in [TERM.EX001](#TERM.EX001). Restricting to the late tests can only reduce that deficit. Each of the following bounds the full price from above.
$$
\begin{aligned}
 C_{\mathrm{places}}&=A+I+(U+b)\psi(U),\\
 C_{\mathrm{extra}}&=A+I+\sum_{x<q\le Q} e_q\psi(R_q),\\
 C_{\mathrm{peaks}}&=A+\sum_{x<q\le Q} M_q\psi(R_q).
\end{aligned}
$$
The first uses only a capacity certificate once the endpoint counts are known. The second keeps the actual demand at each prime. The third retains each departure as well, so it avoids rounding an increasing sequence of prices up to the loss integral. These are three direct applications of [the finite signed estimate](#TERM.THM003). In particular $C_{\mathrm{peaks}}\le C_{\mathrm{extra}}\le C_{\mathrm{places}}$ since the actual total demand is at most $U+b$.

All three price columns are divided by $\log z$ and rounded **up** to six places. The reference populations are counts at entry.

| $z$ | Pairs $R$ | Endpoints $N$ | Places | Extra | Peaks |
|---|---|---|---|---|---|
| [$43$](#chart-term-price-43) | 127 | 412 | 0.324331 | 0.211214 | 0.196878 |
| [$250$](#chart-term-price-250) | 3,075 | 11,940 | 0.315468 | 0.209501 | 0.203517 |
| [$1000$](#chart-term-price-1000) | 35,604 | 163,423 | 0.287993 | 0.184150 | 0.181717 |
| [$5000$](#chart-term-price-5000) | 613,301 | 3,401,381 | 0.252802 | 0.158020 | 0.157199 |
| [$8192$](#chart-term-price-8192) | 1,492,657 | 8,697,528 | 0.244061 | 0.152123 | 0.151520 |
| [$100000$](#chart-term-price-100000) | 141,267,611 | 1,034,003,396 | 0.203850 | 0.126965 | 0.126841 |
| [$131040$](#chart-term-price-131040) | 230,288,651 | 1,730,072,527 | 0.199587 | 0.124165 | 0.124062 |

At $5000$ the places alone miss the quarter. Keeping the separate demands already suffices. For $131040$ the last bound is $0.124062$, while the capacity certificate gives $0.199587$. These comparisons concern finite upper bounds only.

**Arithmetic check.** Enumerate the paired and two individual indicators separately through $x$, counting by the residue of $k$ before each deletion. Compute $A$ by maximizing the integer numerator $N_qF_q-2R_qE_q$ at each charged test and dividing by $R_qN_q$. Check the paired counts against the first-failure enumeration. Round each late rational summand up to a multiple of $10^{-14}$. To enclose a logarithm with argument at least one, extract powers of two. For $1\le t\le2$ set $v=(t-1)/(t+1)$. The sum $2\sum_{j=0}^{19}v^{2j+1}/(2j+1)$ underestimates $\log t$ by at most $2v^{41}/(41(1-v^2))$ by the geometric series. Use the lower endpoints for the subtracted logarithm and the positive divisor $\log z$.

### TERM.PROP002 · Separating local loss from reuse {#TERM.PROP002}

Set $b_i=(e_i-|A_i|)_+$, $s_i=(|A_i|-e_i)_+$ and $P_i=\sum_{j\ne i}|A_i\cap A_j|$. For any nonnegative prices put $B=\sum w_i b_i$. Then
$$
\begin{aligned}
 W_k&=\sum b_i+\max_{J\subseteq I}\left\{\sum_v(h_J(v)-k)_+-\sum_{i\in J}s_i\right\},\\
 B&\le W_k[w]\le B+\sum_i w_i\left(P_i/(4k-2)-s_i\right)_+ .
\end{aligned}
$$

**Proof.** Replace every demand by $\min(e_i,|A_i|)$. This forces precisely the separate debit $b_i$ without changing any feasible assignment. Subtract the site sum from the reduced demands using $\sum_{i\in J}|A_i|=\sum_v h_J(v)$. The positive excess $(h-k)_+$ costs at most $h(h-1)/(4k-2)$ because $(h-2k)(h-2k+1)\ge0$ for integer $h$. Count the ordered pairs in each suffix, enlarge the overlap sums to the full $P_i$, and apply (T2). ∎

| Problem | Window | Reference | Price | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Physical loss](#chart-term-base) | $x<q\le Q$ | $R,U$ | $1/R_q$ | $E$ | (T1) |
| [Paid demand](#chart-term-paid) | Same | Terminal sites | Same | $k=o(l)$ | (T5) |
| [Can enough units fit?](#chart-term-quarter) | Growing $z$ | Same | Same | Large throughput and small deficit | Would imply the strict quarter |
| [Individual credit](#chart-term-credit) | Any final part | $N,R,U$ | $\psi(R_q)$ | Weighted shortage | Deduct twice the individual logarithm |
| [Shared centres](#chart-term-reuse) | Finite rows | $b_i,s_i$ | Any | Pair overlaps | Reuse costs at most the positive remainders |

## How far away is a simultaneous maximum?

### TERM.THM004 · Height in the primorial matrix {#TERM.THM004}

An address $r$ in the [primorial matrix](#tensor) can satisfy $r\equiv a_q\bmod q$ at all the positive rows, one choice per prime. The Chinese remainder theorem supplies such an integer. Its absolute size matters here.

Write $B=\sum b_q/R_q$, $J=E-B$. For each positive row choose $\min(e_q,|A_q|)$ distinct terminal sites. Suppose a nonzero polynomial $P(v)=\sum_{j=0}^d c_jv^j$ with integer coefficients satisfies $P(v)\equiv0\bmod q$ at every chosen incidence. Define
$$
 \mathcal H_X(P)=\sum_j|c_j|X^j,\qquad
 D=\left\lfloor\frac{\log\mathcal H_X(P)}{\beta l}\right\rfloor.
$$
Then $J\le D+O(d/l^2)$. In particular every simultaneous address satisfies
$$
 J\le\frac{2\log(1+X+|r|)}{\beta l}+O(l^{-2}).
$$
If $\Xi_z\ge(c-o(1))l$, $\log(R/U)\le(\theta+o(1))l$ and $B\le(\delta+o(1))l$ on one sequence with $c>\theta+\delta$, every such address obeys
$$
 \boxed{\log(1+|r|)\ge\left(\frac{\beta}{2}(c-\theta-\delta)-o(1)\right)l^2.} \tag{T6}
$$

**Proof.** Away from integer roots, the product of the distinct primes charging $v$ divides a nonzero integer of absolute value at most $\mathcal H_X(P)$. Each prime exceeds $z^\beta$. Thus the number of charges there is at most $D$, each worth at most $1/U$. At each of at most $d$ roots the cost is bounded by
$$
 \sum_{x<q\le Q}1/R_q\le H^{-1}\sum_{x<q\le z} q/\log q=O(l^{-2})
$$
by the stop and prime counting. For an address use $P(v)=(v-r)^2-1$, with norm at most $(1+X+|r|)^2$. Subtract the first two costs from (T1) and use $\log X=2l$ to get (T6). ∎

At $c=1/4$ with negligible loss and local shortage the coefficient is $25/427$. In the reverse direction, a lower limit below $1/4$ for
$$
 \frac{\log(R/U)+B}{l}+\frac{\log\mathcal H_X(P)}{\beta l^2}
$$
suffices for the strict quarter if $d=o(l^3)$. Use the same phases throughout. A large address by itself supplies no lower bound on discrepancy. The paired maxima here can also differ from the [signed maxima](#shifts).

### TERM.LEM002 · Simultaneous limits on reuse and concentration {#TERM.LEM002}

Choose all $e_q$ sites just after their own test as in [TERM.LEM001](#TERM.LEM001). This permits later departures. Let $n_v$ count charges at site $v$. Use $V\ge\sum n_v^2$, for example the [two-prime estimate](#STOP.COR001)
$$
 V=(384C_2+o(1))H\ell/l^2,\qquad \ell=1+\log L,\quad L=2l .
$$
Apply the polynomial restriction to this **larger** selection, or take $D=\infty$ and no exceptions. Then
$$
 \Xi_z\le\log(R/U)+\mathcal B(U,V,D)+O(1+d/l^2),
\qquad
 \mathcal B=
 \begin{cases}
 0 & D=0,\\
 \sqrt{2V/U} & 0<D,\ V\le2UD^2,\\
 D(2+\log(V/(2UD^2))) & V>2UD^2,\ D>0 .
 \end{cases} \tag{T7}
$$

**Proof.** Rank the $R$ sites in reverse order of departure, with the $U$ terminal sites first. A charge at rank $j$ saw at least $\max(j,U)$ sites. Give $(j-1,j]$ the value $n_v$, making the value zero for polynomial roots and after $R$. For this function $a$ we have $\int a^2\le V$ and $0\le a\le D$. The root cost is as in [TERM.THM004](#TERM.THM004). The remaining cost is bounded by
$$
 \int_0^\infty a(s)/\max(s,U)\,ds.
$$
For $V,D>0$ the optimal profile under just these restrictions is $\min(D,\lambda/\max(s,U))$, where $\lambda$ makes the squared integral $V$. Indeed it maximizes the integrand minus $a^2/(2\lambda)$ pointwise. With no truncation the squared integral is $2\lambda^2/U$. Otherwise the profile is constant through $s_0=V/(2D^2)$ and equals $Ds_0/s$ afterwards. Integrating on the three intervals cut at $U,s_0$ gives $D$, $D\log(s_0/U)$ and $D$. Apply (T1). ∎

**Finite integer refinement.** For a departing site take $a_j$ to be the reciprocal of the population immediately before its departure and use $1/U$ for a terminal site. All earlier charges cost at most this much. Drop roots as above. With integral $V$, cap $D$ also by $\lfloor\sqrt V\rfloor$. For any $\lambda\ge0$ the remaining price is bounded by
$$
 \lambda V+\sum_j\sum_{h=1}^D\big(a_j-(2h-1)\lambda\big)_+ .
$$
The minimum of this expression is within $1/U$ of the best integer value **under the rank and square restrictions alone**. In fact the $h$th unit costs $2h-1$ of the square budget. Order units by decreasing $a_j/(2h-1)$. Earlier units at the same site precede later ones. Accept through the budget, splitting just the last unit if necessary. Its ratio as $\lambda$ gives equality for this fractional purchase, or use zero if all fit. Removing the split unit loses at most $1/U$. Real incidences can impose further restrictions.

### TERM.COR001 · A trade between population and arithmetic height {#TERM.COR001}

Suppose on one unbounded sequence $UL^4/(X\ell)$ has lower limit at least $p>0$, $D/l$ has upper limit at most $b$ and $d=o(l^3)$. Set $A=512C_2/p$. Then
$$
 \limsup\Xi_z/l\le
 \begin{cases}
 2\sqrt A & b\ge\sqrt A,\\
 b(2+\log(A/b^2)) & 0<b<\sqrt A,\\
 0 & b=0 .
 \end{cases}
$$
Indeed $V/(2Ul^2)\le A+o(1)$ by $H\sim X/6$ and $L=2l$. The physical term is $O(\log l)$ and (T7) is continuous and increasing in each allowance in the weak sense. Without a height bound one needs $p>32768C_2$ for this estimate to give the strict quarter. At $b=1/64$ it suffices to have $p>2097152e^{-14}C_2$. With height $z^{O(1)}$ one can even use the finite integral through $R$, obtaining $E\le D(1+\log(R/U))+O(d/l^2)$ with bounded $D$. This would give $\Xi_z=o(l)$ under $R/U=z^{o(1)}$. None of the requisite simultaneous growth conditions has been established here. ∎

### TERM.COR002 · A stronger obstruction for one fixed origin {#TERM.COR002}

With the hypotheses and choices of [TERM.THM004](#TERM.THM004) on the physical twin grid, every simultaneous address satisfies
$$
 \log(1+|r|)\ge\left(\frac{c-\theta-\delta}{4}-o(1)\right)l^2.
$$
Thus the coefficient for a quarter of residual charge rises to $1/16$.

**Proof.** Fix $\beta<\alpha<1/2$. By the [prime endpoint estimate](#STOP.THM006) the count through $z^\alpha$ is $\gg_\alpha H/l^2$. No crossing can occur between $x$ and this cutoff because the floor only decreases and is already smaller. By the [individual class estimates](#STOP.LEM001), the entire contribution to $J$ from those primes is
$$
 \le\sum_{x<q\le z^\alpha}M_q/R_q\ll_\alpha\sum_{x<q\le z^\alpha}1/q
 \ll_\alpha1 .
$$
Thus the remaining sites still carry at least $(c-\theta-\delta-o(1))l$. Their distinct prime divisors now cost at least $\alpha l$ each in logarithmic height. The root allowance is unchanged. Apply the same quadratic argument, first taking a lower limit at fixed $\alpha$ and only then increasing $\alpha$ to $1/2$. This gives no claim about the count exactly at the square root of $z$. ∎

| Problem | Window | Reference | Price | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Polynomial description](#chart-term-polynomial) | $x<q\le Q$ | Terminal hits | $\log\mathcal H_X$ | At most $d$ roots | $J\le D+O(d/l^2)$ |
| [One address](#chart-term-lift) | Same | Paired maxima | $\log(1+\lvert r\rvert)$ | Physical and local costs | (T6) |
| [Fixed origin](#chart-term-half) | Same physical list | Charges after $z^\alpha$ | $\alpha<1/2$ fixed | One address | Coefficient $1/16$ at a quarter of residual charge |
| [Joint estimate](#chart-term-rank) | Sites after each test | Reverse exit order | $\log(R/U)$ | $V,D$ | (T7) |
| [Integer degrees](#chart-term-integer) | Finite ranks | Departure weights | None | Odd marginal costs | Fractional gap at most $1/U$ |
| [Population threshold](#chart-term-trade) | Growing $z$ | Actual stop | $l$ | $p,b$ | Piecewise upper envelope |
| [Small addresses](#chart-term-small) | Growing $z$ | Subpolynomial loss | $l$ | Polynomial height | Would give $\Xi_z=o(l)$ |
