# Can we read the whole exchange from pairs?

A perfect exchange of counts can hide a failure of exchangeability on the sites. How much more must we remember? For the [shifted exponential rows](#thinning), start with a table. Put the probability that **both** names pass in each cell off the diagonal. On a growing wheel this table measures the cost of every relabelling to first order, even a swap of just two names. To see the cost of a small move we must sometimes keep the changes in the row sums as well.

## LABEL.EX001 · One pair stands out at five

Return to $9,25,7,23$ and the [fifteen even shifts](#THIN.EX001). Every site passes eight times. The sites $25,7$ agree modulo three. All other pairs disagree there. At five all sites have distinct residues. Thus $25,7$ pass together six times, every other pair three times.

Exchanging $9$ with $25$ moves the distinguished pair to $9,7$. Exchanging both signs at fixed index moves it to $23,9$. Either way one cell of the unordered pair table loses three fifteenths and one gains three fifteenths. Yet the changes in the full law differ.

![Two moves change the pair table by the same amount at five, while the full law distinguishes moving just one end of the pair from moving both.](../Figures/labels.svg)

<!-- labels-lab -->

Each individual site has the same chance of passing after any permutation. The **group** preserving the full law here is exactly the group preserving the distinguished pair. Indeed, preserving the pair is necessary. It is also sufficient. The three equally likely strike sets at three are $\{9\}$, $\{25,7\}$ and $\{23\}$. At five every site has a different residue. Hence each of these two strike laws is preserved by the independent interchanges within $\{9,23\}$ and $\{25,7\}$, as is the [whole law](#THIN.LEM001). The pair table gets the group right before it gets the distances right.

**The larger experiment.** Keep [the same output model](#THIN.LEM002). Test $z<nb^n+a\le z^2$ for a fixed base $b\ge2$ and a fixed finite list of distinct offsets. Use one common additive shift. Let $H=\log z$, prescribe **any** residues of the shift through $y$ and keep the surviving labels $S$ with outputs $x_i$. We assume at least one active row and
$$
 y\longrightarrow\infty,\qquad y\le H^{1/80}.
$$
Write $P$ for the final law on subsets $X\subseteq S$ after testing at independent uniform phases on the remaining primes through $z$. Compare it to $Q$ which keeps the $N=|S|$ labels independently with probability $d=\prod_{y<q\le z}(1-1/q)$. Both give the same one-site probability $d$ and the same mean $\mu=Nd\asymp1$. The last bound follows from the [uniform cell estimate](#THIN.LEM002) and Mertens. Write $K=|X|$.

**Where to look.** The [signed expansion](#LABEL.THM001) predicts the cost of any event. The [pair formula](#LABEL.THM002) measures a specific permutation. The [largest defect](#LABEL.THM003) gives the best test when we may move a prescribed number of names. The [count and variance comparison](#LABEL.COR001) explains why forgetting the names can miss almost all the discrepancy.

## LABEL.LEM001 · The signed contribution of a single clock

Take two laws of a strike set $V$ on any finite set $J$ with equal one-site probabilities. For an unordered pair $e=\{i,j\}$ let $c_e$ be the first probability of striking both minus the second. For each fixed $J$ the difference of the two laws of **what remains** equals
$$
 \sum_{e\subseteq J}c_e
 \left(\delta_J-\delta_{J\setminus\{i\}}-\delta_{J\setminus\{j\}}
                 +\delta_{J\setminus e}\right)+E .
$$
Here and below a sum over $e$ uses each unordered pair once. The absolute mass $\|E\|_1$ is at most $4/3$ times the sum of the two expectations of $(|V|)_3$, where $(m)_3=m(m-1)(m-2)$.

**Proof.** Work with the strikes before taking complements. The displayed four masses now sit at $\varnothing,\{i\},\{j\},e$. They have zero total and zero one-site marginals. They reproduce the signed probability of striking each pair exactly. After subtraction the remainder has all these quantities zero. For each mass on a set $U$ of size $m\ge3$ we must therefore take its negative at each pair in $U$, add $m-2$ times that mass at each singleton in $U$ and subtract $\binom{m-1}{2}$ times the mass at the empty set. These are forced successively by the pair, singleton and total equations. The sum of the absolute coefficients is
$$
 1+\binom m2+m(m-2)+\binom{m-1}2=2(m-1)^2\le\tfrac43(m)_3 .
$$
Sum and take complements. ∎

This local identity explains the signs. On the first two levels, zero total and equal marginal probabilities leave only one possible pattern for moving the mass of a pair. Three or more strikes pay for the remainder.

## LABEL.LEM002 · How often can one name share a strike?

Use the band and scales
$$
 \mathcal B=\{q\text{ prime}:y<q\le y\log y\},\qquad
 W=\sum_{q\in\mathcal B}\frac1{q^2}\sim\frac1{y\log y},
 \qquad \delta=\frac{\log\log y}{\log y}.
$$
The equivalent follows by partial summation of the prime number theorem. The same calculation gives $\sum_{\mathcal B}1/q\ll\delta$. Give each pair the weight
$$
 h_e=\sum_{\substack{q\in\mathcal B\\q\mid x_i-x_j}}\frac1q,
 \qquad C_e=h_e-W,\qquad C_i=\sum_{j\ne i}C_{\{i,j\}}.
$$
Write $G$ for the graph joining pairs with $h_e>0$ and $H_i=\sum_{j\ne i}h_{\{i,j\}}$ for the weighted degree. The following estimates hold uniformly over all histories.
$$
 \max_i\deg_G(i)\ll N\delta,\qquad
 H_i\asymp NW,\qquad
 \sum_i|C_i|\ll N^2 W\delta^2 .
$$
If $\log y=o(\log H)$ then $H_i\sim NW$ uniformly. For **every** $T\subseteq S$ we have
$$
 \left|\sum_{e\subseteq T} C_e\right|
 \ll \frac{|T|H}{y^2}+|T|\delta .
$$

**Proof.** Each cell modulo $q\in\mathcal B$ on $S$ contains between constant multiples of $N/q$. Apply [the short index estimate](#THIN.LEM002) at $x=y\log y$ with tests only through $y$ and the specified extra cell. If $\log y=o(\log H)$ the relative errors tend to zero. Since $N/q\to\infty$ uniformly, adding the numbers of neighbours over the band, with and without weights, gives the degree statements.

**Pooling the cell errors.** On the original list of $L\asymp H$ labels before prescribing anything, use the inner product with weights $1/L$. Consider the functions
$$
 f_{q,t}(i)=\sqrt q\,(\mathbf1_{x_i\equiv t\bmod q}-1/q),
 \qquad q\in\mathcal B,\quad t\bmod q .
$$
On independent uniform cells the matrix of their inner products is block diagonal, with each block the orthogonal projection away from constants. On the actual list one prescribed cell has mass $1/q+O(q/H)$ and two at distinct primes have mass $1/(qr)+O(qr/H)$ by the complete-period calculation in the same lemma, applied separately to each row. With $x=y\log y$ each matrix entry changes by $O(x^3/H)$ at most, including entries at one prime. The maximum absolute row sum of the error is $O(x^5/H)=o(1)$ as there are $O(x^2)$ functions. The symmetric matrix of errors has operator norm at most that row sum.

For any subset $T$ of the original labels let $n_{q,t}(T)$ be its cell sizes and $v_{q,t}(T)=n_{q,t}(T)-|T|/q$. Apply the resulting squared norm bound to the indicator of $T$. Since the map taking inner products with the $f_{q,t}$ has squared norm equal to the largest eigenvalue of their Gram matrix, this gives
$$
 \sum_{q,t}q\,v_{q,t}(T)^2\le (1+o(1))L|T| .
$$
For $T\subseteq S$ put $k=|T|$. Count ordered pairs from $T$ to $S$, removing the diagonal, to obtain
$$
 \sum_{i\in T} C_i
 =\sum_{q\in\mathcal B}\frac1q\sum_t v_{q,t}(T)v_{q,t}(S)
    -k\sum_{q\in\mathcal B}(1/q-1/q^2).
$$
Cauchy bounds the first sum in absolute value by $O(H\sqrt{kN}/y^2)$. Take $T$ first where $C_i$ is positive, then where it is negative. The total is $O(HN/y^2+N\delta)\ll N^2W\delta^2$ since $N\asymp H/\log y$ and $H\ge y^{80}$. Taking both endpoints in $T$ instead proves the last assertion after dividing by two. ∎

## LABEL.THM001 · Predicting an event from its pairs

For $e=\{i,j\}$ put $M_e=P(e\subseteq X)$ and $X_i=\mathbf1_{i\in X}$. For any event $F$ of the final subset,
$$
 \boxed{\quad
 P(F)-Q(F)=\sum_e(M_e-d^2)\,Q(F\mid e\subseteq X)+O(W\delta).
 \quad}
$$
In particular this is a single uniform estimate over all observations. It uses the two-site probabilities on the **actual surviving labels** of the prefix. They are explicit,
$$
 M_{\{i,j\}}=\prod_{y<q\le z}\left(1-\frac{2-\mathbf1_{q\mid x_i-x_j}}q\right).
$$

For a single swap we will need to see a much smaller discrepancy. The following two more precise estimates retain the information at each name. With $C_e$ as [above](#LABEL.LEM002), write
$$
 \begin{aligned}
 P-Q &= \left(\sum_{e=\{i,j\}} C_e(X_i-d)(X_j-d)\right)Q+E,\\
 M_e-d^2 &=d^2 C_e+r_e.
 \end{aligned}
$$
For each $i$ we have
$$
 \|E\|_1\ll W\delta,\qquad
 \sum_{X\ni i}|E(X)|+\sum_{e\ni i}|r_e|\ll dW\delta .
$$

**Proof.** Replace primes from last to first as in [the two-strike bound](#THIN.THM001). For the replacement at $q$ take the actual smaller primes, independent thinning by the larger ones, and let $J$ be the set present with $q$ omitted. Write
$$
 p_q=\prod_{q<r\le z}(1-1/r)\ll\frac{\log q}{H},\qquad
 c_{q,e}=\frac{\mathbf1_{q\mid x_i-x_j}}q-\frac1{q^2}.
$$
The pair change for a pair in $J$ is exactly $c_{q,e}$. This is both the difference in double strikes and the difference in double passes.

**Discarding the late tail.** The sum of the signed changes at primes above $y\log y$ has absolute mass $O(W\delta)$ by [the replacement estimates](#THIN.THM002). Here is the accounting including the restriction to final sets containing a particular $i$.

Given the actual lower phases, the $n$ sites present before $q$ enter $J$ independently with probability $p_q$. In absolute mass the charge for each ordered pair of distinct present sites is bounded by a constant times
$$
 p_q^2\left(\frac{\mathbf1_{q\mid x_j-x_l}}q+\frac1{q^2}\right).
$$
For a final set containing $i$ we need $i\in J$. The probability it passes the lower primes is $d/((1-1/q)p_q)$. A charged pair omitting $i$ also pays the additional probability $p_q$ of its being in $J$ after the higher tests. Thus all the uniform estimates on these pairs acquire a factor $O(d)$. For pairs containing $i$ multiply the row bound alone by $O(d/p_q)$. The same row bound controls the sum of absolute two-site errors incident to $i$.

* Up to $H^{1/32}$ every lower history has $n\ll H/\log q$ and each $q$-cell has size $O(H/(q\log q))$. The explicit block proof of [the cell estimate](#THIN.LEM002) works unchanged since $4\cdot5+10=30<32$. Thus the whole charge at $q$ is $O(1/q^2)$ and the restricted one $O(d/q^2)$. Above $y\log y$ these sum to $O(W/\log y)$ and $O(dW/\log y)$.
* Above $H^{1/32}$ the uniform total from [the unrestricted pair counts](#THIN.LEM003) is $O(\log H/H^{1/32}+(\log H)^2/H)$ by the three ranges in THIN.THM002. For the row of $i$ through $H^2$, even the largest cell has size $O(H/\sqrt q+\sqrt H)$ by the sum of squared cell sizes, diagonal included. Dividing the restricted row charge by $d$ leaves at most a constant times
$$
 \sum_{H^{1/32}<q\le H^2}\log q
 \left(q^{-3/2}+\frac1{\sqrt H\,q}+\frac1{q^2}\right)
 \ll H^{-1/64}+\frac{\log H}{\sqrt H}.
$$
Here we used partial summation over primes. Above $H^2$, for each fixed partner the coincident part divided by $d$ costs at most a constant times $\sum_{q\mid x_i-x_j,\ q>H^2}\log q/(Hq)\ll H^{-2}$ by the logarithmic divisor bound. There are $O(H)$ partners. The independent part costs $O(\sum_{q>H^2}(\log q)/q^2)$ after summing the row. All these estimates are $o(W\delta)$ because $y\le H^{1/80}$.

**Keeping one pair in the band.** For $q\in\mathcal B$ we have $p_q\asymp d$. Start with $J_0$ obtained by the independent higher thinning of $S$. Use the actual lower tests on $J_0$ to get $J$. Instead use independent tests from $y$ through $q$ on $J_0$ to get $X\sim Q$. In this coupling $J,X\subseteq J_0$. Given any two or three specified sites in $J_0$, the probability $J\ne X$ is
$$
 \le 2(3+Np_q)\sum_{y<r\le q}1/r\ll\delta .
$$
Indeed, the expected size of $J_0$ after conditioning is at most $3+Np_q$, and any difference requires at least one removal by one of the two lower procedures.

Apply [the signed single-clock comparison](#LABEL.LEM001) on $J$. The expected third factorial strike moments are $O(q^{-3})$. To see this, enlarge $J$ to $J_0$. Write $n_t$ for the sizes of the cells on $S$ at $q$. By the cell bounds,
$$
 p_q^3\left(\frac1q\sum_t n_t^3+\frac{N^3}{q^3}\right)\ll q^{-3}.
$$
If we require $i\in J_0$, triples not containing $i$ pay another $p_q$. Those containing it have at most $O((N/q)^2)$ possible coincident partners in its cell and $O(N^2)$ partners for the independent term. Thus the restricted bound is $O(d/q^3)$. This controls the corresponding remainders because the signed measures are supported on subsets of $J$.

Now replace $J$ by $X$ in the four masses for each pair. The change costs at most $8|c_{q,e}|$ and requires the pair to belong to $J_0$ and $J\ne X$. Since
$$
 \sum_e |c_{q,e}|\ll N^2/q^2,\qquad
 \sum_{e\ni i}|c_{q,e}|\ll N/q^2 ,
$$
the coupling gives total cost $O(\delta/q^2)$. With a specified $i$ we use the second sum for incident pairs, and for all others require three sites in $J_0$. This gives $O(d\delta/q^2)$. For the two-site probabilities themselves the change is just $c_{q,e}\Pr(e\subseteq J)$. The same comparison replaces the probability by $d^2$ with summed incident error $O(d\delta/q^2)$. Summing the band proves the claimed bound on $r_e$.

**Why centre the pair?** When $X\sim Q$, averaging the four masses for $e\subseteq X$ gives density $(X_i-d)(X_j-d)/(1-d)^2$ relative to $Q$, by checking the four states of the two sites. Summing $c_{q,e}$ over the band gives $C_e$. Dropping the denominator costs $O(dW)$ in absolute mass. Indeed $\mathbb E_Q|X_i-d|\le2d$ and $\sum_e|C_e|\ll N^2W$. For a fixed name the restricted cost is $O(d^2W)$ by the same separation into incident and other pairs, since $\sum_{e\ni i}|C_e|\ll NW$. Both fit the stated errors. This proves the centred expansion.

Finally, expanding the centred products leaves linear and constant terms of total absolute mass at most $2d^2\sum_i|C_i|\ll W\delta^2$ by [the pooled estimate](#LABEL.LEM002). For the quadratic terms use $\mathbb E_Q[\mathbf1_F X_iX_j]=d^2Q(F\mid e\subseteq X)$. Replacing $d^2 C_e$ by $M_e-d^2$ costs at most $\sum_e|r_e|\ll NdW\delta$. This proves the event formula. ∎

## LABEL.COR001 · The variance can lose the entire first-order signal

With the same hypotheses let $B$ be the descending replacement bound of [THIN.THM001](#THIN.THM001). Then
$$
 \begin{aligned}
 \operatorname{Var}_P K-Nd(1-d)&=O(W\delta),\\
 \sum_{i\ne j}|M_{\{i,j\}}-d^2|&=\big(2\mu^2+O(\delta)\big)W,\\
 B&=\big(2\mu^2+O(\delta)\big)W .
 \end{aligned}
$$
The sum is over **ordered** pairs. Even the vector of all active row counts has distance $O(W\delta)$ from independent Poisson variables of means $N_jd$, with $N_j$ the number of labels in row $j$ after the prescribed tests. The price in bits of an all-row void is $\mu/\log 2+O(W\delta)$.

**Proof.** Sum the [pair expansion](#LABEL.THM001) with signs. The signed difference of the ordered second factorial moments is the variance difference since both means equal $\mu$. It is $O(W\delta)$ by the bound on $\sum_i|C_i|$ and the summed errors. In particular
$$
 d^2\sum_e h_e=\binom N2 d^2 W+O(W\delta^2)
 =\tfrac12\mu^2W+O(W\delta^2)
$$
by [the degree estimate](#LABEL.LEM002), independently of the errors. Only $O(N^2\delta)$ pairs have positive weight. Thus $d^2\sum_e\min(h_e,W)\ll W\delta$. The absolute differences add the two masses to leading order. For $B$ the same comparison replaces $c_{q,e}$ by the sum of its two unsigned components. The bounds on each substitution used this very sum, so the two masses again add. Double for ordered pairs.

Condition under $Q$ on every row count. The conditional inclusion probability of a pair is constant within each row pair, including pairs in the same row. Its average is $d^2$. The signed sum of $C_e$ on each such class is $O(N^2W\delta^2)$ by the subset estimate in LABEL.LEM002, using the two rows separately and their union for a cross term. In the uncentred expansion the conditional mean of $\sum_{e\subseteq X} C_e$ therefore has expected absolute value $O(W\delta^2)$ after adding the fixed number of classes. This gives distance $O(W\delta)$ for the counts.

A single Bernoulli choice of mean $d$ has distance $d(1-e^{-d})\le d^2$ from the Poisson law of that mean, by comparing the masses at zero and one. Coupling each independently costs $Nd^2=o(W\delta)$. The Poisson void probability is $e^{-\mu}$, bounded away from zero. Taking the negative binary logarithm proves the price. ∎

The actual means carry the history. Replacing them by their limits requires a separate error estimate. In particular the preceding variance samples **unseen prime phases**, whereas [the conserved variance at zero](#ZERO.THM001) samples physical centres. Neither the cancellation nor the Poisson price decides the sign at that fixed address.

## LABEL.THM002 · The cost of every permutation

Write $s_i=\sum_{j\ne i}M_{\{i,j\}}$. This is the expected number of other survivors counted only when $i$ passes. Under the [same prefix assumptions](#LABEL.EX001) let $\pi$ move $k$ names in $S$. Uniformly over **every** such permutation and every history,
$$
 \boxed{\quad
 2\operatorname{TV}(P,\pi_*P)=
 \sum_e |M_e-M_{\pi e}|+\sum_i |s_i-s_{\pi i}|
       +O(kdW\delta).
 \quad}
$$
This is an additive estimate. An individual symmetry can have zero defect. For a swap of $i,j$ alone it gives
$$
 \operatorname{TV}(P,(i\,j)_*P)=
 \sum_{l\ne i,j}|M_{\{i,l\}}-M_{\{j,l\}}|
      +|s_i-s_j|+O(dW\delta).
$$
For the whole group the second sum in the box is $o(W)$ by the pooled degree bound. On a smaller group we retain the term. It measures the change in the expected number of partners of each moved label.

**Proof.** Take $T$ to be the support of $\pi$. We may compare with the inverse permutation since total variation is preserved by relabelling. The remainder in the [centred expansion](#LABEL.THM001) cancels on sets missing $T$. On the rest it costs $O(kdW\delta)$ by summing the restricted errors over $T$. The independent law is invariant. The constants in the centred expansion cancel upon relabelling. Thus twice the defect equals, to this accuracy,
$$
 \mathbb E_Q\left|
    \sum_{e\subseteq X}w_e-d\sum_{i\in X}t_i
 \right|,\qquad
 w_e=h_e-h_{\pi e},\qquad t_i=C_i-C_{\pi i}=H_i-H_{\pi i}.
$$

Join pairs with nonzero $w_e$. Their graph has maximum degree $\Delta\ll N\delta$ by [the two degree estimates](#LABEL.LEM002) before and after the permutation. Its number of edges $m_*$ is $O(N^2\delta)$. Moreover $\sum_e|w_e|\ll kNW$ since only edges meeting $T$ change.

* Given any one of these edges retained by $Q$, the chance of any other such edge is at most $2\Delta d+m_*d^2=O(\delta)$. This counts edges sharing an endpoint and disjoint edges separately. Therefore the expected absolute quadratic sum differs from $d^2\sum_e|w_e|$ by $O(kdW\delta)$. For the lower bound keep just outcomes containing a unique edge.
* Given any one name retained, the probability of some such edge is at most $\Delta d+m_*d^2=O(\delta)$. On outcomes with no edge the linear term contributes its full absolute value. On the other outcomes the loss from adding the two absolute values separately is at most twice the absolute linear term. Its expected cost there is $O(d^2\delta\sum_i|t_i|)=O(kdW\delta)$ by the weighted degree bound.
* In the linear term alone the triangle bound $d^2\sum_i|t_i|$ loses at most $d^2(k-1)d\sum_i|t_i|$. Indeed, given a moved name kept, the probability of another moved name is at most $(k-1)d$. This time use $\sum_i|t_i|\le2\sum_i|C_i|\ll N^2W\delta^2$. The loss is $O(kdW\delta)$ even for large $k$.

We have thus obtained
$$
 2\operatorname{TV}(P,\pi_*P)
 =d^2\left(\sum_e|h_e-h_{\pi e}|+\sum_i|H_i-H_{\pi i}|\right)
   +O(kdW\delta).
$$
Replace the weighted edges by the actual pair probabilities using $M_e=d^2(1-W+h_e)+r_e$. The constant part cancels. Summing $|r_e|$ on pairs meeting $T$ costs $O(kdW\delta)$, both for the edges and for the moved row sums. This proves the formula. ∎

**FINOGA.** The exact finite group preserves [all inclusion probabilities](#THIN.LEM001). Here a much smaller table measures the leading discrepancy. Every permutation preserves the sum of the entries. The entries themselves may move. At the level of a particular label one must also follow its total. The [four-site experiment](#LABEL.EX001) shows why the limiting estimate has an error term. The [finite checks](#signed-pairs-certificate) compare the actual atom tables, row sums and overlaps before taking any limit.

## LABEL.THM003 · How many names must move?

Let $\epsilon_k$ be the greatest defect among permutations moving at most $k$ of the $N$ labels, $2\le k\le N$. Put
$$
 A_k=\binom N2-\binom{N-k}2=\frac{k(2N-k-1)}2 .
$$
This is the number of pairs touching a specified set of $k$ names. Write $D(P)$ for distance to the nearest exchangeable law and $e_y=\operatorname{TV}(P,Q)$ as in [the thinning experiment](#THIN.THM002). Then
$$
 \boxed{\quad D(P)\sim\epsilon_N\sim e_y\sim
          \frac{\mu^2}{2y\log y}.\quad}
$$
For any fixed $0<\rho\le1$, moving at most $\lfloor\rho N\rfloor$ names reveals a fraction tending to $2\rho-\rho^2$ of the largest defect. In particular **half the names reveal three quarters**. More precisely,
$$
 \epsilon_k=d^2 A_k W
  \left(1+O\left(\delta+\sqrt{N/k}\,\frac{\log^2 y}{y}\right)\right).
$$
Throughout the allowed range $y\le H^{1/80}$, the largest single swap satisfies
$$
 \epsilon_2=2d^2\max_i H_i\,(1+O(\delta)).
$$
If $\log y=o(\log H)$ then $\epsilon_k\sim d^2 A_k W$ uniformly all the way down to $k=2$. In that range one swap reveals a fraction asymptotic to $4/N$ of the largest defect.

**Proof of the permutation bounds.** In [the weighted formula](#LABEL.THM002) take a permutation supported inside $T$, $|T|=k$. Its unordered edge contribution after dividing by two and before multiplying by $d^2$ is
$$
 \sum_{e\cap T\ne\varnothing}\big(h_e-\min(h_e,h_{\pi e})\big).
$$
The incident weight is $\sum_{i\in T}H_i-\sum_{e\subseteq T}h_e$. By the Gram calculation of [LABEL.LEM002](#LABEL.LEM002), applied separately on the positive and negative parts of $C_i$ inside $T$,
$$
 \sum_{i\in T}|C_i|\ll H\sqrt{kN}/y^2+k\delta .
$$
The row term after division by two is at most this sum. The internal weight is $\binom k2 W+O(kH/y^2+k\delta)$ by the subset estimate. Thus the sum of the two contributions is at most $A_kW+O(H\sqrt{kN}/y^2+k\delta)$. Use $A_k\asymp kN$, $N\asymp H/\log y$ and $W\asymp1/(y\log y)$ for the stated relative error. When $\log y=o(\log H)$ the individual estimates $H_i\sim NW$ give instead an $o(kNW)$ error uniformly, since the error for the internal weight is already $o(kNW)$.

**Attaining the incident weight.** Take a uniformly random cycle of length $k$ on $N$ names, including the uniform choice of its support. Each edge has probability $A_k/\binom N2$ of meeting the support. Given that it does, the edge can return to itself only at $k=2$, with conditional probability $1/(2N-3)$. For other images, conditional on sharing one endpoint or sharing none, the image is uniform in that class by the permutations preserving the original edge. At most an $O(\delta)$ fraction of either class carries positive weight, by the maximum degree bound. Thus the expected overlap costs only $O(\delta)$ of the expected incident weight. That incident weight is $A_kW(1+O(\delta^2))$ by the pooled estimate. Discarding the nonnegative row term gives the lower bound with relative error $O(\delta)$ for all $k$.

**Just two names.** For the swap of $i,j$ the weighted formula simplifies to
$$
 2d^2\left(\max(H_i,H_j)-h_{\{i,j\}}-
      \sum_{l\ne i,j}\min(h_{\{i,l\}},h_{\{j,l\}})\right)
       +O(dW\delta).
$$
Take $i$ of maximal degree in weight and $j$ uniformly among the others. The expected subtractions are at most $H_i(1+\max_l\deg_G(l))/(N-1)=O(H_i\delta)$. Some partner realizes this bound or better. The matching upper bound follows by dropping both subtractions.

**Distance to every exchangeable law.** Put $U(X)=\sum_{e\subseteq X}h_e$. The [signed expansion](#LABEL.THM001) and pooled estimate give
$$
 P-Q=\left(U(X)-\binom K2 W\right)Q+E',\qquad
 \|E'\|_1\ll W\delta .
$$
Both nonnegative terms have mass $\mu^2 W/2+O(W\delta^2)$ by [the pair calculation](#LABEL.COR001), giving the upper bound on $e_y$. To match it choose an integer $J\ge2$ and let $F$ be the event that $U>0$ and $K\le J$. Given $K$, let $\theta_K$ be the probability of $F$ under uniform allocation of the $K$ names. Then $0\le\theta_K\ll J^2\delta$ by the maximum degree bound. The score $\mathbf1_F-\theta_K$ has mean zero under any exchangeable law, including $Q$, and range of length at most $1+O(J^2\delta)$. The count term in the expansion also integrates to zero against this score.

Conditional on retaining any one pair under $Q$, the expected number of other sites is at most $\mu$. Consequently $\mathbb E_Q[U\,\mathbf1_{K>J}]\ll W/J$ for large $J$. The expected score under $P$ is therefore at least $\mu^2W/2-O(W/J+J^2W\delta)$. Divide by the range length and take first $y$ and then $J$ to infinity. This gives the lower bound on $D(P)$. Since $D(P)\le e_y$, and we already evaluated $\epsilon_N$, the three equivalents follow. ∎

The [upper bound by double strikes](#THIN.THM001) now has a precise interpretation. It is asymptotic to four times the labelled distance while the signed variance error is smaller by a vanishing factor. A single variance is a conserved sum across relabellings. It cannot say which pairs carry the difference.

## Discrepancy blowout chart for the labelled law

| Problem | Volume | Reference | Log term | Required input | Loss or comparison |
|---|---|---|---|---|---|
| [At five](#chart-label-five) | Four labels | Uniform even shift | None | Move one or both ends | Same pair change, different full defect |
| [One clock](#chart-label-third) | Arbitrary sites | Equal one-site strikes | None | Signed double strikes | Absolute remainder at most $4/3$ times both third factorial moments added |
| [A named site](#chart-label-degree) | $y<q\le y\log y$ | Active prefix | $\delta=\log\log y/\log y$ | Count occupied cells | $O(N\delta)$ neighbours |
| [Any subset](#chart-label-gram) | $T$ in the prefix | Pair weight $W$ | $H=\log z$ | Complete periods | Error $O(\#T(H/y^2+\delta))$ |
| [An event](#chart-label-event) | Whole surviving subset | Independent retention $Q$ | $W\sim1/(y\log y)$ | Joint two-site errors | Predict the change to $O(W\delta)$ |
| [Fixed name](#chart-label-local) | Sets containing $i$ | Centred pair expansion | $\log y$ | Extra named retention | $O(dW\delta)$ absolute error |
| [Variance](#chart-label-variance) | Final count $K$ | Binomial variance | $\log y$ | Signed pair differences | $O(W\delta)$ |
| [Unsigned charge](#chart-label-absolute) | Ordered pairs | Equal marginals | $\log y$ | Keep absolute changes | $\sim 2\mu^2 W$ |
| [Row counts](#chart-label-poisson) | All active offsets | Means $N_jd$ | $\log y$ | Given the row counts | Joint Poisson error $O(W\delta)$ |
| [Shared void](#chart-label-void) | All active rows | One additive shift | Bits | Actual prefix means | Price $\mu/\log 2+O(W\delta)$ |
| [Any permutation](#chart-label-table) | $k$ moved sites | Joint pass table | $\log y$ | Include changes in row sums | $O(kdW\delta)$ additive error |
| [One swap](#chart-label-swap) | Two moved names | Weighted degree $H_i$ | $\log y$ | Select one partner | Greatest defect $\sim 2d^2\max_i H_i$ |
| [Full group](#chart-label-full) | Every permutation | Nearest exchangeable law | $\log y$ | $y\le H^{1/80}$ | $\sim\mu^2/(2y\log y)$ |
| [Part of the group](#chart-label-share) | Move at most $\rho N$ names | Full defect | None | Fixed $0<\rho\le1$ | Share $2\rho-\rho^2$ in the limit |
| [Every support size](#chart-label-cycle) | $2\le k\le N$ | Uniform $k$-cycle | $\log y=o(\log H)$ | Incident pairs $A_k$ | Maximum $\sim d^2A_kW$ |
| [Physical transfer](#chart-label-origin) | Shift zero | Full prime prescription | $\log z$ | No unseen phases | Physical questions remain open |
