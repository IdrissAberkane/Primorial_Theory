# Physical zero · Independent review and candidates for the next pass

This audit checks [the two proposals](PhysicalPrefix.md) against the frozen populations and the actual strike order. The sharper variants and the factor experiment below need a second reading before registration. All constants here use natural logarithms. A phase reads a different column in an existing histogram. It never restores a lost centre.

## Which candidates need new names?

Keep the original $\alpha=100/427$ in [Alignment](../Chapters/Alignment.md) and [Reuse](../Chapters/Reuse.md). This preserves the meaning of the first replacement, the plotted curve and the empirical grid. Write
$$
 b_0=15/64,\quad b=b_0+2^{-21},\quad d=b_0+3\cdot2^{-22},\quad e=d+2^{-26}.
$$
The proposed inner exponent $b+2^{-23}$ and outer exponent $d$ work. One can even take $d$ as the inner exponent and $e$ as the outer exponent. The argument of [SCAN.THM003](../Chapters/Scans.md#SCAN.THM003) at either $s=d,e$ loses at most
$$
 3.36 b_0(s-b_0)/.179^2+o(1)
$$
in units of $J V(J^{b_0})$. The coefficients are $590625/33597423616<.0000176$ and $9646875/537558777856<.00001795$ respectively. In both cases $4.27\cdot.179=.76433<1-s$. Thus the $1.680$ upper allowance at 4.27 applies on every struck progression. The lower allowance at $64/15$ exceeds $.000018$ by [PAIR.PROP001](../Chapters/Prices.md#PAIR.PROP001). In particular $>.00000005$ of the earlier reference remains through $J^e$, uniformly at large lengths. The argument counts actual sites for every placement.

In [ALIGN.THM002](../Chapters/Alignment.md#ALIGN.THM002) apply the bad-start argument directly to passage through $J^e$. The only moduli requiring coprimality with $R$ are supported on primes through $J^{\varepsilon/48}$, below $H^\alpha$. No disjointness of the entire early list from $R$ is needed. The exception count on either side is $O_\varepsilon(H\sigma/J^{1-\varepsilon})$. Its dyadic sum is $o(H/L^5)$ once $(4+\delta)(1-\varepsilon)>4$. The same proof works on the offset intervals in [REUSE.LEM001](../Chapters/Reuse.md#REUSE.LEM001). All these sites also pass through $J^\alpha$.

The maximal-function estimate bounds all prime names at distance at most $J^d$ by $O(J^d\log L)$ outside $o(N)$ anchors. Of these only primes above $J^e$ can strike the retained sites, so they remove at most
$$
 O(J^d\log L\,(J^{1-e}+1))=o(J/\log^2 J).
$$
Indeed $\log L\le\log J/(4+\delta)$ and $e>d$. Even another $J^d$ names cannot finish the job. The neighbourhood argument just omits the inner names. One can therefore put $\gamma=d-\alpha$ in both results. A void requires these replacements. The count alone gives no disjointness at adjacent scales.

### Moving cutoffs and one population

For clarity denote the global exponent by $a$ and the local one by $u$. If $\alpha\le u\le a<e$, choose fixed $\eta\in(0,.1)$ with $a/(1-\eta)<e$. On $H^{1-\eta}\le J\le H/(2L^6)$ one has
$$
 J^u\le H^a\le J^e .
$$
Each side leaves $\gg J/L^2$ sites through $H^a$. At each $q\in R$ a prescribed root has progression length $J/q+O(1)\gg H^{.39}$. A small fixed power of $H$ among the early tests leaves $O(J/(q L^2))$ sites there by [CH25.LEM002](../../Chapters/CH25.md). Thus $R$ costs only $O(J/L^3)$ in every interval. This proves the claimed supply in the single population $D$ of [REUSE.THM003–004](../Chapters/Reuse.md#REUSE.THM003). For a larger global exponent below $1/4$ this proof can still use a common lower cutoff such as $H^b$ if $u\le b$. It only guarantees names above that lower cutoff. The one-prime-endpoint estimate in the whole window does not give the same estimate in each short interval.

The degree filter of [REUSE.THM005](../Chapters/Reuse.md#REUSE.THM005) requires $1/4-\epsilon>\max(a,u)$ for these inclusions. With sufficiently small fixed $\epsilon$ its size proof still works and every twin is retained. The shell in [ZERO.COR002](../Chapters/Zero.md#ZERO.COR002) has length comparable to $H$ and is clipped to the actual window. Its conclusion needs the reciprocal budget on the history. It cannot replace a lower estimate simultaneous on the smaller dyadic intervals. Every history preserves the unnormalized sum $3T$ in [ZERO.THM001](../Chapters/Zero.md#ZERO.THM001) since each removed row contributes zero. Strict excess remains open at unbounded cutoffs.

## Where the terminal charge can occur

Use $X=z^2$, $l=\log z$, $L=2l$, $\ell=1+\log L$ and the sites $v=6k$ of [the physical grid](../Chapters/Static.md). Retain the split $x=\max(w,\lfloor z^{200/427}\rfloor)$, the inclusive stop $Q$ and the paired population $U$ just after that stop. Assume on the specified sequence that $\liminf UL^4/(X\ell)\ge p_0>0$. This already rules out every sufficiently late crossing on the sequence since then $U<g(Q)\le g(x)=o(X\ell/L^4)$. Hence $U=T_z$ eventually here. A result under this assumption does not exclude a physical void independently.

At each $x<q\le Q$ use any subset $B_q$ of one selected paired class before the strike, counted without duplication. Use $R_q$ before the test even for incidences remaining afterwards. Write $E_B=\sum |B_q|/R_q$ and let $\mathcal Q$ be the selected primes. The rank and height argument proposed in [the prefix review](PhysicalPrefix.md) is valid. These are the key checks.

1. In reverse exit order the price at rank $j$ is at most $1/\max(j,U)$ even if that site leaves on this very test. The square sum is $\le2/U$. The individual weight cost of an integer root is at most $H^{-1}\sum_{x<q\le z}q/\log q=O(l^{-2})$ by the stop. This allows $o(l^3)$ roots.
2. Before $z^\theta$ for fixed $200/427<\theta<1$ the squared degrees sum to $O_\theta(H/l^2)$. Distinct primes impose four progressions with lengths $\gg z^{2-2\theta}$, and their sites passed the physical tests through $x$. Apply [CH25.LEM002](../../Chapters/CH25.md) through a small fixed power of $z$ below $x$. The diagonal uses [STOP.LEM001](../Chapters/Static.md#STOP.LEM001). Cauchy bounds this price by $O_\theta(l/\sqrt{\ell})=o(l)$.
3. For nonroots above $z^\theta$ the degree is bounded by $\log\mathcal H_X(P)/(\theta l)$ for a common nonzero integer polynomial vanishing modulo each incidence prime at its site. Use [TERM.LEM002](../Chapters/Terminal.md#TERM.LEM002) on these ranks and let $\theta$ increase to one after the upper limit. With $\lambda=\limsup\log\mathcal H_X(P)/l^2$, $A=512C_2/p_0$, the bound on $\limsup E_B/l$ is $\Phi_A(\lambda)$ as defined in the proposal. The constant uses $H\sim X/6$ and $L^4=16l^4$. At $\lambda=1/64$ the strict quarter follows for $p_0>2^{21}e^{-14}C_2$ if the polynomial covers the entire required selection. An address $r$ costs at most $2\log(1+X+|r|)$ via $(v-r)^2-1$.
4. To bound $\Xi_z$, either include all $e_q$ extra places after their own test and apply [TERM.LEM001](../Chapters/Terminal.md#TERM.LEM001) with $\log(R/U)=O(\log l)$, or take all paired incidences at a paired maximizing phase before each test. A selection of terminal incidences alone bounds only that selection. For signed or clipped readings take all pretest paired incidences at the chosen direction. The total negative part is $O(1)$ by the early signed estimate and the late individual estimate. For a list of directions use the product polynomial in the proposal. Under $\sum_j\log(1+X+|t_j|)=o(l^2)$ even adaptive choices from that list contribute $o(l)$. In [SHIFT.THM001](../Chapters/Shifts.md#SHIFT.THM001), one available partition into $o(l)$ blocks with polynomial-size directions suffices. Apply the estimate to its blockwise choices. The optimal disjoint price is bounded above by $\Xi_z+O(1)$ by testing any common permitted direction and using the negative-part bound. No claim follows for a direction chosen from exponentially many values at each prime without controlling the joint height.

### Keeping both prime weights

One may sharpen the support estimate. Put $i(q)=\lfloor\log(z/q)\rfloor$, $c_i=l\sum_{q\in\mathcal Q:i(q)=i}1/q$ and
$$
 K_z=\frac{l^2}{\ell}
 \sum_{\substack{q,r\in\mathcal Q\\q\ne r}}
 \frac1{qr(1+i(q)+i(r))^2}.
$$
The squared degrees sum to at most $(384C_2 K_z+o(1))H\ell/l^2$. Indeed in [STOP.COR001](../Chapters/Static.md#STOP.COR001) the diagonal, the bounded $i+j$ and the range $i+j>\eta l-2$ still cost $O_\eta(H/l^2)$ for fixed lower cutoff. On the other pairs $\log(z/q)+\log(z/r)\in[i+j,i+j+2)$ so replacing it by $1+i+j$ incurs relative error $O(1/(i+j))$. Take the lower cutoff arbitrarily large. Both actual reciprocal weights may be kept throughout the estimate. The following comparison gives $K_z=O(1)$, justifying passage to the leading coefficient.

By $2c_ic_j\le c_i^2+c_j^2$ and $\sum_{j\ge0}(1+i+j)^{-2}\le(1+i)^{-1}+(1+i)^{-2}$,
$$
 K_z\le\frac1\ell\sum_i\frac{c_i^2}{1+i}+o(1)
 \le\underbrace{\frac1\ell\sum_i\frac{c_i}{1+i}}_{\nu_z}+o(1)
 \le\frac1\ell\sum_{\substack{i\ge1\\c_i>0}}\frac1i+o(1)\le1+o(1).
$$
Indeed $c_i=O(1)$ throughout and $c_i\le(1+o(1))/(1-\eta)$ for $i\le\eta l$ by prime counting. The complementary harmonic sum contributes $O_\eta(1/\ell)$. Let $\eta$ decrease to zero. Thus in the envelope one may use $A\limsup K_z$, interpreting $\Phi_0$ as zero even without a height bound. This implies the proposed $\nu_z$ bound and is stronger on bands of fractional density.

If $E_B\ge(c-o(1))l$ with $c>0$, pass to a subsequence realizing the lower limit of $K_z$. The unrestricted envelope gives $K_z\ge\kappa-o(1)$ with $\kappa=c^2p_0/(2048C_2)$. Thus $o(\log l)$ dyadic groups in $\log(z/q)$ cannot suffice. For $0<\delta<\kappa$ let $h=l^{1-\kappa+\delta}$. At most $ze^{-h}$ names would contribute $o(1)$ to $\nu_z$ above $ze^{-h/2}$ and at most $\kappa-\delta+o(1)$ below by the harmonic sum. This contradiction proves the proposed cardinality bound. These names represent selected readings, which need not be departures at zero.

## Candidate for a second reading · How far are actual factors from exchangeability at greater length?

This concerns a uniformly chosen member of a large factor family in [ZERO.LEM001](../Chapters/Zero.md#ZERO.LEM001). Put its factors in uniform random order. For singleton sites also include the cofactor above $p$ and toss a fair coin to order the two. For $r$ observed factors let $d_n$ be the infimum of total variation distances from their law to the first $r$ entries of an exchangeable list of length $n\ge r$. Allow repetitions in the comparison list. Write $d_\infty$ for a sequence of infinite length. This differs from repeated uniform prime queries to one hidden site, which already are infinitely exchangeable.

For the two factors of singletons,
$$
 d_n=1-\frac{\lfloor n^2/4\rfloor}{\binom n2},\qquad d_\infty=1/2.
$$
Every observed pair has exactly one value above $p$. At most $\lfloor n^2/4\rfloor$ unordered pairs of positions in any list straddle this cut. Exchangeability averages over those pairs. Conversely take the two actual factors, repeat each as equally often as possible and uniformly permute the result. Conditional on drawing one of each the observed law is recovered. For infinite length sample independently from their uniform empirical distribution. The same proof for the first two factors of a random triple at the cut $X^{1/3}$ gives only a lower bound. By [ZERO.THM003](../Chapters/Zero.md#ZERO.THM003) at $K=1$, all but $O(M/L^2)$ triples straddle the cut. The random pair straddles with probability $2/3-O_{c,\epsilon}(L^{-2})$ on any family of at least $cM$ triples. Its distance from infinitely exchangeable pair laws is at least $1/6-O_{c,\epsilon}(L^{-2})$.

For **all three factors** of such a triple family put
$$
 M_3(n)=\lfloor n/3\rfloor\lfloor(n+1)/3\rfloor\lfloor(n+2)/3\rfloor .
$$
Then uniformly over $n\ge3$ and the family,
$$
 d_n=1-\frac{M_3(n)}{\binom n3}+O_{c,\epsilon}(\log L/L),
 \qquad d_\infty=7/9+O_{c,\epsilon}(\log L/L).
$$
In particular the distance at length four tends to $1/2$. These assertions use no void assumption. They apply after every history leaving the indicated number of triples.

**A large event.** Call a triple good when its log product belongs to $[\log X-h,\log X]$ and every two log factors differ by more than $h$, with $h=\log L$. The tail estimate in the proof of ZERO.LEM001 gives probability $O_{c,\epsilon}(e^{-h})$ below the product cutoff. The two-factor bound there charges at most $C_{c,\epsilon}/(qr)$ to each ordered pair. For fixed $q$ the reciprocal sum of feasible $r$ with $|\log(q/r)|\le h$ is $O_\epsilon((h+1)/L)$ by summing unit log intervals using prime counting and $r> X^{1/4-\epsilon}$. The reciprocal sum over feasible $q$ is bounded. A union bound proves that the true probability of a good triple is $1-O_{c,\epsilon}(\log L/L)$.

**Counting good triples of positions.** Form a hypergraph on the positions of any list with the good triples as edges. It is cancellative. If two edges have the same pair, their two remaining log values differ by at most $h$. No edge can contain both of those positions. Repeated values pose no problem.

Here is an elementary count for any finite hypergraph with this property. Assign nonnegative integer multiplicities $m_i$ to vertices, of total $n$. The edge sum $F=\sum_{\{i,j,k\}}m_i m_j m_k$ is at most $M_3(n)$. Induct on $n$, starting at $n<3$. Choose a maximizer of $F$ with fewest positive coordinates. If $F=0$ we are done. Otherwise each pair of positive vertices must occur together on an edge supported by the positive coordinates. In the absence of such an edge the sum is linear under transfer between the two weights, so moving either way to a suitable endpoint contradicts maximality or minimal support. Each such pair occurs exactly once on the support by cancellation and the pair property applied to the two possible remaining vertices. Hence for support size $k$, each vertex belongs to $(k-1)/2$ supported edges and there are $k(k-1)/6$ edges. Thus $k=3$ or $k\ge7$.

For $k=3$ balance the multiplicities. For $k\ge7$ the sum of the $k$ losses from decrementing each positive coordinate separately is $\sum_{i<j}m_i m_j\le(k-1)n^2/(2k)$. The smallest loss is at most
$$
 \frac{(k-1)n^2}{2k^2}\le\frac{3n^2}{49}
 <\frac{(n-1)^2}{9}\le M_3(n)-M_3(n-1).
$$
The last comparison follows by the three residues of $n$ modulo three. Decrement that coordinate and apply induction. With all initial multiplicities one this bounds the number of good triples.

**Sharpness.** Averaging over triples of positions, any exchangeable list gives probability at most $M_3(n)/\binom n3$ for the event. For infinite sequences this is at most $2/9$ on taking $n$ to infinity. Conversely sample an actual triple, repeat its values in balanced multiplicities and shuffle. Conditional on drawing three distinct values the first three entries have exactly the actual law, since that probability is identical for every sampled triple. Its value is $M_3(n)/\binom n3$. For infinite length use independent draws from the sampled triple's uniform empirical distribution. The corresponding probability is $6/27$. These constructions give the matching upper bounds on distance without any representation theorem.

**A small physical test.** At $p=97$, $\epsilon=.01$, $R=P=\varnothing$, take just the filtered triples with $4X/5\le m\le X$ and every larger factor more than $5/4$ times the smaller. These five triples in increasing order are
$$
 (11,17,43),\ (11,23,31),\ (13,17,41),\ (13,19,37),\ (13,23,29).
$$
With $h=\log(5/4)$ the good event has probability one on this chosen family. Both distance formulas for triples are exact here, without the asymptotic error. This example does not assert a large-family hypothesis at finite $p$.

## Finite checks

[The independent calculation](../Checks/physical_audit.py) uses integers and rational arithmetic. It checks the nine original entry splits and the two proposed replacement bands separately. At $z=43$ the actual paired and individual tests are run at zero. Among the 1,024 lists choosing either $0$ or $59$ at each charged test, the rank bound and divisibility hold throughout. The site $60$ is an integer root of the common polynomial, providing the exceptional case. Every list has at least one negative reading, so the signed and clipped totals differ. The kernel inequality passes on 729 six-coordinate vectors. The five triples at $97$ are reproduced by trial division. All 4,738 cancellative triple families on six labelled vertices were enumerated by rejecting a new triple as soon as the cancellation property fails. The maximum is eight edges. These checks cover no asymptotic inference.
