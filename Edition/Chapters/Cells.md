# What can the next prime distinguish?

Take a physical interval. Strike the prescribed classes at some primes. Pick **one surviving site** uniformly and read its residues at primes still unused. Does the order of the questions matter? Can an answer point us to a badly depleted class on another axis?

Full CRT Haar gives the answer on a complete block. On a shorter interval we shall get a bound that works for every permitted earlier placement, every untested class and even an order that depends on the replies. The length of the interval has to pay for the product of the primes we read.

## CELL.EX001 · Two ways out of the same question

On the [eighteen centres](#FINOGA.EX001) from 73 to 90 apply **only** the twin test at three. The six remaining sites are $75,78,81,84,87,90$. Ask for the parity of the chosen site. If it is even, read its residue at five. If odd, read its residue at seven.

![On the wheel through seven the two branches have different masses per leaf. Extending the same window fills every cell and leaves just one double count.](../Figures/cells.svg)

In residue order from zero the two lists of counts are $(1,0,0,1,1)$ and $(0,0,0,1,1,1,0)$. On a full turn each even leaf has probability $1/10$ and each odd leaf $1/14$. The short interval puts $1/6$ on each occupied leaf. Its total variation distance to the full-turn reading is the reference mass of the empty leaves,
$$
 2/10+4/14=17/35.
$$
Permute the leaves **within** the two branches. The three occupied even leaves can be moved off all but one of their original positions. All three occupied odd leaves can move to empty positions. Hence the largest exchange defect is $5/6$.

Keep the same left endpoint and extend through 111. Of the thirteen surviving sites, six are even and seven odd. The lists become $(1,1,1,2,1)$ and $(1,1,1,1,1,1,1)$. Now the only deficits against Haar occur in the four single even cells. Their sum is $4(1/10-1/13)=6/65$. Moving the double count costs $1/13$ and is the most that a permutation within the branches can do.

**What stayed invariant?** The total of the counts in each branch. **What broke?** Exchangeability within a branch when some answers acquired more sites than others. Even a perfect symmetry inside each branch would leave the relative weights of the branches to be checked.

## CELL.LEM001 · The interval available to one answer

Let $H$ be the number of consecutive sites, $j\ge1$ a fixed integer and $s>1$. Apply any list of tests at distinct primes through
$$
 Y=H^{1/(s+j)}.
$$
Choose up to $j$ other distinct primes through $Y$ and one residue at each. Let $D$ be their product, with empty product one. The joint cell contains $N=H/D+O(1)$ sites **before** the earlier exclusions. If $y$ is the largest earlier prime then
$$
 N\ge y^s,\qquad N\ge H^{s/(s+j)}-1.
$$
The second bound holds even if there were no earlier tests. The [finite checks](#cells-certificate) include both endpoint cases and both sets of counts in the picture.

**Proof.** By [CRT](#CH01.LEM001) the cell is a single progression of step $D$. Thus $N\ge\lfloor H/D\rfloor$. For the second bound use $D\le Y^j$. For the first take the largest prime $P$ in either list. If it is a new prime then $H/D\ge P^s$ and $y^s\le(P-1)^s\le P^s-1$. Otherwise $D\le(P-1)^j$, so $H/D\ge P^s(P/(P-1))^j\ge P^s+1$. The loss in taking the integer part is covered in both cases. This is why the endpoint $Y$ itself is allowed. ∎

Parametrize the cell by consecutive integers. The step $D$ is a unit at every earlier prime. Hence [the progression rule](#TARIFF.LEM001) keeps all earlier menu sizes and their product density exactly.

## CELL.THM001 · A uniform bound after any order of strikes

Take one of the [certified rows](#PAIR.PROP001) with cap $k$, exponent $s$ and strict lower and upper bounds $l,u$ on the surviving fraction in units of its reference. On $H$ consecutive sites test **any** subset of the primes through $Y=H^{1/(s+j)}$, with any proper menus of sizes $\nu_q\le k$. Write $V$ for the product of $1-\nu_q/q$ over those tests. If the joint cell of the [preceding lemma](#CELL.LEM001) has $n$ survivors, then for all sufficiently large $H$,
$$
 \boxed{\quad l<\frac{n}{(H/D)V}<u.\quad}
$$
This holds simultaneously for all tested subsets, placements and cells. It also covers successive questions about a single site, when the next unused prime is selected from the answers so far and the path stops after at most $j$ readings. The test list must be fixed before drawing that site. Each new question uses a different, untested prime.

For such a tree of questions, let $P$ be the law of the leaf reached by a uniform survivor. Let $U$ use a fresh uniform answer at each question, exactly the law on a full CRT block conditioned on the earlier passes. A leaf of product $D$ has $U$-mass $1/D$. Put $m=\#\{\text{survivors}\}/(HV)$. Then
$$
 \begin{aligned}
 \operatorname{TV}(P,U)
 &\le \frac{(u-m)(m-l)}{m(u-l)}
 \le \frac{\sqrt u-\sqrt l}{\sqrt u+\sqrt l},\\
 \operatorname{TV}(P,\pi_*P)
 &\le \frac{\min(m-l,u-m)}{m}
 \le \frac{u-l}{u+l}
 \qquad(\pi_*U=U).
 \end{aligned}
$$
Here $\pi$ permutes the leaves. On a fixed list every permutation is allowed. When the questions branch, interchanging leaves of different product would already disturb the reference.

**Proof.** Each cell is an interval problem on $N\to\infty$ parameters with the same cap and density. By the lemma its earlier primes lie through $N^{1/s}$. The strict slack in the [integer certificate](#PAIR.PROP001) permits tightening each endpoint by a fixed positive amount before passing to sufficiently large lengths. Since $ND/H=1+o(1)$ uniformly, the two strict inequalities survive replacing $N$ by $H/D$. With no tests use $V=1$ directly. Every possible path prescribes exactly the residues read along it. Nothing is conditioned on an unread answer.

On a leaf put $f=nD/(HV)$. Its mean under $U$ is $m$, and $P$ has density $f/m$. The graph of $(f-m)_+$ lies below the chord from $l$ to $u$. Its mean is therefore at most $(u-m)(m-l)/(u-l)$. Divide by $m$. The second bound follows from $m+ul/m\ge2\sqrt{ul}$.

For the exchange compare $f$ with $f\circ\pi$. Their positive difference is bounded both by $f-l$ and by $u-f\circ\pi$. The two means are $m-l$ and $u-m$. After division by $m$ the smaller of these bounds is greatest at $m=(l+u)/2$. ∎

**At eight.** Take cap two and $s=8$. We have $l=.997$ and $u=1.003$. Whatever the path, the Haar error is below $.001501$ and every allowed exchange costs at most $.003$. This works through $H^{1/(8+j)}$. In particular, if we query one more prime, **every** residue has nearly its predicted count. We can decide which two classes to strike after examining the whole table.

**The first hits at zero.** For a wider range take $s=64/15$ and $j=1$. At every step of any ordering of the primes through $H^{15/79}$, each selected class at the next prime $q$ contains between $.000018 HV/q$ and $1.681 HV/q$ sites that passed **all** earlier tests. Distinct selected classes add. Thus at the physical twin origin both classes at each odd prime in this range must receive first hits. Their counts may be quite unequal. A positive guarantee in every cell is weaker than a small exchange defect. The estimate ends well before the last prime of a Legendre window.

One can extend the positivity range slightly. In [the extra band](#SCAN.THM003) take $s=1/\delta_*$ instead. Its strict lower estimate gives $l=.000006$ with slack. Dropping the tests above $H^{15/64}$ in an interval of length $H$ gives an upper bound $1.681(\delta_* /(15/64))^2+o(1)<1.682$ by Mertens. Thus the same proof at $j=1$ gives both bounds with $u=1.682$ through $H^{\delta_* /(1+\delta_*)}$.

## CELL.COR001 · When there is one sieve dimension

Keep the same experiment but suppose the menu sizes form a fixed bounded proper sequence with the [qualitative root estimate](#EARLY.THM003) of (64) in Chapter 25. For each fixed $0<\alpha<1/(j+2)$ and $Y=H^\alpha$, the number of survivors on **every** path satisfies
$$
 n\gg_\alpha \frac{H}{D\log H}.
$$
The constant can depend on the sequence and on $j$. For at most one exclusion at each prime, including arbitrary omissions, a separate estimate gives
$$
 n\gg_j\frac{H}{D\log^2 H}
 \qquad\text{through}\qquad
 Y=(36 H)^{1/(j+2)} .
$$

**Proof.** On the $N$ progression parameters retain the earlier tests and fill in missing tests through $Y$ with the required sizes. These extra choices are on the parameter itself, even at divisors of $D$. They can only lower the count. In the first case choose $\alpha/(1-j\alpha)<\delta<1/2$. Then $Y\le N^\delta$ eventually. Complete the list to that cutoff as well. The lower bound (E2) and the product estimate (65) give $\gg N/\log N$ uniformly. The fixed gap before $1/2$ matters.

For singletons, keep the original real half-open interval of length $H$. On any path its progression parameter lies in a real half-open interval of length $x=H/D$. Since $D\le Y^j$ we have $Y^2D\le36H$, hence $Y\le6\sqrt x$. Fill any missing tests through $Y$ directly on this parameter and apply [the inclusive bound](#SIEVE.THM004). The length $x\ge H/Y^j$ tends uniformly to infinity. Keeping the real length avoids rounding down before testing the endpoint. ∎

## Discrepancy blowout chart for the next prime

| Problem | Volume | Reference | Log term | Required input | Loss or comparison |
|---|---|---|---|---|---|
| [Parity first](#chart-cell-parity) | 18 or 39 centres | One turn through seven | None | Test three first | Haar errors $17/35,6/65$ |
| [One path](#chart-cell-length) | $H$ sites, product $D$ | $H/D$ | None | At most $j$ readings | $N\ge y^s$ including the endpoint |
| [All replies](#chart-cell-micro) | Every joint cell | $(H/D)V$ | $\log H$ | Certified $s,l,u$ | All ratios strictly between $l,u$ |
| [Adaptive tree](#chart-cell-tree) | One uniform survivor | Leaf masses $1/D$ | None | Cap two at $s=8$ | Haar error below $.001501$ |
| [Exchanging leaves](#chart-cell-swap) | Same tree | Preserve full-block masses | None | Same cap and exponent | Defect at most $.003$ |
| [First strikes](#chart-cell-first) | Physical twin centres | Earlier density $V$ | None | Every $q\le H^{15/79}$ in any order | More than $.000018 HV/q$ per class |
| [Root counts](#chart-cell-root) | Every path through $H^\alpha$ | Completed size list | $\log H$ | (64), $\alpha<1/(j+2)$ | At least order $H/(D\log H)$ |
| [One class](#chart-cell-single) | Path through $(36H)^{1/(j+2)}$ | Fill missing tests | $\log^2 H$ | At most one exclusion | At least order $H/(D\log^2 H)$ |
