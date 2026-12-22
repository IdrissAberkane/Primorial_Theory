# Which readings came from the same centre?

A prime can strike a centre only once in the physical sieve. But we just asked a second question at that prime. **What would we see in another residue of the same histogram?** One centre can contribute to those readings again and again.

Try two draws at one hidden centre. Their order will be immaterial. Take another two draws at a second, independently chosen centre. Can we tell if someone has switched the second draws?

We will see an exact group of permitted permutations. In a particular large-price regime the switched law becomes almost perfectly distinguishable from the original, even after we rub out the prime names and keep only their scales. The regime has [two explicit hypotheses](#PART.THM002). The first already requires many surviving pairs. It cannot be assumed in an argument by contradiction starting from a void.

## PART.EX001 · Two equally good choices at thirteen

Keep the [ten clocks at 43](#SHIFT.EX001) from 11 through 43. At each prime choose a residue $a_q$ and give it the clipped price $s_q=[f_q(a_q)]_+$. Divide that price evenly among the still intact centres contributing to $F_q(a_q)$, giving nothing when the price vanishes. Record the contributions **before** the physical strike. In the next histogram the actual departures are those at zero, whichever class we chose to read.

Choose a centre with probability proportional to the total price recorded there. At that centre choose a prime with probability proportional to its contribution. Return it, then draw again by the same rule. Call 11 and 13 the first group, and 17 through 43 the second. For each draw record just its group.

Use a maximizing residue at every prime. At 13 either 8 or 10 works. The total price is the same, about $0.334472$, and the distribution of a single prime is exactly the same. Yet with 8 the price reaches 61 centres, with 10 it reaches 63. Here are the two joint laws, first group first, to six decimal places.
$$
 \begin{pmatrix}.053148&.037489\\ .037489&.871874\end{pmatrix}
 \qquad
 \begin{pmatrix}.053353&.037284\\ .037284&.872078\end{pmatrix}.
$$

![Exchange the second readings of two independent centres. The group probabilities for one draw remain fixed at the two tied residues of thirteen, while the chance of agreement within a centre changes.](../Figures/partners.svg)

For two draws at the same centre the probabilities of agreement are about $0.925022$ and $0.925431$. After switching partners, both give $0.835155$. When every selected residue is zero, a positive contribution can occur only at the prime removing the pair. Then the two draws at a centre always agree.

<!-- partner-lab -->

The [exact computation](#partner-certificate) uses a fraction for every ticket. For a centre carrying group totals $u,v$ and a total price $S$ across all centres, add
$$
 \frac1{S(u+v)}\begin{pmatrix}u^2&uv\\uv&v^2\end{pmatrix}
$$
whenever $u+v>0$. The row sums therefore retain only the group totals. The mixed entry keeps the overlap. In this two-group case the total variation caused by switching the second draws is twice the determinant, as expanding the sixteen ordered outcomes shows. This equals the drop in the probability of agreement of the first pair.

## PART.LEM001 · The price and the law of repeated names

Use the [physical grid](#static) with $X=z^2$, $H\sim X/6$, $l=\log z$, $L=2l$, $\ell=1+\log L$ and the original split $x$. Write $R_q$ for the number of intact pairs just before $q$, and $U$ for the number left immediately after the inclusive stop $Q$. Take any subset $\mathcal Q$ of the clocks $x<q\le Q$. At each choose one residue and any subset $B_q$ of its contributing centres. Each site can occur only once on that clock.

Let $0\le h_{vq}\le 1/R_q$ be the individual charges on those incidences, zero elsewhere. Both [the clipped price](#READ.LEM001) divided among its contributing centres and the full paired price $1/R_q$ per hit are allowed. Put
$$
 s_q=\sum_v h_{vq},\quad S=\sum_q s_q,\quad
 n_v=\#\{q:v\in B_q\},\quad V_q=\sum_{v\in B_q}n_v,\quad V=\sum_v n_v^2 .
$$
For $U>0$ we have
$$
 \boxed{\quad \frac{S^2}{V}\le\sum_q\frac{s_q^2}{V_q}\le\frac{2}{U}.\quad}
$$
Ignore zero denominators with zero numerator. The middle expression has a probabilistic meaning. For $S>0$ let $P_q=s_q/S$ be the law of one prime in the opening experiment. For a second experiment choose a centre proportional to $n_v^2$, then draw two of its names independently and uniformly with replacement. This gives
$$
 \Pr(q,r)=\frac{\#(B_q\cap B_r)}{V},\qquad D_q=\Pr(q)=V_q/V .
$$
Thus the middle expression equals
$$
 \frac{S^2}{V}\left(1+\sum_{D_q>0}\frac{(P_q-D_q)^2}{D_q}\right).
$$
The extra factor measures how far the price law can depart from the law of repeated names.

**Proof.** Rank the sites in reverse order of exit, terminal sites first, as in [the joint estimate](#TERM.LEM002). An incidence at rank $j$ costs at most $w_v=1/\max(j,U)$, even on the test at which it leaves. Summing squares and integrating the tail gives $\sum_v w_v^2\le2/U$. Cauchy's inequality gives
$$
 s_q^2\le V_q\sum_{v\in B_q} w_v^2/n_v .
$$
Divide and sum over names. Each site's square is paid just once. Another application of Cauchy gives the left inequality. Conditioning on the centre proves the two probability formulas. Expand the square for the last identity. ∎

Merging two names with positive denominators loses exactly
$$
 \frac{V_q V_r}{V_q+V_r}
 \left(\frac{s_q}{V_q}-\frac{s_r}{V_r}\right)^2
$$
from the middle expression. This follows by subtraction and applies to groups of names as well.

## PART.PROP001 · A reflection invisible to the degree count

At 43 read just the paired maxima on $17,31,37$. Choose residues $(6,8,8)$ or $(11,8,8)$, reflecting the first residue about zero. The [finite check](#partner-weights) runs the physical departures at **all** earlier primes. The three populations are $88,55,53$ and the selected sizes $12,6,5$ in both cases. Nineteen sites occur once and two occur twice. Thus both $S$ and $V=27$ stay fixed with the full price per hit.

With 6 both overlaps involve 37, at centres 192 and 1452. With 11 the overlaps are with 31 at 1032 and with 37 at 1302. The vector $(V_q)$ changes from $(14,6,7)$ to $(14,7,6)$. The middle quantity of [the price inequality](#PART.LEM001) drops by
$$
 ((6/55)^2-(5/53)^2)/42>0 .
$$
Even the complete histogram of degrees has lost something that the prime labels retain.

## PART.LEM002 · Keeping both prime weights

Give each selected prime its distance from the end of the sieve in log units,
$$
 i_q=\lfloor\log(z/q)\rfloor,\quad
 c_i=l\sum_{q\in\mathcal Q:\, i_q=i}1/q,\quad W_{ij}=(1+i+j)^{-2}.
$$
Index both arrays from zero through $\lfloor\log(z/x)\rfloor$, including empty bands. Define
$$
 k_q=\frac{l^2}{\ell q}\sum_{\substack{r\in\mathcal Q\\r\ne q}}\frac{W_{i_q i_r}}r,\qquad
 K=\sum_{q\in\mathcal Q} k_q,\qquad D=384C_2 H\ell/l^2 ,
$$
where $C_2$ is the [twin product](#STOP.THM001). Uniformly over the choices,
$$
 \sum_q(V_q/D-k_q)_+=o(1),\qquad
 K\le\frac1\ell\sum_i\frac{c_i^2}{1+i}+o(1)
 \le\frac1\ell\sum_i\frac{c_i}{1+i}+o(1)\le1+o(1).
$$

**Proof.** In $V_q$ keep the prime $q$ named while summing its intersections. The diagonal summed over $q$ costs $O(H/l^2)$ by [the single-class estimate](#STOP.LEM001). For $q\ne r$ use [the two-prime proof](#STOP.COR001). Four progressions of length $H/(qr)+O(1)$ still have to pass the earlier physical tests. With $s=\log(z/q)+\log(z/r)$ their total contribution is
$$
 \ll\frac{H}{qr(1+s)^2},
 \qquad\text{and at most}\qquad
 (384 C_2+o(1))\frac{H}{qr s^2}
$$
when $s\to\infty$ and $s\le\eta l$ for a sufficiently small fixed $\eta>0$. The factor 384 counts the four orientations at $96C_2$ apiece. Since $s\in[i_q+i_r,i_q+i_r+2)$, replacing $s^{-2}$ in the second bound by $W_{i_q i_r}$ costs relative error $O(1/s)$.

Prime counting gives $c_i=O(1)$ uniformly, and $c_i\le(1+o(1))/(1-\eta)$ for $i\le\eta l-2$. In fact the reciprocal sum on a full unit log interval follows by partial summation from the prime number theorem, and omission of primes can only lower it. For fixed $m$ the tails $i+j<m$ and $i+j>\eta l-2$ therefore cost $O_{m,\eta}(H/l^2)$ by the first bound. On the rest $\sum_{i,j}W_{ij}=O(\ell)$, since each $i+j=b$ gives at most $b+1$ pairs. First take $m$ large and then $z$ large. This bounds even the sum of the **positive** errors, proving the first assertion.

For the other assertions use $2c_ic_j\le c_i^2+c_j^2$ and $\sum_jW_{ij}\le1/(1+i)+1/(1+i)^2$. The region $i>\eta l-2$ has bounded harmonic sum for fixed $\eta$. Apply the sharper prime bound on the rest and then let $\eta$ decrease to zero. ∎

**The exchange hidden in this estimate.** Suppose $R_c=\sum_{ij} c_i^2 W_{ij}>0$. Give a pair of band indices probability $P_{ij}=c_i^2W_{ij}/R_c$. The affinity of this law to its reversal is $\sum_{ij}\sqrt{P_{ij}P_{ji}}$. In particular
$$
 \ell K+\sum_{q\in\mathcal Q}\frac{l^2 W_{i_q i_q}}{q^2}
 = R_c-\tfrac12\sum_{ij} W_{ij}(c_i-c_j)^2 .
$$
The right side equals $R_c$ times that affinity. The diagonal correction removes identical **primes**, even when many different primes occupy one band. The swap has zero defect exactly when all $c_i$ are equal. This auxiliary law sees the available labels. The actual price law sees which centres carry them.

## PART.THM001 · When a large price prescribes the distribution of names

For this theorem assume along the specified sequence
$$
 \liminf \frac{U L^4}{X\ell}\ge p_0>0,\qquad A=512 C_2/p_0 .
$$
A crossing would give $U<g(Q)\le g(x)=o(X\ell/L^4)$. Hence **on this sequence the account eventually finishes without a crossing** and $U=T_z$. No conclusion below supplies the assumed population.

Let $y_q=s_q/l$, $y=S/l$. Put all unselected prices equal to zero. On the full set of primes $x<q\le z$ write
$$
 \pi_q=\frac{l}{\ell q(1+i_q)} .
$$
Then $\sum\pi_q=1+o(1)$ and for every choice $0\le t_q\le1$, even made after seeing the prices,
$$
 \boxed{\quad\left(\sum_q t_q y_q\right)^2
 \le 4A\sum_{q\in\mathcal Q}t_q^2 k_q+o(1)
 \le 4A\sum_{q\in\mathcal Q}t_q^2\pi_q+o(1).\quad}
$$
In particular $y^2\le4AK+o(1)$. If $y\to2\sqrt A$ then
$$
 \sum_{x<q\le z}|y_q-y\pi_q|\longrightarrow0 .
$$
Under the price law the variable $\log(1+i_q)/\log l$ then converges to the uniform law on $[0,1]$. This is a conditional micro-Haar conclusion in a specific coordinate.

**Proof.** By [the price inequality](#PART.LEM001) and Cauchy,
$$
 \left(\sum_q t_q y_q\right)^2
 \le \frac{2D}{Ul^2}\sum_q t_q^2 V_q/D .
$$
Here $2D/(Ul^2)\le4A+o(1)$ because $H\sim X/6$ and $L^4=16l^4$. Apply [the positive error bound](#PART.LEM002).

For comparison with $\pi_q$, fill the bands with every available prime, obtaining $k_q^*$ in place of $k_q$. On the bands $i\le\eta l-2$ the full $c_i$ lies between $1-o(1)$ and $(1+o(1))/(1-\eta)$ for small fixed $\eta$. The remaining harmonic sum is $O_\eta(1)$. This proves $\sum\pi_q=1+o(1)$. Restricting the full two-prime sum to $i+j\le\eta l-2$ gives $1-o(1)$ as a lower bound since the equal-prime correction is $O(l^2/(\ell x))$. Thus $\sum k_q^*=1+o(1)$. For $i=i_q\le\eta l/2$,
$$
 \frac{k_q^*}{\pi_q}
 \le\frac{1+o(1)}{1-\eta}\left(1+\frac1{1+i}\right)
          +O\left(\frac{1+i}{\eta l}\right).
$$
Indeed, split the sum over $j$ at $\eta l-2$ and integrate the remaining tail. For larger $i$ the ratio is bounded. Summing positive errors against $\pi_q$ and sending $\eta$ to zero gives $\sum|k_q^*-\pi_q|=o(1)$. Use $k_q\le k_q^*$ for the second bound.

For the rigidity assertion pad the list with empty sets and put $a_q=\max(\pi_q,V_q/D)$. Then $\sum(a_q-\pi_q)=o(1)$ by the preceding estimates. The finite inequality gives $\sum y_q^2/a_q\le 4A+o(1)$. Expanding the square of $y_q/a_q-y/\sum a_r$ in the weights $a_q$ and using Cauchy yields
$$
 \left(\sum |y_q-y\pi_q|\right)^2\le4A-y^2+o(1).
$$
Finally sum $\pi_q$ on the bands $1+i\le l^u$ for fixed $0<u<1$. There $c_i=1+o(1)$ uniformly, so the mass tends to $u$ by the harmonic sum. ∎

## PART.COR001 · How many prime exchanges must break?

Keep the population hypothesis. Fix $c>0$ and let $\kappa=c^2/(4A)$. If $S\ge(c-o(1))l$ on the sequence then $\kappa\le1$. For each fixed $0<\delta<\kappa$ put
$$
 h=l^{1-\kappa+\delta},\qquad m_z=z e^{-h}.
$$
More than $m_z$ different primes are needed eventually. More generally, if $0\le t_q\le1$ and $\sum t_q s_q\ge(c-o(1))l$, then $\sum t_q^2>m_z$ eventually.

**Proof.** If $\sum t_q^2\le m_z$ on a subsequence, the primes above $ze^{-h/2}$ contribute at most $(l/\ell)e^{-h/2}$ to $\sum t_q^2\pi_q$. Below that cutoff the harmonic sum starts at $\lfloor h/2\rfloor$. Its normalized mass is at most $\kappa-\delta+o(1)$ by the [full-band calculation](#PART.THM001). This contradicts the weighted inequality. In particular a collection of $o(\log l)$ groups $2^a\le 1+i_q<2^{a+1}$ alone costs $o(l)$ since each has $\pi$-mass $O(1/\ell)$. ∎

**Return to Haar.** Take $s_q=\chi_q$, splitting each price among the sites hit at a maximizing signed phase as in [the opening example](#PART.EX001). This is permitted because $\chi_q\le F_q(a_q)/R_q$. For either [late reading](#READ.LEM001) we obtain the stronger conditional estimate
$$
 H_0\{Y\ge cl\}\le\exp(-2m_z)
$$
when $0<\kappa\le1$. For $\kappa>1$ the event is eventually empty. To prove the bound, take the law conditional on the event if nonempty, and let $t_q$ be the variation distance of its $q$-marginal from uniform. Use the clipped readings to dominate both versions. Their original mean sum is $O(1)$ and changing a marginal raises the mean by at most $\chi_q t_q$. Hence $\sum t_q\chi_q\ge cl-O(1)$. The relative entropy from product Haar is at least the sum of the marginal relative entropies, by the entropy chain rule. Each term is at least $2t_q^2$. Indeed pool on the event giving the variation distance. The binary relative entropy as a function of its first probability has second derivative at least four and minimum zero at the second probability. The entropy of conditioning is the negative log probability, proving the claim.

**After every disclosure.** For a forcing law in [any predictable order](#READ.COR001) even the sum of squared conditional exchange defects $\sum A_q^2$ exceeds $m_z$ outside an event of probability at most $\exp(-m_z)$ eventually.

To see this, drop the $N=\lfloor z\exp(-l^{1-\kappa+\delta/2})\rfloor$ largest $\chi_q$ from the estimate. Their total is at most $(2\sqrt{A(\kappa-\delta/2)}+o(1))l$ by the same harmonic calculation and [the weighted inequality](#PART.THM001). The remaining clocks must supply at least $\gamma l$ for some $\gamma>0$. Since $\sum\chi_q=O(l)$, each remaining peak is $O(l/N)$ and their squares sum to $O(l^2/N)$. On a history with $\sum A_q^2\le m_z$ the sum of conditional means of the remaining clipped scores is therefore at most
$$
 O(1)+\sum_{\text{remaining}}\chi_q A_q\ll1+l\sqrt{m_z/N}=o(l).
$$
Take $s=bN/l$ with a small fixed $b>0$. On a remaining clock $e^{s C_q}\le1+2s C_q$. On a dropped clock use the constant one, still disclosing the answer. Normalize at every step by its conditional mean as in the earlier exchange proof. The product has mean one and on the stated histories is at least $\exp(s(\gamma l-o(l)))$. Since $m_z=o(N)$ this proves the bound. The prime names and the losses refer to readings, which can differ from departures at zero.

## PART.THM002 · Switching partners almost completely changes the law

Use any of the charges of [the finite price inequality](#PART.LEM001) with $S>0$ and $U>0$. Write $s(v)=\sum_q h_{vq}$. Choose a centre $v$ with probability $s(v)/S$, and there draw two independent prime names with probabilities $h_{vq}/s(v)$. A centre of zero price is never sampled. For a prime $q$ keep only
$$
 b(q)=\lfloor\log_2(1+i_q)\rfloor .
$$
Write $p_{ab}$ for the resulting pair law and $\mu$ for either marginal. Repeat with an independent centre. Compare the law of $(a,b,c,d)$ to the one obtained by switching the second observations, $(a,d,c,b)$. Denote their total variation by $\Delta$.

For all sufficiently large $z$,
$$
 \boxed{\qquad
 \frac1{\#\{\text{available scales}\}}
 \le 1-\Delta
 \ll\frac{H}{U l^2 S^2} .\qquad}
$$
In particular **if the population hypothesis holds and $S\ge cl$ for fixed $c>0$**, then
$$
 1-\Delta\asymp_{c,p_0}1/\ell,\qquad
 I(a;b)=\log\ell+O_{c,p_0}(1).
$$
Here $I$ denotes mutual information in nats. The two draws within one centre extend to an infinite exchangeable sequence at every cutoff. This near-total loss when crossing between centres is visible from coarse prime scales alone.

**Proof.** Put $B_{va}=\#\{q:v\in B_q,\ b(q)=a\}$. From [the intersection estimate](#PART.LEM002),
$$
 \sum_v B_{va}B_{vb}\ll (H/l^2)\,2^{-|a-b|}.
$$
Indeed the off-diagonal part has $O(2^{a+b})$ pairs of unit bands and weights $W_{ij}\ll2^{-2\max(a,b)}$. The equal-prime terms occur only at $a=b$ and are covered by the single-class estimate.

Let $P_v(a,b)$ be the conditional pair law, with any probability law at a zero-price site. Each charge is at most the reverse-rank bound $w_v$. Thus $s(v)^2P_v(a,b)\le w_v^2 B_{va}B_{vb}$. Put $\rho_{ab}=(U/2)\sum_v w_v^2 P_v(a,b)$, so $\sum\rho_{ab}\le1$. Using Cauchy on $\sum_v s(v)P_v(a,b)$ gives
$$
 p_{ab}^2\ll \frac{H}{U l^2 S^2}\,2^{-|a-b|}\rho_{ab}.
$$

The overlap $1-\Delta$ sums $\min(p_{ab}p_{cd},p_{ad}p_{cb})$. On $b=d$ the two masses coincide, contributing $\sum_b\mu_b^2$, at least the reciprocal of the number of scales. For the upper bound replace the minimum by the geometric mean. Write $D_*=|a-b|+|c-d|+|a-d|+|c-b|$. Each summand is at most a constant times
$$
 \frac{H}{U l^2 S^2}\,2^{-D_*/4}
 (\rho_{ab}+\rho_{cd}+\rho_{ad}+\rho_{cb})
$$
by the arithmetic-geometric mean inequality. With any one pair of indices fixed, the sum of the geometric factors over the other two is bounded by the square of a convergent geometric sum. This proves the estimate.

Under the two extra hypotheses the right side is $O(1/\ell)$, and there are $O(\ell)$ scales. Thus $\sum\mu_b^2\ll1/\ell$, so the marginal entropy lies between $-\log\sum\mu_b^2$ and the log of the number of scales. It equals $\log\ell+O(1)$. For any integer $j$, the bound on $p_{ab}^2$ and Cauchy over the $O(\ell)$ positions on that diagonal give
$$
 \Pr(b-a=j)\ll 2^{-|j|/2}.
$$
The entropy of the difference is bounded, for example by comparison with probabilities proportional to $2^{-|j|/2}$. The conditional entropy of $b$ given $a$ is at most this difference entropy. Subtract to obtain the assertion. ∎

## PART.COR002 · The group of the observed pairs

Make $m\ge2$ independent repetitions of the two-draw experiment. If $\Delta>0$ the full group preserving the law of the $2m$ recorded positions consists of the $m!$ permutations of pairs and the $2^m$ independent flips inside the pairs. This is the wreath product $S_2\wr S_m$ in its action on pairs.

**Proof.** The listed permutations preserve the joint law by independent repetitions and exchangeability within each pair. A same-centre pair has law $p$. Two positions from different repetitions have law $\mu\otimes\mu$. If these agreed the law on four positions would be a product, giving $\Delta=0$. Hence a permutation preserving the full law must take each original pair to an original pair. If instead $\Delta=0$, projection of the switched law onto the first pair gives $p=\mu\otimes\mu$ and every permutation works. ∎

There is a quantitative conclusion for **every** permutation. Under the two large-price hypotheses, if $k$ original pairs are broken, the overlap with the permuted law is at most
$$
 (C/\ell)^{k/2},
$$
where $C$ is independent of $m$. Put $B_{ab}=\sqrt{p_{ab}}$. Superpose the two pairings. Their alternating cycles include shared pairs as cycles of length two. Summing the square root of the product of the two laws factors over these cycles. On a cycle of length $2j$ each edge contributes one matrix entry, giving $\operatorname{tr}(B^{2j})$ by matrix multiplication. Shared pairs contribute $\operatorname{tr}(B^2)=1$. For $j\ge2$ the real eigenvalues of the symmetric matrix give
$$
 \operatorname{tr}(B^{2j})\le(\operatorname{tr}(B^4))^{j/2}.
$$
The fourth trace is exactly the geometric-mean sum bounded in [the switch proof](#PART.THM002), hence at most $C/\ell$. Multiply over cycles and use the minimum bounded by the geometric mean. For a lower bound let $N$ be the number of scales and $r$ the number of cycles with at least four positions. On such a cycle require the $j$ even positions all to agree. Both laws now give the same mass to that outcome. Its event probability under the original pairing is $\sum_i\mu_i^j\ge N^{1-j}$. Thus the overlap is at least $N^{r-k}$. For disjoint switches of two pairs at a time, $r=k/2$, matching the upper exponent.

This answers a precise version of the question about a group for mixing. The object is the group of an **observed law**. We have specified the observation, measured the cost of leaving its group and recovered the grouping from pair probabilities. The permutations of physical integers preserving a prime test answer [a different question](#EXCH.THM001). To impose an arithmetic restriction on the chosen names, [read the same residue at several primes](#heights).

## Discrepancy blowout chart for the two draws

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [A tie at 13](#chart-part-tie) | Window at 43 | Same price | Probability | Switch the second draws | Two distinct defects |
| [Price and repeats](#chart-part-law) | Chosen hits | Repeated names | Price squared | Keep the names | $\sum s_q^2/V_q\le2/U$ |
| [Reflection](#chart-part-reflect) | Three peak classes | Same degrees | Price squared | Reflect at 17 | Labelled bound changes |
| [Both weights](#chart-part-pair) | Prime bands | Ordered intersections | $D$ | Retain $q,r$ | Total positive error $o(1)$ |
| [Reversal](#chart-part-affinity) | Auxiliary band law | Reversal | Affinity | Nonuniform weights | Exact square loss |
| [Rigidity](#chart-part-rigid) | Large population | Full bands | Variation | Saturate the bound | Uniform log scale in the limit |
| [Prime support](#chart-part-size) | Same | Price above $cl$ | Names | Allow weights | $\sum t_q^2>m_z$ |
| [Conditional tail](#chart-part-haar) | Same | Product Haar | Nats | Force a high reading | At least $2m_z$ |
| [Adaptive tail](#chart-part-path) | Same | Fresh replies | Squared defects | Any predictable order | Above $m_z$ outside probability $e^{-m_z}$ |
| [Switching partners](#chart-part-swap) | Two independent centres | Swap the second draws | Variation | Keep dyadic scales | Overlap of order $1/\ell$ under both hypotheses |
| [Shared information](#chart-part-info) | Same regime | One centre | Nats | Two draws | $\log\ell+O(1)$ |
| [Group](#chart-part-group) | $m$ pairs | Independent repetitions | Permutations | Positive defect | Exactly $2^m m!$ |
| [Every rematching](#chart-part-cycles) | Large price and population | $m$ pairs | Overlap | Break $k$ pairs | At most $(C/\ell)^{k/2}$ |
