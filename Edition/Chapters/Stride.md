# When does a forward progression erase an old bias?

Modulo 24, take four equally likely starts $0,6,12,18$. From each start add $0,2$ or $4$ with equal probability. Every even residue appears exactly once. Within **each occupied residue modulo four**, all six possible quotients occur. Half of the original 24 cells remain empty. A test of the quotient after reading the low digits and a test of the whole wheel give different answers.

### STEP.LEM001 · Which starts enter an observed row? {#STEP.LEM001}

Fix $Q=BD$ with positive integer factors. The [division path](#TENSOR.LEM001) of product $B$ gives a low label $r=[Y]_B$ and a quotient $z=\lfloor [Y]_Q/B\rfloor$ modulo $D$, where $[\,\cdot\,]_m$ denotes a least nonnegative remainder. The pair represents the cell $r+Bz$. This includes repeated primes along the path. On a squarefree wheel, given the low label, the quotient also labels the complementary CRT coordinates bijectively since $B$ is a unit modulo $D$.

Let $X$ have **any** starting law $\mu$ on the $Q$ cells and put
$$
 Y=[X+dJ]_Q,\qquad J\ \text{uniform on }\{0,\ldots,L-1\}
 \ \text{independently of }X,
$$
where $d$ is an integer and $L\ge1$ an integer. A previously observed label may be fixed first if $J$ is still uniform and independent of $X$ under that conditioning. Write $\nu$ for the law of $Y$. Put $t=\gcd(d,B)$ and $b=B/t$.

For a prescribed output row $r$, a start $x$ contributes nothing if $t\nmid r-x$. Otherwise take the unique $j_x$ in $[0,b)$ solving
$$
 (d/t)j_x\equiv (r-x)/t \pmod b.
$$
This includes $j_x=0$ at $b=1$. Put $k_x=\max(0,1+\lfloor(L-1-j_x)/b\rfloor)$, with $k_x=0$ for the incompatible starts. Then
$$
 p_r=\Pr([Y]_B=r)=\frac{1}{L}\sum_x k_x\mu(x).
$$
If $p_r>0$, mix the following progressions over $x$ of positive contribution with weights $k_x\mu(x)/(Lp_r)$, giving equal mass to all visits within a progression.
$$
 \frac{x+dj_x-r}{B}+\frac{d}{t}i\pmod D,\qquad 0\le i<k_x .
$$
The result is the exact conditional law of $z$. If $p_r=0$ there is no conditional law.

**Proof.** The [congruence test](#CH01.PROP001) gives indices $j_x+bi$ in the sampling interval. Remove $r$, divide by $B$ and reduce modulo $D$. Each pair $(x,j)$ has mass $\mu(x)/L$, which gives the displayed weights. ∎

For example take $Q=6$, $B=2$, $d=1$, $L=3$, and equiprobable starts $0,1$. Given an even final residue, start zero has weight $2/3$ and gives quotients $0,1$. Start one has weight $1/3$ and gives only quotient 1. The conditional histogram is $(1,2,0)/3$. Filtering the **starts** to be even before moving would instead leave the single start zero.

### STEP.THM001 · An exact test for erasure at every occupied row {#STEP.THM001}

For $v\mid Q$ let $P_v$ replace the value of a vector $f$ at $x$ by its average on the class $x\bmod v$. Thus $P_1\mu$ is uniform and $P_Q$ is the identity $I$. Use $\lVert f\rVert_{\mathrm{TV}}=\tfrac12\sum_x\lvert f(x)\rvert$ for signed differences. Write
$$
 g=\gcd(Q,d),\qquad T=Q/g,\qquad h=\gcd(T,L),\qquad
 m=gh=\gcd(Q,Ld),\qquad n=Q/m .
$$
The averaging operator is $A=L^{-1}\sum_{j=0}^{L-1}S^j$, where $(Sf)(x)=f(x-d)$, so $\nu=A\mu$. The following three conditions are equivalent.

**Observed condition.** In every occupied output row the conditional law of $z$ is uniform on the $D$ cells.

**Initial discrepancies.** Both of the following must vanish.
$$
 C=(I-P_B)P_g\mu=0,\qquad Z=(I-P_B)(I-P_m)\mu=0.
$$

**Initial masses.** The law satisfies both of the following equations.
$$
 P_g\mu=P_t\mu,\qquad
 \mu=P_B\mu+P_m\mu-P_{\gcd(B,m)}\mu.
$$

For a test of **full** uniformity take $B=1$. Exactly the laws constant on classes modulo $m$ and giving mass $1/g$ to every class modulo $g$ pass. A complete turn erases all variation inside those classes. If $\gcd(T,L)=1$, full uniformity is possible only from a uniform start. The formula includes $d=0$ and $Q=1$.

**Proof.** All $P_v$ commute with translation, with $P_vP_w=P_{\gcd(v,w)}$. Indeed adding independent uniform multiples of $v$ and $w$ modulo $Q$ gives every multiple of their gcd equally often by constant fibre size of the addition map. In particular $\gcd(B,g)=t$. The first condition is $\nu=P_B\nu$, including the rows with zero mass. To compute the kernel of $A$ use
$$
 L(I-S)A=I-S^L,\qquad P_g A=P_g,\qquad A P_m=P_g .
$$
The first identity telescopes. The second uses preservation of the classes modulo $g$. On a vector constant modulo $m$, translation by $d$ cycles through $h$ classes modulo $m$ at fixed residue modulo $g$, and $h\mid L$. This proves the third. Consequently $Af=0$ forces invariance under translation by $Ld$, or $f=P_m f$, and $P_g f=0$. These conditions also suffice. Apply this criterion to $f=(I-P_B)\mu$ and expand the projections. ∎

The distance relevant to the row test is
$$
 E_B=\lVert \nu-P_B\nu\rVert_{\mathrm{TV}}
 =\sum_{r:p_r>0}p_r\,\operatorname{TV}(\mathcal L(z\mid r),U_D)
 =\lVert C+AZ\rVert_{\mathrm{TV}}\ \ge\ \lVert C\rVert_{\mathrm{TV}}.
$$
Here $U_D$ is the uniform quotient law. Grouping by rows gives the first equality of distances. The kernel identities give the second, and averaging by $P_g$ contracts the norm and leaves just $C$. A void of $v_r$ quotient cells in each occupied row costs at least $\sum_r p_r v_r/D$ in $E_B$, by testing exactly those empty cells. No lower bound on $p_r$ was needed.

**Three different outcomes.** With $Q=12,d=2,L=3$ we have $g=2$, $m=6$. Uniform starts on $\{0,1,6,7\}$ fill the twelve cells once, though each individual start sees only three. Uniform starts on $\{0,1,2,3\}$ still balance both parities but miss the four cells $8,9,10,11$. Uniform starts on $\{0,6\}$ fill just the even cells, hence $E_1=1/2$ and $E_2=0$. Conversely a uniform *pooled quotient* can conceal a void in every row. At $Q=6,B=2,d=2,L=1$ the three starts $0,3,4$ give quotients $0,1,2$ but neither row has all three.

Freshness matters even with uniform marginals. At $Q=6,d=2,L=3$, let $J$ be uniform and let $V$ be independently uniform on $\{0,1\}$. Set $X=[V-2J]_6$. Then $X$ is uniform, yet $Y=V$ and four cells are empty.

### STEP.COR001 · A low label fixed before the move {#STEP.COR001}

Suppose $X=a+BW$ with $0\le a<B$ fixed. The following test concerns **all occupied final rows**.

* If $b\nmid L$, all occupied rows pass together exactly when $W$ was already uniform on the $D$ quotients.
* If $b\mid L$, all occupied rows pass together exactly when the law of $W$ is constant on classes modulo $m/B$ and assigns equal total mass to the classes modulo $g/t$.

**Proof.** For a given row $j_x$ is now independent of the quotient $W$. Every positive-length row therefore tests the law of $W$ followed by a fixed translation and $k$ terms of stride $d/t$ on the $D$-wheel. The $b$ possible index residues lead to distinct rows. For $L<b$ the occupied rows have $k=1$. For $L>b$ with $b\nmid L$, both positive lengths $k=\lfloor L/b\rfloor$ and $k+1$ occur. If both averages are uniform, subtract the unnormalized length-$k$ sum from the length-$(k+1)$ sum after undoing the two fixed translations. The remaining translate of $W$ is uniform. Uniform input always suffices.

When $b\mid L$, all $b$ rows have $k=L/b$. Now $\gcd(d/t,D)=g/t$ because $d/t$ is coprime to $b$. The reduced period is $T/b$ and $\gcd(T/b,L/b)=h/b$. Apply [the full uniformity test](#STEP.THM001) on the quotient wheel. ∎

At $Q=12,B=3,d=1,L=4$ and equal starts $0,6$, row zero sees the four quotients once each. Rows one and two each miss two quotients. Only testing the longer row would hide the defect $E_B=1/4$.

### STEP.THM002 · Sharp forward and reverse bounds for the surviving discrepancy {#STEP.THM002}

The part of the output discrepancy beyond its invariant component is $AZ=(I-P_B)\nu-C$. The following prices hold on the entire space $P_m f=0$, so apply in particular to $Z$. If $n=1$, this space consists only of zero. For $n>1$ put $s=\min([L]_T,[-L]_T)$ and
$$
 K=\begin{cases}
 L\min(u,n-u), & h=1,\quad 1\le u<n,\quad Lu\equiv1\bmod n,\\
 \displaystyle\frac{2L}{n}\left\lfloor n^2/4\right\rfloor,& h>1 .
 \end{cases}
$$
Then
$$
 \boxed{\quad K^{-1}\lVert f\rVert_{\mathrm{TV}}
 \ \le\ \lVert Af\rVert_{\mathrm{TV}}
 \ \le\ (s/L)\lVert f\rVert_{\mathrm{TV}}.\quad}
$$
Both constants are sharp, even for small perturbations of a uniform law in the full test $B=1$ with $C=0$. No sharpness for a prescribed nontrivial $B$ is required. For $n>1$ the row test obeys
$$
 \max\{\lVert C\rVert_{\mathrm{TV}},\ \lVert Z\rVert_{\mathrm{TV}}/K-\lVert C\rVert_{\mathrm{TV}}\}
 \le E_B\le\lVert C\rVert_{\mathrm{TV}}+(s/L)\lVert Z\rVert_{\mathrm{TV}}.
$$
Thus the reverse bound prices a discrepancy which cannot be erased, even when it is attenuated.

**Proof.** Work in stride order on one orbit of length $T$. Translation $S$ shifts the index by one and $P_m$ averages indices equal modulo $h$. A vector in the kernel of $P_m$ splits into positive multiples of differences of two point masses on a common class modulo $h$. Pair positive with negative mass class by class. The sum of the coefficients equals the TV norm. This works independently on every orbit.

For the upper bound, two image columns cancel over all complete turns. The remaining arcs of length $[L]_T$ differ by at most $s$ sites on either side, as in the [orbit TV bound](#BOUND.PROP002). Displacing one start by $[L]_T$ attains this bound and preserves its class modulo $h$.

For the reverse bound, $A$ maps $\ker P_m$ into itself, and the [kernel test](#STEP.THM001) makes this restriction injective, hence bijective. Apply the same decomposition to the output vector. Up to translation every pair in the output is
$$
 y=\delta_0-\delta_{jL},\qquad 1\le j<n ,
$$
since $L$ generates the multiples of $h$ on the $T$-cycle. Put $w=\sum_{i=0}^{j-1}\delta_{iL}$. The unique preimage of $y$ in the restricted space is
$$
 f=L(I-S)(I-P_m)w .
$$
Indeed $Af=(I-S^L)(I-P_m)w=y$ by telescoping and $P_m y=0$.

For $h>1$, $(I-P_m)w$ has $j$ entries $1-j/n$ and $n-j$ entries $-j/n$ on a single class. Its unit translate has disjoint support, so $\lVert f\rVert_{\mathrm{TV}}=2Lj(n-j)/n$. For $h=1$, $I-S$ kills the constant average. In the ordering by multiples of $L$, the support of $w$ is a length-$j$ arc and $S$ translates it by $u$. Its loss on one side is
$$
 j-(j-u)_+-(j+u-n)_+=\min(j,n-j,u,n-u).
$$
Multiply by $L$ and maximize in $j$. These calculations give exactly $K$ because a single output pair realizes each candidate. Both extremizers can be scaled down and added to uniform starting mass, since $P_m f=0$ implies $P_g f=0$. The stated bounds for $E_B$ follow by the triangle inequality and projection onto the invariant component. ∎

For $Q=12,d=2,L=4$, one orbit has $T=6$, $h=2$, $n=3$. The forward factor is $1/2$, and the reverse price is $16/3$. In stride order the input $4(I-S)(\delta_0-(\delta_0+\delta_2+\delta_4)/3)$ gives exactly $\delta_0-\delta_4$ at the output.

### STEP.COR003 · Inverting the measured row discrepancy directly {#STEP.COR003}

One can bound the surviving bias without first measuring the invariant part separately. For $n>1$,
$$
 \boxed{\quad\lVert Z\rVert_{\mathrm{TV}}\le K_* E_B,\qquad
 K_*=\begin{cases}
  2Lu(n-u)/n,& h=1,\ g>1,\\
  K,&\text{otherwise}.
 \end{cases}\quad}
$$
This constant is sharp when $B=1$. In particular for $h>1$ even a large invariant component cannot improve the inverse price by cancellation.

**Proof.** Write $e=(I-P_B)\nu=C+AZ$. Since $SC=C$, telescoping gives $L(I-S)e=(I-S^L)Z$. On a stride orbit set
$$
 a_i=\frac{n-1-2i}{2n},\qquad R=\sum_{i=0}^{n-1}a_i S^{iL}.
$$
The cyclic differences $a_i-a_{i-1}$ are $-1/n$ except for $1-1/n$ at zero. Thus $R(I-S^L)=I-P_m$, since the $n$ translates by multiples of $Ld$ go through a whole class modulo $m$. It follows that $Z=L(I-S)Re$.

Bound the norm of this operator by the largest sum of absolute entries down a column, by the triangle inequality. If $h>1$, the two translated lists of coefficients have disjoint support. Each column has absolute sum $2L\sum_i\lvert a_i\rvert=2L\lfloor n^2/4\rfloor/n$ by summing the arithmetic progression on either side of zero. If $h=1$, the two lists differ by a cyclic shift of $u$ entries. The absolute differences are $1-u/n$ on $u$ entries and $u/n$ on the rest, giving $2Lu(n-u)/n$ after scaling. When $g=1$ the invariant discrepancy vanishes, so use [the sharper pair bound](#STEP.THM002) directly.

Sharpness at $B=1$ follows from the same pair bound except when $h=1$ and $g>1$. In that case $m=g$ and the [kernel criterion](#STEP.THM001) makes $A$ invertible on the full wheel. Take $e$ a small multiple of the difference of two point masses on **different** orbits. Their inverse columns above have disjoint supports, giving equality. Since $A$ preserves sums, $U_Q+A^{-1}e$ has mass one. It is positive for sufficiently small perturbations. ∎

### STEP.THM003 · All integral ways to pass the conditional test {#STEP.THM003}

Give each of $N\ge1$ labelled starts one vote at each of its $L$ steps, keeping repetitions. The conditional test passes if and only if the multiset of starts splits into packets of the following two forms.

* **One low row.** Take all $D$ starts in a single class $a\bmod B$, once each.
* **One class modulo $t$.** Choose $s\bmod t$. For each of the $g/t$ residues modulo $g$ above $s$, choose **one** refining class modulo $m$ and take all $n$ starts in it. The choices in distinct residues are independent. This packet costs $W_0=ng/t=Q/(ht)$ starts.

The first packet contributes to **each cell** of row $r$ the count
$$
 w_a(r)=\#\{0\le j<L:a+dj\equiv r\bmod B\}.
$$
The second contributes $(L/h)\mathbf 1_{r\equiv s\bmod t}$ to each such cell. Consequently the realizable vectors of common counts per cell in the rows are precisely the nonzero sums of these two kinds of vectors with nonnegative integer coefficients.

**Proof.** Translation takes a whole low row bijectively to another such row. For the second packet, the starts are constant on classes modulo $m$. Under $A$ the [projection identity](#STEP.THM001) replaces them by their averages modulo $g$. Each selected $g$-class has one of its $h$ refinements filled, so multiplying by $L$ gives the asserted count.

For necessity let $F(x)$ count starts at $x$. The erasure criterion applied to $F/N$ says $F$ is the sum of a function of $x\bmod B$ and one of $x\bmod m$, with $P_g F=P_t F$. These functions need not initially be nonnegative or integral. Remove from each low row its minimum multiplicity, in whole packets of the first form. The remainder $H$ is a nonnegative integer function of $x\bmod m$ alone. Indeed, writing $F(x)=u([x]_B)+v([x]_m)$, the minimum on row $a$ is
$$
 u(a)+\min_{c\equiv a\bmod \gcd(B,m)}v(c),
$$
where $c$ runs over residues modulo $m$. This follows from the simultaneous congruence criterion and $\operatorname{lcm}(B,m)\mid Q$. The subtracted minimum of $v$ depends only on the common residue, proving the assertion about $H$.

Each whole low row has $P_g F_{\mathrm{row}}=P_t F_{\mathrm{row}}$ by averaging over the two subgroups. Hence $P_gH=P_tH$. Above a fixed $s\bmod t$, every class modulo $g$ therefore has the same sum of its $h$ refining multiplicities. List the chosen refinements with repetition for each such class. The lists have a common length. Reading their first entries together, then their second entries, and so on, produces exactly packets of the second form. ∎

### STEP.COR002 · Three sharp budgets for the number of starts {#STEP.COR002}

With arbitrary placement and equal votes, the feasible $N$ for conditional uniformity are exactly
$$
 N=iD+jW_0,\qquad i,j\in\mathbb Z_{\ge0},\quad i+j>0.
$$
The least number giving conditional uniformity **and occupying every row** is
$$
 t\min\left(W_0,\ D\left\lceil\frac{b}{L}\right\rceil\right).
$$
Full uniformity, which also prescribes equal weights across rows, is feasible exactly for positive multiples of $Q/h$.

**Proof.** The first assertion is the [packet decomposition](#STEP.THM003). Each packet stays in a single class modulo $t$. To occupy its $b$ low rows one packet of the second form suffices. Without one, at least $\lceil b/L\rceil$ packets of the first form are needed. They suffice by placing their initial rows at $s,s+dL,s+2dL,\ldots\bmod B$, since the step $d$ cycles through exactly those $b$ rows. Sum the independent minima over the $t$ classes. For full uniformity apply the first assertion at $B=1$, where the two packet sizes are $Q$ and $Q/h$. ∎

**Why the count of visits alone is insufficient.** In the opening example $Q=24,B=4,d=2,L=3$ the packet sizes are $6,4$. Two starts give six visits, enough for a whole quotient row by cardinality, but cannot pass. In fact **the least $E_B$ is $4/9$** for two starts. Each start splits $2+1$ visits between two rows. If $a_r$ visits reach row $r$, then $a_r\le4$ and $\sum_r a_r=6$. At least $6-a_r$ cells there are empty. Thus
$$
 E_B\ge 1-\frac{\sum_r a_r^2}{36}
 \ge 1-\frac{4^2+2^2}{36}=\frac49 .
$$
Concentrating counts up to the cap maximizes the sum of squares. Starts $0,12$ attain the bound since their $4+2$ visits are all distinct. Four starts pass on the occupied rows, and eight suffice for full uniformity by adjoining the starts $1,7,13,19$.

At $Q=35,B=7,d=5,L=3$, a single low row of five starts passes on three rows. Taking all starts in the three initial rows $0,1,2$ gives the minimum of fifteen for occupying all seven rows and passing. The contributions per cell are two on two rows and one elsewhere. Full uniformity needs thirty-five starts because $h=1$.

### STEP.PROP001 · Least possible loss under a fixed initial label {#STEP.PROP001}

Place $N\ge1$ equal starts freely inside one prescribed low row $a\bmod B$, with repetition. Even when exact erasure fails, one placement minimizes $E_B$ for **every** $L\ge1$ at the same time. It also minimizes the number of unvisited cells in occupied rows.

Let $G=g/t$ and $M=D/G$. Split $N$ as evenly as possible among the $G$ orbits of stride $d/t$ on the initial quotient wheel. Denote the resulting sizes by $a_1,\ldots,a_G$, differing by at most one. For each of the $b$ index residues $j\in[0,b)$ set
$$
 k_j=\#\{0\le i<L:i\equiv j\bmod b\},\qquad \lambda_j=Nk_j/D .
$$
For real $\lambda\ge0$ let $H_\lambda$ be the piecewise linear interpolation of $(\lambda-v)_+$ at integer $v\ge0$. Then the exact minimum is
$$
 \boxed{\min E_B=\frac{M}{NL}\sum_{j=0}^{b-1}\sum_{s=1}^G
 H_{\lambda_j}(a_s k_j/M).}
$$
This includes the unrestricted starting problem against full uniformity by taking $B=1$.

**Proof.** By [row selection](#STEP.LEM001), index residue $j$ contributes to its own final row a translated length-$k_j$ progression from each of the $N$ quotient starts. Translation only permutes the cells. The reference number of visits per cell is $\lambda_j$. The contribution to $NL E_B$ is the sum of count deficits below this level, since deficits and surpluses in the row agree.

Allow initially any orbit sizes $a_s$ summing to $N$. The $M$ cells of orbit $s$ receive $a_s k_j$ visits. The interpolant is convex, so the sum of deficits there is at least $M H_{\lambda_j}(a_s k_j/M)$. Equality holds for counts differing by at most one. In stride order place
$$
 \left\lfloor (y+1)a_s/M\right\rfloor-\left\lfloor ya_s/M\right\rfloor
$$
starts at phase $y$. This is the [balanced placement](#CH16.PROP004). Every count over $k_j$ successive phases telescopes to a floor or ceiling of $a_s k_j/M$. This also works for an empty orbit. Finally the displayed lower bound is convex as a function of $a_s$. Transferring one start from a larger size to a smaller one whenever the sizes differ by at least two cannot increase the sum, for any $j$ or $L$. This proves simultaneous optimality. For the number of empty cells repeat the argument with $H_1$ on the occupied rows, since $(1-v)_+$ is the indicator of zero for integral counts. ∎

For $Q=12,B=3,d=1,N=2,L=4$, one orbit of four quotient phases receives lengths $2,1,1$. The row deficits in counts are $0,1,1$, giving $2/8=1/4$. The two starts $0,6$ above therefore minimize the loss despite the two incomplete rows.

## Discrepancy blowout charts for the forward step

The first chart separates the experiment on the whole wheel from the experiment inside a recorded row. $E_B$ weights each conditional TV by the mass of its row. All index choices are fresh and uniform except in the dependence example.

| Test | Window | Reference | Scale | Budget | Discrepancy or exact test |
|---|---|---|---|---|---|
| [One row](#chart-step-select) | $L$ steps | $p_r>0$ | $b=B/t$ | $k_x$ retained visits | Start weight $k_x\mu(x)/(Lp_r)$ |
| [Whole wheel](#chart-step-full) | $Q$ cells | $1/Q$ | $m=gh$ | Old law $\mu$ | Pass iff $\mu=P_m\mu$, $P_g\mu=U_Q$ |
| [Dependence](#chart-step-fresh) | $Q=6,L=3$ | Uniform marginals | $d=2$ | Couple $X,J$ | TV $2/3$ |
| [All occupied rows](#chart-step-rows) | $BD$ cells | $1/D$ in row | $m,g,B$ | Old law $\mu$ | Pass iff $C=Z=0$ |
| [Voids](#chart-step-empty) | Occupied rows | $p_r/D$ per cell | $D$ quotients | $v_r$ void cells | $E_B\ge\sum_r p_rv_r/D$ |
| [Pooled quotient](#chart-step-pool) | $Q=6,B=2$ | Uniform after pooling | $L=1$ | Three starts | $E_B=4/9$ |
| [Initial row fixed](#chart-step-old) | $b\nmid L$ | All occupied rows | One or two lengths | Quotient law of $W$ | Requires uniform $W$ |
| [Initial row fixed](#chart-step-old-turn) | $b\mid L$ | All occupied rows | $L/b$ | Stride $d/t$ | Apply full test at $D$ |

For the first three prices below, use nonzero $f$ with $P_m f=0$. The fourth uses the entire measured discrepancy. Ratios are in TV. The remaining rows count equal starts, except where the cost is explicitly a distance.

| Test | Window | Reference | Scale | Budget | Sharp price |
|---|---|---|---|---|---|
| [Forward](#chart-step-forward) | $L$ visits | Surviving part | $s$ | Input TV | Maximum output ratio $s/L$ |
| [Reverse](#chart-step-inverse-unit) | $h=1$ | Orbit mean removed | $u=L^{-1}\bmod T$ | Output TV | Factor $L\min(u,T-u)$ |
| [Reverse](#chart-step-inverse) | $1<h<T$ | Class means removed | $n=T/h$ | Output TV | Factor $2L\lfloor n^2/4\rfloor/n$ |
| [Direct inverse](#chart-step-direct) | $n>1$ | Invariant part retained | $g,h$ | $E_B$ | Surviving TV at most $K_*E_B$ |
| [Row counts](#chart-step-packets) | $NL$ votes | Equal within rows | Per cell | Two packet types | Sums of $w_a$ and class counts $L/h$ |
| [Occupied rows only](#chart-step-count) | $Q=BD$ | Uniform within rows | $W_0=Q/(ht)$ | $N>0$ | $N=iD+jW_0$, $i,j\ge0$ integral |
| [Every row present](#chart-step-all) | $b$ rows per class | Uniform within rows | $t$ classes | Free starts | $t\min(W_0,D\lceil b/L\rceil)$ |
| [Two starts](#chart-step-two) | $Q=24,L=3$ | $D=6$ | $B=4$ | $d=2$ | Least $E_B=4/9$ |
| [Optimal placement](#chart-step-optimum) | $N$ starts in one row | $\lambda_j$ per cell | $M$ phases | All $L$ at once | Interpolated deficits in [STEP.PROP001](#STEP.PROP001) |
