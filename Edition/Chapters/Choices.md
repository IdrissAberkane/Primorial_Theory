# Which answers can the demon choose?

There are two ways to introduce chance. We can [draw a survivor](#cells) from one fixed interval and ask which residues it carries. Or we can keep all the sites and draw a uniform **address** to translate the tests. Here we do the second. How much does it help the demon to choose some of the residues? Does it matter if it sees the other answers first?

## CHOICE.EX001 · Two voids on the wheel through seven

Return to the [two eighteen-centre windows](#SCAN.EX001) with displacement six. Both are empty exactly at
$$
 E=\{0,1,\ldots,5\}\ \cup\ \{36,37,\ldots,41\}\pmod{210}.
$$
Suppose the answers at five and seven are uniform and independent. The demon chooses the answers at two and three for free. Each answer must be settled when its prime is read.

* **Small primes first.** The demon has to name $r\bmod 6$ with $0\le r<6$. The two targets are $r,r+36$. Their residues modulo 35 are $r,r+1$. The chance is $2/35$ whichever $r$ it chooses.
* **Large primes first.** The two random answers give a uniform residue modulo 35. Any of $0,\ldots,6$ can be completed using two and three. The chance rises to $7/35$.
* **Only seven random.** With seven last, any choice through five can leave at most one winning answer. With seven first, **every** answer can be completed. Interchanging the order takes the best chance from $1/7$ to one.

![Six choices of the residue modulo six each admit two adjacent targets modulo 35. Choosing after seeing the other two primes exposes the union of seven targets.](../Figures/choices.svg)

<!-- choices-lab -->

With all four answers independent and uniform the order never changes the event probability. What changes in this experiment is the information available at a choice. The diagram shows how the same twelve CRT addresses can therefore give two different prices.

## CHOICE.THM001 · The exact price on any chosen readings

Fix a finite sequence of independent uniform clocks in a specified order, and any event $E$ on their full answers. Select a set $J$ of positions to **charge**. Under a law $Q$, let $c_j$ be the [mean conditional divergence](#SCAN.LEM002) at position $j$, in bits relative to a uniform reply given the whole past. Answers outside $J$ may be drawn by any rule using the preceding answers.

Put the number $\mathbf1_E$ at each complete word. Work backwards. At every charged question take the **average** of its child values. At every free question take their **maximum**. Write $p_*$ for the value at the root. Then
$$
 \boxed{\quad\min_{Q(E)\ge a}\sum_{j\in J}c_j
       = b(a,p_*)\qquad (0\le a\le1).\quad}
$$
Here $b(a,p)$ is zero for $a\le p$ and is the binary relative entropy of $a$ against $p$ for $a>p$. An impossible positive demand costs infinity. In particular forcing a nonempty event costs exactly $-\log_2 p_*$ on the charged readings. The free answers may cost information elsewhere.

**Proof.** The backward calculation gives the greatest probability with uniform charged replies at every history. A free node can select a maximizing child deterministically. Choosing such a child at every free node attains the value. Denote the resulting law by $R_*$.

For an arbitrary $Q$ build $R$ by retaining its conditional replies off $J$ and replacing the others by uniform replies. Specify any free rule on histories unused by $Q$. Then $R(E)\le p_*$ and by the chain rule
$$
 D_2(Q\Vert R)=\sum_{j\in J}c_j .
$$
Grouping complete words according to $E$ gives the lower bound as in [the one-interval argument](#SCAN.LEM002). This also covers zero cost when $a\le p_*$. In that case $R_*$ already suffices. For $p_*<a\le1$ with $p_*>0$ multiply the masses of $R_*$ on $E$ by $a/p_*$ and those off $E$ by $(1-a)/(1-p_*)$. The deterministic free decisions remain unchanged. Consequently the whole divergence from $R_*$ is charged on $J$, and the two factors give exactly the claimed binary divergence. ∎

**The exchange of adjacent readings.** Keep the same event on labelled coordinates. Moving a charged reading just before a free choice can only increase $p_*$. At the parent we replace the maximum of averages by the average of maxima. Equality **there** means that one free answer maximizes the continuation value for every charged reply. Other branches can mask an improvement at the root. Swapping two charged or two free questions has no effect. Thus over all fixed orders the least possible $p_*$ is the greatest section fraction after the free coordinates have been fixed. The greatest is the fraction of charged words in the projection of $E$. This conclusion concerns an exchange of the order together with its available information. It makes no identification between alphabets of different sizes.

**A prior on many windows.** For the [interval demands](#SCAN.THM002), let $J$ be the union of their charged intervals and $B$ their joint lower price. With uniform charged replies every interval still satisfies its event cap after any earlier history. More precisely, for a reference $R$ with such replies, condition on the simultaneous event $E$ when it has positive probability. The resulting divergence from $R$ is $-\log_2 R(E)$. It dominates the sum on $J$ of the conditional divergences from uniform. These pay every interval demand by [the conditional lemma](#SCAN.LEM002), hence at least $B$. Therefore $p_*\le2^{-B}$ and
$$
 \sum_{j\in J} c_j\ge b(Q(E),2^{-B})\ge Q(E)B-1 .
$$
No information spent outside $J$ is charged. The estimate applies even when the uncharged decisions use earlier charged replies.

## CHOICE.PROP001 · How many prime answers must change?

Suppose $E$ is nonempty. At each charged reading the demon sees a fresh independent uniform input. It can keep it or pay one unit to change it. Free choices still cost nothing. Every output is final on reading. The goal is now to **force** $E$ on every input.

The greatest probability of finishing without a paid change is exactly $p_*$. Indeed a forcing rule that keeps all charged inputs on some paths would win on those paths with its paid changes suppressed. Conversely follow a maximizing free strategy from [the backward calculation](#CHOICE.THM001). At each charged node keep the input if that child has positive value. Otherwise change it to a child of positive value. This always reaches a successful leaf, and every path of the original strategy that succeeded remains untouched. Randomization cannot improve the maximum.

Let $L$ be the least mean number of paid changes. Thus
$$
 1-p_*\le L\le |J|(1-p_*).
$$
For the exact answer set the terminal cost to zero on $E$ and infinity elsewhere. At a free node take the minimum child cost. At a charged node with $q$ inputs and continuation costs $L_y$ take
$$
 \frac1q\sum_x\min_y\left(\mathbf1_{x\ne y}+L_y\right).
$$
Conditioning on the current input proves this recursion since the future inputs are independent of everything seen.

For [the two voids](#CHOICE.EX001) with two and three chosen first, the paid clock at five must hit one of two residues. This costs $3/5$ on average. Seven must then give one particular answer, costing $6/7$. Both minima are attained, giving $51/35$ changes on average.

What if both late inputs can be seen before either is changed? For fixed $r\bmod6$ the two targets disagree on both late axes. In the five-by-seven array, two cells need no change. Their two rows and two columns together cover $2\cdot7+2\cdot5-4=20$ cells. Thus eighteen cells need one change and fifteen need two, giving a mean $48/35$. If even $r$ can be chosen last, seven cells need no change. The other 28 need just one, since each answer at seven has a completion. The mean is now $28/35$. The [finite calculation](#choices-certificate) checks all orders and all sets of charged primes.

## CHOICE.LEM001 · A fixed margin survives a longer prefix

Take $H$ consecutive parameters and arbitrary proper menus of at most $k$ exclusions at each prime, with fixed $k$. Use the [product notation](#PRICE.LEM001) $X_y,V_y,R_y=X_y/(HV_y)$. Suppose for some fixed $0<\delta<1$ and $r>\eta\ge0$ that
$$
 X_w\ge r H V_w,\qquad w=H^\delta,
$$
for every allowed prescription through $w$ when $H$ is large. Allow either all menu sizes under the cap or a specified list of sizes. Use empty menus for missing tests. Then for some fixed $\epsilon>0$ with $\delta+2\epsilon<1$, at $v=H^{\delta+2\epsilon}$ every continuation satisfies
$$
 X_v\ge (r+\eta)H V_v/2.
$$
This concerns the original ordered interval. No random phase has been used.

**Proof.** By [the class bound](#PRICE.LEM001), each exclusion at $w<q\le v$ removes at most $C H V_w/q$ early survivors, with $C$ fixed before choosing $\epsilon$ sufficiently small. Apply that bound to the tests through $w$ alone. The total removed in units of $HV_w$ is at most
$$
 Ck\big(\log(1+2\epsilon/\delta)+o(1)\big)<(r-\eta)/2
$$
for a suitable choice. This is [the same deterministic estimate](#PAIR.COR001) for a general initial margin. Use $V_v\le V_w$. ∎

## CHOICE.THM002 · Even after seeing every phase

Keep these hypotheses. Now fix the menus and use one uniform translation through $z\le H^A$ for fixed $A>0$. Assume the initial guarantee holds for every allowed placement on the full prefix, padding with empty tests when needed. After seeing the **entire** address the demon may do both of the following.

1. Choose all the menus through $w=H^\delta$ again, subject to the same early guarantee.
2. Replace the menus at up to $\lfloor H^{\delta+\epsilon}\rfloor$ further primes through $z$. A replacement may move the exclusions or even change their number, provided the menus stay proper and within the fixed cap. The reference density is always recomputed.

The probability that **some** such choice produces a final ratio $R'_z\le\eta$ is at most
$$
 \boxed{\quad \exp\big(-c H^{\delta+2\epsilon}\log H\big).\quad}
$$
This holds for all sufficiently large $H$ with $\epsilon$ from [the longer prefix](#CHOICE.LEM001) and a fixed $c>0$. Only the menus through $z$ are real tests. When $z<w$, the early guarantee must include the padding and already excludes the event.

The same estimate holds after disclosing the entire prefix through $w$ and the answers at **up to** $\lfloor H^{\delta+\epsilon}\rfloor$ additional distinct primes. Those questions can be chosen successively from earlier replies. We condition on a possible transcript of such readings. It must reveal no further information about the other answers.

**Proof.** Give the demon every prime through $v=H^{\delta+2\epsilon}$ for free, respecting the original early hypothesis through $w$. If $z\le v$ we are done by the deterministic estimate. Otherwise, write $m=\lfloor H^{\delta+\epsilon}\rfloor$. For any fixed choice of the prefix through $v$, compare the original late phases with any changes at up to $2m$ primes above $v$. The difference of the counts is bounded by the sum of the old and new occupied classes at the changed primes. Using just integer division, it is at most
$$
 4km(H/v+1)=o(H/(\log H)^k).
$$
The change of log density is $O_k(m/v)=o(1)$, since each factor is between $1-k/q$ and one. Mertens gives $V_z\gg_{A,k}(\log H)^{-k}$ for **every** such choice. Thus any edited low count implies that with this same prefix and the original late answers,
$$
 R_z\le\eta+o(1).
$$
This implication is simultaneous over all edits, even when their positions are chosen using the full address.

For each fixed prefix take its chosen menus as given and condition on zero translation there. The expected normalized count over the remaining phases is $R_v\ge(r+\eta)/2$. Apply [conditional concentration](#PRICE.THM001) with $t=(r-\eta)/4$. The chance of the last display is at most $\exp(-c_0v\log H)$. The number of possible prefixes, including choices of the exclusion sets themselves, is bounded by
$$
 \prod_{q\le v}\sum_{h=0}^{\min(k,q-1)}\binom qh
 \le \exp(O_k(v))
$$
by the prime number theorem. The union over these costs less than half the exponent eventually. No union over the later choices is needed.

After a transcript the unqueried prime phases remain independent and uniform. Indeed every address agreeing with its recorded replies follows the same path. Fill the disclosed positions above $v$ with new independent uniform replies. Restoring the recorded replies changes at most $m$ positions. Together with the demon's own edits these fit the allowance $2m$ just proved. The probability bound is uniform over transcripts. ∎

**Why the order matters less here.** One can let the demon name the much larger primes it cares about, in any order. Even seeing the final answers before making those changes does not remove the price. This conclusion comes from the small number of sites one such prime can reach. The [finite example](#CHOICE.EX001) alone gives no such control.

## CHOICE.COR001 · The cost on the primes the demon cannot choose

Fix any set $J$ of late primes containing all but at most $H^{\delta+\epsilon}$ primes of $(w,z]$. Let $E$ be the original low-count event. Under uniform answers on $J$, the probability that **any completion** belongs to $E$ is at most $\exp(-cv\log H)$. Indeed sample a full word and use [the edit theorem](#CHOICE.THM002) to replace the complementary coordinates. This projection includes the best strategy in every order. Thus by [the exact price](#CHOICE.THM001), for every law $Q$ and any one fixed reading order,
$$
 \sum_{j\in J} c_j\ \ge\ c\,Q(E)v\log H/\log 2-1 .
$$
Here $j$ denotes the position of the prime in that order. The inequality is simultaneous in the choice of $J$. Even removing the most expensive $H^{\delta+\epsilon}$ late coordinates from the sum cannot avoid it.

**Two classes.** For a void take $\delta=\delta_*=15/64+2^{-21}$, $r=.000006$ by [the extra band](#SCAN.THM003). For the threshold $\eta=.001$ take $\delta_c=400/1707+2^{-25}$ and $r=.0010002$. The positive $\epsilon$ need not be the same. In the [description bound](#CODE.COR001) one can therefore disclose these additional prime answers before choosing an instruction. Include the transcript in the public data and use the remaining uniform fibre. For a fixed repaired mask the revealed residues simply prescribe its local translations. The uniform bound applies to each such mask, so the same sum over programs works.

**One sieve dimension.** For a fixed bounded proper size list satisfying [the qualitative root hypothesis](#EARLY.THM003), take $0<\delta<1/2$, $w\le z\le H^A$ and $0\le\eta<b_\delta=e^\gamma\delta L(1/\delta)$. The lower function $L$ is the one in (E2). Take $r=(b_\delta+\eta)/2$. That estimate supplies the initial guarantee for every placement of those sizes. Thus even after the indicated disclosures the price is at least of order $H^{\delta+2\epsilon}\log H$ bits. We can take $\delta+2\epsilon<1/2$. This uses a fixed gap to the endpoint. See [the singleton endpoint](#CHOICE.THM004) for a longer prefix and a smaller count threshold.

## CHOICE.COR002 · Removing the overlap before adding prices

Consider a finite list of prescribed product windows on one uniformly translated address, each satisfying the preceding hypotheses. Use common constants for a fixed choice of cap, exponent, margin and polynomial range. Let $I_i$ be the primes of $(H_i^\delta,z_i]$. If we can choose **disjoint** sets $J_i\subseteq I_i$ omitting at most $H_i^{\delta+\epsilon}$ primes in each row, then
$$
 -\log_2 U\left(\bigcap_i E_i\right)
 \gg \sum_i H_i^{\delta+2\epsilon}\log H_i .
$$
Indeed, project each event onto its $J_i$. The original intersection lies inside the intersection of these projections. The latter events use independent coordinates and each has the [preceding probability bound](#CHOICE.COR001). This proves the sum. It would be insufficient to know only that each event is unlikely conditionally on the other coordinates. Two events could impose the very same equality between two answers.

For two twin voids set $H_i=z_i^2-z_i-2$ with $z_1<z_2$. Keep all of $I_1$ and give away its overlap in $I_2$. Even $z_1\le H_2^{\delta_*+\epsilon}$ suffices. For closer cutoffs the [interval formula](#SCAN.THM002) remains available. With a fixed list of windows the projection argument also prices any changed prior by charging on the union of the $J_i$. The simultaneous event projects inside a product of the same small sets. Apply [the exact price](#CHOICE.THM001) to that union.

## CHOICE.THM003 · A low count forces broken exchanges along the history

The information price does not by itself tell us how many conditional laws are far from uniform. A test at a large prime has many possible answers. Could a very small number of those answers carry the whole loss?

Use the hypotheses of [the edit theorem](#CHOICE.THM002), now with $z\le H^\beta$ for a fixed $\beta<1$. Choose $\epsilon$ there small enough that $\delta+2\epsilon<\beta$, or use the deterministic conclusion if the prefix already covers all tests. Put $v=H^{\delta+2\epsilon}$. Take **any** law $Q$ of the original translation answers. On a word $X$ drawn from $Q$, ask for each prime once. The next prime may depend on the preceding replies. Commit to it before seeing its answer.

At the moment we ask for $q$, let $\mu_q$ be the conditional law of its reply. Pair it with a new independent uniform reply of law $U_q$. Keep the whole history fixed while we exchange these two observations. The conditional defect is
$$
 A_q=\operatorname{TV}(\mu_q\otimes U_q,U_q\otimes\mu_q)
     =\frac1{2q}\sum_{a,b\bmod q}|\mu_q(a)-\mu_q(b)|.
$$
It is a number on the current history and can vary between histories. For the event $E=\{R_z\le\eta\}$ there are constants $\kappa,c>0$ independent of $Q$ and of the questioning rule such that
$$
 \boxed{\quad Q\left(E\ \text{and}
             \ \sum_{v<q\le z}\frac{A_q}{q}\le\kappa\right)
       \le \exp(-c v\log H).\quad}
$$
In particular, under any law forcing the low count, outside an exceptional set of this size a fixed positive reciprocal mass of primes has defect at least a fixed positive constant. The conclusion holds for **each** questioning rule. It does not assert one exceptional set valid for all rules.

**Step one. Give the demon a reciprocal budget.** In [the prefix union argument](#CHOICE.THM002) allow changes on **any** set of primes $q>v$ of reciprocal sum at most $\rho$, where $\rho>0$ is sufficiently small and fixed. Indeed, for each fixed allowed prefix through $v$, [the class bound](#PRICE.LEM001) gives at most $C H V_v/q$ early survivors per changed class. To cover the whole range in that bound take its upper exponent strictly between $\beta$ and one. Altering the later menus moves the count by at most $2kC\rho HV_v$ and the log density by $O_k(\rho)$. Since $V_z\gg V_v$, a sufficiently small $\rho$ still leaves a fixed positive gap for concentration. Thus the set of uniform words from which some permitted prefix and such late changes can reach $E$ has probability at most $\exp(-c_0 v\log H)$. For phase changes alone the density is unchanged.

**Step two. Couple the answers.** At each question couple the conditional reply to a uniform one with disagreement probability
$$
 p_q=\operatorname{TV}(\mu_q,U_q)\le A_q\le 2p_q .
$$
The inequalities follow by projection and the triangle inequality through $U_q\otimes U_q$. Match the minimum mass at each answer and pair the two residual laws independently on their disjoint supports. Use this rule conditionally on both pasts, taking $\mu_q$ from the $X$ history alone. Then $X$ has law $Q$ and the full comparison word $Y$ has product Haar law. Equivalently, presample the independent $Y$ coordinates, read the next unused one and draw $X_q$ from the coupling given that reading. The as-yet unread coordinates of $Y$ are independent of the two pasts. The [finite check](#replies-certificate) verifies both marginals with the order allowed to branch.

Let $B_q$ indicate a disagreement. On $E$, if $\sum_{q>v}B_q/q\le\rho$, then $Y$ belongs to the exceptional set in step one. Taking expectations already gives
$$
 \mathbb E_Q\sum_{q>v} A_q/q
 \ge \rho\left(Q(E)-\exp(-c_0v\log H)\right).
$$

**The sharp finite cost at 210.** Suppose $Q$ forces [the two voids](#CHOICE.EX001). At five and seven the uniform comparison word misses their projection with probability $28/35$. Each such miss needs a disagreement at five or seven. Hence in *any* questioning order
$$
 \mathbb E_Q(A_5/5+A_7/7)\ \ge\ (28/35)/7=4/35.
$$
This is attained. Read five uniformly, then choose seven uniformly among the completions into the projected residues $0,\ldots,6\bmod35$. Finally complete at two and three. If $b$ completions are available then $A_7=1-b/7$ by the swap formula. Their five sizes sum to seven, giving $\mathbb E_Q A_7=4/5$ while $A_5=0$. This concerns the *mean* defect. The next step bounds the probability of a small sum along a realized path.

**Step three. Follow a single history.** We need the probability in the box. Set $T=v(\log H)^2$. The total reciprocal mass between $v$ and $T$ is $o(1)$ by Mertens. Thus a disagreement sum exceeding $\rho$ requires more than $\rho/2$ above $T$. When asking for $q>T$, conditional on both pasts,
$$
 \mathbb E[\exp(TB_q/q)\mid\text{pasts}]
 =1+p_q(\exp(T/q)-1)
 \le \exp\big((e-1)T A_q/q\big)
$$
by the chord on $[0,1]$. At other questions use the factor one. Multiplying after subtraction of the predictable exponents and iterating the conditional expectations gives
$$
 \mathbb E\exp\left(T\sum_{q>T}(B_q-(e-1)A_q)/q\right)\le1.
$$
With $\kappa=\rho/8$, a large disagreement sum and the small defect in the box therefore cost at most $\exp(-T\rho/4)$. Adding the first exceptional probability proves the assertion. Finally take a fixed $C_1>0$ bounding $\sum_{v<q\le z}1/q$ by Mertens. A defect sum above $\kappa$ requires reciprocal mass at least $\kappa/2$ on the primes with $A_q\ge\kappa/(2C_1)$, since $A_q\le1$. ∎

**Which observations are exchangeable?** On the complete block, given any replies so far, the next unread label and a fresh uniform label have identical joint law in either order. Here we retain the past. Forgetting it may restore exchangeability by cancellation. The theorem forces many failures along the observed history even when the next question is chosen from that history.

**Shorter intervals of charged primes.** In [the addition rule](#CHOICE.COR002) one can now discard every prime through $v$ and any further set of reciprocal sum at most $\rho$. Project onto what remains and use step one. In particular for twin windows $z\sim\sqrt H$, choose $\sigma>0$ so small that $1/2-\sigma>\delta_*+2\epsilon$ and $\log((1/2)/(1/2-\sigma))<\rho$. The interval
$$
 (H^{\delta_*+2\epsilon},H^{1/2-\sigma}]
$$
alone pays the price, even if the remaining answers are supplied for free after seeing this interval. Two such prices add when the two displayed prime intervals are disjoint.

## CHOICE.THM004 · A prescribed beginning through six square roots

For one exclusion per prime we can prescribe a much longer beginning. The count we protect is smaller by a logarithm. We can also replace a uniform answer by the law of a squared start.

On $H$ consecutive sites write $\ell=\log H$ and $w=6\sqrt H$. Prescribe at most one class at each prime through $w$. For $w<q\le z\le H^A$ use any independent reference replies of laws $\nu_q$ as in [the late loss estimate](#SIEVE.THM002). Each reply names at most $\kappa$ classes, and under the reference each residue is named with probability at most $B/q$. Give a change at $q$ weight
$$
 b_q=\begin{cases}
 w/q & q\le H^{3/4},\\
 \ell/H^{1/4} & q>H^{3/4}.
 \end{cases}
$$
Let $N$ be the final count. There are fixed $c,\rho>0$ depending only on $A,B,\kappa$ with the following properties for sufficiently large $H$.

* Under the independent law the probability that **some** changes of total weight at most $\rho\sqrt H/\ell$ can achieve $N\le cH/\ell^2$ is at most $\exp(-c\sqrt H)$. Changes may be chosen after all replies are seen. Each change replaces a reply at $q>w$ within the size cap. The prescription stays fixed.
* For any law $Q$ of the late replies use any adaptive order as in [the conditional exchange test](#CHOICE.THM003). Given the past, compare the next answer of law $\mu_q$ to a fresh independent reference reply. Put $D_q=\operatorname{TV}(\mu_q\otimes\nu_q,\nu_q\otimes\mu_q)$. Then
$$
 Q\left(N\le cH/\ell^2,\quad
          \sum_{w<q\le z} b_q D_q\le\frac{\rho\sqrt H}{4\ell}\right)
 \le \exp(-c\sqrt H/\ell).
$$

**Proof.** Complete all missing early tests by singletons. This decreases counts for every word, including changed words. The [uniform count](#SIEVE.THM004) and [the band estimate](#SIEVE.THM002) applied to the completed prefix give a reference count above $2cH/\ell^2$ except on a set of probability at most $\exp(-c_0\sqrt H)$ for suitably small constants. For $q\le H^{3/4}$ a class contains $O(H/(q\ell))$ early survivors. For larger $q$ it contains at most $H^{1/4}+1$ sites. Thus changing a reply moves the completed count by at most $C b_q\sqrt H/\ell$. For $\rho$ sufficiently small the first conclusion follows.

Couple the two words sequentially as in [the preceding proof](#CHOICE.THM003), with the fresh replies now drawn independently from their own laws $\nu_q$. The conditional disagreement probability is at most $D_q$ by projection. For its indicator $I_q$ the same exponential chord gives
$$
 \mathbb E\exp\left(\sum_{q>w} b_q(I_q-(e-1)D_q)\right)\le1
$$
since $0\le b_q\le1$. Outside the exceptional reference set a low count requires $\sum b_q I_q>\rho\sqrt H/\ell$. When the defect sum is small the exponent is therefore at least $\rho\sqrt H/(2\ell)$. Markov's inequality and a decrease of $c$ give the second assertion. ∎

**A finite check with biased answers.** At $19,20,21$ let the forbidden label be $-u^2$ at three, five and seven. Among the 105 uniform roots, 18 clear all sites. Condition on those roots. Read three first. Read five next if three answered zero, and seven otherwise. With weights $3/q$ the [coupling calculation](#biased-certificate) gives the same mean for the weighted disagreement and the exchange charge, $717/1225$. This example tests the coupling alone.

For a uniform root $u\bmod q$ observed through the class $-(m+u)^2$, a nonzero attainable class has two preimages at odd $q$, and zero has one. The [two readings](#SIEVE.EX001) of a linear and a square start have different reference laws. In either case a law forcing a void has to break conditional exchanges on a total weight of order at least $\sqrt H/\log H$ except on the indicated rare histories. A prescribed physical word may already break all of them.

## CHOICE.COR003 · Keep the actual beginning of the Legendre window

Let $H=z^2-z-2$ with integral cutoff $z$ and use the physical twin centres $z+2,\ldots,z^2-1$. Fix any $0<\alpha<1/4$. Leave the tests **at zero** through $v=H^\alpha$. Only the later primes are given variable answers. At $q>v$ an answer translates the pair of forbidden residues together. A uniform late completion gives a void with probability at most
$$
 \exp(-c_\alpha H^\alpha\log H).
$$
The same bound with a possibly smaller constant holds even if the demon sees the later word and can change any later phases with reciprocal sum at most $\rho_\alpha>0$. Under any law of those late replies the [conditional exchange bound](#CHOICE.THM003) holds for a void with the same $v$ and constants depending on $\alpha$.

**Proof.** Choose $2\alpha<\theta<1/2$. By [the physical prime-endpoint estimate](#STOP.THM006), the number of centres passing the true tests through $z^\theta$ is $\gg_\theta z^2/\log^2 z$. Its population on the progression of multiples of six is contained in the present interval and passes through $v$. By [the twin density](#CH25.PROP002), $HV_v\asymp_\alpha H/\log^2 H$. Hence the fixed prefix has $R_v$ bounded below by a positive constant. Apply [conditional concentration](#PRICE.THM001) to this prefix with a fixed fraction of that bound. The three steps above use only this margin, $z\le H^\beta$ for some $\beta<1$ and the independence of the late reference. In step one keep the prefix fixed and omit the union over early choices. ∎

This gain uses the arithmetic of the actual first tests. It does not give the same estimate after arbitrary early placements at this exponent, or at $\alpha=1/4$. At the entirely physical address the remaining answers are all fixed too. A point mass has $A_q=1-1/q$ whatever the count. It easily breaks enough exchanges. The [strict variance excess at zero](#ZERO.THM001) remains a separate question.

## Discrepancy blowout chart for the chosen answers

| Problem | Volume | Reference | Log term | Required input | Loss or comparison |
|---|---|---|---|---|---|
| [Two free primes](#chart-choice-five) | Two voids through seven | 35 charged words | None | Free replies first or last | $2/35$ or $7/35$ |
| [Any order](#chart-choice-price) | All words | Uniform on charged replies | Bits | Target probability $a$ | Exact cost $b(a,p_*)$ |
| [Adjacent order](#chart-choice-order) | Two neighbouring questions | Same event | None | Move charged before free | Average of maxima dominates |
| [Many windows](#chart-choice-prior) | Union of intervals | Conditional price $B$ | Bits | Joint probability $t$ | At least $tB-1$ on that union |
| [Causal changes](#chart-choice-edits) | Nonempty event | Original uniform inputs | None | One final decision at each step | Best untouched fraction $p_*$ |
| [Future answers](#chart-choice-look) | Two voids at 210 | Same late inputs | None | When may the choices be made? | Mean changes $51/35,48/35,28/35$ |
| [Longer prefix](#chart-choice-prefix) | $H$ consecutive sites | Product reference | $\log H$ | Fixed gap $r-\eta$ | Margin through $v=H^{\delta+2\epsilon}$ |
| [Last-minute changes](#chart-choice-repair) | Polynomial final cutoff | Recomputed density | $\log H$ | Replace early tests and $H^{\delta+\epsilon}$ later menus | Success probability at most $\exp(-cv\log H)$ |
| [Questions first](#chart-choice-queries) | Same windows | Uniform unread answers | $\log H$ | Up to $H^{\delta+\epsilon}$ late disclosures | Same price after every transcript |
| [Unchosen primes](#chart-choice-project) | Late projections | Any reading order | Bits | Remove most expensive readings | Remaining cost $\gg Q(E)v\log H$ up to one bit |
| [Coding](#chart-choice-code) | Repaired product | Conditional uniform starts | Bits | Prescribe more prime answers | Same description bound |
| [Root condition](#chart-choice-root) | Fixed sizes under (64) | Product reference | $\log H$ | $\eta<b_\delta$, $\delta<1/2$ | Price at least order $v\log H$ |
| [Shared primes](#chart-choice-shared) | Several windows | One uniform translation | $\log H_i$ | Disjoint remaining projections | Additive prices |
| [Reciprocal budget](#chart-choice-mass) | $v<q\le z\le H^\beta$ | $\beta<1$ fixed | Natural | Edit primes with reciprocal sum at most $\rho$ | Same exponential price |
| [Conditional exchange](#chart-choice-defect) | One path, any order | Fresh uniform reply | $\log H$ | Low count and $\sum A_q/q\le\kappa$ | Probability at most $\exp(-cv\log H)$ |
| [Sharp mean](#chart-choice-sharp) | Two voids at 210 | Any order | None | Force both | Minimum $\mathbb E(A_5/5+A_7/7)=4/35$ |
| [Middle primes](#chart-choice-middle) | Twin windows | Uniform on middle interval | $\log H$ | Give away both ends | Add prices on disjoint intervals |
| [Changing late answers](#chart-choice-single) | Singleton tests through $6\sqrt H$ | Independent later replies | $\log H$ | Edit weight at most $\rho\sqrt H/\log H$ | Low count costs $\gg\sqrt H$ bits |
| [Late exchanges](#chart-choice-single-swap) | Same prefix and a polynomial cutoff | Fresh reply from the specified law | $\log H$ | Low count with small weighted defect | Probability at most $\exp(-c\sqrt H/\log H)$ |
| [Physical prefix](#chart-choice-actual) | Tests at zero through $H^\alpha$ | Uniform later phases | $\log H$ | Fixed $0<\alpha<1/4$ | Void price at least order $H^\alpha\log H$ |
| [One address](#chart-choice-zero) | Physical twin centres | Point mass at zero | $\log_2 q$ | All phases prescribed | Strict physical variance excess remains open |
