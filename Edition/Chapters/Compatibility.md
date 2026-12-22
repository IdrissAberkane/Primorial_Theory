# Can two Fibonacci rows ask for the same digit?

In the [matching price](#MATCH.THM001) we paid for any prime chosen twice. An exchange of witnesses is harder. Even the first step of a reversal needs two rows asking for the same digit on a common prime.

For example, $283=6\cdot47+1=4\cdot71-1$. The requests of $F_{47}$ and $F_{71}$ there are 162 and 236. Thus a repeated choice is possible, an exchange at this edge impossible. We will separate these two costs by a power of the block size in their **upper bounds**.

## COMPAT.LEM001 · How much can the distant multipliers cost?

Use the basic Fibonacci list with the [same two possible laws](#MATCH.LEM003). Count triples
$$
 X<p,r\le2X,\qquad
 \ell=2kp+1=2jr-1<X^2,\qquad
 p,r,\ell\ \text{prime},\quad k,j\ge1 .
$$
For sufficiently large $X$ these primes $\ell$ are below both square roots. The signs order the two rows without duplication. Let a star on the sum require both requests to be allowed. Then
$$
 C=\frac{1+o(1)}{16 L^2}\sum\nolimits^* \frac1{kj},\qquad
 \boxed{ C_{k\ge H}\ll\frac{X}{H L^5}\quad(H\ge1). }
$$
Here and below $L=\log X$. For the first comparison use $\pi_{p\ell}\sim p/(2\ell L)$ uniformly on permitted requests and $4kjpr=\ell^2-1$. For the second we will prove a count of $O(XK/L^3)$ triples on every dyadic band $K\le k<2K$. Since $j\asymp K$, weighting and summing then gives the claim.

The [three-class sieve](#MATCH.LEM003) already handles $K\le X^{7/8}$. For larger $K$ fix a prime $p$ in the block. The variables
$$
 j\in J=[K/2,4K]\cap\mathbb Z,\qquad r\in I=(X,2X]\cap\mathbb Z
$$
satisfy $jr\equiv1\bmod p$. We require $r$ and $2jr-1$ prime. The quotient $k=(jr-1)/p$ is determined. A nonempty band has $K<X/2$, so both intervals have length $O(p)$.

**Counting the inverse pairs.** For any progressions $A,B$ of $O(p)$ terms with step invertible modulo $p$, the number of ordered pairs $a\in A,b\in B$ satisfying $ab\equiv1\bmod p$, with multiplicity, is
$$
 \frac{(p-1)\#A\#B}{p^2}+O(p^{3/4}\log^2 p).
$$
Indeed put $e_p(x)=\exp(2\pi\mathrm i x/p)$ and $S(u,v)=\sum_{z\ne0}e_p(uz+v/z)$ on the field. By orthogonality the sum of $|S|^4$ over both frequencies equals $p^2$ times the number of ordered quadruples of nonzero elements with equal pair sums and equal sums of reciprocals. Pair sum zero gives $(p-1)^2$ possibilities. Otherwise the two data fix the product and thus the unordered pair. The fourth moment is at most $3p^4$. For $uv\ne0$ the value $S(1,uv)=S(u,v)$ occurs at least $p-1$ times. Thus $|S(u,v)|\ll p^{3/4}$. With exactly one zero frequency it equals $-1$. For each progression the unnormalized Fourier coefficients have absolute sum $O(p\log p)$ by the geometric series bound $O(p/h)$ at nonzero least absolute frequency $h$ after multiplying by the step. Fourier inversion in both variables proves the count.

**Sieve both entries together.** Write $T=(p-1)\#J\#I/p^2\ll K$. For odd squarefree $d$ prime to $p$, let $A_d$ count these inverse pairs with $d\mid r(2jr-1)$. At an odd prime $\nu$ exactly $2\nu-1$ residue pairs pass this divisibility test. Put $g(\nu)=(2\nu-1)/\nu^2$ and extend multiplicatively on squarefree integers. Apply the inverse-pair count to each permitted pair of classes modulo $d$. Rounding the two progression lengths costs $O(1)$ per pair of classes in the main term. Hence
$$
 A_d=Tg(d)+O(d^2p^{3/4}\log^2 p).
$$

Take $B=X^{1/128}$, $y=B^{1/8}$. For squarefree $s\le B$ with only odd prime factors at most $y$, including $s=1$, form
$$
 P=\sum_s\prod_{\nu\mid s}\frac{g(\nu)-\mathbf1_{\nu\mid r(2jr-1)}}{1-g(\nu)},
 \qquad G=\sum_s\prod_{\nu\mid s}\frac{g(\nu)}{1-g(\nu)} .
$$
All products here run over primes. On a sought pair $P=G$. With independent Bernoulli variables of means $g(\nu)$ in place of the indicators the summands of $P$ are orthogonal and $\mathbb E P^2=G$. In the actual expansion of $P^2$ each monomial uses some squarefree $d\le B^2$. The sum of absolute coefficients is at most $B^6$, since $(1+g(\nu))/(1-g(\nu))\le4\le\nu^2$. Applying the last count term by term gives
$$
 \sum_{jr\equiv1\bmod p}P^2=TG+O(B^{10}p^{3/4}\log^2 p).
$$

Without $s\le B$ the sum for $G$ is $\prod_{3\le\nu\le y}(1-1/\nu)^{-2}\gg(\log y)^2$ by the harmonic sum over odd integers. Under those normalized weights the mean $\log s$ is $\sum_\nu g(\nu)\log\nu\le4\log y$. Indeed counting factors in $\lfloor y\rfloor!$ using $\lfloor y/\nu\rfloor\ge y/(2\nu)$ gives $\sum_{\nu\le y}\log(\nu)/\nu\le2\log y$. Markov's inequality retains at least half the sum. Thus $G\gg L^2$. Divide by $G^2$. Since $3/4+10/128<7/8$, at most $O(K/L^2)$ pairs remain per prime $p$. Summing over $O(X/L)$ primes finishes the proof. ∎

## COMPAT.COR001 · A finite truncation even for a very rare event

Keep the actual row probabilities. In [the polynomial](#MATCH.LEM002) ignore repeat events on edges with $k\ge H$ and all cycles using such an edge. Call the result $Z_{<H}(t)$. Uniformly for $0\le t\le2$,
$$
 0\le \log(Z_{<H}(t)/Z(t))\ll X/(H L^5).
$$
In particular $H=X/L^4$ gives relative error tending to zero. Do not renormalize the row choices after omitting events.

**Proof.** View $Z(t)$ as avoidance with a bad coin of probability $1-t/2$ per realized compatible cycle. Repeats are always bad. The [local estimate](#MATCH.LEM004) holds at every such bias. For the small compatible arrow matrix $S$, the sum of the entries in band $2^i\le k<2^{i+1}$ is $O(X/L^4)$ by the [triple count](#COMPAT.LEM001) and $\pi_{p\ell}\ll1/(k L)$. Each row and column in that band has sum $O(1/((1+i)L))$ by [the shell estimate](#CH25.LEM027) on either sign, since $j\asymp k$ and reverse arrows have comparable weights.

Sum the squares of the full row sums. For each pair of bands $i\le j$ bound the first by its entry sum and the second by its largest row sum. This costs $O(X/((1+j)L^5))$ per pair, hence $O(X/L^4)$ overall. The column bound is the same. Let $B$ be the portion of $S$ on marked edges $k\ge H$. For length $a\ge3$ start at one marked edge. With the operator bound $\eta$ from [the local estimate](#MATCH.LEM004),
$$
 \operatorname{tr}(B S^{a-1})
 \ll\frac1{HL}\sum_{p,r}(S^{a-1})_{pr}
 \ll\frac{X}{HL^5}\eta^{a-3}.
$$
The last step uses Cauchy on the two end vectors of row and column sums. Sum even with factors $2^a$. Include the repeat tail and apply [relative avoidance](#MATCH.LEM005) conditioned on passing all retained events. Add discarded events one at a time. Each costs at most $-\log(1-x_B)\le2x_B$ in the logarithm for large $X$, proving the estimate. ∎

**Return to the observer.** Given a successful address, record the rows lacking private hits and choose any usable set of distinct shared witnesses with their observed digits. Now choose a uniformly random compatible assignment of this record. Keep the assigned prime on these rows and just the private symbol elsewhere. This last uniform choice is important. By [counting descriptions](#MATCH.LEM001) the unnormalized mass of any such output is at most its auxiliary probability times $Y\prod b_p$. Here $Y$ is bounded above by the probability of avoiding just the retained bad events given those choices at $t=1$. Thus the conditional output law is within total variation
$$
 1-\frac{U_*(E_X)}{Z_{<H}(1)\prod b_p}
 \ll L^{-2}+\frac{X}{HL^5}
$$
of the auxiliary law conditioned on retained avoidance. Indeed the latter measure dominates the former times the displayed ratio of masses. Use [the corrected price](#MATCH.THM001). After any common observation the same bound holds. By the triangle inequality, a permutation defect of the observation changes by at most twice this bound.

## COMPAT.THM001 · Why compatible requests cost less

Write $C_{=}$ for the part of $C$ on edges with equal requested digits. Then
$$
 \boxed{ C_{=}\ll X^{2/3}/L^4,\qquad D\ll X^{2/3}/L^6. }
$$
For any fixed $k,j$ only finitely many triples can have equal requests.

**Proof.** At a common prime the requests are $kF_p$ and $-jF_r$ modulo $\ell$. Let $\alpha,\beta$ be the two roots of $x^2-x-1$ over the field of $\ell^2$ elements. Their product is $-1$. By [the Fibonacci recurrence](#CH25.LEM025), $(\alpha-\beta)F_n=\alpha^n+\alpha^{-n}$ for odd $n$. With $z=\alpha^p+\alpha^{-p}$ and $w=\alpha^r+\alpha^{-r}$, agreement implies $kz+jw=0$.

Put $T_0=2$, $T_1=x$, $T_{n+1}=xT_n-T_{n-1}$. Then $T_n(u+u^{-1})=u^n+u^{-n}$. The permutation of the two roots by Frobenius gives
$$
 (T_{2k}(z),T_{2j}(w))=
 \begin{cases}
 (2,3)&\alpha^\ell=\alpha,\\
 (-3,-2)&\alpha^\ell=\beta.
 \end{cases}
$$
Indeed the two powers are $\alpha^{\ell-1}$ and $\alpha^{\ell+1}$ before adding inverses. Use $\alpha^2+\alpha^{-2}=3$.

For either pair $(a,b)$ of values, take the product over **complex** roots with multiplicities
$$
 D_{a,b}(k,j)=\prod_{T_{2k}(z)=a}\ \prod_{T_{2j}(w)=b}(kz+jw).
$$
Separate symmetry in the roots of the two monic integer polynomials makes this an integer. The same polynomial identity in the coefficients holds modulo $\ell$ even at repeated roots. So agreement forces $\ell\mid D_{a,b}(k,j)$.

**Neither integer vanishes.** All roots of $T_{2n}(x)=\pm2$ are real since the representing $u$ then has $u^{2n}=\pm1$. On the real interval $[-2,2]$ the value of $T_{2n}$ lies in $[-2,2]$ by writing $x=2\cos v$. Outside the interval write $|x|=u+u^{-1}$ with $u>1$. The value then exceeds two.

* For $(-3,-2)$ the second root is real. A zero factor forces the first root real as well, impossible at $-3$.
* For $(2,3)$ every conjugate of $z$ is real. A zero factor forces every conjugate of $w=-kz/j$ to be real. All real roots at 3 have the same square by strict increase of $u^{2j}+u^{-2j}$ for $u>1$. Also $j\ge2$ because $j=1$ makes $r=kp+1$ even or too large. Thus the square $2+u^2+u^{-2}$ lies strictly between 4 and 5. But $w$ is an algebraic integer and all conjugates of $w^2$ coincide. Its minimal polynomial in characteristic zero has distinct roots, so $w^2$ is a rational integer. This is impossible.

For $T_{2n}(x)=\pm3$ take $|u|\ge1$ in the representation. Then $|u|^{2n}=(3+\sqrt5)/2$, hence $|x|\le\sqrt5<3$. Each product has absolute value at most $[3(k+j)]^{4kj}$. All possible agreement primes at this pair of multipliers divide the product of the two integers. Each such prime determines the two rows. Counting its distinct prime divisors above $X$ gives at most $8kj\log(3(k+j))/L$ triples.

For $k<H$ multiply this bound by $O(1/(kjL^2))$ and sum over $O(H^2)$ possible pairs. This costs $O(H^2\log(2H)/L^3)$. Use [the unrestricted tail](#COMPAT.LEM001) above that cutoff. Taking $H=X^{1/3}/L$ proves the first assertion. In [the trace argument](#MATCH.LEM004) the sum of squared small arrow probabilities is $O(C_{=})$ since those arrows use only compatible edges. To keep the logarithmic gain as well, put $K_0=X^{1/3}/L$ and $F_0=X^{1/3}/L^2$. Decompose the small compatible matrix $S$ into bands $S_a$ with $2^aK_0\le k<2^{a+1}K_0$ for integer $a$. The two estimates just used on each band give
$$
 \|S_a\|_F\ll F_0\min(2^a,2^{-a/2}),
$$
where the subscript $F$ denotes the square root of the sum of squared entries. The bands starting below $X^{1/4}$ together have this norm $O(X^{1/4}/L)$ by summing the first bound. Their contribution to $\|S^2\|_F$ is $o(F_0/L^2)$ by the bounded operator norm. On the other bands the shell estimate bounds row and column sums by $O(1/L^2)$ since $\log k\gg L$. Therefore
$$
 \|S_aS_b\|_F\ll L^{-2}\min(\|S_a\|_F,\|S_b\|_F).
$$
Sum using the geometric means in place of the minima. The two geometric tails give $\|S^2\|_F\ll F_0/L^2$. Starting the trace bound for length $n\ge3$ with $\|S^2\|_F\|S\|_F\eta^{n-3}$ and summing proves the second assertion. ∎

## COMPAT.COR002 · A fixed pair of multipliers

The upper scale $X/L^5$ for $C$ is reached up to constants on some unbounded sequence **if and only if** one fixed pair $k,j$ gives $\gg X/L^3$ allowed triples on some unbounded sequence. One direction takes a single term. For the other use [the tail](#COMPAT.LEM001) with a sufficiently large constant $H$ to leave at least half the assumed lower bound on $k<H$. Only finitely many pairs remain. Choose one on a subsequence. In this regime the conflicting requests account for $(1-o(1))C$ by [the compatibility estimate](#COMPAT.THM001).

For example $k=3,j=2$ gives $p=4n+3$, $r=6n+5$, $\ell=24n+19$ after imposing oddness. The three forms have no fixed prime divisor of their product. At 2 or 3 check the forms directly. At larger primes at most three residues are forbidden. Even $\gg L^2$ prime triples of this form in the block on some unbounded sequence would prevent $C\to0$ under the original law. No such lower bound is assumed here.

[The finite enumeration](#compatibility-certificate) finds 4,733 small shared primes across $X=40,80,160,320,640,1280,2560$. None has equal requests. This does not decide the asymptotic size of either contribution. In particular a scarcity of reversible assignments alone cannot supply [the missing bit](#MATCH.COR001).

## Discrepancy blowout chart for opposite signs

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [Triple count](#chart-compat-count) | $K\le k<2K$ | Basic Fibonacci | Triples | Count both rows and the common prime | $O(XK/L^3)$ |
| [Repeat tail](#chart-compat-tail) | $k\ge H$ | Allowed requests | Weight | Sum both probabilities as a product | $O(X/(HL^5))$ |
| [Truncation](#chart-compat-truncate) | Small graph | Keep original row law | Relative error | Ignore events using $k\ge H$ | $O(X/(HL^5))$ for $0\le t\le2$ |
| [Return to the observer](#chart-compat-observe) | Successful shifts | Truncated auxiliary law | Variation | Uniform assignment within a record | $O(L^{-2}+X/(HL^5))$ |
| [Equal phases](#chart-compat-equal) | Small edges | Same digit | Weight | Both Frobenius cases | $C_{=}\ll X^{2/3}/L^4$ |
| [Compatible cycles](#chart-compat-cycles) | Small arrows | Compatible edges | Weight | Sum the traces from length three | $D\ll X^{2/3}/L^6$ |
| [Extreme order](#chart-compat-extreme) | Growing blocks | Fixed multiplier pair | Order | Reach $X/L^5$ on a subsequence | Equivalent to order $X/L^3$ triples for one pair |
| [A sufficient lower count](#chart-compat-open) | $k=3,j=2$ | Unconditioned law | Triples | Reach order at least $L^2$ infinitely often | Would preclude $C\to0$ |
