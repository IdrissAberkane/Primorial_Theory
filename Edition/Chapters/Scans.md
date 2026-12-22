# Can the same primes empty two windows?

Move the [eighteen centres](#PIVOT.EX001) six places to the right. The original window is empty. The shifted window is empty too. Move another six places and centre 102 enters. We can exchange the first two answers under a uniform translation of the wheel. We cannot exchange all three.

There are two kinds of overlap to measure. One centre may belong to several windows. One prime may help to empty windows very far apart. Count the sites on the wheel first, then ask what the two events cost on the **same random address**.

## SCAN.EX001 · How the third window breaks the exchange

Use the twin mask through seven with centre labels modulo 210. For an address $u$ write $Y(u)=1$ if all centres $73+u,\ldots,90+u$ fail. The fifteen passes on the wheel are
$$
 0,12,18,30,42,60,72,102,108,138,150,168,180,192,198.
$$
Only the gaps from 72 to 102 and from 108 to 138 can hold eighteen failures. Each gives twelve placements. The exceptional set is therefore
$$
 V=\{u:Y(u)=1\}=[0,12)\cup[36,48).
$$
Draw $U$ uniformly modulo 210. For $h$ represented in $[-105,105]$ put
$$
 J(h)=\#\{u:u,u+h\in V\}
     =2(12-|h|)_++(12-|h-36|)_++(12-|h+36|)_+ .
$$
Each term counts an intersection of two intervals. For example $J(6)=12$, $J(12)=0$ and $J(36)=12$. The two physical windows at separation 36 are disjoint, yet the conditional chance of the second void given the first is $1/2$. Picking a new address would give $24/210=4/35$.

![Two strips of twelve exceptional addresses give twelve simultaneous voids at displacement six, none at twelve and twelve again at thirty-six.](../Figures/scans.svg)

**De Finetti.** The two bits $Y(U),Y(U+h)$ have the same mean. For two bits this forces exchangeability since the probabilities of $10$ and $01$ agree. A third bit asks for more. **Noether.** The sum of $J(h)$ over all 210 displacements is exactly $24^2$. Each ordered pair of exceptional addresses occurs once. **Galois.** Translation is a permutation of the whole wheel. It preserves Haar and advances all the probes together. Swapping two named probes while leaving the others in place need not preserve their joint law.

## SCAN.LEM001 · Which pair laws can continue?

For any exchangeable pair of bits let $p$ be the common mean and $b$ the probability of two ones. A permutation-invariant law of $n\ge2$ bits with this pair marginal exists exactly when
$$
 \boxed{\quad n(n-1)b\ \ge\ np(np-1)+\{np\}(1-\{np\}).\quad}
$$
An infinite exchangeable extension exists exactly when $b\ge p^2$.

**Proof.** Write $K$ for the number of ones. Uniform ordering conditional on $K$ gives $\mathbb E K=np$ and $\mathbb E K(K-1)=n(n-1)b$. At this mean the least second factorial moment comes from the two neighbouring integers. Indeed, with $a=\lfloor np\rfloor$ the product $(K-a)(K-a-1)$ is nonnegative. Taking its mean gives the displayed inequality, attained by rounding to the two neighbours with the correct weights. The largest moment comes from $0,n$ and equals $n(n-1)p$. Since $b\le p$, mixing these two laws and uniformly ordering realizes every admissible value in between.

Letting $n$ grow gives necessity for infinite extension. For $p>0$ and $b\ge p^2$, put probability $p^2/b$ on a latent success probability $b/p$ and the remaining weight on zero. Independent draws given that probability have the desired pair law. At $p=0$ use the all-zero sequence. ∎

## SCAN.PROP001 · A possible continuation and the actual next scan

For any cyclic binary mask sampled at a uniform address, use the same letter $Y$ for its bit. Set $b_h=\mathbb E[Y(U)Y(U+h)]$. For the three bits at $U,U+h,U+2h$, the total variation defect under swapping the **first two** with the third held fixed is exactly
$$
 \boxed{\quad 2\,|b_h-b_{2h}|.\quad}
$$
The triple is exchangeable exactly when $b_h=b_{2h}$.

**Proof.** The probabilities of $101$ and $011$ differ by $b_{2h}-b_h$ because the common probability of $111$ cancels. The probabilities of $100$ and $010$ differ by its negative since the first two bits have equal means. These are the only nontrivial pairs under this swap. The last two give the same total variation by the same calculation with the other outer bit held fixed. The two swaps generate all permutations. ∎

**At 210.** At spacing six the defect is $4/35$. Yet $b_6=p/2$ admits an infinite extension by [the pair criterion](#SCAN.LEM001). Draw a fair coin repeatedly with probability $8/35$ and otherwise give all zeros. That is one compatible infinite law. The arithmetic third observation already distinguishes it from the actual scan.

For every nonzero spacing on this wheel, an actual block of $n\ge3$ scans is exchangeable **exactly when no two can be void together**. Indeed for $0<|h|<12$ the formula in [the example](#SCAN.EX001) gives $J(2h)<J(h)$. For $24<|h|<48$ it gives $J(2h)=0$. These exhaust positive overlaps for nonzero $h$. Exchangeability thus forces zero for the first overlap and hence for all pairs. Conversely, when at most one bit can equal one, the common marginal gives equal probabilities to its possible locations.

The maximum length over nonzero spacings is eight. Disjoint void events require $24n\le210$. For $h=74$ the distances of the first seven multiples from zero are $74,62,12,86,50,24,98$, all giving zero overlap. At $h=12$ the same pair law occurs. There the fourth scan repeats a possible void since $J(36)>0$. At spacing zero the bits coincide forever.

**Uniqueness up to direction.** Start with $h=1,\ldots,105$. For $j=1,\ldots,7$ in turn, discard $h$ if the distance of $jh$ to $210\mathbb Z$ is below 12 or strictly between 24 and 48. This tests exactly the positive overlaps. The remaining counts are $71,43,25,12,5,3,1$. After the fifth test the list is $24,65,66,74,99$. The sixth keeps $24,66,74$ and the seventh leaves only 74. Reversing the direction gives the other spacing on the wheel.

<!-- scans-lab -->

## SCAN.THM001 · A weighted survivor bound from the longest gap

Take a period $P$ of a fixed binary mask $F$ with at least one mark. Here a mark means a passing site, $F(x)=1$. Let $g$ be the greatest distance from a mark to the next mark, including the wrap. A single mark gives $g=P$. Fold any finite nonnegative weights onto the wheel, obtaining masses $w_x$ of total $A>0$. Define
$$
 S=\sum_x w_x F(x),\qquad J=\tfrac12\sum_x|w_x-w_{x-1}|.
$$
Here $J$ denotes the total rise of the weights, separate from the intersection count $J(h)$ above. Then
$$
 \boxed{\quad g S\ge A-(g-1)J.\quad}
$$

**Proof.** At level $t\ge0$, split $\{x:w_x>t\}$ into runs on the circle. Each proper run of length $l$ contains at least $\lfloor l/g\rfloor\ge(l-g+1)/g$ marks by splitting it into strings of $g$ sites. A full cycle contains at least $P/g$ marks by summing spacings. The integral of the number of proper runs is $J$, since each entry into a run contributes $(w_x-w_{x-1})_+$ on integration. Integrate the count and length too. This proves the bound, including weights everywhere positive. ∎

**A mirror certificate.** Give $X$ the law $w/A$. For each $b$ compare $(X,b-X)$ with its reversal and denote the total variation by $\eta_b$. This indexing works on even wheels as well. Swapping is the same as replacing $X$ by $b-X$. The two reflections indexed by $b,b+1$ compose to translation by one. The triangle inequality, as in [the two-mirror test](#FINOGA.THM001), gives
$$
 J/A=\operatorname{TV}(\mathcal L(X),\mathcal L(X+1))\le\eta_b+\eta_{b+1}.
$$
If the sum on the right is less than $1/(g-1)$ for some $b$ and $g>1$, a mark must receive positive weight. When $g=1$ all mass passes. A progression can use the same certificate after [pullback to the index](#TARIFF.LEM001). If the accessible orbit has no pass, the hypothesis fails.

**How many classes?** Suppose the mask excludes $u_i$ distinct residues on clock $i$, and put $R=\sum_i u_i$, $D=\prod_i(1+u_i)$. Even with shared factors the [exponential polynomial bound](#TARIFF.THM010) gives $g\le D\le2^R$. One may even replace $D$ by the number of distinct frequencies left after collecting nonzero coefficients in that proof. Hence
$$
 \boxed{\quad 2^R\ge D\ge\frac{A+J}{S+J}.\quad}
$$
For a void the rise is positive. For $m$ disjoint physical intervals with total length $A$, folding can only decrease the rise from $m$ by [the folding rule](#WEIGHT.THM002). Therefore a simultaneous void requires $R\ge\lceil\log_2(1+A/m)\rceil$, and applying the result just to the longest interval gives $R\ge\lceil\log_2(1+\max_i L_i)\rceil$. For overlapping scans, count the union if it is the sites that matter. Use the actual multiplicity profile if each visit counts.

## SCAN.COR001 · When every class buys its full doubling

Assume at least one index passes all the tests. The survivor density is at least $2^{-R}$. For $R\ge1$ equality is possible only for the following list up to translation and order. The individual excluded classes are
$$
 s+2^i\bmod 2^{i+1},\qquad 0\le i<R.
$$
Ignore any empty menus. The assertion concerns the actual classes of the progression parameter.

**Proof.** Equality forces every consecutive spacing to equal $2^R$ by [the gap bound](#SCAN.THM001). Thus the passes are exactly one class $s\bmod 2^R$. Any excluded class $a\bmod n$ misses it. By the Chinese remainder theorem $i=v_2(a-s)<\min(v_2(n),R)$. Every integer in this class has the same value of $v_2(x-s)=i$. There are $R$ such nonempty levels to cover with $R$ classes. Each must therefore be precisely a whole level. Conversely the displayed list leaves only $s\bmod 2^R$. ∎

On that period put weight $a\ge0$ everywhere and another $b>0$ on the gap. Then $A=2^Ra+(2^R-1)b$, $J=b$, $S=a$. Both bounds are sharp. Reflection about the surviving point has zero defect and the adjacent reflection costs $b/A$. With strictly positive weights, equality $2^R(S+J)=A+J$ forces the same density equality because a positive range of levels covers the full cycle. A single longest gap alone cannot force this list. Rejecting odd integers and $2\bmod3$ removes 1, 2 and 3 with just two classes.

## SCAN.LEM002 · How many bits does one prime supply?

We now measure **addresses**. Fix an ordered list of independent clocks of sizes $q_1,\ldots,q_n\ge2$. The reference law $U$ is uniform on the product. For an arithmetic translation these coordinates may be residues at different primes or successive digits in a prime power. Repeated readings of one digit use one coordinate. Let $\mathcal F_j$ record the first $j$ full clock values.

Take any other law $Q$ on this product. Write $D_2$ for relative entropy in bits and put
$$
 c_j=\mathbb E_Q D_2\big(Q(X_j\mid\mathcal F_{j-1})\,\Vert\,U_j\big),
 \qquad C_j=\log_2 q_j .
$$
Here $U_j$ is uniform on the $j$th alphabet. Then $0\le c_j\le C_j$ and
$$
 D_2(Q\Vert U)=\sum_{j=1}^n c_j.
$$
Suppose event $E$ is determined through $r$ and for **every** history through $l<r$,
$$
 U(E\mid\mathcal F_l)\le p,\qquad 0<p\le1 .
$$
If $a=Q(E)$, then
$$
 \boxed{\quad\sum_{l<j\le r} c_j\ \ge\
 b(a,p)=
 \begin{cases}
 a\log_2(a/p)+(1-a)\log_2((1-a)/(1-p)),&a>p,\\
 0,&a\le p .
 \end{cases}\quad}
$$
Read a term of zero mass as zero. In particular forcing $E$ costs at least $-\log_2 p$ on this portion of the list.

**Proof.** Each term is $\log_2 q_j$ minus the mean entropy of the conditional answer. The chain rule follows by factoring the probability of a word into its successive conditional probabilities on its support. To isolate $(l,r]$, form a comparison law through $r$ by taking the actual $Q$-history through $l$ and independent uniform answers thereafter. Its probability $p'$ of $E$ is at most $p$. Against this law the relative entropy of the $Q$ prefix through $r$ is exactly the sum on the left. Group the words into $E$ and its complement. Within each group the conditional relative entropy is nonnegative, leaving the binary relative entropy at $a,p'$. For $p'<a$ this decreases as $p'$ increases toward $a$, by differentiation. This proves the claimed bound. ∎

The early law can be chosen adversarially because the conditional estimate is uniform over histories. A bound on the unconditioned mass alone would pay for the entire prefix and would allow the first $l$ readings to bear the full price.

## SCAN.THM002 · The correction for shared prime information

For $m$ events use the **same clock order**. Let $I_i=(l_i,r_i]$ be the portion charged by [the preceding lemma](#SCAN.LEM002), with lower bound $b_i$ on its sum. These intervals are in the list of readings. They may overlap even for disjoint physical windows.

For a subset $A$ of the requests let $k_j(A)$ count its intervals containing $j$. The best lower bound implied by these interval inequalities and the individual capacities is
$$
 \boxed{\begin{aligned}
 B&=\min\left\{\sum_j c_j:\ 0\le c_j\le C_j,\
                \sum_{j\in I_i}c_j\ge b_i\ \text{for all }i\right\}\\
  &=\max_{A\subseteq\{1,\ldots,m\}}
       \left(\sum_{i\in A} b_i-\sum_j(k_j(A)-1)_+ C_j\right).
 \end{aligned}}
$$
Here $0\le b_i\le\sum_{j\in I_i}C_j$. A request beyond that capacity is impossible. In particular if $E=\bigcap_i E_i$ is possible and $b_i=-\log_2 p_i$ for the conditional upper bounds, then $U(E)\le2^{-B}$.

**Proof.** Add the requested lower bounds over $A$. At coordinate $j$ every copy after the first can be subtracted at cost at most $C_j$. This proves one inequality.

For the other, work with cumulative expenditures at $0,\ldots,n$. Draw directed edges
$$
 j-1\longrightarrow j\quad(0),\qquad
 j\longrightarrow j-1\quad(-C_j),\qquad
 l_i\longrightarrow r_i\quad(b_i).
$$
A feasible cumulative sum rises by at least the edge weight along every edge. Taking the full capacities shows feasibility, so no cycle has positive weight. The largest path weight $d_j$ from zero to $j$ is attained on a simple path after removing cycles. It satisfies every edge inequality by extending a path, and $d_0=0$. Thus $c_j=d_j-d_{j-1}$ gives the minimum $d_n$. This construction also evaluates the bound without enumerating all subsets. Relax all edges repeatedly for $n$ passes, retaining the greater value at each destination, starting with zero at the origin and $-\infty$ elsewhere.

On a simple maximizing path to $n$ let $A$ be the request edges used. Across the division between $j-1$ and $j$, the net number of forward crossings is one. At least $(k_j(A)-1)_+$ backward crossings are therefore necessary. The path weighs at most the expression for this $A$, proving equality. Finally take $Q=U(\,\cdot\mid E)$, of [price](#CH27.THM001) $-\log_2 U(E)$. ∎

**Why the order matters.** On two independent fair bits the event of equality has conditional probability $1/2$ given either bit. Charging it once to the second bit and once to the first in the opposite order would count the same information twice. The sum of both prices is two bits, while the actual cost is one.

## SCAN.PROP002 · How close can the event price come?

Take $b_i=-\log_2 p_i$ for the demand that every event occur, with all interval prices feasible. The minimum in [the capacity formula](#SCAN.THM002) is a lower bound for prescribed events. If we may design the events subject only to those uniform conditional caps, the best possible joint price lies between $B$ and $B+m$ bits. If $q_j2^{-c_j}$ is integral for one optimizer at every $j$, the price $B$ is attained.

**Proof.** Choose an optimizer with as many coordinates as possible at zero or capacity. At most $m$ coordinates remain in the interior. Otherwise a nonzero perturbation on them can preserve all $m$ interval sums by linear dependence. If the total changes, one sign lowers it. If it stays fixed, continue until one coordinate reaches an endpoint. Both alternatives contradict the choice.

Retain $\lfloor q_j 2^{-c_j}\rfloor$ labels on clock $j$. Require precisely the retained labels in each requested interval, with no further restrictions. Each conditional probability is at most $2^{-b_i}$. The intersection uses each relevant clock once. Unused clocks have optimal cost zero. At an interior coordinate the rounding loses less than one bit, since $\lfloor x\rfloor>x/2$ for $x\ge1$. There is no loss at either endpoint. ∎

**Two overlapping requests exactly.** Split three successive groups of coordinates into alphabets of sizes $a,b,c$. The first event admits at most $s$ of the $ab$ initial pairs. For each value of the first letter the second event admits at most $t$ of the $bc$ continuations. Take integer caps in the indicated ranges. Write $s=au+v$ with $0\le v<a$. The maximum number of complete words meeting both requests is
$$
 (a-v)\min(uc,t)+v\min((u+1)c,t).
$$
In a row with $j$ admitted second letters at most $\min(jc,t)$ completions can pass, and one can select that many. The successive gains in $j$ decrease weakly. Moving a letter from a longer row to one shorter by at least two never hurts. Balance the row counts to attain the display.

![The clocks two, three and five. Three permitted initial pairs split two and one. A cap of seven per first residue leaves only twelve of thirty words able to pass both requests.](../Figures/charges.svg)

For $(a,b,c)=(2,3,5)$, $s=3$ and $t=7$, the capacity formula permits fourteen words. The exact maximum is twelve. With $s=1$ and $t=2$, the separate limits are five and four words. The shared clock costs back $\log_2 3$ bits in the sum of prices, giving exactly two words. Multiplying the two separate probabilities would allow fewer than one. The integer calculation concerns the most accommodating events consistent with the caps, without requiring the physical prime predicates to attain them.

## SCAN.THM003 · An extra band for two exclusions per prime

On $H$ consecutive sites let each prime $q$ have a proper menu of $\nu_q\le2$ exclusions. Use empty menus for missing tests. Write $V_y=\prod_{q\le y}(1-\nu_q/q)$ and $R_y=X_y/(HV_y)$ for the count through $y$ in units of its translation mean. Two exponents will serve different questions.
$$
 \delta_*=\frac{15}{64}+2^{-21},\qquad
 \delta_c=\frac{400}{1707}+2^{-25}.
$$
For all sufficiently large $H$, **every placement** gives
$$
 R_{H^{\delta_*}}>.000006,\qquad
 R_{H^{\delta_c}}>.0010002.
$$
Thus the first exponent prices a void. The second prices even a count of one thousandth of the reference. For either pair $(d,r)$ of exponent and lower bound above and any fixed $0\le\eta<r$, one uniform translation through $z\le H^A$ with $A$ fixed satisfies
$$
 -\log_2\Pr(R_z\le\eta\mid\mathcal F_{H^d})\gg_{\eta,A} H^d\log H
$$
after every history through $H^d$. An impossible event has infinite price.

**Proof.** Write $d=a+\Delta$ in each case as displayed above. Put $w=H^a$, $w'=H^d$ and $M=HV_w$. By [the directed bounds](#PAIR.THM001) the first $w$ leaves more than $.000018M$ or $.001001M$ sites, respectively. How much can the extra primes remove?

A single forbidden class at $w<q\le w'$ cuts out a progression of length $N=H/q+O(1)$. Through $v=H^{.179}$ its step is a unit at every test, so [pullback](#TARIFF.LEM001) preserves the menu sizes. Since $4.27\cdot.179=.76433<1-d$ in both cases, $v\le N^{1/4.27}$ uniformly for large $H$. Here we use the upper bound $1.680$ specifically at exponent $4.27$. Each class removes at most $1.680 N V_v$ early survivors. By Mertens,
$$
 V_v/V_w\le \prod_{v<q\le w}(1-2/q)^{-1}
           \le (a/.179)^2(1+o(1)).
$$
Sum over the two classes and then the extra primes. Since $N=(1+o(1))H/q$ uniformly, the fraction of $M$ removed is at most
$$
 3.36(a/.179)^2\log(d/a)+o(1)
 \le \frac{3.36a\Delta}{.179^2}+o(1).
$$
The last coefficient equals $196875/16798711808<.000012$ in the first case and $109375/149351047168<.0000008$ in the second. These [rational comparisons](#scans-certificate) allow the same site to be charged repeatedly. Now $V_{w'}\le V_w$ gives both claims. Apply [conditional concentration](#PRICE.THM001) with $t=r-\eta$, eventually larger than $1/\log H$. ∎

**Two consequences.** For cutoff $z$ the largest spacing on any such wheel is eventually at most $\lceil z^{1/\delta_*}\rceil$. Use this length and pad the remaining tests by empty menus. Also a loss to $\eta$ requires more than $H^{d+\epsilon}$ distinct striking primes above $H^d$ for some $\epsilon>0$, with no upper bound on $z$, by [the distinct-prime argument](#PAIR.COR001). A physical twin window has length comparable to $z^2$, still much shorter than the guaranteed spacing bound.

For an intermediate tolerance one can also use $R_{H^{.2343}}>.001590$ since $4.268<1/.2343$ in [the same certificate](#PAIR.PROP001).

## SCAN.COR002 · Nearby cutoffs, shifted priors and the physical origin

Apply [the conditional price](#PAIR.COR001) to prescribed product windows of consecutive parameters on one uniformly translated CRT address. Fix proper menus before the translation. Take a fixed cap and a fixed permitted row of the sieve table with exponent $\delta$ and threshold $0\le\eta$ below its stated limit. Use the same polynomial bound $z_i\le H_i^A$ and sufficiently large lengths $H_i$. For a low-count event in row $i$ we may take
$$
 I_i=\{q\text{ prime}:H_i^\delta<q\le z_i\},\qquad
 b_i=c H_i^\delta\log H_i\quad\text{bits}
$$
with a common sufficiently small $c>0$. A row already impossible through the early cutoff makes the intersection impossible. Use all prime coordinates in increasing order. The earlier conditional estimate is uniform over those through $H_i^\delta$. The condition that one address is used means that every window is tested on its own specified sites with that same translation.

**Two demands.** The joint price is at least
$$
 \max\left(b_1,b_2,b_1+b_2-\sum_{q\in I_1\cap I_2}\log_2 q\right).
$$
This follows from [the overlap formula](#SCAN.THM002). The same formula works on a finite list. Disjoint portions give [the additive estimate](#PAIR.COR002). If common capacity is at most $\theta\min(b_1,b_2)$ with $\theta<1$, the gain over the larger price is at least $(1-\theta)\min(b_1,b_2)$. A loss small relative to just the larger price would give no such conclusion.

For twin voids take $H_i=z_i^2-z_i-2$ at integer cutoffs $z_1<z_2$. By [the extra band](#SCAN.THM003) we can take $\delta=\delta_*$ in both rows and add the two prices in full whenever $z_1\le H_2^{\delta_*}$. For a sparse overlap we can also [give away the common primes](#CHOICE.COR002) using a property of the arithmetic masks. At almost equal cutoffs the interval formula alone need only give the larger single price.

**Changing the prior.** Let $E$ be the simultaneous event and $u=U(E)\le2^{-B}$. Under a law $Q$ of relative entropy at most $K_0$ bits, put $t=Q(E)$. If $u=0$ then $t=0$. Otherwise grouping into the two outcomes gives
$$
 K_0\ge t\log_2(1/u)-h_2(t)\ge tB-1
$$
where $h_2$ is the binary entropy. For uniform sampling on a subset of $s$ addresses in a wheel of $P$ sites, counting gives the different bound $t\le\min(1,P2^{-B}/s)$. Translating that subset does not change this upper bound. An interval longer than one period must count repeated addresses with their multiplicities.

For example, the first two voids at displacement six occur at twelve addresses. Uniform sampling on those twelve makes the event certain for $\log_2(210/12)$ bits. A point mass at zero costs $\log_2 210$ bits and also sees both voids. A point mass at 12 pays the same and sees neither. The physical twin problem requires a statement about one specified address through all later cutoffs. The [unbounded question](#chart-profile-zero) remains open. In [the next experiment](#choices) the demon can choose some answers freely. The order of the questions will determine its advantage.

## Discrepancy blowout chart for several windows

| Problem | Volume | Reference | Log term | Required input | Loss or comparison |
|---|---|---|---|---|---|
| [Two voids](#chart-scan-void) | Two eighteen-centre windows | Same address on 210 | None | Displacement $h$ | Joint share $J(h)/210$ |
| [Possible extensions](#chart-scan-extend) | $n$ bits | One pair law | None | Round $np$ to two neighbours | Infinite extension iff $b\ge p^2$ |
| [Third scan](#chart-scan-three) | Three equally spaced scans | Uniform cyclic shift | None | Two overlaps | Swap defect $2\lvert b_h-b_{2h}\rvert$ |
| [Longest exchange](#chart-scan-eight) | Actual scans on 210 | Nonzero spacing | None | Eight placements at spacing 74 | A ninth is impossible |
| [Weighted count](#chart-scan-mass) | Folded weight of mass $A$ | True mask | None | Longest spacing $g$, rise $J$ | $gS\ge A-(g-1)J$ |
| [Two mirrors](#chart-scan-mirror) | Same weights | Adjacent reflection labels | None | Sum of defects below $1/(g-1)$ | Positive count if $g>1$ |
| [Class price](#chart-scan-classes) | Arbitrary weighted cuts | A global pass | $\log_2$ | Effective classes $R$ | $2^R\ge(A+J)/(S+J)$ |
| [Equality](#chart-scan-dyadic) | Every cyclic site | Global density $2^{-R}$ | Base two | $R$ active classes | Nested powers of two forced |
| [One portion](#chart-scan-conditional) | Successive prime readings | Every early history | Bits | Target probability $a$ | Binary relative entropy above the cap |
| [Joint price](#chart-scan-overlap) | Several portions of one list | Common CRT address | Bits | Conditional prices | Subtract each repeated capacity |
| [Discretization](#chart-scan-round) | Freely designed events | Product Haar | Bits | $m$ requests | At most $m$ extra bits |
| [Three clocks](#chart-scan-integer) | Two overlapping portions | $2,3,5$ | Bits | Three initial pairs, seven continuations per first letter | At most twelve words |
| [Extra band](#chart-scan-band) | $H$ consecutive sites | Two exclusions at most | $\log H$ | $w'=H^{\delta_*}$ | $R_{w'}>.000006$ uniformly |
| [Coding threshold](#chart-scan-code) | $H$ consecutive sites | Two exclusions at most | $\log H$ | $w'=H^{\delta_c}$ | $R_{w'}>.0010002$ uniformly |
| [Spacing](#chart-scan-spacing) | Whole wheel through $z$ | Proper menus with cap two | None | Pad missing tests | $g\le\lceil z^{1/\delta_*}\rceil$ eventually |
| [Twin rows](#chart-scan-twin) | Several prescribed cutoffs | One translation | $\log H_i$ | Apply each uniform conditional estimate | Additive through the extra band |
| [Shifted prior](#chart-scan-prior) | One joint event | Price at least $B$ | Bits | Relative entropy at most $K_0$ | $tB\le K_0+1$ |
| [Marked origin](#chart-scan-origin) | Same arithmetic windows | Actual zero | $\log_2 P$ | A point mass | No exclusion by a smaller translation price |
