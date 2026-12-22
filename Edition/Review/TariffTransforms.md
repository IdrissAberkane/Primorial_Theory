# Prime-index transforms and actual witnesses

Working review of [crosswalk rows 45–68](crosswalk.tsv#L45-L68). The columns NEG and MIX there give the source lines for each key. The identifiers below lead to proofs in the edition and questions in the [chart index](../../NextVersion/chart-index.tsv). The last section proposes a separate argument for review.

## Which law survives a change of window?

[NEG §12](../../NextVersion/Negentropy_Tariffs.tex#L2457-L2512) and [MIX §12](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1491-L1522) attach a price to emptying a progression. Three different experiments sit behind these rows.

1. **A fixed mask.** On $a+bt$, divide reachable differences by $g_q=\gcd(b,m_q)$ and invert $b/g_q$ modulo $n_q=m_q/g_q$. Check frozen tests first. The $u_q$ forbidden parameter classes give independent readings for uniform $t$ on a common period when the clocks are coprime. With overlaps compute the joint mean $d$ by [compatible selections](../Inserts/CH01.PROP001.md). The uniform law permits arbitrary permutations of the full addresses. Conditioning on a history preserves exchanges within each surviving fibre. Clipping to a window or distinguishing zero can break those exchanges.
2. **A new test.** On $L$ sites let $S$ pass and $\Delta=S-Ld$. A fresh coprime clock forbidding fraction $x$ deletes $Sx$ in expectation under a uniform phase. The actual deletion $D_I$ gives $\Delta'=\Delta+Ldx-D_I$ by [TARIFF.PROP005](../Chapters/Tariffs.md#TARIFF.PROP005). For a visible period $A$ centre on its conditional mean first, then use [U12](../Inserts/CH25.THM020.md#CUT.THM005), charts cut-weighted-transform and cut-visible-transform. A fixed length has exact translated second moments [NOISE.LEM001](../Chapters/Fluctuations.md#NOISE.LEM001), charts noise-count and noise-adjacent. Averaging starts never singles out the physical start.
3. **A divisor.** Hold the target's trial list fixed through the **inclusive** square root. Count actual divisibilities at zero. For a common translation use $N_p+2pt$ in [CH25.PROP019](../../Chapters/CH25.md#L3933) and $N_p+t$ in [LATE.COR001](../Inserts/CH25.THM024.md#LATE.COR001) and [WIT.THM001](../Chapters/Witness.md#WIT.THM001). Invertible strides preserve a single request's probability. They can change the agreement of requests on the same prime. Each block needs its own matching proof.

## Shared bounds and limits

**Masks.** Use [TARIFF.COR002](../Chapters/Tariffs.md#TARIFF.COR002) for all six mask rows. With $d\ge e^{-a}$, $a>0$, any void costs $Ld$. At positive depth $H=\lceil\log_2 M\rceil$ the observed contrast satisfies $B_*\ge Ld/(2H)$. The literal class count $R$ obeys the separate [moment bounds](../Chapters/Moments.md#MOMENT.THM002), including $R\gg_a\mathcal R_a(L,\pi(p/2))$. The sibling bound used to identify these two costs fails by TARIFF.THM003–004. A subset of the indices gives only $H\ll p^{j+1}/\log p$ under $\log m_q=O(q^j)$. Matching depth needs enough indices and control of the reduction. Use the actual $d$ throughout.

**Maxima.** For the error rows take $E(X)$ over *all* starts and $1\le L\le X$. Use every prime $q\le p/2$ apart from fixed exceptions, coprime clocks, $W=\log X\asymp p^j$, $\log(2\lvert b\rvert)=o(W)$, all frozen tests passing and one taboo on each remaining axis. Then [U11–U14](../Inserts/CH25.THM020.md#CUT.COR001) give $\log E(X)\asymp\Phi_j(W)=W^{1/(j+1)}/(\log W)^{j/(j+1)}$. Bounded multiplicities alone give the upper side. With $\log m_q\sim c_0q^j$, the limits inferior and superior of the normalized log error lie in $[B_1/2,B_1]$. The leading coefficient stays open in cut-sharp and noise-peak.

The **order** also follows for $\log m_q\asymp q^j$. Sandwich the original subset count between counts with costs $c_+q^j$ and $c_-q^j$ after fixed omissions. The proof of U14 for those numerical costs gives the same order on both sides. Reduction moves the cutoff by at most $\log\lvert b\rvert$ in log size and freezes $o(\Phi_j(W))$ axes by the cheapest-subset bound there. The thin density bound below and U11 finish the comparison.

**Typical lengths.** Assume $\log m_q\sim c_0q^j$ and the small step. For a uniform length through $X$, [NOISE.THM001](../Chapters/Fluctuations.md#NOISE.THM001) gives the translated variance and adjacent square difference divided by the weighted mass $T(X)$ tending to $1/6$ and $1/2$ in mean square. These are noise-typical and noise-pair. Replacing $T(X)$ by $dK(X)$ uses NOISE.COR001 and a summable reciprocal tail, available for all four classical sequences. This distinction matters for varying steps.

**Prime witnesses.** For each classical family at large prime index, $\lambda_p\sim c\log p/p$ and a single hit costs $\log_2(p/(c\log p))+o(1)$ bits. The basic $c$ is one for Mersenne and two for the others. Each filtered list has $c=1/2$. At zero a composite forces $Z_p-\lambda_p\ge1-\lambda_p$. A prime gives $-\lambda_p$. For $X<p\le2X$, the matching cost in each family alone is $\sim X/\log 2$ bits by [CH25.THM022](../../Chapters/CH25.md#L4286) or LATE.COR001. [LATE.THM010](../Inserts/CH25.THM022.md#LATE.THM010) gives the finer correction $c/2+o(1)$ bits over the product of **actual** row means on both Mersenne lists and filtered Fibonacci. LATE.COR001 extends the filtered conclusion to Lucas and Pell under the unconditioned additive law.

## Decisions by crosswalk key

| Key | Proof or chart | Scope and endpoint check |
|---|---|---|
| exp-bounded | TARIFF.THM010, cut-compatible, rate-floor, rate-long, rate-gap | With one global pass and $D=\prod(1+u_q)\le(1+U)^{\pi(p/2)}$, relative error is at most $D(D-1)/L=o(1)$ for $\log L\gg p$, even with overlaps. On the four classical lists proper capped menus suffice at $L/N\to\infty$ for $N$ clocks. With free reductions the longest gap is $\sim UN/\eta$ using the strict floor in RATE.COR001. |
| mask-mersenne | TARIFF.PROP003, cut-mersenne-period, moment-short, moment-long | $1+2pt$, $1\le t\le L_M=\lfloor(\sqrt{2^p-1}-1)/(2p)\rfloor$. For $a\le1$ no void if $1+\sum(n_q-1)\le L_M$. A clock of size at least $L_M/(1-e^{-a})$ permits a void with $L_M$ free prohibitions. |
| error-mersenne | cut-mersenne, rate-mersenne, noise-mersenne | $X=L_M$, $j=1$. At most one clock loses $p$. At $p=23$, $m_{11}=2047$ becomes 89. At $p=7$, $m_3=7$ freezes. |
| hit-mersenne | CH25.PROP019, ch25-239, ch25-242, wit-mersenne | Plus sign only. Filtered trial 79 leaves remainder 54 on $2^{13}-1$. The order proof first takes prime divisors. |
| mask-fibonacci | cut-normalise, MOMENT.COR001 | At $\lfloor\varphi^{p/2}\rfloor$ every reduction and subset gives $S\gg_a L$ for $0<a<1$, $S\gg L/\pi(p/2)$ at $a=1$, for large prime $p$. Check $F_2=1$ first. |
| error-fibonacci | cut-fibonacci, rate-fibonacci, noise-density | $j=1$, $c_0=\log\varphi$. The floor allows any nonzero step. The stated maximum estimate uses the small step. |
| hit-fibonacci | CH25.PROP019, ch25-242, ch25-243, wit-paired | Both signs can occur on the basic list at a shared prime. The filtered list fixes the sign at each prime. A relative estimate includes the repeat and cycle factor. Whether that factor tends to one remains open. |
| mask-lucas | TARIFF.PROP003, MOMENT.COR001 | $F_{2q}=F_qV_q$ and $\gcd(F_{2q},F_{2r})=F_2=1$ for distinct prime indices. This gives the Fibonacci window bounds without general strong divisibility of $V$. |
| error-lucas | cut-lucas, rate-lucas, noise-density | $j=1$, $c_0=\log\varphi$. Count only companion clocks in this experiment. |
| hit-lucas | TARIFF.PROP008, ch25-252, wit-paired | Filter by $\ell\equiv1\bmod 2p$, $\ell\equiv\pm1\bmod5$. A single additive shift for paired Fibonacci and Lucas targets has matching cost $\sim2X/\log2$. |
| mask-pell | TARIFF.PROP003, MOMENT.COR001 | Use the Fibonacci window bounds with $B=1+\sqrt2$ replacing $\varphi$. Keep the even clock or handle its frozen test after reduction. |
| error-pell | cut-pell, rate-pell, noise-density | $j=1$, $c_0=\log(1+\sqrt2)$. The singletons count reachable classes after pullback. |
| hit-pell | ch25-253, wit-endpoint, wit-pell | $U_7=13^2$ needs the endpoint and negative sign. Pair with the companion divided by two under one additive shift for cost $\sim2X/\log2$. |
| mask-sds | mask-sds, cut-normalise | For positive strong divisibility divide out $s_1$ to get pairwise coprime quotients. A quotient can share factors with $s_1$, as $s_n=2n$ shows. Take $B>1$ and $L=\lfloor B^{p/2}\rfloor$. |
| error-sds | CUT.COR001, cut-subsets, cut-proper-growth | $j=1$. Check the growth of the quotients. A positive uniform floor for free steps requires the least-prime-factor test in RATE.THM001. |
| hit-sds | LATE.THM012, ch25-257 | Refuted inference. Each prescribed prime-index primality pattern is possible with a single sequence satisfying $s_n/(2^n-1)=1+O_A(n^{-A})$ for every fixed $A>0$. |
| mask-eds | mask-eds, WIT.PROP002, wit-growth, wit-period | Verify coprimality and quadratic log growth for the chosen normalization. At $L=\lfloor e^{cp^2}\rfloor$, $c>0$, the denominator example on $y^2=x^3-576x$ at $(25,35)$ has both by WIT.THM002 and WIT.PROP002. |
| error-eds | cut-elliptic, WIT.COR001, wit-average, wit-squares, wit-peak | $j=2$ gives $(p/\log p)^{2/3}$. In the example the total absolute log-height error through $T$ is $O(T^2)$, sufficient for the subset constant and square means. The extreme coefficient stays open. |
| hit-eds | WIT.LEM001, wit-norm, wit-hits, wit-price | Generally use every prime through the square root of the absolute target unless a reduction is proved complete. WIT.THM003 forces $k_p\ge3$ distinct hits at zero in the example, excess $\ge k_p-\lambda_p$, and a full block price $\sim4X/\log2$. |
| lucas-index | TARIFF.THM008, lucas-index | Write $n=rm$ with $r>1$ and odd $m>1$. Then $1<V_r<V_n$ and $V_r$ divides $V_n$. Choosing $m=n$ would leave the unit $V_1$. |
| lucas-dyadic | TARIFF.THM008, lucas-dyadic | $n=2^j$, $j\ge1$. Ratio order $2n$. Read residues modulo $(4n,5)$ as $(1,\pm1)$ or $(2n-1,\pm2)$ through $\sqrt{V_n}$. Mean $\sim\log n/(2n)$. |
| lucas-block | TARIFF.THM008, lucas-matching | One additive shift. The price is $\sum_{j=J}^K-\log_2\lambda_j+o(1)$ uniformly in finite $K\ge J$ as $J\to\infty$. Retain the actual reciprocal sums. |
| shared-length | TARIFF.THM010, shared-length | At most $D$ frequencies give a gap of at most $D-1$ if any site passes. Rejecting $2^{i-1}\bmod 2^i$, $1\le i\le R$, attains $D-1=2^R-1$. |
| thin-floor | cut-thin-floor, rate-thin, cut-proper-growth | For proper coprime singleton clocks $d\gg1/\log(2+N)$ suffices. The rapidly growing strong-divisibility example in TARIFF.THM010 can lose every fixed floor under an allowed small step. |

For the source corrections see [NEG 1671–1740](../../NextVersion/Negentropy_Tariffs.tex#L1671-L1740) for step loss, [MIX 1195–1201](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1195-L1201) for the prime divisor restriction, [NEG 1752–1766](../../NextVersion/Negentropy_Tariffs.tex#L1752-L1766) and [MIX 1255–1264](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1255-L1264) for normalization. The strongest finite checks used here are [M8–M9](../Chapters/Moments.md#MOMENT.THM004), the [strict floor](../Chapters/Progressions.md#RATE.THM002), the [Lucas dyadic proof](../Chapters/Tariffs.md#TARIFF.THM008) and the [elliptic calculation](../Chapters/Witness.md#WIT.THM003).

## Working candidate for independent review · unfiltered Fibonacci

**Decision in [Session 098](../../Sessions/098.md).** Keep ch25-243 open for the limiting factor. The proposal below has been checked and sharpened independently in [the matching review](FibonacciMatching.md) and [the arithmetic review](FibonacciWeight.md). The [book](../Chapters/Matching.md#MATCH.THM001) now gives a relative estimate for all four lists. The [single-bit criterion](../Chapters/Matching.md#MATCH.COR001) still needs an arithmetic limit. The earlier calculation below records the argument that was tested.

On the basic Fibonacci lists for $X<p\le2X$ use $F_p+2pt$ with the original law or the fixed conditioning [in (215)](../../Chapters/CH25.md#L4304). Let $E_X$ mean a full matching. Write $w_{p\ell}$ for the actual probability of each request, zero if absent or excluded, and $\Lambda_p=\sum_\ell w_{p\ell}$. Call primes occurring on at least two original lists shared, the others private. Put
$$
 a_p^0=\Pr(\text{a private hit on }p),\quad
 \sigma_p=\sum_{\ell\ \mathrm{shared}} w_{p\ell},\quad
 b_p=a_p^0+(1-a_p^0)\sigma_p .
$$
Make independent auxiliary choices on the rows, private with probability $a_p^0/b_p$ or shared prime $\ell$ with probability $\pi_{p\ell}=(1-a_p^0)w_{p\ell}/b_p$. Define the expected number of small repeated choices
$$
 C=\sum_{p<r}\sum_{\ell<X^2\ \mathrm{shared}}\pi_{p\ell}\pi_{r\ell}.
$$
Draw $p\to r$ for $p\ne r$ if the chosen prime on $p$ would satisfy the request of $r$ at the same residue. Let $h$ count simple directed cycles of length at least three using only primes below $X^2$, once each up to rotation. The proposed correction after normalization depends only on this graph of small primes.
$$
 R_X=\mathbb E_{\rm aux}\!\left[\mathbf1_{\rm no\ small\ repeat}\,2^{-h}\right],
 \qquad U_*(E_X)=(1+o(1))R_X\prod_p b_p,\qquad
 \log R_X=-C+o(1+C).
$$
In bits this would give
$$
 -\log_2 U_*(E_X)
 =\sum_p\log_2(1/\Lambda_p)+1+\frac C{\log 2}+o(1+C).
$$
Thus the factor $1/2+o(1)$ relative to the product of means would hold exactly when $C\to0$.

**Normalization.** By [(211)–(215)](../../Chapters/CH25.md#L4239-L4313), $\Lambda_p\sim 2\log p/p$ and $\sigma_p=o(\Lambda_p)$ uniformly. Thus $\sum_p\Lambda_p\to 2\log 2$ and $\sum_p\sigma_p=o(1)$. The private and shared prime coordinates are independent. If $a_p^*$ is the probability of any hit then $0\le b_p-a_p^*\le\sigma_p^2/2$. Inclusion and exclusion through triples gives $a_p^*=\Lambda_p-(\Lambda_p^2-\sum_\ell w_{p\ell}^2)/2+O(\Lambda_p^3)$. Since $\sum_p\max_\ell w_{p\ell}=O(m_X/X)=o(1)$ for $m_X$ rows, $\prod b_p=(1/2+o(1))\prod\Lambda_p$. The total auxiliary shared probability is $o(1)$ on each row.

**Repeats.** A common prime below $X^2$ must have opposite signs at $p,r$, since a common sign gives $\ell\equiv\pm1\bmod 2pr$. It can occur on only two rows. At most one such prime exists per pair, since the two opposite-sign representatives sum to $2pr$. Above or at $X^2$, at most four progressions modulo $2pr$ give $\sum\ell^{-2}\ll X^{-4}$ per pair. As $\pi_{p\ell}\ll X/(\ell\log X)$, large repeats have total probability sum $o(1)$.

**Counting assignments once.** Condition on exactly which rows have private hits. These may always take private primes. On the other rows consider an injective choice of shared primes, with their requested residues. Define $J$ as the number of bijections from that same set of primes to those rows satisfying these same residues. Put $Y=\mathbf1_{\rm injective}/J$, taking zero for noninjections. Then
$$
 (1-\textstyle\sum_p\sigma_p)\,\mathbb E_{\rm aux}Y
 \ \le\ U_*(E_X)/\prod_p b_p\ \le\ \mathbb E_{\rm aux}Y .
$$
Indeed, the unnormalized choice weight is the actual probability of the indicated private-hit pattern and the specified shared residues, by independence across primes. Dividing by $J$ counts each pattern, occupied set and residue vector once. Summing bounds the matching probability from above. Requiring no hit on any unchosen shared prime makes the events disjoint at relative cost at most $\sum_p\sigma_p$.

On injective choices the alternative assignments correspond exactly to collections of vertex-disjoint directed cycles. Each small choice can send at most one arrow, and any small two-cycle repeats the prime. Thus, absent large repeats and cycles involving a large edge, $Y=\mathbf1_{\rm no\ small\ repeat}\,2^{-h}$. This last expression always bounds $Y$ from above because all subsets of the disjoint small cycles give assignments when the choice is injective.

**Cycle estimates.** Let $A$ be the zero-diagonal matrix of auxiliary arrow probabilities and $H$ its part from $\ell\ge X^2$. By (213) such a prime divides the nonzero integer $rF_p-pF_r$, hence there are $O(X)$ possibilities. Taking the first $O(X)$ terms of the four progressions above $X^2$ bounds their reciprocal sum by $O(\log X/X^2)$. Thus $H_{pr}=O(1/X)$, with Frobenius norm and maximum row and column sums $o(1)$. For the small part, each choice can send at most one arrow. When an arrow is possible, both requests are permitted and the two $\pi$ are comparable. Hence the small part has maximum row and column sums $o(1)$ and squared Frobenius norm $O(C)$ by uniqueness per pair. Consequently $\|A\|_2=o(1)$ in operator norm.

For $k\ge3$, the total probability sum of simple cycles of length $k$ is at most $\operatorname{tr}(A^k)\le\|A\|_F^2\|A\|_2^{k-2}$ by independent row choices and matrix Cauchy–Schwarz. Even with weights $2^k$ the sum is $o(1+C)$. For cycles of length $k\ge2$ containing a large arrow, mark one such edge. Their total probability is bounded by
$$
 \operatorname{tr}(H A^{k-1})\ll (m_X/X)\|A\|_\infty^{k-1}
$$
using the maximum row sum norm. This sums to $o(1)$ even with weights $2^k$.

**Relative cost of avoidance.** Include as bad events all pair repeats and all simple cycles with at least one large arrow. For a small cycle of length at least three declare it bad only on heads of a separate independent fair coin per possible cycle. Thus avoiding small bad events has probability exactly $R_X$. If $k_B$ counts the rows of an event $B$, set
$$
 \mu=\max_i\sum_{B\text{ using }i}2^{k_B}\Pr(B),\qquad x_B=e^{2\mu k_B}\Pr(B).
$$
Then $\mu=o(1)$. Small repeats through a row cost at most its shared probability before the fixed factor four, large repeats cost $o(1)$ globally, and the weighted cycles through row $i$ cost at most $\sum_{k\ge2}((2A)^k)_{ii}=o(1)$ by the row sums. For large $X$, $x_B\le2^{k_B}\Pr(B)\le\mu$. The product of $1-x_D$ over other events $D$ sharing a row with $B$ is at least $e^{-2\mu k_B}$.

Induct on the size of any conditioning family of other events avoided. The conditional probability of $B$ is at most $x_B$. First condition on avoiding the events disjoint from its rows, preserving $\Pr(B)$. Avoiding the remaining neighbors reduces the numerator and costs at most the reciprocal of the preceding product by induction. Hence given small success the total probability of any large bad event is at most $\sum_{B\ \mathrm{large}}x_B=o(1)$. This proves $\mathbb E_{\rm aux}Y=(1+o(1))R_X$ even when $R_X$ is small.

Multiplying conditional complements gives $R_X\ge\prod_B(1-x_B)=\exp(-C+o(1+C))$ since $\sum_B x_B=C+o(1+C)$ and $\max x_B=o(1)$. Conversely, distinct small repeat events sharing a row are mutually exclusive. Given avoidance of previous small repeats, the conditional probability of each next repeat is at least its original probability. Its occurrence precludes every previous neighbor and is independent of all disjoint events jointly. Hence $R_X\le\Pr(\text{no small repeat})\le e^{-C}$, proving the proposed logarithmic estimate.

**Finite checks.** Take three rows, each requesting residue zero on its own private prime $5,7,11$ respectively and on the two incident edges of a triangle with primes $13,17,19$ on $12,23,31$ respectively. Enumerating all hit patterns gives matching probability $20231/1616615$ and $R_X\prod b_p=1223/95095$ when all shared edges are treated as small. The two orientations of the triangle require the factor $1/2$. For the actual Fibonacci lists, enumerating primes below $X^2$ gives $7,9,47,112$ shared primes at $X=40,80,160,320$ respectively, with distinct opposite-sign row pairs throughout.

**Arithmetic left open.** In the unconditioned experiment the representatives counted below are automatically below both square roots for large $X$. Order the rows by sign, counting each pair once. Since $4kjpr=\ell^2-1$,
$$
 C=\frac{1+o(1)}{16\log^2 X}
 \sum_{\substack{X<p,r\le2X\\\ell=2kp+1=2jr-1<X^2\\p,r,\ell\ \mathrm{prime}\\ k,j\ge1}}\frac1{kj}.
$$
The corresponding upper bound holds under (215) as well. For $k\asymp j\asymp K$ dyadic, $jr-kp=1$ makes $k,j$ coprime. For fixed $k,j$ the possible $p,r$ are $p_0+jt,r_0+kt$ in an interval of length $O(X/K+1)$. For $K\le\sqrt X$, sieve the three affine forms $p,r,\ell$ in a containing interval of length $L\asymp X/K$. Outside primes dividing $6kj$ their forbidden roots are distinct, corresponding to $kp=0,-1,-1/2$. [CH25.LEM002](../../Chapters/CH25.md#L212) with cap three to $L^{1/(2B(3))}$ and Mertens' product bound give
$$
 \ll\frac{X}{K\log^3 X}\prod_{\nu\mid6kj,\ \nu\ \mathrm{prime}}(1-1/\nu)^{-3}
 \ll\frac{X\log^3(2K)}{K\log^3 X}
$$
possible triples per pair. Summing with weights $1/(kj)$ preserves this bound on each band. Larger bands cost $O(\sqrt X)$ in total by direct interval lengths. Thus $C\ll X/\log^5 X$.

This upper bound leaves $C\to0$ undecided. For example $p=4n+3$, $r=6n+5$, $\ell=24n+19$ realizes $k=3,j=2$ if all three are prime and $X<p\le(4X-1)/3$. A lower bound $\gg X/\log^3 X$ for these triples along any unbounded sequence would force $C\gg X/\log^5 X$ there under the original law. No such lower bound is assumed.
