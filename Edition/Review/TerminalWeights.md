# What the two selected primes tell us together

Independent review of the [terminal proposal](PhysicalPrefix.md#proposal-for-independent-review--where-a-large-terminal-cost-must-occur) and [the two-prime refinement](PhysicalAudit.md#keeping-both-prime-weights). Use the physical populations of [the stopped grid](../Chapters/Static.md#STOP.LEM001) throughout. The new conclusions below concern the distribution of readings on that same grid.

## One choice per clock

Use $X=z^2$, $H\sim X/6$, $l=\log z$, $L=2l$ and $\ell=1+\log L$. Let $\beta=200/427$, $x=\max(w,\lfloor z^\beta\rfloor)$, $R=R(x)$ and $U=R(Q)$, the last count **after** the inclusive stop. At each prime $q$ from $x<q\le Q$, select at most one phase. Let $B_q$ be any subset of the intact sites whose endpoints produce that reading **before** the test. A site counts once at this clock, even if it then departs. Empty subsets can pad any list through $z$. Write
$$
 s_q=|B_q|/R_q,\qquad S=\sum_q s_q,\qquad
 n_v=\#\{q:v\in B_q\},\qquad V=\sum_v n_v^2 .
$$
Here $R_q$ is the pretest population and $v=6k$. No distinctness between the prime choices of different sites is required. Requiring every tied phase at once would lose the four-progression bound for two primes.

For the asymptotic price conclusions assume on the sequence in question
$$
 \liminf\frac{UL^4}{X\ell}\ge p_0>0,\qquad A=\frac{512C_2}{p_0}.
$$
By [STOP.LEM001](../Chapters/Static.md#STOP.LEM001) any crossing must lie above $x$ for large $z$. It would imply $U<g(Q)\le g(x)=o(X\ell/L^4)$. Thus eventually the proposed lower bound **already excludes a crossing** on this sequence, and $U=T_z$. Also $\log(R/U)=O(\log l)$. None of these deductions proves the population hypothesis or gives an unconditional exclusion of the demon at the physical origin.

## One finite inequality for every grouping

Assume only $U>0$. Give a site weight $w_v=1/R_q$ at its physical departure and $1/U$ if retained to the end of the charged list. Every selected price at that site is at most this weight. The squared sum $W$ of the weights satisfies
$$
 W\le 2/U-1/R.
$$
This is [the last-charge argument](../Chapters/Static.md#STOP.LEM003) using the actual size of each group of departures. The weaker weights $1/\max(j,U)$ in reverse order of departure also work by comparison with the integral of $s^{-2}$ from $U$ to $R$.

Allocate the square count to the prime names by
$$
 V_q=\sum_{v\in B_q}n_v
     =|B_q|+\sum_{r\ne q}|B_q\cap B_r|,\qquad \sum_q V_q=V .
$$
For **every** partition into cells $G$, let $V_G=\sum_{q\in G}V_q$ and $s_G=\sum_{q\in G}s_q$. Use zero for a zero denominator. Then
$$
 \frac{S^2}{V}\le\sum_G\frac{s_G^2}{V_G}\le
 \sum_q\frac{s_q^2}{V_q}\le
 \sum_{v:n_v>0}w_v^2\le W .
$$
For the last substantive inequality apply Cauchy with weights $n_v$ on each $B_q$. The cost $s_q^2/V_q$ is bounded by $\sum_{v\in B_q}w_v^2/n_v$. Each site with positive degree is thereby charged exactly $n_v$ fractions of its square. Merging cells is the other Cauchy inequality. The merged denominator retains the intersections with the other cells. Using only pairs internal to the cell here could undercount.

With $S>0$ the two name laws are $P_q=s_q/S$ and $D_q=V_q/V$. Draw a site with probability $n_v^2/V$ and then two names independently and uniformly from its incidences. The joint table is $|B_q\cap B_r|/V$ including the diagonal, with exchangeable marginal $D$. Relative to the scalar bound $S^2/V$, the multiplier in the most detailed bound is
$$
 1+\chi^2(P\Vert D)=\sum_q P_q^2/D_q .
$$
Merging names loses exactly the within-cell variance of $P_q/D_q$ under $D$. Equivalently, if two nonempty cells of square weights $u,v$ and prices $a,b$ merge, the decrease is $uv(a/u-b/v)^2/(u+v)$.

**A broken mirror at 43.** The [finite check](../Checks/terminal_weights.py) gives $R=127$, $U=50$ and ten charged prime tests. At just the three primes $17,31,37$ use the respective maximizing phases $(6,8,8)$, then reflect only the first to $(11,8,8)$. Both have pretest populations $(88,55,53)$ and paired peaks $(12,6,5)$. In the first reading the two shared centres are $192,1452$, both common to 17 and 37. In the second they are $1032$ common to 17 and 31, and $1302$ common to 17 and 37. Each reading has 19 sites once and two twice. Thus $V=27$ and $S$ agree, while the allocations are $(14,6,7)$ and $(14,7,6)$. The scalar $S^2/V$ is about $.00427630$. The refined quantities change from about $.00458311$ to $.00451166$.

The full check enumerates 256 peak choices and 11,520 pairwise mergers. This includes the maximizing phases at 17 and 19 where demand is zero. Each has four choices. Suppressing both zero-demand rows gives the 16 selections in [the allocation experiment](../Chapters/Terminal.md#TERM.EX001). The experiment here compares **whole pretest peaks**, including sites that can leave on the test.

## Keeping the two reciprocal factors

Use any support $\mathcal Q$ containing all the nonempty rows among $x<q\le z$. Define
$$
 i_q=\lfloor\log(z/q)\rfloor,\quad
 K_{qr}=\frac{l^2}{\ell qr(1+i_q+i_r)^2}\quad(q\ne r),\quad K_{qq}=0 ,
 \quad k_q=\sum_{r\in\mathcal Q}K_{qr},\quad K=\sum_{q\in\mathcal Q} k_q .
$$
Use the zero extension away from the support. Put $D_*=384C_2H\ell/l^2$. One can keep the errors in [STOP.COR001](../Chapters/Static.md#STOP.COR001) as a **sum of positive parts**,
$$
 \sum_{q,r\in\mathcal Q}
 \left(\frac{|B_q\cap B_r|}{D_*}-K_{qr}\right)_+=o(1).
$$
This does not require the population hypothesis.

Indeed the pretest count on the diagonal has sum $O(H/l^2)$ by STOP.LEM001. At $q\ne r$ the number of progressions is at most four, with $H/(qr)+O(1)$ indices each. Both tests inspect sites passing the physical tests through $x$, so all primes needed by [the paired upper estimate](../Chapters/Static.md#STOP.LEM002) are available when $i_q+i_r\le\eta l-2$ with $\eta>0$ small and fixed. As $k=i_q+i_r$ tends to infinity in this range, the log of a progression length is $k+O(1)$, giving the coefficient $4\cdot96C_2$ against $H/(qr(1+k)^2)$. The upper error is uniformly vanishing as the lower cutoff on $k$ grows. For larger $k$ use a sufficiently small fixed power of the progression length in [CH25.LEM002](../../Chapters/CH25.md). This gives $O_\eta(H/(qrl^2))$ there. Its sum is $O_\eta(H/l^2)$ by the bounded reciprocal prime sum above $x$. Bounded $k$ contributes $O(H/l^2)$ by trivial counting and prime counting in finitely many unit bands. The remaining relative error multiplies $K=O(1)$ as checked below. Taking the lower cutoff arbitrarily large proves the claim uniformly over the readings and supports.

For $0\le t_q\le1$ let $c_i(t)=l\sum_{q:i_q=i}t_q/q$ and $K(t)=\sum_{q,r}K_{qr}t_qt_r$. Then
$$
 K(t)\le\sum_q t_q^2 k_q,\qquad
 K(t)\le\frac1\ell\sum_i\frac{c_i(t)^2}{1+i}+O(1/\ell).
$$
The gap in the first inequality is $\tfrac12\sum K_{qr}(t_q-t_r)^2$. For the second, group the bands, include the missing diagonal, use $2ab\le a^2+b^2$ and $\sum_{j\ge0}(1+i+j)^{-2}\le(1+i)^{-1}+(1+i)^{-2}$. The final error uses $c_i(1)=O(1)$ by prime counting. The [rational check](../Checks/terminal_weights.py) tests both comparisons on 27 choices using base-two bands to keep the arithmetic literal.

For the full set of possible primes the reciprocal band mass $c_i(1)$ lies between $1-o(1)$ and $(1+o(1))/(1-\eta)$ uniformly up to $i\le\eta l-2$ by partial summation of the prime number theorem. The omitted harmonic tail for larger $i$ has size $O_\eta(1/\ell)$ after normalization. Consequently for every support
$$
 K\le \frac1\ell\sum_i\frac{c_i(1)^2}{1+i}+o(1)
 \le \frac1\ell\sum_i\frac{c_i(1)}{1+i}+o(1)
 \le \frac1\ell\sum_{\substack{i\ge1\\c_i(1)>0}}\frac1i+o(1)
 \le1+o(1).
$$
For this chain let $z$ grow before decreasing $\eta$ to zero.

Under the population hypothesis $2D_*/(Ul^2)\le4A+o(1)$ since $H\sim X/6$ and $L^4=16l^4$. Set $y_q=s_q/l$, $y=\sum y_q$. The finite inequality gives simultaneously
$$
 \sum_q\frac{y_q^2}{k_q+\epsilon_q}\le 4A+o(1),
 \qquad
 \epsilon_q=(V_q/D_*-k_q)_+,\qquad
 \sum_q\epsilon_q=o(1).
$$
This holds on grouping with sums of the same denominators. In particular it implies $y^2\le4AK+o(1)$. Two-prime information for any selected subset can also be recomputed by restricting both indices to that subset, without any further charge from outside. In applying such separate bounds one cannot use the entire rank allowance more than once in a **joint** inequality.

## A height bound that keeps the distribution of readings

Assume a nonzero integer polynomial $P(v)=\sum_j a_jv^j$, allowed to depend on $z$, with $q\mid P(v)$ at all selected incidences. Use
$$
 \mathcal H_X(P)=\sum_j |a_j|X^j,\qquad
 \lambda=\limsup\frac{\log\mathcal H_X(P)}{l^2}.
$$
For finite $\lambda$ the degree is automatically $O(l)$ since $\mathcal H_X(P)\ge X^{\deg P}$. The looser assumption $\deg P=o(l^3)$ suffices for dropping the roots. Without a height bound take $\lambda=\infty$. Let
$$
 \Phi_a(b)=
 \begin{cases}
 0 & a=0\text{ or }b=0,\\
 b(2+\log(a/b^2)) & 0<b<\sqrt a,\\
 2\sqrt a & b\ge\sqrt a>0.
 \end{cases}
$$
With the convention $\Phi_0(\infty)=0$, the sharpened estimate holds **uniformly** over $0\le t_q\le1$,
$$
 y(t):=\sum_q t_qy_q\le \Phi_{A K(t)}(\lambda)+o(1).
$$
The weighted squared degree bound is $D_*(K(t)+o(1))$ by the positive-part estimate. An integer root costs at most $\sum_{x<q\le Q}1/R_q=O(l^{-2})$ by the inclusive stop and prime counting. For fixed $200/427<\theta<1$ the weighted degrees from primes up to $z^\theta$ have square sum $O_\theta(H/l^2)$. In fact $i_q+i_r\ge2(1-\theta)l-2$ on the off-diagonal in this range. The price there is $O_\theta(\sqrt{H/(Ul^2)})=O_\theta(l/\sqrt{\ell})$ by the squared rank bound. On nonroots every remaining degree is at most $\log\mathcal H_X(P)/(\theta l)$ by divisibility. Apply [the integral optimization](../Chapters/Terminal.md#TERM.LEM002), which permits real nonnegative degrees. First fix $\theta$ and then let it tend to one. The bound is uniform by continuity on bounded parameter intervals. At infinite height use direct Cauchy. These steps justify using $\lambda$ instead of $\lambda/\beta$ at this population level.

For $\lambda>0$ the inverse is
$$
 K(t)\ge\kappa(y(t),\lambda)-o(1),\qquad
 \kappa(y,\lambda)=
 \begin{cases}
 y^2/(4A)&0\le y\le2\lambda,\\
 (\lambda^2/A)\exp(y/\lambda-2)&y\ge2\lambda .
 \end{cases}
$$
The first line alone applies for infinite height. At zero height all these prices are $o(1)$ in normalized units. In particular with $\lambda=1/64$ and $y\ge1/4-o(1)$ the required kernel is at least $p_0 e^{14}/(2^{21}C_2)-o(1)$. Thus $p_0>2^{21}e^{-14}C_2$ suffices for a strict saving at this height when all required rows are covered. At infinite height the corresponding threshold is $32768 C_2$.

If a selected price is at least $(c-o(1))l$, $c>0$, set $\kappa_*=\kappa(c,\lambda)$. Then $\kappa_*\le1$. The support meets at least $(\kappa_*-o(1))\log_2 l$ dyadic groups of $1+i$, since every such group has harmonic mass at most $\log2+O(2^{-j})$ for lower endpoint $2^j$. For any fixed $0<\delta<\kappa_*$ its size must eventually exceed
$$
 z\exp\big(-l^{1-\kappa_*+\delta}\big).
$$
Indeed, were the size at most $ze^{-h}$ for $h=l^{1-\kappa_*+\delta}$, its share above $ze^{-h/2}$ in $\ell^{-1}\sum_i c_i(1)/(1+i)$ would be at most $le^{-h/2}/\ell$. The lower primes contribute at most $(\log l-\log h+O(1))/\ell+o(1)$, contradicting $K\ge\kappa_*-o(1)$.

### What these estimates buy for signed and clipped readings

* For $S$ counting every site at each chosen paired peak, $\Xi_z=S+O(1)$ by [the individual bounds](../Chapters/Static.md#STOP.LEM001). For just the extra demands $e_q$ chosen immediately after each test, [TERM.LEM001](../Chapters/Terminal.md#TERM.LEM001) gives $\Xi_z=S+\log(R/U)+O(1)$, with $\log(R/U)=O(\log l)$ under the hypothesis. Terminal hits alone can cost less. Their price needs the separate missing-place and population terms from [TERM.THM004](../Chapters/Terminal.md#TERM.THM004).
* One common address $r$ costs height at most $2\log(1+X+|r|)$ on taking the logarithm of the norm of $(v-r)^2-1$. Thus $\limsup\log(1+|r|)/l^2\le1/128$ suffices for the stated height $1/64$. A menu of addresses uses the product of those polynomials and the sum of those log bounds. Repeated addresses can be removed.
* For [the two direction tests](../Chapters/Shifts.md#SHIFT.LEM001), retain every paired incidence of the selected phase. Subtracting $2p_q(a)$ or then clipping changes the upper price by at most $2\max_a p_q(a)$ each time on the late list. These errors sum to $O(1)$. The entire earlier signed or clipped price is $O(1)$ in absolute value, including adaptive choices. Therefore the same normalized bound holds with either direction test. Any menu with $\sum_j\log(1+X+|t_j|)=o(l^2)$ gives a total of size $o(l)$.
* In [the unrounded block calculation](../Chapters/Shifts.md#SHIFT.THM001) a partition into $o(l)$ available blocks with polynomial-size trial directions uses only $o(l)$ actual directions, one optimizing direction per block. The price of this disjoint choice is $\Xi_z+o(l)$. Any common permitted direction places the upper bound $\Xi_z+O(1)$ on the optimal disjoint price. If a rounded version is used, its total rounding error must still be paid.

## From prices to entropy on the actual late clocks

Combine [the exchange reading](../Chapters/Readings.md#READ.LEM001) with the two-prime bound. The population hypothesis is still required. Write $Y$ for the sum of the signed or clipped scores on the late clocks, and $\chi_q$ for the maximum signed score at $q$. Use all pretest paired peaks, one per late prime, and pad with zero weights outside the chosen tests. Let $0\le t_q\le1$. Suppose
$$
 \sum_{x<q\le Q}\chi_q t_q\ge(c-o(1))l,\qquad c>0,\qquad
 \kappa_*=\frac{c^2}{4A}.
$$
Since $\chi_q\le M_q/R_q$ for these choices, the weighted bound with infinite height implies $K(t)\ge\kappa_*-o(1)$. In each band Cauchy gives $c_i(t)^2\le c_i(1)c_i(t^2)$. Bounding $c_i(1)$ as before yields
$$
 \kappa_*-o(1)\le K(t)
 \le\sum_q \frac{l\,t_q^2}{\ell q(1+i_q)} + o(1) .
$$
Thus $\kappa_*\le1$ and for every fixed $0<\delta<\kappa_*$ eventually
$$
 \boxed{\quad\sum_q t_q^2> z\exp(-l^{1-\kappa_*+\delta}).\quad}
$$
This repeats the cardinality argument with weights $t_q^2$ in place of membership, using $t_q^2\le1$ on the lower primes. All errors are uniform in the weights. If $c>2\sqrt A$ the premise is eventually impossible.

**Marginal cost and the Haar tail.** Let $P$ force $Y\ge cl$ for either signed or clipped readings. Set $t_q=\operatorname{TV}(P_q,U_q)$ for the marginal on the digit and uniform law there. Clipping dominates the signed reading. The clipped range lies in $[0,\chi_q]$, and the Haar mean summed over late primes is bounded. Hence $\sum_q\chi_q t_q\ge cl-O(1)$ by comparing the marginal means. For product Haar $H_0$,
$$
 D_{\mathrm{KL}}(P\Vert H_0)
 =D_{\mathrm{KL}}(P\Vert\textstyle\prod_q P_q)
 +\sum_q D_{\mathrm{KL}}(P_q\Vert U_q)\ge2\sum_q t_q^2.
$$
For the last inequality, pool the points where $P_q$ exceeds the uniform mass into one event. The binary relative entropy with reference mass $b\in(0,1)$ has minimum zero at $b$ and second derivative $1/(a(1-a))\ge4$ in the variable $a$. Integrate twice and use continuity. The case $t_q=0$ is immediate. Taking $P$ uniform on the event when nonempty gives
$$
 H_0\{Y\ge cl\}
 \le \exp\!\left(-2z\exp(-l^{1-\kappa_*+\delta})\right).
$$
This improves the unconditional fifth-power exponent under a strong additional population hypothesis. In particular this improvement says nothing about a crossing sequence.

**Along a history.** For the fresh-reply defect $A_q$ of [the order test](../Chapters/Readings.md#READ.COR001), take $t_q=A_q$ separately along each history. Fix $0<\delta<\kappa_*$. Choose $\epsilon$ so small that $\kappa'=(1-\epsilon)^2\kappa_*>\kappa_*-\delta$. Apply the square bound with $(1-\epsilon)c$ and $\delta'=\kappa'-(\kappa_*-\delta)$. The exponent is again $1-\kappa_*+\delta$. Thus under a law forcing the reading, outside a set of probability at most $\exp(-c_2 l^4)$, one has
$$
 \sum_q A_q\ \ge\ \sum_q A_q^2\ >\ z\exp(-l^{1-\kappa_*+\delta}).
$$
The order of disclosure may be chosen from earlier answers as in the original order test. The sieving history used to build the histograms remains the physical one.

**A stronger exceptional probability.** One can discard the most expensive clocks before applying the conditional exponential argument. Take
$$
 h=l^{1-\kappa_*+\delta/2},\qquad
 N=\lfloor z e^{-h}\rfloor,\qquad
 D=z\exp(-l^{1-\kappa_*+\delta})=o(N).
$$
Choose the $N$ largest $\chi_q$ on the late list, padding with zeros if needed. The reciprocal-mass argument bounds their total by
$$
 (2\sqrt{A(\kappa_*-\delta/2)}+o(1))l\le(c-d)l
$$
for some fixed $d>0$. Indeed the first $N$ names of any selected list contribute at most $\kappa_*-\delta/2+o(1)$ to their within-list kernel by the same cutoff $ze^{-h/2}$. The unrestricted whole list costs at most $(2\sqrt A+o(1))l$, so on the remaining clocks $\max\chi_q=O(l/N)$ and $\sum\chi_q^2=O(l^2/N)$.

For any law of replies use only these remaining clocks, setting the discarded summands to zero while still observing every reply. On histories with $\sum_q A_q^2\le D$, the sum of conditional means of the remaining clipped readings is at most
$$
 O(1)+\left(D\sum_{\mathrm{remaining}}\chi_q^2\right)^{1/2}=o(l)
$$
by projection of the exchange defect onto one digit. This bound holds pathwise for the sum of the predictable means. At $s=bN/l$ with a small fixed $b>0$, every remaining clipped term $C_q$ has $sC_q\le1$. Thus
$$
 \log\mathbb E(e^{s C_q}\mid\text{past})
 \le 2s\mathbb E(C_q\mid\text{past})
$$
from the chord of the exponential. The product of the exponentials divided by their respective predictable expectations has mean one in every predictable order. If also $Y\ge cl$, the retained clipped readings sum to at least $dl$. The logarithm of this product is at least $bdN-o(N)$. Markov gives, uniformly over the reply law and disclosure rule,
$$
 P\left\{Y\ge cl,\ \sum_q A_q^2\le D\right\}
 \le \exp(-\Omega_{c,\delta,p_0}(N)).
$$
The large exponent was obtained by the assumed population and its resulting bound on the distribution of the peaks. The unconditional estimate in READ.COR001 still applies without it.

## Optional refinements and equality checks

These consequences concern equality in the **upper estimate**, conditional on the specified populations and prices. They give no evidence that such a sequence exists.

### A single profile for all subsets

There are nonnegative $a_i$ depending on the selected rows such that
$$
 \sum_i\frac{a_i^2}{\ell(1+i)}\le4A,\qquad
 \sum_q\left(y_q-\frac{l a_{i_q}}{\ell q(1+i_q)}\right)_+=o(1).
$$
Indeed the unrestricted bound gives
$$
 \sum_q t_q y_q\ \le\
 2\sqrt A\left(\sum_i\frac{c_i(t)^2}{\ell(1+i)}\right)^{1/2}+o(1)
$$
uniformly on the cube $0\le t\le1$. The main term on the right is the maximum of $\sum_q t_q l a_{i_q}/(\ell q(1+i_q))$ over the stated ellipsoid by Cauchy, with equality at the proportional vector. The image of its nonnegative part is convex compact. Its distance from $y=(y_q)$ measured by the sum of positive excesses equals the smallest $b$ for which $y$ belongs to that image plus the negative orthant plus the nonnegative simplex of total mass at most $b$. This sum is closed convex. If membership fails, strict separation gives a nonzero normal $t$ with larger value at $y$. It is nonnegative because the set is closed downwards, and we may normalize its largest coordinate to one. The simplex then contributes exactly $b$. This contradicts the uniform inequality for $b$ equal to its nonnegative uniform error. Thus the same profile controls even subsets chosen after examining every charge.

### Near equality at unrestricted height

Pad with all possible rows $x<q\le z$. Define
$$
 \pi_q=\frac{l}{\ell q(1+i_q)} .
$$
Then $\sum_q\pi_q=1+o(1)$ and $\sum_q|k_q-\pi_q|=o(1)$. To see this, the same full-band estimate as before gives the first assertion. Also $K=1+o(1)$ by summing $i+j\le\eta l-2$ with $c_i(1)\ge1-o(1)$. Omitting the diagonal costs $O(l^2/(\ell x))=o(1)$. For $i=i_q\le\eta l/2$, separate $j$ at $\eta l-2$ to obtain
$$
 k_q/\pi_q\le \frac{1+o(1)}{1-\eta}\left(1+\frac1{1+i}\right)
              +O\!\left(\frac{1+i}{\eta l}\right).
$$
The weighted sum of the second term is $O(1/\ell)$, as is the excess from $1/(1+i)$. At higher $i$ the ratio is bounded by an absolute constant using $c_j(1)=O(1)$, and the total $\pi$ mass there is $O_\eta(1/\ell)$. Let $\eta$ decrease to zero. This proves that the positive excess sums to $o(1)$, hence the absolute difference does too.

Let $b_q=k_q+\epsilon_q$ and $b=\sum b_q$. The finite inequality and Cauchy give
$$
 \left(\sum_q|y_q-y b_q/b|\right)^2
 \le b\sum_q y_q^2/b_q-y^2 \le 4A-y^2+o(1).
$$
Replacing $b_q/b$ by $\pi_q$ changes the bound by $o(1)$. Thus if $y\to2\sqrt A$, a prime drawn proportionally to its charge has law converging in variation to the normalized reciprocal weights. Its coordinate $\log(1+i_q)/\log l$ converges in distribution to uniform measure on $[0,1]$ by summing the harmonic bands. This uniformity concerns logarithmic scales. It does not assert Haar law in the residue classes at any specific clock.

### What changes when the height cap binds?

Suppose $0<\lambda<\sqrt A$ and $y\to\Phi_A(\lambda)$. Write $C=A/\lambda^2>1$. Let a varying subset of prime names have limiting $\pi$ mass $\tau$. The upper limit of its normalized price is at most
$$
 F(\tau)=
 \begin{cases}
 2\lambda C\tau & 0\le\tau\le 1/(2C),\\
 \lambda(1+\log(2C\tau)) & 1/(2C)\le\tau\le1/2,\\
 \lambda(\log C+2\tau) & 1/2\le\tau\le1 .
 \end{cases}
$$
The lower limit is at least $\Phi_A(\lambda)-F(1-\tau)$. These are extremal bounds under a relaxed allocation by rank.

For the proof first discard roots and incidences through $z^\theta$ with $\theta\uparrow1$ sufficiently slowly. A diagonal choice is legitimate by the fixed-$\theta$ upper bound on the omitted price. Recalculate degrees and allocations for just the retained incidences. Use all potential names in the kernel. On rank interval $((j-1)/U,j/U]$ write $f_z(s)=n_v/l$ with the reduced degree, extending by zero after $R/U$, and $h(s)=1/\max(1,s)$. Then
$$
 0\le f_z\le\lambda+o(1),\qquad \int f_z^2\le2A+o(1),\qquad
 \int h f_z\ge y-o(1).
$$
Indeed each actual price divided by $l$ is at most the integral over its interval of $h/l$. The maximizer in [the rank argument](../Chapters/Terminal.md#TERM.LEM002) is
$$
 d(s)=\min(\lambda,\lambda C h(s)),\qquad
 \int d^2=2A,\qquad \int h d=\Phi_A(\lambda).
$$
On $\{s\le C\}$ the excess $f_z-d$ is at most $o(1)$ uniformly, and on the rest $h=d/(\lambda C)$. Hence
$$
 -o(1)\le\int h(f_z-d)\le
 \frac{\int f_z^2-\int d^2-\int(f_z-d)^2}{2\lambda C}+o(1).
$$
It follows that $f_z\to d$ in $L^2$. The discrete rank and actual prices therefore lose $o(1)$ in total normalized mass. Also $V/(Ul^2)\to2A$ on the reduced incidences. Since $D_*/(Ul^2)\le2A+o(1)$ and $V\le D_*(1+o(1))$, we have $V/D_*\to1$. The positive-part estimate and $K\to1$ now give $\sum_q|V_q/V-\pi_q|=o(1)$ even for the reduced incidences.

At each rank give the selected subset the fraction $b_z(s)$ of that site's remaining incident names that it contains, zero at a site with none. Its squared-degree share is $\int b_z f_z^2/\int f_z^2\to\tau$ and its normalized price is at most $\int b_z h f_z+o(1)$. Replacing $f_z$ by $d$ in both expressions costs $o(1)$ by Cauchy and $h\in L^2$. The ratio of the two limiting integrands $hd$ and $d^2/(2A)$ is nonincreasing in $s$. Thus the price is largest if the subset uses the first ranks up to the specified squared-degree share. Indeed subtract the indicator of this initial segment from $b_z$ and compare the ratio on both sides of the endpoint. For $\tau\le1/2$ that segment has length $2C\tau$, and every further share has price $2\lambda$ per unit of mass. Integration gives the three branches of $F$. This upper bound allows the subset to be chosen after all readings are known.
