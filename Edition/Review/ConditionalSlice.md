# Fixed affine slice · The fluctuation after one endpoint passes

The [sign experiment](TariffFamilies.md#exchange-the-two-signs-on-a-fixed-slice) compares two equal strings with a possible extra site on just one side. When that site passes, how tightly can the nearby count concentrate? The ordinary [one-class variance](../Chapters/Fluctuations.md#NOISE.LEM001) averages over all starts. The calculation here keeps the endpoint eligible. Its divisor weights change. The leading variance on a full odd prime wheel stays the same.

## Statement

Let $Q$ be any finite set of odd primes, possibly empty. Put $M=\prod_{q\in Q}q$, $d=\prod_{q\in Q}(1-1/q)$ and $f(t)=\mathbf1_{\gcd(t,M)=1}$. Draw $U$ uniformly modulo $M$ and fix an integer $m\ge1$. Write
$$
 E=\{f(U)=1\},\qquad X=\sum_{i=1}^m f(U+i).
$$
A step invertible modulo $M$ gives the same law, including a reversed order. For the two affine signs let $Y=2^{\lceil\log_2p\rceil}$ and $Q$ consist of selected odd primes through $p$. Divide the endpoint value of the longer affine row by the step $2Y$ or $-2Y$ to put it at $U$. A uniform shift of the coefficient index gives a uniform $U$, and its other sites occur at $U+1,\ldots,U+m$ after this rescaling. This is the [accessible progression calculation](../Chapters/Tariffs.md#TARIFF.LEM001).

Choose a random divisor $D_*$ of $M$ by independent inclusion of each $q$ with probability $q/(q-1)^2$. Uniformly in $Q$ and $m$,
$$
 \begin{aligned}
 md-1 &\le \mathbb E[X\mid E]\le md,\\
 \mathbb E[(X-md)^2\mid E]
   &=md\,\Pr(D_*>m)+O(md^2+\sqrt m\,d).
 \end{aligned}
$$
This distinguishes a second moment about the original mean from the variance about the conditional mean. They differ by at most one. For all odd primes through $p$ and $m\asymp p$,
$$
 \operatorname{Var}(X\mid E)\sim (1-e^{-\gamma})md .
$$

## The first moment and the centred operator

Conditioning on $E$ leaves independent uniform nonzero residues at the prime coordinates. Given $i$, the conditional probability of a pass is
$$
 \prod_{q\in Q}\frac{q-2+\mathbf1_{q\mid i}}{q-1}.
$$
Expand as $\sum_{A\mid M}c_A\mathbf1_{A\mid i}$. The coefficients are nonnegative, their sum is one and $\sum_A c_A/A=d$ by averaging $i$ over a period. Replacing $\lfloor m/A\rfloor$ by $m/A$ in the sum for the conditional mean increases it by at most one.

For an $M$-periodic function define
$$
 \mathcal L g=\sum_{i=1}^m g(i)-\frac mM\sum_{i=1}^M g(i).
$$
For each $U$ this sends $i\mapsto f(U+i)$ to $X-md$. Thus the second moment in the statement is exactly $\mathcal L_i\mathcal L_j K(i,j)$ with
$$
 K(i,j)=\mathbb E[f(U+i)f(U+j)\mid E]
 =\prod_{q\in Q}
 \frac{q-3+\mathbf1_{q\mid i}+\mathbf1_{q\mid j}
       +\mathbf1_{q\mid i-j}-\mathbf1_{q\mid i,\ q\mid j}}{q-1}.
$$
Indeed, remove the distinct nonzero residues among $-i,-j$ from the $q-1$ possibilities. The final subtraction gives the correct factor one when both residues vanish. This formula includes the diagonal.

## Four disjoint divisor factors

Choose the four indicators in the order printed on prime products $A,B,D,F$, respectively. These products are pairwise coprime divisors of $M$. Use the constant term at every remaining prime. Each summand before applying the operator has the form
$$
 c(A,B,D,F)\,\mathbf1_{AF\mid i}\mathbf1_{BF\mid j}\mathbf1_{D\mid i-j},
 \qquad
 c(A,B,D,F)=\prod_{q\mid M/(ABDF)}\frac{q-3}{q-1}
            \prod_{q\mid ABDF}\frac1{q-1}\prod_{q\mid F}(-1).
$$
At $q=3$ the constant term is zero. No division by $q-3$ is needed at that prime.

Define $t$ multiplicatively on odd squarefree integers by $t(3)=1$, $t(q)=1/(q-3)$ for $q\ge5$, and put $t(n)=0$ outside these integers. For $q\ge5$ the constant term is at most $(1-1/q)^2$, and a chosen indicator multiplies its absolute size by $t(q)$. Allowing an absolute factor for three gives
$$
 |c(A,B,D,F)|\ll d^2t(A)t(B)t(D)t(F).
$$
For $x\ge1$, the coefficient estimates give
$$
 \begin{aligned}
 \sum_{n\mid M}t(n)&\ll 1/d,&
 \sum_{n\ge1}t(n)n^{-\epsilon}&\ll_\epsilon1\quad(\epsilon>0),\\
 \sum_{n\le x}t(n)\sqrt n&\ll\sqrt x,&
 \sum_{n>x}t(n)/n&\ll1/x .
 \end{aligned}
$$
For the first two use Euler products. The first, multiplied by $d$, has factors $1+O(q^{-2})$. For the last two observe
$$
 \sum_{n\le x}n t(n)\le 3\sum_{n\le x}\prod_{q\mid n,\ q\ge5}(1+3/(q-3))
 \le 3x\prod_{q\ge5}\left(1+\frac3{q(q-3)}\right)\ll x
$$
where the products are over primes. Expand the finite products and count multiples of the selected squarefree divisors. Summing over dyadic ranges proves both estimates.

## What survives centring

For $a=AF$ or $BF$ and $h\bmod D$ write
$$
 U_a(h)=\#\{1\le i\le m:a\mid i,\ i\equiv h\bmod D\}-\frac m{aD}.
$$
Here $aD\mid M$ and $\gcd(a,D)=1$, so CRT identifies the subtracted average exactly. Splitting the congruence $i\equiv j\bmod D$ into residues gives the inner product $\langle U_{AF},U_{BF}\rangle$ after the two operators.

**Short divisors.** The $k=\lfloor m/a\rfloor$ multiples of $a$ fall into balanced classes modulo $D$. With $r=k\bmod D$,
$$
 \|U_a\|_2^2=r(1-r/D)+\frac{(k-m/a)^2}{D}\le2\min(D,m/a).
$$
For $m/a<1$ only the last term is present. Apply Cauchy and $\min(D,m/a)\le\sqrt{Dm/a}$. This gives
$$
 |\langle U_{AF},U_{BF}\rangle|
 \le \frac{2\sqrt{Dm}}{\sqrt F(AB)^{1/4}} .
$$
For $D\le m$, sum this bound against $|c|$. Dropping coprimality in the upper bound leaves three convergent sums over $A,B,F$ and $\sum_{D\le m}t(D)\sqrt D\ll\sqrt m$. The total is $O(md^2)$.

**Long divisors.** If $D>m$ then $i=j$ is forced on the two original strings. The inner product is
$$
 \left\lfloor\frac{m}{ABF}\right\rfloor
 -\frac{m}{BFD}\left\lfloor\frac{m}{AF}\right\rfloor
 -\frac{m}{AFD}\left\lfloor\frac{m}{BF}\right\rfloor
 +\frac{m^2}{ABF^2D}.
$$
The final three terms cost $O(md^2)$ after summation, by $\sum_{D>m}t(D)/D\ll 1/m$ and the three convergent sums with denominators $A,B,F^2$. Replace the first floor by $m/(ABF)$ at an error at most $\sqrt{m/(ABF)}$. Its total cost is $O(\sqrt m\,d)$ because $\sum_{D\mid M}t(D)\ll1/d$.

**The main term.** Fix $D$ and sum $c/(ABF)$ over the choices of $A,B,F$ using the original signs. A prime in $D$ contributes $1/(q-1)$. A prime outside $D$ gives
$$
 \frac{q-3+1/q+1/q-1/q}{q-1}
 =\frac{q-3+1/q}{q-1}.
$$
The two alternatives sum to $1-1/q$. Dividing the first by this sum gives $q/(q-1)^2$, including $3/4$ at three. Restriction to $D>m$ therefore gives exactly $md\Pr(D_*>m)$ with the errors already proved.

## Full odd wheel and the exchange defect

Use the [ordinary singleton divisor](../Inserts/CH25.THM008.md#EARLY.COR002) $D_0$ with inclusion probabilities $1/(q-1)$ for odd $q\le p$. Couple both divisors by using one uniform variable per prime. Then
$$
 \mathbb E|\log D_*-\log D_0|\le\sum_{q\ge3}\frac{\log q}{(q-1)^2}=O(1).
$$
By [the logarithmic divisor law](../../Chapters/CH22.md#L654), $\log(2D_0)/\log p$ has a continuous limiting distribution with mass $e^{-\gamma}$ through one. The coupling gives the same limit for $\log D_*/\log p$. Since $\log m/\log p\to1$, the probability in the statement tends to $1-e^{-\gamma}$. Mertens gives $d\sim2e^{-\gamma}/\log p$, so $md\to\infty$ and all remainder terms are $o(md)$.

For an extra endpoint, let $\eta_1$ be the total variation defect of exchanging the two counts with the address hidden. The longer count has law $X+\mathbf1_E$ and the shorter one has the same marginal law as $X$ by the affine reflection. For every integer $k$,
$$
 \eta_1\ge\Pr(X+\mathbf1_E>k)-\Pr(X>k)=d\Pr(X=k\mid E).
$$
Spread each conditional atom uniformly over its interval of width one centred at $k$. The resulting density is bounded by $B=\eta_1/d$, and its variance is $\operatorname{Var}(X\mid E)+1/12$. For any centre $a$, a variable $Z$ of density at most $B$ has $\Pr(|Z-a|>t)\ge (1-2Bt)_+$. Integrate against $2t$ for $t\ge0$ at the mean to bound the variance below by $1/(12B^2)$. Consequently
$$
 \eta_1\ge\frac{d}{\sqrt{1+12\operatorname{Var}(X\mid E)}}
 \ge (1-o(1))\sqrt{\frac{d}{12(1-e^{-\gamma})m}}
$$
on the full odd wheel along any sequence of exceptional prime endpoints tending to infinity. Existence of such a sequence is not assumed.

## Verification

The [finite checks](../Checks/signs.py) include every odd-prime submenu of the exceptional windows $p=5,7,17$. At each of the 76 menus, enumerate the histogram of the common count at passing endpoints and compare it with the expansion of the conditional pair probabilities. The procedure `conditional_square` also verifies the centred four-factor identity and the independent-divisor tail after clearing denominators. These computations check finite identities. The estimates on the sums and the limiting assertion use the written argument above.

## How many prime labels can be hidden?

**Session 093 review.** The bounded and divergent limits below pass independent review. This note preserves the proof on the original band, including a separate Poisson approximation for bounded means. The reader uses [one argument for both regimes](../Chapters/Signs.md#SIGN.THM005), with a wider range of hidden labels and a direct estimate of the first lost mass. The [finite check](../Checks/hidden.py) counts the conditional completions and compares the two variance calculations. Neither argument yields an equivalent for fully hidden counts.

Use the [fixed affine signs](TariffFamilies.md#exchange-the-two-signs-on-a-fixed-slice). Let $Y=2^n\ge8$, and let $p$ be either exceptional cutoff $Y-1$ or $Y/2+1$. Here we may allow **composite cutoffs** too. In either case $Q$ consists of all odd primes through $p$. Substitution in $p<(2j+1)Y\pm1<p^2$ gives the common interval $[a,b]$ and one extra site.

| Cutoff | Common indices | Extra site |
|---|---|---|
| $Y-1$ | $[1,Y/2-2]$ | plus at $0$ |
| $Y/2+1$ | $[0,Y/8-1]$ | minus at $Y/8$ |

In both cases $m=b-a+1\asymp p$. We let $p\to\infty$ in this family. Restricting to primes gives statements along any such unbounded sequence, without asserting one exists.

Call the longer sign first. Write $X_1,X_2$ for the common counts, $e$ for the extra passing bit and $e'$ for its reflected partner. The actual pair is $(X_1+e,X_2)$, whereas the exchanged pair, reindexed by $\rho u=-1-a-b-u$, is $(X_1,X_2+e')$. If the longer sign was originally second, interchange the two named observations and apply $\rho$ to both address labels. This bijection commutes with the exchange and puts the first label back at $u$.

Let $T$ be any set of primes in $(z,p]$ with $z=p/\sqrt{\log p}$. Retain the address $r$ on $R=Q\setminus T$ while applying **all** the tests in $Q$. The second label is $\rho r$. The total variation defect $\eta_{R\mid Q}$ is the average, over uniform $r$, of the conditional total variations of the two count pairs above. Indeed each first label has the same probability on both sides. Define
$$
 \lambda=\sum_{q\in T}\frac1q,\qquad
 \mu=md\lambda,\qquad d=\prod_{q\in Q}(1-1/q).
$$
The two limits are
$$
 \begin{aligned}
 \mu\to\tau<\infty\quad &\Longrightarrow\quad
 \frac{\eta_{R\mid Q}}{2d}\longrightarrow
 \max_{j\ge0}e^{-\tau}\frac{\tau^j}{j!},\\
 \mu\to\infty\quad &\Longrightarrow\quad
 \eta_{R\mid Q}\sim\frac{2d}{\sqrt{2\pi\mu}} .
 \end{aligned}
$$
At zero the Poisson peak is one. Equivalently, the single formula for arbitrary hidden sets in this band is
$$
 \frac{\eta_{R\mid Q}}{2d}\sim\max_{j\ge0}e^{-\mu}\frac{\mu^j}{j!}.
$$
Indeed, the peak is continuous in the mean and is asymptotic to $1/\sqrt{2\pi\mu}$ at infinity by Stirling's formula at $\lfloor\mu\rfloor$. Every sequence of means has a subsequence converging in $[0,\infty]$.

When all hidden primes are comparable to $p$, the transition therefore occurs with order $\log p$ hidden labels. If all primes above $z$ are hidden, dyadic prime counts give $\lambda\asymp\log\log p/\log p$. Hiding even more of the address can only reduce the defect, by grouping probabilities. In particular the unlabelled defect then satisfies
$$
 (p\log p)^{-1/2}\ll\eta_1\ll(p\log\log p)^{-1/2}.
$$
The lower bound comes from the earlier conditional moment. Its constant need not be sharp.

### The typical retained address

Write $d_R=\prod_{q\in R}(1-1/q)$ so $d_R\sim d$ uniformly since $\lambda=o(1)$. Write $A_1,A_2$ for the retained counts on the common interval and $e_R,e'_R$ for the endpoint bits through $R$. Each bit has mean $d_R$. Both pass with probability $o(d)$, since the ratio of that probability to $d_R$ is
$$
 \prod_{q\in R,\ q\nmid Y(m+1)-1}\left(1-\frac1{q-1}\right).
$$
Indeed $R$ includes every odd prime through $z$. The reciprocal sum of the primes from $(\log p)^2$ to $z$ diverges by Mertens, while removing divisors of $Y(m+1)-1=O(p^2)$ in this range costs $o(1)$. When both endpoints fail on $R$, the two conditional records agree identically for every hidden completion.

By [the ordinary variance formula](../Chapters/Fluctuations.md#NOISE.LEM001), $\mathbb E A_i=md_R$ and $\operatorname{Var} A_i\le md_R$. The latter follows from $f(m/D)\le m/D$ and $\sum_Jw_J/D_J=d_R$ in that formula. Given that either specified endpoint passes on $R$, both ratios $A_i/(md)$ tend to one in probability. Call a retained address typical if both $A_i/(md_R)$ differ from one by at most $1/\log p$. Chebyshev gives conditional probability $O((\log p)^2/(md^2))$ of an atypical address after dividing by $d_R$. This is $o(1/\sqrt\mu)$ for $\mu\to\infty$ since $\mu\le md$ eventually. The same holds conditioning on any one of the two single-pass cases, each of mass $d_R-o(d)$.

### Controlling the simultaneous strikes

For each retained address and each hidden $q$, a phase at $q$ is a residue of $u\bmod q$. Each retained site on the two common rows, or on one extra site if present, has a unique phase that removes it. Call a site isolated at $q$ if no other retained site in the two rows uses that phase. Uniformly in the revealed residues,

* the total number of retained sites is $O(md)$,
* the number of ordered pairs of different retained sites with the same phase at $q$ is $o(md)$.

For the first assertion take the [uniform short sieve](../../Chapters/CH25.md#L212) with cap two through $x=m^{1/(2B(2))}$. These tests are in $R$ for large $p$, and each row excludes one residue per prime. Mertens gives $O(m/\log p)$.

For the second assertion, take sites indexed by $i,i+c$ of signs $s,s'$. Coincidence requires $q\mid 2Yc+s'-s$. For each sign pair this gives at most $O(1+m/q)=O(\sqrt{\log p})$ integer differences $c$ in the possible range. The integer $N=2Yc+s'-s$ is nonzero for different sites and $|N|=O(p^2)$. At the odd primes through $x$, the two sites viewed as functions of $i$ exclude two residues except at divisors of $N$. Use the same short sieve on a containing interval of length $m+1$ and bound its product by
$$
 \ll \frac1{(\log p)^2}\prod_{\substack{\ell\mid N\\\ell>2\ \mathrm{prime}}}\frac{\ell-1}{\ell-2}
 \ll \frac{\log\log p}{(\log p)^2}.
$$
Through $(\log p)^2$ the product is $O(\log\log p)$ by Mertens and the summability of squared reciprocals. The larger prime divisors contribute $O(1)$ as there are only $O(\log p)$ divisors that are prime. The total pair bound is $O(m\log\log p/(\log p)^{3/2})=o(md)$, as required. These estimates also hold for either reflected configuration, or with a phase hitting an endpoint removed from consideration. In the last case at most $O(1+m/q)$ sites per row are lost, by reduction modulo $q$.

### Bounded mean of the hidden strikes

Fix one of the single-pass cases. Ignore hits on the extra site at a total variation cost at most $\lambda$. For the common counts, ignore phases that hit two or more retained sites. The probability of ever seeing such a phase is $o(md)\lambda=o(1)$ when $\mu$ is bounded. Ignore repeated hits on a site, at cost $O(md\lambda^2)=o(1)$ by summing over sites and pairs of distinct primes.

The remaining contributions can thus be computed from independent variables, one for each $q\in T$. Each gives either no hit or a single hit of type 1 or 2. Write $p_{iq}$ for the probability of the latter type $i$, and $b_q=p_{1q}+p_{2q}$. Then
$$
 \sum_{q\in T}p_{iq}=A_i\lambda+o(1),\qquad
 \max_{q\in T}b_q\ll md/z=o(1),\qquad
 \sum_{q\in T}b_q=O(1),
$$
with the empty menu interpreted separately. Replacing a single contribution by two independent Poisson variables of means $p_{1q},p_{2q}$ costs $O(b_q^2)$ in total variation. Compare masses at zero and the two unit vectors, then bound the remaining Poisson tail. Summing the costs gives $o(1)$. Consequently, for retained addresses with both count ratios tending to one, the hidden deletion counts converge in total variation to two independent Poisson variables of mean $\tau$. Changes of means cost at most their absolute differences by adding independent Poisson variables.

Subtract the two retained counts before comparison. The limiting pair laws differ by a unit translation in the coordinate with the extra endpoint. The distance between a Poisson variable and its unit translate equals the largest atom by unimodality and telescoping. The conditional distances are bounded by one, so convergence in probability gives convergence of their means. Summing the two single-pass cases proves the asserted limit.

### The limit for many hidden strikes

Suppose $\mu\to\infty$. The preceding error estimates no longer control the Poisson approximation. Compare the actual law to the common pair $(X_1,X_2)$ with the retained labels. This middle law is exchangeable by reflection. The cost of the comparison is
$$
 d\,\operatorname{TV}\bigl(\mathcal L(r,X_1+1,X_2\mid e=1),
                             \mathcal L(r,X_1,X_2\mid e=1)\bigr).
$$
The signed difference of the laws cancels on $e=0$, leaving the conditional difference on $e=1$ multiplied by its probability $d$. The comparison to the reverse costs the same. Conditioning on the full endpoint passage leaves $r$ distributed as given $e_R=1$. At every hidden $q$ it leaves a uniform choice among $q-1$ phases independently.

Fix a typical retained address with $e_R=1$. All estimates below are uniform in this choice. At each hidden prime the number $K_q$ of allowed phases hitting just one site on row one and no other site of the common rows satisfies
$$
 K_q=A_1+o(md)\sim md .
$$
Indeed, the ordered collision bound pays for every nonisolated site. Removing the forbidden endpoint phase costs at most $O(1+m/q)$ further sites. At least $q-1-O(md)$ phases hit nothing.

**Reserve independent choices.** Set $g=\lfloor(\log p)^{1/4}\rfloor$. We have $gmd=o(z)$ and $g\lambda=o(1)$ by the bound on the reciprocal sum. Group each of the $K_q$ phases with $g-1$ distinct unused no-hit phases. Leave all other phases as singletons. Draw a group or singleton independently at each prime, with probability proportional to size. Postpone the uniform choices within groups. For each selected group the conditional chance of a strike is $1/g$.

Let $S_q$ be the set of row-one survivors potentially hit by this draw, taking the union over all phases in the chosen group or singleton. A group has one potential target. It is free if its target belongs to no other $S_{q'}$. Write $B$ for the number of free groups. A group is drawn with probability $gK_q/(q-1)$. Any specified site belongs to $S_{q'}$ with probability at most $g/(q'-1)$, since it is struck by at most one allowed phase. Thus the probability a drawn group loses its freedom is $O(g\lambda)=o(1)$, giving
$$
 \mathbb E B\sim g\mu.
$$

We use the following variance inequality twice. For a function $Z$ of independent draws let $Z^{(q)}$ replace the draw at $q$ by an independent copy. Then
$$
 \operatorname{Var}Z\le\tfrac12\sum_q\mathbb E[(Z-Z^{(q)})^2].
$$
Indeed, reveal the draws in order. The variance is the sum of the mean squares of the orthogonal increments of the conditional mean. Given the earlier draws, the contribution of the next draw is half the mean squared difference of two independent evaluations of this conditional mean. Jensen bounds it by averaging the squared difference with the same future draws in both evaluations.

Resampling one draw changes $B$ by at most $|S_q|+|S'_q|$, with $S'_q$ its resampled version. Each site contributes at most one free group, and only the sites in those two sets can change their contribution. The sum of squared sizes of row-one strike sets over allowed phases is at most $A_1$ plus the number of ordered distinct collisions. Giving a group the union of its potential targets multiplies this bound by at most $g$. Thus
$$
 \mathbb E|S_q|^2\ll gmd/q,\qquad
 \operatorname{Var}B\ll g\mu.
$$
Chebyshev at relative tolerance $(g\mu)^{-1/8}$ about $\mathbb E B$ gives $B=(1+o(1))g\mu$ outside probability $O((g\mu)^{-3/4})=o(1/\sqrt\mu)$.

Reveal all remaining choices except those in free groups. Write $\mathcal H$ for this information including the group draws. The second count is fixed and the first has conditional law
$$
 X_1=C-\operatorname{Bin}(B,1/g)
$$
with $C$ determined by $\mathcal H$. Every free target is distinct, no other draw can touch it, and no free choice hits row two.

**Cost of a unit shift.** For a binomial variable of parameters $n,t$ and variance $v=nt(1-t)\to\infty$, every integer $j=nt+o(\sqrt v)$ has mass $(1+o(1))/\sqrt{2\pi v}$. To see this put $x=j/n$. Stirling's formula gives the mass
$$
 \frac{1+o(1)}{\sqrt{2\pi nx(1-x)}}
 \exp\left(-n\left[x\log\frac{x}{t}+(1-x)\log\frac{1-x}{1-t}\right]\right).
$$
Here $nx(1-x)\sim v$ and both $j,n-j$ diverge. By $\log u\le u-1$ the bracket is nonnegative and at most $(x-t)^2/(t(1-t))$, giving the claim. Ratios of consecutive masses show unimodality and a mode within one of $nt$. A unit translate therefore costs $(1+o(1))/\sqrt{2\pi v}$ by telescoping.

Apply this with $n=B$, $t=1/g$. The variance is asymptotic to $\mu$ outside the exceptional event just bounded. Averaging over $\mathcal H$ can only reduce the distance. Atypical addresses and exceptional values of $B$ together cost $o(1/\sqrt\mu)$, so comparison via the common pair gives
$$
 \eta_{R\mid Q}\le(1+o(1))\,\frac{2d}{\sqrt{2\pi\mu}}.
$$

**Recovering the constant after averaging.** Keep $r$ typical and condition on $e=1$ as before. Return to the original independent phase draws at the hidden primes. Resampling one phase changes $X_1$ by the difference of two nonnegative strike counts on the sites that pass all the other primes. Each count is bounded by the raw number of strikes on row one at that phase, before other hidden tests. Its second moment is at most $(A_1+o(md))/(q-1)$ by the collision bound. Since $(a-b)^2\le a^2+b^2$ for nonnegative $a,b$, the variance inequality gives
$$
 \operatorname{Var}(X_1\mid r,e=1)
 \le\sum_{q\in T}\frac{A_1+o(md)}{q-1}=(1+o(1))\mu .
$$
But the expected conditional variance given $\mathcal H$ is already $\mathbb E[B]\,(1-1/g)/g\sim\mu$. By total variance the conditional centre $W=\mathbb E[X_1\mid\mathcal H,r,e=1]$ has variance $o(\mu)$ under the fixed address and endpoint passage. Let $k_r$ be an integer nearest to $\mathbb E[X_1\mid r,e=1]$. Chebyshev gives $|k_r-W|=o(\sqrt\mu)$ and $B\sim g\mu$ on events of probability tending to one. For example, take tolerance $1+(\mu\operatorname{Var} W)^{1/4}$ for the first difference. The same Stirling estimate at $C-k_r$, averaged over this event alone, yields
$$
 \Pr(X_1=k_r\mid r,e=1)\ge\frac{1-o(1)}{\sqrt{2\pi\mu}}.
$$
Thus the averaging can lose only a lower-order amount.

Test the first count against the event that it exceeds $k_r$. At a typical address with $e_R=1$ the difference of the two tail probabilities is exactly
$$
 d_T\Pr(X_1=k_r\mid r,e=1),\qquad d_T=\prod_{q\in T}(1-1/q).
$$
The second endpoint bit does not affect this test. On typical addresses with $e_R=0$ and $e'_R=1$ use the second coordinate and the reflected calculation. The union of these disjoint classes has probability $(2+o(1))d_R$. As $d_Rd_T=d$, the averaged lower bound matches the upper bound. This completes the argument in the divergent regime. It leaves open the leading order of the completely unlabelled defect.

### Finite check on the grouping argument

At $p=17$ take $R=\{3,5,7\}$, $T=\{11,13,17\}$ and $r=6\bmod105$. The longer row is minus. On the common interval the retained indices are $1,3$ on minus and $1$ on plus. The extra minus site at $4$ passes through $R$. Require it to pass the remaining tests as well. The phases striking the four sites are given below, with the final column forbidden by this requirement.

| Prime | Minus 1 | Minus 3 | Plus 1 | Minus 4 |
|---|---|---|---|---|
| 11 | 9 | 7 | 10 | 6 |
| 13 | 4 | 2 | 6 | 1 |
| 17 | 11 | 9 | 3 | 8 |

Count the $10\cdot12\cdot16=1920$ allowed triples. Each prime strikes one of the first three sites with multiplicity one each or strikes nothing with multiplicity $q-4$. Delete the union of the struck sites. For $X_1=0,1,2$ across the columns, the joint histogram has rows
$$
 \begin{array}{c|rrr}
       &0&1&2\\ \hline
 X_2=0&6&128&301\\
 X_2=1&64&602&819
 \end{array}.
$$

Try groups of size three. The two groups for the two minus targets have multiplicity three each, and the remaining choices have total multiplicity $q-7$. A minus target contributes to $B$ exactly when its group was drawn at just one prime. Counting the three draws gives multiplicities $654,906,360$ for $B=0,1,2$. On each free target a single phase strikes and two miss. The expected binomial variance, the actual variance from the histogram and the bound from resampling each prime are respectively
$$
 \frac{2}{9}\,\frac{906+2\cdot360}{1920}
 =\frac{271}{1440}\le\frac{3941}{12288}\le
 2\left(\frac1{10}+\frac1{12}+\frac1{16}\right)=\frac{59}{120}.
$$
The gap at this size illustrates why the proof of the limit needs a growing group size and a separate variance estimate.
