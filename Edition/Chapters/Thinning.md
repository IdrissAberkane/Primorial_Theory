# When do the surviving sites become exchangeable?

Consider the two lists $n2^n+1$ and $n2^n-1$. Add the **same** integer to every entry. Test the shifted values for divisibility by the small primes. We can observe two counts, or keep the name of every site that passes. The two counts can be perfectly exchangeable even when the labelled sites disclose which sign we tested.

We will see exactly how much of the prime history must be known before **every permutation of the remaining labels** nearly preserves their final law. The answer for these sparse lists will come from pairs. It requires no assumption that the integers in the window were sampled independently.

## THIN.EX001 · Four sites at five

In $5<F\le25$ the two rows are $(9,25)$ and $(7,23)$. Both use the indices 2 and 3. At zero the counts are $(0,2)$. Give the shift $u$ the uniform law modulo 30. Odd shifts erase both rows. Over the fifteen even shifts the count pairs have the following multiplicities.
$$
\begin{array}{c|rrrrrrr}
\text{counts}&(1,1)&(2,1)&(1,2)&(0,2)&(2,0)&(1,0)&(0,1)\\
\text{shifts}&7&2&2&1&1&1&1
\end{array}
$$
The reflection $u\mapsto-32-u$ exchanges the two rows **and reverses each row**. Paired values sum to 32. The counts can be exchanged freely.

Still conditioning on an even shift, keep the index. Swap $9$ with $7$ and $25$ with $23$. The law of the four pass bits changes by $7/15$ in total variation, half the sum of absolute changes in probabilities. To check the number, first read $u$ modulo six. At $0,2,4$ the lists left are respectively $(25,7,23)$, $(9,23)$ and $(9,25,7)$. In each list the remaining residues modulo five are distinct. Delete each possible single site with probability $1/5$ and delete none with the remaining probability. Mix the three lists with equal weights and compare with the swapped list. In particular **after each history through three**, every permutation of the live sites preserves their law.

![Four outputs, three early histories and one last choice modulo five. The names of the passing sites retain information that disappears in the two row totals.](../Figures/thinning.svg)

Here the interval includes its right endpoint because the test at five must reject $25$. The [footprint](#TARIFF.THM007) uses a strict upper endpoint. The [fixed coefficient slice](#signs) moves the coefficient index. We have moved the output.

## THIN.LEM001 · The finite law left by a history

Let $S$ be the set of $N$ labels still present. Each later clock $q$ chooses a random strike set on $S$, independently between clocks. At one clock the labels may be arbitrarily dependent. Write $X\subseteq S$ for the final set, $K=|X|$ and
$$
 W(A)=\Pr(A\subseteq X)=\prod_q\Pr(q\text{ strikes no member of }A),\qquad A\subseteq S.
$$
An empty product equals one. For a common uniform translation and forbidden residue sets $T_{iq}$ for each label $i$, the local factor is $1-|\bigcup_{i\in A}T_{iq}|/q$.

The full group of permutations of $S$ preserving the law is the stabilizer of this finite table,
$$
 \Gamma=\{\pi: W(\pi A)=W(A)\ \text{for all }A\subseteq S\}.
$$
The law is exchangeable exactly when $W$ depends only on the cardinality of $A$. Indeed, a law-preserving permutation preserves every inclusion probability. Conversely inclusion and exclusion recover
$$
 \Pr(X=A)=\sum_{B\supseteq A}(-1)^{|B|-|A|}W(B).
$$
Permutations commute with this sum. The full symmetric group is transitive on sets of each size. ∎

**The FINOGA reading.** Galois asks which motions are available on the arithmetic labels. The group above acts on observations. A permutation in it need not come from an arithmetic motion. Noether keeps track of what these permutations preserve. For example, summing $W(A)$ over ordered pairs gives $\mathbb E[K(K-1)]$. De Finetti asks whether the individual readings can be exchanged. The [twin wheel](#EXCH.THM001) has a special rigidity in which the pair table already determines the group. In general pair data alone need not determine the law. The next estimate gives a quantitative use for them.

For the law $P$ of $X$ put
$$
 \epsilon(P)=\max_{\pi}\operatorname{TV}(P,\pi_*P),\qquad
 D(P)=\inf_{Q\ \text{exchangeable}}\operatorname{TV}(P,Q).
$$
Both distances refer to all $N$ sites at once. Averaging $P$ over the permutations, then using the triangle inequality with any exchangeable $Q$, gives
$$
 D(P)\le\epsilon(P)\le2D(P).
$$
A single swap can be almost invisible just because the individual pass probability is small.

**Back to the four sites.** Given even parity the group consists of the independent swaps inside $\{9,23\}$ and $\{25,7\}$. Among all 24 permutations the [finite table](#thinning-certificate) gives defects $0,2/5,7/15$ with multiplicities $4,16,4$. The distance $D$ is $3/10$. In fifteenths the sorted atom masses among singletons, pairs and triples are
$$
 (0,0,1,1),\qquad (1,1,1,1,2,3),\qquad (0,0,2,2).
$$
Empty and full sets have no mass. To maximize overlap assign constant mass within each size. The first six units on pairs each buy one unit of overlap. Beyond those six every unit buys at most half a unit. Put four on singletons and five on triples to attain this bound. The common mass is $(6+9/2)/15$.

## THIN.THM001 · From two strikes to the law of the whole survivor set

Suppose each site has strike probability $a_q<1$ on clock $q$. Put $d=\prod_q(1-a_q)$. Compare the actual law $P$ with $Q_d$, which keeps each of the $N$ sites independently with probability $d$. Both have mean count $Nd$.

Order the clocks. For $i\ne j$ let $b_q(i,j)$ be the probability that $q$ strikes **both**. Let $S_{<q}$ be the true set before $q$, $N_{<q}=|S_{<q}|$ and $d_{>q}=\prod_{r>q}(1-a_r)$. Write $(m)_2=m(m-1)$. Then
$$
\begin{aligned}
 \operatorname{TV}(P,Q_d)
 &\le B=\sum_q d_{>q}^2\,
     \mathbb E\sum_{\substack{i,j\in S_{<q}\\i\ne j}}
                       (b_q(i,j)+a_q^2)\\
 &=\operatorname{Var} K-Nd(1-d)
       +2\sum_q(a_qd_{>q})^2\,\mathbb E (N_{<q})_2 .
\end{aligned}
$$
The inner sum counts ordered pairs. The same $B$ bounds the sum over ordered distinct pairs of $|\Pr(i,j\in X)-d^2|$.

**Proof.** Two laws on strike sets with equal one-site probabilities differ on empty and singleton sets only as much as their larger sets require. For their signed difference $v$,
$$
 v(\{i\})=-\sum_{A\ni i,\ |A|\ge2}v(A),\qquad
 v(\varnothing)=\sum_{|A|\ge2}(|A|-1)v(A).
$$
Half the sum of absolute differences is at most $\sum_{|A|\ge2}|A|\,|v(A)|$. Replace $|A|$ by $(|A|)_2$ and $|v|$ by the sum of the two laws. This gives the sum of the two expected ordered pair counts struck.

Replace the clocks **from last to first** by independent strikes across sites. At step $q$ hold all other choices fixed. The sites on which a change can matter are those in $S_{<q}$ also kept by the independent later clocks. Each pair there has paid the factor $d_{>q}^2$. Apply the preceding comparison on these sites and sum the steps by the triangle inequality. This proves the bound.

For an ordered pair, the difference between true and independent joint passage at this step is exactly $b_q(i,j)-a_q^2$, multiplied by the probability of passing the other clocks. Summing absolute values gives the asserted pair bound. Summing with signs instead gives $\mathbb E(K)_2-(N)_2d^2=\operatorname{Var}K-Nd(1-d)$. Restoring twice the independent double charges gives the displayed identity for $B$. ∎

**One clock.** For two distinct residues with one forbidden shift each and $a=1/q$, simultaneous removal is impossible. The variance difference is $-2a^2$. The correction is $4a^2$. The true total variation is exactly $2a^2$. Dropping the correction would even give the wrong sign.

## THIN.COR001 · A test using just the final variance

If every $a_q<1/2$, set
$$
 c_*=\prod_q\left(1-\frac{a_q^2}{(1-a_q)^2}\right)>0.
$$
Then
$$
 \boxed{\quad \operatorname{TV}(P,Q_d)\le
 \operatorname{Var}K-Nd(1-d)+2(c_*^{-1}-1)\mathbb E(K)_2 .\quad}
$$

**Proof.** Every pair survives a clock with probability at least $1-2a_q$. With $c_{\ge q}$ the corresponding suffix product in $c_*$ this gives
$$
 \mathbb E(K)_2\ge\mathbb E(N_{<q})_2\,(1-a_q)^2d_{>q}^2 c_{\ge q}.
$$
Multiply by $(a_q/(1-a_q))^2/c_{\ge q}$ and sum. The multipliers telescope since each equals $1/c_{\ge q}-1/c_{>q}$. Use [the pair bound](#THIN.THM001). ∎

With one forbidden residue per site at primes $q>y\ge2$ the factor $c_*$ is at least $1-1/\lfloor y\rfloor$ by multiplying over **all** integers above $y$. At bounded mean, if $y\to\infty$ and the variance is at most the independent variance plus $o(1)$, the entire labelled law approaches the independent one. Indeed the second factorial moment stays bounded. A bounded number of exclusions per prime also gives $c_*\to1$ as long as each clock treats all live sites with the same marginal probability.

**Which variance?** These are counts on random completions of one fixed history. The [variance at zero](#ZERO.THM001) samples physical centres with the prime labels already fixed. Its excess uses a different reference. A bound for the first variance cannot be substituted into the second identity.

## THIN.LEM002 · How a short index interval sees the small primes

Fix an integer $b\ge2$ and a finite nonempty list of distinct fixed integer offsets $a$. Write
$$
 F_a(n)=n b^n+a,\qquad
 \mathcal I_a=\{n\ge1:z<F_a(n)\le z^2\},\qquad H=\log z .
$$
Each index string has length $L_a\sim H/\log b$, by taking logs at the two endpoints. The outputs in the combined list are distinct for large $z$ because the gaps of $nb^n$ tend to infinity. A uniform shift $u\bmod z\#$ tests each output against the primes through $z$. Each prime $q\mid b$ either kills the entire row $a$ or lets it through according as $u+a$ is zero or nonzero modulo $q$. Call a row passing these tests **active**.

For primes $q\nmid b$ through $x$, prescribe arbitrary shifts. In a single row let $L$ be its index length and $V$ the product of $1-1/q$ on the tested primes. We may omit primes. We may also require one particular output residue at an additional prime $r\nmid b$ outside those tests with $r\le 2x$. Write $r=1$ for no additional requirement. For every fixed $\delta>0$ there is $\alpha>0$ such that, uniformly for $2\le x\le H^\alpha$, the number passing these conditions is
$$
 (1+O(\delta))\,LV/r
$$
with error at most $\delta LV/r$ for sufficiently large $H$. In particular the relative error tends to zero when $\log x=o(\log H)$.

**Proof.** For any squarefree product $m$ of primes not dividing $b$, a simultaneous prescription of one output residue at each factor has density $1/m$ on a period dividing
$$
 P_m=\operatorname{lcm}_{q\mid m}q(q-1)\le m^2 .
$$
For the largest prime $q$ in $m$, $q$ occurs once in $P_m$. Given $n\bmod P_m/q$, the value of $b^n\bmod q$ is fixed, the smaller readings are fixed and $n\bmod q$ ranges uniformly. The output is affine with unit slope in this last coordinate. Remove $q$ and repeat, using that the smaller period divides $P_m/q$. A partial period therefore costs at most $P_m/m\le m$ in counting error. In particular a selection of strikes of product $d$ together with the extra cell costs at most $rd$.

Here are the details of the [block truncation](#CH25.LEM002) with this larger rounding error. Split the tests into $x^{2^{-i-1}}<q\le x^{2^{-i}}$ for $i\ge0$. In block $i$ truncate inclusion and exclusion after degree $m_i-1$ with $m_i=m_0+2i$ and $m_0$ odd. This gives a nonnegative upper count $U_i$ at a site. The gap down to the next lower count is the degree-$m_i$ sum $D_i$. If $A_i$ indicates passage in the block then
$$
 0\le \prod_i U_i-\prod_i A_i\le\sum_i D_i\prod_{j\ne i}U_j .
$$
In the product model each block has bounded reciprocal sum and inverse passage probability by Mertens. Hence $\mathbb E D_i/\mathbb E A_i\le C^{m_i+1}/m_i!$ for an absolute $C$. Independence between blocks makes both relative errors arbitrarily small with a fixed large $m_0$, since $\prod(1+t_i)\le\exp(\sum t_i)$ for the nonnegative ratios $t_i$. The extra cell contributes a common factor $1/r$.

In the expansions each selection has $d\le x^{2m_0+4}$, by summing $m_i2^{-i}$. It occurs at most once in the upper product and at most once in the correction, where the full-degree block is unique. The total rounding error is $O(r x^{4m_0+8})$ by summing $rd$ over all integers to that bound on $d$. Take $\alpha(4m_0+10)<1$. Since $V\gg1/\log(2x)$, this error is $o(LV/r)$. ∎

**One explicit range.** We may take $\alpha=1/40$ at tolerance $1/2$. Choose a fixed $Q$ so large that every block with lower edge above $Q$ has reciprocal sum at most one and inverse passage probability at most three, using Mertens. Treat the remaining primes, all at most $Q^2$, by exact expansion. With $m_0=5$ the sum of relative block gaps is at most $3\sum_{s\ge5}1/s!<.03$. The fixed small primes cost only a constant factor in rounding and $4m_0+10=30<40$.

## THIN.LEM003 · Pairs that one prime can remove together

For $q\nmid b$, the number of ordered distinct output pairs coinciding modulo $q$ is $O(H^2/q+H)$. For any two different outputs the sum of $\log q$ over their coincident primes is at most $2H$.

**Proof.** In one row, compare $m$ with $m+j$, $j>0$. Coincidence requires
$$
 (b^j-1)m+jb^j\equiv0\pmod q .
$$
Unless $b^j=1\bmod q$ this leaves $O(H/q+1)$ choices for $m$. In the exceptional case $q\mid j$ is necessary, giving $O(H/q)$ differences with $O(H)$ choices each. Including the diagonal still gives the stated order. The cross count for two rows is the dot product of their residue histograms, bounded by the geometric mean of the two diagonal-inclusive counts. Sum over the fixed list. For the last assertion every such prime divides a nonzero difference smaller than $z^2$. ∎

## THIN.THM002 · Independent thinning after an arbitrary prefix

Prescribe $u$ through $y$, with $\max(2,b)\le y\le z$. The remaining prime coordinates are independent uniform residues. Let $S_y$ be the actual set of labels left and $P_y$ the conditional law of the **whole final subset** of $S_y$. Put
$$
 d_y=\prod_{y<q\le z}(1-1/q),\qquad
 e_y=\operatorname{TV}(P_y,Q_{d_y}).
$$
Here $Q_{d_y}$ keeps every label of $S_y$ independently. Uniformly over every prescribed prefix,
$$
 \boxed{\quad e_y\ll \frac{\log(2y)}{y}+\frac{(\log H)^2}{H}.\quad}
$$
For $\beta=1/80$ and all $y\le H^\beta$ this improves to
$$
 e_y\ll 1/(y\log y).
$$
The implied constants may depend on the fixed base and offsets. Both estimates hold for the sum of absolute errors of the ordered two-site probabilities as well.

**Proof.** In [the replacement bound](#THIN.THM001), the strike probability at $q$ is $1/q$. Simultaneous removal of two sites costs $1/q$ if their outputs agree modulo $q$ and is impossible otherwise. The independent remaining probability is $d_q\ll(\log q)/H$ by Mertens.

For $y<q\le H$ use the unrestricted [pair counts](#THIN.LEM003). The charge per prime is $O((\log q)^2/q^2)$. The sum is $O(\log(2y)/y)$ by the prime number theorem and partial summation. For $H<q\le H^2$ there are $O(H)$ coincident pairs and $O(H^2)$ pairs in total. The charge is at most a constant times
$$
 (\log H)^2\left(\frac1{Hq}+\frac1{q^2}\right).
$$
The sum of prime reciprocals over this range is bounded. Above $H^2$ sum over pairs first. For each nonzero difference $\Delta$,
$$
 \sum_{q>H^2,\ q\mid\Delta}\frac{(\log q)^2}{q}
 \le\frac{2\log H}{H^2}\sum_{q\mid\Delta}\log q
 \le\frac{4\log H}H.
$$
The $O(H^2)$ pairs cancel the $H^{-2}$ from $d_q^2$. The independent term uses the same convergent sum as in the first range.

For the sharper estimate use $\alpha=1/40$ from [the short interval lemma](#THIN.LEM002) with tolerance $1/2$. Apply it at $x=q$ with tests strictly below $q$. Up to $H^\alpha$ every earlier history gives $O(H/\log q)$ live sites and each residue at $q$ holds $O(H/(q\log q))$ of them. Thus the number of coincident pairs is $O(H^2/(q\log^2q))$. Each prime now costs $O(1/q^2)$. The sum above $y$ is $O(1/(y\log y))$. The previous bound above $H^\alpha$ is smaller for $y\le H^\beta$ with $\beta=\alpha/2$. ∎

**What the result predicts.** With an arbitrarily biased prefix one must keep the actual $S_y$. If $y$ tends to infinity, every permutation of those labels has vanishing defect. Taking $y=z$ gives the trivial deterministic law on the labels already left. A Poisson statement needs a separate estimate for their number and a small final passage probability.

## THIN.COR002 · Counts after every short history

For the fixed base and offsets let
$$
 V_b=\prod_{q\mid b}(1-1/q),\qquad
 c_b=\frac{e^{-\gamma}}{\log b},\qquad
 \lambda_b=c_b/V_b .
$$
Keep $\max(2,b)\le y\le z$. If $\log y=o(\log H)$ then, uniformly after **every** prescribed history through $y$, the final counts on the active rows approach independent Poisson variables of mean $\lambda_b$ in total variation. All other counts are zero. The first and second moments also converge.

**Proof.** First suppose $y\to\infty$. Each active row has
$$
 N_a=(1+o(1))L_a\prod_{\substack{q\le y\\q\nmid b}}(1-1/q)
$$
by [the index estimate](#THIN.LEM002). Thus $N_a d_y\to\lambda_b$ and $d_y\to0$. Apply [independent thinning](#THIN.THM002). For the independent model each count is binomial. The mass at any fixed $j$ tends to $e^{-\lambda_b}\lambda_b^j/j!$ by expanding the binomial formula. Bounded first moments control the tails, giving total variation convergence for the fixed list. Actual first moments are exact. The ordered pair error in the same theorem controls each second factorial moment and every cross moment.

For any smaller or bounded prefix, first reveal up to $\max(y,\log H)$ instead. The set of active rows depends only on the already known primes dividing $b$. All completions to the enlarged prefix have the same limits with uniform errors. Average them. ∎

**At base two.** Return to the offsets $+1,-1$. Conditional on even shift the limiting means are both $2c_2$. With an odd shift the two counts vanish together. Thus for the original uniform translation,
$$
 \Pr(K_+=K_-=0)\longrightarrow \frac{1+e^{-4c_2}}2,\qquad
 \operatorname{Cov}(K_+,K_-)\longrightarrow c_2^2 .
$$
With offsets of opposite parity only one row can be active, giving limiting covariance $-c_2^2$. For general offsets $a,a'$ the limiting covariance for two distinct rows is
$$
 \lambda_b^2\prod_{q\mid b}\left(1-\frac{\#\{a\bmod q,a'\bmod q\}}q\right)-c_b^2
$$
where the cardinality counts distinct residues. The mixture comes from a finite set of prime labels. In particular removing each of the two Cullen and Woodall populations is easier jointly than multiplication of the two unconditional void probabilities would suggest. At zero the shift is prescribed through **every** prime, so neither of the [two physical questions](#chart-thin-physical) follows from this law.

## THIN.THM003 · The exact threshold for exchanging all the labels

Again take $\max(2,b)\le y\le z$ and assume at least one row is active. For the surviving labels after a prescription through $y$, the maximum defect $\epsilon(P_y)$ tends to zero **if and only if** $y\to\infty$. For $y\to\infty$ with $y\le H^{1/80}$, uniformly over the prescriptions,
$$
 \boxed{\quad
 D(P_y)\asymp\epsilon(P_y)\asymp e_y\asymp \frac1{y\log y} .
 \quad}
$$
This distinguishes the full labelled observation from [the counts](#THIN.COR002), whose limits are already independent on the active rows at a fixed prefix.

**A bounded prefix.** Pass to a subsequence with the prefix and phases fixed. Take one active row and one fixed prime $r>y$. Its early survivors are asymptotically uniform in the $r$ output residues by the full-period calculation in [the index lemma](#THIN.LEM002), applied to this fixed list including $r$. The actual final set must miss at least one residue. Now permute just that row uniformly. The probability of retaining at least $r$ members is bounded below by the Poisson limit. Given such a count, the first $r$ of a random ordering of the permuted survivors fill all residues with probability $r!/r^r+o(1)$. Thus the symmetrized law differs from the original by a positive amount. At least one permutation must do that much. The converse and all upper bounds follow from [the thinning estimate](#THIN.THM002).

**A growing prefix.** Put $\mu=|S_y|d_y$. By the short index estimate and Mertens, $\mu$ is bounded above and away from zero throughout $y\le H^{1/80}$ with at least one active row. The [pair calculation in the next chapter](#LABEL.THM003) gives the common equivalent $\mu^2/(2y\log y)$ for the three distances. It uses only the estimates already proved above. This supplies the lower bound. ∎

Here is the test behind the calculation. Mark any pairs whose outputs coincide at one of the chosen later primes. Let $\pi$ be the fraction of all pairs so marked. The score
$$
 Z=\mathbf1_{\{\text{exactly two survive and they match}\}}
       -\pi\,\mathbf1_{\{\text{exactly two survive}\}}
$$
has range of length at most one. Under any exchangeable law its mean is zero, because given two survivors every pair is equally likely. The same test works after an additional independent thinning. In the [sharp estimate](#LABEL.THM003) the score is extended to every small number of survivors.

**The detector at five.** On the four labels at the start of this chapter take $q=3$, condition only on even shift and keep every final site. The only possible match is $25,7$. Exactly two sites survive on nine of the fifteen shifts. That pair alone survives twice, against $9/6$ occurrences expected under a uniform relabelling of each final set. The score therefore has mean $1/30$.

**Why the order matters.** A particular transposition at fixed $y$ has defect at most $2d_y$, because it cannot be detected if both sites fail. This tends to zero even where the maximum over the group stays positive. The gap between those statements is why we specify the group, the labels and the observation before asking how much mixing has occurred.

## Discrepancy blowout chart for the surviving labels

| Problem | Volume | Reference | Log term | Required input | Loss or comparison |
|---|---|---|---|---|---|
| [Four sites](#chart-thin-four) | $5<F\le25$ | Even shifts | None | Retain indices | Defect $7/15$ |
| [Finite group](#chart-thin-group) | Any surviving set | All inclusion probabilities | None | Preserve the table | Exact group of the law |
| [Replacement](#chart-thin-pair) | Independent clocks | Equal site marginals | None | Expected double strikes | TV at most $B$ |
| [Variance](#chart-thin-variance) | Final subset of $N$ sites | Binomial count | None | All $a_q<1/2$ | Add the suffix correction |
| [Short history](#chart-thin-index) | $n b^n+a$ | Active row | $H=\log z$ | One prescribed cell | Uniform relative estimate |
| [Coincidences](#chart-thin-difference) | Two output labels | Common prime | $2H$ | Fixed distinct offsets | $O(H^2/q+H)$ coincident pairs |
| [All surviving labels](#chart-thin-full) | One common address | Independent thinning | $\log y$ | Arbitrary prefix | $e_y\ll\log(2y)/y+(\log H)^2/H$ |
| [Active counts](#chart-thin-counts) | $\log y=o(\log H)$ | Independent Poisson | $H=\log z$ | Each prime of the base known | Mean $\lambda_b$ per active row |
| [Two signs](#chart-thin-joint) | Cullen and Woodall | One additive shift | $\log 2$ | Retain parity | Joint void tends to $(1+e^{-4c_2})/2$ |
| [Covariance](#chart-thin-cov) | Two offsets | Uniform shift | $\log b$ | Joint activation probability | Both signs of dependence occur |
| [Exchange threshold](#chart-thin-exchange) | At least one active row | Every permutation | $\log y$ | $y\to\infty$ | Necessary and sufficient |
| [Sharp rate](#chart-thin-sharp) | $y\to\infty$, $y\le H^{1/80}$ | Nearest exchangeable law | $\log y$ | Count matching pairs | Order $1/(y\log y)$ |
| [Physical origin](#chart-thin-physical) | Both original rows | Zero through $z$ | $\log z$ | One prescribed address | Unbounded primality questions open |
