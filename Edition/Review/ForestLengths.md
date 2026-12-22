# Repeated lengths and the cost of large receivers

This supplements the [allocation audit](ForestInputs.md). The projection is [MF.THM006](../Chapters/Forest.md#MF.THM006) on the original CRT volume. Only the *physical* tuple has to pay its actual cyclotomic factors. All logarithms are natural. Write $\mathcal L=\log N-J_{\rm unit}$, $s=\omega(N)$, $x=\log s$, $y=\log x$ and $V=x+\log m$. A length is $e_i+1$. Of the $s$ rows, $s-r$ have length $m$ and the largest length is $M$. Use $I,E$ for the common and exceptional groups.

## Final estimate for the book

[MF.THM022](../Chapters/Forest.md#MF.THM022) gives the coefficient $1/k-o(1)$ for **all** $r\le x^2/y$, including the endpoint. The derivation below is an independent, more conservative check. It uses $\log P$ for every expensive multiplier and retains only $B/2$. Follow (52) and (53) in the chapter for the final constants. Here is why the stronger choice works.

1. With $r\le x^2/y$, use $\delta=1/4$ for the comparison with $m$ and $\rho=3/4$ for exceptional contributions. The discarded count is at most $s^{3/4+o(1)}$ by (49). Above $P$ keep the charge $-T/2$ unchanged.
2. At fixed small $\eta$, the estimate $B=o(sx)$ is already available by the factorial bound. Between $s^{1+\eta}$ and $s^{1+\rho}$ there are $o(s)$ multipliers with $\log q=O(V)$, so their total is $o(sV)$. Beyond that second threshold, $\log q\le\log(4sM)-\log A_q$ by (13d). Their total negative log is at most $B=o(sV)$. This replaces $\log P$ by $\log(4sM)$ in the term proportional to the count of expensive columns.
3. By (13z), $\limsup y\log(sM)/(xV)\le\log 2$. Each expensive multiplier can pay $y$ while retaining a fraction $1-O_\eta(y/x)$ of its negative logarithm. The coefficient required for absorption has limit superior at most $\log 2/((3/4)(1-2\eta))$, below one for $0<\eta\le1/32$. Now send $\eta$ to zero. This also justifies the exponent $1/(2k)-o(1)$ in [MF.COR010](../Chapters/Forest.md#MF.COR010).

The [committed finite test](../Checks/forest_lengths.py) covers the cyclotomic weights and the short divisor count. The change to (52) and (53) was checked algebraically, with a second review of the revised cutoffs. The final section below is a separate proposal. Its claims are outside the reader.

## Which hypotheses matter

* [MF.THM009](../Chapters/Forest.md#MF.THM009) uses a polynomial bound on $M$ to keep the divisor count subpolynomial. Its single-exception reduction provides this bound under the adverse assumption $\mathcal L\ge-sy$. The estimate $s x m^{-\delta/2}$ in (13q) works because $r\le m^{1-\delta}$. The case of bounded $m$ bypasses this step.
* [MF.THM010](../Chapters/Forest.md#MF.THM010) uses the **actual** order in the lower estimate for $U$ and an upper count of available divisors in the moment. The loss from the ordered factorization sum is $O_j(\log(2+\log M))=o(y)$ in logarithm for fixed $j$. Allowing $j$ to grow requires additional uniformity. [MF.THM011](../Chapters/Forest.md#MF.THM011) drops the order weights. Its use of $\varphi(d)/(q-1)$ cancels the modulus factor before taking a fractional power. A large $P_\beta$ supplies no lower bound for $\mathcal L$.
* In [MF.THM017](../Chapters/Forest.md#MF.THM017) and [MF.COR007](../Chapters/Forest.md#MF.COR007), $o(s)$ discarded columns would by itself be insufficient for the estimate on $S=\sum_{q\mid N}\log q$. One needs the extra bound on their count when $\log M$ is large. Below we retain part of the actual negative logarithm of each costly column instead. This allows a larger $\log(M/m)$.

## A larger range

Fix $k\ge2$ and $0<\delta<1/2$. Consider odd solutions of $\sigma(N)=kN$ as $s\to\infty$. Suppose

$$
 r\le s^{1/2-\delta},\qquad
 \big(m\le x^{12/\delta}\ \text{or}\ r\le m^{1-\delta}\big),
 \qquad \log(M/m)=o(xV/y).
$$

Then
$$
 J_{\rm unit}\ \ge\ \log N+(1/k-o(1))s\log\log s.
$$

In particular the conclusion holds for **every** $r=o(x^2/y)$ with no bound on a length. To see the reduction, assume $\mathcal L\ge-sy$, since smaller losses already satisfy the conclusion. From (13d), $S\ll_k s\log(sM)$. By [(13z)](../Chapters/Forest.md#MF.LEM007), $M/m\ll_k 2^r S$. Taking logarithms and absorbing the resulting $\log\log(sM)$ gives $\log(sM)\ll_k V+r$ and hence $\log(M/m)\ll_k r+x+\log V=o(xV/y)$. With $\delta=1/4$ the two other conditions hold for large $s$. For each fixed $0<c<1/k$, some $\epsilon_{k,c}>0$ therefore gives margin $csy$ whenever $r\le\epsilon_{k,c}x^2/y$ and $s$ is sufficiently large. Otherwise failures with $s\ge n$ and $r\le x^2/(ny)$ would contradict the sequential result.

## Proof

Assume $\mathcal L\ge-sy$ throughout. For every support prime $q$ of length $m_q$, lifting as in (13ab) gives

$$
 m_q\log q\ll q s\log(sM).
$$

Here $\log(sM)=O(V)+o(xV/y)$. If $m>s^4$, every $m_q\ge m$ forces $q\ge\sqrt m$, since otherwise $\sqrt m\ll sx\log m$, impossible by monotonicity of $\sqrt m/\log m$. Thus $m/q\le s^4$ on $I$ (even $m/q\ll sx$ for $m>s^4$). Also $\log(sM)\ll x^2\log p_i$ whenever $m_i\ge m$.

**How many complementary divisors can an exception use?** For each donor $i$ put $R=m_i/m$. We claim
$$
 \#\{d\mid m_i:d\le R s^8\}\le (1+r)s^{o(1)}
$$
uniformly. Each $m_i$ has $O_k(x)$ distinct prime divisors by [MF.LEM004](../Chapters/Forest.md#MF.LEM004). Consequently it has $s^{o(1)}$ divisors up to $s^{32}$. Primes through $\sqrt x$ give at most $(1+32x/\log 2)^{\sqrt x}$ choices, and the remaining $O_k(x)$ primes contribute multisets of size $O(x/y)$, whose number has logarithm $O_k((x/y)\log(2y))$.

If $R<s^8$ this suffices. Otherwise put $D=R/s^8$. Each $d\mid m_i$ with $d\le D$ gives $n=m_i/d\ge ms^8$. Its cyclotomic factor satisfies
$$
 \log\Phi_n(p_i)\ge\varphi(n)\log(p_i-1)
 \gg_k (m s^8/x)\log p_i .
$$
Indeed $n/\varphi(n)\le1+\omega(n)$ by ordering the primes. All ordinary receivers together with the allowance for $k$ can take at most $(m-1)S+\log k\ll_k ms x^2\log p_i$. At an exceptional receiver $q$ a payment from $\Phi_n(p_i)$ with order different from $n$ requires $q\mid n$ and has valuation one. To verify this, let $d_0$ be the order. The valuations of $p_i^{d_0 a}-1$ equal $v_q(p_i^{d_0}-1)+v_q(a)$ for odd $q$. Subtraction over divisors puts the initial valuation at $d_0$ and one at each $d_0q^j$, $j\ge1$. Thus all nonprimitive exceptional payments from this factor cost at most $\log n$. The factor must use an exceptional receiver of order $n$. Distinct $d$ need distinct such receivers, so there are at most $r$ choices through $D$.

For $D<d\le R s^8$ remove one prime factor larger than $s^{16}$ if present. Otherwise remove factors until their product first reaches $d/D$. That product is at most $s^{32}$. The remaining divisor is at most $D$, and the removed part has at most $O_k(x)+s^{o(1)}$ possibilities. This proves the claim.

**The first digits.** Put $P=(sM)^3$ and $T=\sum_{q\mid N,\ q>P}\log q$. Above $P$ we have $\log A_q\le-y-(\log q)/2$ by (13d). Below or at $P$ discard 3, the exceptional receivers and the divisors of $k$ or any length. This removes $O_k((1+r)x)$ columns. For exceptional donor $i$ put $h_{iq}=(q-1)/\gcd(m_i,q-1)$. If $h_{iq}\le s^2$, its complementary divisor $m_i h_{iq}/(q-1)$ is at most $2R s^6$. Each divisor and multiplier specify a unique prime. Summing $1/h_{iq}$ over the remaining columns costs at most $(1+r)s^{o(1)}$ per donor, by the harmonic sum and the trivial $1/s$ tail. Discard columns where the sum over exceptional donors exceeds $s^{-\delta}$. There are at most $s^{1-\delta+o(1)}$ of them. All discarded positive logarithms cost $O_k(s)$ together by (13d) and the estimate at three in (13x).

On the other columns write $g_q=\gcd(m,q-1)$, $h_q=(q-1)/g_q$, $t_q=m/g_q$. Then
$$
 A_q\le s/h_q+s^{-\delta}.
$$
Fix $0<\eta<\min(1/4,\delta/2)$. Put the columns with $h_q>s^{1+\eta}$ aside and let $B$ be the sum of their $-\log A_q$. Each costs at least $\eta x/2$. Denote the retained set by $Q$. On $Q$, $t_q\le 2s^{5+\eta}$ and the number $J$ of possible divisors of $m$ through $s^8$ is $s^{o(1)}$.

Group $Q$ by $t=t_q$ with counts $n_t$. In each group $h_q\ge j$ at rank $j$. The factorial bound gives $\sum\log^+ A_q\le s\log J+O_k(s)=o(sx)$, so $T+B=o(sx)$. All discarded columns below $P$ other than the ones priced in $B$ contribute $o(sV)$ to $S$, since $\log P\ll xV$. On $Q$, $\log q\le V+\eta x+O(1)$. Consequently
$$
 S\le s(V+\eta x)+o(sV)+\frac{2B\log P}{\eta x}.
 \tag{A}
$$

**The negative terms must stay in the sum.** Brun–Titchmarsh at each fixed $g_q=m/t$ gives $h_q\gg j\log(2j)\varphi(g_q)/g_q$. Uniformly $g_q/\varphi(g_q)\ll_k y$ by Mertens through $x$ and $\omega(m)=O_k(x)$ above $x$. Thus for $j\ge\sqrt s$ we have $A_q\ll_k sy/(jx)$, including the exceptional error. There are at most $J\sqrt s$ earlier positions. By the factorial estimate and $B\ge(\eta x/2)$ times its number of columns,
$$
 \mathcal L\le -sy+\sum_t n_t\log(s/n_t)-T/2-B/2+o(sy).
 \tag{B}
$$
In particular if $m\le x^{12/\delta}$ the group sum is $o(sy)$ since $J\le\tau(m)=x^{o(1)}$. This proves the assertion in that range.

**The actual allocation for larger $m$.** We now have $r\le m^{1-\delta}$. The estimate [(13q)](../Chapters/Forest.md#MF.THM009) with $P$ as above gives
$$
 \frac{w(E,I)-\log k}{m-1}
 \le \frac{w(I,E)}{m-1}
 \ll_{k,\delta} T+r\log P+s(\log P)m^{-\delta/2}=o(sV).
$$
Indeed at each exceptional receiver use $n=\lceil2/\delta\rceil$ donors and multiplier limit $\lfloor m^{\delta/2}\rfloor$ in [MF.LEM005](../Chapters/Forest.md#MF.LEM005). At most $n-1$ ordinary bases up to $P$ pay more than $\log m+n m^{\delta/2}\log P$ each, and each of those pays at most $m\log P$. Bases above $P$ pay at most $mT$ to all exceptions together. Now $\log P\ll xV$ and $m>x^{12/\delta}$.

The ordinary bases have total logarithm $\gg sV$ by the factorial bound when $m\le s^4$ and by $q\ge\sqrt m$ otherwise. Every prime $\ell\mid m$ must divide $kN$. Otherwise no common prime is one modulo $\ell$, since its repunit would then force $\ell$. Each common base $p_i$ sends the factor $R_{p_i^{m/\ell}}(\ell)$ only to primes congruent to one modulo $\ell$ by the order of $p_i^{m/\ell}$. These factors together weigh at least $(m-m/\ell)\sum_{i\in I}\log p_i$, exceeding $w(I,E)+\log k$.

**The coefficient.** Put $Z=xy$ and $a=(\log Z)/k$. The $O_k(x)$ distinct prime divisors of $m$ above $Z$ cost $O_k(1)$ in $D(m)=\sum_{\ell\mid m,\ \ell\ {\rm prime}}\log\ell/(\ell-1)$. Those through $\log Z$ cost $o(y)$. The rest divide $N$ for large $s$ and have reciprocal sum at most $\log k+o(1)$ since $\prod_{p\mid N}(1+1/p)\le k$. The argument of [MF.LEM008](../Chapters/Forest.md#MF.LEM008) now gives
$$
 D(m)\le a(\log k+o(1))+
 \sum_{Z^{1/k}<\ell\le Z,\ \ell\ {\rm prime}}
       \frac{\log\ell-a}{\ell}+o(y)
 =(1-1/k+o(1))y .
$$
Here replacing $\ell-1$ by $\ell$ costs $O(1)$. The final identity uses Mertens for both prime sums. Also $m/\varphi(m)\ll_k1$ from the reciprocal sum including the fixed primes of $k$.

**Charging the group sum.** Put $Y_q=\min(\log t_q,\log J)$. The sum of $\exp(-Y)$ over the occupied groups is at most $1+m/\varphi(m)$. Hence the group sum in (B) is at most $\sum_Q Y_q+O_k(s)$ by $\log u\le u-1$. Write $L_q=\log q=C_q+W_q$ on $Q$ for the ordinary and exceptional incoming weights divided by $m-1$. By [(13k)](../Chapters/Forest.md#MF.LEM004) summed over prime powers of $t_q$,
$$
 \sum_Q C_qY_q\le S D(m)+(\log k)\log m/(m-1).
$$
Temporarily omit $q<\sqrt s$ or $h_q<s^{1-\eta}$. At most $\sqrt s+J s^{1-\eta}$ such columns contribute $o(s)$ to the sum of $Y_q$. All others have $L_q\gg V$. Thus their exceptional share $\sum (W_q/L_q)Y_q$ is $o(T)+o(s)$ by the preceding allocation bound multiplied by $O(\log J/V)$, using $\log J=o(x)$ and $\log P\ll xV$. For $t_q>s^\eta$ the total ordinary share $\sum C_q$ there is at most $J(Ss^{-\eta}+\log k/(m-1))$ by (13k). After multiplication by $O(\log J/V)$ this is $o(s)$ since $S\ll sxV$ and $J=s^{o(1)}$. On the rest $L_q\ge V-2\eta x$. Combining with (A),
$$
 \sum_Q Y_q\le
 \left(\frac{1+\eta}{1-2\eta}(1-1/k)+o(1)\right)sy
 +o(T)+o(B).
$$
The last error uses $y\log P/(xV)=o(1)$ at fixed $\eta$. Absorb both errors in (B) and let $\eta$ decrease to zero after the limit superior. This proves the claimed bound.

## An explicit exception count

For all sufficiently large $s$ depending on $k$, with no length bound,
$$
 r\le\frac{x^2}{128 k y}\qquad\Longrightarrow\qquad
 J_{\rm unit}\ge\log N+\frac{3}{4k}sy.
$$
Take $\delta=1/4$ and $\eta=1/(12k)$. The proof up to the application of (A) uses only $\log(M/m)=O(xV/y)$. This follows from (13z) as before. More precisely,
$$
 \log(sM)\le V+r\log2+\log S+O_k(1),
 \qquad
 \limsup\frac{y\log P}{xV}\le\frac{3\log 2}{128k},
$$
because $\log S\le x+O_k(1)+\log(V+r)$ and $V\ge x$. Inserting (A) in the final estimate for $\sum_Q Y_q$, the coefficient of $B$ has limit superior at most
$$
 \limsup \frac{2y\log P}{\eta(1-2\eta)xV}
 \le \frac{72\log2}{128(1-1/(6k))}<\tfrac12.
$$
Thus the reserved $B/2$ suffices. The resulting margin $1-(1+\eta)(1-1/k)/(1-2\eta)$ strictly exceeds $3/(4k)$, absorbing the $o(sy)$ remainder.

## How far this goes

The coefficient argument applies also to the polynomial regime of [MF.THM009](../Chapters/Forest.md#MF.THM009) and the larger exception counts of [MF.COR007](../Chapters/Forest.md#MF.COR007) along $\log(M/m)=o(xy)$. There the original proof already forces each prime of $m$ into $kN$ on the unbounded branch. Keep its original discard estimates and let $\eta$ decrease to zero after taking the limit superior. In the fixed-coefficient version of (13af), every $c<1/k$ works with $\rho$ chosen in terms of $k,\delta,c$ by the same diagonal argument.

The proof above spends up to $r$ primitive receivers **per exception**, and so the initial discard estimate uses $r(1+r)$. It does not settle the unrestricted additive question. None of these counts asserts that an odd solution exists or converts small CRT volume into a contradiction.

## Finite cross-checks

[The prefix and grouping tests](../Checks/forest_exceptions.py) and [the allocation tests](../Checks/forest_allocation.py) passed again. For the new divisor step, a separate local check computed each $\Phi_n(p)$ by division by the previously computed proper factors. For the first twelve odd primes $p$, $1\le n\le150$ and odd primes $q\le211$ other than $p$, the 81,000 triples gave 495 primitive and 108 nonprimitive divisibilities. Each latter entry had valuation one and $n/\operatorname{ord}_q(p)$ a positive power of $q$. The product of these nonprimitive $q$ divided $n$ at each $(p,n)$.

A second check split 1,996 products $D<d\le DH$ into a divisor through $D$ times either one prime above $H$ or a factor through $H^2$. Of these, 1,067 used a large prime. Use all labelled subproducts of $(2,3,7,89,131,197)$, $(3,3,3,5,7,11,101,103)$ and $(3,5,7,11,13,17,19,23,29)$ with $D\in\{3/2,10,97,345,1023\}$ and $H\in\{2,4,11,97\}$. These computations test the local steps only. The asymptotic threshold for $s$ is unevaluated.

## Held for independent checking only · Two receivers at once

This additional proposal is outside the reader. For $\log(M/m)=o(xy)$ and $r\le s^{1/2-\delta}$, the argument appears to give the same coefficient $1/k$ without $r\le m^{1-\delta}$. The only remaining case is $x^{12/\delta}<m$ and $m^{1-\delta}<r$, so $m<\sqrt s$. In particular $V\asymp x$ and $\log P=o(xy)$. The difficulty is bounding $w(I,E)$ when many exceptions can receive from one ordinary row.

Put $U=sm^{3/2}$. Among ordinary bases $p\le U$, let $n(p)$ count primes $q\in E$ for which $p^m\equiv1\bmod q$. Each $q$ permits $g_q=\gcd(m,q-1)$ classes, and $\sum_{q\in E}g_q/q\le\tau(m)(1+x)$ by grouping the distinct multipliers within a gcd class. Counting **integers** through $U$ on each pair of distinct receivers gives
$$
 \sum_{p\in I,\ p\le U}\binom{n(p)}2
 \le U\tau(m)^2(1+x)^2+r^2m^2=o(sm^2/x^2).
$$
Indeed $x^4\tau(m)^2/\sqrt m=o(1)$ and $r^2x^2/s=o(1)$. Cauchy–Schwarz on $(n(p)-1)_+$ gives $\sum n(p)=o(sm/x)$. At a fixed $q\in E$, payments exceeding $\log U+\log m$ require $p^{m/q^{v_q(m)}}\equiv1\bmod q^v$ for the least power $q^v>U$, by lifting. This permits at most $m$ such bases since these roots lift uniquely. Thus all shallow payments cost $o(sm)$ and the deeper ones cost at most $rm\cdot m\log U=o(sm)$ in total, by the full row bound. Here $rm\le s^{1-\delta}$.

In the proof above add every otherwise retained column $U<q\le P$ to the list charged in $B$. Each has $A_q\le 2/\sqrt m+s^{-\delta}\le3m^{-\delta}$, so half its negative logarithm still pays $y$. For $q>s^3$ its cost is at least $\delta x/2$. Apply (A) with the original high-multiplier list before making this additional removal. Formula (B) applies after removal. Under $\mathcal L\ge-sy$, (B) gives
$$
 B=O(s\log J)+o(sy)=o(s\log m),\qquad B=O(sx/y)
$$
by $J\le\tau(m)$ and the standard divisor bound, or by splitting the prime factors at $\sqrt x$. The newly charged columns through $s^3$ together weigh $O_\delta(xB/\log m)=o(sx)$ in logarithm. The charged columns above $s^3$ through $P$ weigh $O_\delta(B\log P/x)=o(sx)$. These bounds include the originally charged columns above $U$ in each range as well. Multiplying both by $\log J/x$ costs $o(B)$ since $\log J=o(\log m)$ and $\log J=O(x/y)$. All earlier discarded columns through $P$ cost $o(s)$ in logarithm since they number at most $s^{1-\delta+o(1)}+O_k((1+r)x)$ and $\log P=o(xy)$. Columns above $P$ retain the charge $T$.

The proposed replacement for (13q) is therefore $w(I,E)/(m-1)=o(sx)$ and $(w(I,E)/(m-1))(\log J/x)=o(s)+o(B)+o(T)$. Here each large base sends at most its full row weight. These are precisely the two estimates needed to force the prime factors of $m$ into $kN$ and to control the exceptional share after clipping. This extension should be rechecked separately, especially the two size ranges in the reserve and the two-receiver count, before it is used.
