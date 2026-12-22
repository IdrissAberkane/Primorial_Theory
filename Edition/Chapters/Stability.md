# How much can a small error hide?

Two populations can be disjoint even though every test on four prime axes sees a difference of at most one eighth in any single cell. Even the largest cell error over all choices of up to five axes can stay at one eighth. We will first price this loss exactly on sixteen addresses. The same geometry in higher dimensions will give a restriction on [polynomial stability](#CH24.CONJ001).

The observation is a **joint cell**. Select at most $t$ primes and prescribe one residue at each. For two laws on the addresses let $b$ be their signed difference and $\epsilon_t$ the largest absolute difference seen on such a cell. On a given list of possible addresses write
$$
 A_t=\sup\frac{\mathrm{TV}}{\epsilon_t},
 \qquad \mathrm{TV}=\tfrac12\sum_x|b(x)|.
$$
Take the supremum over distinct laws, with infinite cost for a nonzero invisible difference. We may instead use any nonzero signed table of total zero. Its positive and negative parts have equal mass, so dividing each by this mass recovers two probability laws with the same ratio. The [event price formula](#DETECT.PROP006) explains why $A_t$ is also the worst cost of reconstructing an event from the available readings.

## Seven prime columns

Give the seven primes from 2 through 17 the labels $1,\ldots,7$. Regard a label as a nonzero vector of three binary digits, with addition digit by digit modulo two. For instance $1+2=3$ and $1+3=2$ in these labels. A **point** is one label. A **line** consists of two distinct labels and their sum. The seven lines are
$$
 123,\quad145,\quad167,\quad246,\quad257,\quad347,\quad356 .
$$
Here $123$ means the three separate labels $1,2,3$. Each pair belongs to just one line and each point lies on three lines. This is the Fano plane.

Use the sixteen sets consisting of the empty set, seven points, seven lines and the whole plane. Give a set the address with residue one at each prime it contains and zero elsewhere. The [primorial matrix](#TENSOR.THM001) realizes every address once in the block of length $510510$. For example, the singleton at label one has representative $255255$, odd and divisible by the other six primes. A test of this address reads only the units digits of the [primorial tensor](#TENSOR.LEM001).

### PLANE.EX001 · Which cell shows the loss?

Take the following signed weights, **per address**. The positive entries give the first population and the negative entries give the second after changing sign. Divide both by the last column.

| Experiment | Empty set | Each point | Each line | Whole plane | Mass of either sign |
| --- | ---: | ---: | ---: | ---: | ---: |
| Three axes | 8 | $-2$ | 1 | $-1$ | 15 |
| Four or five axes | 21 | $-7$ | 5 | $-7$ | 56 |

In the first experiment, observing the three points $1,2,3$ on a line leaves every cell balanced. Read $1,2,4$ instead. Now only the whole plane gives three ones. That cell has a deficit of $1/15$, and seven other cells also change by $1/15$ in absolute value. Their changes add to zero. The projected TV is $4/15$.

In the second experiment observe the four labels $4,5,6,7$ outside the line $123$. A single selected point with a one and three zeros isolates that point, since each line through it meets the four labels twice. Its weight is $-7/56$. The all-zero cell contains the empty set, three points and the line $123$, for a signed sum of $(21-21+5)/56=5/56$. The largest individual error is $1/8$, and the projected TV is $35/56$. The largest cell error, the TV of a projection and the TV of the two populations are three different measurements.

<!-- plane-lab -->

### PLANE.THM001 · Exact amplification through five axes

For the sixteen addresses above,
$$
 \boxed{A_0=A_1=A_2=\infty,\quad A_3=15,\quad A_4=A_5=8.} \tag{F1}
$$
In the last two cases the full support is below the first invisible size of [CH24.LEM001](#CH24.LEM001). At order three it is right at the boundary. The support geometry then determines whether invisibility is possible.

**Upper bounds.** Scale the readings to have absolute value at most one. Two positive answers at distinct points and a negative answer outside their line isolate the line. Three noncollinear positive answers isolate the whole plane. For a point $P$ on a line $H$ a positive answer at $P$ and a negative answer at one other point of each of the other two lines through $P$ leave exactly $P,H$. Consequently
$$
 |b(H)|,\quad |b(\mathrm{whole})|,\quad |b(P)+b(H)|\ \le1 .
$$
In particular $|b(P)|\le2$. Pair off the points with incident lines, in point order, as
$$
 123,\ 246,\ 347,\ 145,\ 257,\ 356,\ 167 .
$$
Change the sign of the table if necessary so the empty set has nonnegative weight. In the negative part, each pair contributes at most two, whether the negative contribution comes from one member or both. The whole plane contributes at most one. This proves the bound 15. With four questions one can exclude all three lines through $P$, so the point itself costs at most one. Each pair then contributes at most one, giving eight. The same argument with bound zero on the readings forces a zero table at orders three and higher.

**Attainment.** For a set $S$ of tested labels and a pattern of ones on $T\subseteq S$, sum the weights of precisely those sets $U$ with $U\cap S=T$. Take the largest absolute cell sum at each **exact** size of $S$. The two rows of the example give
$$
\begin{array}{c|rrrrrrrr}
 \#S&0&1&2&3&4&5&6&7\\ \hline
 \text{First}&0&0&0&1&3&4&6&8\\
 \text{Second}&0&1&4&7&7&7&14&21
\end{array}
$$
For a reproducible finite proof, initialize one zero accumulator for each $T\subseteq S$ and add each of the sixteen weights to the accumulator at $U\cap S$. Run over the $128$ masks $S$ and update the maximum at their respective sizes. The [integer certificate](#plane-certificate) includes all $3^7$ cells per experiment. Thus the first row is invisible through order two and attains 15 at order three. The second attains eight at orders four and five. ∎

### PLANE.COR002 · Buying the sixth and seventh answers

For the same support the exact amplifications are
$$
 A_6=17/3,\qquad A_7=9/2 .
$$
Here we permit the full seven-axis observation, or append one constant eighth axis if the convention requires $t<d$. The amplification still exceeds one because a single cell discrepancy does not add the mass of all cells with the same sign.

**Examples attaining the bounds.** In the order of the four address types in the table above, use
$$
 (-35,14,-12,21),\qquad (-2,1,-1,2).
$$
The positive masses are $119,9$. The largest absolute sums are respectively $21$ through six questions in the first case and $2$ through seven in the second.

**A finite proof of optimality.** Scale all allowed cell sums to have magnitude at most one. To bound TV it suffices to bound the absolute sum on every subset of the fifteen **nonempty** addresses. The side containing the empty address can always be replaced by its complement. For each observable cell take its indicator if it omits the empty address, otherwise that of its complement. Either has cost at most one. This gives 190 distinct nonzero indicators at order six and 191 at seven.

If two subsets are disjoint, their union costs at most the sum of their costs. If one contains the other, the difference has the same upper bound. Starting with the empty subset at cost zero, repeatedly add or subtract one observable indicator by these rules. The two operations are both symmetric difference on their indicated domains. At six questions, five steps cover 32,696 of the $2^{15}$ targets. At seven questions, four steps cover 32,254.

The remaining sets fall into respectively seven and seventeen orbits under the 168 changes of binary basis. They preserve the costs because they permute points and carry lines to lines. The [certificate](#plane-certificate) gives a small signed combination for each remaining representative. Its entries $(M,D,((C_i,a_i))_i)$ satisfy
$$
 D\mathbf1_M=\sum_i a_i\mathbf1_{C_i},\qquad
 D>0,\qquad \sum_i|a_i|\le D A ,
$$
where $A=17/3$ or $9/2$ as appropriate. The first seven bits in a mask stand for the points, then seven for the lines in the order printed above, then one for the whole plane. Bit zero is the first point. For instance the target $16511$ consists of all points and the whole plane. At order six its coefficients in the certificate have absolute sum 17 and denominator 3. Checking the identity at each address verifies the bound directly. The search for coefficients is immaterial to the proof. ∎

## From three binary digits to any fixed dimension

Fix $m\ge3$ and a prime $q$. Write $V=\mathbb F_q^m$ and call a one-dimensional vector subspace a point. Choose a different prime axis for **each** point, using the first
$$
 d=(q^m-1)/(q-1)
$$
primes. The field size $q$ describes the geometry of the labels. It does not specify the moduli of the readings. Represent every vector subspace $U\le V$ by the address of the points it contains. The sixteen addresses were the case $m=3,\ q=2$. In higher dimensions we use the terms *point* and *hyperplane* for dimensions one and $m-1$.

### PLANE.LEM001 · Subspace counts and exact inversion

Write $N_m$ for the number of addresses, $D=\binom m2$ and $J=\lfloor m^2/4\rfloor$. Define $F(W)$ as the reading which requires every point in a basis of $W$ to be present. It costs $\dim W$ positive answers. Define $F(0)$ by the empty question. Then
$$
\begin{aligned}
 F(W)&=\sum_{U\supseteq W} b(U),\\
 b(U)&=\sum_{W\supseteq U} (-1)^i q^{\binom i2} F(W),
       \qquad i=\dim W-\dim U ,\\
 \log N_m&=J\log q+O_m(1).
\end{aligned} \tag{F2}
$$

**Proof.** The number of $j$-spaces in an $h$-space is
$$
 G_q(h,j)=\prod_{i=0}^{j-1}\frac{q^h-q^i}{q^j-q^i}
    = q^{j(h-j)}(1+O_h(1/q)).
$$
Count ordered independent vectors, then divide by the number of bases of one space. Summing over $j$ gives the assertion about $N_m$. Relative to a fixed hyperplane, a $j$-space lies inside it or meets it in dimension $j-1$. Given this intersection there are $q^{h-j}$ choices outside, by normalizing the last coordinate to one and working modulo the intersection. This recurrence proves by multiplication that
$$
 \prod_{i=0}^{h-1}(1-q^i x)=\sum_{j=0}^h G_q(h,j) (-1)^j q^{\binom j2}x^j .
$$
Put $x=1$ and use the identity in the quotient of any two comparable subspaces. Substituting the first formula of (F2) into the second leaves only the term $b(U)$. This is Möbius inversion on the lattice of subspaces. For the connection between this inversion and spanning sets see [Godsil, *The Möbius Function*, §9](https://www.math.uwaterloo.ca/~cgodsil/pdfs/moebius.pdf). ∎

### PLANE.LEM002 · Charging a negative answer

Suppose a list of $s\ge1$ vectors is tested in a space of dimension $k\ge1$. The sum
$$
 \sum_{\substack{I\subseteq\{1,\ldots,s\}\\
                I\ \mathrm{spans}}}(-1)^{|I|}
 =(-1)^k w,\qquad 0\le w\le\binom{s-1}{k-1} \tag{F3}
$$
runs over sublists spanning the space. The upper bound is attained when every $k$ of the vectors are independent and $s\ge k$.

**Proof.** A zero vector cancels the sum by toggling its index. In dimension one a list without zeroes has signed sum $-1$. With fewer than $k$ vectors the sum is zero. Otherwise split on use of the last nonzero vector. Excluding it gives the same problem on $s-1$ vectors. Including it gives the negative of the sum in the quotient by that vector, of dimension $k-1$. The signs agree after extracting $(-1)^k$. Induction and Pascal's identity give the bound. For the independence example the spanning sublists are exactly those with at least $k$ members. Sum the alternating binomial coefficients to get equality. ∎

### PLANE.THM002 · The size of the hidden discrepancy

Let $q$ tend to infinity through primes, with $m\ge3$ fixed. Assume $t\to\infty$ with $2m-1\le t\le q$. If $B=\binom{t-1}{m-1}=o(\sqrt q)$, the amplification on the subspace addresses satisfies
$$
 \boxed{ A_t=(2+o(1))\frac{q^D}{B}. } \tag{F4}
$$
In particular this holds at $t=\lfloor\log_2 N_m\rfloor$. The observation order may grow with the number of sites. The upper bound allows **arbitrary** signed weights on the subspaces, even if they do not have the same weight in one dimension.

**A table that nearly attains the bound.** Set $F(0)=0$ and $F(W)=f$ for every nonzero proper subspace. At the whole space set $F(V)=f+(-1)^m c$, taking
$$
 (f,c)=
 \begin{cases}
 (1,2/B)&m\text{ odd},\\
 (1-2/(B+1),2/(B+1))&m\text{ even}.
 \end{cases}
$$
Formula (F2) produces a signed table of total zero. We check that every reading through order $t$ has absolute value at most one.

* With only positive answers the reading is $F$ at their span.
* With $s\ge1$ negative answers and no positives, expand by inclusion and exclusion over the $s$ points. The constant $f$ cancels. The empty sublist contributes a correction $-f$. The sublists spanning $V$ contribute $cw$ by (F3). Thus the result lies between $-f$ and $-f+cB=1$.
* Suppose the positive answers span a subspace of dimension $r\ge1$ and there are $s\ge1$ negatives. If $r=m$ the cell is empty. Otherwise pass to the quotient by that span. There is no correction at zero in the original space. By (F3) the magnitude is at most
$$
 c\binom{s-1}{m-r-1}
 \le c\binom{t-r-1}{m-r-1}
 \le cB\,\frac{m-1}{t-1}\le1 .
$$
Here $s\le t-r$ and the middle binomial ratio is a product of $r$ factors at most one. A residue outside the two used levels always gives an empty cell.

At the zero subspace, (F2) gives $b(0)=c q^D-f$ since the constant part cancels. This is positive for large $q$. The positive mass is at least this large. Hence $A_t\ge c q^D-f$. Since $B\to\infty$ this proves the claimed lower estimate.


**The average last difference.** Normalize the readings to have maximum absolute value one. There is no invisible nonzero table because $t\ge m$ and (F2) applies. Put
$$
 \xi_H=F(H)-F(V),\qquad \bar\xi=\frac1d\sum_H \xi_H
$$
for hyperplanes $H$. There are $d$ hyperplanes, by the subspace count. Then
$$
 |\bar\xi|\le 2/B . \tag{F5}
$$
To prove it, make two tests of $t$ negative answers each. In the first choose points in $V$ so that every $m$ are independent. In the second do the same in a hyperplane with $m-1$ in place of $m$. Use the vectors $(1,x,\ldots,x^{k-1})$ in dimension $k=m,m-1$ at $t$ distinct field elements. The Vandermonde determinant is nonzero. Average each test over all invertible linear maps of $V$. A sublist of size $j$ spans a uniform subspace of dimension $\min(j,k)$, by extending bases. In both tests the expectations for $j\le m-1$ coincide. For $j\ge m$ the two values are $F(V)$ and the mean of $F(H)$. The alternating sum of the coefficients from $j=m$ onward is $(-1)^m B$. Subtract the averaged readings, each bounded by one, to get (F5).

**From the average to the full variation.** For $U\ne V$, subtract $F(V)$ from all terms of (F2). The absolute sum over all pairs of dimensions $\dim U=r\le j=\dim W<m$ at those dimensions is at most a fixed multiple, depending only on $m$, of
$$
 q^{j(m-j)+r(j-r)+\binom{j-r}2}
   =q^{D-\binom{m-j}2-\binom r2}.
$$
Only $j=m-1$ and $r=0,1$ can contribute to order $q^D$. The first case contributes
$d q^{\binom{m-1}2}|\bar\xi|$ to the sum of absolute values, up to $O_m(q^{D-1})$ from the other terms. For $r=1$ put
$$
 h=\frac{q^{m-1}-1}{q-1},\qquad
 \xi_P=\frac1h\sum_{H\supset P}\xi_H .
$$
The corresponding absolute sum is $q^{\binom{m-2}2}h\sum_P|\xi_P|$ up to the same error. Every hyperplane contains $h$ points. Two different hyperplanes meet in $h'=(q^{m-2}-1)/(q-1)$ points. Therefore
$$
 \frac1d\sum_P(\xi_P-\bar\xi)^2
 =\frac{h-h'}{h^2}\frac1d\sum_H(\xi_H-\bar\xi)^2
 \le 4/h.
$$
This follows by expanding the square and using the zero sum of the centered hyperplane values. Cauchy bounds the mean absolute deviation by $2/\sqrt h$. Both leading prefactors, $d q^{\binom{m-1}2}$ and $dh q^{\binom{m-2}2}$, equal $q^D(1+O_m(1/q))$. Including the bounded value at $V$, then halving for TV, gives
$$
 \mathrm{TV}\le q^D\big(|\bar\xi|+O_m(q^{-1/2})\big).
$$
Use (F5) and $B=o(\sqrt q)$ to finish the proof. ∎

### PLANE.COR001 · A quadratic obstruction for cylinder stability

In [the polynomial stability question](#CH24.CONJ001), any universal exponent must satisfy
$$
 \boxed{A\ge 2.} \tag{F6}
$$
This holds even on binary levels inside distinct prime axes.

**Proof.** At $t=\lfloor\log_2 N_m\rfloor$ the signed support has size $n\le N_m<2^{t+1}$ and $t<d$ for large $q$. If the proposed bound holds, then $A_t\le C N_m^A$ because the proposed exponent is positive. Here $t$ grows like a constant times $\log q$, so $\log B=O_m(\log\log q)$. By (F2) and (F4),
$$
 A\ge\lim_{q\to\infty}\frac{\log A_t}{\log N_m}
 =\frac{\binom m2}{\lfloor m^2/4\rfloor}.
$$
Now let $m$ grow. The quotients tend to two. The argument does not give a dimension-free upper bound. Even the sufficiency of a quadratic bound is open. ∎

## The sharp constant in dimension three

### PLANE.THM003 · An exact answer for large projective planes

For $m=3$, $t\ge5$ and $q\ge16t^6$, put $d=q^2+q+1$ and $B=\binom{t-1}{2}$. Then
$$
 \boxed{A_t=\frac{2qd}{B}.} \tag{F7}
$$
In particular this applies eventually at $t=\lfloor\log_2(2d+2)\rfloor$. The field-size condition is sufficient. No claim is made that it is needed.

**Attainment.** The odd-dimensional construction in (F4) with $c=2/B$ gives weights $q^3c-1$ at zero, $-qc$ at each point, $c$ at each projective line and $1-c$ at the whole plane. Its negative mass is $qdc$ and each single positive answer has reading one.

**Upper bound.** Take any table with $\epsilon_t\le1$. Negate it if needed to ensure $\theta=\bar\xi\ge0$ in (F5). Use the nonnegative slacks
$$
 u_P=1-F(P),\qquad v_H=1-F(H),\qquad w=1-F(V).
$$
All lie in $[0,2]$. Bars denote the uniform averages over points or lines. Thus $\theta=w-\bar v$. By inversion,
$$
\begin{aligned}
 b(V)&=1-w, & b(H)&=w-v_H,\\
 b(P)&=-qw-u_P+\sum_{H\ni P}v_H,\qquad&
 b(0)&=-1+q^3\theta+ d(\bar u-\bar v)+\bar v .
\end{aligned} \tag{F8}
$$

For $t$ distinct points $T$ on a line $H$, the all-negative reading is
$$
 -1+\sum_{P\in T}u_P-(t-1)v_H.
$$
This follows by inclusion and exclusion since each subset of size at least two spans the same line. Its excess above $-1$ is nonnegative. Put
$$
 u_H^*=\frac1{q+1}\sum_{P\in H}u_P,\qquad
 s_H=t u_H^*-(t-1)v_H,\qquad s=t\bar u-(t-1)\bar v.
$$
Averaging within the line gives $s_H\ge0$, and the average of $s_H$ is $s$. In the other test in (F5), no three tested points lie on one line. The averaged reading is $-1+s+B\theta$. Hence
$$
 s\ge0,\qquad 0\le\theta\le (2-s)/B. \tag{F9}
$$
We now show that variation lost by a positive $s$ pays for every possible gain from uneven signs.

**Away from equality.** The incidence calculation in (F5), or a direct expansion using the one intersection of any two lines, gives
$$
 \sum_P\left|\sum_{H\ni P}(v_H-\bar v)\right|\le 2d\sqrt q .
$$
Indeed the sum of squares is $q\sum_H(v_H-\bar v)^2$. Substituting in (F8) and using the triangle inequality gives
$$
 \mathrm{TV}\le qd\theta+6d\sqrt q.
$$
Here $|b(0)|\le q^3\theta+2d+1$, the absolute point sum is at most $qd\theta+2d+2d\sqrt q$, the line sum at most $2d$ and $|b(V)|\le1$. This proves (F7) as an upper bound whenever $\theta\le 1/B$ or $s\ge(t-1)/(2B)$. In the first case use $\sqrt q\ge6B$, in the second use $\sqrt q\ge12B^2/(t-1)$ and (F9). Both hold by the size hypothesis.

**Near equality.** Assume $\theta>1/B$ and $s<(t-1)/(2B)$. Then $b(0)>0$ by (F8). All point weights are negative. To check this, sum $v_H\le t u_H^*/(t-1)$ through $P$ and use
$$
 \sum_{H\ni P}u_H^*=\frac{q u_P+d\bar u}{q+1}.
$$
Every other point occurs exactly once. Substitution gives
$$
 b(P)\le -q\theta+\frac{qs}{t-1}
  +\left(\frac{t q}{(t-1)(q+1)}-1\right)u_P
  +\frac{t\bar u}{(t-1)(q+1)}
 < -q/(2B)+4<0 .
$$
To bound the cost of lines with the wrong sign, average the nonnegative excess of the collinear reading over $t$-sets containing one prescribed $P\in H$. This gives
$$
 0\le s_H+\frac{q+1-t}{q}(u_P-u_H^*).
$$
Thus the average of $(u_H^*-u_P)_+$ on $H$ is at most $2s_H$, and the mean of $|u_H^*-u_P|$ there is at most $4s_H$. Average over $H$ and draw two points independently on the chosen line. Their expected absolute difference in $u$ is at most $8s$. Conditioned on being distinct they are uniform over all ordered distinct points. This conditioning costs at most a factor two. Jensen's inequality, now averaging over a second point, gives $\mathbb E_P|u_P-\bar u|\le16s$. Hence
$$
 \mathbb E_H (v_H-w)_+
 \le \mathbb E_H |v_H-\bar v|
 \le \frac{16t+2}{t-1}s\le 21s ,
$$
using $v_H=(t u_H^*-s_H)/(t-1)$ and $\mathbb E_H|s_H-s|\le2s$.

Sum the negative weights in (F8). The negative part at the whole plane is at most $\bar v$ since $\theta\le1$. The points contribute exactly $qd\theta+d(\bar u-\bar v)$ and $\bar u-\bar v=(s-\bar v)/t$. Therefore
$$
 \mathrm{TV}\le qd\theta+22ds
 \le 2qd/B+ds(22-q/B)\le2qd/B .
$$
This proves (F7). ∎

The amplification here comes from the many ways a point can meet a line. Each answer has small signed mass even when all point weights have one sign and all line weights the other. The [stability chart](#chart-stability) asks how large this effect can be when the set of addresses is unrestricted.
