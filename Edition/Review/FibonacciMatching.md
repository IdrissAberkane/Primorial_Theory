# Does a shared prime change the cost of a full matching?

This is an independent check of the [unfiltered Fibonacci proposal](TariffTransforms.md#working-candidate-for-independent-review--unfiltered-fibonacci). It concerns [the matching in (208)](../../Chapters/CH25.md#CH25.THM021), for the basic Fibonacci list with the original law or [the fixed conditioning in (215)](../../Chapters/CH25.md#CH25.THM022). The same analysis includes [the three lists in (217b)](../Inserts/CH25.THM022.md#LATE.THM010). We keep the actual means in every product. The price at the physical origin is a separate question.

## Conclusion

Write $L=\log X$ and $m=m_X\sim X/L$. Let $\Lambda_p$ be the sum of the actual request weights on row $p$, $X<p\le2X$ prime. The two small-cycle quantities $C,D$ and the correction $R$ will be defined below. Then
$$
 \boxed{ U_*(E_X)=(1+O(L^{-2}))R
 \prod_p b_p
 =(1+O(L^{-2}))R\exp\left(-\tfrac12\sum_p\Lambda_p\right)\prod_p\Lambda_p .}
$$
In the second comparison the same relative accuracy holds on replacing the exponential times the product of means by the product of single-row hit probabilities. We have
$$
 C+D\le-\log R\le C+D+O(C/L^2),\qquad D\ll C\log L/L .
$$
Here $R>0$ for large $X$ and the constants are uniform in the allowed conditioning. The sign of $\log R$ is fixed. A repeated choice costs probability even when the requests on that clock disagree. A cycle of three or more choices costs probability only when each edge agrees.

For the basic Fibonacci list, $\sum_p\Lambda_p\to 2\log 2$, so the correction in bits over the product of actual means is
$$
 \frac{\sum_p\Lambda_p}{2\log 2}+\frac{C+D}{\log 2}
 +O((1+C)/L^2)
 =1+\frac C{\log 2}+o(1+C).
$$
No rate for the convergence of the first term to one is needed or claimed. A limiting factor $1/2$ therefore holds exactly when $C\to0$. That last limit remains undecided. On either Mersenne list and on filtered Fibonacci the small shared graph is empty, hence $R=1$.

## Choose a private witness first

An original trial prime $\ell$ on two or more lists is shared, even if some requests subsequently become unavailable. Otherwise it is private. All sets are fixed before sampling. Write $w_{p\ell}$ for the probability of the request of row $p$ at $\ell$, zero when it is absent or excluded. For permitted requests this is $(\ell-b_\ell)^{-1}$ with $0\le b_\ell\le m$ excluded residues. In this expression $b_\ell$ refers to a prime coordinate. To avoid confusion, the symbol $b_p$ below always refers to a row. Define
$$
 a_p^0=1-\prod_{\ell\ {\rm private}}(1-w_{p\ell}),\qquad
 \sigma_p=\sum_{\ell\ {\rm shared}}w_{p\ell},\qquad
 b_p=a_p^0+(1-a_p^0)\sigma_p .
$$
The exact single-row hit probability is $a_p^*=1-\prod_\ell(1-w_{p\ell})$. By [the leading estimate](../../Chapters/CH25.md#CH25.THM020) and [the disjoint private lists](../../Chapters/CH25.md#CH25.LEM028), even after allowed exclusions, $\Lambda_p\sim d\log p/p$ and $a_p^0\sim a_p^*\sim b_p\sim\Lambda_p$ uniformly, with $d=2$ for basic Fibonacci. This uses the private lists after discarding all possible off-list collisions, and the upper bound $w_{p\ell}\le(1+O(1/L))/\ell$. In particular the row normalizations are positive for large $X$. Partial summation over the prime rows gives $\sum_p\Lambda_p\to d\log 2$.

Use independent auxiliary choices on the rows. Choose the private option with probability $a_p^0/b_p$ and a shared prime with probability
$$
 \pi_{p\ell}=(1-a_p^0)w_{p\ell}/b_p .
$$
Their total shared probability on row $p$ is $\rho_p=(1-a_p^0)\sigma_p/b_p$. The actual CRT experiment instead samples independent prime coordinates. A shared prime has just one residue in any actual outcome.

## Count an occupied set once

Write $I$ for the rows choosing shared options. The required private pattern is a private hit precisely off $I$. If a matching exists, every row with a private hit may be moved to one of its private witnesses without harming any other row. Hence on this pattern we need only match $I$ with shared primes.

For an injective auxiliary assignment of these rows, record the set $T$ of chosen shared primes and the prescribed residue $u_\ell$ at each. Let $J$ count all bijections from $I$ to $T$ that ask for these same residues. The rows, the set and the residues are all held fixed in this count. Let $Y=1/J$ on injective assignments and $Y=0$ otherwise. On the empty assignment $J=1$.

Every assignment yielding the same record $(I,T,u)$ has exactly the same probability. Multiplied by $\prod b_p$ this is the probability of the indicated private pattern and the specified shared coordinates, since the latter have distinct prime names. Dividing by $J$ therefore counts this event exactly once. Summing over the records gives an upper bound because a configuration can have several usable sets $T$.

To obtain disjoint events, also forbid hits **on $I$** at every unused shared coordinate. Hits on private-covered rows are harmless. Now $T$ is exactly the set of occupied shared primes serving at least one row of $I$, which the actual configuration determines uniquely. Conditional on the specified coordinates and private pattern, the unused shared coordinates retain their original laws. By a union bound the additional requirement loses at most $\sum_{p\in I}\sigma_p$ of each record. Thus
$$
 0\le \mathbb EY-\frac{U_*(E_X)}{\prod b_p}
 \le \mathbb E\!\left[Y\sum_{p\in I}\sigma_p\right].
$$
Forbidding unused hits anywhere would instead give the weaker relative bound $\sum_p\sigma_p$. The sharper comparison uses the probability of a row belonging to $I$ under the weighted law.

## What survives a change of assignment?

Call a prime small if $\ell<X^2$. Two equal signs on rows $p,r$ require $\ell\equiv\pm1\bmod 2pr$, impossible for a small shared prime. A small shared prime thus has exactly two original owners and opposite signs. At most one exists per pair, since the two opposite-sign representatives in $(0,2pr)$ sum to $2pr$. The filtered Fibonacci rules fix the sign from $\ell\bmod5$, and the Mersenne rules use only the positive sign.

For any injective choice draw an arrow $p\to r$ on its chosen prime if $r\ne p$ would ask for the same residue there. A second bijection permutes the assigned primes. Its nontrivial cycles are exactly a collection of vertex-disjoint directed cycles on these arrows. Conversely each such collection gives one bijection by moving each chosen prime to the indicated row, leaving the other rows fixed. Every vertex of a cycle must itself have chosen a shared prime. Thus allowing arrows to private-covered rows causes no spurious cycle. A large prime can send several arrows from one row and different cycles can overlap, so the number $J$ need not be a power of two.

For the small graph only, draw an edge on each small shared prime joining its two rows. A row choosing such a prime points to its other owner **regardless of the requested residue**. Each vertex has at most one outgoing small arrow. A two-cycle means a repeated prime and invalidates the assignment. A cycle of length at least three offers an alternative assignment only if the two endpoint requests agree on every edge. Count these latter cycles up to rotation, with orientation retained, and call their number $h$. Put
$$
 Z=\mathbf 1_{\rm no\ small\ repeat}\,2^{-h},\qquad R=\mathbb E Z .
$$
All the selected small cycles are disjoint because each vertex points at most once. Thus $Y\le Z$, and equality holds in the absence of a large repeat and a compatible directed cycle containing a large arrow. For a small compatible cycle, both orientations have equal auxiliary probability. Indeed $\pi_{p\ell}$ factors into a row factor and the allowed weight $1/(\ell-b_\ell)$, common to the endpoints. Every orientation uses each row and prime once. The two orientations are exchangeable conditional on the cycle being present in one of them and on the outside choices.

Give a small edge $\ell$ between $p,r$ the weight $d_{pr}=\sqrt{\pi_{p\ell}\pi_{r\ell}}$. If either option is excluded the weight is zero. Define
$$
 C=\sum_{\{p,r\}}d_{pr}^2,\qquad
 D=\sum_{\gamma}\prod_{\{p,r\}\in\gamma}d_{pr},
$$
where $\gamma$ runs over unoriented simple cycles of length at least three with agreement on all edges. Define small bad events to be repeats and the compatible directed small cycles of length at least three, the latter only on heads of a separate independent fair coin per possible directed cycle. Avoiding these events has probability $R$. Two different small bad events sharing a vertex are incompatible, including the two orientations of a cycle. Events on disjoint vertex sets are jointly independent. Grouping the two orientations cancels the half from the coin. Inclusion and exclusion therefore gives the exact finite polynomial
$$
 R=\sum_{\mathcal F}(-1)^{\#\mathcal F}\prod_{B\in\mathcal F}v(B),
$$
where $\mathcal F$ ranges over vertex-disjoint families of single edges and compatible unoriented cycles. The weights $v(B)$ are the respective summands of $C,D$. This argument permits empty graphs and isolated rows.

## Bounds from the arithmetic lists

We need the following uniform estimates,
$$
 \max_p\rho_p\ll\frac{\log L}{L},\qquad
 \sum_p\rho_p\ll m/L,\qquad
 \sum_p\rho_p\sigma_p\ll\sum_p\sigma_p^2/\Lambda_p\ll L^{-2}.
$$
Here are details including the short end of the lists.

1. For the shared primes at least $X^2$, fix two rows. There are at most four progressions $a+2pr t$, $1\le a\le2pr$. The term $t=0$ costs at most $1/X^2$ if included. On $J\le t<2J$ with dyadic $J\ge1$, the [cap-one interval bound](../../Chapters/CH25.md#CH25.LEM002) through $J^{1/(2B(1))}$ gives $O(J/\log(2J))$ prime values. The primes dividing $2pr$ can be omitted at bounded product cost, and small $J$ can be counted directly. Each reciprocal is at most $1/(2pr J)$. The largest trial is $\exp(O(X))$, so summing costs $O(L/X^2)$ per pair, hence $O(1/X)$ per row.
2. On $X^{3/2}\le\ell<X^2$ use [the shell bound (203)](../../Chapters/CH25.md#CH25.LEM027). The shell parameters are between constant multiples of $\sqrt X$ and $X$. Summing $1/(1+j)$ over the dyadic indices $j$ in this range is bounded, so the cost is again $O(1/X)$ per row. The same bound on all smaller trials without the sharing restriction gives $O(\log L/X)$ per row.
3. For $\ell<X^{3/2}$ use sharing. Write $\ell=2kp+1=2jr-1$. Then $jr-kp=1$, so $\gcd(k,j)=1$. On a dyadic block $K\le k<2K$ we have $j\asymp K$ and $K\le\sqrt X$. For fixed $k,j$ write $p=p_0+jt$, $r=r_0+kt$ and enclose the parameter interval in one of length $N\asymp X/K$. Outside primes $\nu\mid6kj$ the three prime conditions forbid three distinct roots, corresponding to $kp=0,-1,-1/2\bmod \nu$. Apply the same interval lemma with cap three through $N^{1/(2B(3))}$, at which none of $p,r,\ell$ can be among the sieving primes. Mertens' estimate and $1-3/\nu\le(1-1/\nu)^3$ give at most
$$
 \ll\frac{X}{K L^3}g(6kj),\qquad
 g(n)=\prod_{\nu\mid n,\ \nu\ \rm prime}(1-1/\nu)^{-3}
$$
triples. Uniformly $\sum_{n\le y}g(n)\ll y$. Indeed expand over squarefree divisors using $g(\nu)-1=O(1/\nu)$ and bound the mean by $\prod_\nu(1+(g(\nu)-1)/\nu)<\infty$. Since $g(6kj)\le g(6)g(k)g(j)$, summing over $k,j$ and weighting by $1/\ell\ll1/(KX)$ costs $O(L^{-3})$ per dyadic block. These very small shared primes therefore have **total** reciprocal weight $O(L^{-2})$ over all rows. Under (215) all upper bounds increase by at most a bounded factor.

Write $\sigma_p=u_p+v_p$ for the very small part and the rest. We just proved $\sum u_p\ll L^{-2}$, $\max u_p\ll\log L/X$ and $\max v_p\ll1/X$. Thus $\sum\sigma_p\ll1/L$, and
$$
 \sum_p\sigma_p^2/\Lambda_p
 \ll (X/L)\left((\max u_p)\sum_pu_p+m/X^2\right)\ll L^{-2}.
$$
The three asserted estimates follow from $\rho_p\ll\sigma_p/\Lambda_p$.

This also checks the candidate's arithmetic upper bound $C\ll X/L^5$. In the third calculation replace $1/\ell$ by the bound $O(1/(K^2L^2))$ for each repeat probability. This gives $O(X/(K L^5))$ per dyadic block. For $\ell\ge X^{3/2}$ a repeat has one factor $O(1/(\sqrt X L))$ and the other factors sum to $O(m/L)$ by the preceding estimates. This contribution is smaller. There is no lower bound of comparable size here.

## Cycles involving a large prime

Let $A=S+H$ be the zero-diagonal matrix of probabilities of compatible arrows in the auxiliary row law. Here $S$ uses small primes and $H$ large primes. For $p\ne r$ a large prime contributing to $H_{pr}$ divides the nonzero integer $rN_p-pN_r$ of [equation (213)](../../Chapters/CH25.md#CH25.LEM028). There are $O(X)$ possibilities by its logarithmic size. The reciprocal sum of the earliest $O(X)$ terms at or above $X^2$ in the four progressions modulo $2pr$ is $O(L/X^2)$ even without primality. Thus $H_{pr}\ll1/X$. The total probability sum of pair repeats on large primes is $O(L^{-4})$, since each pair contributes at most
$$
 O((X/L)^2)\sum_{\ell\ge X^2\ {\rm common}}\ell^{-2}
 \ll (X/L)^2X^{-4}.
$$
The last estimate follows by the same progressions, including a possible first term.

Each small choice sends at most one arrow. A compatible arrow between two rows can be reversed with comparable probability, since both requests have the same phase and $b_p\asymp L/X$ while $a_p^0=o(1)$. Uniqueness per pair gives $\|S\|_F^2\ll C$. The maximum row and column sums of $A$ are $O(\log L/L)$ by the bounds on $\rho_p$ and $H$. Its total sum is $O(m/L)$. Define $\eta$ as the larger of the maximum row and column sums. The Euclidean operator norm of $A$ is at most $\eta$ by Cauchy applied in each row with its entries as weights. The same holds for $S$. Every row and column of $A$ has Euclidean norm $O(1/L)$. Indeed for the small choices sum the squares of the bounds $O(1/(kL))$ on the two signed progressions, then use comparability for columns. For $H$ use $\sqrt m/X\ll1/L$.

On a simple directed cycle the participating rows are distinct, so the probability is a product of arrow probabilities. Summing the probabilities on all-small compatible cycles of length $k\ge3$ is bounded by
$$
 \operatorname{tr}(S^k)\le\|S\|_F^2\eta^{k-2}\ll C\eta^{k-2}
$$
by matrix Cauchy. Summing with factors $k2^k$ proves $D\ll C\log L/L$ and gives that bound even after weighting the corresponding bad events by $k2^k$.

For a simple cycle of length $k\ge2$ with at least one large arrow, mark one such arrow and start there. A sum of probabilities over these cycles is at most
$$
 \operatorname{tr}(H A^{k-1})
 \ll X^{-1}\sum_{p,r}(A^{k-1})_{pr}
 \ll (m/(XL))\eta^{k-2}.
$$
Expanding the product of matrices allows extra walks and multiple marks, which only enlarge the bound. The sum even with factors $2^k$ is $O(1/L^2)$. This calculation allows several different target rows at one large coordinate without assuming their simultaneous answers independent.

## Relative avoidance

Use all the small bad events already defined. Add each large repeat and each compatible directed simple cycle with at least one large arrow as large bad events. One can split each cycle event according to the particular prime chosen at each source. Its vertices are the rows whose choices it uses. Events avoiding a given row set are jointly independent of the choices on that set. All extra coins are separate, and each occurs only in its own event. For an event $B$ set $k_B$ equal to its number of vertices, $p_B$ to its probability, and
$$
 \mu=\max_i\sum_{B\ni i} 2^{k_B}p_B .
$$
Small repeats through any row cost $O(1/L^2)$ by comparability when both options are available and the sum of the squared bounds $O(1/(kL)^2)$. For different allowed phases their weights at the same prime remain equal under (215). If either is excluded there is no repeat. Large repeats cost even less globally. All compatible cycles through row $i$ contribute at most $\sum_{k\ge2}2^k(A^k)_{ii}$. The first row and final column have Euclidean norm $O(1/L)$ each, and every intervening factor costs at most $\eta$. Therefore $\mu\ll L^{-2}$.

For $\mu\le1/2$ put $x_B=p_B/(1-\mu)^{k_B}$. Then $x_B\le2^{k_B}p_B$, and the product of $1-x_D$ over all other events sharing at least one row with $B$ is at least $(1-\mu)^{k_B}$. Indeed each row contributes a product at least one minus the sum of the corresponding $x_D$, and allowing duplicated factors only lowers the product.

Condition on avoiding any subfamily of the other events. Then the probability of $B$ is at most $x_B$. Prove this by induction on the size of that subfamily. First avoid its events on disjoint rows, which leaves $p_B$ unchanged. Imposing avoidance of the neighbors can only reduce the joint numerator. The conditional denominator for avoiding these neighbors is at least their product of $1-x_D$, by the induction hypothesis applied successively. These lower bounds are positive, justifying the conditioning throughout. This proof also bounds the conditional probability of an additional event on a single row by its unconditional probability divided by $1-\mu$ when it depends only on that row's choice.

Avoidance of the small bad events has probability $R$. Given this avoidance the probability of any large bad event is at most $\sum_{B\ {\rm large}}x_B\ll L^{-2}$. Since $Y=Z$ outside the large bad events and $Z$ is the conditional probability of small success given the row choices,
$$
 0\le R-\mathbb EY\le O(R/L^2).
$$
The single-row extension of the same induction gives
$$
 \mathbb E\!\left[Y\sum_{p\in I}\sigma_p\right]
 \le\mathbb E\!\left[Z\sum_{p\in I}\sigma_p\right]
 \le\frac{R}{1-\mu}\sum_p\rho_p\sigma_p\ll R/L^2 .
$$
Consequently the multiplicative comparison with $R\prod b_p$ holds even for very small $R$.

For the logarithmic comparison, adding small bad events one at a time gives $R\ge\prod_{B\ {\rm small}}(1-x_B)$. Conversely a small bad event has conditional probability at least $p_B$ given avoidance of preceding small bad events. It excludes all overlapping small neighbors, and the collection on disjoint rows is independent of it. Thus $R\le\prod_{B\ {\rm small}}(1-p_B)$. The corresponding sum of probabilities is $C+D$. Since $\max x_B\le\mu$ and
$$
 \sum_{B\ {\rm small}}(x_B-p_B)
 \le\mu\sum_{B\ {\rm small}} k_B 2^{k_B}p_B
 \ll\mu C
$$
by $1-(1-\mu)^k\le k\mu$ and the cycle estimates, taking logs gives the stated bounds on $-\log R$.

## Restore the single-row means

On each row the private and shared clocks are disjoint, and the shared requests use distinct primes. The first two union bounds give $0\le b_p-a_p^*\le\sigma_p^2/2$. Therefore replacing the product of $b_p$ by the product of $a_p^*$ has relative cost $O(L^{-2})$. Within a single row the first three inclusion and exclusion sums give
$$
 a_p^*=\Lambda_p-\tfrac12\left(\Lambda_p^2-\sum_\ell w_{p\ell}^2\right)+O(\Lambda_p^3).
$$
The sum of squares is $O(1/X^2)$ on each row by the complete series on $\ell=2kp\pm1$ even before testing primality. Thus $\sum_{p,\ell} w_{p\ell}^2/\Lambda_p\ll L^{-2}$ and $\sum_p\Lambda_p^2\ll L/X$. Taking logarithms proves the second relative comparison. The observations about the limiting correction follow by the prime sum at the beginning of the proof.

## Finite verification

Run `python3 -B Edition/Checks/fibonacci_matching.py` from the repository root. The [exact experiment](../Checks/fibonacci_matching.py) enumerates CRT outcomes grouped by hit sets at each prime, tracking all attainable subsets of matched rows. Separately it enumerates auxiliary choices, verifies that each record appears $J$ times, compares the count of bijections with disjoint cycles, compares the two clean-event bounds and computes the signed small-cycle polynomial. When the finite $\mu$ for the small family is at most $1/2$ the rational lower bound and conditional one-row test are also checked.

* With private primes $5,7,11$ and three compatible edges at $13,17,19$ the actual probability is $20231/1616615$ and $R\prod b_p=1223/95095$. Two oriented assignments give the same record, each with $J=2$. This uses a constructed graph, independent of the question of actual compatible Fibonacci cycles.
* The 108 variants change presence, phases, exclusions and the large-prime threshold on this triangle. Other tests include two disjoint triangles and two shared primes, each on all three lists. Their arrows can overlap. The restricted two-row experiments reproduce [the count in (209)](../../Chapters/CH25.md#CH25.THM021) and [the count in (217)](../../Chapters/CH25.md#CH25.THM022).
* For $X=40,80,160,320$ the basic Fibonacci lists have respectively $7,9,47,112$ small shared primes. The direct prime scan and the signed progressions agree and no pair on these four finite grids has identical phases. The determinant test agrees with every direct phase comparison. The computation neither rules out compatible phases on other grids nor decides whether $C\to0$.

## A further bound on compatible cycles

The [integer obstruction in the arithmetic review](FibonacciWeight.md#a-power-saving-when-the-two-requests-agree) gives an additional saving for the cost $D$. I independently checked its nonvanishing argument. In the split case the real roots on the second side have one common square strictly between four and five for $j>1$. The proposed proportionality to a root on the first side forces all conjugates to be real, which would make that square an integer. Here $j=1$ is impossible since $r=kp+1<2p$ forces $k=1$ and then $r$ is even. The nonsplit case would give a real root on the side where $T_{2k}=-3$, also impossible. These tests are on **equal** requests only.

For the compatible small matrix $S$ the result is
$$
 \boxed{D\ll X^{2/3}/L^6.}
$$
This strengthens the absolute upper scale obtained by simply inserting the compatible repeat bound into $D\ll C\log L/L$. It need not improve the estimate in terms of the actual $C$.

Indeed set $K_0=X^{1/3}/L$, $F_0=X^{1/3}/L^2$. Split $S$ into matrices $S_a$ according to $K\le k<2K$ for $K=2^aK_0$ and integers $a$. Assign both orientations to the band of the positive multiplier $k$ in $\ell=2kp+1=2jr-1$. We have
$$
 \|S_a\|_F\ll F_0\min(2^a,2^{-a/2}).
$$
For $a<0$, the nonzero integer products bound the number of compatible triples per multiplier pair by $O(K^2\log(2K)/L)$. There are $O(K^2)$ pairs and each compatible directed probability squared is $O(1/(K^2L^2))$. For $a\ge0$ use [the uniform band bound](FibonacciWeight.md#a-weighted-count-with-a-uniform-tail), giving total squared mass $O(X/(K L^5))$. Constant-factor changes of dyadic endpoints are harmless by covering with two neighboring bands.

The sum $S_0'$ of bands with $K<X^{1/4}$ has Frobenius norm $O(X^{1/4}/L)$ by summing the first geometric tail. On **each one** of the remaining bands the operator norm is $O(1/L^2)$. In fact $j\asymp k\asymp K$ throughout, so at either endpoint the incident primes lie on a bounded number of shells from [equation (203)](../../Chapters/CH25.md#CH25.LEM027). Each shell now costs $O(1/(XL))$ in reciprocal weight. The normalization of the choices multiplies this by $O(X/L)$ and reversibility up to bounded ratios gives the column bound as well.

Every term of $S^2$ involving a small band can be grouped into $S_0'S+(S-S_0')S_0'$. Their combined Frobenius norm is $O(X^{1/4}/L)=o(F_0/L^2)$ by the bounded operator norms. On the remaining bands,
$$
 \sum_{a,b}\|S_aS_b\|_F
 \ll L^{-2}\sum_{a,b}\min(\|S_a\|_F,\|S_b\|_F)
 \ll F_0/L^2.
$$
The final sum converges at this scale since the minimum is at most the geometric mean and the square roots of the two geometric tails are summable. We obtain $\|S^2\|_F\ll F_0/L^2$. Thus for $t\ge3$,
$$
 \operatorname{tr}(S^t)\le\|S^2\|_F\,\|S\|_F\,\eta^{t-3}
 \ll (F_0^2/L^2)\eta^{t-3}.
$$
Summing even with factors $t2^t$ proves the claim. The argument does not force any eligible cycle to exist.
