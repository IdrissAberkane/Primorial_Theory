# When two assignments describe one success

A matching gives a different witness to every row. At a uniform shift, how often can we do this? Start by choosing witnesses independently. Two rows can choose the same prime. Even if all the choices are different, reversing a cycle can give another description of exactly the same event.

We will compute both costs. On the basic Fibonacci list the remaining arithmetic question will be whether an explicit weighted count of prime triples tends to zero.

## MATCH.LEM001 · Count each observed outcome once

Take a finite collection of prime lists and one prescribed residue per listed prime on each row. Draw the prime digits independently, each uniformly on a specified nonempty set. Write $w_{p\ell}$ for the probability of meeting the request of row $p$ at prime $\ell$, zero if absent or excluded. A prime is **private** if listed on just one row before exclusions, **shared** otherwise. Put
$$
 \Lambda_p=\sum_\ell w_{p\ell},\qquad
 a_p=\Pr(\text{at least one private hit on }p),\qquad
 \sigma_p=\sum_{\ell\ \mathrm{shared}}w_{p\ell},\qquad
 b_p=a_p+(1-a_p)\sigma_p .
$$
Assume $b_p>0$. If it is zero on one row, success is impossible.

In an auxiliary experiment, independently on each row choose either the private option with probability $a_p/b_p$, or a particular shared prime $\ell$ with probability
$$
 \pi_{p\ell}=(1-a_p)w_{p\ell}/b_p .
$$
Let $B$ be the rows choosing shared primes. If a prime is repeated, assign score $Y=0$. Otherwise record $B$, the set $S$ of chosen shared primes and the requested residue at each of them. Let $J$ count the bijections from $B$ to $S$ respecting those residues. Assign score $Y=1/J$. The empty bijection counts once.

Let $E$ denote a full matching under the actual digit law $U_*$. Then
$$
 \boxed{ \mathbb E\!\left[Y\left(1-\sum_{p\in B}\sigma_p\right)\right]
 \le \frac{U_*(E)}{\prod_p b_p}\le\mathbb E Y . }
$$

**Proof.** In the actual experiment use a private witness on every row having one. This can only release shared primes. Thus $B$ must be exactly the rows without private hits. For each recorded choice require this private pattern and the specified shared residues. Its probability is $\prod b_p$ times the auxiliary probability of the choice, by independence across prime digits. Every one of the $J$ descriptions has this weight. Dividing by $J$ counts the record once, and taking a union gives the upper bound. For the lower bound also require that no unused shared prime hit any row of $B$. This has conditional probability at least $1-\sum_{p\in B}\sigma_p$. Now $S$ is exactly the observed set of shared primes hitting $B$, so the records are disjoint. ∎

**Why cycles?** Draw $p\to r$ on $B$ for $p\ne r$ if the prime chosen by $p$ also satisfies $r$ at that residue. Any new assignment permutes the witnesses. Its nontrivial cycles are vertex-disjoint directed cycles of these arrows. Conversely every such collection gives exactly one new assignment by passing each witness to the next row. On an injection this counts $J$, including the choice of no cycles.

## MATCH.LEM002 · The two costs on a simple graph

Call some shared primes small. Assume each small prime occurs on exactly two rows and no pair of rows has two small primes in common. Make a graph with one edge per small prime. Draw an arrow when one endpoint chooses this prime, pointing to its other endpoint. This time draw it **even for conflicting requests**. Each row emits at most one small arrow.

* Two opposite arrows on an edge mean a repeated prime, whatever the residues. For $e=\{p,r\}$ of prime $\ell$ put $c_e=\pi_{p\ell}\pi_{r\ell}$ and $C=\sum_e c_e$.
* A simple cycle of length at least three allows reversal only when the requests on each edge agree and are permitted. Call such a cycle compatible. Give it weight $d_\gamma=\prod_{e\in\gamma}\sqrt{c_e}$ and put $D=\sum_\gamma d_\gamma$, counting undirected cycles once.

Each orientation of a compatible cycle has probability $d_\gamma$. The factor $(1-a_p)/b_p$ occurs once at each vertex and the common request probability once on each edge. These are the same in both orientations. Let $h$ count the compatible cycles actually oriented in the auxiliary draw. Define
$$
 Z(t)=\mathbb E\!\left[\mathbf1_{\text{no small repeat}}(t/2)^h\right],
 \qquad R=Z(1),
$$
with $0^0=1$. Then
$$
 \boxed{Z(t)=\sum_{\mathcal F}\prod_{e\in\mathcal F}(-c_e)
                      \prod_{\gamma\in\mathcal F}\big((t-2)d_\gamma\big) .}
$$
In the last product each cycle contributes **one** factor $(t-2)d_\gamma$. The sum includes the empty family and all vertex-disjoint families of single edges and compatible cycles. An edge inside a selected cycle is not also a single edge.

**Proof.** Expand the product of the no-repeat indicators and of $1+(t/2-1)\mathbf1_{\gamma\ \mathrm{oriented}}$. Distinct realized cycles, including repeats viewed as two-cycles, cannot share a vertex since one outgoing arrow determines the next vertex. Disjoint families have independent probabilities. Combining the two orientations gives the displayed factor. ∎

On an injective choice with no directed cycle involving a large prime, $J=2^h$. More generally $Y\le\mathbf1_{\text{no small repeat}}\,2^{-h}$. This explains the value $t=1$. At $t=0$ we demand a unique small assignment. At $t=2$ we merely forbid small repeats.

## MATCH.EX001 · Three rows and a choice of orientation

Give three rows private primes $5,7,11$ respectively. On the edges $12,23,31$ put the primes $13,17,19$ respectively. Every request is zero. Call all three edges small. In the expansion only a single edge or the full triangle can occur in a nonempty family. Hence
$$
 Z(t)=1-c_{12}-c_{23}-c_{31}+(t-2)\sqrt{c_{12}c_{23}c_{31}} .
$$
When all three private tests fail and all shared primes hit, two assignments describe one record. Reversing the orientation preserves the observed digits. The [exact enumeration](#match-certificate) gives $R\prod b_p=1223/95095$ and actual success probability $20231/1616615$. These numbers differ because extra hits on unused primes can still give more than one occupied set.

## MATCH.LEM003 · Uniform estimates on the four arithmetic lists

Now take the [two basic or two filtered lists](#CH25.LEM026), one family and one list type at a time. Use prime indices $X<p\le2X$, $L=\log X$, $m$ rows and the [original or conditioned law](#CH25.THM022). The exclusions are fixed in advance, preserve zero and act separately on each prime. Call shared primes below $X^2$ small.

The graph hypotheses hold. In fact only the basic Fibonacci list can have a small edge. A common sign would require $\ell\equiv\pm1\bmod 2pr$, impossible below $X^2$. The Fibonacci filter fixes the sign at a given prime by its class modulo five. With opposite signs a third row would repeat a sign. The two opposite-sign representatives for the same pair sum to $2pr>2X^2$, so at most one can occur.

Write $\rho_p=\sum_{\ell\ \mathrm{shared}}\pi_{p\ell}$. Then
$$
 \Lambda_p\sim d\log p/p,\qquad
 \sum_p\Lambda_p\to d\log 2,\qquad
 \max_p\rho_p\ll\frac{\log L}{L},\qquad
 \sum_p\sigma_p\ll L^{-1},\qquad
 \sum_p\sigma_p^2/\Lambda_p\ll L^{-2}.
$$
Here $d$ is 1 for basic Mersenne, 2 for basic Fibonacci and $1/2$ for either filtered list. All bounds below use the **actual** probabilities on the allowed digits.

**Proof.** Use [the reciprocal prime sum](#CH25.THM020), [the private lower bound](#CH25.LEM028) and the uniform multiplier $1+O(1/L)$ on allowed requests from [the conditioned law](#CH25.THM022). These give the first estimate uniformly, and partial summation over the block gives the second. In particular $m\sim X/L$, $b_p\asymp\Lambda_p$ and $\pi_{p\ell}\ll X/(\ell L)$.

For shared primes $\ell\ge X^2$ fix two rows. The candidates lie in at most four progressions $a+2pr n$ with $1\le a\le2pr$. The initial term costs at most $X^{-2}$. In $J\le n<2J$ the [one-class sieve](#CH25.LEM002) gives $O(J/\log(2J))$ prime values. Use the same small power of $J$ as in [the shell estimate](#CH25.LEM027) and omit the factors of $2pr$ at bounded product cost. The last trial is $\exp(O(X))$ at most. Summing the dyadic reciprocal bounds gives $O(L/X^2)$ per pair, hence $O(1/X)$ per row. From $X^{3/2}$ to $X^2$ the shell estimate on the single row costs $O(1/X)$ as well. The progression parameter there ranges from order $\sqrt X$ to order $X$, giving a bounded sum of reciprocal shell indices. All smaller primes cost $O(\log L/X)$ per row.

We need a better **sum** for those smaller primes. Write
$$
 \ell=2kp+1=2jr-1,\qquad jr-kp=1.
$$
For $K\le k<2K$ dyadic, $j\asymp K$ and $K\le\sqrt X$. For each fixed coprime $k,j$ write $p=p_0+jn$, $r=r_0+kn$ on an interval of length $O(X/K)$. Enlarge it to length comparable to $X/K$. Outside primes $\nu\mid6kj$ the three prime conditions forbid three distinct roots corresponding to $kp=0,-1,-1/2$ modulo $\nu$. Apply the [three-class sieve](#CH25.LEM002) through a sufficiently small fixed power of the length. The three primes sought all exceed that cutoff. Mertens' estimate bounds the count by
$$
 \ll \frac{X}{K L^3}g(6kj),\qquad
 g(n)=\prod_{\nu\mid n,\ \nu\ \mathrm{prime}}(1-1/\nu)^{-3}.
$$
We have $\sum_{n\le y}g(n)\ll y$ by expanding over squarefree divisors and bounding the mean by $\prod_\nu(1+(g(\nu)-1)/\nu)<\infty$. Since $g(6kj)\le g(6)g(k)g(j)$, there are $O(XK/L^3)$ triples in a band. Weight each by $O(1/(KX))$. Over $O(L)$ bands this very small part $u_p$ of $\sigma_p$ has sum $O(L^{-2})$. The same triple count holds for $K\le X^{7/8}$ because the logarithm of the parameter length is still comparable to $L$.

The rest is $O(1/X)$ per row. Thus $\sum\sigma_p\ll1/L$ and
$$
 \sum_p\sigma_p^2/\Lambda_p
 \ll (X/L)\left((\max u_p)\sum_pu_p+m/X^2\right)\ll L^{-2}.
$$
Use $\rho_p\ll\sigma_p/\Lambda_p$ to finish. ∎

## MATCH.LEM004 · The local cost of a cycle

We count the following bad events in the independent row experiment.

1. Any two rows choosing the same prime.
2. Any compatible directed simple cycle using at least one large prime.
3. Any compatible directed small cycle of length at least three, **provided a separate fair coin for that cycle gives heads**.

Split events by the actual primes chosen. Call the events using only small primes small. Avoiding them has probability $R$, since a choice with $h$ reversible cycles must win $h$ fair decisions. Keeping every small cycle as a bad event instead gives $Z(0)$.

Write $k_B$ for the number of rows of an event and $p_B$ for its probability. In the [four list systems](#MATCH.LEM003),
$$
 \mu=\max_i\sum_{B\ni i}2^{k_B}p_B\ll L^{-2},\qquad
 \sum_{B\ \mathrm{large}}2^{k_B}p_B\ll L^{-2},\qquad
 \sum_{B\ \mathrm{small}}k_B2^{k_B}p_B\ll C .
$$
Also $D\ll C\log L/L$. The bounds hold with the coins omitted. The total weighted probability of small cycles of length greater than $L$ is $O(X^{-10})$.

**Proof.** On a fixed pair the sum of $\ell^{-2}$ over common primes at least $X^2$ is $O(X^{-4})$ by spacing in the four progressions. Using $\pi_{p\ell}\ll X/(\ell L)$ gives total large repeat probability $O(L^{-4})$. Small repeats through one row cost $O(L^{-2})$ since one can sum the squares of $O(1/(k L))$ on the two signed progressions. Both endpoints obey the same bound up to a constant when both requests are permitted.

Let $A=S+H$ be the zero-diagonal matrix of probabilities that the chosen shared prime of $p$ satisfies $r$ at the same digit. Use $S$ for small and $H$ for large primes. By [eliminating the common address](#CH25.LEM028), such a prime divides the nonzero integer $rN_p-pN_r$, whose logarithmic size is $O(X)$. Even the first $O(X)$ terms of each progression at or above $X^2$ have reciprocal sum $O(L/X^2)$. Thus $H_{pr}\ll1/X$.

A small choice gives at most one arrow and its reverse has comparable probability on a compatible edge. By [the row bounds](#MATCH.LEM003), every row and column of $A$ has sum at most $\eta=O(\log L/L)$ and the total sum is $O(m/L)$, since $\sum\rho_p\ll(X/L)\sum\sigma_p$. Their Euclidean lengths are $O(1/L)$ by the same reciprocal squares. The Euclidean operator norm of $A$ is at most $\eta$ by weighted Cauchy in each row followed by the column bound. The same holds for $S$ and its sum of squared entries is $O(C)$.

A simple directed cycle uses different source rows. Its probability is a product. In summing through one row $i$ we may allow repeated vertices as extra nonnegative terms. This gives
$$
 (A^k)_{ii}\ll L^{-2}\eta^{k-2}\qquad(k\ge2)
$$
by bounding the initial row, the final column and the intervening factors. For a cycle with a large arrow start at one such arrow. The sum at length $k$ is at most
$$
 \operatorname{tr}(H A^{k-1})
 \ll X^{-1}\sum_{p,r}(A^{k-1})_{pr}
 \ll (m/(XL))\eta^{k-2}.
$$
For small cycles of length $k\ge3$ use $\operatorname{tr}(S^k)\ll C\eta^{k-2}$ by Cauchy on the entries of $S$ and the transpose of $S^{k-1}$. Sum the geometric bounds even with factors $k2^k$. For $k>L$ use $C\le m$ and $\eta\to0$. ∎

## MATCH.LEM005 · A relative estimate when success is rare

Given avoidance of any subfamily of the other events, the conditional probability of $B$ is at most
$$
 x_B=p_B/(1-\mu)^{k_B}
$$
whenever $\mu\le1/2$. This uses just the independent row experiment, the separate coins and the definition of $\mu$. It also bounds a new event depending only on the choices of $k$ specified rows by its original probability divided by $(1-\mu)^k$.

**Proof.** We have $x_B\le2^{k_B}p_B$. For each row the product of $1-x_D$ over any set of events using it is at least $1-\mu$. Thus for neighbors of $B$, meaning events using one or more of its rows, the product is at least $(1-\mu)^{k_B}$, since including duplicated factors only lowers it.

Induct on the size of the family avoided. First avoid all events on disjoint rows. This preserves $p_B$. Requiring avoidance of the neighbors as well can only decrease the numerator. The conditional denominator for this extra avoidance is at least the product of their $1-x_D$ by the induction hypothesis, adding one neighbor at a time. The empty family starts the induction. All the denominators are positive by the same product estimate. The proof with an extra event uses this result only for its neighbors. ∎

For the small events the corresponding lower estimate is $p_B$ given avoidance of any other small events. Indeed $B$ precludes its overlapping small neighbors and is independent of the family on disjoint rows. Dividing by the probability of avoiding all those events can only increase the conditional probability. Consequently
$$
 \prod_{B\ \mathrm{small}}(1-x_B)\le R\le
 \prod_{B\ \mathrm{small}}(1-p_B).
$$
Here and below use the coins for $R$. By [the local estimate](#MATCH.LEM004),
$$
 \sum_{B\ \mathrm{small}}p_B=C+D,\qquad
 \sum_{B\ \mathrm{small}}(x_B-p_B)
 \le\mu\sum_{B\ \mathrm{small}} k_B 2^{k_B}p_B\ll C/L^2 .
$$
Since $\max x_B\le\mu$ we obtain $C+D\le-\log R\le C+D+O(C/L^2)$.

## MATCH.THM001 · The corrected price for all four lists

Under the [four list hypotheses](#MATCH.LEM003) the probability of a full matching is
$$
 \boxed{ U_*(E_X)=(1+O(L^{-2}))R
           \exp\left(-\tfrac12\sum_p\Lambda_p\right)\prod_p\Lambda_p .}
$$
The same relative accuracy holds with $R\prod b_p$ in place of the expression after the error factor. Even when $R$ is small the error is **relative**.

**Proof.** Let $W=\mathbf1_{\text{no small repeat}}2^{-h}$. Then $Y\le W$, with equality off the large bad events. Given small avoidance their union costs $O(L^{-2})$ by [relative avoidance](#MATCH.LEM005) and [the weighted sums](#MATCH.LEM004). Since averaging over the independent coins gives $W$, this proves $0\le R-\mathbb EY\ll R/L^2$. Likewise, writing $B$ again for the rows choosing shared primes,
$$
 \mathbb E\!\left[Y\sum_{p\in B}\sigma_p\right]
 \le\mathbb E\!\left[W\sum_{p\in B}\sigma_p\right]
 \le\frac{R}{1-\mu}\sum_p\rho_p\sigma_p\ll R/L^2
$$
by the one-row comparison and [the arithmetic bounds](#MATCH.LEM003). Apply [the two record bounds](#MATCH.LEM001).

The probability $a_p^*$ of any hit on row $p$ satisfies $0\le b_p-a_p^*\le\sigma_p^2/2$ by the pair bound on the shared requests. Thus replacing all $b_p$ by $a_p^*$ costs relative error $O(L^{-2})$. Within a single row the digits are independent. Inclusion and exclusion through triples gives
$$
 a_p^*=\Lambda_p-\tfrac12\left(\Lambda_p^2-\sum_\ell w_{p\ell}^2\right)+O(\Lambda_p^3).
$$
Summing squares on the progressions $2kp\pm1$ gives $O(1/X^2)$ per row. Hence $\sum_{p,\ell} w_{p\ell}^2/\Lambda_p\ll L^{-2}$ and $\sum_p\Lambda_p^2\ll L/X$. Taking logarithms proves the formula. ∎

On the three lists with no small shared edge, $R=1$ and the limiting price beyond the product of means is [half of $d$ in bits](#LATE.THM010). On the basic Fibonacci list it is
$$
 -\log_2\frac{U_*(E_X)}{\prod_p\Lambda_p}
 =\frac{\sum_p\Lambda_p}{2\log 2}+\frac{C+D}{\log 2}+O((1+C)/L^2)
 =1+\frac C{\log 2}+o(1+C).
$$
The product uses the actual means. Replacing the terms one by one by their leading equivalents can spoil this precision.

## MATCH.COR001 · When does the last bit suffice?

For the basic Fibonacci list the limiting factor $1/2$ relative to $\prod\Lambda_p$ holds **if and only if $C\to0$**. Indeed the exponential factor tends to $1/2$, and the bounds on $-\log R$ make $R\to1$ equivalent to this limit. It remains [open](#chart-ch25-243) whether the [arithmetic sum](#compatibility) has the required size.

A different question now becomes accessible. Given a successful address, [how many ways are there to name its witnesses](#orientations)?

## Discrepancy blowout chart for full matchings

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [Count once](#chart-match-record) | Finite rows | Independent prime digits | Probability | Retain occupied set and residues | Divide by $J$ |
| [Small edges](#chart-match-polynomial) | Simple graph | Independent row choices | Polynomial | Mark oriented cycles | Exact $Z(t)$ |
| [A triangle](#chart-match-triangle) | Three rows | Six prime digits | Probability | Count full matchings | $20231/1616615$ |
| [Shared weight](#chart-match-weight) | Four lists | Actual means | Reciprocal sum | Retain shared primes | $\sum\sigma_p\ll L^{-1}$ |
| [Local cost](#chart-match-local) | One row | Independent choices | Weighted probability | Include every cycle through it | $O(L^{-2})$ |
| [Avoidance](#chart-match-avoid) | Small graph | Avoid other events | Probability | Weighted local bound | $C+D\le-\log R\le C+D+O(C/L^2)$ |
| [Relative price](#chart-match-price) | Four lists | Product of actual means | Relative error | Correct by $R$ and row exponential | $O(L^{-2})$ |
| [Last bit](#chart-match-bit) | Basic Fibonacci | Same product | Bits | Test a limit of one | Equivalent to $C\to0$ |
