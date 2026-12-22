# The group of the twin wheel

**Which exchanges can the demon make without changing a single probability?** On the twin wheel this question has a finite answer. Better still, we can recover the entire group by asking about just two sites at a time.

We shall put three things on the table. First comes a group acting on sites. Then we give it a window and a marked origin. Finally we count the loss as each prime is disclosed. The group turns out to be large, the freedom on the physical window disappears, and the losses that could empty that window must obey a simultaneous constraint.

## From trials to sites {#site-law}

In [de Finetti’s experiment](#giant-readings), exchanging the **draws** from one hidden volume leaves the answer law unchanged. That symmetry is always the full symmetric group on any finite list of draws. To learn something particular to arithmetic we must also ask which **sites** we can exchange.

For a finite set of sites $G$ and a random subset $B$, define

$$
 \Gamma(B)=\{\sigma\in\operatorname{Sym}(G):\sigma B\text{ has the same law as }B\}.
$$

Here is a test of exactly what the group remembers. For every set $F$ of sites let $m(F)=\Pr(F\subseteq B)$. Then $\sigma$ belongs to the group exactly when $m(\sigma F)=m(F)$ for all $F$. Indeed the probability that $B$ equals $F$ is the alternating sum of $m(F\cup T)$ over $T\subseteq G\setminus F$, with sign $(-1)^{|T|}$. In general there can be many such tests. A group alone cannot even distinguish two independent bit laws of different constant biases. We keep the probabilities and the action together.

## EXCH.THM001 · Two-site probabilities recover the entire group

Fix a prime $p\ge5$, write $M=p\#$ for the product of primes through $p$ and take $G=\mathbb Z/M\mathbb Z$. Use centres $x$, so that $x-1,x+1$ must both survive. Set

$$
 E=\{x:\gcd((x-1)(x+1),M)=1\},\qquad B=t+E
$$

for a single uniform $t$ in $G$. Let $D_q$ denote the dihedral group of order $2q$, acting by $x_q\mapsto\pm x_q+b_q$ modulo $q$. The group of site exchanges is

$$
 \boxed{\displaystyle \Gamma(B)=
  \left(\prod_{\substack{5\le q\le p\\q\ \mathrm{prime}}}D_q\right)^6
  \rtimes S_6.}
$$

Every permutation preserving the two-site probabilities belongs to this group. In particular those probabilities suffice to test preservation of the entire joint law on this wheel.

**Proof.** Two and three force $x=t\bmod6$. The six possible classes form six copies of the product of the remaining clocks. A translated mask lives in one copy. All translations give distinct masks since each local forbidden pair has a unique midpoint on its odd clock.

For two sites $x,y$ count the translations containing both. The count is zero between different copies. Within a copy the [joint CRT count](#CH27.THM003) gives the product over $q\ge5$ of

$$
 c_q(x_q-y_q)=
 \begin{cases}
 q-2&x_q=y_q,\\
 q-3&x_q-y_q=\pm2,\\
 q-4&\text{otherwise}.
 \end{cases}
$$

These numbers count the allowed midpoints after excluding the union of two pairs. All factors are positive, so pair probabilities recover the six copies. Permute the copies freely. Within each, independent translations and reflections on the prime clocks carry every mask to another mask and hence preserve the uniform law.

To prove there are no other exchanges, divide the count by its diagonal value. A changed coordinate contributes at most $(q-3)/(q-2)$, strictly increasing with $q$ and below one. Thus the **largest off-diagonal entry** occurs precisely when only the largest clock changes, by $\pm2$. These edges form disjoint $p$-cycles. Every symmetry permutes those cycles and acts dihedrally on each.

For two different cycles the contribution of the smaller clocks is constant and positive. The largest entries between them match exactly the equal $p$-coordinates. So the dihedral maps must agree across all cycles of that copy. The maxima of the original counts between cycles, divided by $p-2$, give the pair counts for the smaller product. Descend one prime at a time. The last clock is a single cycle and has just its dihedral symmetries. This proves the formula.

At $p=7$ the wheel has six copies of a five by seven array. The strongest links move by two on the seven-clock. The next comparison aligns all five of those cycles. This is the [finite group](#chart-wheel-group) behind the broken exchange in *The Giants*.

**Disclose some clocks.** Suppose $t$ is known modulo six and on a set $F$ of primes at least five. On the full wheel, sites failing a disclosed test are identically zero. Among the rest, sites with the same unread coordinates have identical future bits. Conversely different unread coordinates can be distinguished by a choice of midpoint, since two different sites on one odd clock have different forbidden midpoint pairs. Set the other clocks to let the first site pass. Each class of identical live bits has $\prod_{q\in F}(q-2)$ copies. The quotient carries exactly the product of dihedral groups on the unread clocks by the same pair proof. One can permute identical copies freely, and all identically zero sites among themselves. If every clock is read, the live quotient is a singleton. This describes the conditional law on the whole wheel. Restricting to an interval changes the multiplicities.

## EXCH.PROP001 · What the physical marks leave fixed

Fix the physical mask $E$ and the [Legendre window](#CH25.PROP002)

$$
 W=\{p+2,\ldots,p^2-1\},\qquad H=|W|=p^2-p-2.
$$

These are the centres corresponding to starts $p<n\le p^2-2$. Passing the complete mask here is equivalent to having two prime endpoints. For $p\ge7$, every element of $\Gamma(B)$ preserving both $E$ and $W$ fixes **every site in the active copy** $x\equiv0\bmod6$.

**Proof.** Fixing $E$ fixes its copy. Write $x=6j$ there, with $j$ taken modulo $P=M/6$. By the group formula and CRT an exchange acts on this copy as $j\mapsto aj+b$, with $a\equiv\pm1$ on every remaining clock. Fixing the forbidden pair on each clock gives $b=0$, since its midpoint in these coordinates is zero.

The window cuts out the integer interval

$$
 J=[l,r],\qquad l=\lfloor(p+1)/6\rfloor+1,\qquad r=\lfloor(p^2-1)/6\rfloor .
$$

It has length $L\ge2$ and lies strictly between zero and $P/2$. Indeed $Q=M/p$ has $Q/2$ odd, and $Q/2-2>1$ is coprime to $Q$. Its prime divisors are at least $p$, so $M>2p^2$. Now $|J\cap(J+1)|=L-1$. Any affine permutation preserving $J$ therefore gives $|J\cap(J+a)|=L-1$. For an interval shorter than half the period the only such shifts are $\pm1$, by counting the common sites. With zero translation the negative sign sends $J$ into the other half. Only the identity remains.

For $p=7$ this reads $J=[2,8]$ modulo 35. Reversal of the interval sends $j$ to $10-j$ and moves the marked origin. Other copies may still have symmetries. [Rigidity on the active copy](#chart-wheel-root) by itself gives no positive count.

## EXCH.LEM001 · Read the loss on a single prime cycle

Freeze two and three and any additional prime phases. Let $S$ be the remaining centres in $W$, with $N=|S|>0$. At an unread prime $q$ put

$$
 h_q(r)=\#\{x\in S:x\equiv r\bmod q\},\qquad
 b_q(t)=h_q(t-1)+h_q(t+1).
$$

The forbidden pair is an edge of the very cycle recovered above. The number of sites lost on moving its midpoint to $t$ is $b_q(t)$. The mean over the cycle is $2N/q$ because each site belongs to two edges. **The physical loss is $b_q(0)$.**

In fact the edge counts recover the entire histogram,

$$
 2h_q(r)=\sum_{j=0}^{q-1}(-1)^j b_q(r+1+2j).
$$

Expand the sum. All intermediate terms cancel and both end terms are $h_q(r)$ since $q$ is odd. This shuttle goes both ways. A constant loss on the cycle is equivalent to uniform residue counts.

There is also a signed boundary test. Put $\Delta_q(t)=b_q(t+2)-b_q(t)=h_q(t+3)-h_q(t-1)$. The two paths on the cycle from a minimum to a maximum each cost at least the range in absolute variation. Consequently

$$
 \left|b_q(0)-\frac{2N}{q}\right|
 \le \frac{q-1}{2q}\sum_{t\bmod q}|\Delta_q(t)|.
$$

Indeed the distance of one entry from the mean is at most $(q-1)/q$ of the range. This is the [boundary calculation](#chart-edge-recovery) for the observation the demon needs to change.

For a set $R$ of unread primes, **each** completion leaves at least $N-\sum_{q\in R}\max_t b_q(t)$ sites. The survivors may differ from one completion to another. For the physical completion replace the maxima by $b_q(0)$. This counts a union by the sum of its sizes. We can strengthen either bound by applying one prime, retaining the actual survivors and recomputing the rest on that smaller population.

## EXCH.EX001 · A certificate in the window at seventeen

Take $p=17$. The 270 possible centres are $19$ through $288$. After two and three they are $6j$ with $4\le j\le48$. Five leaves $j\bmod5$ in $\{0,2,3\}$, hence 27 centres.

| Prime | Two largest distinct residue bins | Largest legal pair | Physical pair |
|---|---:|---:|---:|
| 7 | 9 | 9 | 8 |
| 11 | 6 | 6 | 4 |
| 13 | 6 | 5 | 3 |
| 17 | 6 | 4 | 3 |
| **Sum** | **27** | **24** | **18** |

Here is a short way to reproduce the table. List the residues of $6j$ for the three allowed classes of $j$ just given. For each column take respectively the largest sum on distinct bins, the largest sum on bins two apart, and the sum on $-1,1$. For instance the losses on the seven-clock, starting at midpoint zero, are $8,9,7,9,6,8,7$.

The unrestricted bin sum still permits zero. Preserving the cycle leaves **at least three** passing centres at every completion. Fixing the actual midpoints gives **at least nine** by the same calculation. Apply seven first and repeat the three remaining maxima separately at its seven phases. In order from zero the lower bounds are $7,6,6,5,8,6,7$, raising the guarantee for every completion to **five**. At the physical phase of seven there are 19 centres. The physical strikes of the last three clocks on this set total five, so at least **fourteen** remain. These bounds replace one another.

![One Legendre window at seventeen. Preserving the separation of the two forbidden residues and disclosing the phase at seven give successively stronger guarantees.](../Figures/exchange.svg)

<!-- exchange-lab -->

For a direct [check at the physical origin](#chart-wheel-seventeen), the final centres are

$$
 30,42,60,72,102,108,138,150,180,192,198,228,240,270,282.
$$

Subtracting and adding one gives **fifteen twin pairs**. The all-phase lower bounds concern shifted masks. Only the physical test certifies these primes.

## EXCH.THM002 · One population on which every remaining test is biased

Return to an arbitrary window. Freeze an initial set of tests at the physical origin and call the surviving population $S_0$, assumed nonempty. Let $Q$ be the remaining primes, all at least five. For $R\subseteq Q$ let $S_R$ contain those members of $S_0$ passing the physical tests in $Q\setminus R$. Thus $R$ lists the **unread** primes. Put

$$
 N_R=|S_R|,\qquad v_q=1-2/q,\qquad V_R=\prod_{q\in R}v_q .
$$

In this notation $N_Q=|S_0|$ and $N_\varnothing$ is the final count. With the unread phases independent uniform, the conditional mean of the final count is $N_R V_R$. Indeed, at each surviving centre the unread phases give independent passes with probabilities $v_q$. This is the [conditional Haar prediction](#PRICE.LEM001). To test a larger loss, choose a real $a>1$ and maximize

$$
 F_a(R)=N_R V_R^a
$$

over the finite lattice of unread sets. This comparison uses the physical values on every disclosed clock. It does not choose their phases.

**Suppose the demon succeeds**, so $N_\varnothing=0$. Every maximizing $R$ is nonempty. On the **one** population $S_R$, with $N=N_R$, we then have

$$
 \boxed{\quad N\ge |S_0|(V_Q/V_R)^a,\qquad
 \frac{N_{R\setminus T}}{N}\le V_T^a
 \quad\text{for every }T\subseteq R.\quad}
$$

**Proof.** Compare $F_a(R)$ first with $F_a(Q)>0$, then with $F_a(R\setminus T)$. Divide the latter inequality by $NV_R^a$ and use $V_R=V_{R\setminus T}V_T$. The empty set has score zero. This proves all assertions at once.

For a singleton this forces

$$
 \frac{b_q(0)}{N}\ge 1-(1-2/q)^a>2/q\qquad(q\in R).
$$

Thus every remaining prime must overstrike **the same survivors**. The two paths on its [prime cycle](#EXCH.LEM001) must together carry at least $2qN(v_q-v_q^a)/(q-1)$ of absolute variation. For a larger $T$ we get the sharper statement that the union of its strikes covers at least $N(1-V_T^a)$ sites, even after accounting for overlaps. This is the [simultaneous test](#chart-wheel-common).

**Back to de Finetti.** Hide a uniform site $X$ of this same $S_R$. Draw primes independently with replacement from $R$ with declared weights $\lambda_q$ summing to one. Ask each time whether $X$ passes that prime. The directing parameter of these exchangeable answers is

$$
 \Theta(X)=\sum_{q\in R}\lambda_q\mathbf1_{\{X\ne\pm1\bmod q\}} .
$$

For $k$ draws let $T_k$ be the set of distinct primes drawn. Conditioning first on the site and then, in a second calculation, on the prime list gives

$$
 \mathbb E[\Theta^k]=
 \mathbb E\!\left[\frac{N_{R\setminus T_k}}{N}\right]
 \le\mathbb E[V_{T_k}^{\,a}].
$$

This [moment bound](#chart-wheel-moments) holds for every $k$ and every choice of weights. A repeated prime asks the same question about $X$ and contributes only once on the right. With positive weights on all primes the atom at one is $N_\varnothing/N$, the fraction passing them all. The bit now records passage of a prime test. In [the earlier wheel experiment](#GIANT.PROP001) the bit recorded a mark drawn from a window, so the void appeared at the opposite end of the unit interval.

**How to use a local comparison.** Starting with $Q$, delete any unread $q$ with $b_q(0)/N_R\le1-v_q^a$. This cannot decrease $F_a$. Reaching the empty set proves $N_\varnothing\ge |S_0|V_Q^a>0$. Stopping early certifies all singleton inequalities on that population. The full family of subset inequalities above uses a global maximum. A local stopping point need not give it.

**A finite test of the comparison at seventeen.** For a nonempty unread set and a positive population, call $q b_q(0)/(2N_R)$ the strike ratio. Define

$$
 K(s)=\max_{\substack{\varnothing\ne R\subseteq Q\\ N_R\ge s}}
 \min_{q\in R}\frac{q b_q(0)}{2N_R},\qquad s\ge1,
$$

taking zero if there is no such $R$. Return to the 27 centres with four clocks unread. On this window $K(1)=3/4$. Here is a small census. For each size, take all unread sets in lexicographic order from $7,11,13,17$. To get each entry, discard the centres struck by the complement, then take the smallest strike ratio on the retained list.

| Unread clocks | Smallest ratios, one per set |
|---|---|
| One | $14/19,\ 11/17,\ 13/32,\ 0$ |
| Two | $3/4,\ 13/21,\ 17/40,\ 13/36,\ 0,\ 1/2$ |
| Three | $13/24,\ 17/24,\ 17/23,\ 17/38$ |
| Four | $13/18$ |

For instance $R=\{7,11\}$ leaves 22 centres. Seven hits five and eleven hits three, giving $35/44$ and $3/4$. One can always take a prime with ratio at most $3/4$. Taking $13,17,11,7$ in that order gives successive ratios $13/18,17/24,3/4,14/19$. Every surviving fraction is positive and at least $1-3/(2q)$. Consequently

$$
 N_\varnothing\ge27\prod_{q\in Q}\left(1-\frac{3}{2q}\right)=\frac{365769}{24752}>14 .
$$

This [conditional calculation](#chart-wheel-ratio) certifies all fifteen pairs by integrality and the direct count. Multiplication is justified because the population is recomputed at each step. For a growing window the size restriction in $K(s)$ keeps us from mistaking the behaviour of one last site for the behaviour of a large population.

## EXCH.COR001 · A necessary pattern on the actual Legendre window

Let $\log$ be natural, $H=p^2-p-2$ as above. Freeze the physical twin tests through $w=H^{1/4.27}$, take $Q$ to consist of the primes $w<q\le p$, and use $a=(\log H)/16$.

For all sufficiently large prime $p$, if the physical window is empty, there is a nonempty $R\subseteq Q$ such that

$$
 \boxed{\quad N_R>H^{0.90},\qquad |R|>H^{0.13},\qquad
 \frac{b_q(0)}{2N_R/q}>\frac{\log H}{17}
 \quad\text{for every }q\in R.\quad}
$$

Here the sites counted by $N_R$ are exactly those centres in the actual interval surviving every prime outside $R$ through $p$. No translation is averaged in this statement. In particular $K(H^{0.90})>(\log H)/17$.

**Proof.** The [certified two-class lower bound](#PAIR.THM001) gives $|S_0|>0.003H V(w)$ eventually, where $V(y)$ is the full twin density through $y$. Its hypotheses hold on the $H$ consecutive centres, with the coincident exclusions at two counted just once. The [twin product estimate](#CH25.PROP002) gives $V(w)\asymp1/\log^2 H$ and

$$
 V_Q=\frac{V(p)}{V(w)}\longrightarrow (2/4.27)^2 .
$$

Choose a maximum as in [the simultaneous test](#EXCH.THM002). Since $V_R\le1$,

$$
 N=N_R\ge |S_0|V_Q^a\ge H^{1-\lambda+o(1)},\qquad
 \lambda=\frac{2\log(4.27/2)}{16}<0.095.
$$

This gives the first assertion. A pair of classes modulo $q$ can strike at most $2(H/q+1)$ centres by Euclidean division. The remaining primes must cover $S_R$, so

$$
 |R|\ge\frac{N}{2(H/w+1)}
 \ge H^{1/4.27-\lambda+o(1)}>H^{0.13}.
$$

Finally $1-v_q^a\ge1-\exp(-2a/q)\ge(2a/q)(1-a/q)$, uniformly for $q>w$. Since $a/w\to0$, division by $2/q$ gives the asserted factor. The strict exponent margins absorb all constant and logarithmic losses.

**The endpoints give an upper bound too.** Since $w^5>p^2$ eventually, each of $x-1,x+1$ has at most four distinct prime divisors above $w$. Thus $\sum_{q\in R}b_q(0)\le8N$. Combine this with the forced factor $\log H/17$ to obtain

$$
 \sum_{q\in R}\frac1q<\frac{68}{\log H}.
$$

The same primes that cover every residual site have vanishing total reciprocal mass. Under Haar the union of their strikes has fraction at most $136/\log H$. This contrast comes from keeping both integer endpoints below the square.

The [older deterministic cost](#PAIR.COR001) counts primes that strike at least once. Here the demand concerns a common residual population and a growing multiple of its own mean. The two prime counts have different thresholds.

## EXCH.COR002 · How exceptional the physical midpoints must be

For the very same $R$ and $S_R$ let $\beta_q$ be the fraction of midpoints $t\bmod q$ at which $b_q(t)/(2N/q)>(\log H)/17$. A physical void requires zero to belong to **every** one of these exceptional sets. Yet

$$
 \boxed{\qquad \frac1{|R|}\sum_{q\in R}\beta_q < H^{-0.04} \qquad}
$$

for all sufficiently large $p$ under that hypothesis.

**Proof.** Write $d_q(r)=h_q(r)-N/q$ on the common set. The [separated-frequency inequality](#HORIZON.THM002) applied to its indicator on the interval gives

$$
 \sum_{q\in R}q\sum_{r\bmod q} d_q(r)^2\le(p^2+2\pi H)N .
$$

Indeed discrete Parseval makes each summand the sum of squares of the nonconstant Fourier sums at fractions $j/q$ with $1\le j<q$. The fractions on the circle have pairwise spacing at least $1/p^2$. Translating the interval to $1,\ldots,H$ preserves their magnitudes.

Set $A=(\log H)/17>1$. On the $\beta_q q$ exceptional midpoints the sum $d_q(t-1)+d_q(t+1)$ exceeds $2(A-1)N/q$. Its sum of squares over the whole cycle is at most $4\sum_r d_q(r)^2$. Therefore

$$
 \sum_{q\in R}\beta_q
 \le\frac{p^2+2\pi H}{(A-1)^2 N}.
$$

Divide by $|R|$ and retain the [unrounded exponents](#EXCH.COR001) for $N$ and $|R|$. Since $p^2/H\to1$, the mean is at most $H^{2\lambda-1/4.27+o(1)}$. The exponent tends to a number below $-0.044$, giving the stated bound.

Freeze this witness and redraw only its unread midpoints independently and uniformly. The probability of hitting every exceptional set is at most $H^{-0.04|R|}$ by the arithmetic-geometric mean inequality. The maximizing set was selected using the physical tests. This [resampling price](#chart-wheel-rare) is conditional on keeping that witness fixed. Searching over possible witnesses or ruling out the particular zero address requires another argument.

## The remaining arithmetic question {#exchange-open}

Can the physical congruences $x\equiv\pm1\bmod q$ align all these exceptional sets at zero on such a common population? The [missing bound](#chart-wheel-alignment) would exclude that alignment for an unbounded sequence of primes $p$, even just for the maximizing populations satisfying the subset tests. This would give infinitely many [twin primes](#chart-twins). The estimate on the mean fraction of midpoints leaves the prescribed address possible.

The finite answer to [the Galois question](#finite-mixing) has two parts. The action on the anonymous wheel is recovered from pair probabilities. The arithmetic information is carried by the counts on the cycles as the marks are restored. Exchangeability turns those counts into moments of a hidden frequency. The extremal comparison forces them all to refer to one population.

[Return to The Giants](#giants) · [See the prime phase estimates](#prices) · [Read the twin problem](#CH25.PROP002)
