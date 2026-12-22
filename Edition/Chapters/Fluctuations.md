# How large are the fluctuations on a transformed wheel?

A progression can be so long that every placement of the prohibitions leaves almost the predicted number of survivors. The difference in **count** can still grow very quickly. To measure it, translate the starting position through a whole period while holding the length fixed. Then compare different lengths. The order of these operations matters.

For the Mersenne clocks $3,7,31$ put one prohibition on each. Even with the same starting law, lengths 20 and 21 have different sources of error. At 21 every contribution involving only 3 and 7 vanishes. At 20 none does. We shall add up the contributions exactly and then determine the scale typical of the lengths in a long range.

## A sum with no cancellation

### NOISE.LEM001 · The two quadratic readings {#NOISE.LEM001}

Take one forbidden class at each of a finite list of pairwise coprime **effective** moduli $n_i>1$. These may be composite. Write $M=\prod n_i$, $d=\prod(1-1/n_i)$ and $S(a,L)$ for the count of survivors in $[a,a+L)$. In this chapter $a$ is a starting **parameter index** uniform modulo $M$. Define
$$
 V(L)=\mathbb E_a(S(a,L)-Ld)^2,\qquad
 A(L)=\mathbb E_a(S(a,L)-S(a+L,L))^2 .
$$
For each subset $J$ put
$$
 D_J=\prod_{i\in J}n_i,\qquad w_J=\prod_{i\notin J}(1-2/n_i).
$$
Use two continuous functions of period one, given on $0\le x\le1$ by
$$
 f(x)=x(1-x),\qquad h(x)=2\min(x,1-x).
$$
Then
$$
 \boxed{\quad V(L)=\sum_J w_J f(L/D_J),\qquad
               A(L)=\sum_J w_J h(L/D_J).\quad}
$$
Neither reading depends on the forbidden labels. In particular
$2V(L)\le A(L)\le4V(L)$ and $A(L)=4V(L)-V(2L)$.

**Proof.** Two sites at separation $s$ pass together with probability
$$
 \prod_i\left(1-\frac2{n_i}+\frac{\mathbf1_{n_i\mid s}}{n_i}\right)
   =\sum_J\frac{w_J}{D_J}\mathbf1_{D_J\mid s}.
$$
Each axis has one bad label for a shared residue and two otherwise. Independence here follows from a uniform start on the product. Also $\sum_J w_J/D_J^2=d^2$ by multiplication. Modulo $D$, the counts of $L$ consecutive sites have sum of squares $L^2/D+D f(L/D)$ by division into complete turns and the last arc. Summing over ordered pairs and subtracting the square of the mean proves the variance identity. This is the [one-class calculation](#CH25.THM001) on general coprime axes.

The two adjacent errors have the same second moment, and their sum is the error at double length. Subtract the second moment of this sum from four times that of one error. Now $4f(x)-f(2x)=h(x)$ by checking the two half turns, giving the [adjacent reading](#DEFECT.THM002). The two inequalities follow term by term. ∎

With $3,7,31$ and $L=21$ the only products still contributing are $31,93,217,651$. The dots mark lengths where the contribution of the first two clocks alone is zero.

![Two square means over 651 starting indices for each row length. The lower curve measures the count error. The upper one measures the difference between adjacent counts.](../Figures/noise.svg)

To see why the smaller products matter even in very long rows, consider what happens when the maximum length crosses each product.

### NOISE.PROP001 · A finite cutoff for the square means {#NOISE.PROP001}

Write $K(X)=\#\{J:D_J\le X\}$ and
$$
 T(X)=\sum_{D_J\le X} w_J,\qquad
 B(X)=\sum_J w_J\min(D_J/X,X/D_J).
$$
The empty subset is included. For a uniform integer length $L$ from 1 to $X$,
$$
 \left|\mathbb E_L V(L)-T(X)/6\right|,\quad
 \left|\mathbb E_L A(L)-T(X)/2\right|
 \ \le\ 2 B(X)+\sum_{D_J\le X} w_J/D_J^2 .
$$
Moreover
$$
 V(L)\le T(X)/4+B(X),\qquad A(L)\le T(X)+2B(X)
 \qquad(1\le L\le X).
$$
Thus an event of absolute count loss at least $u>0$ has probability at most $(T(X)/4+B(X))/u^2$ at any such length under uniform translation.

**Proof.** The means of $f$ and $h$ on the $D$ evenly spaced points of a turn are $(1-D^{-2})/6$ and $\lfloor D^2/2\rfloor/D^2$, by summing a quadratic and a triangle. At $D\le X$ the incomplete last turn changes the average by at most $D/X$ for either function. At $D>X$ their values are bounded by $L/D$ and $2L/D$. Apply [the two sums](#NOISE.LEM001), and for a fixed length use their pointwise maxima $1/4$ and one on the shorter periods. The probability bound is the second-moment inequality. ∎

| Problem | Window | Reference | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [One translated interval](#chart-noise-count) | $L$ | $Ld$ | None | One class per axis | $V(L)=\sum_J w_J f(L/D_J)$ |
| [Two adjacent intervals](#chart-noise-adjacent) | $L,L$ | Equal counts | None | Same starts | $A(L)=4V(L)-V(2L)$ |
| [Twenty or twenty-one](#chart-noise-21) | $3,7,31$ | Uniform start | None | Three classes | Four products contribute at 21 |
| [Finite length average](#chart-noise-cut) | $1\le L\le X$ | Uniform length | $\log X$ | $B(X)$ | Leading terms $T/6,T/2$ |
| [One large deficit](#chart-noise-event) | Fixed $L\le X$ | Uniform start | Bits | Count loss $u$ | Probability at most $(T/4+B)/u^2$ |

## When the prime index determines the size

Use all prime indices $q\le p/2$ apart from finitely many fixed exceptions. Suppose the original moduli are pairwise coprime with
$$
 \log m_q\sim c q^j,\qquad c>0,\quad j=1\ \text{or}\ 2 .
$$
Take $W=\log X\asymp p^j$ with $p\to\infty$ and initially suppose $\log(2|b|)=o(W)$. Use $n_q=m_q/\gcd(b,m_q)$ on the progression. Discard frozen passes and assume no frozen failures. Every remaining axis has one accessible prohibition. Write
$$
 Y=(W\log W)^{1/(j+1)},\qquad
 P=Y/\log W=\Phi_j(W),\qquad P Y^j=W.
$$
Here $P$ denotes a scale for the **logarithm of a count**, not a period. From [the subset estimate](#CUT.COR001), $\log K(X)\sim B_1 P$, where $B_1$ is the singleton constant there. That logarithmic estimate alone would allow abrupt jumps in the count near $X$. To compute the size of the fluctuations we need to exclude such jumps.

### NOISE.LEM002 · No fixed band contains a positive fraction {#NOISE.LEM002}

Give subsets with $D_J\le X$ mass proportional to $w_J$. The conclusions below also hold with all the weights set to one. For each fixed $a>0$,
$$
 \sup_{u\in\mathbb R}
 \frac1{T(X)}\sum_{\substack{D_J\le X\\ u<\log D_J\le u+a}}w_J
 \longrightarrow0,\qquad
 B(X)=o(T(X)),\qquad \log T(X)\sim B_1 P .
$$

**Proof of the scale.** For $n_i>2$ the product of all $1-2/n_i$ is at least a reciprocal polynomial in the number of moduli, by comparison with the consecutive integers from 3 upwards. If a modulus 2 occurs require its inclusion. At least $K(X/2)/2$ subsets below $X$ then qualify, by adjoining it to subsets below $X/2$. Apply the subset estimate at $X/2$ and $X$, using $\log p=o(P)$.

**Finding many inexpensive choices.** Write $H_J=\log D_J$. Use the positive parameter $\tau$ from the upper estimate of [CUT.COR001](#CUT.COR001) for $U=1$, so $\tau\asymp Y^{-j}$. Put $Z=\prod_q(1+n_q^{-\tau})$ on the remaining axes. We have
$$
 \tau W+\log Z=B_1 P+o(P).
$$
Indeed the change of log product caused by division is bounded above by $\tau\log|b|=o(P)$ since the removed factors multiply to a divisor of $|b|$. Deleting the frozen factors can only reduce the upper bound. The lower bound follows from $K(X)\le e^{\tau W}Z$.

Under the independent choices with selection probabilities $1/(1+n_q^\tau)$ a particular subset has probability $e^{-\tau H_J}/Z$. Therefore on $H_J\le W$ the normalized weighted measure of any event is at most $e^{o(P)}$ times its probability under these independent choices, since $w_J\le1$.

Fix $0<\delta<1/8$. Take a small fixed $\epsilon>0$ and use the primes in $[\epsilon Y,2\epsilon Y]$ for which $\log n_q\ge \frac12\log m_q$. Their number $r$ is bounded above and below by positive multiples of $P$ depending on $\epsilon$, by the prime number theorem. The omitted reductions in this band cost at least a constant times $Y^j$ each, so there are only $o(P)$ of them. The retained log sizes lie between positive multiples of $Y^j$ and are at most $2c(2\epsilon Y)^j$ for large $p$. Choose $\epsilon$ so small that each independent selection probability is at least $1/2-\delta/2$.

The probability of selecting fewer than $(1/2-\delta)r$ of these primes is at most $\exp(-\delta^2 r/8)$ under the independent choices. Indeed for a sum $Z_0$ of the $r$ indicators with mean $m$, $\mathbb E\exp(-s Z_0)\le\exp((-s+s^2/2)m)$ for $s\ge0$. Use $s=\delta/2$ and $m\le r$. The same low-count event thus has vanishing normalized weight under the cutoff.

**The chain argument.** Fix the choices outside these $r$ primes. Among the remaining subsets, feasibility $H_J\le W$ is preserved by deletion. The relative weights differ by a factor $1+o(1)$ uniformly, since the sum of the $r$ reciprocals tends to zero. A band of fixed width $a$ contains at most one member of each increasing chain since each available log size exceeds $a$.

Generate a chain by adding the $r$ primes in random order. Charge its position $k$ weight $\binom rk$. The expected weight on any family is exactly its cardinality since every $k$-set is equally likely at position $k$. If a band is met at a feasible position $k\ge(1/2-\delta)r$, all positions from $k-m$ to $k$ are feasible for any fixed integer $m\ge1$ and sufficiently large $r$. Their combined weight divided by $\binom rk$ is at least
$$
 \sum_{i=0}^m
 \left(\frac{(1/2-\delta)r-m}{(1/2+\delta)r+m+1}\right)^i
$$
by successive binomial ratios. Average the chains. The fraction in the high-count part of the band is at most the reciprocal of this sum, times $1+o(1)$ for the weights. This bound is uniform over the outside choices having positive feasible mass. Add the negligible low-count probability, take the upper limit, let $\delta$ decrease to zero and then let $m$ grow. This proves the band assertion.

**The two tails.** Below $X$, contributions farther than $a$ from $W$ in log size give at most $e^{-a}T(X)$ in $B(X)$. Use the band assertion near $W$ and then let $a$ grow. Above $X$, the same band assertion gives
$$
 T(e^{v+1})/T(e^v)=1+o(1)\qquad(W\le v\le 2W)
$$
uniformly. Otherwise take a violating sequence of cutoffs $v+1$, still comparable to $p^j$, and apply the assertion to its last band. Write $1+\eta_p$ for a uniform upper bound with $\eta_p\to0$. The bands starting at $W+k$ for nonnegative integers $k\le W$ contribute at most $\eta_p T(X)\sum_{k\ge0}e^{-k}(1+\eta_p)^k$. Beyond $2W$ the bound $e^{-W}2^{\pi(p/2)}=o(1)$ suffices. ∎

### NOISE.THM001 · The variance seen at almost every length {#NOISE.THM001}

For a uniformly chosen length $1\le L\le X$,
$$
 \boxed{\quad V(L)/T(X)\longrightarrow 1/6,\qquad
                  A(L)/T(X)\longrightarrow 1/2\quad}
$$
in mean square over $L$. In particular the fraction of lengths violating either approximation by any fixed tolerance tends to zero. The inner quantities are already averages of squares over starting positions. This conclusion makes no assertion of a normal distribution over starts.

**Proof.** By [the band lemma](#NOISE.LEM002) the terms $D_J>X$ are uniformly negligible in both normalized sums. Choose $D,E$ independently from products at most $X$ with the normalized weights. For either $F=f$ or $F=h$ let $m$ be its integral over one turn. Then
$$
 \mathbb E_L\left(\mathbb E_D F(L/D)-m\right)^2
   = \mathbb E_{D,E}\mathbb E_L
       (F(L/D)-m)(F(L/E)-m).
$$
Suppose $D\le E$. On each complete block of $D$ consecutive lengths the faster factor has mean $O(D^{-2})$ by [the grid calculation](#NOISE.PROP001). The slower factor changes by at most $2D/E$ there by periodic Lipschitz continuity. Replace it on that block by its first value. The last incomplete block has weight at most $D/X$. Thus the inner average is $O(D^{-2}+D/E+D/X)$ in absolute value. No joint period has to fit inside the length range.

For any fixed $a>0$, the probability that the smaller product is below $e^a$ or the two log sizes differ by at most $a$ tends to zero by [NOISE.LEM002](#NOISE.LEM002), conditioning on one size for the second event. On the complement the bound is $O(e^{-a})$ after ordering the sizes. Let $a$ grow. ∎

### NOISE.COR001 · When the coefficient is the original density {#NOISE.COR001}

Suppose also that the reciprocals of the least prime factors of the original clocks are summable. This holds for [the four classical families](#RATE.THM001). Then
$$
 T(X)\sim dK(X).
$$
The same assertion holds with summable reciprocals of the effective clocks if their tails beyond a fixed index tend to zero uniformly in the chosen steps.

**Proof.** Give the $K(X)$ feasible subsets equal probability. Fix any finite initial segment of the original list. The total log size of its remaining clocks is bounded by an absolute constant for that segment. By [the unweighted band lemma](#NOISE.LEM002), except on a set of probability tending to zero, every choice on the segment is feasible given the outside choices. Indeed any subset from a partially filled fibre lies in the last band of this bounded width. On a full fibre the mean weight from the segment is the product of $(1+(1-2/n_i))/2=1-1/n_i$. Both the tail weight and the tail density differ from one by at most twice the sum of the effective reciprocals in that tail. Let the segment increase. The density stays bounded below by the same uniform tail estimate and the finite initial product. ∎

For example, for singleton Mersenne masks at step $2p$, each complete choice of forbidden residues gives the same two quadratic readings. On lengths through $\lfloor(\sqrt{2^p-1}-1)/(2p)\rfloor$, the typical root mean square of the **adjacent** difference is asymptotic in probability over lengths to $\sqrt{dK(X)/2}$. Its logarithm has leading term $B_1\Phi_1(W)/2$. This exceeds the logarithm of any fixed power of $p$. At the same time the [relative count error](#RATE.LEM002) tends uniformly to zero on lengths comparable to $X$. Cancellation to a small fraction of a long row is compatible with a very large difference in the number of survivors.

| Problem | Window | Reference | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Weight of one band](#chart-noise-band) | $D_J\le X$ | Weighted subsets | Fixed log width | Increasing chains | Largest band share $o(1)$ |
| [Truncation tails](#chart-noise-tail) | All products | $T(X)$ | $W$ | Distance from cutoff | $B(X)=o(T(X))$ |
| [Typical count variance](#chart-noise-typical) | Random $L\le X$ | Uniform start | $B_1 P$ | $T(X)$ | $V/T\to1/6$ |
| [Typical adjacent variance](#chart-noise-pair) | Two rows of length $L$ | Same start law | Same | $T(X)$ | $A/T\to1/2$ |
| [Recover the density](#chart-noise-density) | Product cutoff $X$ | Uniform feasible subsets | Fixed initial cost | Summable reciprocal tail | $T\sim dK$ |
| [Mersenne adjacent counts](#chart-noise-mersenne) | Through the divisor cutoff | Random length | $B_1\Phi_1(W)/2$ | One per remaining axis | Typical root mean square $\sim\sqrt{dK/2}$ |

## Spending a larger step

### NOISE.THM002 · The extreme rates under a log budget {#NOISE.THM002}

Keep the growth assumptions on $m_q$ and $W$. Replace the small-step hypothesis by
$$
 \log|b|\le \lambda W,\qquad 0\le\lambda<\infty\quad\text{fixed}.
$$
Every step is allowed, with frozen tests passing and one prohibition on every other effective modulus. Define
$$
 u=(\lambda/c)^{1/(j+1)},\qquad
 F_u(t)=t+(j+1)\int_u^\infty\log(1+e^{-tc v^j})\,dv ,
$$
$$
 B_-(\lambda)=\min_{t>0}F_u(t),\qquad
 B_+(\lambda)=B_-(\lambda)+(j+1)u\log2.
$$
Write $\overline V=\mathbb E_{1\le L\le X} V(L)$ and $\overline A=\mathbb E_{1\le L\le X} A(L)$. For **each** quantity $Q=K(X),\overline V,\overline A$,
$$
 \boxed{\quad
 \min_b \frac{\log Q}{P}\longrightarrow B_-(\lambda),\qquad
 \limsup\max_b \frac{\log Q}{P}\le B_+(\lambda).\quad}
$$
The upper rate is attained for some families of moduli with the given growth. For other families a smaller bound is necessary. When $\lambda=0$ the two constants coincide with the $B_1$ of [CUT.COR001](#CUT.COR001). A root mean square has half the displayed logarithmic rate.

**How many axes can disappear?** Sort the original log sizes $a_i=\log m_i$ in increasing order and take the longest initial segment of length $k$ whose sum is at most $\lambda W$. By [the step equation](#RATE.PROP001) no larger number of axes can disappear and taking exactly their product as the step removes these $k$. For every fixed $v>0$ the primes through $vY$ number $((j+1)v+o(1))P$ and their log sizes sum to $(cv^{j+1}+o(1))W$ by the prime number theorem and partial summation. When $\lambda>0$, the deleted set therefore contains the indices below $(u-\epsilon)Y$ and is contained among those below $(u+\epsilon)Y$ for every fixed $\epsilon>0$ and all sufficiently large $p$. To see this without monotonicity of the terms, compare the cost and ordering at $u\pm\epsilon/2$ using $\log m_q/(cq^j)\to1$. In particular $k/P\to(j+1)u$. For $\lambda=0$ delete nothing.

**The smallest subset count.** After any legal division the $i$th largest remaining log size is no larger than the original $i$th largest, and at least the last $N-k$ axes in number survive, where $N$ was the original list size. Thus every feasible subset of the undeleted tail injects into a feasible subset on the new list by matching decreasing ranks. Deleting the cheapest $k$ clocks attains the exact finite minimum of $K$.

For that tail, at $\tau=t/Y^j$, the log of the product $\prod_{i>k}(1+e^{-\tau a_i})$ divided by $P$ tends to $F_u(t)-t$. Under the independent tilted probabilities $1/(1+e^{\tau a_i})$, the total log size divided by $W$ has mean tending to
$$
 m_u(t)=(j+1)\int_u^\infty\frac{c v^j}{1+e^{tc v^j}}\,dv
$$
and variance $O(1/P)$. These are the prime sums of [CUT.COR001](#CUT.COR001) with the lower limit moved to $u$. On compact intervals this follows by step approximation using the preceding prime counts. The two boundary strips have vanishing limiting measure as $\epsilon\to0$, and the far tail is dominated by a constant times $(1+v^{2j})e^{-tc v^j/2}$ summed over unit strips.

As $t$ increases from zero to infinity, $m_u(t)$ decreases continuously from infinity to zero. Since $F'_u=1-m_u$, the unique minimum occurs at $m_u(t)=1$. The product multiplied by $e^{\tau W}$ bounds the count above. For a lower bound take $m_u(t)=1-\epsilon$ with $0<\epsilon<1/2$. With probability tending to one the cost lies between $(1-2\epsilon)W$ and $W$ by the variance estimate. Multiply the product by $e^{\tau(1-2\epsilon)W}$ and by this probability to bound the count below. Let $\epsilon$ decrease to zero. The same lower rate holds if the target cost is $W-o(W)$, by centering at $1-2\epsilon$ and using the band $[1-3\epsilon,1-\epsilon]$ for $0<\epsilon<1/3$.

**An upper bound for every step.** Temporarily count even the removed axes, with final log size zero. For any possible list of final log sizes $z_i\in[0,a_i]$ put $g(s)=\log(1+e^{-\tau s})$. The sum of $a_i-z_i$ cannot exceed the budget. The maximum of $\sum_i g(z_i)$ in this continuous relaxation is obtained by spending on the smallest axes first, bringing each to zero before going to the next.

Indeed, order the $z_i$ increasingly. They still satisfy $z_i\le a_i$ since the first $i$ original entries each leave a value no larger than $a_i$. Use the full budget since $g$ decreases. If some earlier positive entry can give part of its remaining size to a later entry below its cap, that transfer increases the sum of $g$ by convexity. Transfer from the first positive entry to the last unsaturated one until a boundary is reached. This maintains order and stops after finitely many steps. Only one partial reduction can remain. Therefore
$$
 \sum_i g(z_i)\le k\log2+\sum_{i>k}g(a_i)+\log2 .
$$
Use the product upper bound at the minimizing $t$ of $F_u$. This proves the claimed upper rate for $K$.

**Transfer to square means.** For $D\ge2$ through $X$ the average of $f(L/D)$ is at least $1/16$, since complete turns occupy at least half the lengths. Require inclusion of the modulus 2 if present, losing at most a factor two from $K(X/2)$, and discard the empty selection. Every remaining weight is at least a reciprocal polynomial in $N$, as in [NOISE.LEM002](#NOISE.LEM002). This gives the lower rate for $\overline V$ uniformly. For the upper rate each length-averaged kernel is at most $2\min(1,X/D)\le2(X/D)^\tau$ when $0<\tau\le1$. Thus the same product upper bound applies to both readings. At the step deleting the cheapest $k$ there is no contribution of the deleted axes in the product, giving the matching minimum rate. Use $2V\le A\le4V$ for the other lower bound.

**Two realizations.** For large prime indices take
$$
 m_q=q^{\lceil cq^j/\log q\rceil}.
$$
Reduce the cheapest $k$ to $q$ by the step $\prod_{i\le k}m_{q_i}/q_i$. This fits the budget and the remaining total log size of these $k$ axes is $O(Y)=o(W)$. Every tail selection below $W$ less this cost and $\log2$ therefore permits all $2^k$ choices of the cheap axes at cutoff $X/2$. This attains $B_+$ for all three quantities. Now take distinct **prime** moduli with $\log m_q\sim c q^j$, available by the prime number theorem using disjoint fixed-width log intervals for large $q$. Each nontrivial reduction then removes an axis. The largest subset count is attained at step one. The two averaged square means have the same maximum logarithmic rate $B_1$ by the unmodified product bound and the step-one lower estimate. ∎

The extrema here concern subset counts and averages over starts and lengths. The largest **individual** absolute error over both variables on the original singleton lists still has the [two distinct logarithmic bounds](#CUT.COR001). The square-mean calculation determines the lower rate for that comparison. Equality at the upper rate has not been established for the individual error.

| Problem | Window | Reference | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Deleting whole clocks](#chart-noise-delete) | Product cutoff $X$ | $K(X)$ | $\lambda W$ | Cheapest $k$ | Exact minimum count |
| [Least fluctuation](#chart-noise-min) | $1\le L\le X$ | Uniform starts | $\lambda W$ | Any step in budget | Log rate $B_-$ |
| [Largest fluctuation](#chart-noise-max) | Same | Same | Same | Partial reductions | Log rate at most $B_+$ |
| [Prime-power clocks](#chart-noise-powers) | Same | Original log sizes $\sim c q^j$ | Same | Leave factor $q$ | Attain $B_+$ |
| [Prime clocks](#chart-noise-primes) | Same | Same growth | Same | Only deletion | Maximum rate $B_1$ |
| [Individual extremes](#chart-noise-peak) | $L\le X$ | Largest error | $o(W)$ step cost | One per axis | Log rate between $B_1/2$ and $B_1$ |
