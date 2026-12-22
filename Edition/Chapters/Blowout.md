# What would it cost to empty a window?

Return to the [twin wheel](#lab). The window at 72 loses its entire expected count, while the Legendre window at 8 has a surplus. Both use the same seven forbidden classes. What would each loss require?

## Read a discrepancy blowout chart

| Problem | Safe window $L$ | Density $d$ | Log term | Budget | Required discrepancy |
| --- | --- | --- | --- | --- | --- |
| Twin mask through 7 | $[72,90)$, $18$ sites | $15/210$ | $\lceil\log_2 210\rceil=8$ | 7 forbidden classes, held fixed | $Ld=9/7$ counts |
| Twin primes through $7^2$ | $[8,48)$, $40$ starts | $15/210$ | Same depth | Same 7 classes | A void would cost $20/7$ counts |

The first line exhibits a void. The second asks for one. The second interval contains the starts $11,17,29,41$, giving a surplus of $8/7$. Here the word *prime* is justified. Both endpoints exceed 7 and are at most 49, so each composite would have met one of the four prime tests. At 72 the experiment concerns the mask alone.

The distinction sets the purpose of the charts. State an arithmetic failure, choose the reference law and compute the size of the discrepancy the failure would require. Then ask which mechanisms could supply it. The chart must say what is being spent. Residue classes, adjacent count differences and information in bits have different units.

**Follow the missing count.** The deficit of $9/7$ counts on the wheel forces at least $9/14$ counts across one edge if mass travels between neighbours. The [transport chart](#transport-charts) shows why the actual wheel requires $41/28$ and constructs the least expensive placement with the same missing run.

## ATLAS.THM001 · A loss must appear across adjacent windows

Let $f$ be a real function on the integers, periodic with period $M\ge1$. Write $d$ for its mean over a period. For integer $a$ and integer $h\ge1$ put

$$
S(a,h)=\sum_{j=0}^{h-1}f(a+j),\qquad D(a,h)=S(a,h)-hd,
$$

$$
C(a,h)=S(a,h)-S(a+h,h).
$$

We compare two neighbouring windows of equal length. Keep the start $a$ fixed and double the length at each step. The discrepancy at the starting length satisfies

$$
D(a,L)=\sum_{j=0}^{J-1}2^{-j-1}C(a,2^j L)+2^{-J}D(a,2^J L).
$$

Consequently the largest absolute contrast along this sequence is at least $|D(a,L)|$. For a nonnegative mask with $S(a,L)=0$ and $d>0$, some comparison has **at least $\lceil Ld\rceil$ more hits on the right** if the counts are integral.

**Proof.** Adding the two neighbouring counts gives $S(a,2h)$. Subtraction gives $2D(a,h)=C(a,h)+D(a,2h)$. Iteration proves the finite formula. Complete periods cancel, so for fixed $a$ both $D$ and $C$ depend on $h$ only through its residue modulo $M$. The remainder tends to zero and the possible contrasts form a finite set. The weights of the infinite sum are positive and sum to one. Its value lies between the smallest and largest contrast. For a void this value is $-Ld$. Taking the smallest contrast and using integrality gives the assertion. □

**In plain English.** To account for a missing population, walk to the neighbouring window. If that difference is too small to explain the loss, join the two windows together and repeat. The deficit cannot disappear at every scale.

**A finite certificate.** For $0\le f\le1$, deleting full periods leaves $r<M$ positions. Their sum lies between $\max(0,Md-M+r)$ and $\min(r,Md)$. Thus $|D(a,h)|\le Md(1-d)$, by considering $r\le Md$ and $r\ge Md$ for the upper deviation and applying the same argument to $1-f$ for the lower. The last term in the formula is bounded by $Md(1-d)/2^J$. Whenever

$$
\sum_{j<J}2^{-j-1}C(a,2^jL)>-Ld+2^{-J}Md(1-d),
$$

the window contains a hit. For the empty window at 72 the first three contrasts are $-2,1,-3$. The partial sum is $-9/8$ and the remaining discrepancy is $-9/56$. Their sum is exactly $-9/7$.

**Scope.** The comparison visits lengths on a single doubling orbit modulo $M$. A fixed partition of a period permits a different list of comparisons. The logarithm in a tree estimate pays for traversing that partition. The bound here uses movable windows and requires control of all the relevant contrasts. It supplies no bound on a contrast in terms of the number of forbidden residue classes alone.

## ATLAS.THM002 · Exact cost of a physical void

Let $A_q$ be the forbidden residues on each active prime $q$, with $|A_q|<q$. Let $f(x)$ be one when $x$ avoids all of them and zero otherwise. Use a uniformly translated start $a$ modulo $M=\prod q$. Then

$$
d=\prod_q(1-|A_q|/q),\qquad
\mathbb E_a S(a,L)=Ld.
$$

At a prescribed physical start a void requires absolute count error $Ld$, frequency error $d$ and relative loss one. The number of phases exhibiting a void equals

$$
N_0(L)=\sum_i \max(0,g_i-L),
$$

where $g_i$ are the cyclic distances between successive allowed positions in one period. The information cost of selecting a void under the uniform phase law is $\log_2(M/N_0(L))$ bits, with value $+\infty$ when no void exists.

**Proof.** The Chinese remainder theorem counts the choices independently at each prime for a single site. Sum over the $L$ labelled sites. Between two successive allowed positions at distance $g$ there are $g-1$ forbidden positions, hence $\max(0,g-L)$ possible starts of an empty window. The gaps partition the possibilities. Taking the negative logarithm of the resulting probability gives the price. The divergence formulation and the rule for overlapping experiments are proved in [CH25.LEM001](#CH25.LEM001). □

**Worked example.** The fifteen distances for the twin mask through 7 have lengths 6, 12, 18 and 30 with multiplicities 3, 8, 2 and 2. At length 18 only the last two gaps contribute, leaving 24 starts and a price of $\log_2(210/24)$ bits. At length 40 no start works. A large but finite price by itself never excludes a particular start.

## ATLAS.PROP001 · What one extra prohibition can buy

Suppose an already screened interval has a set $W$ of surviving sites. List the *allowed additional* residue prohibitions. A prohibition $e$ covers $W_e\subseteq W$. Give each site a weight $w_x\ge0$. If every choice of one prohibition has $\sum_{x\in W_e}w_x\le1$, then any cover uses at least $\lceil\sum_{x\in W}w_x\rceil$ prohibitions.

**Proof.** Add the inequalities for the chosen prohibitions. Each covered weight occurs at least once. This remains necessary if the rules impose additional constraints on the list of simultaneous choices. □

**Worked example.** For the four twin starts in $[8,48)$ allow one or more additional classes on prime 11. The residues are $0,6,7,8$. Unit weights certify that four classes are necessary. Those four choices suffice. On prime 3 all four starts lie in a single class. Prohibiting that class would exhaust the axis together with the original twin taboos, so it is illegal if a positive product density is required.

**In plain English.** A proposed minimum budget has to specify the menu of allowed moves. The price for deleting four known sites and the price for selecting a rare phase answer different questions.

## From a chart to a proof

For a fixed family, follow three quantities through the chapters. First compute a lower bound for the deficit demanded by failure. Next bound the largest deficit the arithmetic actually permits at the specified address. Finally compare them with strict inequalities and the correct quantifiers. For an infinitude problem, a strict exclusion of failure along an unbounded sequence of windows suffices when their lower endpoints tend to infinity. A universal existence claim requires every input in its range.

The [atlas](#atlas) gives the arithmetic tests. The [primorial tensor](#tensor) explains where the data live. [The missing intersection](#faces) identifies which smaller counts must give way when a pattern disappears. [Parking](#parking) tracks the missing population. [Two prime lists](#HORIZON.THM001) show how the same shift changes decisions. [Factor counts](#layers) measure the loss of precision beyond the first composite. [A nearly empty sieve](#sieve) counts the bits required after early phases have been read. [Tariffs](#tariffs) separates count contrasts from the power of residue prohibitions. [Minimum budgets](#budget) shows how the cost of clearing one interval changes at a specified density. [Early phases and late losses](#prices) asks what an information budget can buy. [Robin’s inequality](#robin) asks for a strict sign in a weighted comparison.
