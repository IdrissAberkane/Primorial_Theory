# From division to the cost of a missing observation

Take the eight integers from 17 through 24. How far can a test that sees only the residue modulo 3 depart from its uniform prediction? Reading the residues in order gives

$$
2,0,1,\qquad 2,0,1,\qquad 2,0.
$$

Two complete turns pay every class exactly twice. The last two visits give classes 2 and 0 an excess of $1/3$ each and class 1 a deficit of $2/3$. Even a test selected *after* observing this window can miss its predicted count by at most $2/3$. At a different resolution the same question can have a very different answer. In particular a full period can grow faster than the window.

This chapter computes the largest discrepancy a window can supply and compares it with the discrepancy required to empty it. We count visits with multiplicity. Intervals $[a,a+L)$ have integer endpoints and contain $L$ integers. The notation $[n]_D$ means the unique representative in $\{0,\ldots,D-1\}$. All logarithms are natural unless a base is displayed.

## The Euclidian layer

### TENSOR.LEM001 · A digit, an angle and a quotient {#TENSOR.LEM001}

Let $p$ be a prime and $n$ a nonnegative integer. The cell of the **primorial matrix** indexed by $(n,p)$ contains $[n]_p$. The same cell of the **primorial tensor** holds the entire base-$p$ numeral, with leading zeros understood. Write zero as $0$ and use a nonzero leading digit for every positive integer before any padding. A [low prefix](#DIGIT.LEM001) may have an unknown continuation. In our illustrations integers run horizontally and primes vertically. Transposing the display leaves $(n,p)$ unchanged.

Euclidean division gives both the number of completed turns and the position in the next one,

$$
n=pq_1+r_0,\qquad
\theta_p(n)=\frac{r_0}{p}=\frac np-\left\lfloor\frac np\right\rfloor .
$$

| $n$ | Prime | Division | Matrix | Angle in turns | Tensor |
| ---: | ---: | --- | ---: | ---: | ---: |
| 17 | 2 | $17=2\cdot8+1$ | 1 | $1/2$ | $10001_2$ |
| 17 | 3 | $17=3\cdot5+2$ | 2 | $2/3$ | $122_3$ |
| 17 | 5 | $17=5\cdot3+2$ | 2 | $2/5$ | $32_5$ |

The entries for 3 and 5 have equal residues and different angles. In base 3 the next two divisions are $5=3\cdot1+2$ and $1=3\cdot0+1$. The Peano successor takes 17 to 18. Its angle at 3 advances by one third of a turn and returns to zero. The same step takes $122_3$ to $200_3$.

**Statement and proof.** More generally choose successive bases $b_i\ge2$ and put $Q_0=1$, $Q_j=b_1\cdots b_j$. Starting at $q_0=n$, divide $q_{i-1}=b_iq_i+r_{i-1}$ with $0\le r_{i-1}<b_i$. Substitution gives

$$
n=Q_jq_j+\sum_{i=1}^{j}Q_{i-1}r_{i-1},\qquad
q_j=\lfloor n/Q_j\rfloor .
$$

Indeed the largest possible sum telescopes to $\sum_i(Q_i-Q_{i-1})=Q_j-1$. Uniqueness follows by division at each step. The quotient vanishes when $2^j>n$. With all bases equal to $p$, the sum is $[n]_{p^j}$, the first $j$ digits from the units place. With changing bases the digits record a mixed-radix path. The **nested primorial tensor** records these divisions on every path of the prime menu. Two paths with the same prefix have the same digits on that prefix. Paths with equal final product have the same final quotient even when their digits differ. At any node the rule starts again from its quotient. ∎

![Digits of 17 and 18 and the incomplete turn of the eight observations modulo 3.](../Figures/tensor.svg)

*The last digit gives the matrix. The carry from 17 to 18 changes all three ternary digits. The final two visits account for the entire error of the eight-point sample.*

### TENSOR.THM001 · Three ways to read a complete block {#TENSOR.THM001}

Let $\mathcal P=(p_1,\ldots,p_m)$ list distinct primes. Write $N=\prod_i p_i$, $B_N=[0,N)$ and $G=\prod_i\mathbb Z/p_i\mathbb Z$. The canonical initial menu through $p$ has $N=p\#$. The **spectrum** $\chi(n)=([n]_{p_i})_i$ gives one address for each element of $B_N$. There are three useful readings.

1. Horizontal motion is translation on $G$. A spectrum has least positive return time $N$ under unit steps.
2. Across the divisor lattice the sublist $S$ gives $D_S=\prod_{i\in S}p_i$ possible addresses, each with $N/D_S$ preimages. We take $D_\varnothing=1$.
3. Vertical descent by successive quotients in the order $\mathcal P$ gives a bijection from $B_N$ to the product of digit alphabets. Its relation to the spectrum is triangular.

**Proof.** For a prime $p_i$ write $e_i=(N/p_i)[(N/p_i)^{-1}]_{p_i}$, where the inverse is modulo $p_i$. Then $e_i$ is one on axis $i$ and zero on every other axis. The Chinese remainder theorem here has the explicit inverse $x\mapsto[\sum_i e_ix_i]_N$. Equality of two spectra forces their difference to be divisible by all the primes, hence by $N$. The same divisibility proves the period assertion. Forgetting axes leaves every combination of their values available, proving the fibre count.

For the vertical reading apply TENSOR.LEM001 with $b_i=p_i$. Since $n<N$, $q_m=0$. Conversely every digit vector gives an integer in $B_N$. The $i$th residue satisfies

$$
x_i\equiv\sum_{j=1}^i Q_{j-1}r_{j-1}\pmod{p_i}.
$$

Terms with $j>i$ vanish. The coefficient $Q_{i-1}$ of the new digit is invertible modulo $p_i$, so one recovers that digit after subtracting the preceding terms. Reordering primes permutes the spectrum and usually requires a fresh division of the integer to recover the new mixed digits. Addition and multiplication of digit lists mean evaluate, operate modulo $N$ and re-expand. This transports the ring operations of $G$. ∎

For example the mixed digits of 17 in the order $(2,3,5)$ are $(1,2,2)$, from $17=1+2\cdot2+6\cdot2$. In the order $(5,3,2)$ they are $(2,0,1)$, from $17=2+5\cdot0+15\cdot1$. The second list cannot be read off by reversing the first. For [centre 78 on the twin wheel](#PIVOT.EX001) even the first ordering distinguishes the spectrum from the successive digits.

**Uniformity and information.** Haar probability on the finite torus gives every point mass $1/N$. On the block the events observed by $S$ are precisely unions of fibres of its projection. Denote this family by $\mathcal F_S$. The join of $\mathcal F_S,\mathcal F_T$ is $\mathcal F_{S\cup T}$ since fixing both lists fixes their union. Their intersection is $\mathcal F_{S\cap T}$. Indeed two points agreeing on $S\cap T$ can be joined through a third with the first point's $S$ values and the second point's $T$ values. Membership in an event visible to both tests cannot change along this route. Thus inclusion of these families is exactly inclusion of axis sets. Disjoint sets yield independent observations by counting their fibres. This last assertion needs the uniform block law.

The idempotents of the residue ring are exactly the sums $\sum_{i\in S}e_i$ modulo $N$, since each coordinate in a field solves $x^2=x$ only at zero and one. Their products give intersections. In particular fixing the *exact* set $S$ of zero coordinates permits $\prod_{i\notin S}(p_i-1)$ columns. The condition of having *at least* those zeros requires $D_S\mid n$ and permits $N/D_S$. At $N=30030$, the column at 15015 is odd with all five odd coordinates zero. Testing through 11 alone omits 13 and gives a different count.

**Refinement.** For $D\mid E$ the representatives of $a\bmod D$ in $[0,E)$ are $[a]_D+jD$ with $0\le j<E/D$. Appending a prime $r\nmid D$ permutes the $r$ new digits as $j$ varies in $[0,r)$, because $D$ is invertible modulo $r$. In the mixed-radix chart with $D$ as the old product, $j$ is precisely the appended digit. At prime-power depth use the same Chinese remainder construction on the pairwise coprime powers. Passage from $D$ to $Dp$ splits every old cell into $p$ cells whether it adds a prime or deepens a digit. In a squarefree block of length $N$, exact uniformity at depth modulus $D$ requires and suffices that $D\mid N$. Necessity follows by integral cell counts and sufficiency by complete turns. See [CH01.LEM001](#CH01.LEM001) for the compatible infinite family.

### TENSOR.LEM002 · Carry transport, including the wrap {#TENSOR.LEM002}

Let $n\in B_N$, $t\in\mathbb Z$ and $n'=[n+t]_N$. For any positive base power $D=p^k$, put $w=\lfloor(n+t)/N\rfloor$ and write $t-wN=Db+a$ with $0\le a<D$. If $n=Dh+r$ with $0\le r<D$, then

$$
[n']_D=[r+a]_D,\qquad
\lfloor n'/D\rfloor=h+b+\lfloor(r+a)/D\rfloor .
$$

**Proof.** Substitute both divisions into $n'=n+t-wN$ and divide the low sum once more by $D$. For $D\mid N$ the first congruence uses $t$ directly. At greater depth the global wrap contributes. For instance $29\mapsto0$ on $B_{30}$ changes the reading modulo 4 from 1 to 0. ∎

Every step decomposes as $t\equiv\sum_i [t]_{p_i}e_i\bmod N$. Coordinate steps commute and adding 1 is the simultaneous unit step. In mixed digits addition by 1 increments the first nonmaximal digit and resets all earlier digits, returning the maximal word to zero. In the quotient chart $h_j=\lfloor n/p_j\rfloor$, every other prime $p_\ell$ reads

$$
h_j\equiv p_j^{-1}([n]_{p_\ell}-[n]_{p_j})\pmod{p_\ell}.
$$

Among the quotient readings at $p_\ell$ with $\ell\ne j$, a step $se_i$ for $i\ne j$ changes just the $p_i$ reading by $sp_j^{-1}$. The higher digit at $p_j$ can change as well. On the base axis $i=j$ let $r=[n]_{p_j}$. The change at **each** $p_\ell\ne p_j$ is

$$
-p_j^{-1}([r+s]_{p_j}-r)
\equiv -s p_j^{-1}+\lfloor(r+s)/p_j\rfloor\pmod{p_\ell}.
$$

The final integer is essential. For $N=6$, $n=1$, $p_j=2$, $s=1$, we add the idempotent 3. The quotient by 2 rises from 0 to 2. Modulo 3 the displacement is $-2^{-1}+1=2$, whereas $-2^{-1}$ alone gives 1.

### TENSOR.PROP001 · What commutes with the motion {#TENSOR.PROP001}

On $G$ give a unit move on any single axis in either direction cost one. The distance from $x$ to $y$ is

$$
\sum_i\min(a_i,p_i-a_i),\qquad a_i=[y_i-x_i]_{p_i}.
$$

Every path must traverse at least that many edges by counting each coordinate separately. Taking a shortest arc on each axis attains it. The diameter is $\sum_i\lfloor p_i/2\rfloor$. All paths with the same net translation agree on the endpoint. Their sequences of carries can differ.

Two further constructions record the algebra of the moves.

**Phase coordinates.** On $G\times G$ pair displacement vectors $(a,b),(c,d)$ by $\sum_i(a_i d_i-b_i c_i)/p_i$ in $\mathbb R/\mathbb Z$. This alternating pairing is well defined, and testing against a single coordinate gives nondegeneracy. Translation preserves all displacements. The shear $(x,\xi)\mapsto(x+h\xi,\xi)$ preserves the pairing since the added terms $h_ib_id_i-h_ib_id_i$ vanish. Both transformations are bijective, hence preserve uniform measure. These are finite statements about displacement vectors.

**Finite differences.** Write $u_i$ for a coordinate unit vector and $\Delta_i f(x)=f(x+u_i)-f(x)$. A complex $k$-form has coefficients $\omega_I(x)$ on increasing $k$-subsets $I$. Set

$$
(d\omega)_{\{i_0,\ldots,i_k\}}
=\sum_{a=0}^k(-1)^a\Delta_{i_a}\omega_{I\setminus\{i_a\}},
\qquad I=\{i_0<\cdots<i_k\}.
$$

Commutation of differences cancels every pair of terms in $d^2$. Translations commute with $d$. Projection pulls back the old coefficients by composition and sets those involving a discarded coordinate to zero. It too commutes with $d$ because functions constant on a fibre have zero differences in forgotten directions.

The closed forms modulo exact forms have dimension $\binom{m}{k}$. To see this, expand in the characters $\exp(2\pi i\sum_j a_jx_j/p_j)$. Geometric sums give $N$ orthogonal characters and hence a basis. At a character with frequency $a$, the differential is exterior multiplication by the vector $v$ with entries $\exp(2\pi i a_j/p_j)-1$. When $v_i\ne0$, deletion of index $i$ with its alternating sign, divided by $v_i$, gives a contraction $h$ with $hd+dh=1$. Indeed the terms from inserting and removing distinct indices cancel, and insertion and removal of $i$ contribute one copy of each coefficient. Thus every closed form at this frequency is exact. Only constant coefficients survive. A unit constant one-form in direction $i$ integrates to $p_i$ around its circle. ∎

A quotient map $n\mapsto\lfloor n/A\rfloor$ always pulls back functions. A pullback on higher forms requires specified images of faces compatible with their boundaries. Counting equal fibres alone supplies no such images.

## What an interval can hide

### TENSOR.THM002 · The exact range at one resolution {#TENSOR.THM002}

For a residue test $A\subseteq\mathbb Z/D\mathbb Z$ write $m=\#A$, $d=m/D$, $C$ for the number of successes on the progression $a+ut$, $0\le t<L$, and $\Delta=C-Ld$. Assume $L\ge1$ and $\gcd(u,D)=1$. Divide $L=hD+s$ with $0\le s<D$ and let $E$ be the first $s$ residues of that progression. Then

$$
\begin{aligned}
 C&=hm+\#(A\cap E),\\
 -\min\{sd,(D-s)(1-d)\}&\le\Delta\le\min\{s(1-d),(D-s)d\},\\
 \max_A |\Delta|&=\frac{s(D-s)}D.
\end{aligned}
$$

The second line is sharp when only the size of the test is fixed. The last line permits arbitrary sizes.

**Proof.** Each run of $D$ visits hits every residue exactly once by invertibility. The final $s$ residues are distinct. Their overlap with an $m$-set ranges from $\max(0,m+s-D)$ to $\min(m,s)$, with every integer in between attainable. Subtract $sd$. The signed error of an individual cell is $1-s/D$ on $E$ and $-s/D$ outside. All positive mass lies on $E$ and equals $s(D-s)/D$. The complement attains its negative. When $s=0$ every discrepancy is zero. ∎

**The blowout test.** Emptying the window requires a deficit $Ld$. For a nonempty test this is impossible at $L\ge D$, and at $L<D$ it requires $m\le D-L$. This condition suffices when the $m$ cells may be chosen freely. A prescribed product of local sets has fewer choices. Its actual edge intersection is decisive. Thus at $L=8$, $D=3$, every class has at least two visits. At $D=15$, all eight visits are on the edge and an arbitrary seven-cell test can be empty.

For a fixed $A$ and all $D$ possible origins, the average count is $Ld$ by double counting. A positive-density test cannot miss *every* translate. For a single origin the last display gives the exact answer. Across multiple resolutions the signed discrepancy of a coarse class is the sum of those of its refined classes, by additivity of counts and uniform reference masses. Translating the sample by $b$ pulls the test back to $A-b$. More generally a bijection of a population that induces a permutation of the observed labels merely permutes the observed histogram. A [single population cycle](#chart-tensor-cycle) can lose this property on the observed quotient. The cycle $0,2,4,1,3,5$ visits every point modulo six. Its first two entries both have residue zero modulo two, giving total variation $1/2$ from the uniform parity law.

### TENSOR.COR001 · Restricted progressions and nested observations {#TENSOR.COR001}

For $g=\gcd(u,D)$ the progression stays in the coset $a\bmod g$. Its length of one turn is $D'=D/g$. Subtract $a$, divide by $g$ and use TENSOR.THM002 with the unit $u/g$ at modulus $D'$ and the accessible density

$$
d'=\frac{\#\{r\in A:r\equiv a\bmod g\}}{D'} .
$$

The defect against $Ld$ is $L(d'-d)$ plus the new edge term. Over a complete turn the total variation from the law uniform on all $D$ residues is $1-1/g$. This follows by adding the missing mass off the coset. If $D'=1$, the coset is a single point and every visit has that value.

For a fixed division path with product $B$, count the terminal quotient modulo $D$. Each quotient class $r$ pulls back to $B$ consecutive residues $Br,\ldots,Br+B-1$ modulo $BD$, by TENSOR.LEM001. Every interval of length $BD$ therefore hits the class exactly $B$ times, regardless of alignment. On $[Ba,B(a+H))$ divide $H$ by $D$ and multiply its counts by $B$. Without alignment use the exact edge at modulus $BD$. The discrepancy of a single quotient class is at most $B$. For two paths the [overlap of the discarded blocks](#DIGIT.THM002) measures joint dependence exactly. With several starting sites, [conditioning on the low digits](#STEP.LEM001) changes the weights of the contributing sites. ∎

### TENSOR.THM003 · Entropy lost at the boundary {#TENSOR.THM003}

Use the empirical law $\mu$ of the $L$ observations, the uniform law $u_D$, and

$$
 H(\mu)=-\sum_r\mu(r)\log\mu(r),\qquad
 \Xi(\mu)=\sum_r\mu(r)\log(D\mu(r))=\log D-H(\mu).
$$

A zero term contributes zero. Convexity of $x\log x$ gives $\Xi\ge0$, with equality only at uniformity. For the coprime progression in TENSOR.THM002,

$$
\begin{aligned}
 \operatorname{TV}(\mu,u_D)&=\frac{s(D-s)}{DL},\\
 \Xi(\mu)&=\frac{s(h+1)}{L}\log\frac{D(h+1)}L+
           \frac{(D-s)h}L\log\frac{Dh}{L}\\
 &\le\log\left(1+\frac{s(D-s)}{L^2}\right)
 \le\frac{D^2}{4L^2}.
\end{aligned}
$$

**Proof.** Divide the maximal count discrepancy by $L$ to obtain total variation. Insert the two cell counts into $\Xi$. Concavity of $\log$ with weights $\mu$ gives $\Xi\le\log(D\sum_r\mu(r)^2)$. The sum of squares of the count errors is $s(D-s)/D$, yielding the first inequality. Use $\log(1+t)\le t$ and $s(D-s)\le D^2/4$ for the second. ∎

**Coarsening and conditioning.** Pooling cells cannot increase divergence from the *pooled* reference law. Apply Jensen's inequality to $x\log x$ in each part, with $x$ the likelihood ratio and weights proportional to reference mass. In particular a binary test that is empty despite density $0<d<1$ forces $\Xi\ge-\log(1-d)$. Conversely conditioning a uniform point to lie in $A$ costs $\log(1/d)$, since the surviving law is uniform on $m$ cells. A singleton costs $\log D$. A single coarse class modulo $D_1\mid D$ leaves entropy $\log(D/D_1)$. For a product of local constraints these selection costs add. The extra entropy capacity of a fresh prime $q$ is $\log q$. An empty conditioning event has no conditional probability law.

These statements distinguish three useful quantities. Excluding a rare event has small divergence. Selecting it can be expensive. Describing it can be cheap. For example, the last point of every complete block has a fixed description given the length. If the observed fraction is $(c+o(1))d$ as $d\to0$, for fixed $c>0$, the binary divergence is $d(c\log c-c+1)+o(d)$ by expanding $\log(1-x)$ at zero. At $c=1$ the linear term vanishes. A vanishing binary divergence can therefore conceal a persistent relative error.

For a fixed admissible pattern of $k$ offsets with positive singular series $S$, suppose the full permission density and the certified empirical density are respectively asymptotic to $S e^{-k\gamma}/(\log p)^k$ and $S/(2\log p)^k$, with $\gamma$ Euler’s constant. Then the ratio tends to $(e^\gamma/2)^k$ by division. The binary divergence tends to zero by the preceding calculation. For a single prime the density inputs follow from Mertens’ product and the prime number theorem. For pairs and larger patterns the empirical input is a prime-tuple hypothesis. See [CH25.COR004](#CH25.COR004). The [uniform one-bit bound](#SCOPE.THM002) gives vanishing divergence even without this ratio. It also explains why a single poll can miss a total loss.

**Several pieces.** For a concatenation of $b$ coprime progression segments, let $s_i$ be the length of the $i$th remainder and $L$ the total length, counting multiplicity. For a disjoint union the same proof applies. Summing the count errors and using the triangle inequality in the one- and two-norms gives

$$
\operatorname{TV}\le\frac{\sum_i s_i(D-s_i)}{DL}\le\frac{bD}{4L},\qquad
\Xi\le\log\left(1+\frac{(\sum_i\sqrt{s_i(D-s_i)})^2}{L^2}\right).
$$

For a nonunit step the divergence equals $\log g$ plus the divergence on the accessible coset, by factoring each likelihood ratio.

**Product boxes.** On $\prod_i\mathbb Z/D_i\mathbb Z$, take the Cartesian product of lists of lengths $L_i>0$ with unit steps in their own factors. Each index tuple has equal weight. Its law factors. Splitting the logarithm of the product gives

$$
\Xi_{\mathrm{box}}=\sum_i\Xi_i\le\sum_i\frac{D_i^2}{4L_i^2}.
$$

For a box of distinct consecutive sites in each circle, $L_i\le D_i$ and the sharper identity is $\sum_i\log(D_i/L_i)$. A box with sides 2 and 3 inside the $3\times5$ torus thus has defect $\log(15/6)$. A long list of repeated turns is a different experiment. Even two uniform marginals can be supported on the diagonal of two equal circles and have joint defect $\log D$. The product hypothesis carries the conclusion.

## The cost of specifying a test

### TENSOR.PROP002 · Descriptions, symmetries and a measurable alignment condition {#TENSOR.PROP002}

Fix an optimal universal prefix-free machine with the finite set $X$ and its enumeration supplied as auxiliary data. Use fixed computable encodings of the finite objects. Denote the shortest program length in bits by $K(\cdot\mid X)$. This Kolmogorov layer counts the recipe, independently of running time or the space occupied by its output.

**Counting proof.** Write $M=\#X$. An $M$-bit membership list costs $M+O(1)$ bits since its length is known. Fewer than $2^{M-c}$ subsets can have descriptions shorter than $M-c$ for integers $0\le c\le M$. Count binary strings of those lengths. Given a nonempty $A$ and the index of $x$ in it,

$$
K(x\mid X)\le K(A\mid X)+\lceil\log_2\#A\rceil+O(1).
$$

Fixed Boolean operations on two sets, or a computation of the discrepancy ledger from a set, cost at most the sum of input program lengths plus a constant. Run the self-delimiting programs and apply the operation. For a reversible map $f:X\to Y$ the same argument gives

$$
 K(f(A)\mid X,Y)\le K(A\mid X,Y)+K(f\mid X,Y)+O(1),
$$

and a reverse bound using $f^{-1}$. Both encodings must remain available, or their reconstruction cost must be charged. For example, let $X$ be the list of pairs $(z,i)$ for $1\le i\le M$ where $z$ is a binary word of length $M$, let $Y=[1,M+1)$ and drop $z$. The set selected by $z_i=1$ has a fixed description given $X$. Its image given only $Y$ may require $M$ bits by the counting argument.

Translation, negation, multiplication by a unit and CRT coordinate moves are reversible with short programs given their parameters. A projection becomes reversible when the discarded coordinates are supplied. A permutation preserves the entropy of the full law. A projected entropy is preserved when the permutation induces a relabelling on the projection. Multiplication by a unit preserves the uniform law even if its orbit through a particular point is very short.

A single algorithm produces the tensor from its prime list and the range of integers. It can expand $h$ generations of quotient paths with $m$ choices at each stage using only $h$ as extra data. Its [prefix cost](#CODE.LEM001) depends on how that depth is transmitted. For $L$ root integers there are $L\sum_{j=1}^h m^j$ edges in the expanded trees. Recording all carries along a specified route has bounded additional program cost given its start, the steps and the bases. The rules $T_aT_b=T_{a+b}$, $M_uM_v=M_{uv}$ and $M_uT_b=T_{ub}M_u$ reduce words of translations and unit multiplications to $T_aM_u$. The images of 0 and 1 determine $a,u$. This gives a uniform description of all relations in this affine class. More extensive claims about recursively short descriptions require a specified class of maps, parameters and permitted operations.

**Alignment.** A constant-size program can select the first half of a known block, so a short description alone gives no protection for the other half. Here is a sufficient quantitative condition for protection. On $G_D=\mathbb Z/D\mathbb Z$ let $f$ be the indicator of a test of density $d$. For $1\le L\le D$, define

$$
 \widehat f(j)=D^{-1}\sum_{x=0}^{D-1}f(x)e^{-2\pi ijx/D},\quad
 B_j=\min\{L,1/\lvert\sin(\pi j/D)\rvert\}\quad(1\le j<D).
$$

For any subset $J$ of nonzero frequencies,

$$
 |\Delta|\le
 \sum_{j\in J}|\widehat f(j)|B_j+
 \sqrt{\left(d(1-d)-\sum_{j\in J}|\widehat f(j)|^2\right)
                 \sum_{j\ne0,\ j\notin J} B_j^2}.
$$

Indeed Fourier inversion follows by geometric summation. The interval multiplier for frequency $j$ has magnitude at most $B_j$ by the geometric series and the trivial bound $L$. Orthogonality gives total nonconstant energy $d(1-d)$. Apply Cauchy–Schwarz to the omitted frequencies. A right side below $Ld$ rules out an empty interval at **every** origin. This sufficient condition is independent of description length. At $D=12$ the even residues have only the frequency 6 off the constant mode, with coefficient $1/2$. Taking $J=\{6\}$ bounds the count error by $1/2$ at every length. ∎

### TENSOR.THM004 · Fixed angles and moving prime lists {#TENSOR.THM004}

For a nonempty finite prime list $R$ define

$$
 A_R(n)=\frac{1}{\#R}\sum_{q\in R}\frac{[n]_q}{q},\qquad
 \beta_R=\frac{1}{\#R}\sum_{q\in R}\frac{q-1}{2q}.
$$

The mean on one block is $\beta_R$. Conditioning on units of the product raises the mean to $1/2$ exactly. The unconditional mean over a length-$L$ integer interval differs from $\beta_R$ by at most $\max R/(4L)$.

**Proof.** Each coordinate is uniform and after conditioning it is uniform on the nonzero residues. Their mean angles are $(q-1)/(2q)$ and $1/2$. The expectation error of a function taking values in $[0,1]$ is bounded by total variation, by summing the positive mass errors. Apply TENSOR.THM003 on each axis. ∎

**Pegged positions.** Prescribing one residue at each prime in $M$ specifies a single point $x$ in $[0,D)$ for $D=\prod_{q\in M}q$. It repeats in a comb of spacing $D$. After a cut at $a$ the wait is $[x-a]_D$, so an interval of length $L$ misses it exactly when the wait is at least $L$. This is the first-lift test of [CH23.THM037](#CH23.THM037). Negating the prescription pairs $x\ne0$ with $D-x$. The all-minus-one choice gives the last address $D-1$. Its selection cost is $\log D$ even though its description is short.

The moving prime list $R(n)=\{q:q\text{ prime},\ q^2<n\}$ is a different sampling law. Put $A(n)=A_{R(n)}(n)$ when defined. For $n=210$ the six residues are $0,0,0,0,1,2$ and $A(210)=35/858$. At $4549$ it is about $0.696378$. These finite departures are compatible with an asymptotic half-law. On the [wheel through seven](#PIVOT.EX001) the same 210 has four zero residues. The moving list first admits seven at 50, while the [fixed list](#WIDE.LEM002) through seven includes it even at 49. Specify both the integer and the rule for selecting the primes before comparing angle laws.

Split $R(n)$ into a controlled part $C=R(n)\cap M$ and its complement $U$. Put $\lambda=\#C/\#R(n)$. Then

$$
 A(n)=\lambda A_C(n)+(1-\lambda)A_U(n),\qquad
 |A(n)-A_U(n)|\le\lambda\quad(U\ne\varnothing).
$$

Omit zero-weight terms. The equality is addition of sums and the bound uses the unit range. In particular for $n\to\infty$ the angular estimate [CH05.THM002](#CH05.THM002) gives

$$
 |A_U(n)-1/2|\le\lambda+O(n^{-1/24}).
$$

Only the last display uses the analytic input. No independence of the deletion rule is required. If $n$ stays fixed, a vanishing deletion fraction alone says nothing about proximity to $1/2$. If an all-minus-one prescription on an initial prime menu lands at $n=D-1$, primes outside the menu enter the average exactly when their squares fall below $D-1$. One must recompute the denominator after changing the address.

## Discrepancy blowout charts for the tensor

The unit of discrepancy in the first table is a **count**. A window with no successes needs a deficit $K_{\min}=Ld$ from its declared reference. The budget column gives a necessary resource for that outcome. These exact finite bounds have no logarithmic multiplier. A dash in the log column records direct counting. All entries use a nonempty positive-density test.

| Problem | Window | Density | Log term | Required budget | Implied discrepancy |
| --- | --- | --- | --- | --- | --- |
| [Missing residue set](#TENSOR.THM002) | $L=hD+s$ | $m/D$ | — | $h=0$ and at least $L$ forbidden cells, sharp for free placement | $Ld\le\min(sd,(D-s)(1-d))$ |
| [Digit-depth test](#TENSOR.THM001) | $L$, modulus $D=\prod p^{k_p}$ | $1/D$ for one word | — | $D>L$ and the word outside the edge | $L/D$ |
| [Nonunit progression](#TENSOR.COR001) | $L$, period $D'=D/g$ | $d'$ on the coset | — | For $d'>0$, at least $L$ accessible forbidden classes and $L<D'$ | $Ld'$ within the coset |
| [Terminal quotient](#TENSOR.COR001) | Aligned $L=BH$ | $1/D$ | — | $H<D$ and a missed quotient cell | $L/D$ |
| [Disjoint segments](#TENSOR.THM003) | Total $L$ | $d$ | — | $b\ge4Ld/D$ pieces necessary | $Ld\le bD/4$ |
| [Fourier alignment](#TENSOR.PROP002) | $L\le D$ | $d$ | — | Weighted spectral bound at least $Ld$ | $Ld$ |

For a probability or information question the natural budget may have different units. The following entries specify them. A missing event in a probability law means its empirical probability is zero.

| Problem | Window | Density | Log term | Required budget | Implied discrepancy |
| --- | --- | --- | --- | --- | --- |
| [Missing event in a product box](#TENSOR.THM003) | Sides $L_i$ | $0<d<1$ on the torus | $-\log(1-d)$ | At least this many nats of joint defect, at most $\sum_i D_i^2/(4L_i^2)$ available | $d$ in probability |
| [Rare pattern bias](#TENSOR.THM003) | Certified interval, $p\to\infty$ | $d\to0$ permission | Natural logs | For observed mass $(c+o(1))d$, binary defect $d(c\log c-c+1)+o(d)$ | $(c-1)d+o(d)$ in probability, conditional on the frequency input |
| [Selecting a singleton](#TENSOR.PROP002) | One period $D$ | $1/D$ | $\log D$ | Exactly $\log D$ nats of specificity | $1-1/D$ in probability |
| [Arbitrary lookup test](#TENSOR.PROP002) | $M$ cells | Depends on test | Binary description | To describe every subset requires maximum length at least $M$ bits | No count bound from shortness alone |
| [Fixed angular bias](#TENSOR.THM004) | $L$ consecutive integers | Mean $\beta_R$ | — | Bias $\varepsilon>0$ requires $\max R\ge4L\varepsilon$ | $\varepsilon$ in turns |
| [Bias after deleting prime axes](#TENSOR.THM004) | $\#R(n)$ primes | Reference mean $1/2$ | — | At least $\#R(n)(\varepsilon-\lvert A(n)-1/2\rvert)_+$ deletions | Bias $\varepsilon$ in turns |

Here $x_+=\max(x,0)$. For the last row the budget counts removed primes, so it remains exact without assuming a rate for $A(n)$. In each chart separate the amount of discrepancy an obstruction would need from the amount available in the chosen experiment.
