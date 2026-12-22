# Can a short list of directions collect the peaks?

An integer $r$ specifies one residue at every prime. Its size bounds how many times the same centre can contribute to that direction. We will allow a list of integers, a choice made separately at every prime and even a set of primes where there is no restriction at all.

Use the [late physical clocks](#READ.LEM001). In this chapter assume the [population bound](#PART.THM001)
$$
 \liminf UL^4/(X\ell)\ge p_0>0
$$
on the sequence being studied. This already implies that the physical test finishes without crossing and $U=T_z$ eventually. The question is whether a small collection of directions can account for the sum of the peaks on such a population. For a conclusion **without** this extra assumption see [the fixed-origin height bound](#TERM.COR002).

## HEIGHT.LEM001 · Two restrictions on the same list of degrees

Consider a nonnegative function $a$ on the positive half-line with
$$
 \int a^2\le2B,\qquad \int (a-t)_+^2\le2E ,
 \qquad B,E,t\ge0 .
$$
Weight position $u$ by $h(u)=1/\max(1,u)$. The largest possible $\int ha$ is
$$
 \boxed{\quad J(B,E,t)=\inf_{b>0}
 \left(\frac B b+b-\frac{(b\sqrt{F(t/b)}-\sqrt E)_+^2}{b}\right)\quad}
$$
where $F(0)=1$, $F(y)=1-y+y\log y$ for $0<y<1$, and $F(y)=0$ for $y\ge1$. The first restriction prices the whole list. The second prices only the part above height $t$.

**Proof.** For $s\ge0$ maximize separately at each position. Completing the square gives
$$
 ha-\frac{a^2+s(a-t)_+^2}{2b}
 \le\frac b2\left(h^2-\frac{s}{1+s}(h-t/b)_+^2\right).
$$
Equality occurs at $\min(bh,t)+(bh-t)_+/(1+s)$. Now $\int h^2=2$ and $\int(h-y)_+^2=2F(y)$. For $0<y<1$ the second integral has contributions $(1-y)^2$ from $u\le1$ and $1-y^2+2y\log y$ from $1<u<1/y$. Hence
$$
 \int ha\le\frac{B+sE}b+b-\frac{s}{1+s}bF(t/b).
$$
Minimize in $s$. For $E>0$ take $s=(b\sqrt{F(t/b)/E}-1)_+$. For $E=0$ let $s$ increase to infinity. This gives the proposed upper bound for every $b$.

For attainment the case $B=0$ is immediate. At $t=0$ the two restrictions reduce to one and $a=\sqrt{\min(B,E)}h$ attains the upper bound, using $b=\sqrt B$ or $b\to\infty$ as appropriate. For $B,t>0$ the unrestricted optimizer $\sqrt B\,h$ works if $E\ge B F(t/\sqrt B)$.

Otherwise $t<\sqrt B$. For $b\ge\sqrt B$ set
$$
 \rho=\frac{\sqrt E}{b\sqrt{F(t/b)}},\qquad
 a_b=\min(bh,t)+\rho(bh-t)_+ .
$$
Here $0\le\rho<1$ and the second restriction is an equality. The integral of $a_b^2$ is continuous in $b$, by domination on each compact interval by a constant times $h^2$. At $\sqrt B$ it is at most $2B$. It tends to infinity since $\int\min(bh,t)^2=2bt$. Choose a value with equality in both restrictions. If $E>0$ the choice $s=1/\rho-1$ gives pointwise equality and minimizes the upper bound in $s$. If $E=0$ take $b=B/t$ and integrate directly. ∎

In particular
$$
 J(B,0,t)=
 \begin{cases}
 0 & t=0,\\
 t(2+\log(B/t^2)) & 0<t<\sqrt B,\\
 2\sqrt B & t\ge\sqrt B .
 \end{cases}
$$
This optimum uses just the two integral restrictions. Arithmetic imposes further conditions on the list.

## HEIGHT.THM001 · An exceptional set of prime tests

At every chosen late prime $q\in\mathcal Q$ read one phase and select any subset $B_q$ of its paired incidences **before** the test. Write $S=\sum_q\# B_q/R_q$. The same bounds hold if we reduce any of these charges.

Let $\mathcal E\subseteq\mathcal Q$ be a set of exceptions. For the [ordered two-prime weight](#PART.LEM002) use
$$
 B\ge (512C_2/p_0)\limsup K(\mathcal Q),\qquad
 E\ge (512C_2/p_0)\limsup K(\mathcal E).
$$
A nonzero integer polynomial $P(v)=\sum_j c_jv^j$, allowed to depend on $z$, is required to satisfy
$$
 q\mid P(v)\quad (v\in B_q,\ q\notin\mathcal E),\qquad
 \limsup\frac{\log\mathcal H_X(P)}{l^2}\le t<\infty ,
 \qquad\mathcal H_X(P)=\sum_j |c_j| X^j .
$$
Then
$$
 \boxed{\limsup S/l\le J(B,E,t).}
$$

**Proof.** First fix $\beta<\theta<1$. The selected incidences at $q\le z^\theta$ have squared degrees summing to $O_\theta(H/l^2)$. Indeed in the [intersection proof](#PART.LEM002) each of the four progressions for two distinct primes has length $\gg z^{2-2\theta}$, and $1+\log(z/q)+\log(z/r)\gg_\theta l$. Sum the reciprocal factors and include the diagonal. By [reverse exit order](#PART.LEM001) their price is $O_\theta(\sqrt{H/(Ul^2)})=O_\theta(l/\sqrt\ell)=o(l)$.

A nonzero degree-$d$ polynomial has at most $d$ integer roots, and $\mathcal H_X(P)\ge X^d$ gives $d=O(l)$. Each root costs at most $O(l^{-2})$ by [the individual root estimate](#TERM.THM004). Discard these sites. At every remaining site $v$, the product of its distinct selected nonexceptional primes divides the nonzero integer $P(v)$ of absolute size at most $\mathcal H_X(P)$. Each such prime now exceeds $z^\theta$. For any fixed $t'>t/\theta$, eventually at most $t'l$ of them can occur at one site.

Keep the original ranks. On $((j-1)/U,j/U]$ put $a(u)=n_j/l$ with $n_j$ the number of remaining incidences at rank $j$. Fill removed sites and all later ranks with zero. The exceptional multiplicity at this site is at least $(n_j-t'l)_+$. Consequently
$$
 S/l\le\int ha+o(1),\qquad
 \int a^2\le2B+o(1),\qquad
 \int(a-t')_+^2\le2E+o(1).
$$
The first bound uses $1/\max(j,U)$ per hit. For the others apply [the two-prime estimate](#PART.LEM002) to the whole selection and to the exceptions separately. The common scaling factor is $384C_2 H\ell/(Ul^4)\le 1024C_2/p_0+o(1)$. Apply the integrated inequality in [the lemma](#HEIGHT.LEM001) with $b,s$ fixed. Take the upper limit first, then let $t'$ decrease to $t/\theta$ and $\theta$ increase to one. Optimize in $s,b$ last. ∎

When the polynomial covers **all** selected incidences and $S/l\ge c-o(1)$ for $c>0$, the inverse form gives a stronger support test. Write $A=512C_2/p_0$. For $t>0$,
$$
 \liminf K(\mathcal Q)\ge
 \begin{cases}
 c^2/(4A)&c\le2t,\\
 (t^2/A)\exp(c/t-2)&c>2t .
 \end{cases}
$$
Apply the zero-exception formula on a subsequence realizing the lower limit. At $t=0$ such a price is impossible. The right side can replace $\kappa$ in the [prime count](#PART.COR001) for this selection since $K(\mathcal Q)\le\sum_{q\in\mathcal Q}\pi_q+o(1)$.

## HEIGHT.EX001 · Below a quarter even with exceptions

Suppose $p_0\ge31250 C_2$, $\limsup K(\mathcal E)\le1/16$ and $t\le8/125$. Put $a=16/125$ and take $B=a^2$, $E=a^2/16$, $b=4a/3$. Since $e>8/3$ by the first five terms of its series,
$$
 F(t/b)\ge F(3/8)=5/8-(3/8)\log(8/3)>1/4 .
$$
Thus the upper bound is strictly below
$$
 a(3/4+4/3-25/192)=(125/64)a=1/4 .
$$
The unrestricted estimate $2a$ exceeds one quarter. Combining the two restrictions at the same ranks matters.

To transfer this to $\limsup\Xi_z/l<1/4$ one can take every paired hit at one paired maximizing phase per late prime, since the signed maximum is at most the paired one. One can also select the $e_q$ extra places just after each test as in [the departure formula](#TERM.LEM001), because $\log(R/U)=O(\log l)$. A bound on selected *terminal* places alone controls just that selection. The example verifies the implication, leaving its hypotheses unproved on an unbounded sequence.

## HEIGHT.COR001 · Directions that change at every prime

Let $G$ be a nonzero polynomial with integer coefficients, with $\log\mathcal H_{X+1}(G)=o(l^2)$. Outside an exceptional set with $K(\mathcal E)=o(1)$ require the chosen residue $a_q$ to satisfy $G(a_q)\equiv0\bmod q$. The choices can depend on all the histograms. Both the signed and the clipped totals are $o(l)$, uniformly for the given bounds.

**Proof.** Take every pretest centre at the chosen residue. For $q\notin\mathcal E$ the polynomial $P(v)=G(v-1)G(v+1)$ vanishes modulo $q$ there. Expansion and the triangle inequality give $\mathcal H_X(P)\le\mathcal H_{X+1}(G)^2$. Apply [the height theorem](#HEIGHT.THM001) with $t=E=0$. Each clipped reading is bounded by the paired price. The negative part of the signed readings costs at most $2\sum_q\max_a p_q(a)=O(1)$ on the late clocks, and the [early absolute sum](#STOP.LEM001) is bounded. ∎

For a list of integers $r_j$ use $G(t)=\prod_j(t-r_j)$. It suffices that $\sum_j\log(1+X+|r_j|)=o(l^2)$. This allows $o(l)$ directions of polynomial size in $z$, used in any order and with any number of switches. A single direction has the more precise allowance $t=2\limsup\log(1+|r|)/l^2$ in the height theorem. In the zero-exception case $t=1/64$ gives a strict quarter for that selection when $p_0>2^{21}e^{-14}C_2$ by the explicit formula.

For [the disjoint block test](#SHIFT.THM001) assume an available partition of the tested list into $o(l)$ consecutive blocks with a common nonempty finite set of directions of absolute value at most a fixed power of $z$. Choose one maximizing direction for each block. Their combined reading is $o(l)$. The sum of block minima of loss is therefore $\Xi_z+o(l)$. The optimal disjoint price is at least this much and at most $\Xi_z+O(1)$ by testing any single direction and using the negative-part estimate. This uses the unrounded price. The preceding polynomial estimate also permits repeated switches among the chosen directions.

## HEIGHT.EX002 · A mirror of 3,072 choices

Consider
$$
 G(t)=(t^2-2)(t^2-3)(t^2-6).
$$
There is no rational root. Yet each prime above three has a root. If 2 and 3 are both nonsquares their product is a square, since the squares form a subgroup of index two. On the [ten clocks at 43](#SHIFT.EX001) there are two roots at each prime except 23, where there are six. There are $6\cdot2^9=3072$ choices of one root per prime.

Take a uniform word $T$ of these roots. Negation acts on every clock. The pair of scores at $T,-T$ is exchangeable for either score, by the involution. This does not force the scores at one word and its mirror to agree. The [finite calculation](#direction-certificate) finds a largest absolute signed difference of about $0.238180$. The best signed score is about $0.133276$ and the best clipped score about $0.137127$, against a sum of unrestricted peaks about $0.334472$.

For a second experiment bias words by the total price they miss. Write $Y(T)$ for the chosen score and $L_0=\Xi_z-\mathbb E Y(T)>0$. The variation defect under negation of the new word law is exactly
$$
 \frac{\mathbb E|Y(T)-Y(-T)|}{2L_0},
$$
by subtracting the two densities with respect to the uniform word. It is about $0.11529$ for signed scores and $0.08253$ after clipping. More generally, under [the direction hypothesis](#HEIGHT.COR001) if $\Xi_z\ge cl$ for fixed $c>0$, the missed-price density on **any** nonempty product of permitted choices tends uniformly to one. Thus every permutation of that product has vanishing defect. This conclusion and [the Haar estimate without a population assumption](#READ.THM001) concern different laws.

## Discrepancy blowout chart for arithmetic height

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [Two restrictions](#chart-height-budget) | Positive half-line | Reverse ranks | Integral | Two square budgets | Optimum $J(B,E,t)$ |
| [Exceptional primes](#chart-height-full) | Pretest centres | Large stopped population | $l$ | Common polynomial elsewhere | Upper bound $J$ |
| [Required support](#chart-height-inverse) | No exceptions | Same | Two-prime weight | Price at least $cl$ | Stronger lower bound if $c>2t$ |
| [Quarter](#chart-height-quarter) | Complete extra selection | Stated population | $l$ | Exceptional weight at most $1/16$ | Strictly below $1/4$ at $t\le8/125$ |
| [Changing roots](#chart-height-select) | Any adaptive choices | One small polynomial | $l$ | Negligible exceptional weight | Both readings vanish after scaling |
| [Consecutive blocks](#chart-height-blocks) | Available partition | Unrounded price | Disjoint loss | $o(l)$ polynomial-size directions | $\Xi_z+o(l)$ |
| [Root mirror](#chart-height-mirror) | 3,072 words | Negation | Variation | Bias by missed price | Different defects for signed and clipped readings |
