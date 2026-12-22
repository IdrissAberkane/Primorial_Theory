# How many different witnesses did the demon have?

In the [experiment at 173](#INDEX.EX002), 485 successful addresses have one assignment and two have two assignments. The latter have both private hits and one of the two special digits on the shared clock. Thus 487 successful addresses give 489 assignments. The number 485 here counts unique assignments before any exclusions. It happens to equal the **total** number of successful addresses after two different digits are forbidden.

Now pick a uniform successful address for a growing block. A row can have two private witnesses. Several rows can also exchange their shared witnesses around a cycle. These two choices lead to the same simple observation. In the typical successful configuration the number of assignments is a power of two.

## ORIENT.LEM001 · A Poisson law from a generating function

For a probability generating function $F(t)=\mathbb E t^N$ of mean $\lambda\ge0$, suppose
$$
 F(t)=\exp\{\lambda(t-1)+(t-1)^2 H(t)\},
 \qquad h_0=\sum_{n\ge0}|[t^n]H|<\infty .
$$
Here $[t^n]$ takes a coefficient. If $h_0/(1+\lambda)$ is sufficiently small, the total variation distance from a Poisson law of mean $\lambda$ is
$$
 \ll h_0/(1+\lambda).
$$

**Proof.** Denote the absolute coefficient sum by $\|\cdot\|_1$. Multiplication costs at most the product of these norms. For $s>0$ the coefficients of $(t-1)e^{s(t-1)}$ are the Poisson probabilities at $n$ times $n/s-1$. Their absolute sum is at most $1/\sqrt{s}$ by the variance, and at most two by subtraction. Split the Poisson exponential into $2j$ identical factors. For $\lambda>0$ this gives
$$
 \|(t-1)^{2j}e^{\lambda(t-1)}\|_1
 \le\min(4,2j/\lambda)^j .
$$
Expand the other exponential. The term $j=0$ is the target law. When $\lambda\ge1$ the remaining absolute sum is at most $\sum_{j\ge1}(2e h_0/\lambda)^j$ by $j!\ge(j/e)^j$. For $\lambda<1$ use $e^{4h_0}-1$. Half this absolute sum bounds the variation. ∎

## ORIENT.LEM002 · How many independent reversals?

Use [the row choices](#MATCH.LEM001) and the [weighted graph](#MATCH.LEM002) on any of the four lists under [the block hypotheses](#MATCH.LEM003). Condition on avoiding small repeats and passing the fair coins at every oriented compatible cycle. The law of their number $h$ has generating function $Z(t)/Z(1)$. Write
$$
 \lambda=\frac{Z'(1)}{Z(1)},\qquad D=\sum_\gamma d_\gamma .
$$
Then $\lambda=D+O(D/L+X^{-10})$ and $h$ is within $O(1/L)$ in total variation of a Poisson variable of mean **$\lambda$**. We allow this parameter to grow. A small relative change in a large mean need not be harmless in variation.

**Proof.** Give a power series the norm $\|f\|_{(2)}=\sum_n2^n|[t^n]f|$. It bounds products by the product of the norms. If $\|u\|_{(2)}<1$, the reciprocal of $1+u$ has norm at most $1/(1-\|u\|_{(2)})$ by geometric expansion.

For any vertex set $V$ let $Z_V$ use just the edges and cycles inside $V$, with the original weights. Write $z_B$ for a term attached to one object $B$, either $-c_e$ or $(t-2)d_\gamma$. The [local estimate](#MATCH.LEM004) gives
$$
 \delta=\max_i\sum_{B\ni i} 2^{\# B}\|z_B\|_{(2)}\ll L^{-2}
$$
where $\#B$ counts vertices. Indeed the norms are $c_e$ and $4d_\gamma$. Separate the disjoint families according to the one object containing $i$, if any. This gives
$$
 \frac{Z_V}{Z_{V\setminus\{i\}}}
 =1+\sum_{B\subseteq V,\,i\in B}z_B
 \frac{Z_{V\setminus B}}{Z_{V\setminus\{i\}}}.
$$
By induction from $Z_\varnothing=1$, every ratio on the left differs from one by norm at most $\delta$. To see this, delete the other vertices of $B$ one at a time on the right. The inverse ratios on smaller sets each have norm at most $(1-\delta)^{-1}\le2$. This proves the claim and invertibility at each step. Each inverse ratio also differs from one by at most $\delta/(1-\delta)$, so deleting $k$ vertices gives a ratio differing from one by at most $(1-\delta)^{-k}-1$.

Differentiate the disjoint-family expansion on the full vertex set. Marking one cycle gives
$$
 \frac{Z'}Z=\sum_\gamma d_\gamma\frac{Z_{V\setminus\gamma}}{Z_V}.
$$
For lengths at most $L$ the difference bound is $O(1/L)$. Longer cycles contribute $O(X^{-10})$ even with a factor $2^k$ by [the same estimate](#MATCH.LEM004). Thus $\|Z'/Z-D\|_{(2)}\ll D/L+X^{-10}$, which also bounds the error at one.

Integrate the series from 1 to $t$ and subtract $\lambda(t-1)$. The contribution from a monomial $t^n$ in the derivative, after removing its value at one and integrating, is
$$
 \frac{t^{n+1}-1-(n+1)(t-1)}{n+1}.
$$
Dividing by $(t-1)^2$ gives a polynomial with nonnegative coefficients summing to $n/2$, at most $2^n$. Thus the remaining quotient has absolute coefficient sum $O(D/L+X^{-10})$. Exponentiation recovers $Z(t)/Z(1)$ by its logarithmic derivative and value at one. Apply [the Poisson comparison](#ORIENT.LEM001). ∎

## ORIENT.THM001 · The law of all assignments on a successful address

Let $N$ be the number of injective assignments of one hit to every row at the actual sampled shift. Condition on $N>0$. Then for
$$
 u_X=\tfrac12\sum_p\Lambda_p,\qquad
 P\sim\operatorname{Poisson}(\lambda+u_X)
$$
we have
$$
 \boxed{\quad\operatorname{TV}\big(\mathcal L(N\mid N>0),\mathcal L(2^P)\big)
 \ll 1/L .\quad}
$$
More precisely, outside a set of conditional probability $O(1/L)$, the alternatives are independent binary decisions under a uniform choice of assignment **at the given address**. Each decision either reverses a cycle or changes a private witness on one row. The counts of the two kinds jointly approach independent Poisson laws of means $\lambda$ and $u_X$ in variation with the same error bound.

**Proof.** Require the [record](#MATCH.LEM001) to have no repeated prime, no compatible cycle involving a large prime and no hit on **any** unused shared prime, even on a row with private hits. The last condition is stronger than the one needed just for the probability of success. In the auxiliary law conditioned on small avoidance, large bad events cost $O(L^{-2})$. On the remainder $1/J=2^{-h}$. Sample the actual private outcomes conditional on their private hit pattern, independently on each row. Require the selected shared residues and no other shared hits. The probability factor on unused shared primes lies between $1-\sum\sigma_p$ and one, uniformly.

Thus on these records the actual measure, divided by $\prod b_p$, and lifted by a uniform choice of one of the $J$ descriptions, is the auxiliary measure with weight $\mathbf1_{\text{no small repeat}}2^{-h}$ times that last factor. The records are disjoint, since the used shared set is exactly the observed hit set. The absence of large cycles does not depend on the chosen description. Indeed a compatible cycle using a large prime is equivalent to the possibility of giving some large prime to another row. The set of reversible small cycles is likewise intrinsic. Relative to one description the others reverse arbitrary subsets of disjoint cycles. Changing the starting description simply reverses the reference orientations on some of them.

By [the matching probability](#MATCH.THM001) and $\sum\sigma_p\ll1/L$, discarding the other addresses and replacing the law by the coin-conditioned auxiliary law just described costs $O(1/L)$ in variation. This comparison holds even if $R$ tends to zero. On the retained addresses all used shared primes are needed on the rows without private hits. Every other row must use a private witness.

Write $v_p=\Lambda_p-\sigma_p$ and let $\tau_p$ be the probability of exactly two private hits given at least one. For large $X$, $v_p\asymp\Lambda_p$. Independence of the private digits gives
$$
 \tau_p=\frac{v_p}{2}+O\left(v_p^2+
 \frac{\sum_{\ell\ \mathrm{private}}w_{p\ell}^2}{v_p}\right),
 \qquad
 \Pr(\text{at least three}\mid\text{positive})\ll v_p^2 .
$$
Indeed the mean number of private hit pairs is $(v_p^2-\sum w_{p\ell}^2)/2$. Its excess over the two-hit probability is at most three times the mean number of triples. Divide by $a_p=v_p+O(v_p^2)$. The estimates in [the normalization proof](#MATCH.THM001) give $\sum\tau_p=u_X+O(1/L)$ and $\sum\tau_p^2\ll L/X$. The total probability of a triple is $O(L/X)$.

Generate independent double-hit indicators with these probabilities on **every** row, independently of the auxiliary choices. On rows with no private hit ignore the generated indicators. The probability of ignoring a positive indicator is at most
$$
 \frac1{1-\mu}\sum_p\tau_p\rho_p\ll\sum_p\sigma_p\ll1/L
$$
by [the one-row avoidance bound](#MATCH.LEM005). The independent sum differs from a Poisson law of parameter $\sum\tau_p$ by at most $O(\sum\tau_p^2)$ in variation. Compare each Bernoulli variable with its Poisson counterpart by the constant and linear terms of the exponential and sum the errors. Adding an independent Poisson variable of the parameter difference costs at most that difference. This gives the asserted joint comparison by [the cycle estimate](#ORIENT.LEM002).

With no triples, $h$ reversible cycles and $j$ private doubles give $2^{h+j}$ assignments. Each of the $h+j$ flips preserves the recorded shift. The uniform assignment law therefore gives independent fair bits, exchangeable even across the two sources of ambiguity. Summing the independent Poisson variables and taking powers of two proves the result. ∎

[Check the factorization](#orientation-certificate) on a triangle, two disjoint triangles and two intersecting triangles. On the first graph the same record can have both a reversible cycle and a choice of private witness.

## ORIENT.THM002 · Unique assignments and the mean multiplicity

The preceding variation estimate alone cannot price a vanishingly rare outcome to relative accuracy or control an unbounded mean. Keeping the polynomial at both endpoints gives
$$
 \boxed{\begin{aligned}
 \Pr(N=1\mid N>0)&=(1+O(1/L))e^{-u_X}\frac{Z(0)}{Z(1)},\\
 \mathbb E[N\mid N>0]&=(1+O(L^{-2}))e^{u_X}\frac{Z(2)}{Z(1)} .
 \end{aligned}}
$$

**Proof of uniqueness.** A row with a private hit must use it in a unique assignment, and the hit must be unique. Otherwise it could switch to a different prime available to no other row. Any unused shared prime hitting any row would also permit a switch. Conversely if no such extra hit occurs, all private hits are unique and the shared choices are injective with no compatible cycle, there is exactly one assignment.

Let $\theta_p$ be the probability of one private hit given a positive count. By the preceding estimates $\prod\theta_p=(1+O(1/L))e^{-u_X}$ and $-\log\theta_p\ll\Lambda_p$. Condition the auxiliary choices on no small repeat and no oriented compatible small cycle, of probability $Z(0)$. Large bad events cost $O(L^{-2})$ even with this conditioning. No extra shared hit costs a multiplicative factor between $1-O(1/L)$ and one. For the private rows multiply by $\prod_{p\notin B}\theta_p$. The factor omitted from the full product satisfies
$$
 1\le\prod_{p\in B}\theta_p^{-1}\le1+O\left(\sum_{p\in B}\Lambda_p\right)
$$
since $\sum\Lambda_p$ is bounded. The conditional expectation of the sum is $O(\sum\sigma_p)=O(1/L)$ by [local avoidance](#MATCH.LEM005). Count each unique record and divide by [the full matching probability](#MATCH.THM001).

**Proof of the mean.** Sum the probability of each injective assignment without dividing by its multiplicity. By [the distinct-prime product](#CH25.THM021), $\mathbb E N$ equals $\prod\Lambda_p$ times the no-repeat probability when rows independently choose primes with probabilities $w_{p\ell}/\Lambda_p$. Aggregate private choices on each row. The new shared probabilities differ from $\pi_{p\ell}$ by relative $O(\Lambda_p)$ by the [row normalization](#MATCH.THM001). Large repeats have total probability $O(L^{-4})$ and can be removed at this relative cost by [local avoidance](#MATCH.LEM005). All the local repeat bounds persist for any mixture of the two rules on separate rows.

Change one row $p$ at a time. Given no small repeat among the others, its chance of repeating at a small prime is at most a constant times $\sum_{e\ni p} c_e=O(L^{-2})$ by the one-row comparison for the other endpoint. The events for distinct incident edges are disjoint. Thus changing the rule on $p$ costs $O(\Lambda_p/L^2)$ in the logarithm of the avoidance probability. Summing gives $O(L^{-2})$. With the original auxiliary weights the no-small-repeat probability is $Z(2)$. Divide by the full matching probability to finish. ∎

## ORIENT.LEM003 · Which primes cannot be replaced?

In one successful address call a prime essential if deleting that prime and all its hits destroys every full matching. Write $e$ for the number of essential primes, $m$ for the number of rows and $j_+$ for the number of rows with at least two private hits. Choose a matching that uses a private hit wherever possible. Draw an arrow from each owner of a shared witness to every other row that the same witness hits. Let $T_r$ count the rows reachable from $r$, including $r$ itself. Then
$$
 \boxed{j_+\le m-e\le j_+
     +\sum_{r:\ \text{an unused shared prime hits }r} T_r .}
$$

**Proof.** Every essential prime is in the chosen matching. Each row with at least two private hits can release its chosen prime. Conversely take any chosen prime that can be omitted. Compare with a matching omitting it. Start at its old owner and follow the new witness, then its old owner and so on. If a new witness was unused, stop. The path cannot revisit an owner because the new witnesses are distinct and the starting prime is omitted. Each move follows an arrow backwards, since another row cannot use a private witness. If the unused witness at the end is private, its row had a private choice already and the path had length zero. Otherwise the starting owner is reachable from a row with an unused shared hit. Conversely pass an unused shared witness to the first row of any simple path, then pass each displaced witness to the next row. This omits the former witness of the last row. Thus the owners of dispensable primes are **exactly the union** of the private multiple rows and the indicated reachable sets. Bounding the size of the union gives the inequality. ∎

## ORIENT.THM003 · The sum of the fresh exchange defects

Under the [four list hypotheses](#MATCH.LEM003), condition on a successful address. For each prime $q$ separately, append an independent uniform digit on its allowed phases. Let $\Delta_q$ be the variation distance after exchanging the actual digit with this fresh reply, retaining every other digit. With $L=\log X$ and $u_X=\tfrac12\sum_p\Lambda_p$,
$$
 \boxed{\quad\sum_q\Delta_q=m-u_X+O(1/L),\qquad
 \operatorname{TV}\big(\mathcal L(m-e\mid N>0),\operatorname{Poisson}(u_X)\big)\ll 1/L .\quad}
$$
This sum has a particularly simple correction. Reversing a cycle changes who owns each prime. It releases none of them.

**One prime.** The exchange preserves the reference product law. Its defect after conditioning is the conditional probability of losing the matching on refreshing $q$, since the two densities are constant on equal-mass events. Let $v_q$ be the fraction of acceptable phases at the other digits as in [the column experiment](#INDEX.LEM001). If $q$ is dispensable all phases work. Thus
$$
 \Delta_q=\mathbb E[\mathbf1_{q\ \mathrm{essential}}(1-v_q)\mid N>0].
$$
When essential, only requested digits can work. A prime below $X^2$ has at most two requesting rows, a larger one at most $m$. There are at least $q-m$ allowed digits and $q\ge2X-1$. With at most $m$ essential primes, the sum of their $v_q$ is $O(m/X+m^2/X^2)=O(1/L)$ on every successful address.

**An extra shared hit.** Use any successful record as in [the record count](#MATCH.LEM001), and uniformly choose one of its compatible assignments. We bound the mean of the sum in [the reachability inequality](#ORIENT.LEM003) without discarding rare histories. For each row $r$ and each fixed assignment, drop the requirement that the record was selected. Conditional on the specified private pattern and occupied residues, an unused shared hit on $r$ costs at most $\sigma_r$ by independence. The record's weight divided by $J$ is bounded by the auxiliary choice weight times $W\prod b_p$, where $W=\mathbf1_{\text{no small repeat}}2^{-h}$. This follows from $1/J\le W$ on injections. The same domination applies after multiplication by any nonnegative function of the choice, such as a path count.

Divide by [the success probability](#MATCH.THM001). It suffices to bound the mean number of simple paths from $r$ under auxiliary small avoidance, counting the path of length zero. A fixed path of length $k$ uses $k$ distinct source rows. Its probability is bounded by $(1-\mu)^{-k}$ times the product of the corresponding arrow probabilities by [relative avoidance](#MATCH.LEM005). Allowing extra walks in the numerical sum and using [the row bound](#MATCH.LEM004) gives at most $\sum_{k\ge0}(\eta/(1-\mu))^k=O(1)$ paths in expectation. Therefore the whole error is $O(\sum_r\sigma_r)=O(1/L)$.

**The private choices.** Given the private hit pattern, success depends only on the shared digits. Positive private counts retain their independent conditional laws. The chance a given row $p$ has no private hit under success is $O(\rho_p)$ by the same record domination and one-row avoidance. By [the double-hit calculation](#ORIENT.THM001), the chance of at least two given a positive count is $\tau_p+O(\xi_p^2)$, where $\xi_p=\Lambda_p-\sigma_p$ is the private mean. These probabilities sum to $u_X+O(1/L)$, and omitting the rows without private hits costs $O(\sum_p\Lambda_p\rho_p)=O(1/L)$ in expectation. Thus $\mathbb E[j_+\mid N>0]=u_X+O(1/L)$. In fact one can couple $j_+$ to a Poisson variable of mean $u_X$ with expected absolute difference $O(1/L)$. Restore the missing independent Bernoulli trials on the omitted rows at the same expected cost. Couple a Poisson variable of mean $s$ to its positive indicator and increase the indicator probability to $s$ for $0\le s\le1$. The expected change in both steps together is at most $2(s-1+e^{-s})\le s^2$. Sum over the trials and couple the parameter difference by independent Poisson addition. The nonnegative integer $m-e-j_+$ has expectation $O(1/L)$ by the path bound, so it is nonzero with probability $O(1/L)$. The same coupling consequently works for $m-e$, proving both conclusions. ∎

At [173 and its two private clocks](#INDEX.EX002), the numbers of successes requiring 59, 173 and 257 respectively are 428, 314 and 230. Each essential occurrence permits one digit. The [exact check](#essential-certificate) gives the sum of the three defects as
$$
 \frac{428(58/59)+314(172/173)+230(256/257)}{487}
 \simeq 1.97543 .
$$

## ORIENT.COR001 · The set can be unique while its assignment is not

Given success, all matchings use exactly the same set of primes if and only if $e=m$. Each of the $m$ primes is then essential. Conversely, every matching must include all the essential primes. Thus [the release law](#ORIENT.THM003) gives
$$
 \Pr(e=m\mid N>0)=e^{-u_X}+O(1/L)\ \longrightarrow\ 2^{-d/2}.
$$
On the basic Fibonacci list **the proportion of successful shifts with a unique set of witnesses tends to one half**. This half needs no assumption on $C$. Whether the probability of success itself is asymptotic to half the product of means is a [different question](#MATCH.COR001).

Even a fixed set may admit several assignments. As $N=1$ implies $e=m$ on success, [the unique assignment estimate](#ORIENT.THM002) gives
$$
 \Pr(N=1\mid N>0,\ e=m)=(1+O(1/L))\,Z(0)/Z(1).
$$
Integrating the [logarithmic derivative](#ORIENT.LEM002) over $[0,1]$ yields
$$
 -\log\Pr(N=1\mid N>0,\ e=m)=D+O((1+D)/L).
$$
Thus the conditional chance of a unique assignment given a unique set tends to one exactly when $D\to0$. On a list with no small shared primes $D=0$. On the basic two-sign list the [power saving for cycles](#COMPAT.THM001) does not by itself give this limit.

**At the physical origin.** Within one family ranges from different rows can share trial primes but actual divisors cannot coincide. The law above samples a successful shift. It does not impose its typical multiplicity at zero. A last [Mersenne](#chart-mersenne) or [Fibonacci](#chart-fibonacci) prime remains an open possibility. To measure [the obstruction on the basic Fibonacci list](#compatibility), return to the two signs at a shared prime.

## Discrepancy blowout chart for the number of assignments

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [Poisson comparison](#chart-orient-smooth) | Count law | Same mean | Variation | Second-order remainder | $O(h_0/(1+\lambda))$ |
| [Reversals](#chart-orient-reverse) | Auxiliary choices | Small avoidance | Variation | Count compatible cycles | Poisson of mean $Z'(1)/Z(1)$ within $O(1/L)$ |
| [All assignments](#chart-orient-all) | Successful addresses | Four lists | Variation | Count every injection | A power of two with Poisson exponent within $O(1/L)$ |
| [Exchangeable choices](#chart-orient-bits) | One successful address | Uniform assignment | Bits | Separate private doubles and cycles | Independent fair flips on the stated good event |
| [Unique assignment](#chart-orient-unique) | Successful addresses | $Z(0)/Z(1)$ | Relative error | Exclude every unused hit | $e^{-u_X}$ times the ratio to $O(1/L)$ |
| [Essential witnesses](#chart-orient-essential) | Successful shift | Fixed matching | Rows | Follow unused witnesses | Exact union of dispensable owners |
| [Fresh replies](#chart-orient-fresh) | Successful shifts | All other digits retained | Sum of defects | Replace each digit independently | $m-u_X+O(1/L)$ |
| [Dispensable witnesses](#chart-orient-release) | Successful shifts | Private multiples | Expected coupling error | Count $m-e$ | $O(1/L)$ from Poisson of mean $u_X$ |
| [Unique set](#chart-orient-set) | Successful shifts | All four lists | Probability | Retain only the set of witnesses | Limit $2^{-d/2}$ |
| [Unique owners](#chart-orient-owners) | One possible witness set | Successful shifts | Negative log probability | Require one assignment | $D+O((1+D)/L)$ |
| [Mean multiplicity](#chart-orient-mean) | Successful addresses | $Z(2)/Z(1)$ | Relative error | Count with multiplicity | $e^{u_X}$ times the ratio to $O(L^{-2})$ |
