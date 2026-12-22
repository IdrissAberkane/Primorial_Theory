# FINOGA · What changes when a prime enters?

**Seven has two ways to strike a pair.** It strikes when one end or the other is a multiple of seven. Give me the centres of the surviving pairs, reduced modulo seven, and I can tell you exactly how many will fall. Give me only their symmetry about zero and I may learn nothing at all.

FINOGA brings three questions to this experiment. **De Finetti** asks what I could exchange without changing any probability. **Noether** asks what quantity survives the permitted moves. **Galois** asks which permutations fit the arithmetic relations. We use these names to describe how to work. A discrete conservation identity here needs its own proof, as does each claim of exchangeability.

## FINOGA.EX001 · How an empty interval keeps its mirror

Return to the [eighteen starts](#lab) from 72 through 89. For a pair starting at $n$ write $x=n+1$ for its centre. At each prime $q$ we reject the two residues $x=\pm1\bmod q$, which coincide at two.

1. After 2 and 3, the surviving starts are $77,83,89$.
2. Five strikes 83 because $85=5\cdot17$. The remaining centres are 78 and 90.
3. Modulo seven those centres are $1,6$. Reflection about zero interchanges them. The pair of observations “the residue of a uniformly chosen surviving centre, then its reflection” gives $(1,6)$ or $(6,1)$ with equal probabilities. Yet seven strikes both centres. We have $77=7\cdot11$ and $91=7\cdot13$.

Now reflect about **one**. The answers are $(1,1)$ and $(6,3)$. Seeing $(6,3)$ tells us which observation came first since $(3,6)$ never occurs. The change of mirror has detected the concentration.

![On the seven-place clock, reflecting about zero exchanges the two occupied places. Reflecting about one sends the occupied six to the empty three.](../Figures/finoga.svg)

<!-- finoga-lab -->

**Return to thirty starts.** Each interval of thirty contains one start in each of the classes $11,17,29$ modulo 30 after the tests through five. Their possible positive distances are $6,12,18,24$. None is a multiple of seven. Three distinct residues cannot all occupy two forbidden places. The extra information came from **integer order**. This argument survives every translation of the interval. It would fail for a list of thirty arbitrary integers.

## FINOGA.LEM001 · What the units preserve

Write $M$ for a product of distinct primes and $G=\mathbb Z/M\mathbb Z$ for the additive clock. A uniform turn on $G$ gives the independent uniform law on its prime coordinates by the [Chinese remainder theorem](#CH01.LEM001). This is the complete Haar reference.

The unit group $U=(\mathbb Z/M\mathbb Z)^\times$ acts by multiplication. Its orbits consist exactly of the points with the same $\gcd(x,M)$. Indeed a unit preserves every zero coordinate. Given two points with the same zeros, prescribe the quotient of their nonzero coordinates and choose the unit 1 at each zero. The CRT combines the choices. Thus a function invariant under every unit is exactly a function of that gcd. This is the [component conservation rule](#CH13.THM001) on the graph of unit moves.

In particular the global mirror $x\mapsto -x$ is internal. For the twin **centre** test the unit must also preserve the allowed sets. The permitted multipliers are precisely $u_q=\pm1$ on every odd prime coordinate and 1 at two. To see the necessity, project the nonempty product of allowed sets to each coordinate. Its complement at an odd prime is $\{-1,1\}$, which must be permuted. Sufficiency follows at once. For **starts** the same global mirror becomes $n\mapsto-2-n$.

At 210 there are 48 units, 16 zero patterns and eight unit multipliers preserving the twin predicate. For example $11$ is a unit. It sends centre 2 to 22 and so carries the *local* allowed residue 2 modulo seven to the forbidden residue 1. A full admissible centre exhibiting the same failure is 30, sent to 120. The [group preserving the law of a uniformly translated twin mask](#EXCH.THM001) answers a different question. There the random object is a whole set of sites.

## FINOGA.THM001 · Two different mirrors force the Haar law

On an odd prime clock $q$, let $X$ have any probability vector $p=(p_x)$. For a pivot $t$ put $R_t x=2t-x$. Compare the law $J_t$ of $(X,R_tX)$ with its reversal $J_t^\top$. Define the exchange defect by total variation, half the sum of absolute differences of probabilities. Write $\eta_t$ for this defect and $\bar\eta$ for its mean over the $q$ pivots.

$$
 \eta_t=\tfrac12\sum_x |p_x-p_{2t-x}|,\qquad
 \bar\eta=\frac1q\sum_{x<y}|p_x-p_y|.
$$

Use the usual representatives for the unordered pairs. If two distinct pivots have zero defect, $p$ is uniform. More quantitatively, for any set $F$ of $k$ residues, $0<k<q$, and any distinct pivots $a,b$,

$$
 \boxed{\quad |p(F)-k/q|
 \le\min\left(\bar\eta,\frac{k(q-k)}q(\eta_a+\eta_b)\right).\quad}
$$

**Proof.** The law and its reversal charge the same graph with respective weights $p_x,p_{2t-x}$ at $(x,2t-x)$. This gives the first identity. Each pair of different residues has one midpoint, giving the second. The signed difference has total mass zero. Its positive and negative parts both have mass $\eta_t$. This negative mass is fixed by the observation. A signed mixture representing a finite exchangeable law involves a separate choice, studied in [the transport argument](#transport).

To read the bias of one event, sum only across its boundary.

$$
 p(F)-k/q=\frac1q\sum_{x\in F,\ y\notin F}(p_x-p_y).
$$

Taking absolute values proves the first bound. The product $R_bR_a$ translates by $2(b-a)$, a generator. By the triangle inequality and invariance of total variation under permutations, the distance of $p$ from this translate is at most $\eta_a+\eta_b$. On a complete cycle from a smallest weight to a largest and back, the sum of absolute increments is at least twice the range of the weights. Thus every difference in the boundary sum is bounded by $\eta_a+\eta_b$. This proves the second bound and the assertion about two perfect mirrors. The [squared mirror loss](#CH13.LEM004) gives another way to keep the phase information. $\square$

**Choosing the two mirrors.** If the forbidden residues are $\{-1,1\}$, keep the pivots at $-2,2$ on every odd prime. The [boundary proof](#FOLD.THM001) reduces the coefficient of their summed defects to $(q-1)/(2q)$. For $q\ge5$ these are the unique two pivots attaining the optimal uniform bound. The sharper price can be used after [each history of strikes](#FOLD.EX001).

**The price of extinction at one prime.** If the strike set $F$ carries all the mass, the boundary sum alone costs $1-k/q$. The exact price is

$$
 \bar\eta=1-k/q+\frac1q\sum_{\substack{x<y\\ x,y\in F}}|p_x-p_y|.
$$

Uniform mass on the forbidden residues uniquely minimizes the cost. For twins this means that the demon pays least when the two fatal residues are perfectly balanced. At seven the defects at pivots zero through six are $0,1/2,1,1,1,1,1/2$. Their mean is $5/7$. Both bounds above are attained with $F=\{-1,1\}$, $a=0$, $b=1$.

## FINOGA.THM002 · The cost of losing every twin

Start with any finite nonnegative weighted collection of centres of total mass $N_0>0$, after any initial tests. Choose a list of **distinct odd primes**. Each has a specified nonempty proper forbidden set $F_q$, with $v_q=1-|F_q|/q$. For twins take $F_q=\{-1,1\}$. The comparison law on these new coordinates is the product Haar law.

Immediately before prime $q_i$, form the distribution $p_i$ of its residue using the actual surviving weights divided by their mass $N_{i-1}$. Put $e_i=p_i(F_{q_i})-(1-v_{q_i})$ and compute $\bar\eta_i$ on **that** distribution. After extinction give both quantities value zero by convention. Then

$$
 \boxed{\quad N_0\prod_i v_{q_i}-N_m
  =\sum_{i=1}^m N_{i-1}\,e_i \prod_{j>i}v_{q_j}.\quad}
$$

Consequently a void forces the following bound **for every order**.

$$
 \sum_{i=1}^m N_{i-1}\,\bar\eta_i \prod_{j>i}v_{q_j}
 \ \ge\ N_0\prod_i v_{q_i}.
$$

**Proof.** Conservation at a strike gives $N_i=N_{i-1}(v_{q_i}-e_i)$. Multiply by the future reference factors and subtract consecutive terms. Sum, then apply [the mirror bound](#FINOGA.THM001). No random order, independent physical residues or resampling of previously deleted sites enters this proof. $\square$

This is a shuttle from exchangeability to a count at a **fixed origin**. It works with any valid upper bounds on the $\bar\eta_i$. The [overlap of the terminal arcs](#PIVOT.THM002) gives an exact saving when separate residue classes pull in opposite directions. A different sufficient test for survival is $\bar\eta_i<v_{q_i}$ at every stage along a single order. The first prime to eliminate every remaining centre would violate it. An average over translated starting positions would still require an argument locating the actual window.

**One calculation in both orders.** After 2 and 3 in the eighteen-start example, the Haar prediction is $3(3/5)(5/7)=9/7$. In the order 5 then 7, the signed charges are $-1/7$ and $10/7$. In the reverse order they are $24/35$ and $21/35$. Each sum is $9/7$. The two upper costs using $\bar\eta$ instead are $16/7$ and $64/35$, respectively. Indeed uniform mass on $r$ distinct residues gives $\bar\eta=1-r/q$. Here the support sizes are three then two, or three then one. The order can sharpen the estimate even when the answer is conserved.

**Choose the order on the divisor hypercube.** Let $Q$ be the whole list as a set. For $S\subseteq Q$, let $N(S)$ count the mass surviving $S$ and $\bar\eta(S,q)$ be the mean defect at a fresh prime $q$. Define $C(\varnothing)=0$ and

$$
 C(S)=\min_{q\in S}\left[
 C(S\setminus\{q\})+
 N(S\setminus\{q\})\,\bar\eta(S\setminus\{q\},q)
 \prod_{r\in Q\setminus S}v_r\right].
$$

The last step into $S$ must add some $q\in S$. The parent mass depends only on the subset, so induction gives the least accumulated upper cost. Thus $C(Q)<N_0\prod_{q\in Q}v_q$ certifies survival. A larger value leaves the question open. In a long computation one may restrict the orders searched and still get a valid sufficient test.

**The Legendre window.** For prime $p\ge3$, take centres $p+2,\ldots,p^2-1$ with unit weights, pass two first and then take every odd prime through $p$. Both endpoints exceed $p$ and are at most $p^2$. The final count is precisely the twin count. Every surviving pair passes every test in any order. [Sixteen certified centres](#ZERO.THM005) prove positivity over a long finite range. A bound on the mirror costs proving this at all sufficiently large $p$ remains [open](#chart-finoga-origin). Conversely a single surviving centre can have a very large exchange defect. The sufficient test need not be necessary.

## FINOGA.COR001 · Progressions, boundary flow and inherited cuts

**Progressions.** Take $L\ge1$ consecutive terms of $x_0+jd$ and an odd prime $q$ coprime to $d$. Divide $L=aq+r$ with $0\le r<q$. The primorial matrix records $a+1$ visits in $r$ classes and $a$ elsewhere. Hence

$$
 \bar\eta=\frac{r(q-r)}{qL}.
$$

Exactly $r(q-r)$ unordered pairs differ, by $1/L$ each. If $q\mid d$, only one residue is accessible. Its internal discrepancy from its own uniform law is zero. Its mean mirror defect on the **whole** odd clock is $1-1/q$. When the step shares factors with a composite period $M$, the accessible turn has length $M/\gcd(d,M)$ by [the Euclidian division](#CH01.PROP001).

**A Gauss–Green volume.** Give lattice points $x$ finitely supported nonnegative weights $w(x)$ of mass $N>0$. Suppose an observation $s(x)$ changes by the same nonzero residue modulo the odd prime $q$ under translation by $u$. Read the boundary in that direction with its two sides counted,

$$
 B_u=\sum_x |w(x+u)-w(x)|.
$$

For an indicator of a finite region this counts crossing edges, including at the ends of holes. For the residue law $p$ and a set of $k$ residues,

$$
 |p(F)-k/q|\le\frac{k(q-k)}q\frac{B_u}{2N},\qquad
 \bar\eta\le\frac{\lfloor q^2/4\rfloor}{q}\frac{B_u}{2N}.
$$

**Proof.** Group the differences along the fibres of $s$ before taking absolute values. The cyclic variation of $p$ in this direction is at most $B_u/N$. Its range is at most half that variation. Apply the crossing sum in [the two-mirror theorem](#FINOGA.THM001). For the second estimate, sort the weights and sum their consecutive gaps. Each gap contributes to $j(q-j)$ pair differences for some $j$, hence at most $\lfloor q^2/4\rfloor$ of them. Divide by $q$. The interval of length $\lfloor q/2\rfloor$ with unit step attains the second estimate. $\square$

**After the first strike.** Use the new weights on the remaining population. In a one-dimensional interval, a step equal to the product of the previously tested primes preserves every earlier test and moves the next clock. Its cost can be large because the step itself can be long. If an initial interval has unit weights and length $H$, this boundary is at most twice the smaller of the step and $H$. Indeed all interior differences cancel and at most that many points leave on each side. One can insert each valid bound in [the weighted sum](#FINOGA.THM002), capping it at one. This is how a boundary estimate enters a statement about missed prime pairs.

For a general observation tree, [the affinity identity](#CH23.THM031) prices all leaves together. [Permutation boundaries](#CH23.THM032) and [the lattice estimate](#CH23.THM033) allow several directions and disconnected accessible cells. Keeping only the passing child at each step gives the particular count studied here.

## FINOGA.PROP001 · Actions, orbits and the limit

A probability law invariant under a family of permutations on a finite set is uniform on each orbit of the group they generate, conditional on being in that orbit. This follows by composing the equalities of point masses. The masses of the separate orbits are free. Thus invariance specifies a unique law exactly when the action is transitive.

**Which exchanges force Haar?** On a product of odd prime clocks, allow two different pivots **on each coordinate with all others held fixed**. Their products generate translations independently on every axis. Add the exchange of the two states at 2 if present. The action is transitive. In contrast, a point mass at zero survives every independent sign change. Even uniform single-coordinate observations can conceal a [joint defect](#LAW.THM002). Testing a coordinate independently of its neighbours is weaker than testing the exchange with the neighbours held fixed.

For a quantitative form, let $P$ be the full law, $A_i$ the operator that replaces the $i$th coordinate by an independent uniform draw, and $\epsilon_i$ the mean total variation between $P$ and its image under a uniform pivot on that coordinate. On the binary coordinate average the identity and the flip. Then

$$
 \operatorname{TV}(P,\mathrm{Haar})\le\sum_i \operatorname{TV}(P,A_iP)
 \le\sum_i\epsilon_i.
$$

Indeed $A_iP$ is the average of those images. The first inequality telescopes from $P$ to $\prod_i A_iP$, using that the operators commute and averaging contracts total variation. On the odd axes $\epsilon_i$ is the average of the conditional $\bar\eta_i$ over all values of the other coordinates, by summing on each fibre.

For growing primorials this proves convergence to Haar on every fixed finite list of coordinates whenever the relevant projected defects tend to zero. Consistent uniform laws on all finite lists determine exactly one probability on $\prod_q\mathbb Z/q\mathbb Z$, since the finite cylinders generate its measurable sets. For continuous functions, approximation by functions constant on sufficiently fine cylinders gives the same limit. This compact product remembers one digit per prime. The full profinite integers also remember every higher prime power. There one needs the corresponding finite laws at every digit depth. For instance choose independent uniform bottom digits and set every higher digit to zero. All squarefree projections are Haar while the coordinate modulo four misses two classes.

The full CRT law on adjoining a prime projects to the old law **exactly**. For observations on an arithmetic volume, distinguish adding a coordinate at the same sites from changing the sites as well. In the first experiment projection also returns the old law exactly. A changing cutoff can change both. The [Chinese Central Theorem](#CH05.THM002) fixes an integer and varies the prime. A count of eligible centres at a fixed set of primes varies the integer. [Transport between prime menus](#transport) measures what survives the change.

## FINOGA.PROP002 · A finite algebra at 210

There is a concrete algebra in which the global mirror, exact translations and local defects coexist. On the real functions on $G=\mathbb Z/210\mathbb Z$, multiply pointwise, take the constant one as unit and put

$$
 (\Delta f)(x,y)=f(x+y),\qquad
 \varepsilon(f)=f(0),\qquad (Sf)(x)=f(-x).
$$

These operations give a Hopf algebra. Indeed the coproduct and counit preserve products and units. Both iterated coproducts evaluate $f$ at $x+y+z$, and inserting zero returns $f$. After applying $S$ in either factor and identifying the arguments, $f(-x+x)=f(0)$ is the constant counit value, the antipode identity. On the point basis $\delta_c$ the coproduct sums $\delta_x\otimes\delta_y$ over the 210 solutions of $x+y=c$. Multiplication by a unit of the clock gives an automorphism by pullback. The antipode is exact on every function.

**Where does the anomaly belong?** Let a permutation $g$ act by moving probability masses, and write $b(g)=g_*P-P$. Direct subtraction gives the [cocycle identity](#CH13.LEM001)

$$
 b(gh)=b(g)+g_*b(h).
$$

The discrepancy belongs to the chosen law and action. The algebra itself has not changed. For the seven-coordinate mirror about one in our example the projected signed difference is $(\delta_3-\delta_6)/2$. Reflection about a nonzero pivot does not preserve the additive identity, so it need not be a Hopf automorphism. This model leaves the antipode intact and puts the failure of exchangeability in a computable signed measure. The possibility of a stronger algebraic description predicting defects without first measuring the law is [open](#chart-finoga-predict).

## FINOGA.THM003 · How many prime answers give a window away?

I show you two envelopes in a fair random order. One says **2** and one says **72**. Each names the first of eighteen consecutive starts. I draw one start uniformly from the window named on the left. Ask me if it passes two, or three, or five, or seven. Then ask about a second prime on **the same start**. Can you tell from the answers and the displayed labels if I secretly exchanged the envelopes after taking the sample?

Even with the exact probabilities of every two answers you cannot tell. Yet one window has two surviving pairs and the other has none. We can put a number on precisely what the third answer reveals.

**The finite object.** Fix a finite family of labelled volumes. On each, draw one site by its declared probability law. Read a list of named binary tests. For volume $a$ let $m_a(S)$ be the chance of passing every test in $S$, with $m_a(\varnothing)=1$. Partition the volumes by equality of these numbers for all $|S|\le k$. Write $G_k$ for all permutations preserving this record at every volume. Then
$$
 G_k=\prod_{C}\operatorname{Sym}(C),\qquad G_{k+1}\subseteq G_k ,
$$
where $C$ runs over the classes of the partition. Mark the class of the actual volume. Its smallest and largest all-pass probabilities are the sharp bounds from this record among the allowed volumes. A positive minimum already excludes the demon.

The [record](#chart-finoga-visible) describes what an observer can distinguish. The group permutes labels within each class. It need not preserve arithmetic addition. The [group acting on individual sites](#EXCH.THM001) preserves a different experiment.

**The first broken exchange.** Compare labels $a,b$ by the fair order of the two envelopes. Keep the answers while reversing the displayed labels. The questions may depend on previous answers, with the same rule for both volumes and no access to the labels. Let $r$ be the first size at which some $m_a(S)\ne m_b(S)$. The largest total variation under exchange obtainable with at most $r$ questions is
$$
 \boxed{2^{r-1}\max_{|S|=r}|m_a(S)-m_b(S)|.}
$$
Through $r-1$ questions every exchange of these two labels costs zero. If all records agree there is no break.

**Proof.** The variation of the joint law under reversal is the variation between the two answer laws. Each order contributes half. For any assignment on $S$, with passes on $A$ and failures on $S\setminus A$, the probability is
$$
 \sum_{T\subseteq S\setminus A}(-1)^{|T|}m_a(A\cup T).
$$
Thus the record specifies the law of every transcript through depth $k$. Conversely asking a fixed list and keeping its all-pass answer recovers its entry. This proves the group assertion. At the first difference only the last term can change. Every cell on a maximizing list changes by the same absolute amount, with alternating signs. Summing over the $2^r$ cells gives the formula. Each leaf in an adaptive binary tree fixes at most $r$ answers and costs at most that same absolute amount. There are at most $2^r$ leaves. Repeated questions add no information. Independent randomization of the rule averages the bounds. $\square$

The factor $2^{r-1}$ has a counting consequence. With $L$ equally weighted sites per volume a nonzero difference costs at least $2^{r-1}/L$. Thus readings through $\lfloor\log_2 L\rfloor+1$ determine the entire binary histogram. This is the [support threshold](#CH24.LEM001) in the language of exchanges. One needs **all** the indicated probabilities, potentially very many. Neither the order of the sites nor the full residues at each prime are reported.

## FINOGA.EX002 · A third answer at 210

For the two envelopes the pass counts agree on all four singles and all six pairs. In prime order and then lexicographic pair order the counts are
$$
 (9,6,11,13),\qquad (3,5,6,4,4,7).
$$
Through five the surviving starts are $11,17$ and $77,89$. Seven retains both in the first window and neither in the second. Ask about $2,3,7$ together. They have two joint passes in the first window and one in the second. On the four triples $235,237,257,357$ the differences of pass counts are $0,1,0,1$, where $237$ denotes the three separate primes. The [first exchange](#FINOGA.THM003) costs $4/18=2/9$.

![Two lists pass the first two primes at three starts each. Through five, the starts are 11 and 17 versus 77 and 89. Seven preserves the first pair of starts and eliminates the second.](../Figures/window-flags.svg)

<!-- window-flags -->

**Now use the physical window.** At $p=7$ take forty starts beginning at 8. Register the chance of passing each prime and each pair of primes. The counts are
$$
 (20,14,24,29),\qquad(7,12,15,9,10,17).
$$
The only matching starts on the entire wheel are $8,23,146,161,188,191$. They have $4,3,3,4,5,5$ surviving pairs respectively. Thus the record alone guarantees **at least three**, provided we know that the sites are consecutive. Adding the two triples $235$ and $357$ gives the counts $5$ and $6$. They leave just 8 and 161, related by reflection, with four pairs each. The [thirty-start proof](#FINOGA.EX001) already gives one survivor at every phase. This finer record raises the guarantee to three. At the prescribed interval the Legendre argument certifies primality.

**Remove integer order.** Take forty distinct sites from the same wheel. Classify them by the exact set of primes passed. In order of increasing set size and lexicographically within a size, choose the following numbers from the sixteen classes,
$$
 (2),\quad (0,0,4,6),\quad (2,1,3,0,0,1),\quad (2,3,9,7),\quad (0).
$$
Each class has room by [CRT](#CH01.LEM001). Multiply the number of choices on each axis, taking the allowed count for a pass and the forbidden count for a failure. Summing over the supersets of each single or pair gives the same ten counts as at 8. This time there is **no** surviving pair. The exchange data and the arithmetic shape of the volume do different work.

**Reproduce the two searches.** For every start modulo 210 form the fifteen pass counts on nonempty subsets in the indicated order. Group the starts by the first $0,4,10,14,15$ entries successively. On the class of 72 at length eighteen the sizes are $210,96,4,2,2$. On that of 8 at length forty they are $210,40,6,2,2$. Across lengths 1 through 210, the smallest order determining the final count in **every** class equals $0,1,2,3,4$ at respectively $1,2,24,78,105$ lengths. The [enumeration](#flags-certificate) adds one site per step. At length forty some other classes still need the fourth order.

## FINOGA.THM004 · Which nearby starts can imitate the physical one?

Take prime $p\ge5$, $L=p^2-p-2$ and $a=p+1$. On the wheel through $p$ compare $L$ consecutive starts from $a$ with those from $a+s$. Among shifts $0<|s|<p-2$ these are exactly the ones preserving every single and pair pass count.

| Shift | Exact condition |
| --- | --- |
| $-1$ | Both $p+2$ and $p^2-2$ are prime. |
| $-2$ | The previous condition holds and $(p^2-3)/2$ is prime. |
| $+1$ | $p=5$ or $p=17$. |

Each of these shifts preserves the full histogram of pass words. Even all orders together cannot distinguish it. The ordered lists of sites are still distinct.

**Proof.** Write $P$ for the primorial through $p$ and $h(n)=\gcd(n(n+2),P)$. This records exactly the failed tests. On the $p$ clock the interval beginning at $b$ consists of $p-1$ turns with the entries $b-2,b-1$ removed. Exactly one removed entry fails at $b=a$. Equality forces $b\bmod p$ into $\{-1,0,1,2\}$, giving the three displayed shifts and zero in the specified range.

Moving one step replaces a single word, so the single counts force equality of the departing and entering words. To the left this means $h(p)=h(p^2-2)$. The factor $p$ occurs on both sides. Apart from $p$, no prime can occur on both since $\gcd(p+2,p^2-2)$ divides two. Both odd numbers exceed $p$ and are at most $p^2$, proving the first test.

Two steps left compare $p-1,p$ with $p^2-3,p^2-2$. In each list only the first entry passes $p$. Pair counts involving $p$ isolate that entry. Single counts then isolate the second. The first comparison requires $h(p-1)=h(p^2-3)$. Both products contain $p^2-1$. The extra factor $p^2-3$ has exactly one factor of two, and no odd prime in common with $p^2-1$. Its odd half exceeds $p$ and must be prime. These conditions also suffice.

To the right compare $h(p+1)$ with $h(p^2-1)$. Every odd prime of $p-1$ would have to divide $(p+1)(p+3)$, which is impossible. Thus $p=2^m+1$ with $m\ge2$ even by reduction modulo three. Every odd prime of $p+3$ is at most $p$ and must divide $(p^2-1)(p^2+1)$. Setting $p\equiv-3$ shows only five is possible. For $m\ge4$ this gives $2^{m-2}+1=5^c$ where reduction modulo three forces $c$ to be odd. For $m\ge6$ the two sides disagree modulo eight. Direct substitution at $m=2,4$ gives common words $h=6,30$ respectively. $\square$

## FINOGA.EX003 · A finite test on the full primorial

For each of the 63 primes from 5 through 313, retain the single and pair counts of the physical window. Compare with **every translation** of that window. The [finite check](#flags-certificate) gives the following conclusions.

* Every matching window keeps at least one pair. At 55 primes the only starts are $a$ and its reversal $-a-L-1\bmod P$, which reverses the order of the endpoint pairs and negates their entries.
* At 61 primes the full count is determined. At seven it can be $3,4,5$ and at seventeen it can be $12,15$. The physical counts are four and fifteen. At seventeen one more count on $2,3,13$ suffices. It is 39 at the physical start and 38 on the eight alternatives with twelve survivors.
* After all triples, every remaining start is the original, a [nearby imitator](#FINOGA.THM004), or a reversal of one of these. At $5,17,29,71,107,191,239$ there are still more than two starts. All have identical pass histograms within each such class.

**Certificate.** Begin with one residue modulo one. If the current period is $B$ and the new prime is $q$, extend each retained residue by each of the $q$ possible new digits, using [CRT](#CH01.LEM001). Record the offsets passing $q$. Check their count and the size of their intersection with the passing offsets at **each** earlier prime. Discard precisely the extensions failing a comparison with the physical window. Every possible start has a unique prefix and each new constraint has now been checked once along its path. This proves completeness by induction. At most 2,310 prefixes remain at any stage in this calculation. Only after the last prime form the full counts and compare the triples.

The full period at 313 is far larger than the 97,654 sites under observation. The calculation uses exact counts and the specified consecutive order. The [unbounded question](#chart-finoga-recovery) asks for control of the matching class **without** first summing the full mask. Uniqueness up to reflection alone says nothing about positivity. A proof still needs a positive lower bound at the marked class.

## Eight routes through the book {#finoga-routes}

* **For a first reading**, follow the [same eighteen centres through division](#pivots), keep track of the [last digit and the full numeral](#tensor), then ask what the [order of the marks](#parking) forces.
* **For the symmetry argument**, meet [the Giants](#giants), compare [signed mixtures and ordinary probabilities](#transport), then follow the [group of the twin wheel](#exchange) to [the marked origin](#zero). Draw the three factors of 385. A [fourth exchangeable draw](#factors) already has a price. [Measuring it after each strike](#FACT.THM003) gives back the conserved variance. For an exact permutation group, [switch the second readings of two centres](#partners). A change at one tied prime leaves the single readings identical and changes the law of the pair. Try [exchanging two consecutive counts](#profiles). On the same wheel the defect can vanish or give the exact twin count, according to which label you keep.
* **For several windows**, watch [a third scan break the exchange](#scans). A pair can admit an infinite exchangeable continuation while its actual arithmetic continuation already fails at the third observation. Count [how much information one prime can supply twice](#SCAN.THM002).
* **To identify the group itself**, retain the [names of all passing sites](#THIN.LEM001). Compare a [single endpoint](#SIGN.EX001) with a [four-site window](#THIN.EX001). At the same prime, exchanging two counts and exchanging the underlying labels give different answers. Try [all 24 permutations](#LABEL.EX001). On growing sparse rows, [pairs and their row sums](#LABEL.THM002) predict even the cost of a single swap.
* **For a direct test of micro-Haar**, draw [one survivor](#cells) and let each answer choose the next prime. Then reverse the experiment. Keep the sites fixed and [let the demon choose some answers](#choices) while the other primes draw uniform residues. On the same wheel, moving seven from last to first changes the best chance from $1/7$ to certainty. In the growing window [exchange the next reply with a fresh one](#CHOICE.THM003). Forcing a void has a detectable cost even along a history of questions chosen from the earlier answers.
* **From an exchange to a count at every start**, choose a window uniformly, then let each unit cast a vote for its window. On the [wheel through thirteen](#SIEVE.PROP001) the largest change of one ordered pair under exchange measures the full range of the unit counts. Keeping that range at each intersection gives [a uniform lower bound](#SIEVE.THM004) with one forbidden class at each prime. The two classes in the twin test need a separate argument.
* **To see how a new prime changes the law**, [try four prime indices](#indices). At [173](#index-lab), exchanging two phases moves 314 of the 487 successes. The observer who forgets the earlier digits sees only 198 move. Follow [the cycles](#matching) that give one success several different explanations.
* **For a different arithmetic question**, choose the [volume and its weights](#demon-model), change [what counts as a hit](#adapters), and read the appropriate [discrepancy chart](#atlas). In the [Mersenne Forest](#forest), a solution has to pass every test. At [117](#MF.EX004) two separate tests each detect a displacement of 120. Keeping their answers together detects 340. [Hide the names of the primes](#MF.THM020) to see how much survives. At [10080](#HARM.EX001), see what one ternary bit reveals about a tie. Then change to the Robin rate, hide the bit and [shuffle the pair](#HARM.THM009). A four-position extension measures the sign of Robin's margin. The strongest general conjecture asks how far this method itself extends.

**Return to the first experiment.** At launch 72 the [questions along a single path](#ANSWER.EX001) leave room for both answers. The path at launch 102 has the very same four prices. To distinguish them, [keep the identities of the lines](#ANSWER.THM003) and ask where exchangeability breaks. At two and five [we locate all 24 empty windows](#ANSWER.EX002). The arithmetic determines which launches share a line. The total fixes the number of failures to allocate. Exchangeability tells us which lines must receive at least one.
