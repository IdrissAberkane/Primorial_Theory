# Which shared Fibonacci primes contribute to the price?

Independent arithmetic review of [the unfiltered candidate](TariffTransforms.md#working-candidate-for-independent-review--unfiltered-fibonacci). The two separate questions are how often two rows can choose the same prime, and how often that prime can actually satisfy both rows at the same address. An equal request is a much stronger restriction. The first question still leaves [the unfiltered constant](../Charts/CH25.md#L338) open.

## A weighted count with a uniform tail

Use the basic two-sign Fibonacci lists of [Chapter 25](../../Chapters/CH25.md#L3870), before any conditioning. All logarithms in this review are natural. Write $\mathcal P_X$ for the primes in $(X,2X]$ and $L=\log X$. For all sufficiently large $X$, every prime $\ell<X^2$ lies below every row's square-root ceiling, by the exponential growth of $F_p$. A prime below this cutoff cannot belong to two rows with the same sign, since $\ell\equiv\pm1\bmod 2pr$ for the two distinct indices $p,r$. Thus every small shared prime specifies a unique **ordered** pair, with the positive sign first, and
$$
 \ell=2kp+1=2jr-1<X^2,\qquad p,r\in\mathcal P_X,\qquad jr-kp=1.
$$
Conversely every such prime is shared. Write $N_X(k,j)$ for the number of these triples $(p,r,\ell)$. For [the conditioning in (215)](../../Chapters/CH25.md#L4304), count only triples for which both requests remain permitted, writing $N_X^*(k,j)$ and setting $N_X^*=N_X$ in the unconditioned case. Use the same convention in all restricted sums. Whether the two requests agree is immaterial here.

The two multipliers are coprime. One is even. Also $3\mid kj$, since otherwise $kp$ modulo 3 must avoid $0,-1,-1/2$ by primality of $p,r,\ell$, an impossibility. Finally $k<2j$ and $j\le 2k$ follow from the range of $p,r$ and $jr-kp=1$. Equality $j=2k$ would require $(k,j)=(1,2)$, already excluded at three. In particular $k,j\ge2$.

Let $C$ be the expected number of small repeated choices under the independent row law of [the candidate](TariffTransforms.md#L60). Then
$$
 C=(1+o(1))\frac{1}{16L^2}\sum_{k,j}\frac{N_X^*(k,j)}{kj},
 \qquad
 C_{k\ge H}\ll\frac{X}{H L^5}\quad(H\ge1).
 \tag{1}
$$
The first estimate holds on any subset of the triples with uniform relative error whenever nonempty. Indeed [the private mass](../../Chapters/CH25.md#L4239) and the [one-row mean](../../Chapters/CH25.md#L4086) give $a_p^0=o(1)$ and $b_p\sim 2L/p$ uniformly. For permitted requests (215) gives $\pi_{p\ell}\sim p/(2L\ell)$. Multiply by the corresponding asymptotic on the other row and use $4kjpr=\ell^2-1$. There is no further factor of two.

The tail in (1) follows from the uniform estimate
$$
 \sum_{K\le k<2K}\sum_j N_X(k,j)\ll XK/L^3\qquad(K\ge1).
 \tag{2}
$$
Indeed $j$ lies between $K/2$ and $4K$, so multiply by $O(1/(K^2L^2))$ and sum a geometric series starting at $K=H$. We give the proof for all $K$. Its last range is needed for an **absolute** $o(1)$ truncation of the price.

### Short multipliers

For $K\le X^{7/8}$ fix $k,j$. The solutions have $p=p_0+jt$, $r=r_0+kt$ and $\ell=2kp+1$ on a parameter interval of length $O(X/K)$. Enlarge it to a containing interval of length $M\asymp X/K$. At primes $\nu\nmid 6kj$ the three forbidden residues correspond to $kp=0,-1,-1/2$. Apply [CH25.LEM002](../../Chapters/CH25.md#L212) with cap three to $M^{1/(2B(3))}$, omitting primes dividing $6kj$. Every prime triple in the desired range survives. Mertens' product and $\log M\gg L$ give
$$
 N_X(k,j)\ll \frac{X}{K L^3}D(k)D(j),\qquad
 D(n)=\prod_{\nu\mid n,\ \nu\ \mathrm{prime}}(1-1/\nu)^{-3}.
$$
To average the loss, expand $D(n)=\sum_{d\mid n}f(d)$ with $f$ supported on square-free integers, multiplicative and $f(\nu)=(1-1/\nu)^{-3}-1=O(1/\nu)$. Then $\sum_{n\le u}D(n)\le u\prod_\nu(1+f(\nu)/\nu)\ll u$. Summation over the two multipliers proves (2) in this range.

### Long multipliers

Suppose $K>X^{7/8}$. Fix a **prime** $p\in\mathcal P_X$ and count the possible pairs
$$
 j\in J=[K/2,4K]\cap\mathbb Z,\qquad
 r\in I=(X,2X]\cap\mathbb Z,\qquad jr\equiv1\bmod p.
$$
We need $r$ and $2jr-1$ both prime. Since $k=(jr-1)/p$ is determined, we may drop the other restrictions. A nonempty original band has $K<X/2$, so both intervals have length $O(p)$.

**The inverse graph.** For any two arithmetic progressions $A,B$ of $O(p)$ terms with steps prime to $p$, the number of pairs $a\in A,b\in B$ satisfying $ab\equiv1\bmod p$ is
$$
 \frac{(p-1)|A||B|}{p^2}+O(p^{3/4}\log^2 p).
 \tag{3}
$$
Here terms are counted with their multiplicities. Write $e_p(x)=\exp(2\pi\mathrm i x/p)$ and $S(u,v)=\sum_{z\ne0}e_p(uz+v/z)$ on the field. The fourth moment summed over $u,v$ is $p^2$ times the number of ordered quadruples of nonzero elements with equal pair sums and equal sums of reciprocals. Sum zero gives $(p-1)^2$ possibilities. For a nonzero sum the two data fix the product, hence the unordered pair. Thus this moment is at most $3p^4$. For $uv\ne0$, $S(u,v)=S(1,uv)$ occurs $p-1$ times for each given product, so $|S(u,v)|\ll p^{3/4}$. With exactly one zero frequency the value is $-1$. The sum of the absolute Fourier coefficients of each progression, without normalization, is $O(p\log p)$ by the geometric series bound $O(p/h)$ at nonzero least absolute frequency $h$ after multiplying by the step. Fourier inversion on the two coordinates proves (3).

**One square for the two primality tests.** Let $T=(p-1)|J||I|/p^2\ll K$. For odd square-free $d$ prime to $p$, write $A_d$ for the count on this inverse graph with $d\mid r(2jr-1)$. At an odd prime $\nu$, exactly $2\nu-1$ residue pairs pass this divisibility test. Set $g(\nu)=(2\nu-1)/\nu^2$ and extend multiplicatively on square-free inputs. In each permitted pair of residue classes modulo $d$ apply (3). The two progression lengths differ from $|J|/d,|I|/d$ by at most one, costing $O(1)$ per pair in the main term. Hence
$$
 A_d=Tg(d)+O(d^2p^{3/4}\log^2 p).
 \tag{4}
$$
Take $D=X^{1/128}$, $y=D^{1/8}$ and let $\mathcal D$ consist of square-free $s\le D$ composed of odd primes $\le y$, including 1. Put $B_\nu=\mathbf1_{\nu\mid r(2jr-1)}$ and
$$
 P=\sum_{s\in\mathcal D}\prod_{\nu\mid s}\frac{g(\nu)-B_\nu}{1-g(\nu)},
 \qquad G=\sum_{s\in\mathcal D}\prod_{\nu\mid s}\frac{g(\nu)}{1-g(\nu)} .
$$
Each sought pair has $P=G$. With independent Bernoulli variables of means $g(\nu)$, the summands of $P$ are pairwise orthogonal and $\mathbb E P^2=G$. On the actual inverse graph each monomial in $P^2$ is a divisibility indicator at a square-free $d\le D^2$. The sum of absolute coefficients before collecting terms is at most $D^6$, since $(1+g(\nu))/(1-g(\nu))\le4\le\nu^2$ at odd primes. Thus (4) gives
$$
 \sum_{jr\equiv1\bmod p}P^2=TG+O(D^{10}p^{3/4}\log^2 p),
$$
with the same intervals $J,I$.

Without the cutoff $s\le D$, the sum defining $G$ is $\prod_{3\le\nu\le y}(1-1/\nu)^{-2}\gg(\log y)^2$ over primes, by the harmonic sum over odd integers through $y$. Under these weights normalized, the mean $\log s$ is $\sum_\nu g(\nu)\log\nu\le4\log y$. Indeed $\sum_{\nu\le y}(\log\nu)/\nu\le2\log y$ follows by counting prime factors with multiplicity in $\lfloor y\rfloor!$ and using $\lfloor y/\nu\rfloor\ge y/(2\nu)$. The cutoff retains at least half the sum by Markov's inequality. Therefore $G\gg L^2$. Divide the square bound by $G^2$. Since $3/4+10/128<7/8$, at most $O(K/L^2)$ pairs remain for each $p$. There are $O(X/L)$ choices of $p$. This proves (2).

## What the tail settles

1. **Absolute accuracy.** In (1) it is enough to sum $k<H$ with $H=\omega(X)X/L^5$ for any $\omega(X)\to\infty$. For example take $H=X/L^4$. All larger multipliers together contribute $o(1)$ to $C$. The factor $1+o(1)$ in the retained arithmetic sum is still relative. For an additive approximation when $C$ is large, keep the exact $\pi_{p\ell}\pi_{r\ell}$ there.
2. **The largest possible order.** Under the original law, $C\gg X/L^5$ on some unbounded sequence if and only if for some fixed pair $k,j$ one has $N_X(k,j)\gg X/L^3$ on some unbounded sequence. The reverse implication takes one term. For the forward implication take a sufficiently large **constant** $H$ to make the tail less than half the assumed lower bound. Only finitely many pairs remain, so one supplies the claimed order along a subsequence. This equivalence also holds under conditioning with $N_X^*$.
3. **Fixed multipliers.** Every coprime pair $k,j$ with $6\mid kj$ and $1/2<k/j<2$ gives three affine forms on a parameter interval of length $\asymp_{k,j} X$ with no fixed prime divisor of their product. Indeed at primes dividing $k$ or $j$ only one of $p,r$ varies and can vanish, with $\ell\equiv\pm1$. At every remaining prime the three forbidden residues are distinct and the prime is at least five. In particular $(k,j)=(3,2)$ gives $p=4n+3$, $r=6n+5$, $\ell=24n+19$ after imposing oddness. The range is $X<p\le(4X-1)/3$ for large $X$. Even $N_X(3,2)\gg L^2$ along some unbounded sequence would prevent $C\to0$ for the original law. No such lower bound is assumed. The absence of a local obstruction does not prove a sufficient prime count, and upper bounds on each fixed pair alone need not control a growing list at absolute precision.

## A power saving when the two requests agree

A repeated choice costs the assignment a prime regardless of what residue each row requests. A change of assignment through that prime requires the **same residue**. Write $C_{=}$ for the restriction of $C$ to those triples. For either law,
$$
 \boxed{C_{=}\ll X^{2/3}/L^4.}
 \tag{5}
$$
This is smaller than the upper scale $X/L^5$ by a power of $X$. It need not be smaller than the actual $C$ by the same ratio. We make no unconditional claim that either quantity tends to zero.

**A fixed pair gives an integer obstruction.** At the shared prime the [two requests](../../Chapters/CH25.md#L3948) are $kF_p$ and $-jF_r$ modulo $\ell$. Let $\alpha,\beta$ be the two roots of $x^2-x-1$ over the field of $\ell^2$ elements. Their product is $-1$ and they are distinct. By the recurrence, $(\alpha-\beta)F_n=\alpha^n+\alpha^{-n}$ for odd $n$. Write
$$
 Z=\alpha^p+\alpha^{-p},\qquad W=\alpha^r+\alpha^{-r}.
$$
Agreement implies $kZ+jW=0$. Define $T_0=2,T_1=x,T_{n+1}=xT_n-T_{n-1}$, so $T_n(t+t^{-1})=t^n+t^{-n}$. Then
$$
 T_{2k}(Z)=a,\qquad T_{2j}(W)=b,\qquad
 (a,b)=
 \begin{cases}
 (2,3)&\alpha^\ell=\alpha,\\
 (-3,-2)&\alpha^\ell=\beta.
 \end{cases}
$$
Indeed the two powers are $\alpha^{\ell-1}$ and $\alpha^{\ell+1}$ before adding inverses. Use $\alpha^2+\alpha^{-2}=3$.

For either pair $(a,b)$ form the product
$$
 D_{a,b}(k,j)=\prod_{T_{2k}(z)=a}\ \prod_{T_{2j}(w)=b}(kz+jw)
$$
over complex roots counted with multiplicity. This is an integer by separate symmetry in the roots of the two monic integer polynomials. The same symmetric polynomial identity holds modulo $\ell$ over an algebraic closure, including any repeated roots. Thus agreement forces $\ell\mid D_{a,b}(k,j)$.

**Neither product vanishes.** For a real $x$ of absolute value at most two, $T_{2n}(x)$ lies in $[-2,2]$ by writing $x=2\cos t$. For $|x|>2$, write $|x|=u+u^{-1}$ with $u>1$. Then $T_{2n}(x)=u^{2n}+u^{-2n}>2$. All roots of $T_{2n}(x)=\pm2$ are real since the representing $u$ then has $u^{2n}=\pm1$.

* For $(-3,-2)$ the second root $w$ is real. If $kz+jw=0$ the first root is real too, impossible for $T_{2k}(z)=-3$.
* For $(2,3)$ every conjugate of $z$ is real. A relation $w=-kz/j$ forces every conjugate of $w$ to be real. The real roots of $T_{2j}(w)=3$ all have the same square, by strict increase in $u>1$ of $u^{2j}+u^{-2j}$. Since $j\ge2$ that square is $2+u^2+u^{-2}$ strictly between 4 and 5. But $w$ is an algebraic integer and all conjugates of $w^2$ coincide. Its minimal polynomial in characteristic zero has distinct roots, so $w^2$ must be a rational integer. This is impossible.

For $T_{2n}(z)=\pm3$, write $z=t+t^{-1}$ and take $|t|\ge1$. Then $|t|^{2n}=(3+\sqrt5)/2$, giving $|z|\le\sqrt5<3$. Thus
$$
 0<|D_{a,b}(k,j)|\le [3(k+j)]^{4kj}.
$$
For each fixed $k,j$, all possible primes of agreement divide the product of these two nonzero integers. Any given prime determines $p$ and $r$. Counting distinct prime divisors above $X$ shows that at most $8kj\log(3(k+j))/L$ triples can agree at these multipliers. In particular every shared prime for fixed multipliers eventually requests **different** residues on its two rows.

**Sum on the two ranges.** Through $k<H$, sum this count with the weight $O(1/(kjL^2))$ from (1). There are $O(H^2)$ possible multiplier pairs, costing $O(H^2\log(2H)/L^3)$ in all. Beyond $H$ use the unrestricted tail. Taking $H=X^{1/3}/L$ proves (5). For (5) alone one can avoid the inverse graph estimate by using the short-multiplier sieve up to $\sqrt X$ and summing the trivial bound $O(X/K)$ per pair for larger bands. This last contribution is $O(\sqrt X/L^2)$.

**Consequence for the assignment calculation.** In the auxiliary law, the small-prime arrow matrix, with entry the probability of choosing a prime on row $p$ which also satisfies the request of row $r$, has squared Frobenius norm $O(C_{=})$. For an agreement the two probabilities are comparable by (215) and (1), and only one prime per pair is possible. Hence one can use (5) when controlling cycles containing only small primes. In contrast, if $C\gg X/L^5$ on a sequence, the conflicting requests alone account for $(1-o(1))C$ there. This is a distinction between repeated names and exchangeable assignments. It does not settle the arithmetic obstruction in the unfiltered problem.

## A relative truncation for the matching probability

The tail in (1) can also be used **before taking logarithms**, even if the answer is exponentially small. Keep the full auxiliary row probabilities. In the [avoidance formulation](FibonacciMatching.md#what-survives-a-change-of-assignment) of $R$ omit the repeat tests for small primes with $k\ge H$ and the coin tests for any all-small cycle involving at least one such prime. The positive-sign multiplier $k$ labels the edge in either direction. Denote the resulting avoidance probability by $R_{<H}$. Then
$$
 0\le \log(R_{<H}/R)\ll X/(HL^5).
 \tag{6}
$$
In particular, $H=X/L^4$ gives relative error $O(1/L)$. Changing the auxiliary row probabilities or truncating the actual means is not part of this conclusion.

**Proof.** Write $S$ for the matrix of compatible small arrows and take its parts $S_i$ at $2^i\le k<2^{i+1}$. Each nonzero entry there is $O(1/(2^i L))$ and (2) bounds the sum of all entries of $S_i$ by $O(X/L^4)$. On any given row, only the primes on the progressions $2pm\pm1$ with $m\asymp2^i$ can contribute. By the dyadic sieve in [CH25.LEM027](../../Chapters/CH25.md#L4027) there are $O(2^i/(1+i))$ such primes. The same applies to a given column. A shared prime has at most two rows and the edge weights in either direction obey the same bound. Thus every row or column sum of $S_i$ is $O(1/((1+i)L))$.

The operator norm $\eta=\|S\|_2$ is at most the larger of the largest row and column sums by Cauchy, hence $O(\log L/L)$. We also have
$$
 \|S\mathbf1\|_2^2+\|S^{\mathsf T}\mathbf1\|_2^2\ll X/L^4.
$$
Indeed expand each square. For $i\le h$ use the total mass bound for band $i$ and the largest row or column sum for $h$. This costs $O(X/((1+h)L^5))$ per pair of bands. Sum over $0\le i\le h\ll L$ and use symmetry.

Let $B$ be the part of $S$ with $k\ge H$. For $m\ge3$ mark one omitted edge on a simple cycle of length $m$ and start the cycle there. Independence of different rows bounds the probability sum for these cycles by
$$
 \operatorname{tr}(B S^{m-1})
 \ll \frac{\mathbf1^{\mathsf T} S^{m-1}\mathbf1}{HL}
 \le \frac{\|S^{\mathsf T}\mathbf1\|_2\|S\mathbf1\|_2}{HL}\eta^{m-3}
 \ll \frac{X}{HL^5}\eta^{m-3},
$$
where the first bound uses $B_{pr}\ll1/(HL)$. Even after multiplication by $2^m$, summing over $m$ costs $O(X/(HL^5))$. By (1) the omitted repeats obey the same bound with their factor four. Finally restore the omitted events successively. [Relative avoidance](FibonacciMatching.md#relative-avoidance) bounds each conditional probability by $2^m$ times its original probability and uniformly by $O(L^{-2})$. The negative log of each conditional complement costs at most twice that probability. Addition proves (6).

Consequently, using the [matching comparison](FibonacciMatching.md#conclusion), at $H=X/L^4$ the full matching probability is
$$
 (1+O(1/L))\,R_{<H}\exp\left(-\tfrac12\sum_p\Lambda_p\right)\prod_p\Lambda_p .
$$
The only shared clocks needed for the graph correction are below $4X^2/L^4+1$. The row means and auxiliary weights still depend on the full lists.

## Transfer to the observed law of a true matching

In the actual Haar experiment with the permitted exclusions, condition on matching success $E_X$. Use private witnesses on every row with a private hit. On the other rows choose any usable set of distinct shared witnesses, by any rule. Keep the observed residues of those witnesses. This gives a [record](FibonacciMatching.md#count-an-occupied-set-once) with $J$ compatible assignments. Choose uniformly among those $J$ assignments. Output one option per row, collapsing all private witnesses to the private symbol. Write $P$ for the resulting law. In the auxiliary experiment write $Q_H$ for the law of those same options conditioned on the truncated avoidance event of (6), forgetting the extra coins. Then
$$
 \boxed{\quad \operatorname{TV}(P,Q_H)
 \le 1-\frac{U_*(E_X)}{R_{<H}\prod_p b_p}
 \ll L^{-2}+\frac{X}{HL^5}.\quad}
 \tag{7}
$$
In particular without truncating, the error is $O(L^{-2})$.

**Proof.** Each injective option word $a$ determines its record, including the requested residues. The probability of selecting that record before conditioning is at most the probability of its specified private pattern and requested shared residues. Divide by $J$ for the uniform assignment. By [the record count](FibonacciMatching.md#count-an-occupied-set-once),
$$
 U_*(E_X)P(a)\le \Big(\prod_p b_p\Big)\mathbb P_{\mathrm{aux}}(a)Y(a),
$$
where $Y=1/J$ on injective words, zero otherwise. For any injective word each disjoint compatible small cycle can be reversed independently, so $Y\le W\le W_{<H}$. Here $W$ and $W_{<H}$ denote the respective full and truncated probabilities of avoiding the small bad events given the word, over the auxiliary coins. The inequality holds trivially for a noninjective word. Inserting $W_{<H}$ on the right gives $(\prod_p b_p) R_{<H}Q_H(a)$. Sum the pointwise minimum of $P,Q_H$ and use the matching estimate and (6). This proves (7).

After any common observation map, the variation defect under **any** permutation of the observed labels changes by at most twice the bound in (7), by contraction, the triangle inequality and invariance of variation under a common permutation. This comparison allows the record selection to depend on the whole outcome. The uniform assignment *inside* the chosen record is essential to the proof. Only the recorded assignments are compared. A bound on the distribution of the unobserved CRT digits or exclusion of the physical zero word would require further information.

## Finite checks

The [exact calculation](../Checks/fibonacci_weight.py) uses the complete prime rows of each indicated block and only trial primes strictly below $X^2$. At these seven cutoffs every row ceiling exceeds that threshold. Direct prime progressions and the signed CRT representatives give identical lists. The weighted column gives $\sum N_X(k,j)/(kj)$ before scaling by $1/(16L^2)$, rounded to six places. It is not the finite value of $C$.

| $X$ | Rows | Shared primes | Equal requests | $N_X(3,2)$ | Weighted sum |
|---:|---:|---:|---:|---:|---:|
| 40 | 10 | 7 | 0 | 1 | 0.424315 |
| 80 | 15 | 9 | 0 | 0 | 0.184690 |
| 160 | 29 | 47 | 0 | 0 | 0.414539 |
| 320 | 49 | 112 | 0 | 1 | 0.639081 |
| 640 | 92 | 339 | 0 | 2 | 0.933351 |
| 1280 | 168 | 1,029 | 0 | 5 | 2.036488 |
| 2560 | 310 | 3,190 | 0 | 3 | 2.722643 |

For $X=40$, $\ell=283=6\cdot47+1=4\cdot71-1$ requests $162$ on the first row and $236$ on the second. With these multipliers the two obstruction integers are $19\,304\,283\,344\,896$ and $171\,156\,751\,470\,721$. The program checks 180 nonzero products by exact determinants in both orders of the two root lists. It also checks divisibility at 18 synthetic common roots in finite fields, the fourth-moment pair counts on 7,704 ordered pairs, and the independent square identity on all 11,025 pairs of residues modulo 105. The synthetic roots test a polynomial identity only. None of the numerical observations asserts a limiting density or a statement about the physical zero word.

The same test evaluates (7) on the [constructed triangle](FibonacciMatching.md#finite-verification). It chooses the first or the last usable record in sorted order and keeps zero, one, two or three edges in the avoidance experiment. For all eight comparisons the pointwise bound and the variation bound hold. With all three edges the upper bound is $560/20791$.
