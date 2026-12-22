# Can an exchange detect a single surviving pair?

Two observers each count the marks in thirteen consecutive places. The second observer starts one place later. Keep the two answers together. **Could you tell if I swapped them?**

On a full wheel with the starting point hidden, the answer is always no. Even a wheel with all its marks crowded together passes this exchangeability test. Reveal just one residue of the starting point and the same experiment can count every surviving twin in a prescribed interval.

![An exchange of two thirteen-place counts on the wheel of 210. Keeping the centre modulo six separates opposite crossings that had cancelled in the pooled sample.](../Figures/profiles.svg)

## PROBE.LEM001 · Which exchanges the observation hides

Let $F$ be any zero-one mask of period $P$. For a probe of length $h\ge1$ put
$$
 C_h(x)=\sum_{j=0}^{h-1}F(x+j),\qquad
 A=C_h(X),\quad B=C_h(X+1).
$$
The random launch $X$ has any law. Retain a finite label $Z$ of the trial. Measure the failure of exchangeability by
$$
 \eta_Z=\operatorname{TV}\bigl(\mathcal L(Z,A,B),\mathcal L(Z,B,A)\bigr).
$$
The swap fixes the label. For each label $z$ and level $1\le k\le h$ put
$$
 a_{zk}=\Pr(Z=z,A=k,B=k-1),\qquad
 b_{zk}=\Pr(Z=z,A=k-1,B=k).
$$
Then
$$
 \boxed{\begin{aligned}
 \eta_Z &=\sum_{z,k}|a_{zk}-b_{zk}|\\
 &=\Pr(F(X)\ne F(X+h))-2\sum_{z,k}\min(a_{zk},b_{zk}).
 \end{aligned}}
$$

**Proof.** Sliding by one place conserves every interior contribution. Hence
$$
 A-B=F(X)-F(X+h).
$$
Only neighbours can differ. The two orientations of each crossing contribute one absolute difference to total variation. This proves both formulas. Refining a label increases the defect weakly by the triangle inequality. The increase is strict exactly when some parent at one level splits into children with net crossings of both signs. This is the [projection identity](#CH27.PROP008) applied to the two threshold events, level by level. ∎

**Erase the label.** The signed crossing at level $k$ equals $\Pr(A\ge k)-\Pr(B\ge k)$. Under uniform cyclic sampling these probabilities coincide at every level. For $X$ uniform on $[a,a+L)$ they telescope to the difference of the two endpoint indicators divided by $L$. Consequently
$$
 \eta_{\mathrm{hidden}}=\frac{|C_h(a)-C_h(a+L)|}{L}.
$$
Only the boundary can be seen in this reading. At $h=L$ the numerator is exactly the adjacent count contrast in [the two quadratic readings](#NOISE.LEM001).

## PROBE.THM001 · An exchange defect equal to the surviving mass

Suppose $F$ can pass only in one class $b\bmod m$, where $m\mid P$. Take $m\nmid h$. On any launch law supported in that class,
$$
 \boxed{\qquad \operatorname{TV}(\mathcal L(A,B),\mathcal L(B,A))
             =\Pr(F(X)=1).\qquad}
$$

Indeed $F(X+h)=0$. Every off-diagonal pair has the same orientation. [The crossing formula](#PROBE.LEM001) counts the survivors with their actual weights. Under full cyclic Haar, with $d$ the density of $F$, the answer is $md$ **conditional** on the class. If we keep the residue label on **all** trials instead, the two possible directions have distinct labels $b$ and $b-h$, each with crossing mass $d$. Thus the three defects are $0,2d,md$ for hidden, labelled and conditional sampling.

**At the physical origin.** Use the [twin centres](#zero-setting) in $W=[p+2,p^2)$ and the fixed wheel through $p\ge3$. Let $B_6$ be the multiples of six in $W$. Every pass is in $B_6$. Draw $X$ uniformly from $B_6$ when nonempty. For any $h$ not divisible by six, the defect is the number $T$ of actual twins divided by $\#B_6$. This includes a probe of length one. A long probe may run far beyond $W$. Use the **same wheel** there. The common interior cancels, so no assertion about primality outside the window enters.

**If the probe must have the physical length.** Put $h=p^2-p-2$. For $p\equiv5\bmod6$ this is divisible by six. No fixed positive multiple of $h$ can then separate all the pairs on the wheel. Indeed, for any separation divisible by six, the tests at two and three agree and at each larger prime at most four residues are forbidden. [The two-pair calculation](#CH27.THM003) gives a common pass.

Choose instead the least prime $q$ not dividing $h$. Then $3\le q\le p$ since $h$ is even and $h\equiv-2\bmod p$. All earlier primes divide $h<p^2$, hence $\sum_{\ell<q,\ \ell\ \mathrm{prime}}\log\ell<2\log p$. The prime number theorem gives $q\le(2+o(1))\log p$ as $p$ grows, including the case of bounded $q$. Given $X$, take the first $j\ge1$ with $X+jh\equiv\pm1\bmod q$. Such a $j$ exists within $q-1$ steps because addition by $h$ visits the entire clock and there are two forbidden labels. Give both observers the same $j$. Sum each observer's counts over the consecutive probes starting at $X,X+h,\ldots,X+(j-1)h$ and one place later respectively. The difference is
$$
 \sum_{i=0}^{j-1}\big(C_h(X+ih)-C_h(X+ih+1)\big)=F(X).
$$
Thus the exchange defect of the **two totals** is again $T/\#B_6$, even with $j$ retained as a label. At eleven, $h=108$ and $q=5$. Centre 60 passes, and 168 passes too on this wheel, even though $169=13^2$. The first comparison is a tie. The second endpoint 276 fails because $275=25\cdot11$. A comparison can require several steps.

**The shuttle to variance.** In the range of [the filtered identity](#ZERO.THM001), on every nonempty residual population of size $N$ after history $S$,
$$
 \boxed{\quad N\Delta_S=3T=3\,\#B_6\,\eta.\quad}
$$
Here $\eta$ is either of the conditional experiments just constructed with the **final mask**. A strict excess is equivalent to failure of that exchange. All these observations charge the same surviving centres. An independent positive lower bound at every sufficiently large physical cut remains [open](#chart-profile-zero).

## PROBE.EX001 · Watch the direction of the crossing

Return to the [eighteen centres](#PIVOT.EX001) from 73 to 90. Use $h=13$ and retain the same three multiples of six at every stage. Compute the two counts on each row of the changing wheel.

| Primes tested | $X=78$ | $X=84$ | $X=90$ | Defect on the three centres | Conditional Haar |
|---|---|---|---|---|---|
| Through three | $(3,2)$ | $(3,2)$ | $(3,2)$ | $1$ | $1$ |
| Through five | $(2,1)$ | $(1,1)$ | $(2,1)$ | $2/3$ | $3/5$ |
| Through seven | $(0,0)$ | $(0,0)$ | $(1,1)$ | $0$ | $3/7$ |

The last tie at 90 sees the passing centre 102 in both counts. On the final wheel the full-block density is $15/210$. Under full Haar, hiding the labels gives zero defect, retaining the residue modulo six gives $1/7$, and conditioning on residue zero gives $3/7$. Pooling **only the eighteen** instead gives $1/18$ because $C_{13}(73)=0$ and $C_{13}(91)=1$.

Each new strike reduces the conditional defect on the same three sites by its share of newly deleted centres. Revealing a finer label for a fixed pair of counts has the opposite monotonicity. One operation changes the mask. The other changes what is visible.

<!-- profiles-lab -->

## PROBE.LEM002 · Recovering a mask from labelled counts

Give each count its starting address. Write $g=\gcd(P,h)$. Two real masks $F,G$ have identical length-$h$ profiles at every address exactly when their difference is constant on each of the $g$ residue classes modulo $g$ and these constants sum to zero.

**Proof.** Subtract neighbouring profile entries. Equality forces $(F-G)(x)=(F-G)(x+h)$. The orbits are the classes modulo $g$, and each window sees each class $h/g$ times. This also proves sufficiency. For binary masks the only ambiguity exchanges equally many entirely full and entirely empty classes. A taboo at a prime $q\mid P$ with $q\nmid h$ leaves no class completely full. Every orbit visits that taboo. The labelled profile then determines the binary mask uniquely, even among masks with no prescribed taboo. ∎

For example the two parities have identical counts on every two-site window. If two candidate readings have a **common known zero** on every orbit, the inverse is stable. Put $D(x)=C_h^F(x)-C_h^G(x)$ and let $r$ be the longest consecutive run of unmarked sites in the $+h$ order between known zeros. Then
$$
 \sum_x|F(x)-G(x)|\le r\sum_x|D(x)|,\qquad
 \max_x|F(x)-G(x)|\le2\lceil r/2\rceil\max_x|D(x)|.
$$
Indeed, on each run bracketed by zeros the maximum height in absolute value is at most half the total variation along the run including the two end edges. Use the difference formula and $\sum_x|D(x)-D(x+1)|\le2\sum_x|D(x)|$. For the maximum bound, walk to the closer end, using at most $\lceil r/2\rceil$ edges. The same proof applies to conditional mean masks when all counts use a common law and the zeros hold almost surely. For example, condition a random shift on its residue at a prime $q$ missing from the length. A single taboo at $q$ now gives known zeros on every orbit and $r\le q-1$.

**What an average forgets.** A list of counts with their starting points removed cannot distinguish a mask from any rotation. This is precisely where a fitted density can lose the physical origin.

## PROBE.PROP001 · Agreement between two local witnesses

Let two distinct primes each supply at least $k$ labels, and take one full turn of their product. Require the two residues to be equal and less than $k$. There are $k$ accepted sites. A union of at most $b$ independent product tests has minimum possible number of wrong decisions
$$
 \boxed{\quad (k-b)_+ .\quad}
$$
On the same period a single product can fit the total count exactly.

**Proof.** In [CRT coordinates](#TARIFF.PROP007) one product accepts a rectangle. Assign each covered diagonal point to the first rectangle containing it. If rectangle $i$ receives $t_i$ points, it includes at least $t_i(t_i-1)$ off-diagonal points from the same labels. Those lists are disjoint between rectangles. Including uncovered diagonal points gives at least
$$
 k-\sum_i t_i+\sum_i t_i(t_i-1)\ge k-b
$$
mistakes. Singleton rectangles attain the bound. A single row of length $k$ fits the count. At five and seven with $k=3$, the target is $\{0,1,2\}$, while the row with first residue zero gives $\{0,15,30\}$. ∎

Two consecutive lengths detect every wrong decision. If $D_j$ denotes the difference of the two labelled count profiles at length $j$, then $D_{h+1}(x)-D_h(x)=(F-G)(x+h)$. Hence the two sums of absolute count errors together are at least $(k-b)_+$. Both profiles must refer to the **same** proposed simulator.

For $k=2^m$ and primes between $k$ and $2k$ the inputs have $O(m)$ bits. Such primes exist for large $m$ by the prime number theorem. Given the moduli and the address, ordinary division and comparison decide the predicate in polynomial time. In the fixed two-coordinate representation an exact union still needs $2^m$ rectangles. This is a restriction on a form of representation. Changing coordinates or allowing a comparison gate changes the argument.

**The exact conditional transfer.** Fix an encoding, a family of windows, a single test $G$ at each scale and its reference density $d_G$. If the number of disagreements with $F$ on every window is bounded by $E$ and the discrepancy of $G$ there by $B$, then
$$
 \left|\sum_I F-|I|d_G\right|\le E+B.
$$
This follows by addition and subtraction. A different reference density $d_F$ costs up to a further $|I|\,|d_F-d_G|$. A small count error alone supplies neither an implementation nor a bound on the number of wrong answers. The [unrestricted density fit](#TARIFF.PROP007) has infimum zero on each window separately. Even the size of the modulus is independent of the number of taboos, since one can exclude a single residue modulo $2^e$ for arbitrarily large $e$. A uniform [computational conclusion](#chart-pnp) would need a costed encoding and a proof that the same efficient test works on the prescribed inputs.

## PROBE.THM002 · Large count errors at a length fixed in advance

Can a modest budget and a short description of the period guarantee a small count error at the Legendre length? Here the arithmetic volume is fixed first. The demon chooses the prime tests afterwards.

Fix $0<c<C$ and take $y$ sufficiently large. Prescribe **any** interval $I$ of integer length $cy^2\le L\le Cy^2$. There are two product tests, each using primes at most $y$, period at most $y^2$ and at most $\log y$ forbidden residues in total, for which
$$
 \boxed{\quad \pm\bigg(\sum_I F_\pm-Ld_\pm\bigg)
 \ \ge\ \exp\left[\left(\frac{\log 2}{2}-o(1)\right)
                   \frac{\log y}{\log\log y}\right].\quad}
$$
Here $d_\pm$ are the respective product densities. Both relative errors tend to zero in the construction. At least one of the two tests uses just one forbidden class per active prime.

**Choose the small primes.** Take the longest initial list of odd primes $q_1,\ldots,q_s$ for which $q_s+s\le\log y$ and $M=\prod q_i\le y$. By the prime number theorem,
$$
 q_s\sim\log y,\qquad s\sim\frac{\log y}{\log\log y}.
$$
Indeed every fixed fraction less than one of $\log y$ is eventually an admissible cutoff. Forbid zero on these axes and on one more prime $r\in[y/2,y]$. Write $d_M=\prod_{q\mid M}(1-1/q)$. Mertens' product gives $d_M\asymp1/\log\log y$.

**Keep the length fixed.** In [the variance over starts](#NOISE.LEM001) all summands are nonnegative. Keep those involving $r$ to obtain
$$
 V_r(L)\ge\sum_{D\mid M} w_D f\left(\frac{L}{rD}\right),\qquad
 w_D=\prod_{q\mid M,\ q\nmid D}(1-2/q),\qquad
 f(t)=\{t\}(1-\{t\}).
$$
The weights sum to $2^s d_M$. Those with $D<\log^2 y$ weigh at most $\log^2 y$ in total, a vanishing fraction.

For any larger $D\mid M$ put $\epsilon=1/\log^2 y$. On $y/2\le t\le y$ the derivative of $L/(Dt)$ has magnitude comparable to $1/D$. The range meets the $\epsilon$-neighbourhoods of at most $O(1+y/D)$ integers. Each such neighbourhood pulls back to length $O(\epsilon D)$. There are at most
$$
 O((1+y/D)(1+\epsilon D))=O(y/\log^2 y)
$$
integer arguments in their union, since $\log^2 y\le D\le y$. In particular the fraction of primes $r$ in the union is $O(1/\log y)$, uniformly in $D$.

Average the lost weight over $r$. For a proportion $1-o(1)$ of these primes, the weight lost is $o(2^s d_M)$ by Markov's inequality. On the other divisors $f\ge\epsilon(1-\epsilon)$. Hence for such $r$
$$
 V_r(L)\gg 2^s d_M/\log^2 y.
$$
The full sum has $2^{s+1}$ terms each at most $1/4$. Thus even the **root mean square** has the displayed logarithmic rate. Some translated start has at least that much absolute discrepancy. Subtract the translation from each forbidden label to realize the same count on the prescribed $I$.

**Recover the other sign.** Keep this placement. Introduce $r$ first and then the $s$ small primes in order. The first discrepancy has magnitude at most one by [the circle bound](#TARIFF.LEM002). If the final magnitude is $B>1$, some later signed increment has the final sign and magnitude at least $(B-1)/s$. Stop at that step and replace its new test by its complement. The two parts partition the preceding mask, so the discrepancy of the complementary part is the negative of that increment. Its budget at step $i$ is $1+(i-1)+(q_i-1)\le\log y$. Dividing by $s$ leaves the displayed exponential rate unchanged.

Finally the single-class menu has absolute error at most $2^{s+1}$ by inclusion and exclusion, since each intersection is a single progression. The complementary part is the difference of two such menus and has density at least $(1-1/r)d_M/q_s$. These errors are $y^{o(1)}$ against means at least of order $y^2/(\log y\log\log y)$. ∎

**The sign change at 409.** Here we check the budget directly. The sufficient cutoff $q_s+s\le\log y$ is only used for the asymptotic construction. On $[410,167281)$, forbid $-17$ successively modulo $211,3,5$. The counts are $166081,110722,88579$. The discrepancies are $181/211,402/211,617/211$. Keeping the class $-17$ at three instead of rejecting it, and stopping there, gives $55359$ and discrepancy $-221/211$. The three original taboos cost less than $\log409$. The period $3165$ also meets the cap. No choice of the physical twin labels is available in [the fixed-origin question](#chart-profile-zero).

## PROBE.LEM003 · One placement optimal at all lengths

On a cycle of $P$ sites put $c$ marks, $0\le c\le P$. Let $D$ be the greatest absolute error $|C_h(x)-hc/P|$ over all arcs. The sharp answer among arbitrary placements is
$$
 \min D=1-\frac{\gcd(P,c)}P.
$$
Moreover **every** placement with $D<1$ has the form
$$
 F(j)=\lfloor(j+1)c/P+\alpha\rfloor-\lfloor jc/P+\alpha\rfloor,\qquad 0\le\alpha<1.
$$

**Proof.** Write $e_j=C_j(0)-jc/P$ for $0\le j\le P$ with $C_0=0$. These errors extend periodically. An arc error is the difference of two of them, so $D$ is their range. Their fractional parts cover the whole grid of denominator $m=P/\gcd(P,c)$. Their range is at least $(m-1)/m$ by spacing. The floor construction telescopes and places all errors in $(\alpha-1,\alpha]$. If $D<1$ choose $\alpha=\max_j e_j$. Since $e_0=0$ we have $0\le\alpha<1$. The same interval forces each prefix count to be $\lfloor jc/P+\alpha\rfloor$. The grid now gives equality. ∎

Use the marks as strikes. To hit each $h$-arc at least $t$ times, for integers $0\le t\le h\le P$ with $h>0$, one needs exactly $\lceil Pt/h\rceil$ strikes. The lower bound counts incidences as in [the circle proof](#TARIFF.LEM002). The construction gives at least $\lfloor hc/P\rfloor$ strikes everywhere. Thus removing half of **capacity** costs $\lceil P\lceil h/2\rceil/h\rceil$. A strict deficit from the resulting mask's own mean on every translate is impossible.

## PROBE.THM003 · The products at the one-site threshold

Now insist on a nonempty product of passing sets on pairwise coprime prime-power axes. Remove inactive axes and reduce each remaining one to its **least period** $Q_i>1$. Assume at least two active axes remain. Put $P=\prod_i Q_i$. If more than one site passes in a period, then
$$
 \boxed{\quad D\ge1.\quad}
$$
Equality occurs exactly for one parity class together with two consecutive residues on one odd prime power $Q$. On the wheel of 210 there are fifteen twin marks. Their largest arc error is $41/14$. The prefix errors have minimum $-1$ at 168 and maximum $27/14$ at 43 by counting the centres on [the wheel](#lab). The arc $[168,253)$ contains nine centres against $85/14$. Free placement of fifteen marks would give just $13/14$.

![On a ten-site wheel, the unrestricted optimum spaces two marks five apart. Requiring one parity and two consecutive residues modulo five forces gaps of four and six.](../Figures/threshold.svg)

**Below one.** The product has least period $P$, since any translation preserving it must preserve each of its nonempty projections. If $D<1$, [the floor description](#PROBE.LEM003) has period $m=P/\gcd(P,c)$, so $\gcd(P,c)=1$. Its passing set is the inverse image of $c$ consecutive residues under multiplication by $c$ modulo $P$. Indeed a pass occurs when the fractional part of $jc/P+\alpha$ lies in $[1-c/P,1)$. The projection onto $Q_i$ therefore has size $\min(c,Q_i)$. Each projection is proper, so every size equals $c$. Their product cannot be $c>1$.

**At one.** Suppose $D=1$. Put $g=\gcd(P,c)$ and $m=P/g$. An error of magnitude one requires a proper arc of length divisible by $m$, so $g>1$, and $m>1$ since $c<P$. The prefix errors occupy an interval of width one. Within a class modulo $m$ they have the same fractional part. All are constant on their classes except for a single class $a$ where both endpoints of the interval occur. Hence the mask, given by successive differences plus $c/P$, varies only on classes $a-1,a$ modulo $m$. Both vary. Each pair
$$
 (a-1+tm,\ a+tm)
$$
has a fixed total, necessarily one because its two decisions vary.

**Find a wholly omitted axis.** Put $e_i=\gcd(Q_i,m)$. Some $e_i<Q_i$. If $e_i>1$, least period supplies a class modulo $e_i$ containing both a pass and a failure on axis $i$. Combine it by CRT with any projected passing labels of the other axes. Every resulting class modulo $m$ is variable. Only one of $a-1,a$ can have that particular residue modulo $e_i$. Therefore every other axis projects to a singleton. But both adjacent classes contain passes, so all those other $e_j$ equal one. This proves that at least one axis is omitted, including the case $e_i=1$ from the outset.

**Recover the two axes.** No class modulo $m$ can now be full, since the omitted axis has a taboo. The projection of the product consists exactly of the adjacent pair. Each $e_i>1$ contributes two distinct projected residues and the sizes multiply. Thus only one such factor exists and $m$ is a prime power.

As $t$ varies modulo $g$, the two events that the first and second sites of the displayed pair pass are nonempty disjoint boxes covering all $t$. To see the boxes, use the coprime coordinates $t\bmod (Q_i/e_i)$. Each local decision depends only on its own coordinate since the step is $m$. Two such boxes partitioning a product can constrain only one common coordinate. Indeed they must have disjoint projections somewhere. At any label in one of these projections the corresponding box must allow every combination of the other coordinates. Each omitted axis imposes a proper restriction on both boxes. There is therefore just one omitted axis. The visible axis accepts **all** lifts of the two adjacent residues, so its least period is $m$. On the omitted clock, stepping by one exchanges pass and failure because each displayed pair contains one pass and $m$ is a unit there. That clock has least period two.

Conversely one parity and two consecutive residues modulo odd $Q$ give two marks with circular spacings $Q-1,Q+1$. The longest empty arc has $Q$ sites and deficit one. An arc with two marks is the complement of an empty arc, and one mark gives absolute error at most one. Complete turns make no difference. This proves the classification. ∎

## What the three prices measure

| Problem | Window | Reference | Log term | Required input | Consequence |
|---|---|---|---|---|---|
| [Hidden crossings](#chart-profile-crossings) | $L$ launches, probes of length $h$ | Ordered counts and their swap | None | Retain endpoints | Defect is endpoint contrast divided by $L$ |
| [Reveal a label](#chart-profile-labels) | One complete wheel | Same pair on both sides | None | Launch residue modulo $m$ | $0$ becomes $2d$ for separated classes |
| [One launch class](#chart-profile-class) | Chosen law on a class | Conditional Haar gives $md$ | None | Known impossible endpoint | Actual defect equals pass mass |
| [Twin filter](#chart-profile-example) | Centres 73 through 90 | Three multiples of six | None | Probe length 13 | $1,2/3,0$ |
| [A forced endpoint](#chart-profile-probes) | Probe length $p^2-p-2$ | Same wheel outside the volume | $\log p$ | Pick the probe count from the launch label | At most $q-1$ probes per side |
| [Physical history](#chart-profile-zero) | $p+2\le x<p^2$ | Same final wheel | None | At most $q-1=O(\log p)$ probes per side | $3\#B_6\,\eta=N\Delta_S$ under the filter |
| [One labelled length](#chart-profile-inverse) | All cyclic launches | Counts with their addresses | None | $\gcd(P,h)$ | Only full and empty fibres can trade |
| [Known zeros](#chart-profile-stable) | Each orbit of $+h$ | Same zeros in both masks | None | Largest unmarked run $r$ | Total absolute error amplified by at most $r$ |
| [Witness agreement](#chart-profile-rectangles) | Two prime axes | $k$ diagonal sites | $\log_2 k$ | $b$ rectangles | Minimum $(k-b)_+$ mistakes |
| [Two lengths](#chart-profile-pair) | $h,h+1$ | Same simulator | None | Labelled errors | Together at least the number of mistakes |
| [Uniform simulation](#chart-profile-simulation) | Declared windows | Product density | Bit costs separate | Errors $E,B$ | Count error at most $E+B$ |
| [Two signs](#chart-profile-fixed) | Any prescribed $L\asymp y^2$ | Chosen masks | $\log y$ taboos | Period at most $y^2$ | Both signs can exceed every power of $\log y$ |
| [Least peak](#chart-profile-floor) | Every arc | Arbitrary $c$ marks | None | Place by floor differences | Best peak $1-\gcd(P,c)/P$ |
| [At least $t$ strikes](#chart-profile-capacity) | Every $h$-arc | Full capacity | None | Choose placement | $\lceil Pt/h\rceil$ strikes |
| [One-site threshold](#chart-profile-product) | Every arc | Product with at least two active axes and two marks or more | None | Reduce to least periods | Only one parity and an adjacent pair attain one |

The count on a window, the information in all labelled windows and the time needed to compute the decisions answer different questions. [Primorial Logic](#CH27) starts by fixing exactly which answer a trial has to supply.
