# How many classes buy an empty interval?

A demon has to clear the same six places, $0$ through $5$, in each of two experiments. Give it one clock with a positive passing fraction. It must pay for six different forbidden classes. Give it the clocks $3$ and $5$. If the passing classes are $0$ on the first and $0,3$ on the second, the survivors are $0,3$ in a turn of fifteen. Shifting both menus sends them to $6,9$. The same six places are clear for **five** classes, and the demon gets five more empty sites in the same gap.

Now fix the fraction of a turn that must remain alive. The cost changes abruptly. On at most two clocks, keeping a fifth alive allows a budget of order $\sqrt L$ for an empty interval of length $L$. Keeping a quarter alive costs order $L$. With as many clocks as desired the threshold for **positive cost per site** moves to $1/e$.

## Discrepancy blowout chart

Use the [effective clocks](#TARIFF.LEM001) after progression reduction. Their moduli $q_i\ge2$ are pairwise coprime. A clock permits $u_i>0$ residues and forbids $t_i=q_i-u_i$. Ignore clocks with no prohibitions. Write

$$
 \alpha_i=u_i/q_i,\quad x_i=1-\alpha_i,\quad
 M=\prod_i q_i,\quad d=\prod_i\alpha_i,\quad
 R=\sum_i t_i,\quad H=\lceil\log_2 M\rceil .
$$

Fix $0<d_0<1$. Minimise $R$ subject to **both** $d\ge d_0$ and zero survivors in one prescribed interval of $L\ge1$ consecutive sites. Let $P_k(L,d_0)$ denote that minimum over at most $k$ clocks, $P_\infty$ the minimum over arbitrary finite lists. The moduli and menus may be chosen. Every statement about these minima holds also when only distinct odd primes are allowed, except where a construction specifies composite clocks. A single prime greater than $L/(1-d_0)$ always suffices. Translating all local sets moves a gap to the prescribed address without changing its cost. A fixed arithmetic mask need not allow that move.

Let $a=-\log d_0$, $\alpha=d_0^{1/k}$, $\delta=1-k\alpha$, $C_k=k(1-\alpha)/\delta^{1/k}$ when $\delta>0$, $T(L)=\log L/\log\log L$ and $E_L=L^{3/4}(\log L)^{1/4}$. The symbol $v_+$ means $\max(v,0)$. Every void loses $K=Ld$ survivors against Haar, so the [tree contrast](#TARIFF.THM001) always costs at least $K/(2H)$. The following prices count **individual residue prohibitions**.

| Problem | Window | Passing fraction | Log term | Minimum classes | Count loss |
|---|---|---|---|---|---|
| [One clock](#chart-budget-one) | $L$ sites | $d\ge d_0$ | none | $P_1=L$ | $Ld$ |
| [At most $k\ge2$ clocks](#chart-budget-sparse) | $L$ sites | $d_0<k^{-k}$ | none | $P_k\sim C_k L^{1/k}$ | $Ld$ |
| [First change of exponent](#chart-budget-edge) | $L$ sites | $k^{-k}\le d_0<(k-1)^{-(k-1)}$ | none | $P_k\asymp L^{1/(k-1)}$ | $Ld$ |
| [Any number of clocks](#chart-budget-linear) | $L$ sites | $d_0>1/e$ | $a$ | $P_\infty=(1-a)L+O(L^{2/3}T(L)^{1/3})$ | $Ld$ |
| [At the threshold](#chart-budget-critical) | $L$ sites | $d_0=1/e$ | $\log L$ | $(2/3-o(1))\sqrt{L\log L}\le P_\infty\ll L^{3/4}T(L)^{1/4}$ | $Ld$ |
| [Below the threshold](#chart-budget-low) | $L$ sites | $d_0<1/e$ | $\log L$ | $\mathcal R_a(L,\infty)\ll_a P_\infty\ll\sqrt{LT(L)}$ | $Ld$ |

The last two rows give bounds. The exact orders there require more information. The [moment chart](#moments) gives $\mathcal R_a(L,\infty)$, with the cap term omitted. See [the aligned clocks](#BUDGET.THM008) for the upper bounds. At $d_0=1$ all sites pass.

## A sharp finite calculation

### BUDGET.LEM001 · Adding local readings on the circle {#BUDGET.LEM001}

For nonempty finite unions of half-open arcs of positive length on the circle of circumference one, the length of their sum is at least the sum of their lengths capped at one.

**Proof.** First take two nonempty subsets $A,B$ of the field with $p$ elements, $p$ prime. If their sizes add to more than $p$, then $A$ meets every translate of $-B$. Otherwise set $r=\#A-1$, $s=\#B-1$. If $A+B$ had at most $r+s$ elements, enlarge it to a set $D$ of size $r+s$. The polynomial

$$
 \prod_{v\in D}(X+Y-v)
$$

would vanish on $A\times B$ while its coefficient at $X^rY^s$ would be $\binom{r+s}{r}\ne0$ in the field. This is impossible. Indeed the functional sending $f$ to $\sum_{u\in A} f(u)/\prod_{v\in A,\ v\ne u}(u-v)$ takes the leading coefficient in degree $r$ for polynomials of degree at most $r$, by Lagrange interpolation. Apply it in $X$ and its counterpart for $B$ in $Y$. Among monomials of total degree at most $r+s$, only $X^rY^s$ survives.

Sample both circle sets on the mesh $j/p$ as primes increase. The sums of sampled points belong to the sampled sum. Divide the finite lower bound $\min(p,\#A+\#B-1)$ by $p$ and pass to lengths. The boundaries of all three sets are finite. Iteration proves the result for any finite list. ∎

### BUDGET.THM001 · The largest gap for specified local counts {#BUDGET.THM001}

Write $b_i=M/q_i$. On a complete turn let $G$ count empty sites in the longest cyclic run. For every choice of local sets,

$$
 \boxed{G+1\le M\left(1-\sum_i\alpha_i\right)_++\sum_i b_i .}
$$

When $\sum_i\alpha_i\le1$, the **maximum** over all such choices equals
$$
 G_{\max}=M-1-\sum_i(u_i-1)b_i.
$$

**Proof.** An allowed residue $r$ at clock $i$ has additive coordinate $j/q_i$ with $j=r b_i^{-1}\bmod q_i$. The sum of one coordinate from each clock, taken modulo one, gives exactly a surviving position divided by $M$. This follows by reducing $\sum_i j_i b_i$ on each clock.

Thicken every local point forwards by $[0,1/q_i)$. The arcs on a clock have disjoint interiors and total length $\alpha_i$. Their sum thickens each survivor by $[0,\sum_i1/q_i)$ modulo one. Across the longest gap, successive surviving positions are $(G+1)/M$ apart, including the case of one survivor. Any part of this distance beyond the thickening stays uncovered. Apply [the circle bound](#BUDGET.LEM001).

To attain the maximum take $j=0,\ldots,u_i-1$ on each clock. The corresponding physical readings are $j b_i\bmod q_i$. Every surviving integer lies between zero and $\sum_i(u_i-1)b_i<M$, with both endpoints attained. The gap around the end of the turn has the stated length. ∎

**Example.** Use clocks $5,7,11$ and allow two readings at each. The CRT weights are $77,55,35$, so every surviving position is a subset sum of those weights. The last one is $167$ on a wheel of $385$. No rearrangement can empty more than $217$ consecutive sites. This void loses $217\cdot8/385$ against the full-turn mean. Multiplication by a unit preserves the number of local readings. Its effect on the ordered gap depends on which coordinates are consecutive.

![Eight surviving sums on a turn of 385. The step sizes 77, 55 and 35 leave the last 217 places empty.](../Figures/budget.svg)

<!-- budget-lab -->

## What the density floor forces on a fixed number of clocks

### BUDGET.THM002 · The sharp leading constant and the first change of exponent {#BUDGET.THM002}

With the notation of the chart, for fixed $k\ge2$ one has

$$
 P_k(L,d_0)\sim \frac{k(1-\alpha)}{(1-k\alpha)^{1/k}}L^{1/k}
       \quad\text{if }0<d_0<k^{-k}.
$$

In fact for $d_0$ varying in any compact subinterval of $(0,(k-1)^{-(k-1)})$,

$$
 P_k(L,d_0)\asymp \min\left\{(L/\delta_+)^{1/k},L^{1/(k-1)}\right\},
$$

with the first term infinite for $\delta_+=0$. The constants may depend on $k$ and that subinterval. With one clock a void of length $L$ requires a period larger than $L$ and a separate prohibition for every site. Thus $P_1=L$.

**Proof.** The moduli need a bound before the finite gap estimate becomes useful. With fewer than $k$ active clocks, [inclusion and exclusion](#TARIFF.THM002) gives $Ld_0\le(1+R)^{k-1}$. With exactly $k$, leave out clock $i$. At least $Ld_0-(1+R)^{k-1}$ sites then survive. Either $(1+R)^{k-1}\ge Ld_0/4$, giving the second scale as a lower bound, or clock $i$ must strike at least $3Ld_0/4$ sites. Euclidian division bounds its strikes by $Lx_i+t_i$, and $R<Ld_0/4$ in this case. Hence each $x_i\ge d_0/2$ and $q_i\le2R/d_0$.

In the latter case the end correction $\sum b_i$ is $O_{k,d_0}(R^{k-1})$. When $\sum_i\alpha_i<1$ the bulk term in the gap bound is

$$
 \prod_i t_i\ \frac{1-\sum_i\alpha_i}{\prod_i(1-\alpha_i)}
 \ \le\ (R/k)^k\frac{\delta_+}{(1-\alpha)^k}.
$$

To see this, hold the product of two fractions $x,y$ fixed. In the quotient the varying factor is $(A-x-y)/(1-x-y+xy)$ with $A=1-\sum_{\text{others}}\alpha_i\le1$. It strictly decreases with $x+y$. Replacing the pair by their geometric mean thus increases the quotient for unequal entries. A maximum on the compact set of fractions with fixed product, sum at most one and positive attainable numerator must have equal entries. At common value $z$ the function $(1-kz)/(1-z)^k$ decreases on $(0,1/k)$. Use $z\ge\alpha$ and the arithmetic-geometric mean inequality for the $t_i$. If $\sum_i\alpha_i\ge1$, the bulk term is zero. In either case

$$
 L\le (R/k)^k\,\frac{\delta_+}{(1-\alpha)^k}+O_{k,d_0}(R^{k-1}).
$$

The implied constant can absorb the first cases above. This proves the lower estimates, including the leading constant when $\delta$ is fixed and positive.

For $\delta>0$, take $k$ distinct primes just above $Q=((L+1)/\delta)^{1/k}$, each $(1+o(1))Q$ by the prime number theorem. Permit $u_i=\lceil\alpha q_i\rceil$ residues in consecutive additive coordinates. Then $d\ge d_0$ and $\sum_i(u_i-1)/q_i<k\alpha$. The gap around the end contains at least $L$ sites since $M\delta\ge L+1$. The budget is $(k(1-\alpha)+o(1))Q$. To attain the other scale, use $k-1$ clocks at the fixed upper endpoint of the density range, or the one-clock construction for $k=2$. This proves both formulas.

For fixed $\delta>0$ and arbitrary coprime moduli one even has $P_k=C_k L^{1/k}+O_{k,d_0}(1)$. Inverting the lower inequality costs only a bounded amount, by factoring the difference of two $k$th powers. For the upper bound take the first $k$ integers above $Q$ congruent to one modulo $k!$. Their differences have prime factors at most $k$, all excluded from the integers themselves. Every modulus now equals $Q+O_k(1)$. ∎

### BUDGET.COR001 · The shape of a nearly cheapest menu {#BUDGET.COR001}

Fix $0<d_0<k^{-k}$, $k\ge2$. Any sequence of voids using at most $k$ clocks with $R/P_k\to1$ eventually uses all $k$. On **each** clock
$$
 \alpha_i\to\alpha,\qquad t_i/R\to1/k,\qquad
 q_i/(L/\delta)^{1/k}\to1 .
$$

**Proof.** The end correction is $o(L)$. The quotient and the arithmetic-geometric mean bound in [BUDGET.THM002](#BUDGET.THM002) must both approach equality. All fractions lie in $[d_0,1-d_0/2]$ and the normalised costs lie in the closed unit simplex. Every limit point therefore maximises both continuous functions. Their unique maximisers give the first two limits. Division by $1-\alpha_i$ gives the third. ∎

This constrains the local counts. It does not classify the positions of all extremising menus. For example, a common translation can move the void freely while preserving every one of these limits.

## Two clocks above a quarter

### BUDGET.THM004 · A one-variable formula for the dense regime {#BUDGET.THM004}

For $1/4\le d_0<1$ fixed and $L$ sufficiently large, put
$$
 u(q)=\lfloor d_0 q\rfloor+1,\quad t(q)=q-u(q),\quad
 L=vq+r,\quad 0\le r<q .
$$
Then
$$
 \boxed{P_2(L,d_0)=\min_{2\le q\le L}
 \{L-(v-1)t(q)-\min(t(q),r)\}.}
$$
In the prime version minimise over odd primes instead. In particular
$$
 P_2-d_0L\asymp_{d_0}\min_{2\le q\le L}
 \left\{q+L\left(\frac{u(q)}q-d_0\right)\right\}.
$$

**Proof.** The upper bound uses one clock $q$ and one arbitrarily large prime. Forbid $t(q)$ readings on the first, chosen to hit as many of the $r$ extra sites as possible. On the other strike each survivor once. The margin $u(q)/q>d_0$ lets us keep the product density at least $d_0$. With $q\asymp\sqrt L$ this gives $d_0 L+O(\sqrt L)$. Conversely if the second modulus is at least $L$, its prohibitions hit at most once. When it strikes at least one site the first clock must have a passing fraction strictly larger than $d_0$. For fixed $q\le L$ the displayed cost decreases weakly as the first taboo count increases, proving the formula in this case. If both moduli are at least $L$, or only one clock is active, the cost is at least $L$.

It remains to exclude two moduli $q<n<L$ at a minimum. Let $c,f$ be their passing fractions, $s,t$ their forbidden counts and $d=cf$. Since $c+f\ge2\sqrt d\ge1$, the [gap bound](#BUDGET.THM001) gives $L<q+n$. On the first $n$ sites each survivor of clock one needs a different prohibition on clock two. A full turn of the first gives $t\ge cq$. Also on those $n$ sites the first clock strikes at most $n(1-c)+cs$ by counting the last partial turn. Thus
$$
 t\ge c(n-s),\qquad c+f\le1+cs/n\le5/4,\qquad d\le25/64 .
$$
It follows that
$$
 R-dL\ge ct+(1-c)^2 q-dq
 \ge (c^2+(1-c)^2-d)q\ge 7q/64 .
$$
Indeed $R\ge cn+(1-c)s$ and $cn-dn=ct$. If $q\ge n/64$ this already gives a fixed positive proportion of $L$. Otherwise $t\ge c(n-q)$ and $c\ge1/4$ give $ct-dq\ge (n-q)/16-q\gg L$. Either case contradicts the upper construction for large $L$.

Finally let $e=u(q)/q-d_0>0$ and $x=t(q)/q$. The excess in the exact formula is
$$
 Le+qx^2+q\,\psi_x(r/q),\qquad
 \psi_x(w)=
 \begin{cases}
 (1-x)(x-w),&w\le x,\\
 x(w-x),&w\ge x .
 \end{cases}
$$
This follows by splitting the minimum at $r=t(q)$. The excess lies between $Le+qx^2$ and $Le+q$. If $x<(1-d_0)/2$, then $Le\ge(1-d_0)L/2$ already controls $q$. This proves the comparison. ∎

### BUDGET.COR003 · A rational floor and a quadratic floor {#BUDGET.COR003}

Allow arbitrary pairwise coprime moduli. For $d_0=A/B\in[1/4,1)$ in lowest terms,
$$
 P_2(L,d_0)=d_0 L+2(1-d_0)\sqrt{L/B}+O_{d_0}(L^{1/4}).
$$
For $d_0=(\sqrt5-1)/2$ the excess over $d_0 L$ instead has order $L^{1/3}$.

**Proof.** Put $x_0=1-d_0$. In the rational case $1/(Bq)\le e\le1/q$, so the excess is at least
$$
 L/(Bq)+qx_0^2-2x_0\ge2x_0\sqrt{L/B}-2x_0 .
$$
To approach equality take $Q=\sqrt{L/B}/x_0$ and choose $q\ge Q$ with $Aq\equiv-1\bmod B$. This makes $e=1/(Bq)$. One still has to place the last incomplete turn. Use
$$
 f(q)=L/q+(B-A)^2 q/B.
$$
On this residue class the second term is constant modulo one. Since $L/Q^2=(B-A)^2/B$, one has $f(q)-f(Q)=(L/Q^2)(q-Q)^2/q$. On $[Q,Q+C\sqrt Q]$ the sampled values increase, span more than one for sufficiently large fixed $C$, and have successive steps $O_B(Q^{-1/2})$. Hence we can take $\{L/q\}=x_0+O_B(Q^{-1/2})$. The target lies strictly inside the unit interval. The penalty $q\psi_x$ is then $O_B(\sqrt Q)$ and $L/(Bq)+qx_0^2=2x_0\sqrt{L/B}+O_B(1)$ by the same quadratic identity. This proves the formula. For prime moduli the comparison still gives excess of order $\sqrt L$ at a rational floor, using a prime near $\sqrt L$.

At the quadratic floor, for $u=u(q)$ the integer $u^2+uq-q^2$ is positive. Factoring it gives $e\ge1/(3q^2)$. Conversely the pairs $(u,q)=(1,1),(2,3),(5,8),\ldots$ given by $(u,q)\mapsto(u+q,u+2q)$ keep this integer equal to one, by expansion. Hence $0<e\le1/q^2$ there for $q\ge2$. The denominators grow by a factor at most three. Choose one near $L^{1/3}$ and use the comparison. The lower bound follows by splitting at that same scale. ∎

### BUDGET.PROP002 · Oscillation of the quadratic price {#BUDGET.PROP002}

For the quadratic floor of [BUDGET.COR003](#BUDGET.COR003) put $\phi=(1+\sqrt5)/2$, $a_*=1/\sqrt5$, $x_0=1-d_0$ and
$$
 Q=(2a_* L/x_0^2)^{1/3},\qquad
 Z_L=\frac{P_2(L,d_0)-d_0L}{(3/2)x_0^2 Q}.
$$
With arbitrary coprime moduli,
$$
 \liminf Z_L=1,\qquad \limsup Z_L\ge(\phi+2)/3>1 .
$$

**Proof.** By the comparison in [BUDGET.THM004](#BUDGET.THM004), every minimising first clock has $q\asymp Q$ and $e=O(q^{-2})$. Put $N=u^2+uq-q^2$ and $v=q/Q$. Then $N$ is bounded, $e=(a_*+o(1))N/q^2$ and the nonnegative remainder penalty gives
$$
 Z_L\ge (2v+N/v^2)/3+o(1)\ge N^{1/3}+o(1).
$$
For each denominator of norm $N=1$ choose $L$ nearest $x_0^2q^3/(2a_*)$ in the class $t(q)\bmod q$. Then $v\to1$ and the remainder penalty vanishes in this construction. This proves the lower limit.

All positive solutions of norm one occur in the displayed recurrence of [BUDGET.COR003](#BUDGET.COR003). For $q>1$ one has $q/2<u<q$, so the inverse $(u,q)\mapsto(2u-q,q-u)$ stays positive and decreases $q$. The ratios of successive denominators $q_j$ tend to $d_0+2=\phi^2$. Take lengths for which $Q\sim\phi q_j$, by rounding the corresponding real length. Now norm one would force $v\le 1/\phi+o(1)$ or $v\ge\phi-o(1)$. The smaller boundary value of $(2v+1/v^2)/3$ is $(\phi+2)/3$. Norms at least two give the larger lower bound $2^{1/3}$. ∎

| Problem | Window | Passing fraction | Log term | Two-clock budget | Count loss |
|---|---|---|---|---|---|
| [Dense floor](#chart-budget-dense) | $L$ sites | $d\ge d_0\ge1/4$ | none | $d_0L+O(\sqrt L)$ | $Ld$ |
| [Rational floor](#chart-budget-rational) | $L$ sites | $d_0=A/B\ge1/4$ | none | excess $\sim2(1-d_0)\sqrt{L/B}$ | $Ld$ |
| [Quadratic floor](#chart-budget-golden) | $L$ sites | $d_0=(\sqrt5-1)/2$ | none | excess $\asymp L^{1/3}$ | $Ld$ |

The last two rows allow composite moduli. In both, the excess is measured above $d_0L$. The extra expense comes from the granularity of the first clock and the position of the final partial turn.

## When the number of clocks is free

A different geometry takes over. Instead of making all the *passing* coordinates add into a short arc, make the *forbidden* readings of different clocks cover adjacent arcs. They must keep covering them while the clocks drift apart.

### BUDGET.LEM002 · Covering a finite set with slowly separating angles {#BUDGET.LEM002}

Choose $m$ distinct pairwise coprime moduli $2Q\ge q_1>\cdots>q_m\ge Q$. Put $W=q_1-q_m$. For a finite set $F$ of $A$ sites in $[0,N)$ and $0<w<m$, put
$$
 E=\frac{N W}{Q^2},\qquad h=w/m .
$$
There are local forbidden sets with $x_i\le h+1/Q$, total cost at most $2Qw+m$, striking at least
$$
 A\min\{1,(w-E)_+\}
$$
sites of $F$. For use at positive density require $h+1/Q<1$.

**Proof.** For a common angle $\theta$, forbid $r$ on clock $i$ if $r/q_i$ belongs to the circular projection of
$$
 [\theta+(i-1)h,\theta+i h).
$$
A half-open arc of length $h<1$ contains at most $q_i h+1$ ticks. For a fixed $n$, Euclidian division gives the angle $\{n/q_i\}$. In the real lift the extra turns $e_i=n/q_i-n/q_1$ increase from zero to at most $E$. Set $z=\{n/q_1-\theta\}$. If $z<w-E$, take the **first** $i$ for which $z+e_i<i h$. Such an index exists by the last endpoint. For $i>1$ the preceding test gives $z+e_i\ge z+e_{i-1}\ge(i-1)h$, and for $i=1$ the lower bound is automatic. This clock strikes $n$, even across the cut of the circle. Averaging over uniform $\theta$ proves the assertion. ∎

The order of the clocks matters. At each join the two adjustments create an overlap. The total uncovered length is charged once to the last drift, independently of the number of joins.

### BUDGET.THM003 · The fraction of sites that must be paid for individually {#BUDGET.THM003}

For $0\le\tau\le1$ let $P(L,d_0,\tau)$ be the minimum cost of leaving at most $\tau L$ survivors, under the same density floor and with any finite number of clocks. Write $b=1-\tau$. Then for fixed $d_0,\tau$,
$$
 \boxed{0\le P(L,d_0,\tau)-(b-a)_+ L\ll_{d_0,\tau} E_L .}
$$
For the alternative target $S\le\eta Ld$, $0\le\eta\le1$ fixed, the same statement holds with $b=1-\eta d_0$. In particular
$$
 \lim_{L\to\infty}\frac{P_\infty(L,d_0)}{L}=(1+\log d_0)_+.
$$

**Lower bound.** Put $D=\sum_i x_i$. Write $L=v_i q_i+r_i$ with $0\le r_i<q_i$. At most $v_i t_i+\min(t_i,r_i)$ sites are struck on clock $i$. Relative to $Lx_i$ its excess is at most $t_i(1-x_i)$, as one sees by splitting at $r_i=t_i$. Therefore
$$
 R\ge L(b-D)+\sum_i t_i x_i
 \ge L(b-a)+\sum_i (L/2+q_i)x_i^2 .
$$
Here $D+\tfrac12\sum_i x_i^2\le-\log d\le a$. For the relative target use $1-\eta d$ in place of $b$ and $-\log d$ in place of $a$. The function $1-\eta d+\log d$ is increasing on $(0,1]$. Its minimum is at $d_0$.

**Construction.** For $b=0$ no clocks are needed. Otherwise take
$$
 m=\left\lfloor(L/\log L)^{1/4}\right\rfloor,\quad
 Q=\lceil E_L\rceil,\quad \lambda=\min(a,b),\quad w=\lambda-10/m .
$$
For sufficiently large $L$, $w>0$ and $Q\ge m^2$. Among the primes of $[Q,2Q]$ choose $m$ with span $W=O(m\log Q)$. Indeed the prime number theorem gives at least $Q/(2\log Q)$ primes for large $Q$. Partition the interval into pieces of length at most $4m\log Q$ and use the average count.

Apply [the angle construction](#BUDGET.LEM002) to $[0,L)$. On a further prime greater than $L^3$, strike just enough remaining sites to leave at most $\lfloor\tau L\rfloor$. They have distinct residues there. This uses at most
$$
 (b-\lambda)L+10L/m+LE+1,\qquad
 E=O(Lm\log Q/Q^2).
$$
The first $m$ clocks together cost $O(Q)$. Both $L/m$ and $LE$ are $O(E_L)$. To check the density, $x_i\le 1/m+1/Q\le2/m$ on the first clocks. For $x\le1/2$ in $[0,1)$, $-\log(1-x)\le x+x^2$. Consequently
$$
 -\log d\le w+m/Q+4/m+2/L^2\le\lambda\le a
$$
for large $L$. This proves the claimed upper bound. For the relative target take $\tau=\eta d_0$ so that $\tau L\le\eta Ld$. ∎

For example, if at least half the wheel must remain alive, clearing one long interval costs $(1-\log 2+o(1))L$. The target of leaving at most a quarter of the Haar count costs $(7/8-\log 2+o(1))L$. Both experiments allow the same moduli. The difference is the permitted count.

### BUDGET.LEM003 · The last turn spends positions near the first site {#BUDGET.LEM003}

Number the sites $0,\ldots,L-1$. Write $L=v_iq_i+r_i$ with $0\le r_i<q_i$. Let $B_i$ count forbidden residues in $[0,r_i)$. A site struck $j>0$ times wastes $j-1$ strikes. Let $J$ be the sum of these wastes and set
$$
 e_i=t_i-B_i+r_i x_i,\qquad
 C=R-(b-a)L,\qquad D=\sum_i x_i.
$$
For either ceiling above and any successful menu,
$$
 C\ge\frac L2\sum_i x_i^2+J+\sum_i e_i . \tag{B1}
$$
In particular for $U>0$ and $0\le c\le1$,
$$
 \boxed{C\ge\frac L2\sum_i x_i^2+
 c\sum_i x_i\min(q_i,U)-\frac{c^2U}{2}-c.} \tag{B2}
$$

**Proof.** Clock $i$ strikes $Lx_i+t_i-e_i$ sites. Subtract $J$ from the sum to count their union. The density argument in [the linear estimate](#BUDGET.THM003) gives (B1), including use of the actual $d$ for the relative ceiling.

To prove (B2) put $\lambda_i=c\min(1,U/q_i)$. Charge $\lambda_i$ per forbidden residue against $e_i$. A residue at least $r_i$ already pays one. For each of the $B_i$ other residues, its first visit is at a site $n<r_i$. Its unpaid part is at most
$$
 (\lambda_i-r_i/q_i)_+\le(c-n/U)_+.
$$
For $q_i\le U$ use $n/q_i\ge n/U$. For $q_i>U$ factor out $U/q_i$ after replacing $r_i$ by $n$. Multiple claims on a site cost at most one each, so $J$ pays for all but one. Summing the decreasing function $(c-n/U)_+$ over nonnegative integers costs at most its integral $c^2U/2$ plus the initial value $c$. This proves (B2). ∎

Here the Euclidian layer supplies more than a one-class rounding error. To gain many extra hits from the last turn, the forbidden residues must also compete for the **same first sites**. For example, on a length of 16 the clocks 5 and 7 leave remainders 1 and 2. A bonus hit at residue zero on both clocks repeats the first site.

### BUDGET.COR002 · A lower bound at equality and cheaper gaps below it {#BUDGET.COR002}

For the absolute target use $b=1-\tau$ and for the relative target $b=1-\eta d_0$. With $a=b>0$ the minimum in either experiment satisfies
$$
 R\ge(a^{3/2}/3-o(1))\sqrt{L\log L}.
$$
With $b>a$ the excess satisfies
$$
 R-(b-a)L\ge\left(\frac{\sqrt{3/2}}4 a^2-o(1)\right)\sqrt{L\log L}.
$$
With $a>b>0$ the cost is $O(\sqrt{L\log L})$ on prime clocks and $O(\sqrt L)$ if composite clocks are allowed.

**Proof.** For $b\ge a$ write $C=R-(b-a)L$ on a minimising menu. By [BUDGET.THM003](#BUDGET.THM003), $C=o(L)$ and $C\ge (L/2)\sum_i x_i^2$. For the absolute target, $D\ge b-R/L\ge a-o(1)$. In the relative problem the strict increase of $1-\eta d+\log d$ first gives $d\to d_0$, then $D\ge1-\eta d-R/L\ge a-o(1)$. In particular $R\to\infty$ since the number of active clocks is at most $R$ while $\sum_i x_i^2=o(1)$.

Take $U=3R/a$. Distinct moduli have distinct least prime divisors by coprimality. With $\ell$ prime, Cauchy’s inequality gives
$$
 D-R/U\le\sum_i x_i(1-q_i/U)_+
 \le \left(\sum_i x_i^2\right)^{1/2}
      \left(\sum_{\ell\le U}(1-\ell/U)^2\right)^{1/2}.
$$
The second sum is asymptotic to $U/(3\log U)$ by the prime number theorem and integration of $(1-t)^2$ from zero to one. Hence $CR\ge(2a^3/9-o(1)) L\log R$. At equality $C=R$ this first gives $R\gg_a\sqrt L$ and then the stated constant.

For $b>a$ use [the first-site bound](#BUDGET.LEM003) and put $S_L=\sqrt{L\log L}$. By completing the square in each $x_i$,
$$
 C\ge cUD-\frac{c^2U}2-c
  -\frac{c^2}{2L}\sum_{\ell\le U,\ \ell\ \text{prime}} (U-\ell)^2 .
$$
Indeed $Lx_i^2/2-c(U-q_i)_+x_i\ge-c^2(U-q_i)_+^2/(2L)$, and the least prime divisors are distinct. With $U=\theta S_L$ for a fixed $\theta>0$ the last sum before its multiplier is asymptotic to $U^3/(3\log U)$. Thus
$$
 C/S_L\ge c\theta a-c^2\theta/2-c^2\theta^3/3-o(1).
$$
Take $\theta=\sqrt{3/2}$ and $c=a/2$, permissible since $a<b\le1$.

For $a>b$ take $b<w<a$, then a large **fixed** $m$ with $w/m<1$ and $-m\log(1-w/m)<a$. This is possible by the limit as $m$ increases. Use [the same covering](#BUDGET.LEM002) with $Q=C\sqrt{L\log L}$, $W=O_m(\log Q)$. For a sufficiently large constant $C$, $E<w-b$ and the density constraint holds for all large $L$. The case $b=1$ uses $w>1$ and covers every site. For arbitrary coprime clocks let $Q$ be the next multiple of $m!$ above $C\sqrt L$ and take $Q+1+i\,m!$ for $0\le i<m$, in decreasing order. Any shared prime divides a nonzero difference and hence $m!$, but each modulus is one modulo that prime. Now $W=O_m(1)$ and the same proof applies. ∎

**Discrepancy blowout chart for partial loss.** The positive part is used only when stating a guaranteed shortfall. In the first row the allowed count can exceed the reference.

| Problem | Window | Passing fraction | Log term | Minimum classes to first order | Required shortfall |
|---|---|---|---|---|---|
| [Absolute ceiling](#chart-budget-absolute) | $S\le\tau L$ | $d\ge d_0$ | $a$ | $(1-\tau-a)_+ L+o(L)$ | $(L(d-\tau))_+$ |
| [Fraction of Haar](#chart-budget-relative) | $S\le\eta Ld$ | $d\ge d_0$ | $a$ | $(1-\eta d_0-a)_+ L+o(L)$ | $(1-\eta)Ld$ |

### BUDGET.THM005 · Smoothing a complete void at the threshold {#BUDGET.THM005}

At $d_0=1/e$, the absence of even one survivor in the **entire** interval gives the stronger bound
$$
 \boxed{P_\infty(L,1/e)\ge(2/3-o(1))\sqrt{L\log L}.}
$$

**Proof.** Put $S_L=\sqrt{L\log L}$. It suffices to treat menus with $R\le S_L$. Take $h=\lfloor L^{4/5}\rfloor$, $V=L^{2/3}$ and $A=L-h+1$. Every interval of length $A$ starting at $y=0,\ldots,h-1$ is empty. On each, clock $i$ strikes at most $Ax_i+t_i$ sites. Averaging over $y$ improves this to
$$
 Ax_i+t_i\min(1,q_i/h).
$$
Indeed every block of $q_i$ successive starts has mean exactly $Ax_i$ and fewer than $q_i$ starts are left over. No independence between clocks is needed.

Sum the averaged bound to cover $A$ sites. Since $-\log d\le1$, we obtain
$$
 R\ge \frac A2\sum_i x_i^2+(1-V/h)\sum_{q_i\le V}q_i x_i .
$$
For these small clocks replace $q_i$ by $\min(q_i,S_L)$. Removing the factor $1-V/h$ loses at most $(V/h)R=o(S_L)$. Adding the omitted large clocks at the capped weight costs at most $S_L R/V=o(S_L)$. The ordinary strike count gives $D=\sum_i x_i\ge1-R/L$. Completing the square now gives
$$
 R\ge S_L D-\frac1{2A}
       \sum_{\ell\le S_L,\ \ell\ \text{prime}}(S_L-\ell)^2-o(S_L)
   =(2/3-o(1))S_L ,
$$
by the same prime sum as in [the partial-loss estimate](#BUDGET.COR002). ∎

The use of every shorter window matters. An overall ceiling on a positive proportion of survivors need not persist with the same proportion on all these windows. The [smoothed price](#chart-budget-smooth) is a lower bound. At the threshold the [aligned construction](#BUDGET.THM008) still leaves a gap between the two powers of $L$.

### BUDGET.LEM005 · A primorial alignment of prime clocks {#BUDGET.LEM005}

Put $T(x)=\log x/\log\log x$ for large $x$, and write $\gamma$ for Euler's constant. Fix $0<\epsilon<1$. Given $Q$ sufficiently large and $1\le m\le\sqrt Q$, one can choose distinct primes $q_i\in[Q,(1+\epsilon)Q]$ and units $k_i\bmod q_i$ whose slopes $\beta_i=k_i/q_i$ satisfy
$$
 \max_i\beta_i-\min_i\beta_i
 \le (1+\epsilon)e^{-\gamma}\frac{mT(Q)}{Q^2}.
$$
The reading at an integer $n$ is $\{\beta_i n\}$. This merely permutes the local ticks, preserving the cost of each menu.

**Proof.** Form the auxiliary primorial $P=\prod_{p\le(\log Q)/5}p$. The prime number theorem and Mertens' product theorem give
$$
 P=Q^{1/5+o(1)},\qquad \frac{\varphi(P)}P\sim \frac{e^{-\gamma}}{\log\log Q}.
$$
Divide $[Q,(1+\epsilon)Q]$ into pieces of length at most
$W=(1+\epsilon/2)m\varphi(P)\log Q$, using $\lceil\epsilon Q/W\rceil$ pieces. Also sort the primes by their residue modulo $P$. There are at most $\varphi(P)\lceil\epsilon Q/W\rceil$ boxes, since every prime in the interval is coprime to $P$. As $W=o(Q)$ uniformly, the prime number theorem for this whole interval puts an average of $(1+\epsilon/2+o(1))m$ primes in a box. Choose $m$ in one box. We need no estimate on primes in an individual progression.

Let $c\in[1,P)$ invert their common residue modulo $P$. Set
$$
 k_i=\frac{cq_i-1}{P},\qquad \beta_i=\frac cP-\frac1{Pq_i}.
$$
The integers $k_i$ lie strictly between zero and $q_i$. The span is at most $W/(PQ^2)$, proving the estimate. The primorial itself consumes no classes. ∎

For example take $P=6$ and primes $101,107,113$. Their common inverse is $5$. The multipliers $84,89,94$ give an angular span of $2/(101\cdot113)$ instead of the reciprocal span $12/(101\cdot113)$.

### BUDGET.THM008 · Separating the arcs before buying the remaining sites {#BUDGET.THM008}

For either ceiling in [BUDGET.THM003](#BUDGET.THM003), denote the minimum by $R_{\min}$ and keep $a,b$ fixed. The following upper bounds use only odd prime clocks. Put $T=T(L)$ and
$$
 z=\sqrt{e^{-\gamma}/2},\qquad
 C(a)=\frac{3a}{2}\left(\frac{2a e^{-\gamma}}{3(1-a)}\right)^{1/3}.
$$
Then
$$
 \begin{aligned}
 0<a<1,\quad a\le b\le1
 &\quad\Longrightarrow\quad
 R_{\min}-(b-a)L\le(C(a)+o(1))L^{2/3}T^{1/3},\\
 a=b=1
 &\quad\Longrightarrow\quad
 R_{\min}\le\left(2\sqrt{2z/3}+o(1)\right)L^{3/4}T^{1/4},\\
 0<b<a
 &\quad\Longrightarrow\quad
 R_{\min}\ll_{a,b}\sqrt{LT}.
 \end{aligned}
$$
In the middle line the coefficient is less than $1.189$. These estimates do not determine the optimal powers.

**How the arcs move.** Use the slopes of [BUDGET.LEM005](#BUDGET.LEM005) in increasing order and put $E=L(\beta_m-\beta_1)$. Choose $0<w\le1$, $h=w/m$, and a time $0\le u\le1$. Forbid the readings
$$
 \{\beta_i(n-uL)-\theta\}\in[(i-1)h,ih)
$$
with one common rotation $\theta$. Since $n\mapsto k_i n$ permutes the residues, this costs at most $q_i h+1$ classes on clock $i$ even for a nonintegral $uL$. For fixed $n$, put $v=n/L$ and vary $\theta$ uniformly. In the coordinate $\{\beta_1(n-uL)-\theta\}$ the $i$th arc shifts by $-(\beta_i-\beta_1)(n-uL)$.

When $v\le u$ the real arcs separate. They are disjoint and lie in $[0,w+E(u-v)]$. Projecting to the circle loses at most $(w+E(u-v)-1)_+$ of their total length, since their portion in $[0,1)$ stays disjoint. When $v\ge u$ the first successful upper endpoint argument of [BUDGET.LEM002](#BUDGET.LEM002) covers length at least $(w-E(v-u))_+$. Thus, with $\delta=1-w$, the probability of missing site $n$ is at most
$$
 \delta+E(v-u)_+ + (E(u-v)-\delta)_+ .
$$
Some rotation leaves at most the sum of these bounds unstruck. In particular with $u=1$ and $E\le1-w$, each site is struck with probability exactly $w$, without any overlap. One can find a suitable rotation by sorting the finitely many endpoints of the tests for $\theta$ and checking a point between each successive pair.

**Budget.** For the first two lines take
$$
 w=m\left(1-\exp\left(-\frac{a-2/L^2}{m}\right)-\frac1Q\right).
$$
In both choices below $m\to\infty$ and $m^2/Q=o(1)$, so $0<w\le a$ eventually and
$$
 a-w=\frac{a^2}{2m}+o(1/m).
$$
The first $m$ clocks together cost at most $(1+\epsilon)Qw+m$. Each passing fraction is at least $\exp(-(a-2/L^2)/m)$. Use one extra prime greater than $L^3$ to strike as many remaining sites as necessary to reach $\lceil bL\rceil$ distinct strikes. The extra negative log cost is at most $2/L^2$ since it buys at most $L$ classes. Hence $d\ge d_0$. For the relative ceiling the remaining count is at most $\eta d_0 L\le\eta dL$.

**Positive space between the arcs.** Suppose $a<1$ and $b\ge a$. For fixed $A,B>0$ take
$$
 m=\lfloor A(L/T)^{1/3}\rfloor,\qquad
 Q=B L^{2/3}T^{1/3}.
$$
The span estimate gives
$$
 E\le(1+\epsilon)\left(\frac23e^{-\gamma}+o(1)\right)\frac A{B^2}
$$
since $T(Q)/T\to2/3$. Put $B=(2ae^{-\gamma}/(3(1-a)))^{1/3}$ and take $A$ slightly below $a/B$. For sufficiently small fixed $\epsilon$ we have $E<1-a$. Use $u=1$. The last prime needs at most $(b-w)L+1$ classes. The upper limit of the excess divided by $L^{2/3}T^{1/3}$ is therefore at most
$(1+\epsilon)aB+a^2/(2A)$. Let $\epsilon$ decrease to zero and $A$ increase to $a/B$, giving $C(a)$.

**The complete critical void.** Now take $a=b=1$ and
$$
 m=\lfloor A(L/T)^{1/4}\rfloor,\qquad Q=B L^{3/4}T^{1/4}.
$$
Here $\delta\sim1/(2m)$ and
$$
 \frac E\delta\le (1+\epsilon)\left(\frac32e^{-\gamma}+o(1)\right)\frac{A^2}{B^2}.
$$
Take $B>zA$ and then $\epsilon$ small enough to have $E\le3\delta$ eventually. Place the common alignment at $u=2/3$. The mean probability of missing a site is at most
$$
 \delta\left(1+3\int_0^1\left((v-2/3)_++(1/3-v)_+\right)\,dv+O(1/L)\right)
 =\delta(4/3+O(1/L)).
$$
The error follows by comparing each linear piece with its mesh sum. The cost in units of $L^{3/4}T^{1/4}$ has upper limit at most $(1+\epsilon)B+2/(3A)$. Let $\epsilon$ decrease to zero and $B$ decrease to $zA$. Choosing $A=\sqrt{2/(3z)}$ gives the middle line. For the decimal comparison, $\gamma\ge\sum_{j=1}^{1000}1/j-\log(1001)>7.485-\log(1001)$ by integral comparison. Thus the fourth power of the coefficient is $32e^{-\gamma}/9<32\cdot1001/(9\sum_{j=0}^{32}7.485^j/j!)<1.189^4$.

**Below the cost threshold.** For $b<a$ choose $b<w<a$ and then a fixed $m>w$ with $-m\log(1-w/m)<a$. Here $w$ may exceed one. Use the original first successful upper endpoint argument at $u=0$ with the relabelled clocks, which works for every $w<m$. At $Q=C\sqrt{LT}$ the span bound gives $E<w-b$ for $C$ sufficiently large. Thus the average number struck is at least $bL$, with the density floor respected for all large $L$. This proves the final bound. ∎

**A finite critical void.** Use the three primes and multipliers in the preceding example. At $L=3072$ take $w=4/5$, $u=2/3$ and $\theta=81337/181365$. Counting the tests on residues modulo $101,107,113$ gives $27,29,31$ prohibitions respectively. Testing $n=0,\ldots,3071$ on their union gives $2322$ distinct strikes. Finish on one prime greater than $3072^3$. The cost is $87+750=837$, and the passing fraction exceeds
$$
 \frac{473304}{1221191}\left(1-\frac{750}{3072^3}\right)>0.387>1/e.
$$
This is a feasible menu. The minimum at this length could be smaller.

### BUDGET.THM009 · Charging both ends of a partial turn {#BUDGET.THM009}

If $0<a\le b\le1$ in either ceiling problem, then every successful menu costs
$$
 R-(b-a)L\ge (c(a)-o(1))\sqrt{L\log L},\qquad
 c(a)=\begin{cases}
 a^2/2,&0<a\le1/2,\\
 \dfrac23(a-1/4)^{3/2}+\dfrac1{24},&1/2\le a\le1 .
 \end{cases}
$$
This strengthens the excess estimate for $b>a$. When $b=a$ take the larger of this and the earlier bounds. The argument uses only the overall ceiling, even when some sites may survive.

**Proof.** Write $S=\sqrt{L\log L}$. Take an increasing concave function $g$ on $[0,\infty)$ with $g(0)=0$, $0\le g'\le1$, tending to a finite limit $\kappa$ with exponentially decreasing remainder. We will use continuously differentiable examples. Put
$$
 f(z)=\sup_{t>0}\frac{(g(t)-z)_+}{t},\qquad
 \lambda_i=\frac{g(q_i/S)}{q_i/S}.
$$
Both $f$ and $\lambda_i$ lie in $[0,1]$. The decreasing function $f$ vanishes for $z\ge\kappa$. Its integral satisfies
$$
 \int_0^\infty f(z)\,dz=\frac12\int_0^\infty g'(t)^2\,dt.
$$
Indeed, for $y>0$ the length of $\{z\ge0:f(z)>y\}$ equals $\sup_{t\ge0}(g(t)-yt)$. As $g'$ is nonincreasing, this supremum is $\int_0^\infty(g'(t)-y)_+\,dt$. Integrate in $y$ and interchange the two nonnegative integrals.

Use $r_i,B_i,e_i,J$ as in [BUDGET.LEM003](#BUDGET.LEM003). A forbidden residue at least $r_i$ pays one unit towards $e_i$, so it can afford $\lambda_i$. A forbidden residue $n<r_i$ has a first occurrence at $n$ and a last at $L-r_i+n$. The two distances to the corresponding ends of the window add to $r_i-1$. Charge the first occurrence $f(2n/S)/2$ and the last $f(2(r_i-1-n)/S)/2$. Together these charges are at least
$$
 \lambda_i-\frac{r_i-1}{q_i}\ge\lambda_i-\frac{r_i}{q_i}.
$$
The term $r_i x_i$ in $e_i$ provides $r_i/q_i$ per forbidden residue. The first and last occurrences may coincide, but the total charge on any one strike is at most one.

At every occupied site discard all but one strike, paying for the discarded charges with $J$. The remaining charge at site $j$ is at most
$$
 \frac12 f(2j/S)+\frac12 f(2(L-1-j)/S).
$$
Summing and bounding the decreasing mesh sum by the initial value and the integral gives
$$
 J+\sum_i e_i \ \ge\ S\sum_i x_i g(q_i/S)-1-\frac S4\int_0^\infty g'(t)^2\,dt .
$$
Apply (B1) and complete the square in each $x_i$ about $S(\kappa-g(q_i/S))/L$. The moduli have distinct least prime divisors. Monotonicity therefore gives
$$
 \frac{R-(b-a)L}{S}\ge
 \kappa D-\frac S{2L}\sum_{p\ \mathrm{prime}}(\kappa-g(p/S))^2
 -\frac14\int_0^\infty g'(t)^2\,dt-\frac1S .
$$
For a minimizing menu $D\ge a-o(1)$ as in [BUDGET.COR002](#BUDGET.COR002). By the prime number theorem the prime sum with its prefactor tends to
$\int_0^\infty(\kappa-g(t))^2\,dt$, since $S^2/(2L\log S)\to1$. To justify the tail, the primes in $[jS,(j+1)S]$ for $j\ge1$ number $O((j+1)S/\log S)$ and the squared remainder decreases exponentially in $j$. On each compact interval the prime number theorem gives the integral first for step functions and then by uniform approximation.

For $a\le1/2$ put $\kappa=a$ and $g(t)=\kappa(1-e^{-2t})$. The two integral costs sum to $\kappa^2/2$. For $a\ge1/2$ put $\kappa=\sqrt{a-1/4}$, $v=\kappa-1/2$, and set
$$
 g(t)=
 \begin{cases}
 t,&0\le t\le v,\\
 \kappa-\tfrac12e^{-2(t-v)},&t>v .
 \end{cases}
$$
The values and slopes agree at $v$. The integral of $(\kappa-g)^2+g'^2/4$ is
$$
 \int_0^v\left((\kappa-t)^2+\tfrac14\right)\,dt+\tfrac18
 =\kappa^3/3+\kappa/4-1/24 .
$$
Subtracting these costs from $\kappa a$ gives the two constants. ∎

**Discrepancy blowout chart for the refined prices.** Write $T(L)=\log L/\log\log L$ and $S=\sqrt{L\log L}$. The excess is always measured above $(b-a)L$ for $b\ge a$.

| Problem | Window | Passing fraction | Log term | Class budget | Required shortfall |
|---|---|---|---|---|---|
| [Aligned slopes](#chart-budget-align) | $L$ sites | Relabelled prime ticks | $T(Q)$ | No extra prohibitions | Relative drift $O(LmT(Q)/Q^2)$ |
| [Both ends](#chart-budget-ends) | Either ceiling, $0<a\le b\le1$ | $d\ge e^{-a}$ | $\log L$ | Excess at least $(c(a)-o(1))S$ | Positive part of reference less ceiling |
| [Separated arcs](#chart-budget-separate) | $0<a<1$, $a\le b$ | $d\ge e^{-a}$ | $T(L)$ | Excess at most $(C(a)+o(1))L^{2/3}T(L)^{1/3}$ | Positive part of reference less ceiling |
| [Critical alignment](#chart-budget-centered) | Complete void | $d\ge1/e$ | $T(L)$ | At most $1.189 L^{3/4}T(L)^{1/4}$ eventually | $Ld$ |
| [Finite menu](#chart-budget-3072) | $3072$ sites | $d>0.387$ | None | $837$ suffice | $3072d$ |

## Paying once for several windows

Suppose the same menu must clear $s\ge2$ intervals
$$
 I_j=jH+[0,L),\qquad 0\le j<s,
$$
where $H\ge L$ is an integer spacing. Write $P^{[s]}(L,H,d_0)$ for the minimum number of forbidden residues. Here $H$ measures distance in sites. All clocks are free, but a clock has **one** forbidden set throughout. Hold $s$ fixed and take $1/e<d_0<1$. Set $\gamma_0=1-a>0$.

For example, take $L=8$, $H=31$, $s=2$. Forbid $1,2$ modulo 5 and $0,2,3,4,5,7$ modulo 31. At local positions 1 and 6 both intervals are struck on clock 5. All six remaining positions are struck on clock 31. This costs eight classes, leaves density $15/31$ on the whole wheel, and loses $240/31$ expected survivors across the two intervals.

![Two intervals of eight sites separated by 31. The strikes through five move by one column. The six strikes through 31 agree at both starts.](../Figures/repeated.svg)

### BUDGET.PROP003 · The cost of reaching a second interval {#BUDGET.PROP003}

For any common clearing of $I_0,I_1$ put $C=R-\gamma_0 L$. Then for $0\le c\le L/(H+L)$,
$$
 C\ge\frac{c(\gamma_0 L-1-cL/2)}{1-c}. \tag{B3}
$$
In particular at bounded $H/L$ the excess is at least a positive multiple of $L$, by taking a sufficiently small fixed $c>0$. Taking $c=L/(H+L)$ gives
$$
 C\ge\gamma_0 L^2/H-\frac{L^3}{2H(H+L)}-\frac LH. \tag{B4}
$$

**Proof.** Call a clock short if $q_i\le N=H+L$ and write $T$ for their total cost. In either interval rebase the forbidden residues at its own start. Apply [the first-site charge](#BUDGET.LEM003) to the short clocks alone. For $q_i\le L$ take $U=L$ in its proof. For $L<q_i\le N$ the first turn is incomplete, so $e_i\ge Lt_i/q_i\ge ct_i$. Thus on this subfamily $J+\sum e_i\ge cT-c^2L/2-c$. This step counts repeated hits without imposing a ceiling on the number of unstruck sites.

It follows that in each interval the short clocks together strike at most
$$
 L\sum_{q_i\le N} x_i+(1-c)T+c^2L/2+c
$$
different sites. The long clocks strike at most $R-T$ sites across the two intervals **combined**. Add the estimates and use $\sum x_i\le a$ and $0\le c\le1/2$ to obtain
$$
 2\gamma_0 L\le R+(1-2c)T+c^2L+2c
 \le 2(1-c)R+c^2L+2c.
$$
This rearranges to (B3). ∎

### BUDGET.THM006 · The same leading price at all distant returns {#BUDGET.THM006}

For $H/L\to\infty$ put $F_L=L^{5/6}(\log L)^{1/6}$. Then
$$
 \boxed{\quad P^{[s]}(L,H,d_0)
 =\gamma_0 L+\gamma_0 L^2/H+
 O_{s,d_0}(L^3/H^2+F_L).\quad} \tag{B5}
$$
In particular the minimum is asymptotic to $\gamma_0 L$ for **any** such spacings. If also $H=o(L^{7/6}/(\log L)^{1/6})$, then
$$
 P^{[s]}(L,H,d_0)-\gamma_0 L\sim\gamma_0 L^2/H .
$$
These conclusions use arbitrary pairwise coprime clocks. They hold with only odd prime clocks when $H$ is prime.

**Proof.** Put $m=\lfloor(L/\log L)^{1/6}\rfloor$, $Q=\lceil L/m\rceil$ and $\zeta=L/H$. We first find many small clocks on which the motion by $H$ is nearly invisible. We also reserve one large clock $H'$ dividing $H$, coprime to all the selected small clocks.

If $H\le L^4$, take $H'=H$ and discard primes dividing $H$ from $[Q,2Q]$. Their number is bounded by $4\log L/\log Q$. If $H>L^4$, discard primes $q$ for which $v_q(H)\log q>(\log H)/(2m)$. There are at most $2m$ of them. After selecting $m$ primes from the remaining list remove their full prime powers from $H$ to form $H'$. This retains $H'\ge\sqrt H>L^2$. Both cases leave at least a constant times $Q/\log Q$ candidate primes. If $H$ itself is prime, eventually $H>2Q$ and $H'=H$.

For each candidate $q$ choose $1\le k_q\le m^2$ with
$$
 \|k_qH/q\|_{\mathbb R/\mathbb Z}\le1/m^2.
$$
Two of the $m^2+1$ successive multiples starting at zero lie in the same one of $m^2$ equal bins. Their index difference works. Multiplication by $k_q$ permutes the residues since $m^2<Q$. The slopes $k_q/q$ lie in $[0,m^2/Q]$. Partition this range into intervals of width $C_1m^3\log Q/Q^2$. For a sufficiently large absolute $C_1$, some interval contains at least $m$ slopes by the count of candidates. Choose these $m$ primes, numbered in increasing order of slope $\beta_i$.

For any $w$ in a fixed small neighbourhood of $a\in(0,1)$, use the arcs of [the ordered cover](#BUDGET.LEM002) of length $w/m$. At position $n$ read $\{\beta_i n\}$ instead of $\{n/q_i\}$. The lifted shifts $n(\beta_i-\beta_1)$ on $0\le n<L$ increase from zero to at most
$$
 E=C_1 Lm^3\log Q/Q^2=O(1/m).
$$
The first successful upper endpoint argument therefore strikes at least $(w-E)L$ positions for some common rotation. Enlarge each arc by $s/m^2$ **at each end**. Every position just counted is now struck by the very same clock on each return $n+jH$, since its circular displacement is at most $j/m^2$. The small clocks cost $O_s(Q)$ classes. The sum of their negative log passing fractions is at most $w+O_s(1/m)$ by counting ticks and summing $x_i+x_i^2$.

On clock $H'$ strike the remaining relative positions. They are distinct there since $H'>L$, and all their returns have the same residues. At most $(1-w+E)L$ classes suffice. Their negative log passing fraction is at most
$$
 -\log(1-(1-w)\zeta)+O_s(1/m).
$$
For $H'=H$ this uses the bounded derivative near zero. In the case $H>L^4$ the whole contribution is $O(1/L)$. Choose $w$ near $a$ by
$$
 w-\log(1-(1-w)\zeta)=a-C_2/m
$$
with a sufficiently large fixed $C_2$. The left side tends uniformly to $w$ there and its derivative tends uniformly to one. The total log cost is now at most $a$. Expanding at $\zeta=0$ gives $w=a-\gamma_0\zeta+O_{s,d_0}(\zeta^2+1/m)$. Substituting into the total number of classes yields the upper bound in (B5), since $Q\asymp L/m\asymp F_L$. For the other direction use [the two-window bound](#BUDGET.PROP003). Its last two terms are $O(L^3/H^2+F_L)$. ∎

When $H=L$ the union is one interval of length $sL$. More generally, [almost adjacent windows](#chart-budget-span) with $H/L\to1$ still cost $(s\gamma_0+o(1))L$. Indeed at least $sL$ sites must be struck in the span $N_s=(s-1)H+L$, where $D N_s+R\le aN_s+R$ bounds the strikes. Conversely one may empty the entire span using [the one-window estimate](#BUDGET.THM003).

For [fixed ratios above one](#chart-budget-near-exact), the union fits in a span of order $L$. Apply the angle construction of BUDGET.THM003 to its $sL$ sites and buy the rest on one prime exceeding the cube of the span. This costs at most $(s\gamma_0+o(1))L$. The leading constant for two intervals in this range is undetermined. At large separations the same $\gamma_0 L$ to leading order erases all $s$ windows, while the combined count discrepancy is still $sLd$. The proof uses a freely selected last clock that sees exactly the same residue on every return. A prescribed primorial need not contain that clock.

| Problem | Window | Passing fraction | Log term | Class budget | Required shortfall |
|---|---|---|---|---|---|
| [Shared first sites](#chart-budget-first) | One partial target | $d\ge d_0$ | $a$ | (B2) for each $c,U$ | Positive part of reference less ceiling |
| [Two nearby starts](#chart-budget-near) | $H/L$ bounded | $d_0>1/e$ | $a$ | $R-\gamma_0L\gg L$ | $2Ld$ |
| [Distant returns](#chart-budget-repeat) | $s$ starts, $H/L\to\infty$ | $d_0>1/e$ | $\log L$ | $R_{\min}\sim\gamma_0 L$ | $sLd$ |
| [First spacing correction](#chart-budget-return-cost) | $L=o(H)$ and $H=o(L^2/F_L)$ | $d_0>1/e$ | $\log L$ | Excess $\sim\gamma_0 L^2/H$ | $sLd$ |

### BUDGET.LEM004 · Finding a large prime divisor near the spacing {#BUDGET.LEM004}

Let $H/L\to\infty$ and $W=\min\{\log(H/L),\log L\}$. Among
$$
 H+1,\ldots,H+n,\qquad n=\lceil16L/\sqrt W\rceil,
$$
at least one integer has a prime divisor $p>L\sqrt W$ for all sufficiently large $L$.

Indeed set $T=L\sqrt W$. If all the prime factors were at most $T$, then
$$
 H^n<\prod_{i=1}^n(H+i)\le n!\,(H+n)^{\pi(T)}.
$$
For each prime power $p^j\le H+n$, its multiples in this interval number at most $\lfloor n/p^j\rfloor+1$. The floor terms count the exponent in $n!$. The additional terms give a factor at most $H+n$ for each prime. Taking logarithms gives
$$
 n\log(H/n)<\pi(T)\log(H+n).
$$
Yet $W\to\infty$, so eventually $n\le L$ and
$$
 \log(H/n)\ge\log(H/L)\ge\frac{W\log H}{2\log L}.
$$
The second inequality follows by separating $H\le L^2$ from $H>L^2$. Thus the left side is at least $8L\sqrt W\,\log H/\log L$. The right side is at most $4L\sqrt W\,\log H/\log L$ by $\pi(T)\le2T/\log T$ and $\log(H+n)\le2\log H$. This proves the assertion.

### BUDGET.COR004 · Distant returns using only odd primes {#BUDGET.COR004}

Denote the minimum with only distinct odd prime moduli by $P_{\mathrm{prime}}^{[s]}$. For fixed $s\ge2$ and $1/e<d_0<1$, at every spacing with $H/L\to\infty$,
$$
 P_{\mathrm{prime}}^{[s]}(L,H,d_0)=\gamma_0L+O_{s,d_0}(L/\sqrt W).
$$
Choose $H'=H+i$ from [the preceding list](#BUDGET.LEM004), divisible by $p>T$. The prescribed intervals are contained in the enlarged ones
$$
 jH'-(s-1)i+[0,L'),\qquad L'=L+(s-1)i,\quad 0\le j<s.
$$
Translate the whole experiment by $(s-1)i$. Use the small-clock construction in the proof of [the return estimate](#BUDGET.THM006) at spacing $H'$ and length $L'$, taking $m=\lfloor(L'/\log L')^{1/6}\rfloor$ and $Q=\lceil L'/m\rceil$. All small primes are below $p$. No removal of primes dividing $H'$ is necessary since only $p$ will be used to finish the cover. The same choice of multipliers, ordering of slopes and enlargement of the arcs gives at least $(w-O(1/m))L'$ common strikes at each return. It costs $O_s(L'/m)$ prohibitions and at most $w+O_s(1/m)$ in negative log density.

On the single prime $p$ strike the remaining relative positions at all returns at once. They are distinct modulo $p$ and $p$ divides $H'$. This uses at most $(1-w+O(1/m))L'$ classes and costs at most $2L'/p=O_s(1/\sqrt W)$ in negative log density. Take $w=a-C_s/\sqrt W$ with $C_s$ a sufficiently large constant, since $1/m=o(1/\sqrt W)$. The total negative log density is at most $a$. By $L'=L+O_s(L/\sqrt W)$ the class bound follows. The single-window lower bound applies unchanged.

**The spacing correction.** For $L=o(H)$ and $H\le L^{5/4}$, formula (B5) holds also for odd primes, with no restriction on the factorization of $H$. In particular the entire range $H=o(L^2/F_L)$ of the second-term equivalent is covered when $L=o(H)$.

Indeed by the short-interval prime estimate of Huxley stated in [the short-band argument](#SHORT.THM002), choose a prime $p$ in $(H-\lceil H^{2/3}\rceil,H]$. Its existence follows by subtracting the $O(\sqrt H\log H)$ contribution of prime powers of exponent at least two from the asymptotic weighted prime sum. Use prime spacing $p$ and enlarged length $L'=L+(s-1)(H-p)$. Now each $jH+[0,L)$ is contained in $jp+[0,L')$. We have $H-p=O(L^{5/6})$, hence $L'=L+O_s(F_L)$, $p\sim H$, and $L'/p=o(1)$. Applying the prime case of BUDGET.THM006 gives the upper estimate since $L'^2/p=L^2/H+O_s(F_L)$, $L'^3/p^2=O(L^3/H^2)$ and $F_{L'}\sim F_L$. The lower estimate is (B4). The leading result above does not use Huxley's estimate. ∎

| Problem | Window | Passing fraction | Log term | Class budget | Required shortfall |
|---|---|---|---|---|---|
| [A nearby multiple](#chart-budget-divisor) | $H+1$ to $H+n$ | $H/L\to\infty$ | $W$ | $n=\lceil16L/\sqrt W\rceil$ | At least one prime factor above $L\sqrt W$ |
| [Prime clocks](#chart-budget-prime-repeat) | $s$ fixed, $H/L\to\infty$ | $1>d_0>1/e$ | $W$ | $\gamma_0L+O_{s,d_0}(L/\sqrt W)$ | $sLd$ |
| [Prime spacing correction](#chart-budget-prime-cost) | $L=o(H)$, $H\le L^{5/4}$ | As above | $\log L$ | Formula (B5) | $sLd$ |

### BUDGET.COR005 · Longer range of the spacing correction {#BUDGET.COR005}

For the same fixed $s,d_0$ and the same clock choices as [BUDGET.THM006](#BUDGET.THM006), the remainder in (B5) can be taken to be
$$
 O_{s,d_0}\left(L^3/H^2+L^{4/5}(\log L)^{1/5}\right).
$$
In particular the first spacing correction is asymptotic to $\gamma_0L^2/H$ whenever $L=o(H)$ and $H=o(L^{6/5}/(\log L)^{1/5})$.

**Proof.** Take $m=\lfloor c(L/\log L)^{1/5}\rfloor$, $Q=\lceil L/m\rceil$ with $c>0$ a sufficiently small fixed constant. The same deletion of primes leaves a constant proportion of the candidates because $m=o(Q/\log Q)$, and $m^2<Q$. The argument by bins again gives $m$ slopes with
$$
 \max_i\|\beta_i H\|_{\mathbb R/\mathbb Z}\le m^{-2},\qquad
 E=L(\max_i\beta_i-\min_i\beta_i)\le C_1 Lm^3\log Q/Q^2\le C_1 c^5 .
$$
Choose $C_1$ as in the bin argument, independently of $c$, and then take $C_1c^5<(1-a)/2$. For the same $w\to a<1$, use the separating arcs of [BUDGET.THM008](#BUDGET.THM008) with $u=1$. The argument there requires just the slope span and permutation of ticks, so it applies to these slopes. As $E<1-w$, some rotation strikes at least $wL$ sites of the first window.

Enlarge both ends of each arc by $s/m^2$ to keep these strikes on each return. This changes the negative log cost by $O_s(1/m)$ at most, including tick rounding, since $m^2<Q$. The common remaining positions cost at most $(1-w)L$ classes on $H'$. The same choice of $w$ in (B5) therefore suffices and gives $w=a-\gamma_0 L/H+O_{s,d_0}(L^2/H^2+1/m)$. The small clocks cost $O_s(Q)$, with $Q\asymp L/m\asymp L^{4/5}(\log L)^{1/5}$. Combining this construction with (B4) proves the claim.

**Odd prime clocks at composite spacings.** The same improved remainder holds using only odd primes whenever $L=o(H)$ and $H\le L^{4/3}$. Use Huxley's prime number theorem in short intervals, as in [SHORT.THM002](#SHORT.THM002), at exponent $3/5>7/12$. The weighted count in $(H-\lceil H^{3/5}\rceil,H]$ is asymptotic to the interval length. The prime powers of exponent at least two contribute only $O(\sqrt H\log H)$, so there is a prime $p$ in this interval. In the enlargement argument of [BUDGET.COR004](#BUDGET.COR004), use $L'=L+(s-1)(H-p)=L+O_s(L^{4/5})$. The return construction just proved applies at prime spacing $p$ with length $L'$, and its windows contain the requested ones. Since $p\sim H$, the change in $L^2/H$ is $O_s(L^{4/5})$. The lower estimate is still (B4). ∎

| Problem | Window | Passing fraction | Log term | Class budget | Required shortfall |
|---|---|---|---|---|---|
| [Separating arcs on returns](#chart-budget-return-drift) | $L=o(H)$ | $1/e<d_0<1$ | $\log L$ | Error $O_{s,d_0}(L^3/H^2+L^{4/5}(\log L)^{1/5})$ after two terms | $sLd$ |

### BUDGET.THM007 · A strict saving at every fixed spacing ratio {#BUDGET.THM007}

Suppose $s\ge2$ is fixed, $H/L\to c>1$ and $1/e<d_0<1$. Then even with odd prime clocks the cost is strictly below $s\gamma_0L$ to leading order. More precisely write $h=(s-1)c$. Choose fixed numbers $v,\beta$ with
$$
 \max(s,h)<v<h+1,\qquad
 0<\beta<\min\{\gamma_0(h+1-v),\,v-s,\,v(1-d_0)\}.
$$
These open intervals are nonempty because $h+1>s$. Then
$$
 \boxed{\limsup_{L\to\infty}
 \frac{P_{\mathrm{prime}}^{[s]}(L,H,d_0)}{L}
 \le s\gamma_0-s\log(1-\beta/v)-\beta<s\gamma_0.}
$$

**Proof.** Choose a prime $p\sim vL$. For all sufficiently large $L$, it exceeds both $(s-1)H$ and $sL$, and lies below $(s-1)H+L$. The first and last windows therefore contain pairs $n,n+p$ for every
$$
 0\le n<(s-1)H+L-p.
$$
The number of possible pairs is $(h+1-v+o(1))L$. We will preserve at least $\lfloor\beta L\rfloor$ of them through the small-clock tests and then clear each pair by just one forbidden class modulo $p$.

Put $w_*=a+\log(1-\beta/v)>0$. Fix any $0<w<w_*$ and then a fixed integer $m>w$ so large that
$$
 -m\log(1-w/m)-\log(1-\beta/v)<a.
$$
For a further large fixed integer $J$, choose $m$ distinct odd primes $q_1>\cdots>q_m$ with $q_i\sim p/J$. This is possible by the prime number theorem for each fixed $m,J$. At clock $i$ forbid the residues in the angular interval $[(i-1)w/m,iw/m)$. The total class price is at most $q_1w+m$, and the negative log density tends to $-m\log(1-w/m)$.

Write $z_n=\{n/q_1\}$. Throughout the span $0\le n<(s-1)H+L$ the differences $n/q_i-n/q_1$ are nonnegative, increase with $i$ and are $o(1)$ uniformly, for fixed $J,m$. Fix $\epsilon>0$ with $\epsilon<w$ and $w+4\epsilon<1$. For sufficiently large $L$ every site with $0\le z_n<w-\epsilon$ is struck by the first successful upper endpoint argument of [the angle lemma](#BUDGET.LEM002). Every site with $w+\epsilon\le z_n<1-\epsilon$ escapes all these clocks. Also $p/q_1=J+o(1)$, so whenever
$$
 w+2\epsilon\le z_n<1-2\epsilon
$$
both members of the corresponding pair escape.

On a consecutive list of $A$ sites the number of $z_n$ in any fixed arc of length $u$ differs from $Au$ by at most $q_1+A/q_1+1$. Indeed each full period gives an error of at most one, and the final remainder costs at most its length. Thus the number of still available pairs, divided by $L$, is at least
$$
 (h+1-v)(1-w-4\epsilon)-v/J-o(1).
$$
Since $1-w>\gamma_0$, take $\epsilon$ sufficiently small and $J$ sufficiently large to make this strictly greater than $\beta$. The number of remaining sites over the $s$ windows is at most $s(1-w+\epsilon+v/J+o(1))L$.

Choose $\lfloor\beta L\rfloor$ escaping pairs. Their first entries are distinct modulo $p$ and each chosen prohibition removes two remaining sites. Buy all other remaining sites on a final prime larger than the cube of the span. The negative log density tends to $-m\log(1-w/m)-\log(1-\beta/v)$, below $a$. The price divided by $L$ has upper limit at most
$$
 vw/J+s(1-w+\epsilon+v/J)-\beta.
$$
First take $J$ arbitrarily large, then $\epsilon$ arbitrarily small, and finally let $w$ increase to $w_*$. These are choices of constants before taking $L\to\infty$, so no prime count in a shrinking relative interval is needed. This proves the asserted upper estimate. The strict comparison follows from $-s\log(1-\beta/v)\le s\beta/(v-\beta)<\beta$. ∎

**Example.** Take two windows, $H/L\to2$ and $d_0=1/2$. Choose $v=5/2$ and $\beta=1/10$. The saving below $2\gamma_0$ in the leading coefficient is at least
$$
 \frac1{10}+2\log(24/25)>\frac1{60},
$$
using $\log(25/24)<1/24$.

| Problem | Window | Passing fraction | Log term | Class budget | Required shortfall |
|---|---|---|---|---|---|
| [Sharing prohibitions at a fixed ratio](#chart-budget-share) | $s$ fixed, $H/L\to c>1$ | $d\ge d_0>1/e$, $d_0<1$ | $-\log(1-\beta/v)$ for the paired sites | At most $(s\gamma_0-s\log(1-\beta/v)-\beta+o(1))L$ | $sLd$ |
| [Optimal coefficient at a fixed ratio](#chart-budget-near-exact) · Open | Same | Same | $a=-\log d_0$ | Strictly between $\gamma_0$ and $s\gamma_0$ for every subsequential limit of $P^{[s]}/L$ | $sLd$ |

## A prescribed prime cutoff

Allowing new moduli made the constructions possible. A prime experiment usually specifies the clocks. Even a single taboo at each **active** prime can give two different answers on the same long arithmetic window.

### BUDGET.PROP001 · Which square windows have a sharp logarithmic bound? {#BUDGET.PROP001}

Let $p$ be prime, $L\asymp p^2$ and $N_p=p\#$. For one forbidden class at **every** prime through $p$,
$$
 \sup_{\text{starts, menus}} |\Delta|\ll p^2/\log p\asymp R\log N_p.
$$
This order is attained on $[p+1,p^2)$ with zero forbidden throughout. If primes may be inactive, no such uniform multiple of $R\log N_p$ suffices, even on this very window.

**Proof.** For full activity, use [CH25.LEM002](#CH25.LEM002) with cap one and $x=p^{1/B(1)}$. Its length condition holds since $x^{B(1)}=p$. The first clocks alone leave $O(L/\log p)$ survivors by Mertens’ product theorem. Further clocks can only decrease this number, and the final mean has the same upper bound. The [prime count](#TARIFF.THM004) gives the matching example.

Now let $z=p^{2/3}$ and prohibit only zero through $z$. Set $X=p^2=z^3$. Up to $X$ the survivors are 1, primes above $z$, and products of two primes above $z$ with repetition allowed. Removing the first $p$ sites and the endpoint changes the count by $O(p)$. The number of products is
$$
 \sum_{\substack{z<q\le\sqrt X\\q\ \text{prime}}}
       (\pi(X/q)-\pi(q)+1).
$$
The terms involving $\pi(q)$ and the rounding term total $O(X/\log^2 X)$. Uniformly for these $q$, $\pi(X/q)\sim X/(q\log(X/q))$. The prime number theorem and partial summation therefore give the asymptotic
$$
 \frac{X}{\log X}\int_{1/3}^{1/2}\frac{dt}{t(1-t)}
     =\frac{X}{\log X}\log 2.
$$
Indeed on $X^u<q\le X^v$ the sum of $1/q$ tends to $\log(v/u)$ for fixed $0<u<v$, and the extra continuous factor is $1/(1-t)$ at $t=\log q/\log X$.

The signed discrepancy is now
$$
 \Delta=(1+\log2-3e^{-\gamma}+o(1))\frac X{\log X}.
$$
The coefficient is positive. For example $\gamma\ge\sum_{j=1}^{4096}1/j-\log4097>0.577$, $\log2>0.693$ and $1.693\sum_{j=0}^5 0.577^j/j!>3$. Meanwhile $R=\pi(z)$, so $R\log N_p\asymp p^{5/3}/\log p$. The ratio grows as $p^{1/3}$. ∎

| Problem | Window | Density | Log term | Budget | Discrepancy scale |
|---|---|---|---|---|---|
| [All primes active](#chart-budget-square) | $L\asymp p^2$ | $\sim e^{-\gamma}/\log p$ | $\log N_p\sim p$ | $R=\pi(p)$ | $O(R\log N_p)$, sharp in order |
| [Only the initial segment active](#chart-budget-cut) | $[p+1,p^2)$ | $\sim 3e^{-\gamma}/(2\log p)$ | same | $R=\pi(p^{2/3})$ | positive excess $\asymp p^{1/3}R\log N_p$ |

The full-turn symmetry is translation in both experiments. Restricting to the same physical interval preserves neither its mean count nor even the sign of the discrepancy when the active clocks change. The [price of selecting a phase](#prices) asks a different question with the menu held fixed.
