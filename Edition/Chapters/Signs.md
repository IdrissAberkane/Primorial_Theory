# Can we tell which sign was tested first?

At the prime five, set $Y=8$. Keep odd positive coefficients $k$ for which $5<kY\pm1<25$. The plus row contains $9$. The minus row contains $7,23$. Both rows have a common first site. **One extra site breaks the exchange.** How much of that break survives if we are told only the two counts?

Here are two ways to move a window. In this chapter we shift the coefficient index. In [the next experiment](#thinning) we will shift the values themselves. At five the two experiments even disagree on whether exchanging the counts is detectable.

## SIGN.EX001 · Which label exposes the exchange?

Put $k=2j+1$. Add the same $u$ to the index $j$ in both rows and reject values divisible by three or five. Two can be omitted since the values are always odd. On the fifteen equally likely shifts modulo 15 the two counts are
$$
 \begin{array}{c|rrrr}
 (C_+,C_-)&(1,1)&(0,1)&(0,2)&(1,0)\\
 \text{number of shifts}&6&4&3&2
 \end{array}
$$
For example $u=0$ gives $(0,2)$, whereas $u=1$ gives $(0,1)$ because $25$ and $39$ fail. Exchanging the counts changes their law by $(4-2+3)/15=1/3$ in total variation.

There is a natural second observer. On the common site the two values at $u$ and $-1-u$ are negatives of one another when the signs are opposite. Give one observer the label $u\bmod L$ and the other $-1-u\bmod L$, for $L\mid15$. Each observer keeps the count on their own row at the original shift. Exchange the two complete records. For $L=1,3,5,15$ the defects are respectively
$$
 1/3,\quad 8/15,\quad 2/5,\quad 8/15.
$$
One label at three exposes all the asymmetry. The label at five misses some of it.

![On the fifteen coefficient shifts the swap of the counts costs five fifteenths. Keeping the label modulo three exposes all eight fifteenths.](../Figures/signs.svg)

<!-- signs-lab -->

## SIGN.THM001 · The two possible broken endpoints

For a prime $p\ge5$ put $n=\lceil\log_2p\rceil$, $Y=2^n$ and
$$
 J_\pm=\{j\ge0:p<(2j+1)Y\pm1<p^2\}.
$$
Their common integer interval $[a,b]$ has length $m\asymp p$. For any set $Q$ of odd primes through $p$ set
$$
 M=\prod_{q\in Q}q,\quad d=\prod_{q\in Q}(1-1/q),\quad
 F_\pm(t)=\mathbf1_{\gcd((2t+1)Y\pm1,M)=1},\quad
 C_\pm(u)=\sum_{j\in J_\pm}F_\pm(j+u).
$$
Take $u$ uniform modulo $M$. The arithmetic involution $\rho u=-1-a-b-u$ preserves this law. For $L\mid M$ let $\eta_L$ be the total variation defect of exchanging
$$
 \big((u\bmod L,C_+(u)),\;(\rho u\bmod L,C_-(u))\big).
$$
There are only two exceptions to perfect exchangeability at every resolution.

* If $p=Y-1$, the plus row has the extra site $a-1=0$.
* If $p=Y/2+1$, the minus row has the extra site $b+1=Y/8$.

At either exception put $\Delta=Y(m+1)-1$. Then
$$
 J=d\prod_{\substack{q\in Q\\q\nmid\Delta}}\frac{q-2}{q-1},
 \qquad
 \boxed{\quad 0<\eta_1\le\eta_L\le\eta_M=2d-J .\quad}
$$
Here $J$ is the joint probability of the two reflected endpoint passes, separate from the footprint in [the coverage calculation](#TARIFF.THM007).

**Proof.** The odd coefficients on each slice are consecutive, with count $p^2/(2Y)+O(1)$ by [the endpoint bound](#TARIFF.PROP002). Only $Y-1=p$ can lose the first minus site. An extra final minus site requires an odd coefficient with $kY=p^2-1$. Of $p-1,p+1$ one has exactly one factor of two. The other must have exactly $n-1$ factors, so in the range $Y/2<p<Y$ it must equal $Y/2$. This gives the second exception and $k=Y/4+1$. The common interval is nonempty since $j=0$ works unless $p=Y-1$, when $j=1$ works.

The identity $F_+(t)=F_-(-1-t)$ pairs the common observations in opposite order at $u,\rho u$. To compare the swapped and unswapped laws reindex the swapped sample by $\rho$. For a fixed full first label the common counts now agree. If an extra site exists the records match exactly when both endpoint tests
$$
 F_+(a-1+u),\qquad F_-(b+1+u)
$$
fail. These values before testing differ by $2\Delta$ and have common invertible step $2Y$. The two forbidden phases on a prime coincide precisely at the divisors of $\Delta$. CRT gives the joint probability $J$ and the union probability $2d-J$. Hiding labels cannot increase total variation. The two count means differ in absolute value by $d>0$, so even with labels hidden the defect is positive. ∎

**Every intermediate label.** Let $D$ be the union event just counted and $N(r,i,j)$ count shifts in $D$ with $u\bmod L=r$, $C_+=i$, $C_-=j$. The complement of $D$ is internally exchangeable. Hence
$$
 \eta_L=\eta_M-\frac1M\sum_{r,i,j}
           \min\{N(r,i,j),N(\rho r,j,i)\}.
$$
This computes the four numbers at five. Refining a label can only increase the recorded defect, since the cancellation now has to take place within each finer class.

**Adding a prime.** Keep the slice fixed and expose the new label too. Adding an odd prime $q\le p$ outside $Q$ reduces the full defect by $\eta_M/q$ if $q\mid\Delta$ and by $2(d-J)/q$ otherwise. This follows by multiplying the two local products. The defect decreases weakly while the ratio $\eta_M/d$ increases weakly. On all odd primes through $p$ this ratio tends to two along any unbounded sequence of exceptional endpoints. Indeed $\Delta=O(p^2)$, so its prime divisors above $(\log p)^2$ have reciprocal sum $o(1)$. The whole prime sum from there to $p$ diverges by Mertens. Thus $J/d\to0$. No unbounded sequence of such exceptional primes is assumed.

**One physical shift.** At $p=23$ the intervals agree and all these defects are zero. Yet the counts at shift zero are two and three on the full odd wheel. The involution pairs two addresses, and need not fix address zero.

## SIGN.THM002 · Fluctuation next to a surviving endpoint

When a single observation is added to a count, how well can the old fluctuations conceal it? The relevant count is conditional on the added site **passing**.

On any odd squarefree wheel $M$ with density $d=\varphi(M)/M$ let $f(t)=\mathbf1_{\gcd(t,M)=1}$. Draw $U$ uniformly modulo $M$, put $E=\{f(U)=1\}$ and $X=\sum_{i=1}^m f(U+i)$ for $m\ge1$. Choose a random divisor $D_*$ of $M$ by independent inclusion with probabilities $q/(q-1)^2$. Uniformly in the wheel and length,
$$
\begin{aligned}
 md-1&\le\mathbb E[X\mid E]\le md,\\
 \mathbb E[(X-md)^2\mid E]
    &=md\,\Pr(D_*>m)+O(md^2+\sqrt m\,d).
\end{aligned}
$$
On all odd primes through $p$ and $m\asymp p$ this gives
$$
 \operatorname{Var}(X\mid E)\sim(1-e^{-\gamma})md .
$$

**Proof.** Conditional on $E$ the prime residues are independently uniform off zero. The chance of passage at $i$ is the product of $(q-2+\mathbf1_{q\mid i})/(q-1)$. Expand into divisibility indicators. The coefficients are nonnegative and sum to one. Replacing the numbers of multiples by their means gives $md$ by averaging each term over a period, and increases the sum by at most one.

To compute the second moment use
$$
 \mathcal L g=\sum_{i=1}^m g(i)-\frac mM\sum_{i=1}^M g(i).
$$
For every $U$ this sends $f(U+i)$ to $X-md$. Thus the answer is $\mathcal L_i\mathcal L_j$ applied to
$$
 \prod_{q\mid M}
 \frac{q-3+\mathbf1_{q\mid i}+\mathbf1_{q\mid j}
       +\mathbf1_{q\mid i-j}-\mathbf1_{q\mid i,\ q\mid j}}{q-1}.
$$
Each factor removes the distinct nonzero residues among $-i,-j$. Assign the four indicators in order to disjoint prime products $A,B,D,F$. Each summand is
$$
 c\,\mathbf1_{AF\mid i}\mathbf1_{BF\mid j}\mathbf1_{D\mid i-j},\qquad
 c=\prod_{q\mid M/(ABDF)}\frac{q-3}{q-1}
      \prod_{q\mid ABDF}\frac1{q-1}\prod_{q\mid F}(-1).
$$
On odd squarefree integers define multiplicative weights $t(3)=1$, $t(q)=1/(q-3)$ for $q\ge5$, zero off those integers. Taking absolute values gives $|c|\ll d^2t(A)t(B)t(D)t(F)$, also when the prime three occurs. We use
$$
 \sum_{n\mid M}t(n)\ll d^{-1},\quad
 \sum_{n\ge1}t(n)n^{-\epsilon}\ll_\epsilon1\quad(\epsilon>0),\quad
 \sum_{n\le x}\sqrt n\,t(n)\ll\sqrt x,\quad
 \sum_{n>x}t(n)/n\ll1/x .
$$
For the first two use Euler products. In the first sum multiplication by $d$ leaves local factors $1+O(q^{-2})$. For the last two, expand $nt(n)\le3\prod_{q\mid n,\ q\ge5}(1+3/(q-3))$ and count multiples. This gives
$\sum_{n\le x}nt(n)\le3x\prod_{q\ge5}(1+3/(q(q-3)))\ll x$. Sum on dyadic intervals.

**The centred counts.** Split the congruence modulo $D$ by residue. The two operators give the inner product of $U_{AF}$ and $U_{BF}$, where
$$
 U_a(h)=\#\{1\le i\le m:a\mid i,\ i\equiv h\bmod D\}-\frac m{aD}.
$$
Indeed $a$ and $D$ are coprime. The $\lfloor m/a\rfloor$ multiples fill their classes in complete turns and one partial turn. If $r=\lfloor m/a\rfloor\bmod D$ then
$$
 \|U_a\|_2^2=r(1-r/D)+(\lfloor m/a\rfloor-m/a)^2/D
   \le2\min(D,m/a).
$$
For $D\le m$ Cauchy therefore bounds the inner product by $2\sqrt{Dm}/(\sqrt F(AB)^{1/4})$. Summing against $|c|$ costs $O(md^2)$ by the preceding estimates.

For $D>m$ the original congruence forces $i=j$. The inner product is
$$
 \left\lfloor\frac m{ABF}\right\rfloor+
 O\left(\frac{m^2}{ABF^2D}\right).
$$
The error comes from the two means and sums to $O(md^2)$. Replace the floor by $m/(ABF)$ with error at most $\sqrt{m/(ABF)}$. Its sum costs $O(\sqrt m\,d)$ by the first two weight estimates.

**The surviving divisor.** For fixed $D$ sum $c/(ABF)$ with signs. A prime in $D$ contributes $1/(q-1)$. Outside $D$ the four possibilities give $(q-3+1/q+1/q-1/q)/(q-1)$. The two contributions sum to $1-1/q$, and the fraction belonging to $D$ is $q/(q-1)^2$. The main term is therefore exactly $md\Pr(D_*>m)$.

On the full odd wheel couple $D_*$ with the divisor using probabilities $1/(q-1)$ by the same uniform draw at each prime. The expected absolute difference of their logarithms is bounded by $\sum_{q\ge3}\log q/(q-1)^2<\infty$. Adding the factor two changes the logarithm by a constant. The [continuous limiting law](#CH22.THM003) for the second divisor after dividing its logarithm by $\log p$ has mass $e^{-\gamma}$ through one. Since $\log m/\log p\to1$, the same law gives the required tail for $D_*$. Now $d\sim2e^{-\gamma}/\log p$ by Mertens. The change to the conditional mean costs at most one in the second moment. ∎

## SIGN.COR001 · A break that even the hidden counts must retain

At either exceptional endpoint the [two counts](#SIGN.THM001) with all labels hidden have defect
$$
 \eta_1\ge d\max_k\Pr(X=k\mid E)
 \ge \frac{d}{\sqrt{1+12\operatorname{Var}(X\mid E)}} .
$$
Here $X$ is the common count on the longer row and $E$ is passage of its extra endpoint. Dividing by the step $2Y$ or $-2Y$ puts that endpoint at $U$ and its neighbours at $U+1,\ldots,U+m$ as in [the conditional calculation](#SIGN.THM002). The count on the shorter row has the same marginal law as $X$ by reflection. For any integer $k$ the tail difference is
$$
 \Pr(X+\mathbf1_E>k)-\Pr(X>k)=d\Pr(X=k\mid E).
$$
Spread each conditional atom uniformly over the unit interval centred at its integer. The resulting density is bounded by the largest atom $B$, and its variance is $\operatorname{Var}(X\mid E)+1/12$. The mass at distance more than $t$ from its mean is at least $(1-2Bt)_+$. Integrate against $2t$ to obtain variance at least $1/(12B^2)$. This proves the second inequality.

For the full odd wheel along any unbounded sequence of exceptional endpoints this yields
$$
 \eta_1\ge (1-o(1))\sqrt{\frac{d}{12(1-e^{-\gamma})m}}
 \gg\frac1{\sqrt{p\log p}} .
$$

## SIGN.THM003 · Hiding the last primes suppresses the exchange defect

Use the full odd wheel at either exceptional endpoint. Put $z=p/\sqrt{\log p}$ and let $L$ contain just the odd primes through $z$, each once. Then even if all these early labels are kept,
$$
 \eta_1\le\eta_L\ll\frac1{\sqrt{p\log\log p}}=o(\eta_M).
$$
The exact size of $\eta_1$ between this estimate and [the lower bound](#SIGN.COR001) remains open.

The [law of the hidden strikes](#SIGN.THM005) below proves this and gives the leading constant. The distinction is important. We still **test** every prime. We tell the observer only the residues through $z$. Keeping one additional site in a row of fluctuating counts becomes harder to see.

## SIGN.EX002 · A hidden choice at seventeen

Take $p=17$, $Y=32$. The minus row has one more coefficient. Keep the label $u=6\bmod105$ from the tests at three, five and seven. Among the common indices the minus row keeps $1,3$ and the plus row keeps $1$. The extra minus site at $4$ also passes so far.

Condition on its passing the last three tests too. Here are the residues of $u$ that would strike each site. At each prime the last column is forbidden by the conditioning.
$$
\begin{array}{c|rrrr}
 q&- \text{ at }1&- \text{ at }3&+ \text{ at }1&- \text{ at }4\\
 11&9&7&10&6\\
 13&4&2&6&1\\
 17&11&9&3&8
\end{array}
$$
Let $X_1,X_2$ count the common sites left on minus and plus. Over the $10\cdot12\cdot16=1920$ equiprobable completions their histogram is
$$
 \begin{array}{c|rrr}
 &X_1=0&1&2\\ \hline
 X_2=0&6&128&301\\
 X_2=1&64&602&819
 \end{array}.
$$
At each prime one choice removes each of the three named sites and $q-4$ choices remove none. Take the union of the removals to get the table. Both lines increase. Moving the first count up by one therefore costs $(301+819)/1920=7/12$ in total variation. Both retained endpoint bits pass at this label. The unit shift is one step in the calculation. Comparing the two complete records over all $11\cdot13\cdot17=2431$ completions at the same label gives a different number, $1555/2431$.

**Leave some choices until last.** At each prime group the phase hitting the first minus site with two phases hitting nothing. Do the same for the second minus site using different phases. Draw one group or one remaining phase with probability proportional to size. Keep the choice within each group hidden. A group is free if no other draw can hit its site. Here a site contributes exactly when its group was drawn at just one prime. The [small enumeration](#hidden-certificate) gives $654,906,360$ completions with zero, one and two free groups respectively. With $B$ free groups, reveal everything else. The first count is a fixed number minus a binomial variable with parameters $B,1/3$. The second count is fixed. Averaging the largest binomial atoms gives the upper bound $(654+906\cdot2/3+360\cdot4/9)/1920=709/960$ for the unit shift. In the next proof this upper estimate and a single tail test will agree to leading order.

## SIGN.THM005 · The share of the exchange visible through any late set of labels

Take either exceptional form $p=Y-1$ or $p=Y/2+1$ with $Y$ a power of two tending to infinity. We may even allow composite cutoffs in this experiment. Direct substitution gives the common index intervals $[1,Y/2-2]$ and $[0,Y/8-1]$ respectively. The reflection and endpoint formulas of [the sign comparison](#SIGN.THM001) still apply. The prime case is along any such unbounded sequence, if one exists.

Keep the full odd wheel $M$ through $p$ and its density $d$. Hide any nonempty set $T$ of prime labels satisfying
$$
 h=\frac{\min T}{p}\log p\longrightarrow\infty .
$$
Let $L$ be the product of the retained primes. With $m$ the common length, write
$$
 \lambda=\sum_{q\in T}\frac1q,\qquad
 \mu=md\lambda,\qquad
 b(u)=\max_{j\ge0}e^{-u}\frac{u^j}{j!},\qquad b(0)=1.
$$
Then the **visible** and **lost** shares of the full defect satisfy
$$
 \boxed{\quad
 \frac{\eta_L}{\eta_M}\sim b(\mu),\qquad
 \frac{\eta_M-\eta_L}{\eta_M}\sim 1-b(\mu).
 \quad}
$$
The second equivalent still measures the loss when a single label is hidden. For $T=\{q\}$ with $q$ comparable to $p$, the lost share is asymptotic to $md/q$. For primes comparable to $p$ the transition occurs on hiding order $\log p$ labels. If $\mu\to\infty$ the visible share is asymptotic to $1/\sqrt{2\pi\mu}$.

**The earlier bound.** Put $\ell=\log p$. For $T$ all primes between $p/\sqrt\ell$ and $p$ the prime number theorem and partial summation give $\lambda\sim(\log\ell)/(2\ell)$. Indeed the integral of $1/(t\log t)$ on this range has this equivalent, and the two boundary terms are $O(1/\ell)$. Since $d\sim2e^{-\gamma}/\ell$ and $\eta_M\sim2d$, we obtain
$$
 \eta_L\sim\frac{2\sqrt2\,e^{-\gamma/2}}{\sqrt{\pi m\log\ell}} .
$$
This proves [the suppression estimate](#SIGN.THM003). Taking the lower edge instead at $p(\log\ell)^2/\ell$ doubles the leading reciprocal sum, giving
$$
 \eta_1\le (1+o(1))\frac{2e^{-\gamma/2}}{\sqrt{\pi m\log\ell}} .
$$
Fully hiding the address is outside the hypothesis on $T$.

**Proof of both shares.** Name the longer row first. Denote the common counts by $X_1,X_2$, the extra passing bit by $e$ and its reflected partner by $e'$. After reindexing the exchange by the reflection $\rho$, the two pairs at the same retained label $r=u\bmod L$ are
$$
 (X_1+e,X_2),\qquad (X_1,X_2+e').
$$
When minus is longer, first reverse the order of the records and apply $\rho$ to both labels. This bijection commutes with the exchange. At each $r$ the second label is fixed by the first. Thus $\eta_L$ averages the conditional distances over $r$.

Write $d_R=\varphi(L)/L$, $d_T=d/d_R$. Here $\lambda=O(\log\ell/\ell)$ by summing over primes above $p/\ell$, so $d_R\sim d$. The two endpoint bits $e_R,e'_R$ after the retained tests each have probability $d_R$. Their intersection has probability $o(d_R)$ by the endpoint product. Indeed every odd prime through $p/\ell$ is retained and deleting the prime divisors of $Y(m+1)-1=O(p^2)$ above $\ell^2$ costs $o(1)$ in reciprocal sum. The entire sum from $\ell^2$ through $p/\ell$ diverges.

Let $A_1,A_2$ be the common counts after the retained tests. Call a label typical if both differ from $md_R$ by at most $md_R/\ell$. For each row the [one-class variance](#NOISE.LEM001) is at most $md_R$, since $f(t)\le t$ in that formula and $\sum_Jw_J/D_J=d_R$. Chebyshev and division by $d_R$ show that, given either specified retained endpoint passes, atypical labels have probability
$$
 O(\ell^2/(md_R^2))=o((1+\mu)^{-1/2}).
$$
For typical labels $A_i\sim md$. The following bounds on strikes apply to every retained label.

**Isolated hits.** Uniformly for $q\in T$, there are $O(md)$ retained common sites and just $o(md)$ ordered pairs of different such sites sharing a strike phase at $q$. For the first bound apply the [uniform short sieve](#CH25.LEM002) to the indices through a sufficiently small fixed power of $p$. Each retained prime there forbids one phase per sign.

For the second bound write the two indices as $i,i+c$ and their signs as $s,s'$. A shared phase requires
$$
 q\mid D_c=2Yc+s'-s\ne0 .
$$
There are $O(1+m/q)$ differences $c$ in a single progression of step $q$. For each, the same short sieve applied to the two tests leaves at most
$$
 O\left(\frac{m}{\ell^2}
       \prod_{\substack{v\mid D_c\\ v>2\ \mathrm{prime}}}\left(1+\frac1{v-2}\right)\right)
$$
pairs. The two roots merge only at these prime divisors. The product above $\ell^2$ is bounded because $|D_c|=O(p^2)$. Expand the remaining product over odd squarefree $D$ supported through $\ell^2$. The progression has invertible slope $2Yq$ in $D_c$ modulo $D$. Hence $O((1+m/q)/D+1)$ terms have $D\mid D_c$. The sum of the products over $c$ is
$$
 \ll (1+m/q)\prod_{v>2}\left(1+\frac1{v(v-2)}\right)
       +\prod_{2<v\le\ell^2}\left(1+\frac1{v-2}\right)
 \ll 1+m/q+\log\ell ,
$$
with products over primes, using Mertens. This is $o(\ell)$ by the hypothesis on $h$. The pair assertion follows.

**A comparison at each retained label.** For $e_R=1$ condition on the complete event $e=1$. Hidden phases remain independent, uniform among $q-1$ choices at each prime. Define
$$
 D_r=\operatorname{TV}\big(\mathcal L(X_1+1,X_2\mid r,e=1),
                              \mathcal L(X_1,X_2\mid r,e=1)\big).
$$
The distance between the actual pair and the common pair at $r$ is exactly $d_TD_r$, since the terms with $e=0$ cancel. By reflection and the triangle inequality,
$$
 \eta_L\le 2d\,\mathbb E[D_r\mid e_R=1].
$$
For a lower bound at this same $r$ test the first count above any integer $k$. The tail difference is exactly $d_T\Pr(X_1=k\mid r,e=1)$, regardless of $e'$. On the disjoint labels where only $e'_R$ passes use the second coordinate. These two classes together have mass $(2+o(1))d_R$. We will bound $D_r$ from above and a single atom from below by the same leading quantity, uniformly at typical labels.

**What the unobserved phases can still do.** At a typical $r$ with $e_R=1$, the number $K_q$ of allowed phases hitting just one common site on row one and no other site of either common row satisfies $K_q=A_1+o(md)\sim md$. The pair estimate accounts for all nonisolated sites. The prohibited endpoint phase costs only $O(1+m/q)$ more. At least $q-1-O(md)$ phases hit nothing.

Put $g=\lfloor\sqrt h\rfloor$. We have $gmd=o(\min T)$ and $g\lambda=o(1)$. Group each isolated phase counted by $K_q$ with $g-1$ distinct unused no-hit phases as in [the example at seventeen](#SIGN.EX002). Draw independently at each prime, assigning each group or remaining singleton probability proportional to its size. Write $S_q$ for the set of row-one targets the draw can hit. A chosen group is free if its sole target occurs in no other $S_v$. Let $B$ count the free groups. The group probability is $gK_q/(q-1)$, and each other draw mentions a specified site with probability at most $g/(v-1)$. Therefore
$$
 \mathbb EB\sim g\mu,\qquad \operatorname{Var} B\ll g\mu .
$$
For the variance use the inequality
$$
 \operatorname{Var}Z\le\tfrac12\sum_q\mathbb E(Z-Z^{(q)})^2 ,
$$
where $Z^{(q)}$ replaces one independent draw by a fresh copy. Reveal the draws in order. The variance sums the mean squares of the orthogonal increments of the conditional mean. Each term is half the mean squared difference of two evaluations of that conditional mean, bounded by the displayed term by averaging over the same future draws before squaring. Replacing a draw changes $B$ by at most the combined sizes of its two target sets. Each site contributes at most one free group. The sum of squared strike counts over phases at $q$ is at most $A_1$ plus the number of ordered collisions. Giving a group the union of its possible targets increases the bound by at most $g$. Thus $\mathbb E|S_q|^2\ll gmd/q$, as needed.

Reveal all remaining choices except those inside free groups. Given this information $\mathcal H$, the second count is fixed and
$$
 X_1=C-\operatorname{Bin}(B,1/g),\qquad C\le A_1 ,
$$
with $C$ known. Each free target is distinct. The cost of a unit shift of a binomial variable equals its largest atom by unimodality and telescoping. Averaging this cost bounds $D_r$.

**Bounded $\mu$.** On a subsequence $\mu\to\tau<\infty$, we have $B/g\to\tau$ in probability by the two moment bounds. Also
$$
 0\le\mathbb E(A_1-C)
 =\mathbb E(A_1-X_1)-\mathbb EB/g
 \le A_1\sum_{q\in T}\frac1{q-1}-\mathbb EB/g=o(1).
$$
Thus $C=A_1$ with probability tending to one. The binomial masses at fixed integers converge in probability to the Poisson masses of mean $\tau$ by the binomial formula. A mode is $\lfloor(B+1)/g\rfloor$, so the largest mass converges to $b(\tau)$ even at a tie. Boundedness gives the upper estimate on averaging. For the matching lower estimate take $k=A_1-\lfloor\tau\rfloor$. This proves the visible share by the two tail tests.

**Diverging $\mu$.** Chebyshev at relative tolerance $(g\mu)^{-1/8}$ about $\mathbb E B$ gives $B\sim g\mu$ outside probability $O((g\mu)^{-3/4})=o(1/\sqrt\mu)$. The binomial variance is then asymptotic to $\mu$. For parameters $n,t$ with $v=nt(1-t)\to\infty$, the mass at any $j=nt+o(\sqrt v)$ is asymptotic to $1/\sqrt{2\pi v}$. Indeed with $x=j/n$, Stirling gives the factor $(2\pi nx(1-x))^{-1/2}$ times
$$
 \exp\left(-n\left[x\log(x/t)+(1-x)\log((1-x)/(1-t))\right]\right)
$$
up to relative $o(1)$. The bracket lies between zero and $(x-t)^2/(t(1-t))$ by the logarithm inequality. This proves the estimate, including at the mode. Averaging gives the required upper bound, since the atypical labels also cost $o(1/\sqrt\mu)$ after conditioning.

For the lower bound apply the same resampling inequality to $X_1$ using the actual hidden phases. The change is the difference of two nonnegative strike counts on sites passing the other tests. Its square is bounded by the sum of their squares. The raw strike count has second moment at most $(A_1+o(md))/(q-1)$ by the pair estimate. Hence
$$
 \operatorname{Var}(X_1\mid r,e=1)\le(1+o(1))\mu .
$$
But the expected conditional binomial variance is already $\mathbb EB(1-1/g)/g\sim\mu$. The law of total variance leaves only $o(\mu)$ for the variance of the conditional centre $C-B/g$. Take $k$ nearest the mean of $X_1$ given $r,e=1$. With probability tending to one the centre is within $o(\sqrt\mu)$ of $k$. Apply the same binomial estimate at $C-k$ and average on this event alone. The atom is at least $(1-o(1))/\sqrt{2\pi\mu}$. This proves the visible share since $b(\mu)\sim1/\sqrt{2\pi\mu}$ by Stirling. Subsequences cover every sequence of means.

**A single lost label can matter.** It remains to measure the lost share when $\mu\to0$, since subtracting two equivalents of size one would lose the answer. At a typical $r$ with just $e_R=1$, the conditional full-label defect is $d_T$ and the visible defect is $d_TD_r$. The overlap $1-D_r$ is at most the conditional probability of a deletion on row one, bounded by $(1+o(1))\mu$. Conversely, given $r,e=1$, no hidden strike on either common row has probability $1-O(\mu)$. Exactly one isolated row-one hit with no other hit has probability
$$
 (1+O(\mu))\sum_{q\in T}K_q/(q-1)\sim\mu .
$$
These events give two adjacent atoms with the same second count. The smaller mass contributes to the overlap, proving $1-D_r\sim\mu$. The reflected case is identical. If either retained endpoint passes, even at an atypical label or a double pass, the conditional loss is $O(\mu)$. Indeed with probability $1-O(\mu)$ no hidden strike hits either common row or either endpoint, by the uniform upper count. The two observed pairs then occupy distinct fixed atoms. The exceptional labels with some endpoint passing have mass $o(d_R)$ after the typical single-pass cases are removed. Labels where neither endpoint passes cost nothing. Thus $\eta_M-\eta_L\sim2d\mu$, giving the second equivalent since $1-b(\mu)\sim\mu$. ∎

## SIGN.THM004 · The least leading coefficient on the full Proth shape

So far we fixed one exponent. Restore all exponents of $k2^n+1$ with $k$ odd and $0<k<2^n$. Now count the occupied nonzero residue classes over the prime axes through $p$ in $p<F<p^2$. The [footprint theorem](#TARIFF.THM007) gives the total $J$ to leading order as $C(x)p^2/\log p$, with $x=2^{\lfloor\log_2p\rfloor}/p$. The full range satisfies
$$
 .48061<\min_{1/2\le x\le1}C(x)<.48062,\qquad
 \max C=1/2 .
$$
Only the endpoints attain the maximum. These extrema are respectively the limit inferior and limit superior of $J\log p/p^2$. Thus the position of $p$ between consecutive powers of two still matters after adding all smaller rows.

![At a fixed dyadic position some smaller exponent strips cover the gap. The leading coefficient of the entire shape approaches one half at the two ends of the dyadic range.](../Figures/proth.svg)

**Proof.** In the formula of the footprint theorem let $C_K$ retain just the first $K$ families of strips. The omitted widths sum to at most $x/2^{K+1}$ at each $s$, so
$$
 0\le C-C_K\le x(1-x)2^{-K-2}.
$$
Each finite area varies continuously by integration of bounded indicators whose moving boundaries have area zero. Hence $C$ is continuous. By the prime number theorem the ratios $x$ approach every point of the closed interval along subsequences, since every fixed open subinterval of ratios eventually contains a prime in each dyadic range. This proves the assertion about the two limits.

In a slice $s$ write $r$ for position, $u=1-r/s$ and $A=x/s$. The interval to cover starts at $u=0$ and has length $L=(1-\max(x,1/x-s)/s)_+$. Each level $i$ consists of intervals ending at the odd grid points $a=j/2^i$, of width $A/4^i$. At either endpoint of the range of $x$ the area to cover is zero. For any interior $x$ and $s$ sufficiently near one, $L>0$. Choose a dyadic $B=2^{-n}\le\min(L,1/4)$. Inside $[0,B]$ levels below $n$ cover no length because $2^{-i}-4^{-i}\ge B$ there. Level $n$ covers at most $B^2$. Each later level has $2^{i-n-1}$ ends up to $B$ and none beyond $B$ can reach it. They cover at most another $B^2/2$ in total. Some positive length is therefore missed in each such slice, proving strictness.

**A rational certificate for the minimum.** Up to boundaries, the uncovered part through level $K$ is
$$
 0\le u\le1/2,\qquad x\le A\le\min\{x^2(2-u),B_K(u)\},\qquad
 B_K(u)=\min\big(\{1-u\}\cup\{4^i(a-u):a>u,\ i\le K\}\big),
$$
where $a$ runs over the odd grid points above. The first two upper limits on $A$ come from $r\ge1/x-s$ and $r\ge x$. The other limits prevent coverage by the strips. Integrating the area element $x^2\,du\,dA/A^3$ gives
$$
 C_K(x)=\frac12-\frac14\int_0^{1/2}
 \left[1-\max\left(\frac{x^2}{B_K(u)^2},\frac1{x^2(2-u)^2}\right)\right]_+du .
$$

On each open dyadic cell of width $2^{-K}$ only the nearest grid point on the right at each level matters. Follow the lowest affine line to the next intersection, choosing the fastest falling line at a tie. For a lower bound valid throughout $l\le x\le h$, replace $x$ by $l$ in the first fraction and by $h$ in the second. On a segment $B_K=a-bu$ keep only $u<\min((a-l)/b,2-1/h)$. The second fraction dominates to the left of $(a-2lh)/(b-lh)$ and the first to its right. On either part use, for positive affine $F$,
$$
 \int_v^w(1-t^2/F(u)^2)\,du=(w-v)\left(1-\frac{t^2}{F(v)F(w)}\right).
$$

Start with $[1/2,1]$ at depth zero. Bisect whenever the lower bound is at most $.48061$. Use levels $K=3,5,7,9,11$ through depths $5,8,10,12,14$ respectively. The [exact calculation](#proth-enclosure) visits $17,42,68,114,152$ intervals in these five groups. All 197 terminal intervals pass. At $x=6727/10000$ the same calculation with $l=h=x$ gives
$$
 .48061586538<C_{14}(x)<.48061586539 .
$$
Restoring even the entire omitted width gives $C(x)<.480619225$. This certifies the value range without locating a unique minimizer. ∎

## Discrepancy blowout chart for the two signs

| Problem | Volume | Reference | Log term | Required input | Loss or comparison |
|---|---|---|---|---|---|
| [At five](#chart-sign-five) | Fifteen shifts | Exchange counts | None | Retain label modulo three | Defect increases from $5/15$ to $8/15$ |
| [Endpoints](#chart-sign-endpoints) | One exponent | Reflected index | $\log_2p$ | $Y=2^{\lceil\log_2p\rceil}$ | Only $p=Y-1,Y/2+1$ break the exchange |
| [Labels](#chart-sign-label) | $L\mid M$ | Exchange complete records | None | Endpoint overlap $J$ | $\eta_1\le\eta_L\le2d-J$ at a break |
| [One prime](#chart-sign-prime) | Same exceptional slice | Full resolution | None | Test $q\mid\Delta$ | Drop $\eta_M/q$ or $2(d-J)/q$ |
| [At zero](#chart-sign-origin) | $p=23$ | Exact symmetry in law | None | Prescribed shift | Unequal counts |
| [Conditioning](#chart-sign-divisor) | $m$ neighbours | One endpoint passes | None | Random divisor $D_*$ | Leading term $md\Pr(D_*>m)$ with explicit error |
| [Full wheel](#chart-sign-limit) | $m\asymp p$ | Odd primes through $p$ | $\log p$ | Conditional variance | Ratio to $md$ tends to $1-e^{-\gamma}$ |
| [Count floor](#chart-sign-floor) | Broken endpoint | Hidden labels | $\log p$ | Conditional atom | $\eta_1\gg1/\sqrt{p\log p}$ |
| [Hidden primes](#chart-sign-hidden) | $z=p/\sqrt{\log p}$ | Keep labels through $z$ | $\log\log p$ | Isolated strikes | $\eta_L\ll1/\sqrt{p\log\log p}$ |
| [At seventeen](#chart-sign-seventeen) | Retained label $6\bmod105$ | Extra minus site passes | None | Three hidden tests | Unit shift costs $7/12$ |
| [Any late set](#chart-sign-peak) | $h\to\infty$ | Full defect $\eta_M$ | $\log p$ | Hidden hit mean $\mu$ | Visible share $\sim b(\mu)$ |
| [First lost mass](#chart-sign-loss) | $\mu\to0$, $T$ nonempty | Retain all other labels | $\log p$ | Isolate one strike | Lost share $\sim\mu$ |
| [Many hidden strikes](#chart-sign-many) | $\mu\to\infty$ | Full defect $\eta_M$ | $\log p$ | Conditional variance | Visible share $\sim1/\sqrt{2\pi\mu}$ |
| [Hidden band](#chart-sign-band) | Hide primes above $p(\log\log p)^2/\log p$ | Full odd wheel | $\log\log p$ | Free groups | $\eta_1\le(1+o(1))2e^{-\gamma/2}/\sqrt{\pi m\log\log p}$ |
| [Exact order](#chart-sign-size) | Unbounded exceptional sequence if any | Counts alone | $\log p$ | Close the gap | Open |
| [Full Proth shape](#chart-sign-proth) | All exponents | Occupied classes | $\log p$ | Rational enclosure | $.48061<\min C<.48062$ |
| [Both edges](#chart-sign-edge) | Dyadic position $x$ | Full footprint | $\log_2 p$ | Missed strips | $C=1/2$ only at $1/2,1$ |
