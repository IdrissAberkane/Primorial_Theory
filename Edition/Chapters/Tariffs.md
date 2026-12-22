# The price of an empty window

A wheel of thirty has eight units. In the first six places, $0,1,\ldots,5$, only $1$ survives. In the next six, $7$ and $11$ survive. Shorten the window to $2,\ldots,5$ and the survivors disappear. How much does that disappearance cost?

Three accounts are useful. A **taboo budget** counts rejected residue classes. A **discrepancy** counts the surplus or shortfall of survivors against a specified reference. A **translation price** measures in bits how rare a shortfall is among starts. The first is a property of the menu. The second depends on the window too. The third compares that window with a population of windows. The charts in this chapter keep all three accounts in their own units.

## A blowout chart that can be read in both directions

### TARIFF.LEM001 · Which wheel does a progression see? {#TARIFF.LEM001}

Let the integer $x=a+bt$ meet a list of tests. Test $i$ forbids a set $U_i$ modulo $m_i\ge2$. Put $h_i=\gcd(b,m_i)$ and $n_i=m_i/h_i$. The accessible residues are exactly $a\bmod h_i$. Pull each accessible taboo $u$ back to the parameter by

$$
t\equiv ((u-a)/h_i)(b/h_i)^{-1}\pmod{n_i}.
$$

If $n_i=1$ the original test is constant. A fixed failure leaves nothing to count. Drop fixed passes. Let $T_i$ be the resulting set modulo $n_i$ and $t_i=|T_i|$. Assume the remaining $n_i$ are pairwise coprime. Allow even moduli and powers. Define

$$
M=\prod_i n_i,\qquad
g(t)=\prod_i \mathbf{1}_{t\bmod n_i\notin T_i},\qquad
d=\prod_i(1-t_i/n_i),\qquad R=\sum_i t_i .
$$

Here $M$ is a period. It need not be the shortest one. For an integer interval $I=[s,s+L)$ put $S(I)=\sum_{t\in I}g(t)$ and $\Delta(I)=S(I)-Ld$. Every period contains $Md$ survivors. Averaging $S$ over the $M$ possible starts gives $Ld$.

**Proof.** Divide the congruence by $h_i$ after checking divisibility. The new coefficient is a unit. The Chinese remainder theorem (CRT) gives one site in the period for every tuple of local choices. Of the $M$ tuples, exactly $\prod_i(n_i-t_i)$ pass. Each site is counted $L$ times over the $M$ windows, including repetitions for long windows. ∎

For example, on $x=1+6t$ modulo $12$ the only reachable classes are $1,7$. A taboo at $7$ rejects odd $t$ and one at $2$ has no effect. If different tests share factors, a product density needs justification. Two copies of the oddness test still accept half the sites. For [overlapping moduli](#CUT.THM001), retain only compatible choices or split the parameters into independent tests after conditioning.

On a full period the information cost of conditioning on passage is $-\log_2 d$ bits for $d>0$. Each independent new test adds $-\log_2(1-t_i/n_i)$. A nontrivial test thus costs information even when it happens to change no member of a particular short window.

### TARIFF.THM001 · The two boundary paths {#TARIFF.THM001}

Place one period on $[0,M)$ and split it recursively into consecutive halves of lengths $\lfloor m/2\rfloor,\lceil m/2\rceil$ at every node of size $m\ge2$. Give a node $V$ with left and right children $A,B$ of lengths $l,r$ the signed imbalance

$$
c(V)=S(A)-\frac{l}{l+r}S(V)
     =\frac{rS(A)-lS(B)}{l+r}.
$$

This is the excess on the left when its reference is the **parent's observed density**. The right child has the opposite excess. Write $b_j$ for the largest $|c(V)|$ at depth $j$, $B_*=\max_j b_j$ and $H=\lceil\log_2 M\rceil$. Use zero for an empty maximum. Then for every interval,

$$
|\Delta(I)|\le 2\sum_{j=0}^{H-1}b_j\le 2HB_* .
$$

On a prefix or suffix of the period the factor two drops out. A union of $m$ disjoint intervals costs at most $2m\sum_j b_j$. For any finitely supported real weights $w_t$,

$$
\left|\sum_t w_t(g(t)-d)\right|
 \le \left(\sum_j b_j\right)\sum_t|w_{t+1}-w_t|.
$$

**Proof.** For an interval inside the period set $f=\mathbf{1}_I$, and write $\bar f_A$ for its average on a child. In replacing a parent's constant density by the two child densities, its contribution to the count changes by $c(V)(\bar f_A-\bar f_B)$. The absolute difference of the averages is at most one. At any depth only nodes containing a cut of $I$ in their interior can contribute. There are at most two, and only one for a prefix. Starting at the constant $d$ and ending with the original indicator proves the first bound by telescoping. This argument also treats unequal halves. The unweighted difference of their indicators would have nonzero mean when their lengths differ.

Remove complete periods. If the remainder wraps, its complement in the period is one interval with opposite discrepancy. Add the separate estimates for a union. Finally the periodic primitive $F(t)=\sum_{0\le j<t}(g(j)-d)$, defined on one period and then extended periodically, satisfies $|F|\le\sum b_j$. Summation by parts gives the weighted bound. ∎

**How to read the chart.** A void requires a deficit $K=Ld$ in count units. Some sibling contrast must then reach $Ld/(2H)$ when $H>0$. The implication runs in only one direction. A large contrast elsewhere need not empty the specified window. Every entry below is a necessary cost under the stated event. If the event is impossible the infimum over its realisations is $+\infty$.

| Problem | Window | Density | Log term | Required budget | Discrepancy scale |
|---|---|---|---|---|---|
| [One prescribed void](#chart-tree) | $L$ consecutive sites | $d>0$ | $H$ | $B_*\ge Ld/(2H)$ | $K=Ld$ |
| [Effective progression or prime powers](#chart-effective-window) | $L$ consecutive indices | $d$ of [TARIFF.LEM001](#TARIFF.LEM001) | $H$ of effective period | same contrast bound | $K=Ld$ |
| [Simultaneous voids](#chart-multi-void) | $m$ disjoint intervals of total length $A$ | same $d$ | $H$ | $B_*\ge Ad/(2mH)$ | $K=Ad$ |
| [Weighted void](#chart-weighted-void) | $w\ge0$, mass $A$, variation $V>0$ | same $d$ | $H$ | $B_*\ge Ad/(VH)$ | $K=Ad$ |
| [Every translate empty](#chart-all-translates) | all starts, $L>0$ | must be zero | unnecessary | full rejection on some axis | mean and count both zero |

The first four bounds are proved by the two boundary paths. In the last row averaging proves necessity and the CRT gives sufficiency. With unrestricted menus and at least one axis the minimum literal budget there is $\min n_i$. For period one a positive-density void is impossible.

**A small calculation.** At $M=30$, exclude zero modulo $2,3,5$. For $I=[2,6)$ the mean is $16/15$ and the count is zero. At $[0,15)$, the split into $[0,7)$ and $[7,15)$ gives counts $1$ and $3$, so $c=1-7\cdot4/15=-13/15$. The parent itself was perfectly balanced.

![A balanced split of the wheel of thirty with actual survivor counts, and a product menu whose survivors are confined to one arc.](../Figures/tariffs.svg)

**Reading the figure.** Upper marks are the units modulo thirty. The lower wheel uses three independent axes. The dark arc contains every survivor even though the full period has exact product density.

### TARIFF.THM002 · How many forbidden classes does a void require? {#TARIFF.THM002}

Write $x_i=t_i/n_i$, $D=\sum_i x_i$, and let $e_j(v)$ denote the sum of products of $j$ distinct entries of $v$, with $e_0=1$. The following three bounds hold on every interval.

$$
\begin{aligned}
|\Delta(I)| &\le \prod_i(1+t_i)-1\le 2^R-1,\\
S(I)&\ge L(1-D)-R,\\
S(I)&\ge L\left(d-\frac{D^{k+1}}{(k+1)!}\right)
              -\sum_{j=1}^k e_j(t),\qquad k\ge1\text{ odd}.
\end{aligned}
$$

**Proof.** Expand the product of passing indicators by inclusion and exclusion. A selection of forbidden classes at distinct axes specifies a single residue at the product modulus. Its count differs from the length divided by that modulus by less than one. There are $\prod_i(1+t_i)-1$ nonconstant selections. Sum the individual errors and use $1+t_i\le2^{t_i}$. Counting rejections by the union bound gives the second line.

For the third line, stop after odd degree $k$. At a point with $b>0$ rejections the partial sum is $(-1)^k\binom{b-1}{k}\le0$, by Pascal's identity, with the binomial coefficient zero for $k\ge b$. At a survivor it is one. Stopping one term later reverses the inequality. On a period, therefore, the odd truncation is at least $d-e_{k+1}(x)$ after normalisation. The multinomial expansion gives $e_{k+1}(x)\le D^{k+1}/(k+1)!$. Transfer the truncated sum to the interval, paying less than one per nonconstant selection. ∎

**Consequences.** A void implies $R\ge\lceil\log_2(1+Ld)\rceil$. For a union of $m$ disjoint intervals of total length $A$ the corresponding bound is $\lceil\log_2(1+Ad/m)\rceil$ by summing the errors. More is possible with a specified density floor $d\ge d_0>0$. Put $a=-\log d_0$ and choose an odd integer $k\ge1$ with $a^{k+1}/(k+1)!\le d_0/2$. Such $k$ exists by the factorial ratio test. Since $D\le-\log d\le a$ and $R\ge1$ for a void,

$$
Ld_0/2\le\sum_{j=1}^k e_j(t)\le\sum_{j=1}^k R^j/j!<2R^k.
$$

Thus every empty interval requires

$$
\boxed{R\ge F_{d_0}(L):=(Ld_0/4)^{1/k}.}
$$

When $d_0>e^{-1}$ the second line of the theorem gives the stronger $R\ge(1+\log d_0)L$. These are **literal taboo budgets**. The density constraint applies to every competing menu. A change of menu generally changes the reference mean.

For example, at $d_0=1/2$ and $L=100$, a void requires at least $31$ forbidden classes since $100(1-\log 2)>30$. That calculation uses no assumption on a dyadic split. With the clocks free to vary, [the exact limiting cost per site](#BUDGET.THM003) is $(1+\log d_0)_+$. With a cap on their number, [the first transition](#BUDGET.THM002) already occurs at a different density.

### TARIFF.PROP009 · The exact minimum when whole clocks may be rejected {#TARIFF.PROP009}

Let $n_*$ be the smallest effective modulus on a fixed nonempty list, including any modulus one at which a rejection can be purchased. Charge one per forbidden class of the progression parameter, as in [TARIFF.LEM001](#TARIFF.LEM001). Allow any classes, including a complete clock. The minimum for a specified [interval of length $L\ge1$](#chart-free-classes) is

$$
 R_{\min}=\min(L,n_*).
$$

**Proof.** On the first $\min(L,n_*)$ sites no single class at any clock can occur twice. The readings of those sites on a smallest clock already cover the entire interval, either by exhausting the sites or by exhausting the clock. This proof includes overlapping moduli. ∎

For [every translate](#chart-all-translates) to be empty, every site must be rejected. Applying the same argument to $n_*$ sites gives the exact price $n_*$. For instance on the ordinary prime list starting at two, the two parity classes suffice regardless of length. This choice has density zero. A density floor imposed on **every** competing choice leads to the different [positive-density minimum](#BUDGET.THM003).

## When local cancellation fails

### TARIFF.THM003 · An empty half-period with few taboos relative to its length {#TARIFF.THM003}

There is no absolute constant $C$ such that $|\Delta(I)|\le CR\lceil\log_2 M\rceil$ for all product menus and all intervals. The same obstruction applies to the bound $R\ge Ld/(C\lceil\log_2 M\rceil)$ for empty windows. Even replacing the active period by the entire primorial through the largest active prime does not restore either claim.

**Construction and proof.** Choose three distinct primes $q_i$ between $X$ and $2X$, available for all large $X$ by the prime number theorem. Put $M=\prod q_i$. Permit precisely the residues

$$
t\equiv (M/q_i)j_i\pmod{q_i},
\qquad 0\le j_i<\lfloor q_i/15\rfloor.
$$

For each choice the CRT representative satisfies

$$
0\le \frac{t}{M}=\sum_i\frac{j_i}{q_i}<\frac15,\qquad 0\le t<M.
$$

Indeed the displayed sum times $M$ has all the required residues, with no wrap. Hence $\prod_i\lfloor q_i/15\rfloor\asymp X^3$ survivors lie in the first fifth of a wheel of size $\asymp X^3$. With $L=\lfloor M/2\rfloor$, the interval $[L,2L)$ is empty. Its deficit is $\asymp X^3$ while $R\le6X$ and the logarithm of the full primorial through $2X$ is $O(X)$ by the prime number theorem. The two adjacent length-$L$ intervals also differ by the entire survivor count. This disproves a universal sibling bound proportional to $R$.

There is even a **median** obstruction. The start of a cyclic half-window and the first site beyond its end each fall in the first fifth on at most $\lceil M/5\rceil$ starts. On all remaining starts the window sees all survivors or none, hence has absolute discrepancy at least $\lfloor M/2\rfloor d$. This exceeds $CR$ for any fixed $C$ as $X$ grows. In a block of the full primorial, all starts are repeated equally before dropping the final $L-1$ starts to keep windows inside the block. The discarded proportion tends to zero because the full primorial divided by $M$ tends to infinity. ∎

**Finite certificate.** Take the eight primes $503,509,521,523,541,547,557,563$ and use $\lfloor q_i/40\rfloor$ choices in the same construction. There are $748\,526\,688$ survivors, $R=4161$, and the empty half loses more than $374\,263\,343$ votes against the mean. Even $8R\lceil\log_2(563\#)\rceil$ is at most $8\cdot4161\cdot5630=187\,411\,440$, since $563<2^{10}$. CRT certifies this without iterating through the period.

**Where the extra cost enters.** A translation permutes residues and changes the status of at most $2t_i$ *different residues* at axis $i$. They recur up to $\lceil L/n_i\rceil$ times each. With $n_1=3,n_2=5$, forbid just zero modulo 3. The affine map $u\mapsto2u+1$ permutes the fifteen sites. Ten sites change status despite a budget of one. Similarly, raw residue counts on adjacent halves differ by at most one per class, but filtering by earlier tests can retain different members of that class on the two halves. Synchronized permutations preserve mass over a wheel. They need not preserve conditional mass inside a cut.

### TARIFF.THM004 · The obstruction persists with one taboo per prime {#TARIFF.THM004}

For $s$ distinct primes, exclude one residue on each. Let $M$ be their product. Draw the start and length independently and uniformly from $0,\ldots,M-1$. Then

$$
\mathbb E_{s_0,L}\Delta([s_0,s_0+L))^2
      =\frac{d\,2^s-d^2}{6}.
$$

**Proof.** Independently include each prime $q$ in a random divisor $D'$ with probability $1/(q-1)$. Two sites $u,v$ survive a uniform translation together with probability $d\,\Pr(D'\mid u-v)$. At a prime dividing the difference there is just one class to avoid. At other primes the local probability is $(q-2)/q$. This gives the identity by multiplication.

For $r=L\bmod D'$ the number of ordered pairs in the interval congruent modulo $D'$ is $L^2/D'+r(D'-r)/D'$ by summing squared occupancies. As $\mathbb E(1/D')=d$, the variance over starts is $d\,\mathbb E[r(D'-r)/D']$, the single-taboo calculation of [CH25.THM001](#CH25.THM001). Averaging over lengths makes $r$ uniform modulo $D'$, giving $(D'-1/D')/6$ inside the expectation. Finally $\mathbb E D'=\prod_{q\mid M}(1+(q-1)/(q-1))=2^s$. ∎

Take consecutive primes from 2 onwards. Mertens' product gives $d\asymp1/\log q_s$, and the prime number theorem gives $\log M\sim q_s\sim s\log s$. The root mean square eventually exceeds any fixed multiple of $s\log M$. For the first $38$ primes, ending at $163$, it exceeds $70\,508$ while $8s\lceil\log_2 M\rceil=64\,448$. This is an existence proof for a large discrepancy. It does not assert an empty interval or locate the exceptional start.

**At a fixed length.** The [adjacent-window calculation](#DEFECT.THM002) locates the largest mean square of the difference of two neighbouring counts. On an even squarefree wheel the maximum $d\,2^s$ already occurs at the first split into equal halves. A single additional prime can generate a large contrast even when every individual exclusion has identical counts in the two intervals.

**A prime window.** In $[p+1,p^2)$ with prime $p$, forbidding zero at every prime through $p$ leaves exactly the primes there, by the least prime divisor test. The prime number theorem gives a count asymptotic to $p^2/(2\log p)$ and Mertens' product gives a mean asymptotic to $e^{-\gamma}p^2/\log p$. Thus

$$
\Delta\sim(1/2-e^{-\gamma})p^2/\log p.
$$

Here $R=\pi(p)$, $\log(p\#)\sim p$, and the observed error really does have order $R\log(p\#)$. On windows of this order [the scale is sharp with every prime active](#BUDGET.PROP001). Making a terminal segment of primes inactive can reverse the sign and exceed the predicted scale.

| Problem | Window | Density | Log term | Budget or constraint | Discrepancy scale |
|---|---|---|---|---|---|
| [CRT concentration](#chart-half-concentration) | $L=\lfloor M/2\rfloor$ | $d\to15^{-3}$ | $H=O(\log X)$ active | constructed $R\asymp X$ | actual deficit $\asymp X^3$ |
| [Median over starts](#chart-median-start) | same length | same | same | same construction | more than half lose or gain $\gg X^3$ |
| [Single taboo per prime](#chart-random-taboo) | uniform length and start | $d=\prod(1-1/q)$ | $H$ | prescribed $R=s$ | exact RMS $\sqrt{(2^s d-d^2)/6}$ |
| [Legendre prime count](#chart-legendre-count) | $[p+1,p^2)$ | $\sim e^{-\gamma}/\log p$ | $H\asymp p$ | prescribed $R=\pi(p)$ | absolute error $\sim(e^{-\gamma}-1/2)p^2/\log p$ |

All four rows are proved. The last two use a fixed menu. Their budget columns give the actual number of classes in that menu.

## When disappearance would mean the loss of primes

### TARIFF.PROP001 · Certify both endpoints before charging the loss {#TARIFF.PROP001}

Fix an integer $z\ge3$ and put $P=z\#$, the product of the primes through $z$. In the band $z<n\le z^2$, the test $\gcd(n,P)=1$ certifies primality. A composite has a divisor at most $\sqrt n$, and a prime in the band passes. For two forms both values must be in this band. For instance $n=449$ at $z=23$ passes the tests for $n$ and $2n+1$, yet the second value is $899=29\cdot31$. It lies beyond $23^2$.

For a pair of forms $an+b,cn+e$ with $ac(ae-bc)\ne0$, the local test excludes at most two classes at primes not dividing $ac$. They coincide precisely when $q\mid ae-bc$. At exceptional primes compute the forbidden union directly, retaining the possibility of a full rejection. When the coefficients are fixed and every local test is proper, the product density is of order $1/\log^2z$. Indeed beyond the exceptional primes

$$
1-\frac2q=(1-1/q)^2\left(1-\frac1{(q-1)^2}\right),
$$

and the correction product over $q>2$ converges to a positive constant. Use Mertens' product on the other two factors.

Define

$$
d_2=\tfrac12\prod_{2<q\le z}(1-2/q),\qquad
A_z(b)=\prod_{\substack{2<q\le z\\q\mid b}}\frac{q-1}{q-2}.
$$

With $q$ always prime, the following chart uses $H=\lceil\log_2 P\rceil\asymp z$. Its budget column gives a lower bound on **fixed-tree imbalance** under an empty window. Take fixed positive even $h$ with $z^2-h>z$ in the two gap rows and $b>z$ for the Goldbach core. In the gap row the tree counts the full gap indicator, which is periodic and need not be a product. In every row $K$ is the exact count deficit of a void. These implications are proved. The underlying prime problems remain open.

| Problem | Safe window and length $L$ | Density | Log term | $B_*$ required | $K$ required |
|---|---|---|---|---|---|
| [Twins](#chart-twins) | $z<n\le z^2-2$, $L=z^2-z-2$ | $d_2$ | $H$ | $\ge Ld_2/(2H)$ | $Ld_2$ |
| [Sophie Germain](#chart-sophie) | $z<n\le\lfloor(z^2-1)/2\rfloor$ | $d_2$ | $H$ | $\ge Ld_2/(2H)$ | $Ld_2$ |
| [Fixed even difference](#chart-gap) $h$ | $z<n\le z^2-h$ | $d_h=d_2A_z(h)$ | $H$ | $\ge Ld_h/(2H)$ | $Ld_h$ |
| [Polignac](#chart-polignac), consecutive gap $h$ | same starts, fixed $h$ | $D_h\sim d_h$ | $H$ | $\ge LD_h/(2H)$ | $LD_h$ |
| [Goldbach](#chart-goldbach), sum $2b$ | $z=\lceil\sqrt{2b}\rceil$, $0\le j<b-z$ | $d_G=d_2A_z(b)$ | $H$ | $\ge Ld_G/(2H)$ | $Ld_G$ |

In the Sophie Germain row the rejected residues at odd primes are $0$ and $-1/2$. Only the first is rejected at 2. At gap $h$, the rejected residues $0,-h$ merge at divisors of $h$. For a consecutive gap multiply the endpoint indicator by $\prod_{j=1}^{h-1}(1-\mathbf{1}_{\gcd(n+j,P)=1})$ and let $D_h$ be its full-period density. Conditional on the endpoints passing, an interior point survives with probability at most $\prod_{h<q\le z}(1-1/(q-2))$ for even $h\ge2$, by independence over the primes. By Mertens and a union bound, the relative loss is $O_h(1/\log z)$.

For Goldbach use $(b-j,b+j)$. The forbidden classes $\pm b$ merge at 2 and at primes dividing $b$. The core counts each unordered pair with smaller endpoint greater than $z$ once. A failed sum would also require the absence of all edge pairs with smaller prime at most $z$. Include those by a separate check. For moving $b$ the factor $A_z(b)$ matters, as in [CH25.PROP003](#CH25.PROP003).

The common scale for fixed coefficients is $K\asymp z^2/\log^2 z$ and $B_*\gg z/\log^2 z$. Finitely many solutions to a fixed pair problem would empty **every sufficiently late** certified window. For the converse use integer cutoffs $z=n-1$ for large successful starts $n$. Goldbach instead asks for each individual sum.

**Worked example.** At $z=7$, $P=210$ and $d_2=1/14$. Of forty twin starts $8,\ldots,47$, the four survivors are $11,17,29,41$. At gap six there are seven endpoint pairs but only two consecutive ones, starting at $23$ and $31$. Their two reference densities are $30/210$ and $14/210$. Even a correct count for the endpoint test would not give the consecutive count.

### TARIFF.COR001 · A second bill in actual classes {#TARIFF.COR001}

Suppose the active prime tests on $L$ consecutive parameters each forbid at most two classes and are proper. Put $\delta=15/64+2^{-21}$. For all sufficiently large $L$, an empty window requires more than $L^{\delta+\epsilon}$ distinct primes above $w=L^\delta$ to have struck surviving sites, for some fixed $\epsilon>0$. In particular at least that many late classes must be present.

**Proof.** By [the extra band](#SCAN.THM003), the first tests leave at least $.000006 L V_w$ sites. The [single-class bound and the sum over later primes](#PAIR.COR001) show that the indicated number of striking primes is necessary even if all their placements can be chosen. ∎

This bound applies to each of the product tests in the chart. For a fixed consecutive gap, first take the reserved progression of [CH25.LEM006](#CH25.LEM006) which strikes every interior site and keeps both endpoints eligible on the frozen primes. Its parameter length is $\asymp_h L$. An empty full window empties this progression and the same lower order follows, using the progression length for the early cutoff.

There is also a **translation price**. For these certified windows, whose cutoff is polynomial in $L$, the proportion of empty starts is at most $\exp(-c L^\delta\log L)$ for sufficiently large $L$, by [the chart for the late primes](#PAIR.COR002). This gives at least $cL^\delta\log L/\log 2$ bits. The distinguished arithmetic start could still lie in an exceptional set at every scale. The comparison among all three costs cannot decide that question by itself.

## Structured numbers and the cost of erasing a projection

### TARIFF.THM005 · One hit per site or every occupied residue? {#TARIFF.THM005}

Take $W_p=[p+1,p^2)$ for prime $p$. Let $A$ be a set of $m$ distinct integers there and define its nonzero residue footprint by

$$
E_q(A)=\{a\bmod q:a\in A,\ q\nmid a\},\qquad
J(A)=\sum_{q\le p}|E_q(A)|.
$$

If the demand is to mark **every occupied nonzero class on every axis**, the least number of marks is exactly $J(A)$. If one mark on **any** axis suffices to remove a site, every nonempty set consisting of odd integers can be removed with the single mark $1\bmod2$. That menu still has positive global density. The two demands give different problems.

The footprint satisfies the deterministic bounds

$$
0\le m\pi(p)-J(A)
 \le \left(m+\binom{m}{2}\right)2\log_2 p .
$$

**Proof.** At a prime $q$, charge one loss for each zero residue. For each repeated nonzero residue with $b$ representatives charge at most $\binom b2$ pairs, since $b-1\le\binom b2$. Summing over primes charges only divisors of the $m$ integers and of their nonzero pairwise differences. Each absolute value is less than $p^2$, and a positive integer $u$ has at most $\log_2 u$ distinct prime divisors. ∎

Consequently $J(A)\sim m\pi(p)$ whenever $1\le m=o(p/\log^2p)$. On a sparse set of that size even a maximally arranged collision pattern can remove only a vanishing fraction of the $m\pi(p)$ possible readings.

### TARIFF.PROP002 · Six arithmetic families {#TARIFF.PROP002}

For the first three rows below take $n=\lceil\log_2 p\rceil$ and vary the positive odd coefficient $k$. The choice gives $p\le 2^n<2p$. Inside $W_p$ there are $\asymp p$ successive odd $k$ with $k2^n\pm1$ in the window. In fact $m\ge\lfloor p/4\rfloor$ for either sign. For odd primes $p\ge5$ write $Y=2^n\le2(p-1)$. Every positive odd $k<(p^2-1)/Y$ works for the plus sign and the endpoint is at least $(p+1)/2$. The minus sign can lose only $k=1$ and only for $Y=p+1$. Then take the odd integers from 3 up to but excluding $(p^2+1)/Y=Y-2+2/Y$. This gives $Y/2-2\ge\lfloor p/4\rfloor$ since $Y\ge8$. For $p=2,3$ the bound is vacuous. For the plus sign they satisfy $k<2^n$. At every odd prime $q$ the step $2^{n+1}$ is invertible. Therefore a string of $m$ coefficients fills $\min(m,q)$ residues, leaving at least $\min(q-1,\lfloor p/4\rfloor-1)$ when zero is removed. Summing over $p/2<q\le p$ gives $J\gg p^2/\log p$ by the prime number theorem. The bound $J\le\sum_{q\le p}q\le p\pi(p)$ gives the matching upper order. Enlarging to all exponents cannot lower the footprint. A variable-coefficient slice is distinct from fixing a single Sierpiński or Riesel coefficient forever.

For Pierpont forms there are $\asymp\log^2p$ sites. The upper bound follows from $a,b=O(\log p)$. For the lower bound choose $p^{1/2}\le 2^a,3^b\le p^{3/4}$. The square-root lower bounds imply $2^a3^b+1\ge p+1$, the upper bounds put this below $p^2$ for large $p$, and unique factorisation gives distinct values. The same estimate holds in the interior $a,b\ge1$. For Cullen and Woodall there are $\asymp\log p$ sites. The index is at most $2\log_2 p+O(1)$ and the range from $\lceil\log_2p\rceil$ through $\lfloor(3/2)\log_2 p\rfloor$ works for either sign for sufficiently large $p$. Apply [TARIFF.THM005](#TARIFF.THM005).

**Footprint chart.** The reference here is $m$ observed sites, of density $m/L$ in $W_p$, with $L=p^2-p-1$. The last column is the loss of distinct nonzero axis readings when they are all erased. It is measured in occupied classes. No interval discrepancy multiplier enters. All orders are proved as $p$ grows. The lower-bound budget is attained by marking exactly the occupied nonzero classes.

| Family | Window | Site density | Log term | All-axis budget $J$ | Loss of readings |
|---|---|---|---|---|---|
| [Sierpiński form $k2^n+1$](#chart-foot-sierpinski) | $W_p$, fixed $n$ as above | $\asymp1/p$ | none | $\asymp p^2/\log p$ | $J$ |
| [Proth form $k2^n+1$, $k<2^n$](#chart-foot-proth) | same slice | $\asymp1/p$ | none | $\asymp p^2/\log p$ | $J$ |
| [Riesel form $k2^n-1$](#chart-foot-riesel) | same slice | $\asymp1/p$ | none | $\asymp p^2/\log p$ | $J$ |
| [Pierpont $2^a3^b+1$, $a,b\ge0$](#chart-foot-pierpont) | $W_p$ | $\asymp(\log p)^2/p^2$ | none | $\asymp p\log p$ | $J$ |
| [Cullen $n2^n+1$](#chart-foot-cullen) | $W_p$ | $\asymp(\log p)/p^2$ | none | $\asymp p$ | $J$ |
| [Woodall $n2^n-1$](#chart-foot-woodall) | $W_p$ | $\asymp(\log p)/p^2$ | none | $\asymp p$ | $J$ |

For the prime questions a different experiment is required. In a **single affine slice**, such as fixed $n$ and odd $k=2j+1$, forbidding zero at every prime through $p$ pulls back to one forbidden class of $j$ per odd prime and none at 2. In $W_p$ this is an exact prime test. The next chart uses $L'$ for the number of coefficients and $d'=\prod_{2<q\le p}(1-1/q)\sim 2e^{-\gamma}/\log p$. Its period is $p\#/2$ and $H'=\lceil\log_2(p\#/2)\rceil$. A missing prime in the entire slice forces the indicated deficit.

| Prime test | Safe window | Density | Log term | Necessary contrast | Required deficit |
|---|---|---|---|---|---|
| [Plus slice, including Proth](#chart-slice-plus) | $L'\asymp p$ successive $j$ | $d'$ | $H'$ | $B_*\ge L'd'/(2H')$ | $L'd'\asymp p/\log p$ |
| [Minus slice](#chart-slice-minus) | $L'\asymp p$ successive $j$ | $d'$ | $H'$ | same formula | $L'd'\asymp p/\log p$ |

The price of a void is at least $c\sqrt{L'}$ bits by [SIEVE.COR002](#SIEVE.COR002). Each odd prime sees one forbidden class and the late phases are independent under a uniform shift. For fixed coefficients with exponents varying, the relevant periods are orders of 2. Shared factors must be accounted for. The different roles of these parameters are illustrated by [CH25.LEM013](#CH25.LEM013), [CH25.THM008](#CH25.THM008) and the two Pierpont translations in [CH25.PROP012](#CH25.PROP012).

### TARIFF.THM007 · What changing the exponent adds to a footprint {#TARIFF.THM007}

Keep the window and the nonzero readings of [TARIFF.THM005](#TARIFF.THM005). Write $m$ for the number of distinct sites, $t=2^{\lfloor\log_2p\rfloor}$ and $x=t/p$. For the single exponent $n=\lceil\log_2p\rceil$ put $\alpha=p/2^{n+1}$ and $f(u)=u-u^2/2$. The following prices are in **occupied classes**, including every prime through $p$.

| Shape | Exponents in $W_p$ | Sites $m$ to leading order | Log term | Least all-axis budget $J$ to leading order | Loss |
|---|---|---|---|---|---|
| [Odd $k$, either sign](#chart-foot-sierpinski) | Single $n$ | $\alpha p$ | $\log p$ | $f(\alpha)p^2/\log p$ | $J$ |
| [Sierpiński shape](#chart-whole-sierpinski) | All $n\ge1$ | $p^2/2$ | $\log p$ | $p^2/(2\log p)$ | $J$ |
| [Riesel shape](#chart-whole-riesel) | All $n\ge1$ | $p^2/2$ | $\log p$ | $p^2/(2\log p)$ | $J$ |
| [Proth, $k<2^n$](#chart-whole-proth) | All $n\ge1$ | $p(x+1/(2x))$ | $\log p$ | $C(x)p^2/\log p$ | $J$ |
| [Pierpont](#chart-foot-pierpont) | $a,b\ge0$ | $3\log^2p/(2\log2\log3)$ | $\log p$ | $mp/\log p$ | $J$ |
| [Cullen](#chart-foot-cullen) or [Woodall](#chart-foot-woodall) | All $n\ge1$ | $\log p/\log 2$ | $\log p$ | $mp/\log p$ | $J$ |

Here the logarithm comes from counting primes. For $1/2\le x\le1$ and $x\le s\le1$ define
$$
 \begin{aligned}
 I(s,x)&=[\max(x,1/x-s),s),\\
 U_i(s,x)&=\bigcup_{\substack{1\le j<2^i\\j\ \mathrm{odd}}}
 \left(\frac{js}{2^i},\frac{js}{2^i}+\frac{x}{4^i}\right),\\
 C(x)&=\frac12-\frac12\int_x^1
 \operatorname{length}\left(I(s,x)\setminus\bigcup_{i\ge1}U_i(s,x)\right)\,ds .
 \end{aligned}
$$
An interval with reversed endpoints is empty. Keeping only $i\le K$ changes $C(x)$ by at most $2^{-K-2}$, since $\operatorname{length}(U_i)\le x/2^{i+1}$. In particular
$$
 1/\sqrt2-1/4\le C(x)\le 1/2 .
$$
Indeed, for $a=\max(x,1/(2x))$, the length of $I(s,x)$ is at most $2(s-a)_+$. Thus $C(x)\ge f(a)\ge f(1/\sqrt2)$.

**Proof for a single exponent.** The odd coefficients form a string of length $\alpha p+O(1)$. For every odd $q$ its image has $\min(m,q)$ residues before deletion of zero. Partial summation of the prime number theorem gives
$$
 \sum_{q\le p}\min(q,up)
   =\left(f(u)+o(1)\right)\frac{p^2}{\log p}
 \qquad(1/4\le u\le1)
$$
uniformly, by splitting at $up$. Removing one residue per prime is negligible. For the unrestricted plus and minus shapes the site set in either case is **all odd integers in the window**, by removing the exact power of two from the adjacent even integer. For large $p$ the consecutive odd sites fill every odd prime clock, so $J=\sum_{q\le p}(q-1)$.

**Proof for all Proth exponents.** Each site $1+2^n k$ determines $n$ uniquely by oddness of $k$. Temporarily include the values below the window. Their number is
$$
 O\left(\sum_{n\ge1}\min(2^n,p/2^n)\right)=O(\sqrt p)
$$
by splitting at $2^n=\sqrt p$. For $2^n\le t$ the full rows contain $t-1$ sites in total. Above $t$ sum $p^2/2^{n+1}$ with a rounding cost of $O(1)$ per nonempty row, and a bounded geometric tail after $2^n\ge p^2$. This gives
$$
 m=t-1+\frac{p^2}{2t}+O(\sqrt p).
$$

To count residues, removing the temporarily admitted sites changes $J$ by at most $O(\sqrt p\,\pi(p))$. For $2^n\ge t$, write the site as $1+t r$ with $r$ positive. Every $r<t$ works, since after removing its power of two the odd part is less than $t$. Above this first string exactly the even $r$ with $1+tr<p^2$ work. Indeed for $r=2u$ in that range one has $u<p^2/(2t)<2t$, and any further factor of two only increases the allowable size of the odd part.

All odd primes $q<t$ therefore have full coverage before removing zero. At an odd prime $t<q\le p$ label the residues by $1+tr$ with $0\le r<q$. Up to a bounded number of endpoints the first string covers $r<t$, and the even continuation covers all even $r$ in the rest. An odd $r\ge t$ first has an even representative at $r+q$. It is missed exactly when this is beyond the continuation. Thus, up to endpoints, the remaining candidates are the odd $r$ with $r/p\in I(q/p,x)$.

A smaller row $2^n=t/2^i$ reaches such a residue precisely when
$$
  k=2^i r-jq,\qquad 0<k<t/2^i,\qquad k\ \text{odd}.
$$
Since $q>t$, necessarily $1\le j<2^i$ and $j$ is odd. Conversely the resulting intervals for $r/p$ are precisely $U_i(q/p,x)$. Up to any fixed $K$ these intervals test the first $K$ smaller rows once $t>2^K$. For each prime the missing count is $p/2$ times the uncovered length with that truncation, up to $O_K(1)$ for rounding the odd grid. The remaining smaller rows have $O(p2^{-K})$ sites altogether.

For fixed $K$, the uncovered length is continuous in $(s,x)$, including at a change in the ordering of endpoints. Extend it by zero to $s<x$. The prime number theorem replaces its sum at $s=q/p$ by $p/\log p$ times the integral, with error $o_K(p/\log p)$ uniform in $x$. To see uniformity, approximate on a fixed partition of $[0,1]$ using uniform continuity and then count primes in each piece. Subtract the missing readings from $\sum_{q\le p}q$, absorb zero deletions and the parity axis into $O(\pi(p))$, and let $K$ tend to infinity. This gives the stated coefficient even as $x$ varies.

**Sparse rows and a different covering question.** Summing the lengths of the rows under $a\log2+b\log3\le T$ gives $T^2/(2\log2\log3)+O(T+1)$. Taking the difference at $T=2\log p$ and $\log p$ counts Pierpont sites up to $O(\log p)$ boundary terms. For $n2^n\pm1$ the count up to $Y$ is $\log_2Y+O(\log\log Y)$ by monotonicity and $n+\log_2 n=\log_2(n2^n)$. Use [the sparse footprint estimate](#TARIFF.THM005) for the last two rows.

If [one hit on any axis](#chart-pierpont-erase) suffices, the full Pierpont shape instead costs exactly two marks for every prime $p\ge3$. Mark $1\bmod2$ for $a\ge1$ and $1\bmod3$ for $a=0$, since then $b>0$. For $p\ge5$ the even site $3^{\lfloor\log_3p\rfloor+1}+1\le3p+1$ and the odd sites $Y+1,2Y+1$ with $Y=2^{\lceil\log_2p\rceil}$ are all in the window. No single parity mark covers both parities. No odd prime can cover both odd sites since their difference is a power of two. At three use $4,5,7$. At two there is only the site 3. ∎

At $p=17$ the fixed plus row contains $33,97,161,225$. The next odd coefficient gives $289$, outside the window. The full Proth shape has $18$ sites and $50$ occupied nonzero readings. The distinction between counting sites and counting readings remains even in this small example.

The [two coefficient signs](#SIGN.THM001) share every site unless one endpoint intervenes. Restoring all Proth exponents gives a [certified minimum](#SIGN.THM004) for the footprint coefficient.

### TARIFF.THM009 · The translated counts of Cullen and Woodall numbers {#TARIFF.THM009}

Fix one sign $\sigma\in\{1,-1\}$, put $F(n)=n2^n+\sigma$ and take
$$
 \mathcal I_z=\{n\ge1:z<F(n)\le z^2\},\qquad H=|\mathcal I_z|,
 \qquad S(u)=\sum_{n\in\mathcal I_z}\mathbf{1}_{\gcd(F(n)+u,z\#)=1}.
$$
Use a **single** uniform shift $u\bmod z\#$ for the entire row. At zero this is an exact prime test. Write $c=e^{-\gamma}/\log 2$. The mean tends to $c$. Conditional on $u$ even the law tends to Poisson with mean $2c$. Conditional on $u$ odd the count is zero. In particular
$$
 \Pr(S=0)\longrightarrow (1+e^{-2c})/2 .
$$
No average over physical prime values is involved.

**Proof.** By the index count in [TARIFF.THM007](#TARIFF.THM007), $\mathcal I_z$ is a consecutive string with $H\sim\log z/\log 2$. Every output is odd. Given $u$ even the mean is $H\prod_{2<q\le z}(1-1/q)\sim2c$, by Mertens. We work under this conditioning.

Fix $k\ge1$. Select an ordered tuple of $k$ distinct indices uniformly in the string. Let $\nu_q$ count the distinct output residues in the tuple modulo the odd prime $q$, and write
$$
 G(a,b)=\prod_{a<q\le b,\ q>2}
 \frac{1-\nu_q/q}{(1-1/q)^k}.
$$
Independence of the prime coordinates of the shift gives
$$
 \mathbb E[(S)_k\mid u\text{ even}]
   =(H)_k\left(\prod_{2<q\le z}(1-1/q)\right)^k
       \mathbb E_{\mathrm{tuple}}G(2,z),
$$
where $(s)_k=s(s-1)\cdots(s-k+1)$. We show that the last expectation tends to one.

**Small primes.** Put $y=\sqrt{\log H}$. Take a full index period
$P=\operatorname{lcm}_{2<q\le y}q(q-1)$, so $\log P=O(y\log y)$ and $P=H^{o(1)}$. For a uniform index modulo $P$, its outputs modulo these primes are independent and uniform. Indeed, peel off the largest prime $q$. It occurs just once in $P$. Given the index modulo $P/q$, its value modulo $q$ is still uniform, whereas $2^n$ modulo $q$ and the readings on all smaller primes are fixed. The resulting affine map modulo $q$ has unit slope. Induct with the smaller period.

For independent index choices on that period, the expected fraction of residues missed at $q$ is $(1-1/q)^k$, independently across the primes. Thus the expected normalized product is one. Replacing the draws with distinct indices in the string costs $O_k(P/H+1/H)$ in total variation, by counting residues and then excluding repetitions. Since $0\le G(2,y)\ll_k(\log y)^k$, this proves $\mathbb E_{\mathrm{tuple}}G(2,y)=1+o(1)$.

**Collision bound.** For a random ordered pair of distinct indices and any odd prime $q\le H$, the probability of equal residues is $O(1/q)$. With smaller index $m$ and difference $r>0$, equality says
$$
 (2^r-1)m+r2^r\equiv0\pmod q.
$$
For each $r$ with $2^r\not\equiv1\bmod q$ there are at most $H/q+1$ choices of $m$. In the other case $q\mid r$ is necessary, giving at most $H/q$ such differences with at most $H$ choices each. Divide by the number of pairs. For $q>H$ use the different fact that every nonzero output difference has logarithmic size $O(\log z)=O(H)$, so the sum of reciprocals of its prime divisors above $H$ is $O(1/\log H)$.

**Tail.** For $q>y>2k$ the logarithm of the local factor is
$(k-\nu_q)/q+O_k(q^{-2})$. Any positive $k-\nu_q$ requires a collision. Thus for $y\le a\le b\le H$,
$$
 \mathbb E_{\mathrm{tuple}}\big|\log G(a,b)\big|\ll_k 1/a .
$$
Take $Y=(\log H)^{k+2}$. The product on $(y,Y]$ is bounded above by a constant depending only on $k$ by Mertens, since $\log Y/\log y=2(k+2)$. Therefore its mean absolute difference from one is $O_k(1/y)$ using $|e^u-1|\le\max(1,e^u)|u|$. Multiplying by the bound on $G(2,y)$ still costs $o(1)$. On $(Y,H]$ the cruder factor bound $O_k((\log H)^k)$ suffices **for the whole product through $H$**. In fact
$$
 |G(2,H)-G(2,Y)|\le
 \max(G(2,H),G(2,Y))\,|\log G(Y,H)| .
$$
Hence the mean cost is $O_k((\log H)^k/Y)=o(1)$. Above $H$ the bound for prime divisors gives $G(H,z)=1+O_k(1/\log H)$ uniformly. Since the preceding product has bounded expectation, the assertion follows.

All conditional factorial moments therefore tend to $(2c)^k$. This identifies the limit directly. For fixed $r\ge0$ use the alternating upper and lower bounds on the probability of $S=r$ obtained by truncating
$$
 \sum_{j\ge0}(-1)^j\frac{\mathbb E[(S)_{r+j}\mid u\text{ even}]}{r!\,j!}.
$$
At a count $s\ge r$ these are the two truncations of $(1-1)^{s-r}$ multiplied by $\binom{s}{r}$. Take limits first for fixed truncation order, then let that order grow. The common limit is $e^{-2c}(2c)^r/r!$. ∎

| Problem | Window | Reference | Log term | Void cost in bits, limiting | Void deficit, limiting |
|---|---|---|---|---|---|
| [Cullen](#chart-cullen) | $z<n2^n+1\le z^2$ | Common output shift | $\log z$ | $-\log_2((1+e^{-2c})/2)$ | $c$ |
| [Woodall](#chart-woodall) | $z<n2^n-1\le z^2$ | Common output shift | $\log z$ | $-\log_2((1+e^{-2c})/2)$ | $c$ |
| [Even shifts for either sign](#chart-output-even) | Same indices | Parity prescribed | $\log z$ | $2c/\log2$ | $2c$ |

An eventual absence of primes would force a void at the particular even shift zero in every sufficiently late row. The positive limiting fraction of voids under translation settles neither infinitude question.

Use [one shift for both signs](#THIN.COR002) to see why the two void prices do not add. To ask which individual sites can be permuted after the first few tests, keep [the full survivor set](#THIN.THM003).

## Exponential windows on transformed axes

### TARIFF.THM006 · Sparse prime indices give a uniform count {#TARIFF.THM006}

Fix $p$ and a set of prime indices $q\le p/2$. Apply [TARIFF.LEM001](#TARIFF.LEM001) to integers $a+bt$ with a modulus $m_q$ at each index, giving effective moduli $n_q$ and taboo counts $u_q$. Suppose these effective moduli are pairwise coprime and $u_q\le U$ for a fixed constant. Uniformly over starts and all accessible placements,

$$
|S(I)-Ld|\le(1+U)^{\pi(p/2)}-1
              =\exp(O_U(p/\log p))-1.
$$

This follows directly from [TARIFF.THM002](#TARIFF.THM002) and the prime number theorem. A [shorter expansion](#CUT.THM005) stops as soon as the product of selected moduli exceeds the longest window considered. It gives [matching logarithmic orders](#CUT.COR001) for a single prohibition at each of the rapidly growing moduli. If $d\ge d_0>0$ and $\log L\gg p$, then $S(I)/(Ld)\to1$ uniformly, so an empty interval of that length is impossible for all sufficiently large $p$.

**Why the density floor holds in useful cases.** Require $u_q<n_q$. If $n_q\ge A B^q$ for some $A>0,B>1$, then $\sum_{q\text{ large}}u_q/n_q$ is bounded independently of $p$ and eventually each fraction is at most $1/2$. Use $\log(1-x)\ge-2x$ there. A bounded number of small indices each costs a factor no worse than $1/(\lfloor U\rfloor+1)$, by integrality and properness. This proves a uniform positive lower bound. A fixed nonzero step can shrink each modulus by at most $|b|$. For a variable step [the least prime factors](#RATE.THM001) give the exact criterion. On the four exponential sequences below it holds for every nonzero step. The [longest attainable gap](#RATE.COR001) then grows only linearly in the number of clocks.

### TARIFF.PROP003 · Which transforms qualify? {#TARIFF.PROP003}

For pairwise coprime original moduli and nonzero step $b$, the product of the discarded divisors $\gcd(b,m_q)$ divides $|b|$. Always

$$
\log M\le\sum_{q\le p/2}\log m_q
$$

when the full sequence is defined with $m_q\ge1$. If $\log m_q=O(q^j)$, this is $O(p^{j+1}/\log p)$ by the prime number theorem. When all indices are used and $\log m_q\asymp q^j$, the primes in $(p/4,p/2]$ supply the matching lower order before step reduction. An arbitrary subset may give a much smaller period.

**Mersenne.** Write $m_q=2^q-1$. Exponents congruent modulo $q$ have the same power of 2 modulo $m_q$. A common prime divisor at distinct prime indices would give an order of 2 dividing both indices, hence order one, impossible. For odd prime $p$, every prime divisor $r$ of $2^p-1$ has order $p$ for 2, so $p\mid r-1$ and $2p\mid r-1$. A composite $2^p-1$ therefore has a prime divisor on $x_t=1+2pt$ with

$$
1\le t\le L_M=\left\lfloor\frac{\sqrt{2^p-1}-1}{2p}\right\rfloor.
$$

The original moduli are odd and at most one loses a factor $p$ to the step. The previous density argument still works for bounded proper taboo counts, treating that single exception by the same uniform factor $1/(\lfloor U\rfloor+1)$. A survivor of a chosen mask is only an eligible integer. It may fail to divide $2^p-1$. A genuine divisor must additionally satisfy the divisibility test itself.

**Strong divisibility.** Let $s_n>0$ for $n>0$ and $\gcd(s_n,s_m)=s_{\gcd(n,m)}$. At distinct prime indices the quotients $m_q=s_q/s_1$ are coprime by dividing the gcd by $s_1$. Omit modulus one after checking the fixed test. For Fibonacci and Pell numbers take $U_0=0,U_1=1,U_{n+2}=aU_{n+1}+U_n$ with $a=1,2$ respectively. Consecutive terms are coprime by the recursion. The identity

$$
U_{m+n}=U_m U_{n+1}+U_{m-1}U_n\quad(m\ge1)
$$

follows by induction on $n$, hence $\gcd(U_{m+n},U_m)=\gcd(U_n,U_m)$. Euclid's algorithm gives strong divisibility. With $B=(a+\sqrt{a^2+4})/2$, the formula $U_n=(B^n-(-1/B)^n)/(B+1/B)$ satisfies the initial conditions and recurrence, giving growth $\asymp B^n$.

**Lucas.** For the companion Lucas sequence $V_n=\varphi^n+(-1/\varphi)^n$ with $\varphi=(1+\sqrt5)/2$, the identity $F_{2n}=F_n V_n$ for Fibonacci numbers follows by factoring a difference of squares. At distinct prime indices $q,r$, $\gcd(F_{2q},F_{2r})=F_2=1$. Thus the $V_q$ are pairwise coprime on this index set, even though the companion sequence lacks general strong divisibility.

**Elliptic divisibility.** The chart below is conditional on the specified normalised sequence having coprime prime-index terms with $\log m_q\asymp q^2$. Both properties must be verified for the actual sequence and normalisation used. See [the four rational halves](#WIT.PROP002) for a family with [proved quadratic bounds](#WIT.THM002) and [compulsory hits](#WIT.THM003).

### TARIFF.COR002 · The two costs at exponential scale {#TARIFF.COR002}

The next chart concerns the disappearance of **all mask survivors** on consecutive progression indices. Fix $0<d_0=e^{-a}<1$ and allow the individual taboo counts to vary, keeping $d\ge d_0$. Write $D_1=p^2/\log p$, $D_2=p^3/\log p$, and $P=\mathcal R_a(L,\pi(p/2))$ from [the moment chart](#moments). The budget column gives two distinct necessary bounds. The first is on actual classes $R$. The second is on the measured contrast $B_*$. If there are no active tests, a void is impossible. All lengths are rounded down to integer sites.

| Axis family | Index length $L$ | Density | Depth bound | Necessary budgets | Count deficit |
|---|---|---|---|---|---|
| [Mersenne](#chart-mask-mersenne) | $L_M\asymp2^{p/2}/(2p)$ | $d\ge d_0$ | $H\ll D_1$ | $R\gg_a P$, $B_*\gg Ld_0/D_1$ | $\ge d_0 L$ |
| [Fibonacci](#chart-mask-fibonacci) | $\varphi^{p/2}$ | $d\ge d_0$ | $H\ll D_1$ | $R\gg_a P$, $B_*\gg Ld_0/D_1$ | $\ge d_0 L$ |
| [Lucas](#chart-mask-lucas) | $\varphi^{p/2}$ | $d\ge d_0$ | $H\ll D_1$ | $R\gg_a P$, $B_*\gg Ld_0/D_1$ | $\ge d_0 L$ |
| [Pell](#chart-mask-pell) | $(1+\sqrt2)^{p/2}$ | $d\ge d_0$ | $H\ll D_1$ | $R\gg_a P$, $B_*\gg Ld_0/D_1$ | $\ge d_0 L$ |
| [Strong divisibility, $m_q\asymp B^q$, $B>1$](#chart-mask-sds) | $B^{p/2}$ | $d\ge d_0$ | $H\ll D_1$ | $R\gg_a P$, $B_*\gg Ld_0/D_1$ | $\ge d_0 L$ |
| [Elliptic, conditional as above](#chart-mask-eds) | $\exp(cp^2)$, $c>0$ | $d\ge d_0$ | $H\ll D_2$ | $R\gg_a P$, $B_*\gg Ld_0/D_2$ | $\ge d_0 L$ |

**Proof.** Apply [TARIFF.THM001](#TARIFF.THM001) and [TARIFF.THM002](#TARIFF.THM002) with the period bounds just proved. The explicit estimate $R\ge F_{d_0}(L)$ holds in every row. Use [the odd-degree tests](#MOMENT.THM002) and [the boundary estimate](#MOMENT.THM003) for the stated powers. For example, a void on the Mersenne divisor progression forces

$$
B_*\gg d_0\,\frac{2^{p/2}\log p}{p^3},\qquad
R\gg_a\left(\frac{2^{p/2}}{p}\right)^{1/(2\lfloor a\rfloor+1)}.
$$

Here we have used the explicit test in [MOMENT.THM001](#MOMENT.THM001). The first bound measures an excess at some node of the period tree. The second grows exponentially with $p$ even though it counts only individual forbidden classes. For Fibonacci, Lucas and Pell with prime $p$ and $a\le1$, [exact averaging](#MOMENT.COR001) excludes any void on these lengths for large $p$, even with unbounded menus. ∎

For [bounded counts](#TARIFF.THM006), even a single survivor anywhere on the wheel suffices to rule out these voids eventually, by [the frequency bound](#TARIFF.THM010). The other lengths are comparison scales suggested by term growth. No equivalence between a blank progression and the absence of prime terms has been assumed.

### TARIFF.THM010 · A sharp void bound even with shared factors {#TARIFF.THM010}

Take any finite list of progression tests after [pullback](#TARIFF.LEM001), and suppose at least one index passes them all. For $u_i$ excluded classes on clock $n_i$, put $R=\sum_i u_i$ and $D=\prod_i(1+u_i)$. **Every string of $D$ consecutive indices contains a survivor.** In particular
$$
 d\ge 1/D,\qquad
 L\text{ consecutive rejections}\quad\Longrightarrow\quad
 L+1\le D\le 2^R .
$$
Here $d$ is the joint density over a common period. No quantitative floor or independence is assumed.

**Proof.** Write $e(s)=\exp(2\pi i s)$ and use the auxiliary function
$$
 F(t)=\prod_i\prod_{a\in T_i}\left(1-e((t-a)/n_i)\right).
$$
It is nonzero precisely at passing indices. Each clock contributes a polynomial of degree $u_i$ in $e(t/n_i)$. Collecting equal frequencies gives $F(t)=\sum_{j=1}^r c_j z_j^t$ with $1\le r\le D$, distinct nonzero $z_j$ and nonzero coefficients. Vanishing at $b,\ldots,b+r-1$ would annihilate the vector $(c_j z_j^b)_j$ by a Vandermonde matrix whose determinant is a nonzero product of differences. Hence every such string contains a survivor. Average its count over the starts of a common period to get $rd\ge1$. ∎

The [class bound is sharp](#chart-shared-length) over arbitrary clocks. For $i=1,\ldots,R$ reject $2^{i-1}\bmod 2^i$. This removes exactly the integers not divisible by $2^R$. Thus a gap of length $2^R-1$ coexists with density $2^{-R}$. For a fixed list or a prescribed positive floor, further restrictions can raise the price.

**Bounded prime-index menus.** At most $U$ accessible prohibitions at each of at most $\pi(p/2)$ indices give $D\le(1+U)^{\pi(p/2)}$. If the joint mask is nonempty then [compatible inclusion and exclusion](#CUT.THM001) gives, even with overlaps,
$$
 \frac{|S(I)-Ld|}{Ld}\le\frac{D(D-1)}L=o(1)
 \qquad(\log L\gg p,\ U\text{ fixed}).
$$
This conclusion needs only one global survivor. Local properness alone can fail with overlapping tests.

For pairwise coprime effective clocks the density has the stronger bound
$d\gg_U(\log(2+N))^{-U}$, where $N$ is the number of nonconstant clocks and $U$ is a fixed positive integer. In increasing order the $i$th modulus is at least the $i$th prime, since the first $i$ moduli have distinct least prime factors. Those with index at most $\pi(2U)$ contribute a bounded number of factors at least $1/(U+1)$. For the rest compare with $\prod_{2U<q\le p_N}(1-U/q)$, where $p_N$ is the $N$th prime. The logarithm differs by $O_U(1)$ from $U$ times the logarithm of the Mertens product on these primes, by summability of $q^{-2}$. The prime number theorem gives the stated bound. Using the first $N$ primes and $\min(U,q-1)$ exclusions on each shows the order is sharp.

A constant floor itself can fail even under these step assumptions. Let $m_q=q^{\lceil q/\log q\rceil}$ for each prime and $s_n=\prod_{q\mid n}m_q$ for positive $n$. The moduli are coprime, $\log m_q\sim q$ and $\gcd(s_n,s_m)=s_{\gcd(n,m)}$ by inspection. At indices $q\le p/2$, set the progression step to $b=\prod_{q\le \log p}(m_q/q)$. Then $\log(2b)=O((\log p)^2)=o(p)$. The clocks through $\log p$ reduce to $q$. Forbidding zero on every clock of $bt$ makes the joint density asymptotic to $e^{-\gamma}/\log\log p$, since the remaining reciprocal moduli have a vanishing tail. The [vanishing density](#chart-cut-thin-floor) and uniform relative count on exponential windows are consistent.

### TARIFF.PROP008 · Charging an actual Lucas or Pell divisor {#TARIFF.PROP008}

Take a prime index $p>5$. Let $N$ be the Lucas number $V_p$ or the Pell number $U_p$ with $a=2$. There is an exact compositeness test on the prime set

$$
T=\{q\le\sqrt N:q\text{ prime},\ q\equiv\pm1\bmod 2p\}.
$$

The term is composite exactly when $Z(0)>0$, where $Z(h)=\sum_{q\in T}\mathbf{1}_{q\mid N+h}$. With a common shift $h$ uniform modulo $\prod_{q\in T}q$,

$$
\lambda=\mathbb E Z(h)=\sum_{q\in T}\frac1q\ll\frac{\log p}{p}.
$$

**Proof.** Both terms are odd. The Lucas residues modulo two repeat $0,1,1$ and the Pell residues alternate $0,1$. For Lucas, $V_p^2-5F_p^2=4(-1)^p$ excludes the divisor five. For any odd prime divisor $q$ of the term, the roots $\alpha,\beta$ of $X^2-aX-1$ in a splitting field modulo $q$ are therefore distinct and nonzero. Here $a=1$ for Lucas and $a=2$ for Pell. Raising to the power $q$ permutes the roots, so $\rho=\alpha/\beta$ has order dividing $q-1$ or $q+1$.

For Lucas, the recurrence gives $\alpha^p+\beta^p=0$. Thus $\rho^p=-1$ and $\rho\ne-1$ since $\alpha+\beta=1$. The order is $2p$. For Pell, $(\alpha^p-\beta^p)/(\alpha-\beta)=0$ yields order $p$ since $\rho\ne1$. In this case $q\pm1$ is also even. These facts give the stated congruences. A composite term has a prime divisor at most its square root, proving the test.

To bound the sum, write $q=2pk\pm1$ and split $k$ into blocks $Y\le k<2Y$ with $Y=2^j$. On each block apply [CH25.LEM002](#CH25.LEM002) with cap one and cutoff $x=Y^{1/B(1)}$, for $x\ge2$. Omit $2$ and $p$ so that the step $2p$ is invertible. Every candidate exceeds $x$ and hence all prime candidates survive. The upper estimate and Mertens' product bound give $\ll Y/\log(2Y)$ survivors, also valid by enlarging the constant on the finitely many smaller blocks. Each reciprocal is at most $1/((2p-1)Y)$. Since $\log N=O(p)$, summing over $0\le j\ll p$ and both signs gives the claim. ∎

For nonempty $T$ the information cost of a hit is $I=-\log_2\Pr(Z(h)>0)\ge-\log_2\lambda$, at least $\log_2 p-\log_2\log p-O(1)$. The reference samples translates of a single target with its trial list held fixed. No independence across prime indices is needed. If $T$ is empty then the term is prime.

| Composite term | Trials | Mean per trial | Hit price | Required hits | Count excess |
|---|---|---|---|---|---|
| [Lucas $V_p$](#chart-lucas) | $T$ through $\sqrt{V_p}$ | $\lambda/\#T$ | $I\ge-\log_2\lambda$ | $\ge1$ | $\ge1-\lambda$ |
| [Pell $U_p$](#chart-pell) | $T$ through $\sqrt{U_p}$ | $\lambda/\#T$ | $I\ge-\log_2\lambda$ | $\ge1$ | $\ge1-\lambda$ |

For example, $U_7=169=13^2$ has one distinct trial divisor, $13\equiv-1\bmod 14$. Also $V_{23}=64079=139\cdot461$ has just one divisor in its prime trial list, $139\equiv1\bmod46$. Even a large price for a hit among translates does not bound how often the distinguished shift zero produces one.

### TARIFF.THM008 · The remaining Lucas indices and the price of their witnesses {#TARIFF.THM008}

For a companion Lucas prime $V_n$ with $n>1$, either $n$ is prime or $n=2^j$. The second list has its own divisor experiment. Write $n_j=2^j$, $j\ge1$, and $N_j=V_{n_j}$. Take as trials $T_j$ the primes $\ell\le\sqrt{N_j}$ in the following classes.

| Type | Modulo $4n_j$ | Modulo $5$ |
|---|---|---|
| Split | $1$ | $\pm1$ |
| Nonsplit | $2n_j-1$ | $\pm2$ |

A composite $N_j$ has a prime divisor on this list. Under one common additive shift $h$, count $Z_j=\#\{\ell\in T_j:\ell\mid N_j+h\}$. The address is uniform modulo the product of the distinct primes in all rows observed. Then
$$
 \lambda_j=\mathbb E Z_j=\sum_{\ell\in T_j}\frac1\ell
 \sim\frac{\log n_j}{2n_j},
 \qquad
 -\log_2\Pr(Z_j>0)=\log_2\frac{2n_j}{\log n_j}+o(1).
$$
A matching on $J\le j\le K$ means that the hits can be chosen with distinct primes. Uniformly in finite $K\ge J$ as $J\to\infty$,
$$
 \Pr(\text{matching})=(1+o(1))\prod_{j=J}^K\lambda_j .
$$
Thus the matching price is $\sum_{j=J}^K(-\log_2\lambda_j)+o(1)$ bits, with the **actual** means inside the sum. This event is compulsory at zero if all those terms are composite.

**Indices and congruences.** Let $\alpha,\beta$ be the roots of $X^2-X-1$. If $n=rm$ with $r>1$ and odd $m>1$, then $V_r$ divides $V_n$. The quotient of $x^m+y^m$ by $x+y$ is a symmetric integral polynomial, so its value at $\alpha^r,\beta^r$ is integral by their integral sum and product. Strict increase from index one gives $1<V_r<V_n$. Every composite index with an odd factor has this form.

Now let $\ell\mid N_j$ be prime. Parity and $V_n^2-5F_n^2=4$ at even indices exclude two and five. Over the splitting field modulo $\ell$, $\rho=\alpha/\beta=-\alpha^2$ satisfies $\rho^{n_j}=-1$. Its order is exactly $2n_j$ since $n_j$ is a power of two. This also makes genuine prime divisors distinct across the rows.

By the [fifth-root test](#CH25.LEM026) splitting occurs precisely at $\ell\equiv\pm1\bmod5$. In the split case $2n_j\mid\ell-1$, so $\ell\equiv1\bmod4$ and $\rho^{(\ell-1)/2}=1$. Thus $4n_j\mid\ell-1$. In the other case $\alpha^\ell=\beta$, giving $\alpha^{\ell+1}=-1$ and $\rho^\ell=\rho^{-1}$. Now $2n_j\mid\ell+1$, so $\ell\equiv-1\bmod4$ and $\rho^{(\ell+1)/2}=-1$. Hence $\ell+1$ is an odd multiple of $2n_j$. This proves both restrictions. The square-root endpoint is included.

**A single row.** The four reduced classes have modulus $20n_j$ with $\varphi(20n_j)=8n_j$. Put $n=n_j$ and fix $0<\delta<1$. The [uniform reciprocal progression estimate](#CH25.THM020) applied with $X=n$ and lower endpoint $\exp(n^\delta)$ gives
$$
 \sum_{\substack{\ell\in T_j\\\ell>\exp(n^\delta)}}\frac1\ell
 =\frac{(1-\delta)\log n+O(1)}{2n}+O_\delta(n^{-5})
$$
since $\log\sqrt{N_j}\asymp n$. For the small primes use the argument of [CH25.LEM027](#CH25.LEM027). On each block $Y\le k<2Y$, $Y=2^u$, the trials $2nk\pm1$ are units at two and have one root per odd prime. The [upper sieve](#CH25.LEM002) through $Y^{1/(2B)}$ with its cap-one constant $B\ge1$ leaves $O(Y/\log(2Y))$ positions per sign by Mertens. Every prime trial there survives because it exceeds the cutoff. Thus, with a constant independent of $\delta$,
$$
 \sum_{\substack{\ell\in T_j\\\ell\le y}}\frac1\ell
 \ll \frac{1+\log\log(3y)}{n}.
$$
Use $y=\exp(n^\delta)$, divide by $(\log n)/n$ and let $\delta$ decrease to zero after $j$ grows. This proves the mean. Different primes are independent within one row, so the probability of at least one hit lies between $\lambda_j-\lambda_j^2/2$ and $\lambda_j$.

**A whole block.** Independently draw one trial in each row with probabilities $1/(\ell\lambda_j)$. These draws are auxiliary. The arithmetic address remains a single shift. Any injective choice of primes defines a matching event of probability $\prod_j 1/\ell_j$ under that shift. Summing yields the upper bound $\prod_j\lambda_j$.

For $i<j$, the chance that the two auxiliary draws are equal is at most
$$
 \frac1{\lambda_i\lambda_j}\sum_{\ell\in T_j}\frac1{\ell^2}
 \ll \frac{2^{i-j}}{ij}.
$$
Indeed, summing squares of reciprocals along $2n_j k\pm1$ costs $O(n_j^{-2})$. The sum of the displayed bounds over $J\le i<j$ is $O(1/J)$, by summing first with $j=i+r$.

We must also avoid paying several times for the same address. Let
$$
 D_j=\prod_{1\le i<j}(N_j-N_i),\qquad
 B_j=\{\ell\in T_j:\ell\mid D_j\},\qquad
 b_j=\sum_{\ell\in B_j}\frac1\ell .
$$
Then $b_j\ll 2^{-j}\log(2j)$. Up to $2^{4j}$ this follows from the small-prime estimate. Above it there are at most $O(j2^j)$ possible primes since $\log D_j=O(j2^j)$. Discard draws where the choice in row $j$ and at least one choice in a smaller row both belong to $B_j$. By independence the total probability discarded for this reason is at most
$$
 \sum_{j\ge J}\frac{b_j}{\lambda_j}
          \sum_{J\le i<j}\frac{b_j}{\lambda_i}
 \ll \sum_{j\ge J}\frac{\log^2(2j)}{j^2}=o(1),
$$
using $\sum_{i<j}2^i/i\ll2^j/j$.

For every retained injective choice require all chosen hits and no hit at an unassigned prime. Conditional on the chosen hits the latter requirement costs a probability factor at least $1-\sum_{j\ge J}\lambda_j=1-o(1)$ by independence of unused prime coordinates. On this event a different matching must permute the chosen primes. Take its largest moved row $j$. Its own prime would also hit a smaller row, and a prime from a smaller row would hit $j$. Both would be in $B_j$, contrary to retention. The events just constructed are therefore disjoint. Summing their probabilities proves the matching formula. ∎

| Problem | Window | Reference | Log term | Required witnesses | Discrepancy or price |
|---|---|---|---|---|---|
| [Lucas index reduction](#chart-lucas-index) | $n=rm$, $r,m>1$, $m$ odd | Exact divisor | none | $V_r$ | Prime count zero on these indices |
| [One dyadic term](#chart-lucas-dyadic) | $n=2^j$ | $\lambda_j\sim(\log n)/(2n)$ | $\log_2(2n/\log n)$ | One prime hit | Excess $\ge1-\lambda_j$ |
| [All dyadic terms composite](#chart-lucas-matching) | $J\le j\le K$ | Shared shift | $J\to\infty$ | Distinct hit primes | Matching price $\sum_{j=J}^K(-\log_2\lambda_j)+o(1)$ bits |

For example, $V_8=47$ has a nonsplit divisor $47\equiv15\bmod32$ and $47\equiv2\bmod5$. This divisor is above the trial limit, consistent with primality. The [prime-index test](#LATE.COR001) together with the dyadic test accounts for every possible large Lucas prime. Neither price determines the eventual behaviour of shift zero.

## What survives a change of perspective?

### TARIFF.PROP004 · Chains, folds and the lost multiplicity {#TARIFF.PROP004}

A binary path $b_1,\ldots,b_m$ acts by $x\mapsto2^m x+\sum_{j=1}^m b_j 2^{m-j}$. This follows by successively appending the bits. The same calculation works on every odd modulus at once and permutes each odd clock. Erase each parenthesis separately and read $L$ as zero and $R$ as one. For instance $(L)(RL)R$ gives $0101$. Starting from $1$ the successive values are $2,5,10,21$. Concatenation appends the two erased strings. Their lengths add, and the second affine map acts after the first. On the odd clocks a fixed word preserves a uniform seed. On the $2$-power clocks it fixes as many low bits as have been appended, up to the precision of the clock.

**Exchange the bits or test the endpoint.** Start at one and draw all sixteen four-bit words equally. Their bit positions are exchangeable. Their endpoints are $16,\ldots,31$. Modulo fifteen only residue one occurs twice, giving total variation $7/120$ from Haar. On these endpoints the twin tests through three leave $18,24,30$. The labels at five are $3,4,0$ and the pass rate is $2/3$, against $3/5$ on the whole wheel.

At the physical cutoff five the centres instead run from 7 to 24. Through three they reduce to $12,18,24$. Their five-bit words $01100,10010,11000$ all have weight two. The first two pass at five and the third fails since its right endpoint is 25. Permuting the bit positions uniformly would replace the three observed words by all ten of that weight. A path supplies an address. The [law of its observations](#PROBE.LEM001) still has to be specified.

Freezing a set of axes changes the experiment. Suppose $Q$ is the product of the frozen moduli and $a\pm r+Qt$ are two progressions. Let $\epsilon_\pm$ be the pass indicators at the frozen residues and $d'$ the density on the remaining axes. Their counts satisfy

$$
S_+-S_-=(\epsilon_+-\epsilon_-)Ld'
           +\epsilon_+\Delta_+-\epsilon_-\Delta_-,
$$

where each discrepancy uses the pulled-back tests on the remaining axes. This follows by factoring out the fixed indicators. With $Q=3$, $a=0$, $r=1$ and the only taboo $1\bmod3$, one count is zero and the other is $L$. A fold of the geometry preserves the passing set only when its action preserves the tests as well.

**Partial observations.** On a uniform CRT block let $g_S$ mean the product on the observed axes and $d_S$ their density. Independence gives

$$
\mathbb E(g-d\mid S)=d_{S^c}(g_S-d_S).
$$

For any test depending only on those axes this gives the exact remaining bias by multiplication and averaging. For instance, take $h=g_S$. The correlation is $d_{S^c}d_S(1-d_S)$, positive when the observed event is nontrivial and all remaining tests are proper. Fourier factorisation gives the same answer. With normalised coefficients every nontrivial joint character has coefficient equal to the product of the local passing coefficients, including the factor $1-t_i/n_i$ at each trivial coordinate. This product can vanish. On the clock of four the indicator of odd residues has zero coefficient at frequency one. Subtracting $d$ removes only the joint constant. A nontrivial local factor has magnitude at most $t_i/n_i$ by summing on the forbidden classes instead. In contrast, the product of *individually centred* local functions has zero conditional mean as soon as one coordinate is omitted. That is a different observable.

### TARIFF.PROP005 · Opposite angles and fresh tests {#TARIFF.PROP005}

For both signs of an integer $n\ge4$ use the same cutoff $y=\lfloor\sqrt n\rfloor$ and let $A_y(x)$ average the least nonnegative angles $(x\bmod q)/q$ over primes $q\le y$. Let $\omega_y(u)$ count those primes dividing $u$, with $\omega_y(0)=\pi(y)$. Then

$$
A_y(n)+A_y(-n)=1-\omega_y(n)/\pi(y).
$$

Each nonzero angle and its opposite sum to one, and the zero angles contribute zero. Thus their midpoint is displaced by $\omega_y(n)/(2\pi(y))$ and the larger absolute deviation from $1/2$ is at least this quantity. If **both** means are at most $1/2-\delta$, at least $2\delta\pi(y)$ of the primes divide $n$. Merely knowing their absolute deviations loses the sign. Individual deviations can cancel. At $n=11$ the two angles averaged over $2,3$ give means $7/12$ and $5/12$ even though $\omega_y(11)=0$. Angular equidistribution for a growing prime row requires separate input, such as [CH05.THM002](#CH05.THM002).

For integer $T\ge1$ a one-sided estimate follows from the same division:

$$
|A_y(n)-1/2|\le
\frac{\sum_{s=-T}^{T}\omega_y(n+s)}{2\pi(y)}
+\frac1{\pi(y)}\sum_{q\le y}\left(1/2-T/q\right)_+ .
$$

Indeed if the residue is within $T$ of zero on the circle, charge its deviation by at most $1/2$ to a divisor of some $n+s$. All other residues contribute at most the positive part displayed.

**Adding a prime.** Suppose a new coprime modulus rejects a fraction $x$ and deletes $D_I$ old survivors in $I$. Exact subtraction gives $\Delta_{\mathrm{new}}=\Delta_{\mathrm{old}}+Ldx-D_I$. With old phases fixed and a uniform new phase, $\mathbb E D_I=xS(I)$, so $\mathbb E\Delta_{\mathrm{new}}=(1-x)\Delta_{\mathrm{old}}$. No monotone growth of absolute discrepancy at a prescribed start follows. For example keep only the parity test and append unrestricted axes. The discrepancy on any interval stays at most $1/2$ while $\lceil\log_2(p\#)\rceil$ grows without bound.

| Observation | Window | Reference | Log term | Required input | Exact or necessary displacement |
|---|---|---|---|---|---|
| [Append a chain](#chart-chain-suffix) | $m$ new bits | Uniform seed | Precision $e$ at two | Keep bit order | Odd clocks stay uniform, $\min(e,m)$ low bits fixed |
| [Same bit count](#chart-chain-physical) | Centres 7 through 24 | Three surviving words | Five bits | Test at five | Two pass, one fails |
| [Two low means](#chart-chain-angle) | Both signs, common cutoff | $1/2$ | None | Both short by at least $\delta$ | At least $2\delta\pi(y)$ prime divisors on the list |
| [Opposite progressions](#chart-opposite-ap) | $L$ terms each | $d'$ after freezing | $H'$ of free axes | each free error $\le 2H'B_{*,\pm}$ | frozen difference contributes $(\epsilon_+-\epsilon_-)Ld'$ |
| [Partial-axis test $g_S$](#chart-partial-axis) | complete period | $d$ | none | observe $S$ | covariance $d_{S^c}d_S(1-d_S)$ |
| [Folded angular average](#chart-opposite-angle) | primes through $y$ | $1/2$ | none | $m$ zero angles | midpoint shift $m/(2\pi(y))$ |
| [Inject one axis](#chart-add-axis) | $L$ sites | $d(1-x)$ | none | $D_I$ actual deletions | change $Ldx-D_I$ |

These rows use identities. For example the last row gives the precise deletion count needed for any specified change of discrepancy. Even [repeated active exclusions](#CUT.COR002) can leave a vanishing loss. The progression, partial-axis and angular rows lead to the [exact folded test](#CUT.THM002), the [best partial observation](#CUT.THM003) and the [best radius for the angular estimate](#CUT.THM004).

## A single bright site

### TARIFF.LEM002 · Four questions about a circle {#TARIFF.LEM002}

Let $U$ contain $u$ forbidden sites on a cycle of size $P\ge1$. The passing set has density $1-u/P$. In a window of length $L$, complete turns contribute zero discrepancy. With $r=L\bmod P$, let $b$ be the number of forbidden sites in the last $r$ consecutive positions. Then

$$
\Delta=ru/P-b,\qquad
\max(0,r+u-P)\le b\le\min(r,u).
$$

Both endpoints are attainable when placements vary. In particular $|\Delta|\le u$. For $1\le L\le P$, the following are exact minima.

| Demand | Window | Passing density | Log term | Minimum $u$ | Count effect |
|---|---|---|---|---|---|
| [Empty one prescribed arc](#chart-circle-one) | $L$ sites | $1-L/P$ at optimum | none | $L$ | deficit $L(1-L/P)$ |
| [Strike every arc at least once](#chart-circle-meet) | all length-$L$ arcs | $1-\lceil P/L\rceil/P$ at optimum | none | $\lceil P/L\rceil$ | at most $L-1$ survivors per arc |
| [Empty every arc](#chart-circle-all) | all length-$L$ arcs | zero | none | $P$ | zero mean |
| [Remove a known unique hit from its own support](#chart-singleton-delete) | all arcs containing it | original $1/P$ | none | one further class | original count drops by one |

**Proof.** The range of $b$ is the intersection bound for two subsets of sizes $r$ and $u$. For one empty arc, forbid every site of the arc. To strike every arc, count incidences. Each taboo hits exactly $L$ of the $P$ arcs, so $uL\ge P$. Marking $0,L,2L,\ldots,\lfloor(P-1)/L\rfloor L$ suffices as the gap between consecutive marks is at most $L$, including the wrap. To empty all arcs forbid every site. A given marked site appears in exactly $L$ arcs, whose starting points are $x-L+1,\ldots,x$ modulo $P$ for the mark at $x$. A unique hit is removed by forbidding that one site. Finally a uniform strict deficit relative to a menu's own mean on **all** translates is impossible by averaging. ∎

At $P=12$ and $L=4$, marking $0,4,8$ meets every four-site arc. Each arc still contains three survivors. The distinction between hitting and emptying accounts for a factor four here.

### TARIFF.PROP006 · Beal and ABC as conditional observations {#TARIFF.PROP006}

**Exponent cycle.** Suppose $A^x+B^y=C^z$ for positive integers with $x,y,z>2$ and $\gcd(A,B,C)=1$. Any common prime divisor of $A$ and $C$ would divide $B$, so $A$ is invertible modulo $C^z$. Put $P=\operatorname{ord}_{C^z}(A)$. Then

$$
A^t\equiv-B^y\pmod{C^z}\quad\Longleftrightarrow\quad t\equiv x\pmod P
$$

by dividing by $A^x$. For $1\le L\le P/2$ there is exactly one hit on $[x-L+1,x+1)$, allowing negative powers of the unit. Its excess is $1-L/P\ge1/2$. If $P=1$ the indicated range is empty. This calculation holds for any attained target in a cyclic orbit. Finding an equality of powers requires additional information.

**Radical and prime powers.** For a coprime positive triple $a+b=c$ with $c>1$, let $y$ be the largest prime divisor of $c$. Impose $n\equiv0\bmod q^{v_q(c)}$ for $q\mid c$ only. The period is $c$, the density $1/c$ and the literal budget $\sum_{q\mid c}(q^{v_q(c)}-1)$. On $[y+1,y^2)$ the count is exactly

$$
\left\lfloor\frac{y^2-1}{c}\right\rfloor
 -\left\lfloor\frac{y}{c}\right\rfloor .
$$

Indeed the mask selects the multiples of $c$. Additional coprimality tests on other primes would change the density. If $c>\operatorname{rad}(abc)^{1+\varepsilon}$, where $\operatorname{rad}$ multiplies the distinct prime divisors, then $y<c^{1/(1+\varepsilon)}$. This is an upper bound on the window scale. It implies neither inclusion of $c$ nor uniqueness there.

For example, $1+8=9$ has radical $6$ and $y=3$. The interval $[4,9)$ excludes $9$. By contrast $8+15625=15633$ has radical $5790$ since $15633=3^4\cdot193$. The interval $[194,37249)$ contains both $15633$ and $31266$. Both examples satisfy the displayed strict inequality for $\varepsilon=1/20$, as can be checked by raising to the twentieth power. An interval independently aligned to a known multiple, $[c,c+L)$ with $L\le c$, always contains exactly one multiple, irrespective of the radical.

| Test | Window | Density | Log term | Literal budget | Exact displacement |
|---|---|---|---|---|---|
| [Beal orbit, conditional on equality](#chart-beal-orbit) | length $L\le P/2$ ending at $x$ | $1/P$ | none | $P-1$ to specify a singleton by its complement | $1-L/P$ |
| [ABC multiple test](#chart-abc-count) | $[y+1,y^2)$, $L=y^2-y-1$ | $1/c$ | none | $\sum_{q\mid c}(q^{v_q(c)}-1)$ | floor count above minus $L/c$ |
| [Aligned multiple](#chart-abc-aligned) | $[c,c+L)$, $1\le L\le c$ | $1/c$ | none | same | $1-L/c$ |

These are exact conditional or finite observations. No lower bound separating the proposed arithmetic counterexamples from ordinary attained congruences follows from a single aligned hit.

### TARIFF.PROP007 · A finite discrepancy test and the limits of counting {#TARIFF.PROP007}

A product of local passing sets on independent residue axes accepts a Cartesian product in CRT coordinates. If all sets are nonempty then a full period has at least one passing site, and the number of passing sites is the product of their sizes. Thus separate local satisfiability does not certify agreement on shared variables. For example the two demands that the same Boolean variable be true and false each have a local witness. Their conjunction has none. With three distinct Boolean variables the eight three-literal clauses obtained by taking every pattern of signs are each satisfiable. Every assignment falsifies exactly one of them. A solitary accepted class on a cycle also has no protection against a taboo at precisely that class. At period 1024 a single strike eliminates the hit on all 512 arcs of length 512 containing it.

There is a second limitation. Suppose an observed set has $m$ sites in an interval of length $L$. If the score is the infimum of $|m-Ld|$ over all product-test densities with unrestricted precision and no requirement to match the observed sites, the score is zero. At the single modulus $2^e$ permit $\lfloor 2^e m/L\rfloor$ classes. The error is less than $L2^{-e}$, tending to zero. This argument uses only the count. It separates no complexity classes. A [comparison of two witnesses](#PROBE.PROP001) gives the exact number of errors hidden by one such count, and [the fixed-length estimate](#PROBE.THM002) tests the effect of imposing both a period cap and a budget cap.

| Finite question | Window | Reference | Log term | Cost or missing hypothesis | Discrepancy |
|---|---|---|---|---|---|
| [Local versus simultaneous acceptance](#chart-joint-accept) | full CRT period | product density | none | agreement on shared variables required | product count exact for independent tests |
| [Deleting one marked witness](#chart-singleton-delete) | any arc containing it of length $L\le P$ | $1/P$ before deletion | none | one targeted taboo | loss of one hit |
| [Density fit for a finite set](#chart-dyadic-fit) | $L$ sites | dyadic density | precision $e$ | unrestricted complement size | infimum zero |
| [P versus NP](#chart-pnp) | no arithmetic window fixed by the question | no intrinsic law supplied | undetermined | open correspondence between computational cost and admissible tests | no separating bound established |

The finite computations make a useful demand on any proposed chart. The family of observations, the allowed modifications and their cost must be determined independently of the answer. Otherwise a chart can measure the freedom to choose coordinates instead of a property of the objects being counted.
