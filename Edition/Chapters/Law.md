# When every smaller reading agrees

Choose a column uniformly on a complete squarefree wheel. By [the CRT address map](#CH01.LEM001) its prime digits have the uniform product law. A change of sampling weights can preserve every separate digit count and still make certain combinations impossible. Even requiring the right counts at **every proper divisor** leaves room for dependence. How much can the full distribution change?

Here $U$ is the uniform law on the declared finite set, $P$ is the sampled law and $f=P/U$ is its density. Use
$$
 \operatorname{TV}(P,U)=\tfrac12\mathbb E_U|f-1|,\qquad
 \Xi(P)=\mathbb E_U f\log f,\qquad
 \mathcal E(P)=\mathbb E_U(f-1)^2 .
$$
More generally $\operatorname{TV}(P,Q)=\tfrac12\sum_x|P(x)-Q(x)|$ and $D(P\Vert Q)=\sum_{x:P(x)>0}P(x)\log(P(x)/Q(x))$ when $Q$ covers the support of $P$. Thus $\Xi(P)=D(P\Vert U)$. Information is in nats, with $0\log0=0$. Write $H_{\mathrm{bin}}(u)=-u\log u-(1-u)\log(1-u)$ for binary entropy.

### LAW.PROP001 · Which selections preserve independence? {#LAW.PROP001}

Let $A,B$ be the labels on two disjoint groups of prime axes and $C$ the remaining labels. Sample with nonnegative weight $w(a,b,c)$ of positive mean on the full product. This includes conditioning on a nonempty event by taking its indicator. Set
$$
 m(a,b)=\mathbb E_{U_C}w(a,b,C),\qquad \bar m=\mathbb E_{U_AU_B}m.
$$
Write $m_A(a)$ and $m_B(b)$ for the averages over the other visible coordinate. Then
$$
 \boxed{A,B\text{ independent}\quad\Longleftrightarrow\quad
 \bar m\,m(a,b)=m_A(a)m_B(b)\ \text{for every }a,b.}
$$
In particular the two marginal laws remain Haar when all row and column averages equal $\bar m$. In that case independence requires the stronger equality $m(a,b)=\bar m$ everywhere.

**Proof.** The joint density relative to uniform counting is $m/\bar m$, and its marginals have densities $m_A/\bar m$ and $m_B/\bar m$. This proves the equivalence even with empty rows or columns. By [the entropy decomposition](#CH10.PROP001) the information missed by adding the two marginal defects is precisely the divergence from the product of those marginals. It vanishes under the same test. $\square$

Conditioning on a nonempty event determined by the two visible labels preserves their independence exactly when the accepted pairs form a Cartesian product. This follows by taking the support in the factorization above, and conversely by counting. If it only uses $A$, then $B$ stays Haar even if $A$ becomes deterministic. When the two labels have coprime cardinalities $m,n$, a nonempty subset of their product with both projections uniform must be the whole product. Its cardinality is divisible by both $m$ and $n$. An additional hidden label changes this restriction.

These assertions concern disjoint axes. Moduli $D$ and $N/D$ need not give disjoint digits on a general wheel, as [the divisor lattice](#CH02.LEM001) shows. Under Haar the residues agree on the common divisor. Under any law, independence of these two residues would force the common digit to be constant, since an event measurable from both independent readings has probability equal to its square.

### LAW.PROP002 · Many nearly complete sides {#LAW.PROP002}

Let $P$ be uniform on a product of nonempty subsets occupying fractions $1-\epsilon_i$ of their respective axes. Then
$$
 \operatorname{TV}(P,U)=1-\prod_i(1-\epsilon_i)=1-e^{-\Xi(P)}.
$$
Along a sequence of such boxes, allowing the dimension to grow, either defect tends to zero exactly when $\sum_i\epsilon_i\to0$.

**Proof.** On the product the density is the reciprocal of the occupied fraction, and outside it is zero. This gives both equalities. The missing mass is at most $\sum_i\epsilon_i$ and at least $1-\exp(-\sum_i\epsilon_i)$ by the union bound and $1-u\le e^{-u}$. $\square$

For example take the wheel of primes $y<p\le y^2$ and the contiguous sides $1,\ldots,p-1$. Every side misses at most $1/y$ of its circle. Nonetheless Mertens' product gives
$$
 \prod_{y<p\le y^2}(1-1/p)\longrightarrow\tfrac12,
 \qquad \operatorname{TV}\longrightarrow\tfrac12,\qquad
 \Xi\longrightarrow\log2 .
$$
All the selected coordinates are independent. In this example the accumulating marginal errors account for the entire discrepancy.

### LAW.COR002 · Long sides with repeated turns {#LAW.COR002}

On axis $i$ sample $L_i>0$ consecutive visits around a circle of size $D_i$. Keep multiplicities, and sample the indices independently across axes. Let $s_i=[L_i]_{D_i}$, $e_i=s_i(D_i-s_i)/L_i^2$ and $E=\sum_i e_i$. For these product experiments, allowing all sizes and the number of axes to vary,
$$
 \boxed{\quad \operatorname{TV}(P,U)\to0
     \quad\Longleftrightarrow\quad \Xi(P)\to0
     \quad\Longleftrightarrow\quad E\to0 .\quad}
$$
In particular one may take arbitrarily many complete turns on **each** axis and still see a fixed joint discrepancy if small final arcs accumulate.

**Proof.** Write $f_i$ for the density on one axis. By [the last arc count](#TENSOR.THM003), $\mathbb E_U(f_i-1)^2=e_i$. Independence gives
$$
 1+\mathcal E(P)=\prod_i(1+e_i),\qquad
 \Xi(P)\le\sum_i\log(1+e_i)\le E.
$$
Thus $E\to0$ implies vanishing divergence and variation, the latter by $2\operatorname{TV}\le\sqrt{\mathcal E}$. For the reverse implications let $\rho_i=\mathbb E_U\sqrt{f_i}$ and $\rho=\prod_i\rho_i$. Since $\min(1,f)\le\sqrt f$, and by Jensen for the logarithm under $P$ on its support,
$$
 \operatorname{TV}(P,U)\ge1-\rho,\qquad
 \Xi(P)\ge-2\log\rho\ge2\sum_i(1-\rho_i).
$$
In either case of vanishing defect we have $\rho\to1$ and $\sum_i(1-\rho_i)\to0$.

If $L_i\ge D_i$, then $f_i\le2$. Thus
$$
 e_i=\mathbb E_U(\sqrt{f_i}-1)^2(\sqrt{f_i}+1)^2
 \le 2(1+\sqrt2)^2(1-\rho_i).
$$
If $L_i<D_i$, then $\rho_i=\sqrt{L_i/D_i}$ and $e_i=\rho_i^{-2}-1$. Once $\rho\ge1/2$, every $\rho_i\ge1/2$ and this last expression is at most $8(1-\rho_i)$. Summing proves the equivalences. ∎

For a sequence of positive integers $h\to\infty$ choose $4h^2$ distinct odd primes $p_i>h$. On each side take $D_i=p_i$ and $L_i=hp_i+(p_i-1)/2$. Each side makes $h$ full turns. Uniformly $e_i\sim 1/(4h^2)$ and $|f_i-1|\le1/h$. Hence $E\to1$. Taylor expansion about one gives $\Xi_i=e_i/2+O(e_i/h)$ and $1-\rho_i=e_i/8+O(e_i/h)$ by the uniform third derivative bounds near one. Summing and using $\sum_i e_i^2\to0$ gives
$$
 \Xi(P)\longrightarrow\tfrac12,\qquad
 \rho\longrightarrow e^{-1/8},\qquad
 \liminf\operatorname{TV}(P,U)\ge1-e^{-1/8}.
$$
Every word occurs. The defect measures unequal multiplicity alone.

### LAW.THM001 · The largest variation with two uniform readings {#LAW.THM001}

On a product of $m$ rows and $n$ columns, $m,n\ge2$, require both marginals of $P$ to be uniform. For $g=\gcd(m,n)$,
$$
 \boxed{\quad \max_P\operatorname{TV}(P,U)=1-\frac{m+n-g}{mn}.\quad}
$$
The minimum possible number of occupied cells is $m+n-g$. These are results on a product of alphabets, which can be read directly on a two-factor CRT wheel when the factors are coprime.

**Proof.** Scale the table by $mn$. Its row sums are $n$ and its column sums are $m$. Join a row to a column for every positive entry. A connected component with $a$ rows and $b$ columns satisfies $an=bm$, so it has at least $m/g$ rows. There are at most $g$ components and therefore at least $m+n-g$ edges.

For real weights this support bound alone would not control variation. If the graph contains a cycle, add and subtract a common amount alternately around it. Move in each of the two directions until a positive entry vanishes. The original table is a convex combination of the two endpoint tables. By convexity of variation at least one endpoint has at least the original variation. Continue until the graph is a forest. All entries there are integers. At a leaf the sole positive entry is the prescribed remaining sum, and removing it leaves integral sums for the next step.

For an integral table every occupied cell contributes exactly $1/(mn)$ to $\sum\min(P,U)=1-\operatorname{TV}(P,U)$. The edge bound now proves the upper estimate. To attain it, partition $[0,mn)$ into $m$ consecutive intervals of length $n$ and separately into $n$ intervals of length $m$. Take their intersection lengths as the entries. The partitions share $g-1$ internal endpoints, so exactly $m+n-g$ intersections have positive length. $\square$

**Adding further prime axes.** Suppose $m<n$ are the two smallest primes of a squarefree wheel and every proper projection is Haar. Conditional on the remaining digits, both the $m$ and the $n$ readings are uniform. Averaging the two-coordinate bound therefore gives the same upper bound for the full variation. This bound is attained whenever every other prime $r$ can be written $r=am+bn$ with nonnegative integers $a,b$. Indeed use the maximizing table above and let the $r$ values select $a$ complete lists of cyclic row shifts and $b$ complete lists of cyclic column shifts. Compose the shifts selected by all further digits. Each conditional table still has uniform margins. Averaging any one extra digit makes the table uniform, since either complete list does so. With the extra digits drawn uniformly and independently this checks every one-axis deletion, hence every proper projection. For $m=2$ the condition always holds since $r=n+2a$.

### LAW.THM002 · The exact information cost on an even squarefree wheel {#LAW.THM002}

Let $N$ be even and squarefree with at least two prime factors. Let $q$ be its smallest odd prime. Suppose $P$ is Haar modulo every proper divisor of $N$. Put $t=2\operatorname{TV}(P,U)$ and
$$
 \Phi(s)=\tfrac12\big((1+s)\log(1+s)+(1-s)\log(1-s)\big),\qquad
 0\le s\le1 .
$$
Then $0\le t\le(q-1)/q$. Define
$$
 F_q(t)=\frac{q-1}{2q}\Phi\left(\frac{qt}{q-1}\right)
        +\frac{q+1}{2q}\Phi\left(\frac{qt}{q+1}\right),
 \qquad B_q(t)=\frac{q^2}{q^2-1}t^2 .
$$
The two sharp lower bounds and a refinement relating their errors are
$$
 \boxed{\begin{aligned}
 B_q(t)&\le\mathcal E(P)\le t,\\
 F_q(t)+\tfrac12\big(\mathcal E(P)-B_q(t)\big)
      &\le\Xi(P)\le(\log2)\,\mathcal E(P).
 \end{aligned}}
$$
For each feasible $t$, one law attains **both minima** $B_q(t),F_q(t)$. Over all such laws the largest energy is $(q-1)/q$ and the largest information defect is $(1-1/q)\log2$. A single law attains both maxima and the largest variation. Even for a wheel with many prime axes, only $q$ enters these bounds.

**What the partial mirror sees.** Write $a$ for the parity digit and $y$ for all odd digits. Forgetting parity gives the uniform law on $y$, so
$$
 f(a,y)=1+(-1)^a h(y),\qquad |h|\le1 .
$$
Every line sum of $h$ in every odd coordinate is zero by forgetting that coordinate. Conversely these line sums guarantee all the required projections. Averages over $y$ below are uniform. Direct substitution gives
$$
 t=\mathbb E|h|,\qquad
 \Xi(P)=\mathbb E\Phi(|h|),\qquad
 \mathcal E(P)=\mathbb E h^2 .
$$
The partial mirror $a\mapsto1-a$ holding all odd digits fixed has defect $\operatorname{TV}(P,\rho_*P)=t$, by subtracting the two densities as in [CH02.LEM003](#CH02.LEM003). Forget any odd digit and the mirror defect vanishes. There is no assumption of simultaneous mirror symmetry.

The [conditional information of Chapter 1](#CH01.THM003) between **any** two prime digits given all the others is $\Xi(P)$. In the four-entropy identity, each term except the full entropy is the log of its alphabet size. If there are at least three axes, every two digits are nevertheless independent before the other readings are supplied. Likewise [the sector decomposition](#CH13.LEM002) places all the energy in the full interaction.

**The lower bounds.** Consider any $q$-line and put $s$ equal to its mean absolute value. The positive and negative sums have common magnitude $c=qs/2$. Each entry has magnitude at most one, so each sign needs at least $c$ positions and $c\le(q-1)/2$ since $q$ is odd. This also proves the asserted range of $t$.

For a convex function $\psi$ on $[0,1]$ set
$$
 B_\psi(s)=\frac{q-1}{2q}\psi\left(\frac{qs}{q-1}\right)
       +\frac{q+1}{2q}\psi\left(\frac{qs}{q+1}\right).
$$
The line average of $\psi(|h|)$ is at least $B_\psi(s)$. For $s=0$ this is equality. Otherwise distribute any zeros between the two signs to give groups of sizes $j,q-j$. Jensen's inequality gives a sum at least
$$
 j\psi(c/j)+(q-j)\psi(c/(q-j)).
$$
The function $v\mapsto v\psi(c/v)$ is convex for $v\ge c$, by applying convexity with weights proportional to the two values of $v$ in a mixture. The sum is symmetric and convex in $j$, hence smallest at the nearest integers to $q/2$, both feasible. This proves the line bound. Since $B_\psi$ is convex, averaging all these lines gives the lower bound $B_\psi(t)$ for the whole array.

Take $\psi(u)=u^2$ for the energy. Next take $\psi(u)=\Phi(u)-u^2/2$, convex since its second derivative is $u^2/(1-u^2)$ in the interior, with continuous endpoint values. This proves the refined lower bound. On the other side $h^2\le |h|$, and
$$
 \Phi(u)=\sum_{j\ge1}\frac{u^{2j}}{2j(2j-1)}\le u^2\log2 .
$$
Integrate the series for $\Phi'$ on $[0,1)$ and take the increasing limit at one. Both upper inequalities are equalities when all magnitudes are zero or one.

**Sharpness on the entire wheel.** Begin with a zero-sum vector $v$ of length $q$. For the two minima take $(q-1)/2$ entries $qt/(q-1)$ and $(q+1)/2$ entries $-qt/(q+1)$. For the simultaneous maxima take equally many $+1$ and $-1$ and a single zero.

For every further prime $r$ use its $r$ digits to index the $q$ cyclic shifts of a vector and $(r-q)/2$ pairs of the identity and its negative. Each choice is an operator on vectors. Their sum sends every zero-sum vector to zero. At each tuple of further digits apply the selected operators to $v$ and use the resulting vector as the $q$-line of $h$. Each output is a signed shift, and averaging over any one further digit gives zero even with all the others fixed. Thus every line sum vanishes. The magnitudes on each $q$-line are exactly the original ones up to order. This realizes the asserted bounds. $\square$

**Example on 30.** At the maximum $t=2/3$, take either $v=(1,-1/2,-1/2)$ or $v=(1,0,-1)$ on the axis 3. Use the three shifts followed by $v,-v$ along the axis 5. Both laws agree with Haar on every proper divisor and have variation $1/3$. The first has energy $1/2$ and information defect $\Phi(1)/3+2\Phi(1/2)/3$. The second has energy $2/3$ and information defect $2\log2/3$. It has ten cells each of density zero, one and two, so a list of 30 equally weighted observations with repetitions realizes it. The [three-division cycle](#DIGIT.THM005) realizes the same extremal histogram by sampling distinct integers and allowing their output words to repeat. Sampling the thirty distinct CRT addresses themselves gives Haar. In fact the whole energy interval is realized at that variation. Use
$$
 v=\left(1,-\frac{1-u}{2},-\frac{1+u}{2}\right),\qquad 0\le u\le1.
$$
The mean absolute value stays $2/3$, and the energy is $1/2+u^2/6$. The information cost varies continuously between the two displayed sharp endpoints.

### LAW.COR001 · Selection through a hidden digit {#LAW.COR001}

Keep the even squarefree wheel $N$ and the prime $q$ of [LAW.THM002](#LAW.THM002). Draw one visible address and one of $b$ additional labels uniformly and independently. For instance the labels can be the residues of a new prime. Condition on a nonempty subset of these $Nb$ pairs. Require the visible law $P$ after selection to be Haar on every proper divisor of $N$.

The accepted set must have size $Nk$ for an integer $1\le k\le b$. Define
$$
 \lambda=\min\{1,(b-k)/k\},\qquad \tau=\frac{q-1}{2q}.
$$
At this acceptance rate the sharp joint bounds are
$$
 \boxed{\quad
 \operatorname{TV}(P,U)\le\tau\lambda,\qquad
 \mathcal E(P)\le2\tau\lambda^2,\qquad
 \Xi(P)\le2\tau\Phi(\lambda).
 \quad}
$$
One selection attains all three. For any target variation at least $\epsilon$ with $0\le\epsilon\le\tau$, the greatest possible acceptance probability is
$$
 \frac1b\left\lfloor\frac{b}{1+\epsilon/\tau}\right\rfloor ,
$$
where a zero numerator means that no nonempty selection works.

**Proof.** The number accepted is divisible by $N/2$ and $N/q$, since the counts at both resolutions are constant integers. Their least common multiple is $N$. Let $c_x$ count the accepted hidden labels over visible address $x$. The density is $f(x)=c_x/k$. On a parity pair the two counts add to $2k$ and neither exceeds $b$. Thus the function $h$ in the preceding proof satisfies $|h|\le\lambda$.

When $\lambda=0$ the law is uniform. Otherwise apply the mean absolute value bound to $h/\lambda$. Since $h^2\le\lambda|h|$ and $\Phi(|h|)\le |h|\Phi(\lambda)/\lambda$ by convexity, all three upper bounds follow. For equality multiply the maximizing array of [LAW.THM002](#LAW.THM002) by $\lambda$. Its visible counts belong to $\{k-k\lambda,k,k+k\lambda\}$, integers in $[0,b]$. Accept precisely this many labels over each address. Solving $\epsilon\le\tau\lambda$ for the largest integer $k$ proves the inverse statement. $\square$

The whole selection costs $\log(b/k)$ nats. The exact amount hidden on forgetting the extra label is
$$
 \log(b/k)-\Xi(P)=\sum_{x:c_x>0} P(x)\log(b/c_x).
$$
Indeed $P(x)=c_x/(Nk)$. Substituting it on the right gives the identity, also the conditional entropy calculation of [CH10.THM002](#CH10.THM002) when the additional label is a fresh prime.

On $N=30$ use seven hidden labels and ask for visible variation at least $2/15$. At most five sevenths can be accepted. In the second array of the example above, assign $3,5,7$ accepted labels to the cells of densities $0,1,2$ respectively. This selects exactly 150 columns from the complete wheel of 210. The law modulo 30 after selection has the required variation, energy $8/75$ and information defect $2\Phi(2/5)/3$. Every proper divisor of **30** still sees Haar. With only one hidden label the same visible constraints force the entire wheel to be accepted.

### LAW.THM003 · Two imperfect projections {#LAW.THM003}

Write $N=2qC$ as above. For an arbitrary law $P$ let $\epsilon_2,\epsilon_q$ denote the variations from Haar after forgetting respectively the parity digit and the digit modulo $q$. Put $\sigma=\epsilon_2+\epsilon_q$ and $\tau=(q-1)/(2q)$. Then
$$
 \boxed{\quad\operatorname{TV}(P,U)\le\tau+\sigma.\quad}
$$
This is attained for **every** nonnegative pair of errors with $\sigma\le 1/(2q)$. There are no assumptions on other projections.

**Proof.** From each fibre of the first projection remove any excess mass over its Haar target. From the remaining measure do the same for the second projection. The first step costs $\epsilon_2$, the second at most $\epsilon_q$ since mass has only decreased. Both projected measures are now dominated by their targets.

Fix the residue modulo $C$. The deficits in the two row sums and the $q$ column sums at this residue have a common total $d$, since both targets give mass $1/C$ there. For $d>0$ add to each cell the product of its row and column deficits divided by $d$. For $d=0$ add nothing. The repaired probability $P'$ has both projections Haar, and $\operatorname{TV}(P,P')\le\sigma$ since at most this much mass moved. Given any residue modulo $C$, the repaired table has uniform row and column sums. By [LAW.THM001](#LAW.THM001) each conditional variation is at most $\tau$. The residue itself is uniform for $P'$, so averaging and the triangle inequality give the bound.

For equality take uniform residues modulo $C$ and the same conditional table everywhere. In units of $1/(2q)$ use $(q-1)/2$ columns each of types $(2,0)$ and $(0,2)$, and one column $(1,1)$. Move conditional probability $\epsilon_2$ from the top of the last column to the top of a column of type $(2,0)$. Move another $\epsilon_q$ from the same source to the bottom of its own column. These moves are feasible in the stated range. Only the first changes the column sums and only the second changes the row sums. Each adds its entire mass to variation from the uniform table. $\square$

**Which entropy is controlled?** Write $P_Y$ for the odd projection. The [conditional divergence formula](#CH10.THM002) gives
$$
 0\le \Xi(P)-\Xi(P_Y)
  =\mathbb E_{P_Y}\Phi\big(|P(0\mid Y)-P(1\mid Y)|\big)
  \le(\log2)\min\{1,2\tau+2\sigma\}.
$$
Indeed $\Phi(u)\le u\log2$ by convexity. The mean absolute conditional difference equals the variation between $P$ and its parity flip, bounded by both one and twice the variation from Haar.

The **full** entropy defect can diverge even if every proper variation tends to zero. Take $P=(1-\eta)U+\eta\delta_0$ with $\eta=1/\sqrt{\log N}$ on growing wheels. Every projected variation is at most $\eta$. Revealing the binary mixture choice increases entropy by a nonnegative amount and gives joint entropy $H_{\mathrm{bin}}(\eta)+(1-\eta)\log N$. Hence $\Xi(P)\ge\eta\log N-H_{\mathrm{bin}}(\eta)\to\infty$.

### LAW.THM004 · The extra cost of changing weights inside a selection {#LAW.THM004}

Let $Q$ have positive mass at each point of a finite set and let $A$ be nonempty, of mass $\alpha=Q(A)$. Write $Q_A=Q(\cdot\mid A)$. Among all laws $P$ supported in $A$, both variation from $Q$ and divergence from $Q$ have sharp lower bounds. In fact
$$
 \operatorname{TV}(P,Q)=1-\alpha+\sum_{x\in A}(Q(x)-P(x))_+,\qquad
 D(P\Vert Q)=-\log\alpha+D(P\Vert Q_A).
$$
The first formula sums the positive parts of $Q-P$, and the second splits the likelihood ratio. Thus $Q_A$ minimizes both, and is the unique divergence minimizer.

For a prescribed variation $\delta>1-\alpha$, the minimum possible divergence is
$$
 \boxed{\quad\min_{\beta}
  \left[
   (\beta+\delta)\log\frac{\beta+\delta}{\beta}
  +(1-\beta-\delta)\log\frac{1-\beta-\delta}{\alpha-\beta}
  \right].\quad}
$$
Use only **attainable** masses $\beta=Q(S)$ for subsets $S\subset A$ with $0<\beta\le1-\delta$. An empty list means the variation is impossible. For Haar on $M$ cells this list is just $j/M$ for $1\le j\le\lfloor M(1-\delta)\rfloor$.

**Proof.** Take $S=\{x:P(x)>Q(x)\}$. Its mass under $P$ is $\beta+\delta$, and $\beta\le1-\delta<\alpha$. Pooling $S$ and $A\setminus S$ separately gives the displayed expression as a lower bound. Indeed on a group of reference mass $b$ with sampled mass $p>0$, the divergence contribution is $p\log(p/b)$ plus $p$ times the conditional divergence. Convexity makes that conditional divergence nonnegative. A group with $p=0$ contributes zero. Conversely for each eligible $S$ assign these two totals proportionally to $Q$ within each group. The first likelihood ratio exceeds one and the second is below one, so the resulting variation is exactly $\delta$ and the pooled bound is exact. $\square$

A nonuniform reference also changes the meaning of the cost. Let $Q=(7/8,1/16,1/16)$ and select the last two cells. The divergence of the conditioned law from $Q$ is $\log8$ while its Shannon entropy **increases** from $H_{\mathrm{bin}}(1/8)+(\log2)/8$ to $\log2$. If the variation must reach $29/32$ exactly, the sole eligible mass is $1/16$ and the two selected weights become $31/32$ and $1/32$, up to exchange. This further change has strictly positive conditional divergence.

## Discrepancy blowout charts for the sampling law

| Problem | Window | Reference | Log term | Budget | Required change |
|---|---|---|---|---|---|
| [Independence after selection](#chart-law-selector) | Disjoint CRT groups | Positive mean weight | Mutual information | Zero dependence | $\bar m m=m_A m_B$ everywhere |
| [Common residue under independence](#chart-law-shared) | Two overlapping moduli | Any law | Common entropy | Independence | Shared residue deterministic |
| [Uniformly sampled box](#chart-law-box) | Variable dimension | Side fractions $1-\epsilon_i$ | $\sum_i-\log(1-\epsilon_i)$ | Vanishing variation | $\sum_i\epsilon_i\to0$ |
| [Near-complete sides suffice?](#chart-law-unit-band) | Primes $y<p\le y^2$ | Omit zero on each side | $\Xi\to\log2$ | Largest side loss $<1/y$ | Variation tends to $1/2$ |
| [Repeated turns](#chart-law-edge-box) | $L_i$ visits each | Independent indices | $\sum_i\log(1+e_i)$ | Partial arcs | Both defects vanish exactly for $E\to0$ |
| [Many long sides](#chart-law-turn-band) | $4h^2$ primes | Haar | Nats | $h$ turns plus half an arc | $\Xi\to1/2$ despite full support |
| [Largest dependence in variation](#chart-law-two) | $m$ by $n$ | Uniform margins | Counting only | $g=\gcd(m,n)$ | Maximum $1-(m+n-g)/(mn)$ |
| [Extending the two-axis maximum](#chart-law-proper) | Squarefree wheel | All proper projections Haar | Counting only | Two least primes $m,n$ | Same maximum if each extra prime is $am+bn$ |
| [Lost parity symmetry](#chart-law-parity) | Even squarefree $N$ | Every proper projection Haar | Conditional information $\Xi$ | Parity flip variation $t$ | Full variation $t/2$ |
| [Least cost of a joint discrepancy](#chart-law-minimum) | Same wheel | Least odd prime $q$ | Nats | Twice variation $t$ | Minimum $\Xi=F_q(t)$ and $\mathcal E=B_q(t)$ |
| [Most information hidden](#chart-law-maxima) | Even squarefree $N$ | All proper projections Haar | Natural logs | $\tau=(q-1)/(2q)$ | $\mathrm{TV}\le\tau$ and $\Xi\le2\tau\log2$ |
| [Unique cost at maximal variation?](#chart-law-thirty) | Modulo 30 | All proper projections Haar | Nats | Variation $1/3$ | Energies $1/2$ and $2/3$ |
| [Subset selected using $b$ labels](#chart-law-select) | $Nb$ pairs | Proper visible projections Haar | Full cost $\log(b/k)$ | Accept $Nk$ pairs | Visible variation at most $\tau\min(1,b/k-1)$ |
| [Largest accepted fraction](#chart-law-invert) | Modulo 210 seen on 30 | Proper divisors of 30 Haar | Cost at least $\log(7/5)$ | Visible variation at least $2/15$ | Accept at most $150/210$ |
| [Two imperfect projections](#chart-law-stability) | $N=2qC$ | Haar targets | Mass only | Sum of variations $\sigma$ | Full variation at most $\tau+\sigma$ |
| [Small marginal errors force small entropy defect?](#chart-law-sparse) | Growing wheels | All projections near Haar | $\eta=1/\sqrt{\log N}$ | All variations at most $\eta$ | $\Xi\ge\sqrt{\log N}-\log 2$ is possible |
| [Least cost within a selection](#chart-law-inside) | Arbitrary positive law $Q$ | Allowed mass $\alpha$ | Divergence from $Q$ | Variation $\delta>1-\alpha$ | Minimize over attainable subset masses $\beta\le1-\delta$ with $\beta>0$ |
| [Does selection always decrease entropy?](#chart-law-nonuniform) | Three cells | $Q=(7/8,1/16,1/16)$ | Selection cost $\log8$ | Accept last two cells | Shannon entropy rises to $\log2$ |
