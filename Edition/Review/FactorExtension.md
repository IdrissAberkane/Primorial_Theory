# Can three actual factors continue into an exchangeable list?

This review verifies the [physical proposal](PhysicalAudit.md#candidate-for-a-second-reading--how-far-are-actual-factors-from-exchangeability-at-greater-length) and the relative entropy comparison at the end of [the signed proposal](FactorCosts.md). The extremal count has a short proof specific to the arithmetic observation. The actual factors appear in uniform random order. The comparison laws are permitted to repeat a letter. All logarithms are natural.

## Fix the population before choosing the draw

Use $X=p^2$, $H=X-p-2$, $L=\log H$ and $M=H/L^2$ from [the filter](../Chapters/Zero.md#zero-setting). The window and phases are physical. A history removes whole rows. Our sample is uniform on a specified nonempty family of residual rows of **one** degree. The family can depend on the history. All size-dependent error estimates below use the hypotheses of [ZERO.LEM001](../Chapters/Zero.md#ZERO.LEM001), in particular a fixed $c>0$ and at least $cM$ rows in the selected family. The filter uses $\epsilon$ fixed and sufficiently small, and a set $R$ as in that lemma. The history itself need not obey a reciprocal budget.

1. For degree one, [ZERO.THM003](../Chapters/Zero.md#ZERO.THM003) gives $m=y+1=qr$ with $q\le p<r$. Include both factors and toss a fair coin to order them. In ZERO.LEM001 the smaller factor was kept first. Leaving that orientation fixed would destroy even the two-coordinate exchange.
2. At degree three we have $m=qrs$ with three distinct primes in $(X^{1/4-\epsilon},p]$. Squarefreeness, the degree restriction and $m\le X$ are essential. Permute these three factors uniformly. In [the hidden-site experiment](../Chapters/Reuse.md#REUSE.THM005) the draws instead choose independent prime names with replacement. Conditional on the site, the hit indicators in that experiment do have an infinite continuation.
3. No void assumption enters either factor comparison. Under a void, [the degree census](../Chapters/Zero.md#ZERO.THM001) guarantees that if the total population is at least $2cM$ then one of the two families has size at least $cM$. The comparison alone cannot guarantee either family at arbitrary depths, distinguish the presence of twins in another part of the population or change the conserved sum $3T$.

## The exact extremal count

For $n\ge r$, let $g_{r,n}=M_r(n)/\binom nr$, with
$$
 M_r(n)=\prod_{i=0}^{r-1}\left\lfloor(n+i)/r\right\rfloor,
 \qquad g_{r,\infty}=r!/r^r.
$$
Write $\mathcal E_{r,n}$ for laws of the first $r$ entries of an exchangeable list of length $n$ on the factor alphabet. Repetitions are allowed. The infinite case uses the corresponding marginals of infinite exchangeable sequences.

For $r=2$, the event of crossing a fixed cut has probability at most $g_{2,n}$. In a list with $a$ entries on one side exactly $a(n-a)$ unordered pairs cross. Average over pairs of positions and use exchangeability. For $r=3$, call a triple good when its log sum lies in $[s-h,s]$ and every two log values differ by more than $h$, for fixed $s$ and $h>0$. In a fixed list of $n$ values there are at most $M_3(n)$ unordered triples of positions giving good triples.

**Direct argument with the extreme values.** Keep the distinct log values of the list and maximize the count by distributing $n$ nonnegative integer multiplicities among them. Since a good triple uses three distinct values, the count is a sum of products of three multiplicities. Among maximizers take one with fewest positive multiplicities. If two positive values occur in no good triple supported on the positive values, the count varies linearly when their total multiplicity is transferred between them. One endpoint does at least as well and uses fewer values. Thus, unless the maximum is zero, every positive pair belongs to a supported good triple.

Order the positive values as $t_1<\cdots<t_k$. All adjacent gaps exceed $h$. If $k\ge4$, a good completion of the largest pair has sum at least $t_1+t_{k-1}+t_k$ and a good completion of the smallest has sum at most $t_1+t_2+t_k$. The two sums differ by at least $t_{k-1}-t_2>h$. This contradicts membership in the same interval. Therefore $k=3$, and balancing the three multiplicities gives $M_3(n)$. This argument avoids invoking an extremal theorem about general hypergraphs. It works if the good set is further restricted to selected triples.

Averaging over triples of positions gives the bound $g_{3,n}$ for every law in $\mathcal E_{3,n}$. For infinite laws take arbitrarily long finite initial segments and use $g_{r,n}\to g_{r,\infty}$. The bound $g_{r,n}\ge g_{r,\infty}$ follows by taking a list of independent draws from a uniform law on $r$ distinct letters and counting subsets with one of each. This also supplies a uniform positive lower bound for use in logarithms.

## Two exact costs and their errors

Let $\mu$ be the symmetrized true law and $\delta$ its failure probability on the corresponding event. Write $g=g_{r,n}$ and $H_2(\delta)=-\delta\log\delta-(1-\delta)\log(1-\delta)$, with the continuous endpoint convention. Then
$$
 \begin{aligned}
 1-g-\delta &\le \inf_{\nu\in\mathcal E_{r,n}}\operatorname{TV}(\mu,\nu)\le1-g,\\
 (1-\delta)\log(1/g)-H_2(\delta)
 &\le\inf_{\nu\in\mathcal E_{r,n}} D_{\rm KL}(\mu\Vert\nu)\le\log(1/g).
 \end{aligned}
$$
The first lower bound tests event probability. For the second, group the likelihood ratio by the event. The binary relative entropy is at least the displayed quantity because $\nu$ charges the event at most $g$ and its complement at most one. This remains true if the full relative entropy is infinite.

For both upper bounds take an actual row, repeat its $r$ letters with multiplicities differing by at most one and permute the resulting list uniformly. For $n=\infty$ sample independently from the row's empirical law. The first $r$ entries are distinct with probability $g$ independent of the row. Conditional on this, they have exactly the true law. Otherwise they fall off its support, so on the true support the likelihood ratio $\mu/\nu$ is identically $1/g$. This proves both bounds and exact equality when $\delta=0$, including at $n=r$. The direction of relative entropy matters.

Singleton pairs have $\delta=0$ at the cut $p$. Their infinite costs are $1/2$ and $\log 2$. For triples take $s=\log X$ and $h=\log L$. The proof of ZERO.LEM001 gives an exponential lower tail $\Pr(m<Xe^{-u})\ll_{c,\epsilon}e^{-u}$. It follows by sieving $m,m-2$ on the shorter initial interval whenever its upper endpoint is at least $z^2$, since all factors exceed $z=X^{1/4-\epsilon}$. The displayed second moment by itself would not give this tail. For the gap condition the same lemma bounds the chance of any ordered pair $q,r$ by $O_{c,\epsilon}(1/(qr))$. For each $q$ the reciprocal sum of feasible primes $r$ in $|\log(r/q)|\le h$ is $O_\epsilon((h+1)/L)$ by summing unit logarithmic intervals with lower ends at least $z/e$. The prime counting upper bound suffices. The sum of $1/q$ on $(z,p]$ is bounded. A union bound over the three pairs and the product tail gives $\delta\ll_{c,\epsilon}\log L/L$. Thus the TV error is $O_{c,\epsilon}(\log L/L)$ and the information error is $O_{c,\epsilon}((\log L)^2/L)$ uniformly over $n$, including infinity. The corresponding limiting infinite costs are $7/9$ and $\log(9/2)$.

**Only two coordinates of a triple.** The cube-root test at $K=1$ in [ZERO.THM003](../Chapters/Zero.md#ZERO.THM003) bounds the number of triples failing to cross $X^{1/3}$ by $O_\epsilon(M/L^2)$ even before selecting a subfamily. A uniformly chosen pair from a crossing triple crosses with probability $2/3$. Thus the TV lower bound on the pair marginal alone is $2/3-g_{2,n}-O_{c,\epsilon}(L^{-2})$. At infinity it gives $1/6-O_{c,\epsilon}(L^{-2})$. At four this cut alone gives no positive lower bound.

There is a separate strict gap at four. Clip $\log q-\mathbb E_\mu\log Q_1$ to $[-L,L]$ and call the result $f(q)$. The clipping leaves every true factor unchanged for large $p$. The payoff $(f_1^2+f_2^2)/2+3f_1 f_2$ has mean $\frac14\mathbb E(\sum_{i=1}^4 f_i)^2\ge0$ on any four-coordinate exchangeable extension. By [ZERO.COR001](../Chapters/Zero.md#ZERO.COR001) the true mean is $-v/2+O_{c,\epsilon}(1)$ with $v\gg_{c,\epsilon}L^2$. The payoff has oscillation at most $8L^2$, giving a uniform positive pair distance for $n\ge4$. This is distinct from the limiting value $1/2$ for the **whole triple** at length four.

## Mark a narrow interval before forgetting it

For each actual triple write $D=\log(X/m)$ and let $A$ denote its least absolute log gap. Give all good triples a default marker. For any other triple take the least integer $k\ge0$ with $2^{-k}<A$ and set $j=\lfloor 2^k D\rfloor$. The common marker $(k,j)$ puts log products in an interval of width $2^{-k}$ with pair gaps strictly larger. The transfer therefore has zero event error on every marker separately, at any family size.

For $0<u\le1$ and fixed $q$, the possible distinct $r\ne q$ with $|\log(r/q)|\le u$ have reciprocal sum $O(u)$. Indeed $r\ge q/e$ and there are at most $2(e-1)qu$ nonzero integer offsets. No integer rounding error is needed because zero is excluded. Thus if $k$ is set to zero on the default marker, $\Pr(k\ge i)\ll_{c,\epsilon}\min(1/L,2^{1-i})$ for $i\ge1$ by the two gap bounds. It follows that $\mathbb E k=O_{c,\epsilon}(\log L/L)$. Write $J$ for the marker. In the nondefault case encode $k$ in unary and $j+1$ by its binary length followed by its binary digits. The conditional code has length $O(1+k+\log(1+D))$. The tail bounds give $\mathbb E D=O_{c,\epsilon}(1)$, so conditional Jensen bounds the contribution of the logarithm by $O_{c,\epsilon}(\delta\log(e/\delta))$. Charging the default decision by its binary entropy gives
$$
 \mathcal H(J)\ll_{c,\epsilon}(\log L)^2/L .
$$
For each fixed comparison law $\nu$ use the same law at every marker. Since the marker is a function of the ordered observation, the relative entropy chain rule gives
$$
 D_{\rm KL}(\mu\Vert\nu)+\mathcal H(J)
 =\sum_j \mu(J=j) D_{\rm KL}(\mu_{\,\mid J=j}\Vert\nu)\ge\log(1/g).
$$
No claim that conditioning the comparison list on the observed marker preserves exchangeability is required.

## The complete example at ninety-seven

Take $p=97$, $\epsilon=1/100$ and no additional tests or history. Then $8<X^{6/25}<9$ and $12<X^{7/25}<13$. The [integer census](../Checks/factor_extension.py) reads every centre and gives 299 filtered sites, with 187 twins, 102 singleton rows and ten triple rows. The last five meet the finite default $4X/5\le m\le X$ and all pair ratios greater than $5/4$ in increasing order. The table gives the dyadic indices even for these five so the convention can be checked in either order.

| Centre | Ordered by size | $k$ | $j$ | Default |
|---|---|---:|---:|---|
| 5082 | 13, 17, 23 | 2 | 2 | No |
| 5862 | 11, 13, 41 | 3 | 3 | No |
| 6720 | 11, 13, 47 | 3 | 2 | No |
| 6918 | 11, 17, 37 | 2 | 1 | No |
| 7578 | 11, 13, 53 | 3 | 1 | No |
| 7842 | 11, 23, 31 | 2 | 0 | Yes |
| 8040 | 11, 17, 43 | 2 | 0 | Yes |
| 8670 | 13, 23, 29 | 3 | 0 | Yes |
| 9060 | 13, 17, 41 | 2 | 0 | Yes |
| 9138 | 13, 19, 37 | 2 | 0 | Yes |

The TV and information formulas actually hold with zero error for **all ten** triples and any nonempty subfamily at this prime. Test membership in the ten triples, regardless of order. In the multiplicity proof, a support of size at least four requires every supported letter to belong to at least two supported triples. Remove all letters occurring only once. The four triples still eligible are $(13,17,23),(11,13,41),(11,17,37),(13,17,41)$. Removing 23 and 37 leaves only the two containing the pair 13 and 41. Removing 11 and 17 now eliminates both. This proves the needed upper bound for the larger event. The ten triples do not satisfy every separation condition used for signed laws. In particular 11 and 17 both complete 13 and 41 and occur together in another triple.

The finite checks independently verify the ten markers by directed rational logarithms, all 1,023 nonempty supports by deletion, 50,297 sorted factor multisets up to length seven, and 52 exact ordered marginals including the likelihood ratio. The [Lean file](../Checks/factor_extension.lean) checks linear transfer, the extreme-pair inequality, balancing of arbitrary sorted integer multiplicities and the event lower bound. The analytic tail estimates, probability limits and entropy argument are written proofs.

## A signed distinction between five and ten

For the five default triples [the signed bound](SignedFactors.md) gives $\tau_\infty=9$. For all ten, testing membership in the ten triples gives $\tau_\infty\ge 8$ since any positive comparison charges this event at most $2/9$ and the positive coefficients have to deliver at least one unit of mass there. In fact
$$
 8\le\tau_\infty\le 9-\frac{23}{1260}<9 .
$$
Thus the two samples have identical optimal positive costs and different signed costs.

To prove the strict upper bound let $C_J$ denote the cube of the uniform distribution on the letters of $J$. Average the polarization of [one row](SignedFactors.md#infinite-lists-and-the-two-factor-comparison) over all ten rows. Each row contributes $27/60$ on its triple, $-8/60$ on each of its pairs and $1/60$ on each of its letters. This representation has negative mass four.

Put $(a,b,c,d)=(13,41,11,17)$, $U=\{a,b\}$ and $V=\{c,d\}$. Let $P$ be the product cube with probabilities $(1/3,1/3,1/6,1/6)$ in this order and let $W_{ij}$ be the product cube giving $i,j$ probabilities $8/15,7/15$. The following identity holds on ordered words.
$$
\begin{aligned}
0={}& P-\tfrac12(C_{abc}+C_{abd})-\tfrac14(C_{acd}+C_{bcd})+\tfrac19 C_{cd}\\
&+\sum_{i\in U,\,j\in V}\left(\tfrac23 C_{ij}-\tfrac{125}{224} W_{ij}\right)
+\tfrac1{84}(C_a+C_b)-\tfrac5{144}(C_c+C_d).
\end{aligned}
$$
The triple terms cancel the distinct words. After these terms the residuals on $aab,ccd,iij,ijj$ are $0,-1/72,-1/108,-1/54$, respectively. The pair terms cancel them. The residuals on $aaa,ccc$ are then $-1/84,5/144$. Symmetry inside each class and among the three positions covers every word.

Add one fifth of this zero identity to the initial representation. The triples $abc,abd$ are present, $acd,bcd$ are absent, and all six pairs occur. None of the initially positive coefficients becomes negative, and the uniform pair coefficients stay nonpositive. The decrease of negative mass is
$$
 \frac15\left(\frac19+4\left(\frac23-\frac{125}{224}\right)-\frac12\right)
 =\frac{23}{2520}.
$$
The norm drops by twice this amount. The Python check verifies all 64 cancellations and then all 60 target word probabilities. The minimum for the ten rows remains open.
