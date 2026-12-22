# The Mersenne Forest

Take the odd number $45$. The number $2^{12}-1=4095$ is $91\cdot45$. The shorter Mersennes $7,31,127$ are all coprime to it. Which of these observations tells us more?

The first gives a place to find all the prime powers of $45$ at once. The other three give us **three more bases**. For example, $45$ divides $7^{12}-1$, but if we cancel the factor $7-1$, we must go all the way to exponent $36$ to recover $45$ in the repunit. Each new base has its own first encounter with $45$, its own prime powers and its own supply of further bases.

This is why the construction is a *forest*. Start a tree at every prime missing from the factorization. From every tree grow further trees using coprime repunits. The same candidate must answer every test. We shall use $45$ to see the mechanism and to watch an actual rejection. Its divisor sum is $78$, which falls $12$ short of twice $45$.

Let $\sigma$ sum all positive divisors. We ask whether an odd integer $N>1$ can satisfy

$$
 \sigma(N)=kN,\qquad k\in\mathbb Z,\quad k\ge2.
 \qquad\text{(1)}
$$

**The Mersenne Forest is a primorial adapter.** It turns the existence of $k$-multiperfect numbers into a search for one factorization that survives every prime test. The [bounded decision rule](#forest-adapter) works for either parity. Our main question is the [odd case without a cutoff](#MF.OBS001). In a twin window the demon tries to remove every survivor. Here give the demon a single odd factorization and ask it to pass every test of the equation. It cannot change a prime after seeing a failure. The reference law, by contrast, gives equal weight to all assignments of the allowed CRT units. The first question is how few assignments could imitate a solution.

**FINOGA at the same tuple.** Begin with the powers of two modulo 45. Their orbit tells us which exponents return to one. In the divisor sum each prime power must be accounted for, even when two rows send a factor to the same prime. This is the conserved quantity. Exchangeability adds a different test. Replace five by thirteen and [interchange the reports from the two primes](#MF.EX004). Of 2,808 equally weighted assignments each test separately detects a displacement of 120. Keeping both answers from the same sample detects 340. Now [hide the prime names](#MF.THM020). The answers are exchangeable in time. Which arithmetic asymmetry survives depends on the weights used to ask the questions.

**Two routes through the forest.** Follow [the three fresh primes](#MF.EX001) to [a divisor of 45 with extra factors](#MF.THM012) and [the residue it leaves](#MF.THM021). Or start at [the internal column at three](#MF.LEM002), keep [the unit after cancellation](#MF.THM006), and follow [where the factors have to go](#MF.LEM004). On either route we can ask [anonymous questions](#MF.THM015). The [chart](#forest-charts) identifies the population for each calculation.

**How far the estimates go.** Every odd $N>1$ and integer $k\ge2$ has internal unit volume at most $\tau(N)^2/N$, where $\tau$ counts divisors. At fixed $k$ the parity restriction reduces this to [one divisor factor](#MF.THM007) up to a constant. For actual solutions [one predominant length](#MF.THM022) or [a controlled variety of lengths](#MF.THM024) can force a volume even smaller than $1/N$. The [general additive bound](#MF.OBS003) remains open. On the external route the excess **count** grows almost one for one with the number of fresh primes. Total variation is a probability distance and can approach at most one. A vanishing reference volume alone cannot exclude a particular integer.

![Three coprime Mersenne branches from base two, their different first power and repunit indices for 45, and a branch meeting 45 at the prime three.](../Figures/forest.svg)

*The same integer across the branches.* At a vertex $b$, the two numbers $H_b,h_b$ are the first exponents at which $45$ divides the power difference and the repunit, respectively. A shared factor can interrupt a branch even when the whole child fails to divide $45$.

## How the trees grow

### MF.THM001 · The first index and every return {#MF.THM001}

Write $N=\prod_{i=1}^s p_i^{e_i}$ with distinct odd primes and $e_i\ge1$. For $b\ge2$ put

$$
 M_b(n)=b^n-1,\qquad R_b(n)=1+b+\cdots+b^{n-1}=\frac{M_b(n)}{b-1}
 \quad(n\ge1).
$$

If $(b,N)=1$, the hitting indices for $M_b$ and $R_b$ are exactly the positive multiples of

$$
 H_b=\operatorname{ord}_N(b),\qquad h_b=\operatorname{ord}_{(b-1)N}(b),
 \qquad\text{(2)}
$$

respectively. Thus every odd solution of (1) divides infinitely many Mersenne numbers, precisely $2^{jH_2}-1$ for $j\ge1$. Oddness alone gives this conclusion.

Here are the prime powers behind (2). For $q^a\parallel N$ put $d=\operatorname{ord}_q(b)$ and $u=v_q(b^d-1)$. Write $x_+=\max(x,0)$. Take the least common multiple of the following local entries down each column.

| Condition | First index for $q^a\mid M_b(n)$ | First index for $q^a\mid R_b(n)$ |
| --- | --- | --- |
| $d>1$ | $d q^{(a-u)_+}$ | $d q^{(a-u)_+}$ |
| $d=1$ | $q^{(a-u)_+}$ | $q^a$ |

**Proof.** The order in a finite group divides exactly the exponents giving the identity. Clearing $b-1$ gives the second modulus in (2), even if $b-1$ shares factors with $N$. For odd $q$ and $q\mid z-1$, lifting the exponent (LTE) gives

$$
 v_q(z^m-1)=v_q(z-1)+v_q(m).
 \qquad\text{(3)}
$$

For $m$ prime to $q$ the geometric quotient is $m\bmod q$. For $m=q$, put $z=1+w$. In the binomial expansion the first term $qw$ has valuation $1+v_q(w)$ and every later term has strictly larger valuation, including $w^q$ since $q$ is odd. Factoring $m$ into a power of $q$ and a unit proves (3). Apply it to $z=b^d$ when $d\mid n$. Otherwise $q$ does not divide the power difference. If $d=1$, cancellation of $b-1$ leaves exactly $v_q(n)$ in the repunit. This proves the table. $\square$

At $27$, the order of 2 modulo 3 is two and $v_3(2^2-1)=1$. Thus $H_2=2\cdot3^2=18$. At $45=9\cdot5$ the two local indices for base 2 are 6 and 4, giving 12. At base 7 the two repunit indices are 9 and 4, giving 36.

### MF.PROP001 · Infinitely many children at every vertex {#MF.PROP001}

The vertices are **paths**, labelled by bases coprime to $N$. Use all prime roots $b\nmid N$, including 2. At a vertex $b$ take any odd prime $\ell$ and form the child $c=R_b(\ell)$. Continue from $c$ when $(c,N)=1$. If there is a shared prime, record it separately. The test is coprimality. For example $57=R_7(3)$ fails at $45$ because of 3, even though $57\nmid45$. Indeed a common prime divides neither $c^n-1$ nor $R_c(n)$ for any $n$.

At any vertex one may require $c$ to be coprime to **any prescribed finite product** $B$, including $kN$ and the earlier children. Infinitely many choices remain. Each chosen edge supplies a prime $r\mid c$ with

$$
 \operatorname{ord}_r(b)=\ell,\qquad r\equiv1\pmod{2\ell}.
 \qquad\text{(4)}
$$

**Proof.** For $q\mid B$, if $q\mid b$ then $c\equiv1\bmod q$. If $q\mid b-1$ then $q\mid c$ exactly when $\ell=q$. In every other case $q\mid c$ exactly when $\operatorname{ord}_q(b)=\ell$. Each $q$ excludes at most one prime index. The **Bang–Zsigmondy theorem** supplies a primitive prime of $b^n-1$ for $n>1$ except at $(b,n)=(2,6)$ or $n=2$ with $b+1$ a power of two. A primitive prime has order exactly $n$ and avoids $b-1$. Neither exception occurs for odd prime $\ell$. The order divides $r-1$, which is even. This proves (4). See [Gill, Theorem 2.1](https://arxiv.org/pdf/1203.0138#page=6).

For these prime indices one can also see existence directly. A factor of $c$ without order $\ell$ must divide $b-1$ and hence equal $\ell$. Its valuation is exactly one by (3). Since $c>\ell$, another prime must occur. $\square$

The exclusion argument also works for an arbitrary seed $b\ge2$ sharing a prime with $N$. Such a seed cannot itself host $N$. It can still produce infinitely many coprime repunits from which to start new trees. Thus even a failed branch can supply another filter. The forest of paths above keeps only the vertices that can host $N$.

At one base, the Euclidean algorithm gives $\gcd(M_b(m),M_b(n))=M_b(\gcd(m,n))$. For coprime indices division by $b-1$ therefore gives coprime repunits. Across different bases keep a list of the primes already used. A repeated prime gives a repeated coordinate, even when two paths meet it for different reasons. One can visit every root and every new vertex infinitely often by serving the first $j$ roots and the first $j$ previously created vertices in round $j$. Within the round update $B$ after each edge. This produces infinitely many distinct primes in each tree.

These choices can even be made before specifying $N$. Begin at 2, take increasing odd prime indices, avoid all previous children and unfold the paths. Each prime of $kN$ then spoils at most one child in the whole construction. Prune the subtrees starting at those children. The surviving root still has infinitely many children, each with infinitely many surviving children.

### MF.LEM001 · Splitting an index and measuring its cost {#MF.LEM001}

The same identity explains descent inside a tree and transport between indices.

$$
 R_b(mn)=R_b(m)R_{b^m}(n),\qquad
 M_b(x)\bmod M_b(m)=M_b(x\bmod m)
 \quad(x\ge0).
$$

Here $M_b(0)=0$. Group powers in blocks of length $m$ for the first formula and use $b^m\equiv1$ for the second. If $q\nmid b$ and $d=\operatorname{ord}_q(b)$ divides $mn$ but does not divide $m$, the prime enters the quotient at order $d/\gcd(d,m)$ for $b^m$. Indeed $d\mid mj$ first holds at that $j$. This order divides $n$. The two factors of the split $M_b(mn)=M_b(m)R_{b^m}(n)$ have gcd $\gcd(M_b(m),n)$ by reducing the second modulo the first. Along a descent to exponent one the product of successive quotients is $R_b(mn)$.

For a finite list $\mathcal B$ of bases each coprime to $N$, a **common** repunit index has density $1/T$ in a full period, where $T=\operatorname{lcm}_{b\in\mathcal B}h_b$. For a single fixed $N$, each $h_b\mid N\lambda(N)$ by the local table, where $\lambda(N)$ is the exponent of the group of units modulo $N$. Indeed the first column divides $\lambda(N)$, and each replacement at $d=1$ divides $N$. Thus even the common index cost $\log T$ stays bounded as the forest grows. To obtain an unbounded price one needs fresh observations.

**Two checks on the choice of observation.** First, if $P(y)$ is the product of primes through $y\ge5$, a primitive prime at exponent $H_2P(y)$ is one modulo $P(y)$ and cannot divide $N$. Its order is too large. Second, put $A_\pm(n)$ equal to the mean of $[\pm n]_q/q$ over primes $q\le\sqrt n$, with least nonnegative residues and $n\ge4$. Pairing the two residues gives

$$
 A_+(n)+A_-(n)=1-\frac{\#\{q\le\sqrt n:q\mid n\}}{\pi(\sqrt n)}.
$$

The fraction tends to zero since its numerator is at most $\log_2 n$ and $\pi(x)\gg x/\log x$ by [CH05.PROP001](#CH05.PROP001). The [Chinese Central Theorem](#CH05.THM002) then puts both means at one half in the limit. The forest will measure the divisor equation itself on new prime coordinates.

## The primes the equation forces

### MF.PROP002 · The valuation budget and the parity of the exponents {#MF.PROP002}

Put $m_i=e_i+1$. The local factor $\sigma(p_i^{e_i})=R_{p_i}(m_i)$ is a repunit in a base **dividing** $N$. Call $p_i^{e_i}$ a donor and each prime $q$ of its divisor sum a receiver. For every prime $q$, (1) gives

$$
 \sum_i v_q(R_{p_i}(m_i))=v_q(k)+v_q(N).
 \qquad\text{(5)}
$$

This follows by multiplying the local divisor sums. There is no contribution from $p_i=q$, since the repunit is one modulo its base. Each occurrence in excess of $v_q(k)$ must be present in $N$. In particular an external prime $q\nmid kN$ is forbidden in every donor sum.

For odd $N$ we have

$$
 v_2(k)=\sum_{e_i\ \text{odd}}
 \big(v_2(p_i+1)+v_2(m_i)-1\big).
 \qquad\text{(6)}
$$

Indeed an odd length gives an odd sum. For $m=2^j u$ with $u$ odd and $j\ge1$, the odd quotient in $p^m-1$ contributes no twos. Factor $p^{2^j}-1$ by repeated differences of squares. After $p-1$ and $p+1$, every factor $p^{2^a}+1$ with $a\ge1$ is two modulo eight. Cancel $p-1$ to get (6).

At most $v_2(k)$ exponents are odd. For odd $k$ a solution must be a square. For $k=2$ there is exactly one odd exponent, and it and its prime are both one modulo four. This follows since both valuations in its summand must be one.

### MF.THM002 · How much of one residue class is compulsory? {#MF.THM002}

Fix any integer $D\ge3$. Let $\tau$ count positive divisors and define

$$
 B_D=\sum_{i:\,D\mid m_i}\tau(m_i/D),\qquad
 V_D(x)=\sum_{\substack{q\mid x\\q\equiv1\pmod D}}v_q(x),
$$

where $q$ runs over primes. For every solution of (1),

$$
 \boxed{V_D(N)\ge (B_D-V_D(k))_+.} \qquad\text{(7)}
$$

**Proof.** For each $D\mid d\mid m_i$, Bang–Zsigmondy gives a prime $q$ with $\operatorname{ord}_q(p_i)=d$. The base is odd and $d\ge3$, so neither exception occurs. It divides $R_{p_i}(m_i)$ and lies in $1\bmod D$. For fixed $i$ the distinct $d$ give distinct $q$ by uniqueness of the order. The same receiver can occur for different $i$, but then each occurrence contributes to (5). Thus $B_D\le V_D(\sigma(N))=V_D(k)+V_D(N)$. This proves (7). For the classical single-component argument see [Nielsen, §3, Lemmas 3–4](https://arxiv.org/pdf/math/0602485#page=4). $\square$

**A collision.** We have $R_3(9)=13\cdot757$ and $R_{29}(3)=13\cdot67$. At $D=3$ these two donors require three occurrences from orders $3,9$ and $3$. They actually supply four. A perfect number containing both exact prime powers would need $13^2\mid N$ because 2 absorbs neither occurrence. The order of 2 modulo 13 is 12. The local rule in (2) then puts $12\cdot13=156$ into $H_2$ as a divisor, since $2^{12}-1=4095$ has just one factor 13. This is how a collision inside the divisor sum changes the Mersenne indices.

Take $D$ squarefree to read a face of the primorial matrix. Sample the prime factors of $N$ coprime to $D$ with multiplicities, a list of length $W_D=\sum_{p_i\nmid D}e_i$. For $W_D>0$ the reference is uniform on the $\varphi(D)$ units. At the single cell one, the necessary positive excess in counts is at least

$$
 K_D=\left(B_D-V_D(k)-\frac{W_D}{\varphi(D)}\right)_+.
$$

Total variation of the observed law from this reference is at least $K_D/W_D$. The lower bound can vanish. To measure a cost even when several donors choose the same receiver we next read the full valuation of each column.

## The arithmetic volume inside the candidate

### MF.LEM002 · The exact law of a receiver column {#MF.LEM002}

Keep the distinct labelled primes $p_i$, the exponents and $k$ fixed. For each receiver $q\mid N$ set $a_q=v_q(kN)$ and $l_q=a_q+1$. In column $q$, the base $q$ itself contributes zero valuation. Replace every other base $p_i$ by a uniform unit $X_{iq}\bmod q^{l_q}$, independently over those $i$ and over $q$. Equivalently, for each $i$ choose a single uniform unit modulo $\prod_{q\mid N,\,q\ne p_i}q^{l_q}$ and use its Chinese remainders. This is a finite arithmetic volume of residue assignments with equal weights. The actual row takes $X_{iq}=p_i\bmod q^{l_q}$.

Put $Y_{iq}=\min(l_q,v_q(R_{X_{iq}}(m_i)))$, evaluating the polynomial also at 1. The last bin is overflow. Write

$$
 \alpha_q=\Pr\left(\sum_{i:\,p_i\ne q}Y_{iq}=a_q\right),
 \qquad J=-\sum_{q\mid N}\log\alpha_q.
 \qquad\text{(8)}
$$

Zero probability means immediate exclusion and infinite price. In this experiment all columns pass with probability $e^{-J}$ by CRT. Equation (5) puts every solution in that event. We have specified neither the donor of any particular factor nor a rule preventing collisions.

**Exact evaluation.** At one entry abbreviate $q,l,m_i$ by $q,l,m$. Set $u=v_q(m)$ and $g=\gcd(m,q-1)$. For $1\le j\le l$,

$$
 \Pr(Y\ge j)=
 \frac{\mathbf1_{j\le u}+(g-1)q^{-\max(0,j-u-1)}}{q-1}.
 \qquad\text{(9)}
$$

Successive differences, with tails 1 at zero and 0 at $l+1$, give the distribution. Multiply the polynomials $\sum_{j=0}^{l}\Pr(Y=j)z^j$ of a column and take the coefficient of $z^{a_q}$ to obtain $\alpha_q$.

**Proof.** The unit group of the prime field is cyclic, so there are $g$ roots of $X^m=1$ modulo $q$. On the identity class (3) after cancellation gives valuation $u$, also true at $X=1$. Outside the roots the valuation vanishes. At a nonidentity root let $d$ be its order. It divides both $m$ and $q-1$. By (3) the valuation before truncation is $u+v_q(X^d-1)$. Each root of $X^d-1$ lifts uniquely one digit at a time because its derivative is a unit. Indeed adding $tq^j$ changes the polynomial by $tq^j dX^{d-1}$ modulo $q^{j+1}$. Thus conditional on the first digit the probability of divisibility by $q^v$ is $q^{1-v}$ for $1\le v\le l$. This proves (9). $\square$

**A small column.** At $N=45$, $k=2$ the receiver 3 requires two copies. Its only other donor has length two. Among the 18 units modulo 27 exactly two have $v_3(1+X)=2$, giving $\alpha_3=1/9$. The actual donor is 5, which supplies only one copy. At receiver 5 the other donor has length three. Formula (9) gives no roots, so $\alpha_5=0$. Even changing the off-diagonal residues cannot repair this column.

### MF.THM003 · An internal discrepancy blowout at fixed multiplicity {#MF.THM003}

Suppose $N>1$ is odd, at most $v_2(k)$ exponents are odd and $\sum_{q\mid N}1/q\le k-1$. Every solution satisfies both restrictions by (6) and $\sigma(N)/N=\sum_{d\mid N}1/d$. Write $E=\max_i e_i$, $h=v_2(k)$ and $I=J/\log 2$ for the number of bits in (8). Then

$$
 \begin{aligned}
 I&\ge s-2h\sqrt{E+1},\\
 I&\ge E-(s-1)(2+\log_3(E+1)).
 \end{aligned} \qquad\text{(10)}
$$

There is a quantitative bound with no free exponent. Write $\ell_1(x)=\log x$ and $\ell_{j+1}(x)=\log\ell_j(x)$, only using these iterates for sufficiently large arguments. For fixed $k$, as $N$ grows,

$$
 \boxed{1+J\gg_k D(N),\qquad
 D(N)=\log N\,\frac{\ell_4(N)}{\ell_2(N)}.}
 \qquad\text{(11)}
$$

This implies $1+J\gg_{k,\varepsilon}(\log N)^{1-\varepsilon}$ for every $0<\varepsilon<1$, with the constant adjusted on bounded ranges. The proof uses only the parity restriction on the number of odd exponents and the bound $\sum_{q\mid N}1/q\le k-1$ from the divisor sum. The [example below](#MF.EX002) shows why the loss in (11) matters. The [unit test](#MF.THM006) obtains a full logarithm on the same residue space.

**Proof of the first estimate.** Call a column regular if $q-1$ divides none of its donor lengths. In a regular column $g\le(q-1)/2$. Formula (9) gives $\Pr(Y=0)\ge1/2$. For any independent nonnegative integer variables with this property, every positive atom of their sum has mass at most $1/2$. To see this, write each variable in law as an independent fair zero-or-one coin times an independent nonnegative variable with twice the original mass at each positive value and the remaining mass at zero. Condition on all the latter variables. If they vanish, a positive target is impossible. Otherwise leave just one coin with a nonzero coefficient unrevealed. At most one outcome works.

The target $a_q$ is positive, so each regular column costs at least one bit. An irregular column needs $q-1\mid m_i$ for some even $m_i$. There are at most $h$ such donors by (6), and each has at most $\tau(m_i)\le2\sqrt{E+1}$ divisors by pairing. This proves the first inequality.

**Proof of the second estimate.** Given a nonidentity root class, the lifting argument bounds $Y$ by $u+Z$ in distribution, with $\Pr(Z\ge j)=q^{1-j}$ for $j\ge1$. The same bound works on the other classes. Consequently

$$
 \mathbb E\,2^Y\le 2^u\frac{2(q-1)}{q-2}\le 2^{u+2}.
$$

In the column with $v_q(N)=E$, the target is at least $E$. Use independence, $u\le\log_3(E+1)$ and Markov's inequality at $2^E$. This proves (10).

**From exponent size to integer size.** Suppose $J$ is finite and put $A=1+J$. Equations (10) imply

$$
 s\ll_k A,\qquad E\ll_k A^2. \qquad\text{(12)}
$$

Indeed if $E\le s^{3/2}$ the first inequality of (10) gives $I\ge s-O_k(s^{3/4})$. Otherwise $s<E^{2/3}$ and the second gives $I\ge E-O(E^{2/3}\log(2E))$. Bounded cases enter the constants.

We need only $s\ll_k A$ below. Separate two questions. How many valuation units can the columns absorb? At which primes do those units occur?

Take $0<\theta<1$. At an entry of (9) the probability of a root class is $g/(q-1)$ in total, and $\mathbb E q^{\theta Z}=(1-1/q)q^\theta/(1-q^{\theta-1})$. Hence

$$
 \mathbb E q^{\theta Y}
 \le q^{\theta u}\big(1+C_\theta gq^{\theta-1}\big),
 \qquad C_\theta=(1-3^{\theta-1})^{-1}.
$$

Apply Markov's inequality at $q^{\theta a_q}$ in every column of a subset $Q$ of the support. Put $b_q=v_q(N)$ when a prime is the subscript, and $g_{iq}=\gcd(m_i,q-1)$. Write $W(Q)=\sum_{q\in Q} b_q\log q$. Taking logs, using $\log(1+x)\le x$ and summing $v_q(m_i)\log q$ across each row gives

$$
 \theta W(Q)\le J+\theta\sum_i\log m_i+
 C_\theta\sum_i\sum_{q\in Q}g_{iq}q^{\theta-1}.
 \qquad\text{(13)}
$$

Including the diagonal on the right is harmless. Taking $\theta=(\log 2)/\log q$ separately for each column similarly gives

$$
 (\log 2)\sum_i e_i
 \le J+\frac{\log 2}{\log 3}\sum_i\log m_i+
 6\sum_i\sum_{q\mid N}g_{iq}/q .
$$

Indeed $C_\theta\le3$ for these choices. For any one row the inner sum is at most $(k-1)m_i$. A second bound is $\tau(m_i)(1+\log s)$. Group by $g_{iq}=g\mid m_i$ and put $q=1+jg$. Within a group the $j$ are distinct and $g/q\le1/j$.

**Two ranges of lengths.** We may take $A$ large. If $A$ is bounded, (12) bounds all lengths and (13) with $\theta=1/2$ bounds $\log N$. Put

$$
 x=\log A,\quad t=\log x,\quad u=\log t,\quad
 R=A/x^6,\quad
 B=\sum_{m_i\le x^4} e_i,\qquad C=\sum_{m_i>x^4}e_i .
$$

For the short rows the first bound gives $O_k(B)$ in the double sum. For the long ones the second gives $O(C/x)$, since $\tau(m)\le2\sqrt m$ and $\log s\ll_k x$. Also $\sum_i\log m_i=O(B)+o(C)$, where the long-row coefficient tends to zero uniformly. Absorption gives $C\ll_k A+B$.

**Two ranges of primes.** First take $q\ge R$ and $\theta=t/(2x)$. Then

$$
 \sum_{q\mid N,\ q\ge R}q^{\theta-1}\ll_k t/\sqrt x .
$$

On $[R,Ax^2]$ we have $q^\theta\ll\sqrt x$. There are $O(t)$ dyadic intervals, each with reciprocal prime sum $O(1/x)$ by the elementary prime counting bound $\pi(y)\ll y/\log y$. Above $Ax^2$ use $s\ll_k A$ and monotonicity of $q^{\theta-1}$. In (13) use $g_{iq}\le m_i$ and $\sum m_i\le2(B+C)$. This gives

$$
 \theta W(q\ge R)\le A+o_k(A+B).
$$

At most $Rx^4=A/x^2$ of the short-row exponent units have their own base below $R$. Hence $W(q\ge R)\ge(B-A/x^2)\log R$. Since $\theta\log R\sim t/2$, we obtain $B\ll_k A/t$, $C\ll_k A$ and $W(q\ge R)\ll_k Ax/t$.

For $q<R$ use $\theta=u/(2x)$, so $q^\theta\le\sqrt t$. The double sum in (13) is now $O_k(\sqrt t\,(B+C/x))=o_k(A)$. Therefore $W(q<R)\ll_k Ax/u$. Together the bounds give $\log N\ll_k A\log A/\ell_3(A)$. If $A\ge\log N$ the claim follows directly. Otherwise this estimate forces $A\ge(\log N)^{1/2}$ for large $N$, whence $\log A\asymp\ell_2(N)$ and $\ell_3(A)\sim\ell_4(N)$. This proves (11). $\square$

**What this measures.** If the reference law is $U$ and an event of positive mass $v$ is compulsory, every law $\mu$ supported on it has $\operatorname{TV}(\mu,U)\ge1-v$ by testing that event. Further, $D_{\mathrm{KL}}(\mu\Vert U)\ge-\log v$ by subtracting the nonnegative divergence from the conditional law on the event. Both bounds are sharp for that conditional law. Apply this with $v=e^{-J}$. At fixed $k$, along any sequence of solutions tending to infinity, these compulsory internal volumes shrink to zero. This statement does not require the existence of such a sequence.

### MF.EX002 · A family that makes the valuation bound sharp {#MF.EX002}

There are odd integers with $k=2$ satisfying (6), every inequality (7), the actual equality (5) at 3 and $\sigma(N)/N<2$, for which

$$
 J\asymp D(N)=o(\log N).
$$

These are **nonsolutions**. They separate a bound on the reference volume from an assertion about the actual tuple. The construction puts many short donors at large primes. A much smaller set of primes with high exponents takes most of the logarithmic size. The column experiment allows the short donors to be used independently in every column.

**Construction.** Let $X$ grow, $t=\ell_2(X)$, $u=\ell_3(X)$ and $d=\lfloor\log_3(X/t)\rfloor$. Use $3^{3^d-1}$ and $13^1$. For each $2\le j\le d$ reserve a distinct prime $r_j$ of order $3^j$ for base 3. By Bang–Zsigmondy these exist, and

$$
 r_j\ge2\cdot3^j+1,\qquad \log r_j\le3^j\log3 .
$$

None is 13, where the order is 3. Exclude these reserved primes from both pools below. Here we use the [prime number theorem in arithmetic progressions](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/15.0_pp_358_396_Primes_in_arithmetic_progressions_II.pdf#page=1) only for the fixed class $1\bmod3$. In particular the reciprocal prime sum there on $[X^a,X^b]$ tends to $\tfrac12\log(b/a)$ for fixed $0<a<b$, by partial summation. Deleting $O(\log X)$ primes in such an interval changes this limit by $o(1)$.

1. For the lower pool take all primes $p\equiv1\bmod3$ in $[X^{9/20},X^{1/2}]$. Give each length $3^{b_p}$, the largest power of 3 at most $X/(pu)$. Write $M_j=\#\{p:b_p\ge j\}$. Thus $\sum_p 3^{b_p}\asymp X/u$.
2. Give $r_j$ exponent $f_j=3^{c_j}-1$. For $j\le(7/10)\log_3 X$ choose the smallest such exponent at least $M_j+d+1$. For larger $j$ put $f_j=2$. All $b_p,c_j$ are below $(7/10)\log_3 X$ for large $X$, since $3^{b_p}\le X^{11/20}$ and $f_j\ll\sqrt X$.
3. Put $n=3^d-1-\sum_p b_p-\sum_j c_j\asymp X/t$. Take $n$ more primes $p\equiv1\bmod3$ in $[n\log n,10n\log n]$ with exponent two. The same prime number theorem supplies enough choices.

The number $N$ is the product of these exact prime powers. The sums over $p$ in steps 1 and 3 refer to the lower pool. The sole odd exponent is at 13, giving (6). Every donor except 3 and 13 has base one modulo 3 and length a power of 3. By (3) the valuation of the entire divisor sum at 3 is exactly $3^d-1$. For $C_j=\#\{i:3^j\mid m_i\}$ we have $C_j\le f_j$ at $2\le j\le d$, since above the cutoff only the base 3 remains. Also $C_1\le 2n$. Now $B_{3^j}=\sum_{\nu\ge j} C_\nu$. For $\nu\ge2$ the distinct $r_\nu$ supply the required capacity, and the upper pool covers $C_1$. All other $D\ge3$ have $B_D=0$. This proves (7).

On the other hand, using $\log(p/(p-1))\le1/(p-1)$ and summing the geometric bound on $1/(r_j-1)$ gives

$$
 \frac{\sigma(N)}N\le
 \frac32\frac{14}{13}
 \exp\left(\frac1{12}+\frac12\log(10/9)+o(1)\right)<2.
$$

**Cost.** The reserved primes contribute
$\sum_j f_j\log r_j\ll X/u+d X^{7/10}+3^d\ll X/u$.
Indeed $\sum_j3^j M_j\ll\sum_p3^{b_p}$ by geometric summation. The lower pool contributes $\asymp X\log X/u$, the upper pool $O(n\log n)$. Thus $\log N\asymp X\log X/u$ and $D(N)\asymp X$.

At 3 set every off-diagonal first digit to one, at cost $O(n)$ by the preceding calculation. Elsewhere require every off-diagonal donor outside the upper pool to give zero. Its failure probability at $q$ is at most $g/(q-1)$ by (9), at most $1/2$ for the odd lengths and also for length two at $q\ge7$. By the grouping in (13) the cost is $O(\tau(m_i)(1+\log s))$ per such row. There are $O(\sqrt X)$ of them, each length a power of 3 or two, so this costs $o(X)$.

In the remaining column at any $q\ne3$, require exactly $b=v_q(N)$ of the $n'$ available upper donors to contribute one and the others zero. Here $n'\in\{n-1,n\}$ and $1\le b\le n'$. The probability is

$$
 \binom{n'}{b}(2/q)^b(1-2/(q-1))^{n'-b}.
$$

Since $\binom{n'}{b}\ge(n'/b)^b$, the cost is $O(n/q+b\log(2+bq/n))$. The first terms sum to $O(n)$. The second terms cost $O(n\log\log n)=O(X)$ on the upper pool. On the lower pool $bq/n\ll t/u$, so they cost $O((X/u)\log(2+t/u))=O(X)$. At 13 and the reserved primes use $b\le n$ and the bound on $\sum f_j\log r_j$. Thus $J\ll X$. The reverse bound follows from (11) under the verified hypotheses. $\square$

### MF.OBS002 · The endpoint for totals alone {#MF.OBS002}

For actual solutions at fixed $k$, whether $1+J\gg_k\log N$ holds for the event (8) remains open here. The example rules out deriving it from the indicated constraints alone. There are two ways to recover a full logarithm by retaining more of the internal arithmetic. Both use the same uniform sample space as (8). Each defines its own event. The costs overlap, so we use the bounds separately.

## Two internal tests with a full logarithmic cost

### MF.THM005 · Retaining just the shape of the rows {#MF.THM005}

Suppose at most $v_2(k)$ exponents equal one, as required by (6). Keep only the valuation array $Y$ of (8). Form $z_i=\prod_{q\mid N,\,q\ne p_i}q^{Y_{iq}}$. Require the same column totals, and for every $e_i\ge2$ require

$$
 d z_i=R_x(m_i)\quad\text{for some }d\mid k,\quad x\in\mathbb Z,\quad x\ge3 .
$$

We allow the row to choose any such $x$, independently of the other rows. At $e_i=2$ this asks if $4dz_i-3=(2x+1)^2$ for some allowed $d,x$. At an actual solution the omitted factors of the divisor sum of each prime power divide $k$, so this is compulsory. If the event has volume $e^{-J_{\mathrm{row}}}$, then for fixed $k$,

$$
 \boxed{J_{\mathrm{row}}\ge(1/2-o(1))\log N.}
$$

**Proof.** Fix $0<\theta<1/2$. For a row of length $m$ and any value $z$ of its product, the positive tails in (9) give

$$
 \Pr(z_i=z)\le \frac m z\prod_{q\mid z}\gcd(m,q-1).
$$

Indeed for $j>u$ the tail is $(g-1)q^{1+u-j}/(q-1)\le gq^{u-j}$, and for $j\le u$ the same bound is trivial. Multiply over the prime powers of $z$ and use $\prod q^{v_q(m)}\le m$.

Choose $1/2<\gamma<1-\theta$. For $g=\gcd(m,q-1)>q^\gamma$ write $q=1+lg$. Then $l<g^{1/\gamma-1}$. These exceptional primes together cost at most $\tau(m)m^{1/\gamma-1}\log m$ in the logarithm of the product. This is $O_\theta(m^\rho)$ for some $\rho<1$ on choosing $\gamma$ in terms of $\theta$. Here we use $\tau(m)\ll_\delta m^\delta$ for every $\delta>0$. For $p\ge2^{1/\delta}$ use $a+1\le 2^a\le p^{\delta a}$, and for each smaller prime take the finite supremum of $(a+1)p^{-\delta a}$. Thus

$$
 \Pr(z_i=z)\le\exp(O_\theta(m^\rho))z^{\gamma-1}.
$$

For all sufficiently large $e=m-1$ we have $e(1-\gamma-\theta)\ge2$. For the finitely many remaining $e\ge2$ take instead $\gamma=(1/2-\theta)/2$. The exceptional cost is bounded in terms of $\theta$ and $e(1-\gamma-\theta)>1$. Summing $z^\theta\Pr(z_i=z)$ over allowed $z$ now costs at most $\exp(O_{k,\theta}(m^\rho))$, since $z=R_x(m)/d\ge x^e/k$ and the series in $x$ converges uniformly in the two ranges.

There are at most $v_2(k)$ rows with $e=1$. On each, the moment estimate before (13) gives $\log\mathbb E z_i^\theta\ll_\theta 1+s^\theta$, using $g\le2$ and summing $q^{\theta-1}$ over distinct primes. The rows are independent **before** imposing column totals. Those totals imply $\prod_i z_i=\prod_{q\mid N}q^{a_q}\ge N$. Apply Markov's inequality to the product of the row moments with their row indicators. We obtain

$$
 J_{\mathrm{row}}\ge\theta\log N-O_{k,\theta}(1+s^\theta+\sum_i m_i^\rho).
$$

The error is $o(\log N)$. Indeed $\log N\ge\log(s!)$ gives $s=o(\log N)$, and for every $\eta>0$ we have $\sum m_i^\rho\le\eta\sum e_i+O_\eta(s)$ with $\sum e_i\le\log N/\log3$. Take the lower limit first, then let $\theta$ approach $1/2$. $\square$

### MF.THM006 · The unit left after cancellation {#MF.THM006}

At a receiver $q\mid N$ put $b=v_q(N)$, $a=v_q(kN)$ and $f_m(X)=R_X(m)/X^{m-1}$ for unit $X$. Write $i\ne i(q)$ for the rows other than the one based at $q$. Keep the **same samples modulo $q^{a+1}$**. A column passes if its entries admit some lifts $\widetilde X_i$ to modulus $q^{2a}$ satisfying

$$
 R_q(b+1)\prod_{i\ne i(q)} f_{m_i}(\widetilde X_i)
 \equiv k q^b\pmod{q^{2a}}. \qquad\text{(13a)}
$$

This is a projection. We count each short tuple once if it has any completion. No probability is charged for choosing the higher digits. The actual bases at a solution give such a completion by dividing (1) by the other prime powers. The right side has valuation $a$, so (13a) implies the exact column total in (8).

Let $e^{-J_{\mathrm{unit}}}$ be the volume passing at all $q\mid N$. For **every** odd $N>1$ and integer $k\ge2$,

$$
 \boxed{\displaystyle
 e^{-J_{\mathrm{unit}}}\le\frac{\prod_i e_i(e_i+1)}{N}
 \le\frac{\tau(N)^2}{N}.}
 \qquad\text{(13b)}
$$

Consequently $J_{\mathrm{unit}}\ge\log N-2\log\tau(N)\ge(1-o(1))\log N$, uniformly in $k$. There is also a bound for every size,

$$
 J_{\mathrm{unit}}\ge
 \left(1-\frac{\log6}{2\log3}\right)\log N.
 \qquad\text{(13c)}
$$

The information cost therefore has a logarithmic lower bound. The total variation lower bound is $1-e^{-J_{\mathrm{unit}}}$. Both concern the joint test, which already includes the valuation totals. At every solution the actual tuple belongs to the event, so its reference volume is positive.

**Local precision.** Condition on the first digit of every off-diagonal entry. For one such entry write $m=m_i$, $u=v_q(m)$ and $f=f_m$. All fractions below have unit denominators after cancellation. There are three cases.

- Outside the roots of $X^m=1\bmod q$, $f$ is a unit. Its residue modulo $q^j$ is determined by $X\bmod q^j$.
- On the class $X=1\bmod q$, $f$ has valuation $u$ and $f/q^u$ retains at least the input precision of $X$. Indeed if $v_q(X'-X)=j\ge1$, expand $R_X(m)=\sum_{n=1}^m\binom mn(X-1)^{n-1}$. In the difference the $n$th term for $n\ge2$ has valuation at least $u-v_q(n)+j+n-2\ge u+j$, since $q$ is odd. Multiplication by $X^{1-m}$ preserves the assertion.
- On any other root class, $f/q^u$ maps that residue class bijectively to the multiples of $q$ at **every** precision. In fact (3) gives $v_q(X'^m-X^m)=u+j$ for $v_q(X'-X)=j\ge1$, by applying it to the ratio of the two units. In $f=(X^m-1)/((X-1)X^{m-1})$ the change of denominator contributes only at valuation at least $u+1+j$. Thus the difference of the two values of $f/q^u$ has valuation exactly $j$. This gives injectivity at every precision, and both sets have equal size.

**Counting a column.** Suppose $t$ entries lie in nonidentity root classes. Let $U$ be the sum of $u$ over all root entries, including the identity classes. For the $t$ nonidentity roots write $\lambda_i=v_q(f_{m_i}(X_i))-u_i$, capped at $a+1$. The last case above shows these are independent with mass $(1-1/q)q^{1-j}$ at $j=1,\ldots,a$. Overflow cannot pass. The valuation condition is

$$
 U+\sum_{i=1}^{t}\lambda_i=a,
$$

where we have numbered the $t$ entries locally. In particular $t\le a$ on a pass.

When $t>0$ put $h=\max_i\lambda_i$. On the valuation event, after division by $q^a$ the left side of (13a) is determined modulo $q^{a+1-h}$. An entry of depth $h$ has its remaining unit uniform at precisely that precision, conditional on the depths. Therefore the conditional probability of a match is $1/\varphi(q^{a+1-h})$. This condition also suffices. Hold all other lifts fixed. The bijection on a class of depth $h$ supplies all further digits of that unit through precision $a$ by varying the input through precision $a+h\le2a$. For $t=0$ the first two cases determine the unit through precision $a$ directly. Thus one can conduct the entire test on the original digits.

For $t>0$ write $S=\sum\lambda_i$. The passing fraction at the prescribed first digits is at most

$$
 \frac{q^{-a}}{1-1/q}
 \mathbb E\big[\mathbf1_{S=a-U}q^{h-1}\big]
 \ \le\ t q^{-a}.
$$

Indeed $q^{h-1}\le\sum_i q^{\lambda_i-1}$. For a given summand, condition on all the other depths. At most one value $1\le j\le a$ remains possible, and its mass times $q^{j-1}$ is $1-1/q$. This argument includes collisions of any multiplicity.

**Putting the columns together.** Write $U_q=\sum_{i\ne i(q)}v_q(m_i)$. If $U_q<a$, every passing first-digit pattern has $t\ge1$, hence the column costs at least $-\log(a q^{-a})$. Since $a\ge b\ge1$, $a q^{-a}\le b q^{-b}$. For the exceptional columns $U_q\ge a$ bound the passing fraction by one. The entire loss from omitting them satisfies

$$
 \prod_{q:\,U_q\ge a_q}q^{v_q(N)}
 \le\prod_{q\mid N}q^{U_q}\le\prod_i m_i=\tau(N).
$$

Independence of the columns now proves (13b). The divisor bound in [MF.THM005](#MF.THM005) gives the asymptotic conclusion. Finally $e(e+1)\le6^{e/2}$ for every positive integer $e$. Check 1 and 2, then use $(e+2)/e\le2$ for $e\ge2$. Since $N\ge3^{\sum e_i}$ this gives (13c). $\square$

**A test at 45.** At $q=3$, $k=2$, the two residues $8,17\bmod27$ give valuation two in $1+X$. To pass (13a) one needs $13(1+X^{-1})\equiv18\bmod81$, equivalently $5X\equiv13\bmod81$. Its unique solution $35\bmod81$ reduces to $8\bmod27$. The column volume drops from $2/18$ to $1/18$. At 5 the valuation already fails. Neither calculation uses a prime outside 45.

![Two of the eighteen residues modulo 27 have the correct valuation. Just one admits a lift satisfying the full unit equation.](../Figures/forest-unit.svg)

*The unit still matters.* Each short residue has the same reference weight. A single compatible lift keeps the whole short residue in the projected event.

## How much of a prime exchange survives? {#forest-exchange}

### MF.EX004 · Both tests on one tuple {#MF.EX004}

Fix $k=2$. In each column write $F$ for a wrong valuation, $V$ for the right valuation alone and $U$ for a successful unit test. The tests are nested. Every unit pass already has the right valuation. A location in our arithmetic volume has just **one** of the three letters at each prime.

At $45=3^2\cdot5$ the two column counts in this order are $(16,1,1)$ and $(20,0,0)$. At the physical inputs $5,3$ the letters are $F,F$. Replacing five by thirteen gives $117=3^2\cdot13$. We keep the lengths and the whole reference column at three. The physical input there changes to thirteen. It still fails, since $14$ has no factor three. At thirteen, $R_3(3)=13$ has the required valuation. The unit test fails. Indeed $\sigma(117)=182$, compared with $234$.

**Reconstruct the table.** At thirteen we sample one of the $156$ units modulo $169$. The two roots of $1+X+X^2$ modulo thirteen are $3,9$. Each has just one lift with valuation at least two by simple lifting. This leaves $24$ with valuation exactly one. For the unit, (13a) reduces to

$$
 14(1+X+X^2)=26 X^2\bmod169 .
$$

Of the thirteen lifts of each root exactly one works, since the derivative is unchanged modulo thirteen. Substitution gives $35,107$. The independent columns at three and thirteen therefore give the following counts. Read the rows and columns in the order $F,V,U$.

$$
 \begin{pmatrix}16\\1\\1\end{pmatrix}
 \begin{pmatrix}132&22&2\end{pmatrix}
 =
 \begin{pmatrix}
 2112&352&32\\
 132&22&2\\
 132&22&2
 \end{pmatrix}.
$$

Of $2808$ assignments, $48$ pass both valuation tests. Exactly two of these pass both unit tests. The chance of meeting the unit requirement is $(48/2808)(2/48)=1/1404$. This is a conditional multiplication on **one** board. The actual tuple gives $F,V$.

**Now exchange the two reports.** Transpose the table. This action compares reported letters, even though the underlying residue rings have different sizes. The diagonal and every unordered pair total stay fixed. Keeping only valuation passes gives a signed difference of $-120/2808$ between the prime marginals. Keeping only unit passes gives $+120/2808$. For either binary observation the absolute difference is also the total variation under exchange. Keeping both answers gives

$$
 \frac{|352-132|+|32-132|+|2-22|}{2808}
 =\frac{340}{2808}=\frac{85}{702}.
$$

That exceeds even the sum of the two separate distances. Pooling cells before taking absolute values cancels opposite displacements.

![Rows for three and columns for thirteen. The three off-diagonal imbalances are 220, 100 and 20 among 2808 tuples. Each single pass test sees only 120.](../Figures/forest-swap.svg)

*The report from the same sample.* The gold cells have more assignments than their transposes. The arrows point to the cells with fewer. A report that keeps only the two pass bits as separate averages loses the pairing.

### MF.LEM009 · The sharp loss for nested reports {#MF.LEM009}

Take $r\ge1$ nested tests. Record the number of initial tests passed, with outcomes $0,\ldots,r$. For **independent** columns with respective laws $p,q$, put $d_i=p_i-q_i$, $a_i=\sum_{j=0}^i d_j$ and $\delta=\max_{i<r}|a_i|$. Thus $\delta$ is the largest exchange defect seen at any one threshold. Let $D$ be the total variation under exchange of the two complete reports. Then

$$
 \boxed{\delta\le D=\sum_{i<j}|p_i q_j-p_j q_i|
 \le\sum_{i<r}(2-q_i-q_{i+1})|a_i|
 \le(2r-1)\delta.}
 \qquad\text{(13ba)}
$$

**Proof.** Each threshold is a projection. Off the diagonal each reflected pair contributes the absolute value of its difference. Write the determinant as $d_i q_j-d_j q_i$ and sum the triangle bound to get $\sum_i(1-q_i)|d_i|$. Now $d_i=a_i-a_{i-1}$ with $a_{-1}=a_r=0$. Each interior $q_i$ is subtracted twice and each endpoint once. This proves (13ba).

**Exact envelope.** Write $d=\|p-q\|_{\mathrm{TV}}$ for the distance between the single reports. Under a cap $\delta$ on every threshold difference the largest possible $D$ is
$
 1-(1-r\delta)_+(1-(r-1)\delta)_+ .
$
For $\delta\le1/r$ let $H=1-r\delta$, $z=r\delta-d$. The endpoint bounds on $|d_i|$ are $\delta$, the interior bounds are $2\delta$. Their total slack is $2r\delta-2d=2z$, so $z\ge0$ and each $|d_i|\ge(\delta-2z)_+$. With $t_i=\min(p_i,q_i)$ the overlap of the two product laws is at least
$
 \left(\sum_i t_i\right)^2+\sum_i t_i|d_i|
 \ge (H+z)^2+(H+z)(\delta-2z)_+
 \ge H(H+\delta).
$
Indeed each off-diagonal cell contains at least $t_i t_j$ in common. A diagonal cell contributes $p_i q_i=t_i^2+t_i|d_i|$. The final surplus for $z\le\delta/2$ is $z(\delta-z)$, and for larger $z$ the square alone suffices. Subtract the overlap from one.

For attainment on abstract columns choose $a_i=(-1)^i\delta$ for $0\le i<r$, with $0<\delta\le1/r$. For $i>0$ put the positive part of $d_i$ in $p_i$ and its negative part in $q_i$. Complete with $p_0=1-(r-1)\delta$, $q_0=1-r\delta$. Indeed the sum of the absolute differences is $2r\delta$ and $d_0=\delta$. The two product laws can overlap only at $(0,0)$. Consequently $D=(2r-1)\delta-r(r-1)\delta^2$. This attains the envelope. For a larger cap the same construction at $1/r$ attains one. The slope at zero is $2r-1$. $\square$

With two tests write $q=(f,v,u)$, $p=(f+a,v-a-b,u+b)$. The sharper estimate

$$
 2D\le (2+|f-u|)|a+b|+(1+v)|a-b|
$$

is exact if $a=b$ or $a=-b$. In fact twice the three signed differences, in order $FV,FU,VU$, form the vector

$$
 (a+b)(1+f-u,u-f,-1+f-u)+(a-b)(v,1-v,v).
$$

Take absolute values and sum. In [the example at 117](#MF.EX004), $a=b=5/117$ and $f-u=5/6$. The ratio of the joint defect to either threshold defect is exactly $17/6$.

### MF.PROP006 · The factor three on arithmetic columns {#MF.PROP006}

The ratio $D/\delta$ in (13ba) can approach three on the actual **CRT experiments** for two internal primes. The candidates used here satisfy the Euler parity condition for $k=2$. They fail the divisor equation.

Take $N=3^b q$ with $b=3^j-1$, $j\to\infty$ and a prime $q\equiv13\bmod36$ with $q\sim4\cdot3^{b-1}$. Such a choice follows from the [prime number theorem in a fixed progression](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/15.0_pp_358_396_Primes_in_arithmetic_progressions_II.pdf#page=1), applied to this reduced class in every interval $[X,(1+\epsilon)X]$ at fixed $\epsilon>0$. Put $t=3^{-b}$. At three, the single nonidentity root of the length-two row gives valuation rate $t$ by (9), then unit rate $t/2$ by (13a) since the full depth leaves one unit digit. At $q$, $\gcd(3^j,q-1)=3$ because $q\equiv4\bmod9$. The two nonidentity roots give rates $2/q$ and $2/(q(q-1))$. Therefore the differences of $F$ and $U$ probabilities, in the notation after (13ba), satisfy
$
 a=2/q-t\sim t/2,\qquad b'=t/2-2/(q(q-1))\sim t/2 .
$
Here $b'$ denotes the second difference to avoid confusing it with the exponent. The three signed cell differences are $t+o(t)$, $-t/2+o(t)$ and $o(t)$ by the vector formula. Thus $D/\delta\to3$. At the physical input $q$ the column at three fails since $q+1$ is prime to three.

**Finite case with exactly equal displacements.** Take primes $p,q$ with $q=2p(p-1)+1\equiv1\bmod3$, $p$ odd, and $N=p^2q$. The rates at $p$ are $1/p^2$ and $1/(p^2(p-1))$, by the same calculation with one remaining unit digit. At $q$ the previous rates are unchanged. The sums of the two rates agree across the primes, so both endpoint displacements equal $(2p-1)/(p^2q)$. The exact ratio is $3-1/(p(p-1))$ by the two-test equality following (13ba). The pair $3,13$ gives $17/6$. The pair $1000723,2002891044013$, verified by trial division through each square root, gives a ratio greater than $3-10^{-12}$. The limit above requires no infinitude assertion for such pairs. $\square$

### MF.THM020 · Asking again without the prime names {#MF.THM020}

Keep the two answers drawn once. Independently at each question, report the first answer with probability $w$, the second otherwise. Hide the choice. Compare this word law with the law obtained by first interchanging the reports. Both laws are exchangeable in the **times** of the questions. This leaves room for a measurable defect in the **prime** exchange.

For $h\ge1$ let $B_h$ be the total variation between the binomial laws of parameters $(h,w)$ and $(h,1-w)$. Set $c_h=|w^h-(1-w)^h|$, $d=\|p-q\|_{\mathrm{TV}}$. The observed exchange defect is exactly

$$
 \boxed{D_h=c_h d+(B_h-c_h)D.}
 \qquad\text{(13bb)}
$$

**Proof.** A constant word of letter $i$ has signed change $(w^h-(1-w)^h)(p_i-q_i)$. A word using two letters $i<j$ and containing $t$ copies of $i$ has change

$$
 (p_iq_j-p_jq_i)(w^t(1-w)^{h-t}-w^{h-t}(1-w)^t).
$$

There are $\binom ht$ words of that type. The two endpoints account for $c_h$ of the binomial distance. Sum the remaining terms using (13ba). $\square$

Thus equal weights hide the exchange forever. At $0<w<1$ with $w\ne1/2$, the two sample frequencies concentrate on different sides of one half in the binomial comparison. Hence $B_h\to1$, $c_h\to0$, and $D_h\to D$. At either endpoint only one report is ever seen, giving $d$. For one or two questions $B_h=c_h$. The third question is the first that can add the off-diagonal term. At $117$ and $w=3/4$ this gives $c_3=13/32$, $B_3-c_3=9/32$ and $d=240/2808$. Repeated questions need no new arithmetic digits. The [all-pass probability](#MF.THM015) measures a different event on the same board.

<!-- forest-answers -->

## How much of the divisor loss is necessary?

Let $\beta_q^*$ denote the passing fraction in (13a), and measure the excess volume over $1/N$ by

$$
 A_q=q^{v_q(N)}\beta_q^*,\qquad
 \mathcal L=\log N-J_{\mathrm{unit}}=\sum_{q\mid N}\log A_q .
$$

An empty column gives $\mathcal L=-\infty$. A bound $\mathcal L\le C_k$ would say that at most a constant times $1/N$ of the original assignments survive. We keep (13a) unchanged throughout. There are two ways to exceed that scale. A value at 3 can have many preimages. At many different primes, several donors can compete to supply the last missing power. We first count these effects separately.

### MF.LEM003 · The two local contributions {#MF.LEM003}

Fix $q\mid N$, put $b=v_q(N)$, $a=v_q(kN)$ and use the first digits and depths of [MF.THM006](#MF.THM006). Split $A_q=T_q+Z_q$ according as the number $t$ of nonidentity roots is positive or zero. Put $M=\max_i m_i$, $s=\omega(N)$ and $\Omega=\sum_i e_i$. A sum over $i$ at $q$ omits the diagonal. Then

$$
 \begin{aligned}
 T_q&\le q^{b-a}\mathbb E[t\,\mathbf1_{t\le a}]
      \le\min(b,s-1),\\
 Z_q&\le \min\left(q,\frac{q}{q-1}\#\{i:q\mid m_i\}\right)
                 &&(q\ge5),\\
 A_q&\le\frac{2\Omega}{q-1} &&(q\ge5),\\
 Z_3&\ll s\sqrt M &&(3\mid N).
 \end{aligned} \qquad\text{(13d)}
$$

**Competing donors.** The bound on $T_q$ follows by averaging the conditional estimate $tq^{-a}$ over the first digits, with $t>a$ impossible. In the reverse direction, suppose $q$ divides none of the off-diagonal lengths and $a=b$. Then

$$
 A_q\ \ge\
 \mathbb E\left[t(1-1/q)^{t-1}\mathbf1_{1\le t<b}\right].
 \qquad\text{(13e)}
$$

Indeed for $1\le t<b$ choose one depth $b-t+1$ and set all others to one. The $t$ choices are disjoint because the maximum is unique. The geometric mass of the deepest entry times the exact conditional unit probability is $q^{-b}$. Each of the other entries supplies $1-1/q$. This explains the factor $t$ without charging the same sample twice.

**The identity class away from 3.** If $t=0$ and the pattern can pass, the identity entries with $q\mid m_i$ supply exactly $a$ valuation units. Call these entries active. For one of them put $Y=X^{-1}=1+qz$ and $m=m_i$. We have

$$
 \frac{f_m(X)}{m}=\frac{R_Y(m)}m
 =1+qG_{m,q}(z),\qquad
 G_{m,q}(z)=\sum_{n=2}^m
 \binom{m-1}{n-1}\frac{q^{n-2}}{n} z^{n-1}.
$$

The coefficients have denominators prime to $q$ after cancellation. For $q\ge5$ every term from $n=3$ onwards vanishes modulo $q$, while the linear coefficient $(m-1)/2$ is a unit. Thus $G_{m,q}$ permutes every residue ring modulo $q^j$. Indeed its difference quotient is always a unit. Conditional on the first digits, fixing the other entries leaves at most a $q^{1-a}$ fraction of this entry after the unit test. The probability of any active entry is at most $\#\{i:q\mid m_i\}/(q-1)$. This proves the bound for $Z_q$. Also $\mathbb E t=\sum_i (g_{iq}-1)/(q-1)$ for $g_{iq}=\gcd(m_i,q-1)$. Since $g_{iq}-1+q\mathbf1_{q\mid m_i}\le2e_i$ (if $m_i=q$ use $g_{iq}=1$, otherwise a multiple exceeds or equals $2q$), the estimate for $A_q$ follows.

**The exceptional prime 3.** For an active entry put $G=G_{m,3}$. Now $G(z)\equiv z+z^2\bmod3$ as polynomials. To compute its concentration put $n=a-1$. Given one preimage $w$ of a target modulo $3^n$, all others satisfy

$$
 (z-w)D(z,w)\equiv0\pmod{3^n},\qquad
 D(z,w)=\frac{G(z)-G(w)}{z-w}\equiv1+z+w\pmod3 ,
$$

where the quotient is polynomial. For fixed $w$, both factors permute residues as functions of $z$. One must vanish modulo $3^{\lceil n/2\rceil}$. Thus a prescribed value has probability at most $2\cdot3^{-\lceil n/2\rceil}$. With a single active entry $3^a\mid m$, so the scaled contribution is $O(\sqrt M)$.

With two or more active entries use two independent samples. For independent uniform $z,w$ and the **same** polynomial $G$, the pair $(z-w,D(z,w))$ is uniform modulo $3^n$. In fact after fixing $v=z-w$, the second coordinate $D(w+v,w)$ is linear modulo 3 with slope 2 and hence permutes every higher residue ring. The collision probability is therefore

$$
 \Pr(G(z)=G(w)\bmod 3^n)
 =\left(1+\tfrac23 n\right)3^{-n}.
$$

To see this, condition on the valuation of the first factor, treating zero modulo $3^n$ separately. Equivalently this probability is $\sum_x\Pr(G(z)=x)^2$, the sum of the squared masses. For **different** active entries the probability of a prescribed product of their normalized units is bounded by the geometric mean of their collision probabilities by Cauchy–Schwarz. Inversion and multiplication by a unit permute the unit classes. Thus in this case the scaled cost in volume is $O(a)$, and $a\le s\log_3 M$. Averaging proves (13d), including $a=1$ where reduction modulo one is trivial. $\square$

### MF.EX003 · Unbounded loss on just two primes {#MF.EX003}

For $k=2$ there are odd candidates supported on $\{3,13\}$ with

$$
 \boxed{N e^{-J_{\mathrm{unit}}}=3^{b/2}/12,\qquad
 b=v_3(N)\longrightarrow\infty.}
 \qquad\text{(13f)}
$$

**Proof.** Take $b=6j+2$, $j\ge0$, $n=3^b$ and $G=G_{n,3}$. Since $G'(z)\equiv1+2z\bmod3$, there is a unique critical residue $z_*$ modulo $3^b$ with $G'(z_*)\equiv0\bmod3^b$, by successive linear lifting. Choose a positive integer $w$ satisfying

$$
 w\equiv2\pmod4,\qquad
 R_3(b+1)w(1+3G(z_*))\equiv2\pmod{3^b}.
$$

The coefficient is a unit at 3, so CRT applies. Put $m=nw$ and $N=3^b13^{m-1}$. These exponents obey (6). The actual 3-column valuation is also correct by (3). Yet $\sigma(N)/N<(3/2)(13/12)<2$.

At 3 the nonidentity first digit already overshoots, since $m$ is even and $v_3(m)=b$. On the identity class put $Y=X^{-1}=1+3z$. Then $Y^n\equiv1\bmod3^{b+1}$. Splitting $R_Y(nw)$ and dividing by $3^b$ leaves $w(1+3G(z))\bmod3^b$. Thus the remaining condition is $G(z)\equiv G(z_*)\bmod3^{b-1}$. In the preceding difference quotient, $D(z_*,z_*)=G'(z_*)$ vanishes modulo $3^b$, and $D(\,\cdot\,,z_*)$ preserves valuations of differences. Consequently the condition is exactly $z\equiv z_*\bmod3^{b/2}$. The 3-column fraction is $1/(2\cdot3^{b/2})$.

At 13, $\gcd(b+1,12)=3$. The two nonidentity roots among twelve units each give conditional fraction $13^{-(m-1)}$ by the single-depth calculation. An identity contribution of $v_{13}(b+1)$ is too small since $m\ge3^b$. Thus $A_{13}=1/6$, proving (13f). $\square$

For $b=8$ one may take $w=2666$ and $N=3^8\,13^{17491625}$. The normalized volume is $27/4$. Increasing $b$ by six and choosing the new $w$ multiplies the normalized volume by 27.

![Four exact projected volumes on a logarithmic scale. The excess over the reference grows by a factor of 27 each step.](../Figures/forest-loss.svg)

*The support stays fixed.* Each point measures a different integer using the same two primes. The vertical scale shows $\log N-J_{\mathrm{unit}}$ in nats. The horizontal line at zero is the proposed $1/N$ volume with constant one.

### MF.THM007 · Saving one divisor factor {#MF.THM007}

For fixed $k$, suppose at most $v_2(k)$ exponents are odd. This includes every solution. Then for the **unchanged** projection,

$$
 \boxed{J_{\mathrm{unit}}\ge\log N-\log\tau(N)-O_k(1).}
 \qquad\text{(13g)}
$$

There is a further saving as $s$ grows. Use the notation

$$
 x=\log s,\qquad y=\log\log s,\qquad
 B_*=\frac{s^{2/3}}{x^{1/3}y^{2/3}},\qquad
 W(s)=B_*xy=s^{2/3}x^{2/3}y^{1/3}.
$$

For sufficiently large $s$ the lower bound is $\log N-\log\tau(N)+c_k W(s)$ for some $c_k>0$. The proof compares the number of eligible donors with the valuation the receiver can actually absorb.

**Step 1. The loss from the identity class.** Write $F_q=\max(1,T_q)$ and define

$$
 V=\sum_{m_i>s^{5/4}}\log m_i .
$$

Since $A_q\le F_q(1+Z_q)$, it suffices to subtract the sum of $\log(1+Z_q)$ from the savings $\sum_{q\mid N}\log((b_q+1)/F_q)$, where $b_q=v_q(N)$. We claim

$$
 \sum_{q\mid N}\log(1+Z_q)
 \le \tfrac12\log M+O_k\left(s^{2/3}+V/x\right).
$$

The prime 3 costs at most $\tfrac12\log M+O(\log s)$ by (13d). The remaining primes below $s^{2/3}$ together cost $O(s^{2/3})$ by $\sum_{q\le z}\log q\ll z$. At most $v_2(k)$ columns have $b_q=1$, each costing $O(\log s)$ away from 3.

For $q\ge s^{2/3}$ with $b_q\ge2$ let $H_q,R_q$ count the off-diagonal lengths divisible by $q$ above and at most $s^{5/4}$, respectively. A length in the latter range cannot contain $q^2$. A pass with $t=0$ therefore requires one of the $H_q$ entries to be at the identity or at least two of the $R_q$ entries there. Independence of first digits and the conditional bound $q^{1-a_q}$ give

$$
 Z_q\ll H_q+R_q^2/q,\qquad
 \log(1+Z_q)\ll H_q+R_q/\sqrt q .
$$

Now $\sum H_q\le 3V/(2x)$ by counting prime divisors. Also $\sum R_q\le s$ because two such primes would have product greater than $s^{5/4}$. This proves the claim.

**Step 2. A column cannot keep its whole budget.** When $q\nmid k$ we have

$$
 \log((b+1)/F_q)\gg_k\sqrt{\log(2b)/b},\qquad b=b_q .
 \qquad\text{(13h)}
$$

Indeed $t$ is a sum of independent Bernoulli variables of probabilities $(g_{iq}-1)/(q-1)$. At most $v_2(k)$ of them can exceed $1/2$, since an odd length has gcd at most $(q-1)/2$ with $q-1$. We bound $\mathbb E[t\mathbf1_{t\le b}]$. For large $b$ put $d=\sqrt{b\log b}/100$. If $\mathbb E t\le b-d$ we are done. Otherwise independently retain each success with probability $(b-d)/\mathbb E t$ to obtain $t'\le t$ of mean $b-d$.

Give outcomes weights proportional to $\exp(z t')$ for $0\le z\le\lambda=16d/b$. Under these weights the trials are still independent and an original probability $p$ of a thinned success becomes $p e^z/(1-p+p e^z)$. The new mean lies between $b-d$ and $2b$. All but at most $v_2(k)$ probabilities are at most $0.6$ for large $b$. The variance, which is the derivative of the mean by the displayed probability formula, thus lies between $b/4$ and $2b$. At $\lambda$ the mean lies in $[b+3d,b+31d]$. Chebyshev's inequality gives tilted probability at least $1/2$ to $b<t'\le b+34d$ for large $b$. Undoing the weights and using $\mathbb E e^{\lambda t'}\ge e^{\lambda(b-d)}$ gives

$$
 \Pr(t>b)\ge\tfrac12 e^{-560d^2/b}\ge d/b .
$$

Thus $\mathbb E[t\mathbf1_{t\le b}]\le b-d$ in this case too. Use $F_q\le b$ on the bounded range to obtain (13h).

**Step 3. How many rows can often contribute?** Put $H=\#\{i:\log m_i>xy/16\}$. Every other length has $\tau(m_i)\le s^{1/6}$ for large $s$. Indeed primes below $\sqrt x$ contribute $O(\sqrt x\log x)=o(x)$ to $\log\tau(m_i)$. The sum of the exponents on the remaining primes is at most $x/8$, so their contribution is at most $(x/8)\log2$.

In any one row the sum over columns of its nonidentity probabilities is at most $\tau(m_i)(1+\log s)$ by the grouping after (13). Thus outside the $H$ rows this sum over the whole array is $O(s^{7/6}(1+\log s))$. In at least half the columns the contribution of those rows to $\mathbb E t$ is at most $s^{1/3}$ for large $s$. There $F_q\le L=H+s^{1/3}$. Discard the finitely many primes of $k$ and the single column with a chosen maximal length $M$. For these remaining columns, if $b\ge2L$ the saving is at least $\log2$. Otherwise (13h) gives a saving $\gg_k\sqrt{x/L}$ since $\log L\ge x/3$. Together they save $\gg_k s\sqrt{x/L}$.

There is a second estimate for the same savings. Since $F_q\le s$, each row with $m_i>s^{5/4}$ saves at least $(\log m_i)/5$ in its own column. On the chosen maximal column use instead $\log M-x$. On all other columns take half of each estimate, which avoids double counting. After subtracting the bound in Step 1, for large $s$ we obtain

$$
 \log\tau(N)-\mathcal L
 \ \ge\ c_k'\left(V+s\sqrt{\frac{x}{H+s^{1/3}}}\right)-O_k(s^{2/3}).
$$

Here $\log M-x-\tfrac12\log M\ge(\log M)/10-x$ pays for the exceptional column, and the term $O_k(V/x)$ is absorbed. If $H\ge B_*$ use $V\ge Hxy/16$ for large $s$. Otherwise $H+s^{1/3}\le2B_*$ and the second term is at least $W(s)/\sqrt2$. This proves the saving. For bounded $s$, (13d) gives $A_q\ll s$ away from 3 and $A_3\ll s\sqrt M$. Since $M\le\tau(N)$, enlarging the constant proves (13g) throughout. $\square$

### MF.THM008 · Sharpness without the exceptional prime {#MF.THM008}

For every sufficiently large integer $s$ there is an odd $N$ with $s$ distinct primes, $3\nmid N$, $k=2$, satisfying (6) and all of (7), with

$$
 \log\tau(N)-\mathcal L\ll W(s),\qquad \log\tau(N)\asymp s\log s .
 \qquad\text{(13i)}
$$

Thus $\mathcal L=(1-o(1))\log\tau(N)$ on this family. The saving $W(s)$ in [MF.THM007](#MF.THM007) has the right order under these numerical constraints. The candidates have $\sigma(N)/N<2$. The mechanism is the number of choices of a deepest donor in (13e).

**A pool of primes.** We need more than $2s$ distinct primes $q>s^3$ with $q\equiv3\bmod4$, whose numbers $(q-1)/2$ all divide one odd $L_0$ with $\log L_0=O(xy)$. Here $x,y$ are as in MF.THM007. We give the construction since the size of this common multiple matters.

Use the progression estimate of [Pomerance and Shparlinski, Lemma 1](https://math.dartmouth.edu/~carlp/Componentsfinal.pdf#page=3), a form of the Alford–Granville–Pomerance theorem. For large $X$ there are $O(1)$ exceptional integers greater than $\log X$. For $h\le X^{1/4}$ divisible by none of them, each reduced class modulo $h$ contains $\gg X/(\varphi(h)\log X)$ primes up to $X$.

Set $Y=Cxy$ for a sufficiently large absolute constant $C$ and $X=\exp(100Y)$. Take $L$ to be the product of the primes in $(Y,2Y]$. By the prime number theorem $\log L\le 2Y$ and $\tau(L)\ge s^5$ for large $s$ on choosing $C$ large. For each exceptional integer dividing $4L$ remove one of its odd prime factors from $L$. This deletes only $O(1)$ prime factors and leaves at least $s^4$ divisors. Some dyadic interval $[D,2D)$ contains $\gg s^4/Y$ of them.

For each such $d$ the modulus $4d$ is eligible and the class $1+2d$ is reduced. Even after deleting all primes at most $s^3$, there are $\gg X/(D\log X)$ primes $q=1+2jd$ with $j$ odd. There are at most $X/D$ possible $j$ in total. Thus a single odd $j$ works for $\gg s^4/(Y\log X)>2s$ distinct $d$, giving distinct primes. Take $L_0=jL$.

**Lengths.** Choose an even $B\sim B_*$ and put $r=\lfloor 2B-24\sqrt{B\log B}\rfloor$. Multiply $L_0$ by $B+1$ and by an odd integer in $[s^3,s^3+2]$, calling the product $P$. By [Linnik's theorem](https://arxiv.org/abs/0906.2749) there exists a prime

$$
 Q\equiv 1+4P\pmod{8P},\qquad \log Q\ll\log P\ll xy.
$$

Put $m=(Q-1)/4$. It is an odd multiple of $P$. Of the pool primes at most $O(\log m/\log s)=O(y)$ divide $m$. Delete those and select $s-1$ remaining primes. None equals $Q$, since $Q\equiv1\bmod4$. Give $r$ of the selected primes length $m$, give the others length $B+1$, and give $Q$ length $2m$. As always the exponent is one less than the length.

The only odd exponent is $2m-1\equiv1\bmod4$ at $Q$, as (6) requires. All lengths divide $2m$. Every nonzero demand in (7) is at a divisor of $2m$ and is at most $s\tau(2m)\le2s\sqrt{2m}\le2m-1$ for large $s$ since $m\ge s^3$. Thus the capacity at $Q$ suffices for all the inequalities (7). This is only an aggregate capacity check. It does not allocate actual primitive divisors to donors. All primes exceed $s^3$, so the divisor ratio is at most $(1+1/(s^3-1))^s<2$.

**Passing volume.** No support prime divides any length. At a pool column $q$, each available length $m$ has gcd $(q-1)/2$ with $q-1$, by the common multiple and oddness. The probability of a nonidentity root is $1/2-1/(q-1)$. The row at $Q$ contributes at most one to $t$, and all the short lengths together have expected contribution $O(sB/s^3)$. Therefore

$$
 \mu=\mathbb E t=B-12\sqrt{B\log B}+O(1),\qquad
 \Pr(t\ge B)\le B^{-3}
$$

for large $B$. For the tail use $\mathbb E e^{zt}\le\exp(\mu(e^z-1))$ by independence, with $z=4\sqrt{\log B/B}$ and $e^z-1\le z+z^2$ for small positive $z$. In (13e) the target is at least $B$. Discarding $t\ge B$ loses at most $sB^{-3}$ in the mean, and $(1-1/q)^{t-1}\ge1-s/q$ for $t\ge1$. Thus every pool column has $A_q\ge B-O(\sqrt{B\log B})$.

At $Q$, the $r$ rows of length $m$ alone give mean at least $r(m-1)/(4m)$. Here $t\le s-1<2m-1$, so (13e) gives $A_Q\gg B$. Hence

$$
 \log\tau(N)-\mathcal L
 \ll s\sqrt{\log B/B}+(r+1)\log(2m)
 \ll W(s).
$$

The first term pays for the length $B+1$ rows and the second for the long rows. Also $\log\tau(N)\sim s\log B\sim(2/3)s\log s$, completing the proof. $\square$

### MF.COR003 · A range with no divisor loss {#MF.COR003}

If $\Omega\le s\log s/10$, then $J_{\mathrm{unit}}\ge\log N$ for all sufficiently large $s$. In this range $J_{\mathrm{unit}}\ge\log N-O(1)$ at every size, with an absolute constant.

**Proof.** By (13d) the column at 3, if present, contributes at most $O(s\sqrt{\Omega+1})$ to the product of the $A_q$. For the $l\in\{s-1,s\}$ other primes the product is at most $(2\Omega)^l/\prod_{j=1}^l(p_j-1)$, where $p_j$ here denotes the $j$th prime in increasing order. The prime number theorem and Stirling's formula give

$$
 \left(\prod_{j=1}^l(p_j-1)\right)^{1/l}
 =(1+o(1))\,l\log l/\exp(1).
$$

Indeed the average of $\log j$ is $\log l-1+o(1)$ and that of $\log\log j$ for $j\ge2$ is $\log\log l+o(1)$ by splitting at $l/\log l$. The exponential decay therefore absorbs the polynomial factor. For bounded $s$ the hypothesis bounds $\Omega$, so (13d) suffices. $\square$

### MF.OBS003 · The additive question on solutions {#MF.OBS003}

For odd candidates the additive estimate fails, even at $k=2$. For **actual solutions** it remains open here whether $\mathcal L\le C_k$. In a sequence of solutions at fixed $k$ with $\mathcal L$ unbounded above one could pass to a subsequence with $s\to\infty$ and $\Omega>s\log s/10$. Indeed for fixed $s$ every $m_i$ has $v_3(m_i)\le s+\omega(k)$, because the distinct orders $3,9,\ldots,3^{v_3(m_i)}$ require distinct primitive primes in $kN$ by (5). Thus at 3 a pass with $t=0$ requires $a\le s(s+\omega(k))$ and otherwise $T_3\le s$. All other columns are bounded in terms of $s$ by (13d). Apply [MF.COR003](#MF.COR003) to conclude. An argument for the remaining range must use further arithmetic of the actual donors.

## Where the primitive divisors actually go

At 19 the base 5 has order nine and the base 7 has order three. Both donors of length nine can pay the same receiver, but their payments come from different factors. In full,

$$
\begin{array}{c|cc}
p & \Phi_3(p) & \Phi_9(p)\\ \hline
5 &31&19\cdot829\\
7 &3\cdot19&3\cdot37\cdot1063
\end{array}
$$

Here $\Phi_d$ is the $d$th cyclotomic polynomial. The two rows together require $19^2\mid kN$ and $3^2\mid kN$. The two threes in the second row are accounted for by lifting at the identity. Neither is primitive. These are local calculations on two donors. We make no assumption that they extend to a solution.

![The order-nine factor for 5 and the order-three factor for 7 meet at 19. Two lifted threes occur in the row at 7.](../Figures/forest-allocation.svg)

*Two orders at one prime.* Each factor keeps its own multiplicity. For a fixed base the order at 19 is unique.

### MF.LEM004 · Allocation by order and by weight {#MF.LEM004}

For a solution put $b_q=v_q(N)$, $a_q=v_q(kN)$ and

$$
 w_{iq}=v_q(R_{p_i}(m_i))\log q,\qquad
 S=\sum_i\log p_i,\qquad L_q=\log q .
$$

Write $d_{iq}=\operatorname{ord}_q(p_i)$ only on edges with $w_{iq}>0$. The row sum of $w$ is $e_i\log p_i+\epsilon_i$, with $\epsilon_i=\log(\sigma(p_i^{e_i})/p_i^{e_i})>0$ and $\sum_i\epsilon_i=\log k$. The column sum is $a_q L_q$. The diagonal is zero. In particular for two complementary sets of support primes $I,E$, writing $w(I,E)$ for the sum from $I$ into $E$,

$$
 w(E,I)\le w(I,E)+\log k . \qquad\text{(13j)}
$$

Indeed sum the outgoing weights of $E$, subtract the weights internal to $E$ and use its incoming column sums. Exports outside $N$ can only reduce the left side.

For each $i$, every $d\ge3$ dividing $m_i$ needs a distinct prime of $kN$ other than $p_i$, by the primitive-divisor argument for (7). Thus $\tau(m_i)\le s+\omega(k)+1$. In particular the long lengths in [MF.THM008](#MF.THM008) already fail the allocation for a single base. More precisely, for any selection of pairs $(i,d)$ with $1<d\mid m_i$, the product of their $\Phi_d(p_i)$ divides $kN$. At $q\nmid m_i$ the entire contribution of the row to $q$ comes from $\Phi_{d_{iq}}(p_i)$, with $d_{iq}>1$. Indeed the roots of $X^{m_i}-1$ are simple modulo $q$, so the cyclotomic factors have disjoint roots there. The identity factor has been removed. This determines where even the higher powers in that entry go.

Suppose the rows of $I$ have a common length $m$. Put $g_q=\gcd(m,q-1)$ and $t_q=m/g_q$. For every $d\mid m$,

$$
 \sum_{\substack{q\mid N,\ q\nmid m\\ d\mid t_q}}\sum_{i\in I} w_{iq}
 \le (m/d-1)\sum_{i\in I}\log p_i+\log k .
 \qquad\text{(13k)}
$$

Every paying order here divides $g_q$, hence divides $m/d$. Passing to $R_{p_i}(m/d)$ retains the full valuation because $q\nmid d$. This follows by splitting the repunit into two factors, the second congruent to $d$ modulo $q$. Multiply the shortened repunits. Their ratios to $p_i^{m/d-1}$ are no larger than the original ratios, proving (13k). $\square$

The inequalities restrict the prime and exponent lists that can occur. We continue to take the reference volume over **all** the original samples in (13a). For example we do not require a sampled column at 19 to reproduce the allocation in the table.

### MF.LEM005 · A bound on simultaneous deep payments {#MF.LEM005}

Let $q$ be an odd prime. Suppose $n$ distinct primes $p_i\ne q$ of common length $m$ have

$$
 v_q(R_{p_i}(m))\ge v_q(m)+v,\qquad v\in\mathbb Z,\quad v\ge1 .
$$

For any positive integer $B$ with $(B+1)^n>m$,

$$
 v\log q\le B\sum_{i=1}^n\log p_i . \qquad\text{(13l)}
$$

**Proof.** Put $m'=m/q^{v_q(m)}$. By (3), each $p_i^{m'}$ is one modulo $q^v$. Indeed $p_i^{m'}$ is one modulo $q$ and removing the power of $q$ from the exponent removes precisely $v_q(m)$ powers from $p_i^m-1$. There are at most $m'$ roots of $X^{m'}=1$ modulo $q^v$, since the roots modulo $q$ are simple and lift uniquely. All products $\prod p_i^{j_i}$ with $0\le j_i\le B$ are among these roots. They are distinct integers by unique factorization. Two must agree modulo $q^v$, so their positive difference is at least $q^v$. Bound the larger by $\prod p_i^B$. $\square$

**How many products must coincide?** Put $d=\gcd(m,q-1)$ and $a=\lceil(B+1)^n/d\rceil$. There are exactly $d$ roots, since $\gcd(m',q-1)=d$ and the group modulo $q$ is cyclic. Thus at least $a$ products lie in one class. Sorting them gives $a-1$ gaps of at least $q^v$ each, whence
$$
 (a-1)q^v\le\prod_i p_i^B-1 .
$$
Here $a\ge2$ suffices. Multiplicative independence of integer bases greater than one coprime to $q$ also ensures distinct products.

**Why mere distinctness fails.** For [bases three and nine](#chart-host-dependent-bases), take $m=13$, $B=3$, $v=1$ and $q=797161$. Trial division through $892$ verifies primality. We have $R_3(13)=q$ and $R_9(13)=q(3^{13}+1)/4$. Yet $q>27^3$ and $(3+1)^2>13$. Products can repeat as integers before reduction.

### MF.THM009 · A repeated length with exceptional donors {#MF.THM009}

At fixed $k$, suppose an odd solution has the same exponent at all but **at most one** of its primes. The exceptional exponent can be arbitrary. Then

$$
 \boxed{J_{\mathrm{unit}}\ge\log N+c_k s\log\log s
                  \quad\text{for all sufficiently large }s,}
 \qquad\text{(13m)}
$$

where $c_k>0$. In particular $J_{\mathrm{unit}}\ge\log N-O_k(1)$ throughout this class. At $k=2$ this includes a single Euler prime with arbitrary admissible exponent and equal exponents on the remaining primes.

More generally fix $C\ge1$ and $0<\delta<1$. The large-$s$ conclusion holds, with threshold allowed to depend on $k,C,\delta$, if

$$
 M=\max_i m_i\le s^C,\qquad
 r=\#\{i:m_i\ne m\}\le\min(m,s)^{1-\delta}
 \quad\text{for some }m .
 \qquad\text{(13n)}
$$

**Proof.** Write $x=\log s$, $y=\log x$ and suppose $\mathcal L\ge-sy$, since otherwise the conclusion already holds. From (13d), including the single possible column at 3,

$$
 S\ll s\log(sM).
$$

Indeed for $q\ge5$ we have $\log A_q\le\log(4sM)-L_q$, and $\max(0,\log A_3)\ll\log(sM)$ if 3 is present.

**Reduction for a single exception.** At least two support primes are at most $10s$. Otherwise $k\le(3/2)\exp((s-1)/(10s))<2$. Thus one such prime $q$ has length $m$. By (3), for any paying row, $w_{iq}\le (q-1)\log p_i+\log M$, using its order modulo $q$. Hence

$$
 (m-1)L_q\le(q-1)S+s\log M,\qquad m\ll s^2\log(sM).
$$

If the longest length $M$ occurs at the exceptional prime $p_0$, it must be paid by the other rows. Thus $(M-1)\log p_0\le(m-1)S+\log k$. In either case $M\ll_k s^3\log^2(sM)$, which gives $M\le s^4$ for large $s$ by monotonicity of $u/\log^2(su)$ there. This proves (13n) with $C=4$, $\delta=1/2$. For bounded $s$ the argument in [MF.OBS003](#MF.OBS003) applies.

**The size of the support primes.** Now assume (13n). Call the common rows $I$ and the exceptions $E$. Use $g_q,t_q$ from (13k) and $h_q=(q-1)/g_q$. Fix $P=s^{2C+6}$ and put $T=\sum_{q\mid N,\,q>P} L_q$. For $q>P$, (13d) gives

$$
 \log A_q\le-L_q/2-y .
$$

Among $q\le P$ discard 3, the divisors of $km$, the exceptional receivers and those columns for which

$$
 \sum_{i\in E,\ p_i\ne q}
 \frac{\gcd(m_i,q-1)-1+q\mathbf1_{q\mid m_i}}{q-1}>s^{-\delta/2}.
$$

There are at most $s^{1-\delta/2+o(1)}+O_k(x)$ discards. For each exceptional row the sum over columns is $O(\tau(m_i)(1+x))$, by grouping the gcd values as in (13) and counting the prime divisors of $m_i$. By (13n) the divisor bound gives $\tau(m_i)=s^{o(1)}$ uniformly. The discarded positive logarithms cost $o(s)$ by (13d). Write $Q$ for the remaining columns. On $Q$, [MF.LEM003](#MF.LEM003) gives

$$
 A_q\le s/h_q+s^{-\delta/2}. \qquad\text{(13o)}
$$

For every fixed $0<\eta<1$, at most $\tau(m)s^{1-\eta}$ primes have $h_q<s^{1-\eta}$, since $q=1+g_q h_q$. Thus the sum of positive $\log A_q$ is $o(sx)$, by (13o) and then letting $\eta$ decrease to zero. The initial hypothesis implies the same for the absolute sum of negative terms. In particular $T=o(sx)$. For $q\in Q$ above $m s^{1+\eta}$, (13o) costs at least $\min(\eta,\delta/2)x-O(1)$ in negative logarithm. Only $o(s)$ such primes occur. Bounding their $L_q$ by $\log P$ and letting $\eta$ decrease again gives

$$
 S\le s(\log m+x+o(x)). \qquad\text{(13p)}
$$

**How much can the exceptional rows return?** In this step take $m\to\infty$. At each receiver in $E$ consider the ordinary donors $p_i\le P$. Take $n=\lceil 2/\delta\rceil$ and $B=\lfloor m^{\delta/2}\rfloor$ in (13l). At most $n-1$ of these donors pay more than $\log m+nB\log P$ each in logarithmic weight. Indeed subtract $v_q(m)L_q$ and apply (13l) with the least remaining depth. Each of the $n-1$ can pay at most $m\log P$. All ordinary bases above $P$ together send at most $mT$ to the entire set $E$, by the row sums or $R_p(m)<p^m$. Using (13j),

$$
 \frac{w(E,I)}{m-1}
 \le\frac{w(I,E)+\log k}{m-1}
 \ll T+rx+s x\,m^{-\delta/2}=o(sx).
 \qquad\text{(13q)}
$$

Here $r m^{-1+\delta/2}\le m^{-\delta/2}$. The term $T$ will be retained when we need a finer estimate.

By (6) the common length is odd for large $s$. Every prime $\ell\mid m$ must divide $kN$ for large $s$. Otherwise no ordinary base is one modulo $\ell$, since its repunit would be divisible by $\ell$. Write $m=\ell^u m'$ with $\ell\nmid m'$. The factor $R_{p_i^{m'}}(\ell^u)$ has all its prime factors congruent to one modulo $\ell$. Indeed $\ell$ itself is absent and every other paying order for the new base is a nontrivial power of $\ell$. This factor can therefore go only to $E$ and to primes outside $N$ dividing $k$. Its logarithm is at least $(m-m')\log p_i$. Summing gives $\gg msx$ by $\sum_{i\in I}\log p_i\ge\log((s-r)!)$, contradicting (13q) and the external capacity $\log k$.

**A strict saving in the mean missing order.** Since $\prod_i(1+1/p_i)\le k$, we have $\sum_{p\mid kN}1/p\le k-1+\sum_{p\mid k}1/p=:K_k$. Consequently $m/\varphi(m)\ll_k1$ and

$$
 D(m):=\sum_{\ell\mid m,\ \ell\ \text{prime}}\frac{\log\ell}{\ell-1}
       \le (1-\alpha_k)y+O_{C,k}(1),
 \qquad \alpha_k=\exp(-K_k-2).
 \qquad\text{(13r)}
$$

To see the strict coefficient, take $z=\log m$. By [Mertens' estimate](https://web.williams.edu/Mathematics/lg5/mertens.pdf) and partial summation, the primes between $z^{\alpha_k}$ and $z$ have reciprocal sum $K_k+2+o(1)$. Those missing from $m$ remove at least $\alpha_k\log z$ from $\sum_{\ell\le z}\log\ell/(\ell-1)=\log z+O(1)$. The larger prime divisors contribute at most $\log m/(z-1)$. Use $z\le Cx$.

For $q\in Q$ split $L_q=C_q+W_q$ into the incoming weights from $I,E$ divided by $m-1$. This is exact because $q\nmid k$ and $q\in I$. Put

$$
 X_q=\log t_q,\qquad Y_q=\min(X_q,\log\tau(m)).
$$

Expanding $X_q$ over prime powers $\ell^j\mid t_q$ in (13k) gives

$$
 \sum_{q\in Q} C_q X_q\le S D(m)+\frac{\log k}{m-1}\log m .
$$

For fixed $0<\eta<1/4$, discard temporarily $q<\sqrt s$ and $h_q<s^{1-\eta}$. Their total $Y_q$ is $o(s)$. For the others with $t_q\le s^\eta$ we have $L_q\ge\log m+(1-2\eta)x$. On the rest, the total $C_q$ is at most $\tau(m)(S s^{-\eta}+\log k/(m-1))$ by summing (13k) over $d\mid m$, $d>s^\eta$. Thus their contribution to $\sum (C_q/L_q)Y_q$ is $o(s)$. For the exceptional share use (13q) to get

$$
 \sum_{\substack{q\in Q\\q\ge\sqrt s}}\frac{W_q}{L_q}Y_q
 \le\frac{2\log\tau(m)}x\frac{w(E,I)}{m-1}
 \le o(T)+O(s).
$$

Indeed $\log\tau(m)=o(x)$, $r\le s^{1-\delta}$ and $m^{-\delta/2}\log m$ is bounded. We have proved

$$
 \sum_{q\in Q}Y_q\le
 \frac{S D(m)}{\log m+(1-2\eta)x}+o(T)+O(s).
 \qquad\text{(13s)}
$$

**Counting primes within each group.** Group $Q$ by $t=t_q$ and write $n_t$ for its size. Within a group $g=m/t$ is fixed. The [Brun–Titchmarsh inequality](https://dms.umontreal.ca/~andrew/PDF/Book.To1.4.pdf#page=44) bounds the number of primes $1+gh$ with $h\le H$ by $O((g/\varphi(g))H/\log(2H))$ for $H\ge1$. Since $g/\varphi(g)\le m/\varphi(m)$, the $j$th $h$ in increasing order is $\gg_k j\log(2j)$. The error $s^{-\delta/2}$ in (13o) is $o(1/x)$, so $A_q\ll_k s/(j\log(2j))$. Summing logarithms gives

$$
 \mathcal L\le -sy+\sum_{t:n_t>0} n_t\log(s/n_t)-T/2+O(s).
$$

Indeed the groups smaller than $\sqrt s$ contain at most $\tau(m)\sqrt s$ primes. In larger groups apply Stirling's bound and use $\log\log(2j)\ge y-O(1)$ for $j\ge s^{1/4}$. The discarded small columns cost $o(s)$ even with the missing $y$ terms, and each prime above $P$ has already paid $y+L_q/2$.

For bounded $m$ this counting step applies directly with constants depending on its bound. The sum over groups is then $O(s)$, so the result follows without (13q)–(13s). Otherwise work along a subsequence with $m\to\infty$. To bound the sum, set $Y(t)=\min(\log t,\log\tau(m))$. Then

$$
 \sum_{t\mid m}e^{-Y(t)}\le 1+\sum_{t\mid m}1/t\ll_k1,
 \qquad
 \sum_{t:n_t>0} n_t\log(s/n_t)\le\sum_{q\in Q}Y_q+O_k(s).
$$

For the second inequality apply $\log u\le u-1$ to $u=s e^{-Y(t)}/n_t$. Combining (13p), (13r) and (13s) gives a coefficient of $sy$ at most $-1+(1-\alpha_k)/(1-2\eta)+o(1)$. The $o(T)$ error is absorbed by $-T/2$. Choose $\eta=\alpha_k/8$. This proves (13m), for instance with $c_k=\alpha_k/4$. The bounded and divergent subsequences cover every possible failure of this uniform assertion. $\square$

The factor $\log\log s$ has a concrete source. The $j$th available prime within a group needs a multiplier of order at least $j\log(2j)$. Splitting into many groups could erase this saving. The actual payments limit how many receivers can use the groups with a large missing part $m/g_q$. The same charge would be unjustified for an arbitrary table of prospective orders.

## Mixed lengths and the orders actually paid

Here and below $x=\log s$, $y=\log x$ and $z=\log y$, with $s$ sufficiently large. We use [Brun–Titchmarsh](https://dms.umontreal.ca/~andrew/PDF/Book.To1.4.pdf#page=44) in one further form. If $\log H=o(x)$, $H\ge2$ and $l\le s^{1/2}$, then

$$
 \sum_{\substack{s\le q\le sH\\q\equiv1\bmod l}}\frac1{q-1}
 \ll\frac{\log(2H)}{x\varphi(l)} . \qquad\text{(13t)}
$$

Here $q$ runs through primes. Split into dyadic intervals starting at $s$. In each interval the upper bound for the count, divided by the lower endpoint, is $O(1/(x\varphi(l)))$.

### MF.THM010 · A necessary inequality for the actual orders {#MF.THM010}

Fix $C>0$ and a positive integer $j$. Suppose $M\le\exp(Cyz)$. For an actual solution at fixed $k$, define

$$
 \Gamma_j=\frac1s\sum_i\sum_{d\mid m_i}\tau(d)^j,\qquad
 U=\frac1s\sum_{\substack{q\mid N\\q\ge s}}
 \sum_{i:w_{iq}>0}\frac{w_{iq}}{b_q L_q}\log\tau(d_{iq}).
$$

For $s>k$ the inner weights sum to one. Each receiver has total weight one, split according to its actual incoming valuations. Then

$$
 \boxed{\mathcal L/s\le -y+\log\Gamma_j-jU+o(y).}
 \qquad\text{(13u)}
$$

In particular any sequence in this range with $\mathcal L\ge0$ must have $\log\Gamma_j-jU\ge(1-o(1))y$ for **every fixed** $j$.

**Proof.** Set $T_*=\max_i\tau(m_i)$. Uniformly for $m\le\exp(Cyz)$,

$$
 \log\tau(m)\le(C\log2+o(1))y .
$$

Indeed primes at most $y/z^3$ contribute $O((y/z^3)\log(2+yz))=o(y)$. The total multiplicity of the larger primes is at most $Cyz/\log(y/z^3)=(C+o(1))y$. Each exponent $a$ costs at most $a\log2$.

Write $F(n)=\#\{d\mid n:d\le M\}$ and $F_q=\min(T_*,F(q-1))$. All the divisors of each paying order are counted by $F(q-1)$ and $\tau(d_{iq})\le T_*$. Hence $\sum_{q\mid N,\,q\ge s}\log F_q\ge sU$.

We bound the sum of $A_q F_q^j$ for $q\mid N$, $q\ge s$. Take a fixed $K>jC\log2+3$ and $H=M x^K$. The part above $sH$ costs $o(s/x)$ by (13d). In the remaining interval $q>M$, so no identity entry can pay. Using $\sum_{d\mid v}\varphi(d)=v$ in (13d) gives

$$
 A_q\le\sum_i\sum_{\substack{d\mid m_i\\d\mid q-1}}
                 \frac{\varphi(d)}{q-1}.
$$

For $d\mid q-1$, $F(q-1)\le\tau(d)F((q-1)/d)$ by splitting each divisor at its gcd with $d$. Expand the $j$th power of the latter count. Each tuple $u_1,\ldots,u_j\le M$ requires $q\equiv1\bmod dl$ for $l=\operatorname{lcm}(u_1,\ldots,u_j)$. Use (13t) since $dl\le M^{j+1}\le\sqrt s$. We get

$$
 \sum_{\substack{q\mid N\\s\le q\le sH}}A_q F_q^j
 \ll \frac{\log(2H)}{x}\,s\Gamma_j
        \sum_{l\le M^j}\frac{\tau(l)^j}{\varphi(l)}
 \le s\Gamma_j x^{-1+o(1)} .
$$

Here $\varphi(dl)\ge\varphi(d)\varphi(l)$. For the last estimate use $l/\varphi(l)\le\tau(l)$ and $\tau(l)^{j+1}\le\tau_{2^{j+1}}(l)$, where $\tau_h$ counts ordered factorizations into $h$ positive factors. To see the latter inequality, at each prime of exponent $a$ encode $j+1$ integers between zero and $a$ by the counts of their joint binary patterns at thresholds $1,\ldots,a$. The counts sum to $a$ and determine all the integers. Thus the remaining sum is bounded by $(1+j\log M)^{2^{j+1}}=x^{o(1)}$ on summing the reciprocals of the ordered products.

There are $s-O(s/x)$ support primes at least $s$ by the prime number theorem. The others cost at most $O(s)$ in positive logarithms by (13d). Apply the arithmetic–geometric mean inequality to $A_q F_q^j$ on the large primes and use $\log\Gamma_j=O_{C,j}(y)$. Subtracting $j\sum\log F_q$ proves (13u). $\square$

### MF.COR004 · Comparable lengths with similar divisor counts {#MF.COR004}

For fixed $k,C$ and $c>0$, along actual solutions with $s\to\infty$ suppose

$$
 M\le\exp(Cyz),\qquad \min_i m_i\ge cM,\qquad
 \max_i\log\frac{T_*}{\tau(m_i)}=o(y).
$$

There is no bound here on the number of different lengths. Then

$$
 J_{\mathrm{unit}}\ge\log N+(1-o(1))s\log\log s.
 \qquad\text{(13v)}
$$

**Proof.** We may assume $\mathcal L\ge-sy$, giving $S\ll sx$ by the initial size estimate in [MF.THM009](#MF.THM009). At $q\ge s$ a positive payment has $q\nmid m_i$ and comes entirely from its own order $d=d_{iq}$ by [MF.LEM004](#MF.LEM004). We have $\log(\tau(m_i)/\tau(d))\le\log(m_i/d)$. This latter cost is small on average because

$$
 \begin{aligned}
 \sum_{d\mid m}\varphi(d)\log(m/d)
 &=m\sum_{\ell^u\parallel m}\frac{(1-\ell^{-u})\log\ell}{\ell-1}\\
 &\le mD(m)\ll m(1+\log\log(3m)).
 \end{aligned}
$$

Sum $\log\ell$ for $\ell^a\mid m/d$, using $\sum_{d\mid m/\ell^a}\varphi(d)=m/\ell^a$. The final estimate follows by splitting the primes at $\log m$ as in (13r), without any saving for missing primes. Since $\Phi_d(p_i)\le(p_i+1)^{\varphi(d)}$ by the product over complex roots, the total $\sum_{q\ge s,i} w_{iq}\log(m_i/d_{iq})$ on positive entries is $O(Msx(1+z))$. Dividing by $b_q L_q\ge cMx/2$ and using the hypothesis on $\tau(m_i)$ gives

$$
 U\ge\log T_*-o(y).
$$

The omitted $O(s/x)$ columns cost $o(y)$ after averaging.

It remains to show that for every $\epsilon>0$ a **fixed** $j$ makes $\log\Gamma_j\le j\log T_*+\epsilon y$ for all large $s$. For each length $m$,

$$
 \sum_{d\mid m}\left(\frac{\tau(d)}{\tau(m)}\right)^j
 =\prod_{\ell^a\parallel m}\sum_{b=0}^a
           \left(\frac{b+1}{a+1}\right)^j .
$$

Primes $\ell\le\sqrt y$ contribute $o(y)$ to its logarithm. Above $\sqrt y$ the exponents sum to at most $2Cy$. For $a>B$ the logarithm per unit of exponent is at most $\sup_{a>B}\log(a+1)/a$, tending to zero. For $1\le a\le B$ each sum tends uniformly to one as $j$ grows. Choose $B$ and then $j$ to give the claimed bound. Apply (13u) with this fixed $j$, then let $\epsilon$ decrease to zero. $\square$

### MF.COR005 · A larger range for the mean exponent {#MF.COR005}

For any fixed $0<c<1/\log2$, every odd candidate with $\Omega/s\le\exp(cyz)$ satisfies

$$
 J_{\mathrm{unit}}\ge\log N+(1-c\log2-o(1))s\log\log s
 \qquad (s\to\infty).
 \qquad\text{(13w)}
$$

**Proof.** Fix $c<c'<1/\log2$ and put $B=\exp(c'yz)$. At $q<s$ the sum of positive logarithms is $O(s)$ by (13d), since $M\le\Omega+1$. For $q\ge s$ the rows of length greater than $B$ contribute to the sum of the upper bounds in (13d) at most

$$
 O\left((1+x)\sum_{m_i>B}\tau(m_i)\right)
 \ll_\rho (1+x)(\Omega+s) B^{\rho-1}=o(s/x)
$$

by the grouping used before (13o), choosing $\rho>0$ with $c'(1-\rho)>c$. Above $sBx$ the sum of all $A_q$ is $O(s/x)$ by (13d). On $[s,sBx]$ the shorter lengths contribute at most

$$
 O\left(\frac{\log(2Bx)}x\sum_{m_i\le B}\tau(m_i)\right)
 \le s x^{-1+c'\log2+o(1)}
$$

by the totient expansion, (13t) and the elementary divisor bound in [MF.THM010](#MF.THM010). Apply the arithmetic–geometric mean inequality to the $s-O(s/x)$ large columns and take $c'\downarrow c$. $\square$

### MF.THM011 · A necessary condition without a length cutoff {#MF.THM011}

Fix $0<\beta<1$. For each $d\ge2$ write $n_d=\#\{i:d\mid m_i\}$ and set

$$
 P_\beta=\sum_{d\ge2}(n_d/s)^\beta .
$$

At every actual solution, for $d\ge3$ the integer $n_d$ counts exactly the donors that make **some** primitive payment of order $d$. This follows in both directions from the order condition and Bang–Zsigmondy. At two we keep all the even lengths, allowing the exceptional case. For arbitrary lengths and $s\ge3$,

$$
 \boxed{\mathcal L/s\le-\log\log s+\beta^{-1}\log P_\beta+O_{k,\beta}(1).}
 \qquad\text{(13x)}
$$

Thus $\mathcal L\ge0$ requires $P_\beta\gg_{k,\beta}(\log s)^\beta$ for every fixed $\beta$ in this interval. In particular at fixed $k$ a bounded number of different lengths, each with a bounded number of divisors, suffices for $J_{\mathrm{unit}}\ge\log N-O(1)$ with constants allowed to depend on those bounds. The lengths themselves can be arbitrarily large in this estimate.

**Proof.** By (13d), for $q\ge5$,

$$
 A_q\le\sum_{\substack{d\mid q-1\\d>1}}
        n_d\frac{\varphi(d)}{q-1}+2n_q .
$$

For each $d$ order the at most $s$ support primes $q=1+dh$ by increasing $h$. At the $j$th prime, $h\ge j$ and Brun–Titchmarsh gives $j\ll d h/(\varphi(d)\log(2h))$. Hence $\varphi(d)/(q-1)\ll 1/(j\log(2j))$ uniformly even for very large $d$. Raise the bound on $A_q$ to $\beta$, use subadditivity and sum. Since $\sum_{j\le s}(j\log(2j))^{-\beta}\ll_\beta s^{1-\beta}/(\log s)^\beta$ by splitting at $\sqrt s$, we obtain

$$
 \sum_{q\mid N,\,q\ge5} A_q^\beta
 \ll_\beta \left(1+\frac{s^{1-\beta}}{(\log s)^\beta}\right)
              \sum_{d\ge2}n_d^\beta
 \ll_\beta \frac{sP_\beta}{(\log s)^\beta}.
$$

At three the orders $3^j$ give $v_3(m_i)\le s+\omega(k)$ as in [MF.OBS003](#MF.OBS003). With one active identity and no nonidentity root we have $a_3\le s+\omega(k)$, so even the trivial scaled bound is $\exp(O_k(s))$. With at least two active identities the collision estimate of [MF.LEM003](#MF.LEM003) gives $O(a_3)$, where $a_3\le s(s+\omega(k))$ in such a pattern. This costs $O_k(s)$ in positive logarithm overall, including $T_3\le s$. The arithmetic–geometric mean inequality for the other $s$ or $s-1$ terms proves (13x), since $P_\beta\ge\sum_d n_d/s\ge1$. $\square$

**What is still missing.** At fixed $k$ a sequence of solutions with $\mathcal L\to+\infty$ must eventually exceed every mean bound in (13w), and must escape (13n) for each fixed $C,\delta$. It must meet (13x) and, when $M\le\exp(Cyz)$, every fixed moment inequality in (13u). A small set of lengths with many divisors can raise $\Gamma_j$. The receiving weights in $U$ are divided by $b_q\log q$, so a few high-capacity receivers can take much of the incoming weight while contributing few terms to $U$. Neither the balance (13j) nor the estimate for one group (13q) controls that possibility for arbitrary mixed lengths. The general [additive question](#MF.OBS003) therefore remains unresolved. No external repunit tests have been charged in these estimates.

## When a few donors have arbitrary lengths

### MF.LEM007 · How fast can a new factor enter? {#MF.LEM007}

Suppose (1) holds. For each prime $p_i$ make two entries, with the indicated sizes and factors,

$$
\begin{array}{c|cc}
 \text{size} & p_i & p_i^{m_i}\\ \hline
 \text{factor} & (1-1/p_i)^{-1} & 1-1/p_i^{m_i}.
\end{array}
$$

The product of all factors is $k$. Read them in any order in which the first entry of each prime precedes its second. After any proper prefix let $D$ be the product of the sizes already read, with $D=1$ initially. Then

$$
 \boxed{\min\{\text{unread sizes}\}\le 6ksD.} \qquad\text{(13y)}
$$

Indeed the prefix product $R$ has denominator at most $D$. If any prime has been started but not completed, its factor has strictly negative 2-adic valuation. All completed primes together contribute at most $v_2(k)$ by [the parity budget](#MF.PROP002). Hence $R\ne k$. If no prime is unfinished, at least one full donor is still absent and $R<k$. Thus $|R-k|\ge 1/D$. Write $u$ for the least remaining size. The absolute logarithm of each unread factor is at most $3/(2u)$ since $u\ge3$. Consequently $|\log(R/k)|\le 3s/u$. If $u>6s$ this implies $|R-k|\le 6ks/u$ by the mean value theorem. The smaller range already satisfies (13y).

**Example.** The three lengths $3,3,2$ on $3,5,13$ satisfy the parity budget for $k=2$. In order of increasing size, the first three factors have product $65/32$, above two. The next factor $26/27$ brings it below two. This list fails (1). The comparison with a rational of known denominator works on either side of the target.

Call a length $m$ common if it occurs on $s-r>0$ donors, and keep $M=\max_i m_i$, $S=\sum_i\log p_i$. Let $p_0$ be the least prime of common length. Then

$$
 \log p_0\le 4^r\log(6ks),\qquad M\ll_k 2^r m S.
 \qquad\text{(13z)}
$$

For the first inequality read in increasing size order. Each new logarithm is at most the sum already read plus $\log(6ks)$, so the $(j+1)$st is at most $2^j\log(6ks)$. At most $2r$ entries precede $p_0$. For the second, first read all prime entries and all second entries of common length. Their total logarithm is at most $(m+1)S$. Read the remaining $r$ entries in increasing order. The sum so far plus $\log(6ks)$ at most doubles at each step. The final sum is at least $M\log3$, proving (13z).

### MF.THM017 · A repeated length without a size restriction {#MF.THM017}

Fix $k$. There are constants $\epsilon_k,c_k>0$ such that for every odd solution of (1) with sufficiently large $s$,

$$
 \boxed{r\le\epsilon_k\log s\log\log s
 \quad\Longrightarrow\quad
 J_{\mathrm{unit}}\ge\log N+c_k s\log\log s.}
 \qquad\text{(13aa)}
$$

Here $r$ counts the exceptions to any one common length $m$. There is no upper bound assumed on any length. This includes $r\le C\log s$ for every fixed $C$, once $s$ is sufficiently large in terms of $k,C$. The projection remains (13a). In particular a sequence of solutions at fixed $k$ with $\mathcal L\to+\infty$ would have to satisfy

$$
 s-\max_m\#\{i:m_i=m\}>\epsilon_k\log s\log\log s
$$

eventually, by the [bounded-support argument](#MF.OBS003).

**Proof.** Write $x=\log s$, $y=\log x$. Take $c_k=\alpha_k/4$ with $\alpha_k$ from (13r). It suffices to prove the conclusion eventually along every sequence with $s\to\infty$ and $r=o(xy)$. Otherwise for each $n$ we could take a failure with $s\ge n$ and $r\le xy/n$. We may assume $\mathcal L\ge-sy$. Denote the common and exceptional groups by $I,E$, identifying a support prime with its own donor row.

**Comparing sizes.** By (13d), $S\ll s\log(sM)$ as in [MF.THM009](#MF.THM009). For any common receiver $q$, a paying row has $w_{iq}\le(q-1)\log p_i+\log M$ by [the lifting formula](#MF.THM001). Summing at this receiver gives

$$
 (m-1)\log q\le(q-1)S+s\log M,\qquad
 m\ll q s\log(sM).
$$

Apply this first at $p_0$ in [the prefix bound](#MF.LEM007). By (13z),

$$
 M\ll_k 2^r p_0 s^2\log^2(sM),\qquad
 \log(sM)\ll_k 4^r\log(2s).
$$

The second estimate follows by taking logarithms and absorbing $2\log\log(sM)$. Returning to (13z) and to the estimate at every common receiver gives

$$
 M/m\le H,\qquad m/q\le H\quad(q\in I),\qquad
 H=\exp(B_k(x+r))
 \qquad\text{(13ab)}
$$

for a sufficiently large constant $B_k\ge 2$. In particular $\log H=o(xy)$.

**Counting only small divisors.** By [actual order allocation](#MF.LEM004), $\tau(m_i)\le s+\omega(k)+1$. Each $m_i$ has only $s^{o(1)}$ divisors up to $H^4$, uniformly in $i$. Indeed it has $O_k(x)$ distinct prime factors. Those at most $\sqrt x$ give at most $(1+4\log H/\log 2)^{\sqrt x}=\exp(o(x))$ choices. A divisor up to $H^4$ uses at most $u=\lfloor8\log H/y\rfloor=o(x)$ larger factors with multiplicity. On $n=O_k(x)$ available primes the number of such multisets is $\binom{n+u}u$, whose logarithm is $o(x)$ by the factorial bound.

If $m<x^8$ then $M\le mH\le H^4$, so $\tau(m_i)=s^{o(1)}$ for every donor. Also $\tau(m)=x^{o(1)}$ by the elementary divisor bound $\tau(n)\ll_\delta n^\delta$ for every fixed $\delta>0$. By subadditivity the quantity in [MF.THM011](#MF.THM011) satisfies

$$
 P_{1/2}\le \tau(m)+s^{-1/2}\sum_{i\in E}\tau(m_i)
       \le x^{o(1)}+s^{-1/2+o(1)} .
$$

Thus (13x) gives $\mathcal L\le-(1-o(1))sy$. Henceforth take $m\ge x^8$. Let $J$ count the divisors of $m$ through $H^4$ and put $V=x+\log m$. We will use both bounds

$$
 \log J=o(x),\qquad \log J\ll V/y .
$$

For the second, if $\log m\ge xy$ the first suffices. Otherwise the primes up to $\sqrt x$ give $O(\sqrt x\log(2+xy))$ in logarithm and the larger factors have total multiplicity at most $2\log m/y$. Each occurrence contributes at most $\log 2$ to the log divisor count.

**Controlling the size of the support.** Put $P=(sM)^3$ and $T=\sum_{q\mid N,\,q>P} L_q$. For $q>P$, [the local bound](#MF.LEM003) gives $A_q\le4sM/q$, so $\log A_q\le-L_q/2-y$ for large $s$. Among $q\le P$ discard 3, the exceptional receivers and the divisors of $k$ or any length. This removes $O_k(x^3)$ columns because there are at most $r+1$ different lengths. Their positive log contributions total $O_k(s)$. Indeed (13d) bounds $A_q\ll s$ away from 3, and the argument at three in (13x) bounds its positive logarithm by $O_k(s)$.

For an exceptional donor $i$ and a remaining receiver $q$ write $g_{iq}=\gcd(m_i,q-1)$ and $h_{iq}=(q-1)/g_{iq}$. Discard each $q$ with $h_{iq}\le s^{1/3}$ for some $i\in E$. In that case

$$
 m_i/g_{iq}=m_i h_{iq}/(q-1)\le 2H^2 s^{1/3}\le H^4
$$

by (13ab). There are $s^{o(1)}$ choices for this divisor per donor, and each choice and $h_{iq}$ determine $q$. Thus only $s^{1/3+o(1)}$ further columns are lost, costing $o(s)$ in positive logarithms.

On the remaining columns use $g_q=\gcd(m,q-1)$, $h_q=(q-1)/g_q$, $t_q=m/g_q$. There is no identity contribution and (13d) gives

$$
 A_q\le s/h_q+r s^{-1/3}.
 \qquad\text{(13ac)}
$$

If $h_q>s^2$ this gives $\log A_q\le-x/4$ eventually. Keep the others in a set $Q$. For $q\in Q$ we have $t_q\le 2Hs^2\le H^4$. Group $Q$ by $t=t_q$ and write $n_t$ for each nonzero group size. The $j$th multiplier $h_q$ in a group is at least $j$, because $q=1+(m/t)h_q$. By (13ac), $\log_+ A_q\le\log(2s/j)$, where $\log_+ u=\max(0,\log u)$. Hence the sum of all positive logarithms is at most

$$
 \sum_t n_t\log(s/n_t)+O_k(s)\le s\log J+O_k(s).
$$

Use the factorial bound and $\log u\le u-1$ with $u=s/(Jn_t)$. Since $\mathcal L\ge-sy$, the absolute sum of negative logarithms is $O_k(s(y+\log J))=o(sx)$. Thus $T=o(sx)$.

Fix $0<\eta<1/4$. Each remaining column with $h_q>s^{1+\eta}$ costs at least $\eta x/2$ in negative logarithm. Their number is both $o(s)$ and $O_{k,\eta}(sV/(xy))$ by the two bounds for $\log J$. The same bounds hold for the two small discard lists. Since $\log P=O(V)+o(xy)$ by (13ab), all these columns up to $P$ together contribute $o(sV)$ to $S$. The others below $P$ have $q\le1+ms^{1+\eta}$. Letting $\eta$ decrease to zero gives

$$
 S\le(1+o(1))sV. \qquad\text{(13ad)}
$$

**Exceptional payments.** At each exceptional receiver, at most one common donor below or at $P$ pays more than $\log m+2\lfloor\sqrt m\rfloor\log P$ in logarithmic weight. Otherwise subtract $v_q(m)L_q\le\log m$ and apply [MF.LEM005](#MF.LEM005) to two donors with $B=\lfloor\sqrt m\rfloor$, using the smaller remaining depth. The one large payment is at most $m\log P$. Common donors above $P$ together send at most $mT$. By (13j),

$$
 \frac{w(E,I)}{m-1}\le\frac{w(I,E)+\log k}{m-1}
 \ll_k T+r\log P+\frac{rs\log P}{\sqrt m}
 =o(sV).
 \qquad\text{(13ae)}
$$

In fact $r\le x^2$, $\log P\ll\log m+xy$ and $m\ge x^8$, so the last term is $o(s)$. The term $r\log P$ is $o(sx)$ when $\log m\le xy$.

By [parity](#MF.PROP002) the common length is odd for large $s$. Also $\sum_{i\in I}\log p_i\ge\log((s-r)!)\gg sx$. If $\log m>xy$, (13ab) gives $\log q\ge(1-o(1))\log m$ for every $q\in I$. Thus in either case (13ae) makes $w(I,E)=o(m\sum_{i\in I}\log p_i)$. Every prime $\ell\mid m$ must divide $kN$. Otherwise no common prime can be one modulo $\ell$, since its repunit would be divisible by $\ell$. As after (13q), writing $m=\ell^u m'$ with $\ell\nmid m'$, every prime of $R_{p_i^{m'}}(\ell^u)$ lies in $1\bmod\ell$ for $i\in I$. All this weight must go from $I$ to $E$ or outside $N$. It totals at least $(m-m')\sum_{i\in I}\log p_i$. This contradicts the preceding bound and the external capacity $\log k$.

**The final count.** Use $K_k,\alpha_k$ of (13r). We again have $m/\varphi(m)\ll_k1$ and

$$
 D(m)=\sum_{\ell\mid m,\ \ell\ {\mathrm{prime}}}\frac{\log\ell}{\ell-1}
       \le (1-\alpha_k+o(1))y .
$$

This time split at $Z=xy$ instead of $\log m$. The $O_k(x)$ distinct prime factors above $Z$ together contribute $O_k(x\log Z/Z)=O_k(1)$. Between $Z^{\alpha_k}$ and $Z$ the reciprocal sum of the missing primes is at least one eventually by Mertens' estimate and the bound $K_k$ on the reciprocal sum over the prime factors of $kN$. They remove at least $\alpha_k\log Z$ from the full sum through $Z$, which is $\log Z+O(1)$. Now $\log Z=y+o(y)$.

For $q\in Q$ split $L_q=C_q+W_q$ into shares paid by $I,E$ divided by $m-1$, as in (13s). Put $Y_q=\min(\log t_q,\log J)$. Summing (13k) over prime powers as there gives

$$
 \sum_{q\in Q} C_q Y_q
 \le S D(m)+\frac{\log k}{m-1}\log m .
$$

Temporarily omit $q<\sqrt s$ and $h_q<s^{1-\eta}$. The omitted $Y_q$ sum to $o(s)$, since there are at most $\sqrt s+J s^{1-\eta}$ such primes. For those left, (13ae) gives

$$
 \sum \frac{W_q}{L_q}Y_q=o(T)+o(s).
$$

Indeed if $\log m\le xy$, multiply the bound by $2\log J/x=o(1)$, with $r\log P=O(x^3y)$. Otherwise multiply by $2\log J/\log m$ and use $\log P=O(\log m)$.

On $t_q\le s^\eta$ we have $L_q\ge V-2\eta x$. For the other $t_q$, summing (13k) over their at most $J$ values gives total $C_q$ at most $J(Ss^{-\eta}+\log k/(m-1))$. Since $V/L_q=O(y)$ for every retained $q$ in either range of $\log m$, these larger $t_q$ contribute $o(s)$ to the sum of $(C_q/L_q)Y_q$. Hence (13ad) gives

$$
 \sum_{q\in Q}Y_q\le
 \left(\frac{1-\alpha_k}{1-2\eta}+o(1)\right)sy+o(T).
$$

In each group the Brun–Titchmarsh count after (13s) gives $h_q\gg_k j\log(2j)$ for the $j$th multiplier. Thus $A_q\ll_k s/(j\log(2j))$ by (13ac), since $rs^{-1/3}=o(1/x)$. There are at most $J\sqrt s$ indices with $j<\sqrt s$, so summing by the factorial estimate gives

$$
 \mathcal L\le -sy+\sum_t n_t\log(s/n_t)-T/2+O_k(s).
$$

Each prime above $P$ has already paid $y+L_q/2$. The discarded primes below $P$ either contributed at most $-x/4$ each or belong to the small lists already bounded. Finally $\sum_{t:n_t>0} e^{-\min(\log t,\log J)}\le 1+m/\varphi(m)\ll_k1$. Applying $\log u\le u-1$ to $u=s e^{-\min(\log t,\log J)}/n_t$ bounds the group sum by $\sum_{q\in Q}Y_q+O_k(s)$. Absorb $o(T)$ and take $\eta=\alpha_k/8$. This proves (13aa). $\square$

### MF.COR007 · A relative bound allows more exceptions {#MF.COR007}

Fix $k$ and $0<\delta<1$. For some $\rho_{k,\delta}>0$, every odd solution with sufficiently large $s$ satisfies the [unit price](#MF.THM017) $J_{\mathrm{unit}}\ge\log N+c_k s\log\log s$ whenever

$$
 r\le\min(m,s)^{1-\delta},\qquad
 M/m\le\exp(\rho_{k,\delta}\log s\log\log s).
 \qquad\text{(13af)}
$$

In particular the common length itself need have no upper cutoff. If all exceptional lengths are shorter than $m$, the ratio is one.

**Proof.** As in (13aa), it suffices to treat sequences with $\log(M/m)=o(xy)$, where $x=\log s$, $y=\log x$. As there we may assume $\mathcal L\ge-sy$. We verify the changes to the proof of [MF.THM017](#MF.THM017).

First, (13ab) holds with some $H\ge s^2$ satisfying $\log H=o(xy)$. For $m\le s^4$ the bound on $m/q$ is immediate. Otherwise $\log(sM)=O((\log m)y)$ by the ratio hypothesis. At each common receiver the size comparison before (13ab) gives

$$
 m\log q\ll qs\log(sM).
$$

If $q<\sqrt m$, we would have $\sqrt m\ll s(\log m)y$, impossible uniformly for $m>s^4$ by monotonicity of $\sqrt m/\log m$. Thus $m/q\ll sy$ in this range. One may take $H=\max(s^5,M/m)$ for large $s$.

For $m<x^{8/\delta}$ apply [MF.THM011](#MF.THM011) with $\beta=1-\delta/2$. Again $\tau(m)=x^{o(1)}$ and $\tau(m_i)=s^{o(1)}$ because $M\le H^4$ here. The exceptional part of $P_\beta$ is at most $s^{-\beta}r\max_i\tau(m_i)=o(1)$. Now take $m\ge x^{8/\delta}$.

In the first discard list up to $P=(sM)^3$ there are $O_k((1+r)x)$ columns, with positive logarithms costing $O_k(s)$ including 3. For each exceptional donor $i$ we have

$$
 \sum_{q\ \mathrm{remaining}}\frac1{h_{iq}}\le
 s^{-1}+(1+2x)\#\{d\mid m_i:d\le H^4\}=s^{o(1)}
$$

as an upper bound. Indeed $h_{iq}>s^2$ accounts for at most $s^{-1}$ in total. Otherwise $m_i/g_{iq}\le2H^2s^2\le H^4$, and each complementary divisor and multiplier specify a unique prime. Use the small-divisor count in the proof of (13aa), which uses [the order bound](#MF.LEM004). Discard the columns where the sum over exceptional donors exceeds $s^{-\delta/2}$. There are at most $s^{1-\delta/2+o(1)}$ of them. Now [the local estimate](#MF.LEM003) changes (13ac) to

$$
 A_q\le s/h_q+s^{-\delta/2}.
$$

With $0<\eta<\min(1/4,\delta/4)$, the columns with $h_q>s^{1+\eta}$ still cost at least $\eta x/2$ each in negative logarithm. In particular those above $s^2$ pay at least $y$. Both discard lists are $o(s/y)$ in size. The two bounds on $\log J$, the initial group count and (13ad) therefore hold unchanged.

For (13ae) use [MF.LEM005](#MF.LEM005) with $n=\lceil 2/\delta\rceil$, $B=\lfloor m^{\delta/2}\rfloor$, exactly as for [the exceptional payments in (13q)](#MF.THM009). Since $r\le m^{1-\delta}$, this gives

$$
 \frac{w(E,I)}{m-1}\le\frac{w(I,E)+\log k}{m-1}
 \ll_{k,\delta}T+r\log P+s(\log P)m^{-\delta/2}.
$$

The last term is $o(s)$ since $\log P\ll\log m+xy$. If $\log m\le xy$, then $r\log P=o(s)$ as well. If $\log m>xy$, then $r\log P=o(s\log m)$ and multiplying this term by $2\log J/\log m$ gives $O(r\log J)=o(s)$. Thus the proof forcing all prime factors of $m$ into $kN$ and the estimate for the exceptional share of the clipped logarithms still apply. The remaining count uses only $s^{-\delta/2}=o(1/x)$ in the bound for $A_q$. Taking $\eta=\min(\alpha_k,\delta)/8$ gives the same $c_k=\alpha_k/4$. $\square$

## One number against infinitely many repunit filters

### MF.THM004 · The discrepancy of a single witness {#MF.THM004}

Fix the candidate, its exponent list $\mathbf e$ and $k$. At a new prime $r$ from (4) outside $kN$ every donor base is a unit. The filter we use at that prime is

$$
 F_{\mathbf e}(\mathbf X)=
 \prod_{i=1}^{s} R_{X_i}(m_i)-k\prod_{i=1}^{s} X_i^{e_i}
 \equiv0\pmod r.
 \qquad\text{(14)}
$$

The reference is the uniform law on the $(r-1)^s$ ordered unit tuples. It permits coincidences of residues. Let $\beta_r$ be the exact fraction passing. Put $m=\min_i e_i$. Then

$$
 \beta_r\le\min\left(1,\frac{m}{r-1}\right).
 \qquad\text{(15)}
$$

**Proof.** Fix every variable except one with exponent $m$. On this fibre the polynomial is $A(1+X+\cdots+X^m)-CX^m$, with $C\ne0$ since $r\nmid k$ and all fixed entries are units. If $A=0$ there is no unit root. Otherwise the constant term is nonzero and the polynomial has degree at most $m$. The root bound over the field proves (15), even when the leading coefficient vanishes. $\square$

Use $L$ distinct primes $r_j$ supplied by any branches with $r_j\nmid kN$ and $r_j-1\ge2m$. This finite exclusion still leaves infinitely many choices. Put $Q_L=\prod_{j\le L}r_j$. The arithmetic volume is one complete block of units modulo $Q_L$ for each of the $s$ variables, with product counting measure normalized to mass one. It is a face of the primorial matrix through $\max_j r_j$. Freeze the list before measuring. CRT gives independent columns, so the exact mean count, the volume passing every filter and its cost in nats are

$$
 \mu_L=\sum_{j\le L}\beta_{r_j},\qquad
 v_L=\prod_{j\le L}\beta_{r_j},\qquad
 J_L=-\log v_L.
 \qquad\text{(16)}
$$

At the actual tuple $\mathbf p=(p_1,\ldots,p_s)$, one has $F_{\mathbf e}(\mathbf p)=\sigma(N)-kN$. In particular **one and the same tuple passes every filter** if (1) holds. Let $K_L$ be the observed number of passes minus $\mu_L$. Writing $\mathcal H_L=\sum_{j=1}^L1/j$, every solution therefore requires

$$
 \boxed{\begin{aligned}
 K_L&=L-\mu_L\ \ge\ \max\{L/2,\ L-(m/2)\mathcal H_L\},\\
 v_L&\le\min\{2^{-L},\ (m/2)^L/L!\},\\
 J_L&\ge\max\{L\log2,\ \log(L!)+L\log(2/m)\}.
 \end{aligned}} \qquad\text{(17)}
$$

Indeed each density is at most one half. After sorting the $L$ distinct odd primes one has $r_{(j)}-1\ge2j$. Sum and multiply (15) in this order to prove (17). For fixed exponents, $K_L/L\to1$, and $J_L\ge L\log L-O_m(L)$ by integral comparison. Every law supported on the surviving tuples has total variation at least $1-v_L$ from the reference. On the infinite product the nested passing event has Haar measure zero by continuity from above.

### MF.COR001 · How branching amplifies the discrepancy {#MF.COR001}

Start at $t\ge1$ distinct prime roots. Retain $w\ge2$ children per vertex for $d\ge1$ generations. At each choice exclude $kN$ and the product of **all** earlier children across all trees, and take $\ell>m$. By [MF.PROP001](#MF.PROP001) there are always enough choices. Taking one primitive prime per edge gives

$$
 L=t\sum_{j=1}^d w^j=\frac{tw(w^d-1)}{w-1},
 \qquad K_L\ge L/2,\qquad v_L\le2^{-L}.
$$

The discrepancy bound assumes (1). It follows immediately from (17) since (4) makes every edge eligible. For two roots and four binary generations there are 60 distinct tests. A solution must produce at least 30 more passes than the reference mean, in a volume of mass at most $2^{-60}$. At fixed $t,w,m$ the count excess grows as $L$ and the information cost is at least of order $d w^d$. These are prices per number of tests and per generation. The sizes of the repunits can grow much faster.

<!-- forest-lab -->

**The converse and a finite stopping rule.** If $\Delta=\sigma(N)-kN\ne0$, the product of the distinct primes passed divides $|\Delta|$. Thus at most $\log_2|\Delta|$ primes pass. In particular $K_L/L\to0$ for this candidate. We have the exact alternative

$$
 \lim_{L\to\infty}\frac{K_L}{L}
 =\mathbf1_{\{\sigma(N)=kN\}}.
 \qquad\text{(18)}
$$

Even a finite successful list proves equality once $Q_L>N(k+1+\log N)$, since $\sigma(N)/N=\sum_{d\mid N}1/d\le1+\log N$. One failed test always rejects the candidate.

## The primorial adapter for k-multiperfect numbers {#forest-adapter}

**Fix the search range first.** Given integers $k\ge2$ and $X\ge2$, decide whether any $1<N\le X$ satisfies $\sigma(N)=kN$. We may take every integer in the range or just the odd ones. The following application of the [stopping rule](#MF.COR001) uses only the external congruences, so it allows the prime two in the factorization.

Choose distinct fresh repunit primes $r>\max(X,k)$ by [the branching rule](#MF.PROP001) until their product $Q$ exceeds $X(k+1+\log X)$. One list serves the whole range. These primes select columns of the primorial through the largest $r$. In each column evaluate [the divisor polynomial](#MF.THM004) at the actual prime factors of $N$, with their actual exponents. The CRT combines the answers into one test modulo $Q$.

Write $S_r$ for the candidates passing column $r$. For each candidate, $|\sigma(N)-kN|\le N(k+1+\log N)<Q$. A multiple of $Q$ in this range must be zero. Thus

$$
 \bigcap_{r\mid Q,\ r\text{ prime}} S_r
 = \{N\text{ in the search range}:\sigma(N)=kN\}.
$$

**Read the intersection.** A survivor certifies existence. An empty intersection certifies absence throughout the [chosen range](#chart-forest-68). Changing the candidate between columns would lose the conclusion.

**Two Mersenne primes suffice through 30.** Use $31=2^5-1$ and $127=2^7-1$. Their product $3937$ clears the bound for both rows. Base two supplies the repunits. For an even candidate it serves only as a seed, since it shares a factor with the candidate.

| Multiplicity | Candidates through 30 passing modulo 31 | Also passing modulo 127 |
| --- | --- | --- |
| $k=2$ | $6,28$ | $6,28$ |
| $k=3$ | $21$ | None |

For $21=3\cdot7$, the residual is $(1+3)(1+7)-3\cdot21=-31$. The first column misses this error. The second detects it. For $28=2^2\cdot7$ the residual at $k=2$ is $7\cdot8-2\cdot28=0$. Restricting the two rows to odd integers leaves no survivor through 30.

**Remove the cutoff.** Existence means that some finite range has a survivor, equivalently that one fixed candidate passes every fresh column. A negative answer on the whole odd domain requires [an exclusion for every candidate](#MF.OBS001). An empty finite search and a vanishing Haar volume each fall short of that conclusion.

The infinite discrepancy in (18) is a statement about discrepancy in a specified sequence of **congruence tests**. The implication from infinitely many distinct divisors of an integer to its vanishing works for any integer polynomial. Here the repunits supply the primes, the local divisor factors give the small fibre bound, and the valuation columns in (8) supply a second cost specific to the factorization. The reference does not assign a probability of existence to odd multiperfect numbers.

### MF.COR002 · Extra digits and the joint volume {#MF.COR002}

Suppose (1) holds. A primitive prime $r$ of the edge $(b,\ell)$ satisfies

$$
 v_r(R_b(\ell r^j))=v_r(R_b(\ell))+j\quad(j\ge0)
$$

by (3), since $r\nmid b-1$. Thus the forest can read further digits at a fixed prime. For all but finitely many of the external primes, each extra digit tested above the actual first residue costs exactly $\log r$ nats.

**Proof.** At the actual solution differentiation of (14) gives

$$
 p_i\,\partial_i F_{\mathbf e}(\mathbf p)
 =-\left(\prod_{h\ne i}R_{p_h}(m_h)\right)
       \sum_{j=0}^{e_i-1}(e_i-j)p_i^j\ne0.
$$

Fix $i$ and exclude the finitely many primes dividing this integer. At a passing tuple modulo $r^a$ above the actual first residue, its $r^s$ lifts have a single nontrivial linear equation on their next digits, obtained by Taylor expansion modulo $r^{a+1}$. The coefficient of digit $i$ is a unit. Exactly $r^{s-1}$ lifts pass. This is a conditional calculation above that residue. Other first residues may be singular. $\square$

For the first digits at distinct primes outside $kN$, the Chinese remainder theorem also separates (8) from (16). Give each donor the product of its internal modulus and $Q_L$ as its modulus. The joint volume is exactly $e^{-J}v_L$ and the joint information cost is $J+J_L$. The same product rule holds with $J_{\mathrm{row}}$ or $J_{\mathrm{unit}}$ in place of $J$, each taken separately. Multiple appearances of an old prime at the same precision add no cost. At a reused prime only a genuinely new condition can reduce the surviving volume.

### MF.EX001 · Three filters one can count by hand {#MF.EX001}

Take $k=2$ and exponent list $(1,2)$. The children of base 2 at indices $3,5,7$ supply $r=7,31,127$. Write the tuple as $(x,y)$ and put $A=1+y+y^2$. The equation is

$$
 A+(A-2y^2)x=0.
$$

There is one unit $x$ for every unit $y$ except when $A=0$ or $A=2y^2$. These disjoint exceptions are respectively the nontrivial cube roots of unity and the roots of $y^2-y-1$. Each of the three primes is one modulo three. The second polynomial has no roots at 7 and 127 and two at 31, as seen by testing whether 5 is a square. Thus

| Repunit prime | Passing tuples | All tuples | Exact density |
| --- | ---: | ---: | ---: |
| 7 | 4 | 36 | $1/9$ |
| 31 | 26 | 900 | $13/450$ |
| 127 | 124 | 15,876 | $31/3969$ |

Together the three tests leave $403/16074450$ of the volume, about $15.28$ bits of information. The mean is about $0.148$ passes. A simultaneous hit would give $K_3\approx2.852$. At $(5,3)$, corresponding to $45$, the residual is $-12$, so all three tests reject it. These are counts of residue tuples. They do not presuppose a solution with that exponent list.

![The expected number of passes and the compulsory count over the three repunit primes, beside the cumulative costs in bits.](../Figures/forest-counts.svg)

*Three different units.* The left panel counts passes and the right measures information in bits. The surviving fraction is the exponential of the negative information in the corresponding base.

## The marked divisor lattice {#forest-lattice}

With $N=45$, the divisor $3$ is inside $N$, the factor $2$ can be paid by $k=2$, and the factor $13$ of $\sigma(45)$ is outside $kN$. The integer $57$ is also outside $kN$ but meets $N$ at 3. One bit recording divisibility would lose that contact. We want a record which keeps it, supports successively finer CRT observations and specifies exactly which labels can be interchanged.

### MF.PROP003 · Three bins and the joint spectrum {#MF.PROP003}

Write $\mathcal D(H)=\{a:a\mid H,\ a>0\}$, ordered by divisibility. At any finite stage take $H$ to be a common multiple of $N$ and the integers inspected so far, including any desired donor sums or repunits. We can include $1,\ldots,L$ at stage $L$ so every positive integer eventually appears. Mark each $a\mid H$ by

$$
 \begin{aligned}
 d(a)&=\gcd(a,N),& u(a)&=a/d(a),\\
 c(a)&=\gcd(u(a),k),& f(a)&=u(a)/c(a).
 \end{aligned}
 \qquad\text{(19)}
$$

The three bins are $u=1$ (inside $N$), $u>1,\ f=1$ (inside $kN$ only) and $f>1$ (outside $kN$). Indeed $a\mid kN$ is equivalent to $u\mid k$ since $\gcd(u,N/d)=1$. This keeps excess powers even at primes of $N$. For instance $a=27$ gives $d=9$, $u=3$ at $45$. A base $a\ge2$ can host $N$ exactly when $d=1$, and a prime is fresh for (14) only if it is outside $kN$ and unused. Keep the path and the order on each occurrence. A repeated prime has one CRT coordinate.

For donor sums add the entries $v_q(\Phi_j(p_i))$ for $j>1$ dividing $m_i$, with the actual orders on the edges as in [MF.LEM004](#MF.LEM004). The remaining capacity is

$$
 b_q+v_q(k)-\sum_i v_q(R_{p_i}(m_i)).
$$

All capacities vanish precisely at a solution. Colouring the individual factors alone would let several donors spend the same factor of $k$. At $45$ the product $78=2\cdot3\cdot13$ leaves deficits at 3 and 5 and an excess at 13 relative to $90$.

For a bin $I$ and $A=\prod q^{h_q}$, keep the **joint** spectrum

$$
 C_{I,A}(x)=\#\{a\in I:a\equiv x\bmod A\},
 \qquad x\in\mathbb Z/A\mathbb Z .
$$

By CRT this records the simultaneous prime-power coordinates. At height one these are columns of the primorial matrix. Reading higher digits uses the primorial tensor. Finer counts sum to coarser counts. One can retain $d,c,f$ as additional labels. On the fixed inside bin write $C_A=C_{\mathcal D(N),A}$. It has mass $\tau(N)$, first moment $\sigma(N)\bmod A$ and, for $(A,N)=1$,

$$
 \boxed{C_A(x)=C_A(Nx^{-1}),\qquad
 \sum_{x\ \text{unit}} C_A(x)x^{-1}\equiv \sigma(N)N^{-1}\pmod A .}
 \qquad\text{(20)}
$$

Here the first identity is on units. Both statements follow by pairing $d$ with $N/d$. Thus the second sum must be $k\bmod A$ for a solution. The spectrum itself can be built by multiplying the lists $(1,p_i,\ldots,p_i^{e_i})$ modulo $A$ with multiplicities. At an external column the same operation on a reference tuple gives (14) after clearing denominators. No independence of the divisors is required. $\square$

**Complementary divisors.** Complementation is an involution of the inside lattice. In general it is different from complementation in the larger lattice. A uniform random ordering of a finite bin makes the ordered marks exchangeable. Given a histogram and the first $h$ marks, the next mark $x$ has probability equal to its remaining count divided by $|I|-h$. At fixed $N$ the complementary pairing, the valuation totals and the joint residue counts must still refer to the same divisors. Independently shuffling each prime column need not respect these relations.

### MF.THM012 · Three nested divisor sets along a branch {#MF.THM012}

Use the distinct external primes of (16), in their chosen order. Define

$$
 \begin{aligned}
 Q_L&=\prod_{j\le L}r_j,& W_L&=NQ_L,\\
 P_j&=\mathbf1_{r_j\mid\Delta},& G_L&=N\gcd(Q_L,|\Delta|),\\
 \Delta&=\sigma(N)-kN,& U_L&=\sum_{j\le L}P_j .
 \end{aligned}
$$

Use $\gcd(Q,0)=Q$. The three nested sets are

$$
 \mathcal D(N)\subseteq\mathcal D(G_L)\subseteq\mathcal D(W_L).
 \qquad\text{(21)}
$$

They have respective sizes $\tau(N)$, $\tau(N)2^{U_L}$ and $\tau(N)2^L$. Every element occurs in a Mersenne number since $W_L$ is odd and divides $2^{\operatorname{ord}_{W_L}(2)}-1$. The last lattice is a selected part of the full Mersenne divisor lattice. Every added prime is coprime to $kN$, so all new elements are outside $kN$. The middle set consists of divisors using only passed additions. Under uniform counting on the last lattice,

$$
 \Pr(D_L\in\mathcal D(N))=2^{-L},\qquad
 \Pr(D_L\in\mathcal D(G_L))=2^{-(L-U_L)},\qquad
 K_L=\log_2\frac{\tau(G_L)}{\tau(N)}-\mu_L .
 \qquad\text{(22)}
$$

If $N$ solves (1), the middle set fills the last set forever. Otherwise $G_L$ eventually stops growing, because only finitely many distinct primes divide $\Delta$. The inside fraction falls at the same rate for every candidate.

**Proof and consistent sampling.** Unique factorization gives a bijection

$$
 (d,B_1,\ldots,B_L)\ \longmapsto\
 D_L=d\prod_{j\le L}r_j^{B_j},
 \qquad d\mid N,\quad B_j\in\{0,1\}.
 \qquad\text{(23)}
$$

The middle set is exactly $B_j\le P_j$ for every $j\le L$. Counting gives (22). The map to an earlier level is $D_h=\gcd(D_L,W_h)$ for $h\le L$. Each fibre has $2^{L-h}$ points. Thus we can choose $d$ uniformly once and take independent fair bits, independently of $d$, for the whole trajectory. In particular $\gcd(D_L,N)=d$ forever. For general enlargements uniform counting need not be consistent. The gcd map from divisors of $p^2$ to divisors of $p$ has fibres of sizes one and two. $\square$

For the CRT reference of (16) let $P_j$ instead be the result of the $j$th column of one sampled tuple array. Use $G_L=N\prod_{j\le L}r_j^{P_j}$ and take the divisor bits independently of this array. Then

$$
 \Pr(G_L=W_L)=v_L,\qquad
 \Pr(D_L\in\mathcal D(G_L))=\prod_{j\le L}\frac{1+\beta_{r_j}}2 .
 \qquad\text{(24)}
$$

The first price tests the entire lattice. The second asks about one random divisor. On a given column it may omit the prime, or include it and require a pass. These events are nested. Their costs cannot be added.

**The first three levels.** At $N=45$, $k=2$, take $7,31,127$ as in [MF.EX001](#MF.EX001). The four lattice sizes are $6,12,24,48$. The last lattice lies in $\mathcal D(2^{420}-1)$ since $420$ is a common multiple of $12,3,5,7$. Here $\Delta=-12$, so the middle set always has size six. On the path $d=3$ and $B=(1,0,1)$, the successive values are $3,21,21,2667$. Modulo eight the last value has returned to the starting residue. Its residues at $7,31,127$ recover all three choices.

![A single divisor path retains the core 3 while the population fraction dividing 45 halves at every new prime.](../Figures/forest-spectrum.svg)

*One path and its population.* The zeros at the new primes identify the factors chosen. The three primes all act as multiplication by seven modulo eight. At modulus sixteen their multipliers separate into seven and fifteen.

<!-- forest-spectrum -->

### MF.LEM006 · An exchangeable disclosure of actual donor multiplicities {#MF.LEM006}

Fix a solution and a receiver $q\mid N$. Its $a_q=b_q+v_q(k)$ occurrences carry the donor colours $i$ with counts $n_{iq}=v_q(R_{p_i}(m_i))$. Assign them in uniform random order to $b_q$ labelled positions of $N$ and the remaining positions of $k$. The choice of order is auxiliary. Occurrences of the same prime have no intrinsic ordering.

For a core divisor $d\mid N$, read the first $t=v_q(d)$ positions of $N$. The counts $h_i$ revealed there have law

$$
 \Pr((h_i)_i\mid d)=\frac{\prod_i\binom{n_{iq}}{h_i}}{\binom{a_q}{t}},
 \qquad \sum_i h_i=t .
$$

Indeed every $t$-subset of the labelled occurrences is equally likely. The next donor colour is $i$ with probability $(n_{iq}-h_i)/(a_q-t)$ when $t<a_q$. One ordering per receiver suffices for all divisors simultaneously. Under gcd take the shorter prefix at each prime, and under lcm take the longer one. The total of each colour, hence the weights in (13j), is invariant. Along a chain of divisors the exposed prefixes give an increasing filtration. At $q=19$ the two rows in the example preceding [MF.LEM004](#MF.LEM004), considered on their own, give one occurrence each. The first draw is fair and the second is forced.

There is also a symmetry directly in (13a). For a fixed column the uniform residue law permits all permutations of the off-diagonal entries. The passing event preserves permutations within groups of equal $m_i$ because their factors are identical functions. After conditioning on a pass, whenever it has positive probability, these groups remain exchangeable. Revealing named orders or the actual prime bases can reduce the symmetry further. A permutation legal for one sampled column need not send a tuple of physical primes to another such tuple. $\square$

## The filtrations and the symmetries {#forest-symmetry}

A $\sigma$-field, or *tribu*, specifies the questions answerable from a disclosure. A filtration is an increasing family of such fields. Forgetting the order of more and more observations instead gives a decreasing family. In the following statements equality of fields is understood up to null events.

### MF.THM013 · Exchangeable choices and visible colours {#MF.THM013}

Keep $N$ and the list of primes fixed. In (23) the forward history is

$$
 \mathcal F_L=\sigma(d,B_1,\ldots,B_L)=\sigma(D_L).
$$

The equality follows by taking gcds. Now let $A$ be a fixed CRT modulus and colour position $j$ by $c_j=r_j\bmod A$. More marks, such as a tree label or the result of a filter, can be appended if they are fixed before sampling. The group preserving these marks on the first $L$ positions is a product of symmetric groups, one for each colour. Its invariant field on the whole path is

$$
 \mathcal I_{A,L}=
 \sigma\big(d,(S_{c,L})_c,B_{L+1},B_{L+2},\ldots\big),
 \qquad S_{c,L}=\sum_{\substack{j\le L\\c_j=c}} B_j .
 \qquad\text{(25)}
$$

Indeed two paths belong to the same orbit exactly when these data agree. Within each finite class the bits can be put in any order under uniform counting. With $a$ ones among $b$ positions, after $h<b$ positions reveal $u$ ones the next price is $(a-u)/(b-h)$. Increasing $L$ decreases the field in (25). Replacing $A$ by a multiple increases it by splitting colours. At modulus $Q_L$ all the first $L$ positions have different colours. The bit law is still fair, but the only permutation of those positions preserving the named prime coordinates is the identity.

**Infinite representation.** More generally suppose a consistent law on paths is invariant under every finite permutation preserving a fixed finite set of colours, keeping $d$ fixed. For each infinite class let $\Theta_c$ be the limiting fraction of ones in that class. For each finite class retain its total $S_c$. Then

$$
 \bigcap_L\mathcal I_{A,L}=\sigma(d,(\Theta_c)_{c\ \text{infinite}},(S_c)_{c\ \text{finite}}).
 \qquad\text{(26)}
$$

Conditionally on these data the infinite classes have independent Bernoulli draws with parameters $\Theta_c$, and the finite classes are independently shuffled at their given totals. The parameters themselves can be dependent.

**Proof.** Condition on the core and the finite totals. On the first $n$ positions of each infinite class, conditioning also on counts gives independent uniform arrangements, by transitivity of the product group. For a fixed number $h_c$ of readings per infinite class, replacing drawing without replacement by independent draws costs at most $\sum_c\binom{h_c}{2}/n$ in total variation, by coupling until a position repeats. Take a weakly convergent subsequence of the joint frequency laws on their compact cube. The resulting mixture of product laws gives the exact probabilities of every fixed cylinder. Its mixed moments determine it by polynomial approximation. This is the finite-colour form of [the binary argument in Chapter 23](#CH23.LEM009).

The strong law in each component identifies the parameters with the asserted limits. They are invariant under finite permutations. Conversely, after fixing the displayed data, an invariant event ignores the order of every finite class. Approximate its indicator in mean by an event on finitely many remaining coordinates. A colour-preserving permutation can move that approximation to coordinates disjoint from any prescribed finite cylinder. Invariance and independence show, on letting the approximation error tend to zero, that the event is independent of every cylinder, hence of itself. Its conditional probability is zero or one. This proves (26). For the underlying exchangeability theorem see [Aldous, probability lectures, §25.2](https://www.stat.berkeley.edu/users/aldous/205A/sinho_chewi_notes.pdf#page=93). $\square$

With one colour the invariant field is $\sigma(d,\Theta)$. The tail of the bits alone is $\sigma(\Theta)$, by the strong law and conditional independence. Under uniform divisor counting $\Theta=1/2$ almost surely. Under a general exchangeable law with mixing measure $\lambda$,

$$
 \Pr(D_L\in\mathcal D(N))=\int(1-t)^L\,d\lambda(t)
 \longrightarrow\lambda(\{0\}).
$$

Thus exchangeability alone gives no universal decay rate. With fair bits $2^L\mathbf1_{D_L\in\mathcal D(N)}$ is a mean-one martingale for $\mathcal F_L$, since the next bit must be zero. It tends almost surely to zero and doubles along the exceptional all-zero path. It is not uniformly integrable. The event that the **sampled divisor** stays inside is distinct from multiperfection.

### MF.PROP004 · The residue walk and the spectrum it preserves {#MF.PROP004}

Suppose $A$ is coprime to $N$ and all the added primes $r_j$. Write $Y_L=D_L\bmod A$ and $Y_0=d\bmod A$. Under fair bits, for every character $\chi$ of $(\mathbb Z/A\mathbb Z)^\times$,

$$
 \mathbb E[\chi(Y_L)\mid d]=\chi(d)\prod_{j\le L}\frac{1+\chi(c_j)}2 .
 \qquad\text{(27)}
$$

This follows by multiplication of independent character values. Let $V$ be the subgroup generated by colours occurring infinitely often. After the last occurrence of all transient colours, the coset $Y_L V$ is fixed. Conditional on the path through that time the later law tends to uniform on this coset. Indeed characters trivial on $V$ are preserved. Each other character has a factor of absolute value strictly below one repeated infinitely often. Fourier inversion proves the claim. This describes exactly which residue information survives averaging.

For one fixed multiplier $c$, the **states** $Y_0,Y_1,\ldots$ under fair bits independent of $Y_0$ are exchangeable precisely when each occupied orbit of multiplication by $c$ has size one or two and the initial law is uniform within each such orbit. A longer orbit would permit $x\to cx$ with positive probability and forbid the reverse transition. On a two-cycle pair symmetry requires equal masses. Conversely the fair step produces a uniform fresh state within either small orbit, giving independent identical draws conditional on the orbit. $\square$

At modulus eight the orbit of 3 in the example is $\{3,5\}$. With the core fixed at 3 the initial state breaks exchangeability. From step one onward the fair walk is independent and uniform on the two states. At modulus sixteen, $7$ and $31$ have separated while $31$ and $127$ still agree. Swapping increments can preserve the endpoint yet change the intermediate states.

### MF.THM014 · Every fixed CRT reading can freeze while discrepancy grows {#MF.THM014}

There is a choice of fresh primes for which every fixed CRT observation of $D_L$ eventually stops changing, yet the limiting address remembers every bit. Put $W_0=N$ and, with an integer $j_0$ sufficiently large, choose recursively

$$
 n_j=\operatorname{lcm}((j+j_0)!,W_{j-1}),\qquad
 \operatorname{ord}_{r_j}(2)=n_j,\qquad
 W_j=W_{j-1}r_j .
 \qquad\text{(28)}
$$

The primitive-divisor theorem in [MF.PROP001](#MF.PROP001) supplies the primes. They satisfy $r_j\equiv1\bmod n_j$, so they are fresh, exceed $kN$ and satisfy (15) with $r_j-1\ge2m$ by choice of $j_0$. To realize the filters by repunits fix an odd prime $\ell>m$ dividing every $n_j$. The auxiliary seed $2^{n_j/\ell}$ need not be a vertex of the prime-rooted forest. It has order $\ell$ at $r_j$. Use the selected primes, without requiring the whole repunits to be pairwise coprime.

For **every** divisor path (23), $D_L$ has a limit $D_\infty$ in the profinite integers, the space of compatible residue systems over all positive moduli. Moreover

$$
 \begin{aligned}
 D_\infty&\equiv D_L\pmod{W_L},&
 \gcd(D_\infty,N)&=d,& \mathbf1_{D_\infty\equiv0\bmod r_j}&=B_j,\\
 \bigcap_{h\ge1}\sigma(D_L:L\ge h)&=\sigma(D_\infty)
   =\sigma(d,B_1,B_2,\ldots).
 \end{aligned}
 \qquad\text{(29)}
$$

The gcd is read on a representative modulo $N$. With uniform divisor counting let $\nu_L$ be the law of $D_\infty\bmod W_L$ and let $u_L$ denote uniform counting on **all** $W_L$ residues. Its entropy, relative entropy and total variation satisfy

$$
 \begin{aligned}
 \operatorname{Ent}(\nu_L)&=\log\tau(N)+L\log2,\\
 D_{\mathrm{KL}}(\nu_L\Vert u_L)&=\log W_L-\log\tau(N)-L\log2,\\
 \|\nu_L-u_L\|_{\mathrm{TV}}&=1-\tau(N)2^L/W_L .
 \end{aligned}
 \qquad\text{(30)}
$$

**Proof.** Eventually any fixed $A$ divides $(j+j_0)!$, so $r_j\equiv1\bmod A$. This proves stabilization simultaneously on all moduli. Moreover $W_L\mid n_j$ whenever $j>L$, proving the first congruence in (29). The core and the zeros recover the path data and the limit is measurable from every tail. Each of the $\tau(N)2^L$ positive divisors of $W_L$ gives a different residue, including zero for $W_L$ itself. They are equally likely by (23). This gives (30) by direct summation. The limiting law has no atoms since the cylinder masses on its support tend to zero. It is singular relative to Haar measure, since the nested support cylinders have Haar mass $\tau(N)2^L/W_L\to0$. $\square$

The tail of the cumulative state thus retains the entire history even when the tail of the independent increments is trivial. On this schedule, $W_j>W_{j-1}^2$, so $\log W_L\ge2^L\log N$. The divergence in (30) is a property of the sampling scheme for any odd $N$. There is also a separate price for multiperfection. From (15) and $\sum_j1/r_j<\infty$,

$$
 J_L\ge\log Q_L-L\log m-O(1)
      \ge(2^L-1)\log N-L\log m-O(1).
 \qquad\text{(31)}
$$

Furthermore $\sum_j\beta_{r_j}<\infty$. A solution would have $K_L=L-O(1)$ while the CRT reference has almost surely only finitely many passes. These are rates per selected prime. The modulus already grows at least doubly exponentially. The two relative costs in (30) and (31) refer to different populations.

### MF.THM021 · What one residue of a divisor reveals {#MF.THM021}

At $45$ we can add $127$ and see **less** of the exchange between seven and thirty-one. Which residue we keep matters. The following comparison keeps the [random divisor](#MF.THM012) and its success on the same board.

Fix the core $d\mid N$ and $L\ge2$ external primes with independent CRT pass bits of means $\beta_j<1$. Form $G_L=N\prod_j r_j^{P_j}$ from the sampled pass bits. Draw independent fair divisor bits. Report only
$$
 (D_L\bmod A,\ \mathbf1_{D_L\mid G_L}),\qquad (A,W_L)=1 .
$$
Exchange the **pass bits** at positions $i,j$ before reading. Leave the primes and the divisor choices in place. Put $c_j=r_j\bmod A$, and write $\tau_c$ for multiplication of a random residue by $c$. On the unit group let
$$
 m_*=\prod_{\ell\ne i,j}\frac{1+\beta_\ell}{2},\qquad
 \nu=\mathop{*}_{\ell\ne i,j}
 \frac{\delta_1+\beta_\ell\delta_{c_\ell}}{1+\beta_\ell}.
$$
The star means multiplication of independent group elements. The variation of the report law is
$$
 \boxed{D_A=\tfrac12|\beta_i-\beta_j|\,m_*
       \|\tau_{c_i}\nu-\tau_{c_j}\nu\|_{\mathrm{TV}}.}
 \qquad\text{(24a)}
$$

**Proof.** Neither using both primes nor omitting both distinguishes their assignment. On yes reports, the signed difference is $\tfrac14(\beta_i-\beta_j)m_*$ times the difference of the two translated probabilities above, both multiplied by $d$. This follows by conditioning on using just one of $i,j$. The residue without the answer has unchanged law. Reports with answer **no** therefore carry the opposite difference. Sum both parts in total variation.

If the two colours agree the loss is complete. For distinct colours,
$$
 \prod_{\ell\ne i,j}\frac{1-\beta_\ell}{1+\beta_\ell}
 \le\|\tau_{c_i}\nu-\tau_{c_j}\nu\|_{\mathrm{TV}}\le1 .
$$
Indeed multiplying a signed difference by a new factor sends it to $(\mu+\beta_\ell\tau_{c_\ell}\mu)/(1+\beta_\ell)$. Translation preserves its norm. Use the reverse triangle inequality successively, starting with distinct point masses. Hence even one report distinguishes every pair with different colours and different pass rates. The factor $m_*$ is the probability that the other choices succeed. Even the full mask pays this factor if one sees only a single yes or no for the divisor. $\square$

**Try three moduli.** At [the three primes for 45](#MF.EX001) exchange $7$ and $31$, and put $a=31/3969$ for the pass rate at $127$. Relative to the full mask and one answer the visible fractions are
$$
 A=8:\ 0,\qquad A=11:\ \frac1{1+a},\qquad A=16:\ 1 .
$$
At eight the two marks coincide. At eleven, $7\cdot127\equiv31$, so the two translates overlap at exactly one residue, with common mass $a/(1+a)$. At sixteen the translates have disjoint supports $\{7,9\}$ and $\{15,1\}$. With the first two primes alone, eleven already saw the entire exchange. The effect of the third prime on this comparison has two parts, the shared probability of passing and the additional collision.

### MF.COR009 · Which prime labels come back in the limit {#MF.COR009}

Keep one realization of the board and take $h$ fresh uniform masks, always with the same core. In addition to residue and answer, report the number of primes included in each mask. The infinite observations recover precisely the **number of passing primes per colour**, in the sense that their permutation-invariant field equals the field of these counts, up to null events.

**Proof.** Conditional on the counts every report has the same law as for any fixed assignment with these counts. Permuting mask positions within a colour preserves the residue, size and the uniform law. Conditional independence follows because the joint probability of any fixed word given the board is already a product determined by the counts. Conversely the limiting frequency of reports with size one, residue $dc$ and answer yes is $2^{-L}$ times the passing count of colour $c$, by the strong law. Conditional on the counts, the finite-cylinder argument of (26) gives the triviality of invariant events for independent identical draws. This proves the assertion.

If $F$ is the number of failures, a single mask succeeds with probability $2^{-F}$. Hence for the product CRT law the all-yes probability and its limit are
$$
 \mathbb E\,2^{-hF}
 =\prod_j\big(\beta_j+(1-\beta_j)2^{-h}\big)
 \longrightarrow\prod_j\beta_j .
$$
This part requires no disclosed colour or mask size. At a physical solution the answer is always yes. $\square$

With distinct colours the limiting counts determine all pass bits. The exchange defect for $h$ reports then tends to $|\beta_i-\beta_j|$. More precisely, if just these two colours occur once each, the fraction of this distance lost is at most $(1-2^{1-L})^h$. Observe which of the two singleton masks appears first. This event and its label are independent of the board. The answer at that time alone has distance $|\beta_i-\beta_j|$ under exchange. Only when neither singleton appears can we lose any of the distance. For $L=2$ this is exact. The empty mask and the mask containing both primes are invariant under exchange on every board. At $7,31$ modulo eleven the lost fraction is therefore $2^{-h}$. With equal colours the defect is zero for every $h$.

Each mask may ask about many primes. In [the next experiment](#MF.THM015) one question reads just one prime.

## De Finetti on the filter answers {#forest-fin}

There are two indices now. The number $L$ counts distinct prime coordinates. The number $h$ counts questions to an observer who may encounter one coordinate repeatedly. We specify which object is sampled once, which one is sampled again, and which labels are hidden.

### MF.PROP005 · When the raw trajectory cannot be exchangeable {#MF.PROP005}

Under the CRT reference the fresh pass bits are independent with means $\beta_{r_j}\to0$. An exchangeable law for this ordered list would require all the means to agree, hence all to vanish. At a hypothetical solution every mean is positive because the true tuple passes.

For the physical trajectory take **any** probability distribution on candidates, sampling one candidate once and retaining it forever. Use a prescribed sequence of distinct eligible primes for each candidate. Put $E=\mathbf1_{\sigma(N)=kN}$. Then $P_j=E$ eventually by (18), and

$$
 \bigcap_{h\ge1}\sigma(P_j:j\ge h)=\sigma(E).
 \qquad\text{(32)}
$$

Indeed $E$ is the limit, and every tail event has the same value on any two sequences with the same eventual constant. If this law is exchangeable, $\Pr(P_i\ne P_j)$ is the same for all distinct pairs. For consecutive indices it tends to zero, so the law is a mixture of the two constant paths. Any positive probability of a partial success on a nonsolution precludes exchangeability.

**Hiding the order for a finite time.** Uniformly permute $L>1$ distinct independent CRT tests with means $\beta_i$. The answers are finitely exchangeable, with covariance between different positions

$$
 -\frac{\operatorname{Var}_{i}(\beta_i)}{L-1}
$$

where $i$ is uniform on the list. Average $\beta_i\beta_j$ over ordered distinct pairs and subtract the squared mean. If the means differ, this law has no infinite exchangeable extension. Such an extension would have covariance equal to the nonnegative variance of its directing parameter by [CH23.LEM009](#CH23.LEM009). The failure persists even if all the means are small. $\square$

### MF.THM015 · Repeated anonymous questions about one CRT assignment {#MF.THM015}

For a finite or countable list, draw the entire CRT assignment **once**. Let $P_j$ be its fixed pass bits, with independent laws of means $\beta_j$. These may be the internal events (13a) or the fresh events (14). At each reading choose an index $I_h$ independently with the same weights $\pi_j>0$, $\sum_j\pi_j=1$, independently of the assignment. Disclose only $Y_h=P_{I_h}$. The directing parameter and the answer filtration are

$$
 \Theta=\sum_j\pi_j P_j,\qquad
 \mathcal A_h=\sigma(Y_1,\ldots,Y_h).
$$

Conditional on $\Theta$ the answers are independent Bernoulli draws with parameter $\Theta$, since this is their conditional law given the whole assignment. Thus the probability of a specified answer word with $u$ ones is $\mathbb E[\Theta^u(1-\Theta)^{h-u}]$. The next pass price is the bounded martingale $\mathbb E[\Theta\mid\mathcal A_h]$. It tends to $\Theta$, which is recovered by the limiting sample mean. The tail and permutation-invariant fields of the answers both equal $\sigma(\Theta)$ by (26). These fields need not reveal the underlying unit residues.

Write $p_h=\Pr(Y_1=\cdots=Y_h=1)=\mathbb E\Theta^h$. Then

$$
 p_h\downarrow\Pr(\Theta=1)=\Pr(P_j=1\ \text{for all }j).
 \qquad\text{(33)}
$$

The first equality follows by bounded convergence and the second uses every weight being positive. On a finite board of $l$ tests with $\beta_j>0$, put $v=\prod_j\beta_j$, $o_j=\beta_j^{-1}-1$, $\pi(T)=\sum_{j\in T}\pi_j$ and $R_h=\sum_j o_j(1-\pi_j)^h$. For $h\ge1$,

$$
 \boxed{1+R_h\le
 \frac{p_h}{v}=\sum_{T\subseteq\{1,\ldots,l\}}
       \left(\prod_{j\in T}o_j\right)(1-\pi(T))^h
 \le e^{R_h}.}
 \qquad\text{(34)}
$$

**Proof.** The exact failed set $T$ has probability $v\prod_{j\in T}o_j$. All readings must avoid it. Retain the empty set and singletons for the lower bound. For the upper bound use $1-\pi(T)\le\prod_{j\in T}(1-\pi_j)$ and expand $\prod_j(1+o_j(1-\pi_j)^h)$. $\square$

Consequently the unrecovered information $\log(p_h/v)$ lies between $\log(1+R_h)$ and $R_h$. It tends to zero along any sequence of finite experiments exactly when $R_h\to0$. For a solution, every reading of the physical board answers yes. Its transcript has total variation $1-p_h$ from the reference. Repeated questions eventually recover the original finite cost $-\log v$, even if the labels are never disclosed.

With uniform weights only the number of successes can be learned from the infinite answer sequence. By contrast, on a countably infinite list the weights $\pi_j=2\cdot3^{-j}$ reveal every **pass bit** in the limit. The first differing term of two ternary sums exceeds the sum of all later weights. This choice is an observation protocol. It assigns no distribution to the existence of solutions.

### MF.COR006 · A finite exchangeable form of the additive question {#MF.COR006}

On the internal board use exactly the projected pass fractions $\beta_q^*$ of (13a). For a genuine solution set $K=\log N$ and $h=\lceil K+s\log s\rceil$. Then

$$
 \boxed{e^{-J_{\mathrm{unit}}}\le\inf_\pi p_h
       \le\exp\{1-\min(J_{\mathrm{unit}},K)\}.}
 \qquad\text{(35)}
$$

Thus [MF.OBS003](#MF.OBS003) is equivalent to $\inf_\pi p_h\ll_k N^{-1}$ at this finite horizon. The infimum is over fixed positive sampling weights chosen before seeing any answers.

**Proof.** The lower bound follows from the all-pass event on the whole board. Each rate is positive at a solution. Choose $0\le a_q\le-\log\beta_q^*$ with total $D=\min(J_{\mathrm{unit}},K)$ by taking successive terms up to the cap. Increase the rates to $\exp(-a_q)$, which can only increase the chance of all yes by coupling with the same uniform random numbers. For $s\ge2$ choose

$$
 \pi_q=(a_q+\log s)/(D+s\log s).
$$

Then the enlarged board has $R_h\le\sum_q e^{a_q-h\pi_q}\le1$ in (34). This proves (35). For $s=1$ the same bit is always read. $\square$

The horizon can even be chosen as $(1+o(1))\log N$ as $s\to\infty$. If $\Omega/s>(\log s)^2$, then $K\ge\Omega\log3$ suffices in (35). Otherwise take $h=\lceil K+s\rceil$ and $\pi_q=(b_q\log q+1)/(K+s)$. The product bound in the proof of (34) gives

$$
 p_h\le\prod_{q\mid N}(\beta_q^*+e^{-h\pi_q})
 \le N^{-1}\prod_{q\mid N}(A_q+e^{-1}).
$$

In this range $\sum_{q\ge s,\,q\mid N} A_q=o(s)$ by the proof of [MF.COR005](#MF.COR005), taking any fixed $0<c<c'<1/\log2$. Those factors contribute at most $-s+o(s)$ in logarithm by $\log(1+eA_q)\le eA_q$, where $e=\exp(1)$. For $q<\sqrt s$ the positive logarithms cost $O(\sqrt s\log s)$ by (13d). For $\sqrt s\le q<s$ group into $s/2^{j+1}<q\le s/2^j$. The prime number theorem bounds their number per group by $O(s/(2^j\log s))$ and (13d) bounds the positive cost per prime by $O(1+j+\log\log s)$. Their sum is $o(s)$. Thus $p_h\le N^{-1}\exp(-s+o(s))$ here. The finite reformulation still requires an arithmetic upper bound in the unrestricted case.

### MF.THM016 · Infinite anonymous readings of the growing forest {#MF.THM016}

Use the schedule (28), the CRT law of (16) and $\pi_j=2\cdot3^{-j}$. Assume every $\beta_j=\beta_{r_j}>0$, as is necessary at a solution. Put $a_j=-\log\beta_j$. The directing law of $\Theta$ is concentrated on a countable set, since almost surely only finitely many $P_j$ are one. It has no atom at one, but every neighbourhood of one has positive mass. Every finite prefix can pass.

The all-yes information obeys

$$
 \boxed{-\log p_h\sim
    \sum_{j\ge1}\min\{a_j,\,2h\,3^{-j}\},\qquad
 h^{\log2/\log6}\ll_N -\log p_h=o(h).}
 \qquad\text{(36)}
$$

At the same time the next pass price after $h$ consecutive passes tends to one. Hence an increasingly favourable prediction can coexist with a diverging cumulative cost.

**Proof.** For every $L$,

$$
 v_L(1-3^{-L})^h\le p_h\le v_L+\exp(-2h\,3^{-L}).
$$

If the first $L$ tests pass, their total weight is $1-3^{-L}$. If one fails, at least $2\cdot3^{-L}$ is missing. Taking first $h\to\infty$ and then $L\to\infty$ in the lower bound proves $-\log p_h=o(h)$. For the power lower bound take $L=\lfloor\log h/\log6\rfloor$ in the upper bound and apply (31). The predictive price $p_{h+1}/p_h$ is nondecreasing by Cauchy–Schwarz. Its limit is one since $p_h^{1/h}\to1$.

For the asymptotic put $Z=1-\Theta$ and

$$
 F(t)=-\log\mathbb E e^{-tZ}
     =\sum_j-\log\big(\beta_j+(1-\beta_j)e^{-t\pi_j}\big).
$$

The product follows by independence and bounded convergence. Each summand is concave, is at most $\min(a_j,t\pi_j)$ and differs from this minimum by at most $\log2$. Indeed the quantity inside the logarithm lies between the larger of $\beta_j,e^{-t\pi_j}$ and twice that value. Beyond $\lceil\log h/\log3\rceil$ the sum of the minima is at most one. Thus $F(h)$ differs from the sum in (36) by $O(\log h)$.

We have $F(h)\le-\log p_h=o(h)$ and $F(h)\to\infty$ because $Z>0$ almost surely. For $0<\epsilon<1$, restrict to $Z\le\epsilon$ and use $\log(1-Z)\ge-Z/(1-\epsilon)$. This gives

$$
 p_h\ge e^{-F(h/(1-\epsilon))}-e^{-h\epsilon/(1-\epsilon)}.
$$

Concavity and $F(0)=0$ give $F(h/(1-\epsilon))\le F(h)/(1-\epsilon)$. The subtracted term is negligible for fixed $\epsilon$. Letting $\epsilon$ decrease to zero proves $-\log p_h\sim F(h)$. The power lower bound now absorbs the $O(\log h)$ error. $\square$

**What persists at infinity.** The forward history of the cumulative divisor retains all its bits. The unordered choices retain their limiting frequencies and any protected finite totals. On the physical path the tail of the pass bits retains just the truth of (1). For anonymous readings the tail retains the directing parameter, which can encode the entire pass pattern or just its weighted total. These statements concern different disclosures of the same marked structure. None turns a Haar-null set into an empty set.

## Optimizing the questions on one board {#forest-optimum}

### MF.THM018 · The exact optimum on the hidden board {#MF.THM018}

Use the original unit tests (13a). Write $P$ for the law of the whole vector of pass bits $P_q$, $K=\log N$, $J=J_{\mathrm{unit}}$ and $u_h=\inf_\pi\mathbb E_P\Theta^h$. At a solution every $\beta_q^*>0$. For every strictly positive choice of weights the mass at one is **exactly** $e^{-J}$. At any fixed horizon the infimum is the minimum over the closed simplex by continuity.

For an integer $h>1$ put $r=h/(h-1)$. For a probability law $\nu$ supported on the support of $P$, set $f=\nu/P$ there and $D_r(\nu\Vert P)=\log(\mathbb E_P f^r)/(r-1)$. Then

$$
 \boxed{-\log u_h=\min_{\nu\ll P}
 \left\{D_r(\nu\Vert P)-h\log\min_q\mathbb E_\nu P_q\right\}.}
 \qquad\text{(37)}
$$

A zero minimum pass probability has infinite cost. The point mass at the all-pass vector has cost $J$. Every alternative in (37) trades a change in the law of the board against its least likely pass.

**Proof.** By Hölder,
$\min_q\mathbb E_\nu P_q\le\mathbb E_\nu\Theta\le
(\mathbb E_P f^r)^{1/r}(\mathbb E_P\Theta^h)^{1/h}$.
Minimize over the weights. For equality let $\Theta_*$ use minimizing weights and take $f=\Theta_*^{h-1}/\mathbb E_P\Theta_*^{h-1}$. The denominator is positive by the all-pass event. Moving towards the vertex for $q$ has nonnegative derivative at the minimum, so

$$
 \mathbb E_P[\Theta_*^{h-1}P_q]\ge\mathbb E_P\Theta_*^h .
$$

Equality holds at every positively weighted coordinate by averaging. Hence $\min_q\mathbb E_\nu P_q=\mathbb E_\nu\Theta_*$ and Hölder is sharp. This proves (37) even if some optimal weights vanish. $\square$

**Example.** For two independent tests with probabilities $1/2,1/4$ at $h=2$, the moment at weights $t,1-t$ is $(1+3t^2+(1-t)^2)/8$. Its minimum is $7/32$ at $t=1/4$. The tilted law gives each coordinate mean $7/10$, since $\mathbb E_P\Theta_*=5/16$. The atom at one stays $1/8$. This is an example of sampling, with no assertion of multiperfection.

**Where to use the arithmetic.** The actual donors determine which lists of primes and exponents can occur. For each such list [the CRT experiment](#MF.THM015) still gives a product law $P$. The optimizing tilt is a tool for computing the cost. Imposing the observed donor allocation on its support would change the experiment. At $h=\lceil K+s\log s\rceil$, [the finite criterion](#MF.COR006) sandwiches $-\log u_h$ between $\min(J,K)-1$ and $J$. Thus even a complete optimization cannot bypass the atom at one. We next constrain that atom using the flow of actual prime powers.

### MF.LEM008 · A capacity bound across different lengths {#MF.LEM008}

Put $L_i=\log p_i$ for a donor, $x=\log s$, $y=\log x$ and use $D(m)$ of (13r). For a prime $\ell$ let $I_\ell=\{i:\ell\mid m_i\}$ and $K_\ell=\sum_{i\in I_\ell}e_i L_i$. Every genuine odd solution satisfies

$$
 (2-1/\ell)K_\ell\le K+\log k \qquad(\ell\nmid kN).
 \qquad\text{(38)}
$$

At fixed $k$, uniformly as $s\to\infty$ with **no length cutoff**,

$$
 \boxed{\overline D=\frac1K\sum_i e_iL_i D(m_i)
   \le \left(1-\frac1{2k}+o(1)\right)y.}
 \qquad\text{(39)}
$$

![The length-three and length-nine rows at 5 and 17 both export their factors to primes one modulo three. If three is absent these receivers must have lengths prime to three.](../Figures/forest-cut.svg)

*The cut for three.* The rows $R_5(3)=31$ and $R_{17}(9)$ illustrate the forced direction when $3\nmid kN$. A base one modulo three with length divisible by three would force three back into the product. The example specifies only two rows.

**Proof.** For $i\in I_\ell$ take $d=m_i/\ell$. The factor $R_{p_i^d}(\ell)$ of $R_{p_i}(m_i)$ has log at least $(m_i-d)L_i$. Each of its prime factors $q$ differs from $\ell$ by the hypothesis, so $p_i^d$ has order $\ell$ modulo $q$. Thus $q\equiv1\bmod\ell$. If $q=p_j$ with $j\in I_\ell$, then $R_q(m_j)\equiv m_j\equiv0\bmod\ell$, impossible. All these factors must therefore fit into the complementary columns and the allowance from $k$. By [the exact allocation](#MF.LEM004),

$$
 (1-1/\ell)K_\ell\le\sum_{i\in I_\ell}(m_i-d_i)L_i
 \le K-K_\ell+\log k,\qquad d_i=m_i/\ell .
$$

For (39) expand $\overline D=\sum_\ell(K_\ell/K)\log\ell/(\ell-1)$. Since $2^{\omega(m_i)}\le\tau(m_i)\le s+\omega(k)+1$, each row has $O_k(x)$ prime factors. Those above $Z=xy$ cost $O_k(x\log Z/Z)=O_k(1)$ per row. Below $Z$ use (38) for missing primes and $K_\ell/K\le1$ otherwise. Since $\ell/(2\ell-1)=1/2+O(1/\ell)$, [Mertens' estimate](https://web.williams.edu/Mathematics/lg5/mertens.pdf) gives

$$
 \overline D\le\tfrac12\log Z+
     \tfrac12\sum_{\ell\le Z,\ \ell\mid kN}\frac{\log\ell}{\ell-1}+O_k(1).
$$

The present primes up to $\log Z$ cost $O(\log\log Z)=o(y)$. The larger present primes divide $N$ eventually. Their reciprocal sum is at most $\log k+o(1)$ since $\prod_{p\mid N}(1+1/p)\le k$ and the sum of their inverse squares tends to zero. Replace $\ell-1$ by $\ell$ at bounded cost and put $a=(\log Z)/k$. Their weighted sum is at most

$$
 a(\log k+o(1))+
 \sum_{Z^{1/k}<\ell\le Z}\frac{\log\ell-a}{\ell}
 =(1-1/k)\log Z+o(y).
$$

Indeed the reciprocal sum on this last interval is $\log k+o(1)$ by partial summation, and its log-weighted sum is $(1-1/k)\log Z+O(1)$. Now $\log Z=y+o(y)$. This uses the cuts to average a sum over prime labels. It never multiplies their survival probabilities. $\square$

### MF.THM019 · Several donor lengths without a dominant one {#MF.THM019}

Fix $k$ and let $s\to\infty$ along genuine odd solutions. Write $B=\Omega/s$. Choose a lower exponent $b\ge1$ and a set $E$ of exceptional rows. Suppose for fixed $C\ge1$ and $0<\delta<1$ that

$$
 \begin{gathered}
 B\le Cb,\qquad M\le s^C,\qquad \#E\le s^{1-\delta},\\
 e_i\ge b\ (i\notin E),\qquad e_i\le Cb\ (i\in E),\\
 t=\#\{m_i:i\notin E\}=s^{o(1)},\qquad V=\log(s(b+1)).
 \end{gathered}
 \qquad\text{(40)}
$$

If $\#E\le1$ the polynomial cutoff on $M$ can be omitted. Then

$$
 \boxed{\frac{\mathcal L}{sy}\le -1+\frac{\log t}{y}
   +\left(\frac{\overline D}{y}+o(1)\right)\frac{K}{sbV}.}
 \qquad\text{(41)}
$$

In particular, when $M=O(b)$ we have

$$
 \frac{\mathcal L}{sy}\le -1+\frac{\log t}{y}
       +(\kappa+o(1))\frac{B}{b},
 \quad
 \kappa=
 \begin{cases}
 \theta/2 & M=o(s),\ \log\log(3M)\le(\theta+o(1))y,\\
 1-1/(2k) & \text{in general}.
 \end{cases}
 \qquad\text{(42)}
$$

Here $0\le\theta\le1$ is fixed, with $\theta=1$ always available in the first case. Neither the multiplicities of the ordinary lengths nor the ratios of their divisor counts are prescribed.

**Proof.** It suffices to work on $\mathcal L\ge-sy$. Since $K\ge b\log(\lfloor s-s^{1-\delta}\rfloor!)$, we have $K\gg sbx$. If $\#E\le1$, use the small-prime argument of [MF.THM009](#MF.THM009). From (13d), $S\ll s\log(sM)$. At least two support primes are at most $10s$, so some such receiver has exponent at least $b$. Lifting gives $b\ll s^2\log(sM)$. Since $M\le1+sB$, this implies $M\le s^4$ eventually. We may enlarge $C$ accordingly. In particular $V\asymp x$ and $S\ll sx$.

**Removing exceptional rows from the local bound.** Put $P_0=s^{2C+6}$ and $T=\sum_{q\mid N,\,q>P_0} L_q$. By (13d) the log contribution above $P_0$ is at most $-T/2$. For the remaining primes remove 3, the exceptional receivers, primes dividing any ordinary length, and columns where

$$
 \sum_{i\in E}\frac{\gcd(m_i,q-1)+q\mathbf1_{q\mid m_i}}{q-1}>s^{-\delta/2}.
$$

Each exceptional row sums to $O_C((1+x)\tau(m_i))$ here, by grouping $q-1=gh$ by the gcd $g$ and summing $1/h$, then counting the prime divisors of $m_i$. Uniformly for $m\le s^C$, $\tau(m)=s^{o(1)}$. Indeed for fixed $\eta>0$ the inequality $a+1\le p^{\eta a}$ holds for all large primes and its ratio is bounded at each remaining prime. Multiply and let $\eta$ decrease to zero. Thus we remove at most $s^{1-\delta/2+o(1)}+O_C(tx)$ columns below $P_0$. Their positive logarithms cost $o(s)$ by (13d). Call the remaining set $Q$.

**Grouping by possible orders.** For each ordinary length $m$ set $\lambda_m=(b+1)/m\le1$. At $q\in Q$ choose a length maximizing $\lambda_m\gcd(m,q-1)$, breaking ties by increasing $m$. Put $g=\gcd(m,q-1)$ for the chosen length, $h_q=(q-1)/g$ and

$$
 X_q=\log\frac{b+1}{\lambda_m g},\qquad
 H=\sum_{m\ \mathrm{distinct,\ ordinary}}\tau(m)=s^{o(1)},\qquad
 Y_q=\min(X_q,\log H).
$$

Both costs are nonnegative. By [the first-digit bound](#MF.LEM003) the ordinary terms in $A_q$ are at most $\sum_{i\notin E}\gcd(m_i,q-1)/(q-1)$. Since $\sum_{i\notin E}1/\lambda_{m_i}\le s+\sum_i m_i/(b+1)\ll_C s$, we obtain

$$
 A_q\ll_C s\lambda_m/h_q+s^{-\delta/2}.
$$

Group by the chosen pair $(m,g)$ and denote each group size by $n_{mg}$. The $j$th multiplier in increasing order satisfies $h_q\ge j$ and $h_q\gg j\log(2j)\varphi(g)/g$ by the [Brun–Titchmarsh bound](https://dms.umontreal.ca/~andrew/PDF/Book.To1.4.pdf#page=44). Here $g/\varphi(g)\ll_C y$ by Mertens' estimate up to $x$ and $\omega(g)\ll_C x/\log x$ for the factors above $x$. For $j\ge\sqrt s$ this gives $A_q\ll_C sy/(jx)$, including the error since $j\le s$. The $H\sqrt s$ possible earlier positions cost $o(s)$ even at $O_C(x)$ apiece.

A first consequence of $h_q\ge j$ is $\sum_{q\mid N}\log^+ A_q\le s\log H+O_C(s)=o(sx)$, by the factorial bound in each group and concavity. We use $\log^\pm u=\max(0,\pm\log u)$. Therefore $\sum\log^- A_q=o(sx)$, $T=o(sx)$ and $\#Q=s-o(s)$. The sharper rank bound, again using $\log(n!)\ge n\log n-n$, gives

$$
 \mathcal L\le -sy+\sum_{m,g} n_{mg}\log(s/n_{mg})-T/2+o(sy).
$$

The sum is over nonempty groups. With $Y_{mg}$ the common clipped cost, we have

$$
 \sum_{m,g} e^{-Y_{mg}}\le 1+\sum_m\frac{\lambda_m\sigma(m)}{b+1}
 \ll_C 1+ty
$$

because $\sigma(m)/m\le m/\varphi(m)$. Jensen's inequality for $\log$, with weights $n_{mg}/\#Q$ applied to $se^{-Y_{mg}}/n_{mg}$, yields

$$
 \mathcal L\le -sy+s\log t+\sum_{q\in Q}Y_q-T/2+o(sy).
 \qquad\text{(43)}
$$

**Charging the actual payments.** For every ordinary donor $i$ and $q\in Q$,

$$
 X_q\le \log\frac{m_i}{\gcd(m_i,q-1)} .
$$

For each prime power $\ell^a\mid m_i$, sum its $\log\ell$ contribution when $\ell^a$ divides the quotient on the right. By the one-row proof of [the shortening bound](#MF.LEM004), the weight there is at most $(m_i/\ell^a-1)L_i+\epsilon_i\le e_iL_i/\ell^a+\epsilon_i$. Hence

$$
 \sum_{q\in Q}\sum_{i\notin E}w_{iq}Y_q
 \le K\overline D+\log k\log M .
$$

The incoming weight from $E$ is at most $Cb(O_C(s^{1-\delta}x)+T)+\log k$ by the row sums. Each such unit is charged at most $\log H=o(x)$. Since each retained column receives at least $bL_q$,

$$
 \sum_{q\in Q} L_qY_q
 \le K\overline D/b+o(sxy)+o(x)T .
 \qquad\text{(44)}
$$

**Removing the log weights.** Fix $0<\eta<1/2$. At most $Hs^{1-\eta}$ columns have $h_q<s^{1-\eta}$. On the rest $L_q\ge(1-\eta)x$ and $L_q\ge V-\eta x-X_q$. To use the second inequality we first remove the columns where $X_q>\eta x$. For ordinary donors the same shortening estimate bounds $\sum w_{iq}X_q$ by $K\overline D+\log k\log M$. Thus on those columns the sum of $w_{iq}Y_q$ from ordinary donors is at most $\log H/(\eta x)$ times this bound. For exceptional donors keep the previous estimate. Using $L_q\ge(1-\eta)x$, their combined contribution to $\sum Y_q$ is

$$
 o(Ky/(bx))+o(sy)+o(1)T .
$$

The small multipliers cost at most $Hs^{1-\eta}\log H=o(s)$. On all remaining columns $L_q\ge V-2\eta x$. Divide (44) by this lower bound, insert in (43), absorb $o(1)T$ into $-T/2$ and let $\eta$ tend to zero. This proves (41), since $\overline D=O_k(y)$ by [the capacity bound](#MF.LEM008) and $K/(sbV)$ is bounded below.

**Comparable exponents.** From $A_q\le2sB/(q-1)$ for $q\ge5$ and the negative log estimate, $\sum_{q\mid N}(L_q-V)_+=o(sx)$. If $M=O(b)$, it follows that $K\le sBV+o(sbx)$. Substituting (39) proves the general case of (42).

For the first case, extend the cut to primes $\ell$ dividing $kN$ as well. The factor $R_{p_i^{m_i/\ell}}(\ell)$ can now pay $\ell$ itself, at total cost at most $a_\ell\log\ell$. Any other internal recipient in $I_\ell$ must be a prime $p_j\equiv1\bmod\ell$ with $\ell\mid m_j$. There are at most $a_\ell$ such rows because each sends at least one unit to $\ell$. For $\ell\le\log(3M)$ we have $a_\ell\le M+O_k(1)=o(s)$. Uniformly any $o(s)$ support primes have total log $o(sx)$ by the preceding positive-part estimate, hence total receiving capacity $o(K)$ when $M=O(b)$. The column at $\ell$ and the fixed external allowance also cost $o(K)$. We obtain $K_\ell/K\le1/2+O(1/\ell)+o(1)$ uniformly in this interval. Larger prime divisors cost $O(1)$ per row by summing $\log\ell$ over divisors and dividing by $\log(3M)-1$. Thus $\overline D\le\tfrac12\log\log(3M)+o(y)$, which proves (42). $\square$

### MF.COR008 · A shorter horizon for the optimized moment {#MF.COR008}

Suppose at fixed $k$ a family of actual odd solutions has $s\to\infty$ and $J\ge K+(c-o(1))sy$ for a fixed $c>0$. For every fixed $0\le\gamma<\sqrt{2c}$ put $h_-=\lceil K-\gamma\sqrt{Ksy}\rceil$. Then

$$
 \boxed{N u_h\le
 \exp\{-(c-\gamma^2/2-o(1))sy\}\qquad(h\ge h_-).}
 \qquad\text{(45)}
$$

This applies in particular when the sum of the two positive terms on the right of (41) has limit superior at most $1-c$, with its error included. In the comparable case (42) it suffices that

$$
 \limsup_{s\to\infty}\left(\frac{\log t}{y}+\kappa\frac{B}{b}\right)\le1-c .
 \qquad\text{(46)}
$$

**Proof.** Write $a_q=-\log\beta_q^*$. For $J>0$ take weights $a_q/J$, using continuity at the boundary as in [the exact optimum](#MF.THM018). For every integer $h\ge1$, maximizing $z^h e^{-Jz}$ on $z\ge0$ and using independence gives

$$
 u_h\le\left(\frac{h}{eJ}\right)^h
 \mathbb E_P\exp\left(\sum_q a_qP_q\right)
 =\left(\frac{h}{eJ}\right)^h\prod_q(2-\beta_q^*)
 \le 2^s\exp\{-h(1+\log(J/h))\}.
 \qquad\text{(47)}
$$

The moments decrease with $h$. Use $h=h_-$ and replace $J$ in the bound by its lower bound $J_0=K+(c-o(1))sy$. Since $K\ge\log(s!)$, $sy=o(K)$. Taylor expansion gives

$$
 h_-(1+\log(J_0/h_-))
 =J_0-\frac{(J_0-h_-)^2}{2J_0}
 +O\left(\frac{|J_0-h_-|^3}{J_0^2}\right)
 =K+(c-\gamma^2/2-o(1))sy .
$$

Here rounding contributes $o(sy)$ and $s\log2=o(sy)$. This proves (45). Apply [the mixed-length estimate](#MF.THM019) with $\mathcal L=K-J$ for the last assertion. $\square$

**The cost at exactly $\lceil K\rceil$ readings.** Even without (40), write $D=\min(J,K)$ and use the capped costs $a'_q$ of (35) with sum $D$. Put $u=K/s>1$, $T_0=K+s\log u$ and $\pi_q=(a'_q+(T_0-D)/s)/T_0$. Then

$$
 0\le \log^+(Nu_{\lceil K\rceil})-\mathcal L_+
 \le \frac{s^2}{K}\left(1+\tfrac12\log^2(K/s)\right)=o(s).
 \qquad\text{(48)}
$$

Indeed the lower bound is the all-pass atom. Increase the rates to $e^{-a'_q}$. Use $\Theta^{\lceil K\rceil}\le\Theta^K$ and maximize $z^K e^{-T_0z}$ as in (47). Each factor of $\mathbb E e^{T_0\Theta}$ on this enlarged board is at most $1+e^{(T_0-D)/s}$. Taking logs, the excess over $K-D$ is at most

$$
 T_0-K-K\log(T_0/K)+s e^{-(T_0-D)/s}.
$$

Apply $\log(1+v)\ge v-v^2/2$ for $v\ge0$. This proves (48), since $u\to\infty$. In particular the error is bounded for $K\ge s^2\log^2s$ for large $s$ by monotonicity of $(1+\tfrac12\log^2u)/u$. The estimate isolates the cost of the finite horizon from the arithmetic loss.

**Why the strict margin in (45) matters.** Consider abstract independent bits of equal rate $\exp(-J/s)$ with $K=s\log s$, $J=K+csy$ and $\gamma=\sqrt{2c}$. Take $h=h_-$. Permutation averaging and convexity make uniform weights optimal. Requiring a specified set of $m$ bits to pass gives $u_h\ge e^{-Jm/s}(m/s)^h$. Choose $m$ nearest to $sh/J$. The log bound loses $O(K/s^2)$ relative to its continuous maximum at $m/s=h/J$, by the second derivative near one. With $v=\sqrt{sy/K}$,

$$
 \log(e^K u_h)\ge K-h(1+\log(J/h))-O(K/s^2)
 =\left(2\gamma^3/3+o(1)\right)Kv^3\longrightarrow+\infty .
$$

Indeed $h/K=1-\gamma v+O(1/K)$ and $J/K=1+\gamma^2 v^2/2$. This shows that the endpoint cannot follow from the total rate alone. These equal rates need not come from any arithmetic list.

**A bound with a constant depending only on $k$.** Suppose all exponents are at most $2b$ and, except for at most one, are at least $b$. Count the distinct lengths among the latter rows by $t$. If

$$
 t\le(\log s)^{1/(4k)},\qquad B/b\le1+1/(4k),
$$

then (46) holds with $c=1/(8k^2)$, since $1/(4k)+(1-1/(2k))(1+1/(4k))=1-1/(8k^2)$. In this entire class,

$$
 \inf_\pi\mathbb E_P\Theta^{\lceil K+s\log s\rceil}\ll_k N^{-1}.
$$

Indeed $M\le2b+1$, there is no cutoff needed on $b$, and all the structural constants can be fixed independently of $k$. For large $s$ use (45) with $\gamma=0$, uniformly by applying the result to any sequence of failures. For bounded $s$ use (35) and [the bounded-support argument](#MF.OBS003).

**Example of the range.** Take $k=2$. With no exceptional rows, $M=O(b)$ and $B/b=1+o(1)$, as many as $(\log s)^{1/4-\epsilon}$ distinct lengths are allowed for any fixed $0<\epsilon<1/4$. No polynomial cutoff is needed. More concretely, suppose half the ordinary exponents are $b$ and half $3b/2$ up to rounding of the counts, with $4\mid b$, and there is one exceptional exponent of size $O(b)$ at the Euler prime. Then $B/b=5/4+o(1)$ and (46) holds with $c=1/16$, using $\kappa=3/4$. Thus $Nu_{\lceil K\rceil}\le\exp\{-(1/16-o(1))sy\}$. This calculation concerns the consequences of the exponent profile if it occurs. It supplies no example of an odd perfect number.

**The unrestricted question.** The [next two estimates](#forest-lengths) improve the ranges for repeated and for mixed lengths. At the horizon of [MF.COR006](#MF.COR006), (45) implies the requested constant bound in these ranges. For any fixed structural parameters and fixed positive margin in (46), bounded $s$ costs a bounded factor by [MF.OBS003](#MF.OBS003) and (35). The unrestricted estimate $Nu_{\lceil K+s\log s\rceil}\ll_k1$ remains unresolved. In (43) the cost of the different groups can reach $s\log t$. In (44) an incoming unit at $q$ is normalized by a column capacity of at least $b\log q$. Large incoming weights concentrated on a few receivers can make $K/(sbV)$ too large. The universal cut (39) controls a weighted mean and does not by itself control either of these losses. Any proof for all solutions must in particular bound $Ne^{-J}$, whatever weights are used to ask the questions.

## Paying for many exceptional lengths {#forest-lengths}

A donor with an enormous length may have many divisors. Only a short part of this list can affect the receiver estimates. For small divisors of the length, a large cyclotomic factor has to go somewhere. If all the ordinary columns together could not take it, a different exceptional column has to receive it for each such order.

### MF.LEM010 · Counting relevant divisors by their receivers {#MF.LEM010}

Keep $k$ fixed and take actual odd solutions with $s\to\infty$ and $\mathcal L\ge-sy$. Let $s-r$ rows have one length $m$, with common and exceptional groups $I,E$ as in (13aa). Write $x=\log s$, $y=\log x$, $V=x+\log m$, $M=\max_i m_i$. Suppose $\log(sM)=O(xV/y)$. Uniformly for every row $i$, putting $R=m_i/m$ gives
$$
 \boxed{\#\{d\mid m_i:d\le R s^8\}\le(1+r)s^{o(1)}.}
 \qquad\text{(49)}
$$

**Proof.** By (13d), $S=\sum_{q\mid N}\log q\ll s\log(sM)$ on the assumed range of $\mathcal L$. As in the comparison before (13ab), lifting at each support prime $q$ of length $m_q$ gives $m_q\log q\ll qs\log(sM)$. If $m>s^4$, every $m_q\ge m$ forces $q\ge\sqrt m$, since otherwise $\sqrt m\ll sx\log m$, impossible by monotonicity of $\sqrt m/\log m$. Thus $m/q\le s^4$ on $I$ in either range, using $m/q\ll sx$ for $m>s^4$. Also $\log(sM)\ll x^2\log p_i$ whenever $m_i\ge m$.

By [order allocation](#MF.LEM004) each $m_i$ has $O_k(x)$ prime factors without multiplicity. There are only $s^{o(1)}$ divisors through $s^{32}$. Primes through $\sqrt x$ give at most $(1+32x/\log 2)^{\sqrt x}$ choices. The rest contribute multisets of size $O(x/y)$ from $O_k(x)$ primes, hence logarithm $O_k((x/y)\log(2y))$ as in the count after (13ab).

This suffices for $R<s^8$. Otherwise let $D=R/s^8$. Each $d\mid m_i$ with $d\le D$ gives an order $n=m_i/d\ge ms^8$. Now
$$
 \log\Phi_n(p_i)\ge\varphi(n)\log(p_i-1)
 \gg_k (m s^8/x)\log p_i .
$$
Use the distance from $p_i$ to each complex root and $n/\varphi(n)\le1+\omega(n)$ by ordering its prime factors. The ordinary receivers and $k$ can take at most $(m-1)S+\log k\ll_k ms x^2\log p_i$. An exceptional receiver $q$ is odd. A payment from this factor with order different from $n$ requires $q\mid n$ and has valuation one. Indeed with $d_0$ the order, (3) gives $v_q(p_i^{d_0 a}-1)=v_q(p_i^{d_0}-1)+v_q(a)$ for odd $q$. Subtraction over divisors puts the initial valuation at $d_0$ and one at each $d_0q^j$, $j\ge1$. All such nonprimitive exceptional payments together weigh at most $\log n\le\log M$. Thus each $n$ requires an exceptional receiver of order $n$. Distinct $d$ need distinct receivers for this donor, leaving at most $r$ choices through $D$.

For $D<d\le R s^8$ remove one prime factor larger than $s^{16}$ if present. Otherwise remove factors until their product first reaches $d/D$. In the second case the removed product is at most $s^{32}$. The remaining divisor is at most $D$, and there are at most $O_k(x)+s^{o(1)}$ choices of removed part. This gives (49). $\square$

### MF.THM022 · An explicit allowance for unrestricted lengths {#MF.THM022}

For fixed $k$ every actual odd solution with sufficiently large $s$ satisfies
$$
 \boxed{r\le\frac{x^2}{y}\quad\Longrightarrow\quad
 J_{\mathrm{unit}}\ge\log N+(1/k-o(1))sy.}
 \qquad\text{(50)}
$$
There is **no maximum length** in this assertion. A second version with a relative length condition gives the same gain for fixed $0<\delta<1/2$ under
$$
 r\le s^{1/2-\delta},\qquad
 \big(m\le x^{12/\delta}\ \text{or}\ r\le m^{1-\delta}\big),
 \qquad \log(M/m)=o(xV/y).
 \qquad\text{(51)}
$$
Only actual solutions are constrained this way. For the reference count use the original unit tests (13a) on every assignment.

**Start with the difficult side.** Assume $\mathcal L\ge-sy$, as the other case suffices. For now allow $\log(M/m)=O(xV/y)$ in (51). This includes (50) with $\delta=1/4$. In fact (13z) gives $M/m\ll_k2^rS$. Since $S\ll s\log(sM)$, taking logs and absorbing $\log\log(sM)$ gives $\log(sM)\ll_k V+r$ and
$$
 \log(M/m)\le r\log2+x+\log(V+r)+O_k(1).
$$
At the threshold in (50) this gives $\limsup y\log(sM)/(xV)\le\log 2$, since $V\ge x$.

**Detecting an exceptional contribution.** Put $P=(sM)^3$ and $T=\sum_{q\mid N,\ q>P}L_q$ with $L_q=\log q$. Above $P$ use $\log A_q\le-y-L_q/2$ from (13d). Up to $P$ discard 3, the exceptional receivers and the divisors of $k$ or any length. This removes $O_k((1+r)x)$ columns. For an exceptional donor $i$ set $h_{iq}=(q-1)/\gcd(m_i,q-1)$. If $h_{iq}\le s^2$, the complementary divisor $m_i h_{iq}/(q-1)$ is at most $2R s^6$ by the bound on $m/q$ in [the preceding proof](#MF.LEM010). Each divisor and multiplier specify a unique prime. By (49) summing $1/h_{iq}$ over the remaining columns costs at most $(1+r)s^{o(1)}$ per donor, including the harmonic sum and the trivial $1/s$ tail. Use $\rho=3/4$ for (50) and $\rho=\delta$ for (51). Discard columns where the sum over exceptional donors exceeds $s^{-\rho}$. There are at most $s^\rho r(1+r)s^{o(1)}$ of them. This is at most $s^{3/4+o(1)}$ in the first case and $s^{1-\delta+o(1)}$ in the second. The discarded positive logarithms cost $O_k(s)$ together by (13d) and the estimate at three in (13x).

On the rest set $g_q=\gcd(m,q-1)$, $h_q=(q-1)/g_q$, $t_q=m/g_q$. We have $A_q\le s/h_q+s^{-\rho}$. Fix $0<\eta<\min(1/4,\delta/2)$. Put the columns with $h_q>s^{1+\eta}$ aside, and let $B$ be the sum of their $-\log A_q$. Each costs at least $\eta x/2$. Call the retained set $Q$. On $Q$, $t_q\le 2s^{5+\eta}$. Let $J$ count the divisors of $m$ through $s^8$, so $J=s^{o(1)}$.

**Retaining the negative logarithms.** Group $Q$ by $t=t_q$ with counts $n_t$. In each group $h_q\ge j$ at rank $j$. As after (13ac), the factorial bound gives $\sum\log^+ A_q\le s\log J+O_k(s)=o(sx)$, so $T+B=o(sx)$. All discarded columns below $P$ except those priced in $B$ contribute $o(sV)$ to $S$, since $\log P\ll xV$. On $Q$, $\log q\le V+\eta x+O(1)$. Among the columns priced in $B$, those with $h_q\le s^{1+\rho}$ number $o(s)$ and each has $\log q\le V+\rho x+O(1)$. Each remaining column costs at least $\rho x-\log 2$. For these use (13d) in the form $L_q\le\log(4sM)-\log A_q$. The second terms sum to at most $B=o(sx)$. Hence
$$
 S\le s(V+\eta x)+o(sV)+B\log(4sM)/(\rho x-\log 2).
 \qquad\text{(52)}
$$

The Brun–Titchmarsh estimate used in (43) gives $h_q\gg j\log(2j)\varphi(g_q)/g_q$ and $g_q/\varphi(g_q)\ll_k y$, using $\omega(m)=O_k(x)$. Thus for $j\ge\sqrt s$ we have $A_q\ll_k sy/(jx)$, including the exceptional error. There are at most $J\sqrt s$ earlier positions. Sum log bounds as in (43). Each column priced in $B$ can pay $y$ and keep a fraction $1-O_\eta(y/x)$ of its cost. This gives
$$
 \mathcal L\le -sy+\sum_t n_t\log(s/n_t)-T/2-(1-o(1))B+o(sy).
 \qquad\text{(53)}
$$
If $m\le x^{12/\delta}$ the group sum is $o(sy)$ since $J\le\tau(m)=x^{o(1)}$. This proves the assertion there.

**Actual transfers for larger lengths.** We now have $r\le m^{1-\delta}$. The argument of (13q) gives
$$
 \frac{w(E,I)-\log k}{m-1}
 \le \frac{w(I,E)}{m-1}
 \ll_{k,\delta} T+r\log P+s(\log P)m^{-\delta/2}=o(sV).
$$
Indeed at each exceptional receiver use $n=\lceil2/\delta\rceil$ donors and multiplier limit $\lfloor m^{\delta/2}\rfloor$ in [the collision estimate](#MF.LEM005). At most $n-1$ ordinary bases up to $P$ pay more than $\log m+n m^{\delta/2}\log P$ each, and each of those pays at most $m\log P$. Bases above $P$ pay at most $mT$ to all exceptions together. Use $\log P\ll xV$ and $m>x^{12/\delta}$.

The ordinary bases have total logarithm $\gg sV$ by the factorial bound for $m\le s^4$ and by $q\ge\sqrt m$ otherwise. Every prime $\ell\mid m$ must divide $kN$. Otherwise no common prime is one modulo $\ell$, since its repunit would then force $\ell$. Each common base $p_i$ sends the factor $R_{p_i^{m/\ell}}(\ell)$ only to primes congruent to one modulo $\ell$ by the order of $p_i^{m/\ell}$. These factors together weigh at least $(m-m/\ell)\sum_{i\in I}\log p_i$, exceeding $w(I,E)+\log k$.

Apply [the reciprocal estimate](#MF.LEM008) to just the present primes. It gives
$$
 D(m)=\sum_{\ell\mid m,\ \ell\ {\mathrm{prime}}}\frac{\log\ell}{\ell-1}
 \le (1-1/k+o(1))y,\qquad m/\varphi(m)\ll_k1 .
$$
In detail, split at $Z=xy$. The $O_k(x)$ prime factors above $Z$ cost $O_k(1)$ and those through $\log Z$ cost $o(y)$. The rest divide $N$ for large $s$ and have reciprocal sum at most $\log k+o(1)$. The last calculation in (39) bounds their contribution by $(1-1/k)\log Z+o(y)$.

**Finishing the count.** Use $Y_q=\min(\log t_q,\log J)$. As in the proof of (13aa) the group sum in (53) is at most $\sum_Q Y_q+O_k(s)$ since the sum of $e^{-Y}$ over groups is at most $1+m/\varphi(m)$. Split $L_q=C_q+W_q$ on $Q$ into ordinary and exceptional incoming weights divided by $m-1$. Summing (13k) over prime powers gives
$$
 \sum_Q C_qY_q\le S D(m)+(\log k)\log m/(m-1).
$$
Omit $q<\sqrt s$ or $h_q<s^{1-\eta}$. At most $\sqrt s+J s^{1-\eta}$ such columns contribute $o(s)$ to the sum of $Y_q$. All others have $L_q\gg V$. Their exceptional share $\sum (W_q/L_q)Y_q$ is $o(T)+o(s)$ by the preceding transfer bound times $O(\log J/V)$, using $\log J=o(x)$ and $\log P\ll xV$. At $t_q>s^\eta$ the sum of $C_q$ is at most $J(Ss^{-\eta}+\log k/(m-1))$ by (13k). Multiplying by $O(\log J/V)$ gives $o(s)$ since $S\ll sxV$ and $J=s^{o(1)}$. On the rest $L_q\ge V-2\eta x$. Insert (52) to get
$$
 \sum_Q Y_q\le
 \left(\frac{1+\eta}{1-2\eta}(1-1/k)+o(1)\right)sy
 +o(T)+\frac{y\log(4sM)}{(\rho x-\log2)(1-2\eta)V} B.
$$
Here $D(m)\le y$ eventually. Under (51) the last coefficient is $o(1)$ at fixed $\eta$. Absorb both costs in (53) and let $\eta$ decrease to zero after the limit superior.

In (50) the limit superior of the coefficient of $B$ is at most $\log 2/((3/4)(1-2\eta))$. This is strictly below one for every sufficiently small fixed $\eta>0$. Again absorb the term and then let $\eta$ decrease to zero. This proves (50). $\square$

Along any sequence of actual solutions at fixed $k$ on which the [additive loss](#MF.OBS003) tends to positive infinity, $s$ must grow. Eventually more than $x^2/y$ donors must differ from the most frequent length. This is a requirement on an attempted failure of the bound, independent of how one chooses the anonymous questions.

## Charging the different lengths only where they matter {#forest-interpolation}

The first estimate (43) groups a receiver under its most favourable length. At that receiver, thousands of donors of other lengths may have a much smaller chance to help. Retain the **frequency** of each length until taking the logarithm. A second sum over the possible lengths then occurs with a smaller exponent. We give two uses of the same inequality.

### MF.LEM011 · Two ways of counting a receiving prime {#MF.LEM011}

Keep (40) and $\mathcal L\ge-sy$. Use $Q,P_0,T$ from the proof of [MF.THM019](#MF.THM019), with $P_0=s^{2C+6}$. When $\#E\le1$ enlarge $C$ there as needed to cover the derived polynomial bound. The first count there gives $\#Q=s-o(s)$ and $\log H=o(x)$ for $H=\sum_m\tau(m)$ over **distinct ordinary** lengths. Write $\theta_m$ for the number of ordinary rows of length $m$ divided by $s$. For $q\in Q$ put
$$
 g_m=\gcd(m,q-1),\qquad h_m=(q-1)/g_m,\qquad d_m=m/g_m .
$$
Here $d_m$ is the missing factor of the length. It can differ from the actual order. Set
$$
 p=1-1/y,\qquad F_w=\max_m\sum_{d\mid m}d^{-wp}.
$$
Choose $0<\lambda\le1/2$, $u=\lambda/(1-\lambda)$ and real $v$. Let $Y_q\ge0$ satisfy
$$
 e^{-Y_q}\le
 \max_m\left(\frac{m}{(b+1)d_m^{1+v}}\right)^\lambda+H^{-1/p}.
 \qquad\text{(54)}
$$
Then
$$
 \begin{aligned}
 \mathcal L&\le -sy+\sum_{q\in Q}Y_q-T/2+s\,C_*+o(sy),\\
 C_*&=\left(\lambda+\frac{1-p}{p}\right)\log t+
              \frac{1-\lambda}{p}\log F_u+\frac{\lambda}{p}\log F_v .
 \end{aligned}
 \qquad\text{(55)}
$$
The error is uniform in these choices, with the structural constants of (40) fixed.

**Proof.** By (13d), $A_q\le A_q^\circ+s^{-\delta/2}$ with $A_q^\circ=s\sum_m\theta_m/h_m$. For fixed $m,g$ the $j$th multiplier obeys $h_m\gg_C j\log(2j)/y$ as in (43). Thus
$$
 \sum_{q\in Q:g_m=g} h_m^{-p}
 \ll_C y^{O(1)} s^{1-p}/x^p .
$$
Through $\sqrt s$ use $h_m\ge j$ and sum a power. Its contribution is smaller since $s^{(1-p)/2}$ exceeds every fixed power of $x$. Above $\sqrt s$ use $\log(2j)\gg x$ and $1/(1-p)=y$.

Since $\sum_m\theta_m m\le B+1\ll_C b+1$, Hölder gives
$$
 \frac{A_q^\circ}{s}
 \le\left(\sum_m\frac{\theta_m}{h_m d_m^u}\right)^{1-\lambda}
 \left(\frac{\sum_m\theta_m m}{q-1}\right)^\lambda .
$$
Indeed $h_md_m^{-1}=(q-1)/m$ and $(1+u)(1-\lambda)=1$. Multiply by the first term in (54). Up to a constant the second parenthesis becomes $\max_m 1/(h_md_m^v)$, still raised to $\lambda$.

Sum the $p$th powers of these two parentheses separately. Subadditivity, the multiplier estimate and $\sum_m\theta_m^p\le t^{1-p}$ give respective bounds
$$
 \frac{s^{1-p}y^{O(1)}}{x^p}t^{1-p}F_u,\qquad
 \frac{s^{1-p}y^{O(1)}}{x^p}t F_v .
$$
For the second we used the sum in place of the maximum. Hölder again combines the bounds. For the last term of (54), subadditivity over $H$ groups gives $\sum_Q(A_q^\circ)^p\ll_C s y^{O(1)}H/x^p$. The exceptional term contributes at most $s^{1-\delta p/2}$. Consequently
$$
 \sum_Q(A_q e^{-Y_q})^p
 \ll_C s y^{O(1)}x^{-p}\exp(p C_*).
$$
Apply Jensen to the logarithm, dividing by $p$. Use $\#Q=s-o(s)$ in the negative main term and $\#Q\le s$ on $C_*\ge0$. The discarded small columns cost $o(s)$ in positive logarithms, and those above $P_0$ cost at most $-T/2$. This gives (55). $\square$

### MF.THM023 · Half the logarithm of the number of lengths {#MF.THM023}

In (41) and (42) one can replace $\log t/y$ by $(1/2+o(1))\log t/y$. In particular for $M=O(b)$ and fixed $c>0$ the condition
$$
 \limsup_{s\to\infty}\left(\frac{\log t}{2y}+\kappa\frac{B}{b}\right)\le1-c
 \qquad\text{(56)}
$$
suffices for $J_{\mathrm{unit}}\ge K+(c-o(1))sy$. For $k=2$ and $B/b=1+o(1)$ the general $\kappa=3/4$ now permits $t\le(\log s)^{1/2-\epsilon}$ at fixed $0<\epsilon<1/2$ under the same structural hypotheses.

**Proof.** Set $\lambda=1/2$, $u=v=1$. Take $Y_q=\min(\min_m\log d_m,p^{-1}\log H)$. Since $m\ge b+1$ this satisfies (54). We have $F_1\ll_C y^{O(1)}$. In the Euler product for the divisor sum, primes $\ell\le x$ contribute $O(\log y)$ to the logarithm since $\ell^{1/y}\le e$ and $\sum_{\ell\le x}1/\ell=\log y+O(1)$. Above $x$ use $O_C(x)$ factors with $\ell^{-p}\le e/x$. Thus $C_*=(1/2+o(1))\log t+o(y)$.

The minimizing $d_m$ is exactly the choice in (43), since $\lambda_m g_m=(b+1)/d_m$ there. The change to the clipping level preserves both facts used in (44), namely $Y_q\le\log d_m$ for every ordinary $m$ and $\max Y_q=o(x)$. On $\min_m d_m>s^\eta$ the clipped fraction is still at most $\log H/(p\eta x)=o(1)$. Hence the charging and removal of weights in (44) give the same capacity term, and the proof of (42) applies unchanged. At (56), $\log t=O(y)$, so the error multiplying it is harmless. If $\mathcal L<-sy$, the asserted upper estimates on $\mathcal L$ already hold. $\square$

### MF.THM024 · A bound from the diversity of the lengths {#MF.THM024}

Assume (40) and, for fixed $C_0>0$, $\alpha\ge0$,
$$
 M\le\exp(C_0 yz),\qquad
 \log t\le(\alpha+o(1))yz,\qquad z=\log y .
$$
Use $H_2(a)=-a\log a-(1-a)\log(1-a)$ with natural logarithms and the continuous endpoint values. Then
$$
 \boxed{J_{\mathrm{unit}}\ge K+
 \left(1-C_0 H_2\left(\min\left(\frac{\alpha}{C_0},\frac12\right)\right)-o(1)\right)sy.}
 \qquad\text{(57)}
$$
In particular $\log t=o(yz)$ gives the full coefficient one for **every** fixed $C_0$. No additional bound on $M/b$, on $K/(sbV)$ or on the spread of divisor counts is required. The hypothesis on the mean exponent in (40) remains in force.

**Proof.** As before we may assume $\mathcal L\ge-sy$. The cost for large bases requires special care. Choose a fixed $a>0$ and a separate large constant $A>0$. In (54) put $\lambda=a/z$, $v=-A/z$, using sufficiently large $s$. For $r_m=m/(b+1)$ take
$$
 Y_q=\lambda\min_m\big[(1-A/z)\log d_m-\log r_m\big]_+ .
$$
This satisfies (54) even without the last term, and $0\le Y_q\le O_{a,C_0}(y)$. The negative $v$ gives $\log F_v\le\log\max_m\tau(m)+(A/z)\log M=O_{A,C_0}(y)$ by [the divisor estimate](#MF.THM010). Its coefficient in (55) tends to zero.

For every fixed $c>0$ and $w=(c+o(1))/z$,
$$
 \log\sum_{d\mid m} d^{-w}
 \le \big(C_0\log(1+e^{-c})+o(1)\big)y
$$
uniformly for the lengths here. Primes through $y/z^3$ cost $O((y/z^3)\log(2+yz))=o(y)$. Above that threshold the total multiplicity is at most $(C_0+o(1))y$ and $\ell^{-w}\le e^{-c}+o(1)$. For an exponent $j$ the geometric sum is at most $(1+\ell^{-w})^j$. Apply this first to $w=up$ and then to $w=A/z$. Choosing $A$ sufficiently large gives
$$
 C_*\le\big(a\alpha+C_0\log(1+e^{-a})+o(1)\big)y,
 \qquad
 \max_m\sum_{d\mid m}d^{-A/z}\le x^{1/2}.
$$

**Charging the missing factors.** Omit $q<\sqrt s$ at cost $O_{a,C_0}(\sqrt s\,y)$. Every other receiver in $Q$ receives at least $bx/2$ in logarithmic weight. For the exceptional donors the bound on $\sum_{i\in E,q\in Q}w_{iq}Y_q$ is $O_{a,C,C_0}(y(b(s^{1-\delta}x+T)+\log k))$ by the row sums as in (44). The ordinary donors at $p_i\le P_0$ have total weight $O_C(sbx)$ at fixed $k$. Since $Y_q\le\log d_{m_i}$, the prime-power sum in (44) bounds their charge by
$$
 O_{C,C_0}\big(sbx(1+z)+\log k\log M\big)
$$
using $D(m)\ll1+\log\log(3M)\ll_{C_0}1+z$.

Now take an ordinary donor above $P_0$ of length $m$. A positive charge requires $d_m^{1-A/z}>r_m$. For each precise value $d=d_m$, the one-row argument in (13k) bounds the total payment there by $e_i L_i/d+\epsilon_i$. Since $1/d\le r_m^{-1}d^{-A/z}$ on these values, its whole charge is at most
$$
 O_{a,C_0}(y)
 \left((b+1)L_i\sum_{d\mid m}d^{-A/z}+\epsilon_i\tau(m)\right).
$$
The large rows therefore contribute $O_{a,C_0}(ybTx^{1/2})+x^{O_{C_0}(1)}\log k$, since $\sum_i\epsilon_i=\log k$. Divide the three charges by $bx/2$. They give $\sum_QY_q=o(sy)+o(1)T$. The negative $-T/2$ in (55) absorbs the last term. This argument bounds even payments circulating among the large bases.

Finally take the limit at fixed $a,A$ before minimizing $a\alpha+C_0\log(1+e^{-a})$ over $a>0$. For $0<\alpha<C_0/2$ the minimizer is $\log(C_0/\alpha-1)$. For $\alpha=0$ take $a$ to infinity, and for $\alpha\ge C_0/2$ take $a$ to zero. This yields (57). $\square$

### MF.COR010 · From an allocation to an anonymous transcript {#MF.COR010}

In any of (50), (56), (57) with a positive gain coefficient $c$, the moment bound (45) holds for each $0\le\gamma<\sqrt{2c}$. For example, from (50) one may take $\gamma=1/\sqrt k$. At $h=\lceil K-\sqrt{Ksy/k}\rceil$,
$$
 Nu_h\le \exp\big\{-(1/(2k)-o(1))sy\big\}.
$$
This follows by inserting the indicated lower bound for $J_{\mathrm{unit}}$ in [the moment estimate](#MF.COR008). The gain is measured on the very same CRT volume. Each repeated observation asks about one prime from the board already drawn. No second charge for meeting the valuation constraint appears.

The [unrestricted additive question](#MF.OBS003) still concerns the atom where **every** column passes. Even an optimum over all question weights cannot put less probability on an all-yes transcript than this atom. The bounds above leave open, among other cases, solutions with many unrelated lengths and the largest exponents concentrated on a small set of receivers.

## Discrepancy blowout chart for odd k-multiperfect numbers {#forest-charts}

Read $L$ in the units of the row. In rows 22–25, 45–50 and 60–67 use $x=\log s$, $y=\log\log s$ and $z=\log y$. The budget counts required hits or valuation units. The last column gives the resulting excess or probability distance. Information costs use natural logarithms except where bits are specified. The [receiver law](#MF.LEM002) gives the individual densities. The [first index](#MF.THM001), the [branching rule](#MF.PROP001) and the [parity budget](#MF.PROP002) determine which observations are available. The [worked window](#MF.EX001) gives exact numbers.

| Problem or family | Safe window $L$ | Density $d$ | Log term | Budget $R_{\min}$ | Implied $K_{\min}$ scale |
| --- | --- | --- | --- | --- | --- |
| [Common repunit index](#MF.LEM001) · Proved | One period of $T=\operatorname{lcm} h_b$ for a finite set of bases with $\gcd(b,N)=1$ | $1/T$ | $\log T\le\log(N\lambda(N))$ | One common hit per period | Zero excess over a period. Bounded cost at fixed $N$ |
| [Forced cell modulo D](#MF.THM002) | $W_D>0$ unit occurrences, squarefree $D\ge3$ | $1/\varphi(D)$ | $\log\varphi(D)$ per prescribed cell | $(B_D-V_D(k))_+$ occurrences | Positive part of the excess at least $K_D$ |
| [Regular receiver columns](#MF.THM003) | $G$ regular primes of $N$ | $\alpha_q\le1/2$ | At least $G\log2$ | All $G$ exact sums | Excess at least $G/2$ counts by (10) |
| [Internal prime powers at fixed k](#MF.THM003) | All $s$ columns through digit $a_q+1$ | Joint $e^{-J}$ | $1+J\gg_k D(N)$ by (11) | All $s$ sums, each exactly $a_q$ | Total variation at least $1-e^{-J}$ |
| [Odd k-multiperfect witness](#MF.THM004) | $L$ fresh odd primes outside $kN$, $r-1\ge2m$ | Mean $\mu_L/L$ | $J_L\ge\log(L!)$ plus $L\log(2/m)$ | All $L$ hits by the same tuple | $K_L=L-\mu_L$ is at least $L-(m/2)\mathcal H_L$ and at least $L/2$ |
| [Branching across trees](#MF.COR001) | $L=t\sum_{j=1}^d w^j$ fresh edges | Joint at most $2^{-L}$ | At least $L\log2$ | One hit per edge | At least $L/2$ excess passes, asymptotic to $L$ for fixed exponents |
| [Vertical repunit tests](#MF.COR002) | $j$ more digits at a nonsingular passing residue | $1/r$ per lift | $j\log r$ | All $j$ lifts | Conditional total variation at least $1-r^{-j}$ |
| [Existence at fixed k](#MF.OBS001) | All finite prefixes for one fixed tuple | Joint $e^{-J}v_L$ | $J+J_L$ | No missed test | Required count excess $\sim L$. Exclusion of the actual tuple is open in general |
| [Limits of the valuation budgets](#MF.EX002) · Proved | Family with $k=2$ satisfying (6), (7) and the 3-column | $e^{-J}$ | $J\asymp D(N)$ | All reference totals | Sublogarithmic cost is possible on nonsolutions |
| [Full logarithm for totals alone](#MF.OBS002) · Open | Actual solutions at fixed $k$ | $e^{-J}$ | Is $1+J\gg_k\log N$? | Exact column totals only | The rate (11) is proved. A full logarithm for this event is unresolved |
| [Repunit shape of the rows](#MF.THM005) · Necessary | Valuation array with (6), fixed $k$ | $e^{-J_{\mathrm{row}}}$ | At least $(1/2-o(1))\log N$ | Totals and permitted row products | Total variation at least $1-e^{-J_{\mathrm{row}}}$ |
| [Unit after cancellation](#MF.THM006) · Necessary | Same digits at primes of $N$, any $k$ | At most $\tau(N)^2/N$ | At least $\log N-2\log\tau(N)$ | One compatible lift per column | Total variation at least $1-\tau(N)^2/N$ |
| [Two local contributions](#MF.LEM003) · Proved | One prime $q\mid N$ | $\beta_q^*$ | $\log A_q=b\log q+\log\beta_q^*$ | Zero or positive nonidentity root count | $A_q\le2\Omega/(q-1)$ for $q\ge5$ |
| [Constant loss on all candidates](#MF.EX003) · Refuted | Support $3,13$, $k=2$ | $3^{b/2}/(12N)$ | Loss $(b/2)\log3-\log12$ | Both projected columns | Loss unbounded as $b\to\infty$ |
| [One divisor factor](#MF.THM007) · Necessary | At most $v_2(k)$ odd exponents, fixed $k$ | At most $C_k\tau(N)/N$ | At least $\log N-\log\tau(N)-O_k(1)$ | Same projected event | Further saving at least $c_k W(s)$ for large $s$ |
| [Sharpness without 3](#MF.THM008) · Proved | Nonsolutions at $k=2$ satisfying (6) and (7) | $e^{\mathcal L}/N$ | $\log\tau(N)-\mathcal L\asymp W(s)$ | All projected columns | Loss asymptotic to $\log\tau(N)$ |
| [Small average exponent](#MF.COR003) · Proved | $\Omega\le s\log s/10$, large $s$ | At most $1/N$ | At least $\log N$ | Same projected event | Total variation at least $1-1/N$ |
| [Constant loss on solutions](#MF.OBS003) · Open | Actual solutions at fixed $k$ | $e^{\mathcal L}/N$ | Is $\mathcal L\le C_k$? | The physical tuple passes | Unresolved outside the ranges below |
| [Allocation by order](#MF.LEM004) · Necessary | Common length $m$ on $I$, $d\mid m$ | Actual valuation weights $w_{iq}$ | Column total $a_q\log q$ | Orders confined by $d\mid t_q$, $q\nmid m$ | Incoming weight at most the shortened budget (13k) |
| [Simultaneous deep payments](#MF.LEM005) · Proved | Distinct primes $p_1,\ldots,p_n\ne q$ of length $m$, odd prime $q$, positive integers $B,v$, $(B+1)^n>m$ | At most $m/q^{v_q(m)}$ possible roots | $v\log q$ | Each depth at least $v_q(m)+v$ | A collision forces $v\log q\le B\sum_i\log p_i$ |
| [A repeated length](#MF.THM009) · Necessary | Odd solutions at fixed $k$, at most one arbitrary exception or (13n) | $e^{\mathcal L}/N$ | At least $\log N+c_k s\log\log s$ for large $s$ | Unchanged unit projection | Total variation at least $1-N^{-1}e^{-c_k s\log\log s}$ |
| [Actual orders in mixed lengths](#MF.THM010) · Necessary | Odd solutions at fixed $k$, $M\le\exp(Cyz)$, fixed $C>0$ and positive integer $j$ | $e^{\mathcal L}/N$ | Loss per prime at most $\log\Gamma_j-jU-y+o(y)$ | Actual valuation shares define $U$ | Nonnegative loss requires $\log\Gamma_j-jU\ge(1-o(1))y$ |
| [Comparable lengths](#MF.COR004) · Necessary | Odd solutions at fixed $k,C,c>0$, $cM\le m_i\le M\le\exp(Cyz)$, log divisor counts differ by $o(y)$ | $e^{\mathcal L}/N$ | At least $\log N+(1-o(1))sy$ | Actual allocation | Total variation at least $1-N^{-1}e^{-(1-o(1))sy}$ |
| [Mean exponent beyond powers of log](#MF.COR005) · Proved | $\Omega/s\le\exp(cyz)$, $0<c<1/\log2$ | $e^{\mathcal L}/N$ | Gain over $\log N$ at least $(1-c\log2-o(1))sy$ | Any odd candidate | Loss is negative for large $s$ |
| [Unbounded donor lengths](#MF.THM011) · Necessary | Odd solution at fixed $k$, fixed $0<\beta<1$, $s\ge3$ | $e^{\mathcal L}/N$ | Loss per prime at most $-y+\beta^{-1}\log P_\beta+O_{k,\beta}(1)$ | $n_d$ primitive donors for $d\ge3$, $n_2$ all even lengths | Nonnegative loss requires $P_\beta\gg_{k,\beta}(\log s)^\beta$ |
| [Joint divisor spectrum](#MF.PROP003) · Proved | All $\tau(N)$ core divisors, $(A,N)=1$ | $C_A(x)/\tau(N)$ | $-\log(C_A(x)/\tau(N))$ on occupied cells | Pair $x$ with $Nx^{-1}$ | Equal paired counts. Inverse sum must equal $k\bmod A$ |
| [Nested divisor sets](#MF.THM012) · Proved | $L$ fresh primes, $W_L=NQ_L$ | Inside $2^{-L}$, middle $2^{U_L-L}$ | Middle cost $(L-U_L)\log2$ | Solution needs $G_L=W_L$ | $K_L=\log_2(\tau(G_L)/\tau(N))-\mu_L$ |
| [Donor colours at one receiver](#MF.LEM006) · Proved | Odd solution, $a_q=b_q+v_q(k)$ positions in uniform order | Multivariate hypergeometric | Negative log of the stated probability | A core divisor reveals $t=v_q(d)\le b_q$ positions | Full totals $n_{iq}$ at $t=a_q$ include the positions of $k$ |
| [Exchangeable choices](#MF.THM013) · Proved | $L$ labelled positions, one colour | Inside mass $\int(1-t)^L\,d\lambda$ | $L\log2$ under fair bits | Stay inside at every step | Limiting mass $\lambda(\{0\})$. No universal rate |
| [Residue walk](#MF.PROP004) · Proved | Independent fair divisor bits, modulus coprime to $N$ and every new prime, recurring subgroup $V$ | Limit $1/\#V$ per reachable coset cell | $\log\#V$ on that coset | Conditional on transient history | Coset conserved. Every other Fourier mode decays by (27) |
| [Frozen CRT readings](#MF.THM014) · Proved | Schedule (28), modulus $W_L$ | Haar mass $\tau(N)2^L/W_L$ | $\log W_L-\log\tau(N)-L\log2$ | Support of uniform divisor law | Total variation exactly $1-\tau(N)2^L/W_L$ |
| [Fresh filter trajectory](#MF.PROP005) · Proved | $L>1$ distinct tests in random order | Mean $\bar\beta$ | All-pass price $J_L$ | Preserve all $L$ positions | Covariance $-\operatorname{Var}(\beta)/(L-1)$ obstructs extension if negative |
| [Anonymous readings](#MF.THM015) · Proved | $h$ draws with replacement, fixed board law | All yes $p_h=\mathbb E\Theta^h$ | Finite board cost tends to $-\log v$ | One solution answers yes every time | Total variation $1-p_h$. Missing cost at most $R_h$ for $v>0$ |
| [Finite additive criterion](#MF.COR006) · Proved | Internal board of an odd solution, $h$ from (35) | $u=\inf_\pi p_h$ over fixed positive weights | $-\log u\ge\min(J_{\mathrm{unit}},\log N)-1$ | Physical transcript all yes | $u=O_k(1/N)$ equivalent to MF.OBS003, still unresolved |
| [Infinite anonymous price](#MF.THM016) · Proved | Schedule (28), $\pi_j=2/3^j$, positive rates | $p_h\to0$ | $-\log p_h\sim\sum_j\min(a_j,h\pi_j)$ | $h$ consecutive passes | Cost at least of order $h^{\log2/\log6}$ but $o(h)$ |
| [Return to a host](#MF.THM001) · Proved | $\gcd(b,N)=1$, one period of $H_b$ for $M_b$, $h_b$ for $R_b$ | $1/H_b$ or $1/h_b$ | Log of the chosen period | One return | Exact count balance over each period |
| [Fresh children per vertex](#MF.PROP001) · Proved | $L$ distinct odd prime indices, finite forbidden product $B$ | At most $\omega(B)/L$ blocked | At least $\log(L/\omega(B))$ for a block when $\omega(B)>0$ | Avoid all primes of $B$ | At least $(L-\omega(B))_+$ coprime children |
| [Receiver capacity and parity](#MF.PROP002) · Necessary | All donor sums of one odd solution | Exact valuations | Total weight $\log(kN)$ | Each column owes $v_q(kN)$ | Zero residual. At most $v_2(k)$ odd exponents |
| [Single valuation column](#MF.LEM002) · Necessary | $a_q+1$ digits at $q\mid N$ | $\alpha_q$ by (8) and (9) | $-\log\alpha_q$ | Sum exactly $a_q$ | Total variation at least $1-\alpha_q$ at a solution |
| [Three explicit filters](#MF.EX001) · Proved | $7,31,127$ with $(1,2)$ and $k=2$ | Joint $403/16074450$ | About $15.28$ bits | Three hits required | Required excess about $2.852$. The tuple for $45$ fails |
| [Next factor of a product](#MF.LEM007) · Necessary | A proper prefix of a solution with $s$ primes | Integer target $k$, product of sizes $D$ | Log of the next size at most $\log(6ksD)$ in increasing order | Unfinished product differs by at least $1/D$ | A later start would leave insufficient log mass for cancellation |
| [Arbitrary lengths on a small exceptional set](#MF.THM017) · Necessary | Odd solutions, fixed $k$, at most $\epsilon_k\log s\log\log s$ exceptions | Projected density $e^{\mathcal L}/N$ | At least $\log N+c_k s\log\log s$ for large $s$ | Every column must pass | Total variation at least $1-N^{-1}e^{-c_k s\log\log s}$ |
| [Escaping the additive bound](#MF.THM017) · Necessary | Actual solutions at fixed $k$ with $\mathcal L\to+\infty$ | Unit test (13a) | $\log N-J_{\mathrm{unit}}$ unbounded | All columns pass | More than $\epsilon_k\log s\log\log s$ donors must differ from the most frequent length |
| [A relative length cutoff](#MF.COR007) · Necessary | Fixed $k,\delta$, actual odd solutions satisfying (13af) | Projected density $e^{\mathcal L}/N$ | At least $\log N+c_k s\log\log s$ for large $s$ | Unchanged unit projection | Total variation at least $1-N^{-1}e^{-c_k s\log\log s}$ |
| [Optimal anonymous questions](#MF.THM018) · Proved | One hidden board, integer $h>1$ | $u_h=\inf_\pi\mathbb E\Theta^h$ | Exact minimum in (37) | $h$ passes | Total variation has supremum $1-u_h$. The all-pass atom forces $u_h\ge e^{-J}$ |
| [Missing prime and receiver capacity](#MF.LEM008) · Necessary | Actual odd solution, $\ell\nmid kN$ | Donor log share $K_\ell/K$ | Weight $(1-1/\ell)K_\ell$ must leave | Capacity $K-K_\ell+\log k$ | Positive excess impossible. At fixed $k$ the weighted mean in (39) saves $1/(2k)$ in the leading coefficient |
| [Several frequent lengths](#MF.THM019) · Necessary | Odd solutions under (40), $M=O(b)$ and (46) with $c>0$ | Projected density $e^{-J}$ | $J\ge K+(c-o(1))sy$ | Every internal column passes | Total variation at least $1-N^{-1}\exp(-(c-o(1))sy)$ |
| [Shorter anonymous horizon](#MF.COR008) · Proved | $J\ge K+(c-o(1))sy$, $0\le\gamma<\sqrt{2c}$ | $u_h$ for $h\ge\lceil K-\gamma\sqrt{Ksy}\rceil$ | At least $K+(c-\gamma^2/2-o(1))sy$ | $h$ consecutive passes | Supremal distance at least $1-N^{-1}\exp(-(c-\gamma^2/2-o(1))sy)$. General constant bound open |
| [Horizon at the log size](#MF.COR008) · Proved | One board at $h=\lceil K\rceil$ | $u_h$ | Extra positive log loss in (48) | Every reading passes | At most $o(s)$ extra loss, bounded if $K\ge s^2\log^2s$ |
| [Critical shortening on abstract bits](#MF.COR008) · Proved | Equal rates, $K=s\log s$, $J=K+csy$, $\gamma=\sqrt{2c}$ | $u_{h_-}$ | $\log(e^K u_{h_-})\gg (sy)^{3/2}/\sqrt K$ | All selected bits pass | Unbounded rescaled moment. No arithmetic example asserted |
| [Two tests on one tuple](#MF.EX004) · Proved | $117=3^2\cdot13$, $k=2$ | $48/2808$ pass both valuations | Additional unit cost $\log24$ | Both columns have a lift | Two successes among $2808$. Physical tuple fails |
| [Two reports under exchange](#MF.EX004) · Proved | Same $2808$ samples | Three letters per column | Variation | Exchange three and thirteen | $340/2808$ together, $120/2808$ at either threshold |
| [Largest loss for nested tests](#MF.LEM009) · Proved | Two independent reports, $r$ thresholds | Every threshold defect at most $\delta$ | Variation | Keep the complete report | Sharp maximum $1-(1-r\delta)_+(1-(r-1)\delta)_+$ |
| [Sharp arithmetic ratio](#MF.PROP006) · Proved | $3^{3^j-1}q$, $q\sim4\cdot3^{3^j-2}$ prime in $13\bmod36$ | Two thresholds | Variation ratio | Keep both letters | Approaches three on nonsolutions |
| [Repeated reports without names](#MF.THM020) · Proved | $h$ questions on one pair | Weights $w,1-w$ | Variation | Distinguish the two prime assignments | $c_h d+(B_h-c_h)D$. Limit $D$ for unequal positive weights |
| [Exchange seen through a divisor](#MF.THM021) · Proved | Fixed core, one mask, $(A,W_L)=1$ | Pass rate $\beta_j<1$ at each prime | Variation | Residue and success together | Formula (24a). Positive exactly for distinct colours and rates |
| [A third prime hides an exchange](#MF.THM021) · Proved | $7,31,127$ for $45$, exchange $7,31$ | $a=31/3969$ at $127$ | Fraction of full mask defect | Project onto $8,11,16$ separately | Zero, $1/(1+a)$ and one |
| [Limiting counts by colour](#MF.COR009) · Proved | Repeated masks, fixed board and core | Singleton frequency $2^{-L}$ per prime | Variation | Read size, residue and success | Each colour count recovered. For two unique colours the lost fraction is at most $(1-2^{1-L})^h$ |
| [Repeated divisor success](#MF.COR009) · Proved | $h$ independent fair masks on one board | $\prod_j(\beta_j+(1-\beta_j)2^{-h})$ | Negative log of this product | Every divisor passes | The limit of the volume is the original all-pass atom |
| [Complementary divisors per exception](#MF.LEM010) · Necessary | Actual solution, $\mathcal L\ge-sy$, $\log(sM)=O(xV/y)$ | $s-r$ common rows | Log size of each cyclotomic factor | Orders $m_i/d$ for $d\le (m_i/m)s^8$ | At most $(1+r)s^{o(1)}$ divisors per donor |
| [Explicit count with no length limit](#MF.THM022) · Necessary | Actual solutions, fixed $k$, $r\le x^2/y$ | $e^{-J_{\mathrm{unit}}}$ | $K+(1/k-o(1))sy$ or more | All projected units | At most $N^{-1}\exp(-(1/k-o(1))sy)$ for large $s$ |
| [Larger exceptional set](#MF.THM022) · Necessary | Actual solutions satisfying (51) | $e^{-J_{\mathrm{unit}}}$ | $K+(1/k-o(1))sy$ or more | All projected units | Along any sequence with loss tending to positive infinity, (50) forces more than $x^2/y$ exceptions eventually |
| [Two counts of one receiver](#MF.LEM011) · Proved | Equation (40), $\mathcal L\ge-sy$ | Frequencies $\theta_m$ | Fractional moment $p=1-1/y$ | Any charge satisfying (54) | Upper loss (55) with both divisor sums |
| [Cost of distinct lengths](#MF.THM023) · Necessary | Same solutions as (41) | Distinct ordinary count $t$ | $(1/2+o(1))s\log t$ in place of $s\log t$ | Same capacity term | Condition (56) gives gain $(c-o(1))sy$ |
| [Entropy of the length bound](#MF.THM024) · Necessary | Equation (40), $M\le\exp(C_0 yz)$, $\log t\le(\alpha+o(1))yz$ | $e^{-J_{\mathrm{unit}}}$ | Entropy in nats | Same unit tests | Gain at least $(1-C_0 H_2(\min(\alpha/C_0,1/2))-o(1))sy$ |
| [Many lengths at small maximum](#MF.THM024) · Necessary | Same maximum and (40), $\log t=o(yz)$ | $e^{-J_{\mathrm{unit}}}$ | No extra capacity assumption | All projected units | Gain at least $(1-o(1))sy$ |
| [Anonymous questions after the new bounds](#MF.COR010) · Proved | Actual solutions with a positive coefficient in (50), (56) or (57) | Optimal moment $u_h$ | Bound (45) | $h$ consecutive passes | In (50), $Nu_h\le e^{-(1/(2k)-o(1))sy}$ at $h=\lceil K-\sqrt{Ksy/k}\rceil$ |
| [Bounded existence of k-multiperfect numbers](#MF.COR001) · Proved | $1<N\le X$, all or odd only | Haar on selected unit columns for each exponent list | $J_L$ for a fixed list | $Q>X(k+1+\log X)$ with each prime $r>\max(X,k)$ | Exact decision by intersection. A witness has $K_L=L-\mu_L$ on that list |

### MF.OBS001 · Where the obstruction would have to enter {#MF.OBS001}

The trees branch without bound. For a hypothetical solution at least its actual residue tuple survives every finite list, while the reference volumes tend to zero. The intersection of nested events can be nonempty even when it has measure zero. Even the elementary requirement $x\equiv1$ at every tested prime has this property and is met by 1.

A sufficient exclusion theorem for a fixed $k$ would show, for every admissible odd prime tuple with its actual exponents, that an internal valuation fails or some fresh branch misses. Equivalently, on those passing the internal tests one could seek $\liminf K_L/L<1$ for each tuple. No estimate here forces that loss at the physical tuple. The [chart](#forest-charts) identifies the discrepancy that would have to be sustained for a solution to exist.
