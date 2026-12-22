# Follow the same eighteen centres through division

Start with the [empty interval](#FINOGA.EX001) again. The starts are $72,\ldots,89$. The centres are $73,\ldots,90$. Watch the seven-clock **before** seven gets a turn to strike. Each time another prime removes centres, place a mirror on the seven-clock and look for the pivot that leaves the remaining distribution unchanged.

![The eighteen centres on the seven-clock. The perfect pivot moves from one to five and then to zero. At that last pivot both surviving residues are fatal.](../Figures/pivots.svg)

The perfect mirror survives every cut in this example. Its position changes. Its meaning changes too. At the end it exchanges the two residues that seven is about to remove.

## PIVOT.EX001 · How the primes divide the work

After testing two and three, exactly the multiples of six remain. Write the centre as $x=6z$. The three quotients are $13,14,15$. They tell us everything we need because **all three low labels are zero**. We have $6\equiv1\bmod5$ and $6\equiv-1\bmod7$, so the forbidden pair $\{-1,1\}$ is unchanged in the quotient at either prime.

| $z$ | Centre $x$ | $x\bmod 5$ | $x\bmod 7$ | Strike |
| ---: | ---: | ---: | ---: | --- |
| 13 | 78 | 3 | 1 | Seven |
| 14 | 84 | 4 | 0 | Five |
| 15 | 90 | 0 | 6 | Seven |

**Read the matrix.** The residues of 78 through seven are $(0,0,3,1)$. The last cell gives an angle of $1/7$. **Read the tensor.** The base-seven numeral is $141_7$. The last digit is the same one. The other digits record the completed turns. On the middle pair the carry $83=146_7\to84=150_7$ leaves a zero in that cell. The middle pair would have passed seven, but five strikes it first.

**Divide successively.** The digits of 78 in bases $2,3,5,7$ in that order are $(0,0,3,2)$, since $78=0+2\cdot0+6\cdot3+30\cdot2$. The final digit is two. The [triangular conversion](#TENSOR.THM001) recovers the residue one by retaining $18+30\cdot2$ modulo seven. These three readings now refer to the same physical pair.

**Where was independence lost?** Draw one of the three rows uniformly. At five the pass probability is $2/3$. At seven it is $1/3$. These two pass indicators are complements. Under independent draws from their separate marginals the joint count predicted for three sites would be $2/3$. Under full product Haar it would be $3(3/5)(5/7)=9/7$. The actual count is zero. Indeed either residue column determines the other, so their mutual information is $\log 3$. The [joint divergence](#LAW.PROP001) splits as
$$
 \log(35/3)=\log(5/3)+\log(7/3)+\log 3.
$$
This is the missing [intersection](#FACE.THM002) seen directly in the matrix.

## PIVOT.LEM001 · When average mirror loss equals distance from Haar

Let $p$ be any law on an odd clock of size $D\ge3$, with uniform law $u$. Put $B=\{x:p_x>1/D\}$. As in the [two-mirror calculation](#FINOGA.THM001), write $\eta_t$ for the exchange defect of $(X,2t-X)$ when $X$ has law $p$. Average over all pivots to obtain $\bar\eta$. Then
$$
 \boxed{\quad\bar\eta-\operatorname{TV}(p,u)
  =\frac1D\sum_{\substack{x<y\\\mathbf1_B(x)=\mathbf1_B(y)}}|p_x-p_y|.\quad}
$$
In particular,
$$
 \operatorname{TV}(p,u)\le\bar\eta\le
 \frac{2(D-1)}D\operatorname{TV}(p,u).
$$
The first equality holds precisely when the cell weights have at most two distinct values. Both constants are sharp.

**Proof.** Two is invertible, so every pair of distinct cells has one midpoint. Thus $D\bar\eta$ sums all unordered absolute differences. The pairs crossing from $B$ to its complement contribute
$$
 \sum_{x\in B,\ y\notin B}(p_x-p_y)=D p(B)-\#B
 =D\operatorname{TV}(p,u).
$$
The remaining sum vanishes exactly when each part has constant weights. If the weights take exactly two values, those values lie on opposite sides of their mean. This gives the first equality case, including uniformity. For the upper bound split each difference at $1/D$ and sum. Each distance to the mean occurs $D-1$ times. Starting with uniform weights and transferring a positive amount at most $1/D$ from one cell to another attains that bound. A point mass attains the lower bound. $\square$

## PIVOT.THM001 · The exact pivot after cutting a progression

Give equal weight to the $L\ge1$ visits $x_0+jd$, $0\le j<L$, on the odd clock $D$. Repeated visits count. Write
$$
 g=\gcd(d,D),\qquad m=D/g,\qquad L=hm+r,\qquad 0\le r<m.
$$
Only the coset $x_0\bmod g$ is accessible. For $t$ outside that coset the defect is one. On it, every pivot is perfect if $r=0$. Otherwise put
$$
 b=\frac{t-x_0}{g}(d/g)^{-1}\pmod m,\qquad
 \|v\|_m=\min([v]_m,[-v]_m).
$$
Then
$$
 \boxed{\qquad \eta_t=\frac{\min(\|2b-(r-1)\|_m,r,m-r)}{L}.\qquad}
$$
There is exactly one perfect pivot when $r>0$. It is the midpoint of the two ends of the final incomplete turn. Over the whole clock,
$$
 \bar\eta=1-\frac1g+\frac{r(m-r)}{DL}.
$$

**Proof.** Reflection sends the accessible coset into a disjoint coset unless $2(t-x_0)\equiv0\bmod g$. Since $g$ is odd this means $t\equiv x_0\bmod g$. For such a pivot, write each visited address as $x_0+dj$ with $j\bmod m$. If $m=1$ the accessible law is a point mass. Otherwise the reflection acts by $j\mapsto2b-j$. The $h$ whole turns are unchanged. The extra arc $0,\ldots,r-1$ moves to its translate by $2b-(r-1)$. If $r\le m/2$ and the shorter displacement has length $s$, the number of cells leaving the arc is $\min(s,r)$ by counting its overlap along the shorter displacement. For $r>m/2$ count cells entering its complement. Division by $L$ gives the defect. Two is invertible on this reduced clock, which proves uniqueness. For the mean, the accessible law has $r$ cells with one extra visit. The $r(m-r)$ unequal pairs differ by $1/L$ each. Weight their mean by $1/g$ and add the outside pivots. $\square$

**Choose the reference.** With $g=1$, the mean defect is also the [distance to Haar](#TENSOR.THM003). For $g>1$, the distance to the full uniform law is $1-\min(L,m)/D$. Indeed each occupied cell has mass at least $1/D$. This is immediate for $h=0$ and follows from $L<(h+1)m\le ghm$ for $h\ge1$. There are $\min(L,m)$ occupied cells. The distance on the accessible clock alone is $r(m-r)/(mL)$. For instance the five visits $0,3,6,9,12$ modulo 15 fill their coset exactly. The full clock still misses two thirds of its cells.

**The physical pivot.** For the four rows in the diagram the progressions have $(x_0,d,L)$ equal to $(73,1,18),(74,2,9),(78,6,3),(78,12,2)$. The perfect pivots are $1,5,0,0$. Their mean defects rise through $2/21,10/63,4/7,5/7$. At the final cut the actual twin predicate still tests the pair around zero. It takes both centres.

## PIVOT.THM002 · Exactly how much the old residue classes cancel

After a history of strikes, group the surviving centres in a finite interval by their residues modulo the product $B$ of the earlier primes. Within each surviving class the centres are a progression of step $B$. Fix a fresh odd prime $q$ and let $L>0$ count all surviving centres. Write each progression length as $h_bq+r_b$, $0\le r_b<q$. The last $r_b$ visits form an arc $A_b$ on the $q$-clock in step order $B$. The low label $b$ determines where this arc starts through the actual first centre of its class.

For distinct $x,y\bmod q$ let $n_{xy}$ count the arcs containing $x$ and missing $y$. Then
$$
 \boxed{\quad qL\bar\eta=
 \sum_b r_b(q-r_b)-2\sum_{x<y}\min(n_{xy},n_{yx}).\quad}
$$
The saving on the right vanishes exactly when every two arcs are nested. The pooled law is uniform exactly when the multiset of starts of nonempty arcs equals the multiset of their exclusive stops, each one step beyond its last point.

**Proof.** Whole turns give equal counts at every address. Write $c_x=\sum_b\mathbf1_{A_b}(x)$. Then $L(p_x-p_y)=c_x-c_y=n_{xy}-n_{yx}$. The midpoint count gives $qL\bar\eta=\sum_{x<y}|n_{xy}-n_{yx}|$. In the sum with a plus sign each arc contributes $r_b(q-r_b)$. Subtract twice the common part at each pair. A positive common part means that some arc contains $x$ alone of the pair and another contains $y$ alone. This is equivalent to failure of nesting. Finally $c_x-c_{x-B}$ counts starts at $x$ minus stops at $x$. The step $B$ generates the clock, so all these differences vanish precisely when all $c_x$ agree. $\square$

**Back to the strike budget.** In the [weighted sum over histories](#FINOGA.THM002) the factor is $L\bar\eta$ times the reference factors for the later primes. The identity computes exactly what is lost by bounding the classes separately. A uniform result at one stage contributes zero to that sum. A later cut can break the symmetry again.

## PIVOT.EX002 · A quotient can put the mirror in the wrong place

After two, three and five, the [two low labels](#STEP.LEM001) modulo 30 give
$$
 78=18+30\cdot2,\qquad 90=0+30\cdot3.
$$
Their true residual arcs modulo seven are $\{1\}$ and $\{6\}$. Bounding them separately costs $6+6=12$ in units of $qL\bar\eta$. The common part at the pair $\{1,6\}$ returns two units. Hence the combined mean is $10/(7\cdot2)=5/7$.

Suppose we kept just the two quotients $2,3$. Their mean defect would **still** be $5/7$, with the same distance from Haar. Their perfect pivot would move from zero to six. Neither would be struck by the test at $\pm1$. In fact both centres are struck. The exchange defect has a magnitude and a position. Only by putting back the low labels can we locate the defect at the physical prime test.

**The actual Legendre window at seven.** The starts $8,\ldots,47$ give centres $9,\ldots,48$. The row $x=6z$ now has $2\le z\le8$. Five removes $4$ and $6$, leaving $2,3,5,7,8$. The five remaining residues are $5,4,2,0,6$ modulo seven. Here $\eta_0=2/5$ and $\bar\eta=2/7$. Seven strikes the final centre 48 because its right endpoint is $49=7^2$. The four centres left are $12,18,30,42$. Their count exceeds the full Haar prediction of $20/7$.

[Verify the pivot profiles, carries and cancellations](#pivots-certificate).
