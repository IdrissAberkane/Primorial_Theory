# The singleton square and the exchange of two bounds

I checked [the proposals for the singleton square](SupportFinoga.md#proposal-for-independent-review--halving-the-singleton-rounding-allowance) against the argument in [Sieve](../Chapters/Sieve.md#SIEVE.THM004) at Session 094. This audit gives a second derivation of the stronger calibration using the wheel through thirteen. All interval estimates here are uniform over placements. The lower estimate holds for every sufficiently large real $x$ and any half-open interval of that length, with at most one class removed at each prime through $6\sqrt x$. It gives more than $x/(16\log^2 x)$ survivors. The starting size is unspecified.

There are three different operations. We freeze the first six prime tests, estimate the effect of deleting one further class per prime, then use the same estimate inside every progression selected by a first strike. The Haar average over the frozen wheel is exact. What saves the second coefficient is the limited **range** of the counts over all its possible translates. The final claim is pointwise. It requires no law on the actual translation. The two forbidden classes of a twin test violate the hypothesis.

## Check the wheel before bounding the square

Write $W=30030$, $V=\varphi(W)/W=5760/30030$ and $U$ for the units modulo $W$. For every choice of the six forbidden classes, the surviving set is one translate of $U$ by CRT. On any progression of step $l$ coprime to $W$, multiplication by the inverse step preserves the unit set. Thus the same observation holds on its progression parameter, even when both the step and the intercept depend on the other strikes.

Let $N(j,m)$ count units in the $m$ consecutive integers starting at $j$, with $N(j,0)=0$. For real $t\ge0$, put $m=\lfloor t\rfloor$ and define
$$
 L_m=\min_j N(j,m),\qquad H_m=\max_j N(j,m+1),\qquad
 D_m=H_m-L_m,\qquad c(t)=(H_m+L_m)/2-Vt.
$$
The minimum uses $m$ sites and the maximum uses $m+1$. Every count $N$ from a real interval of length $t$ in the progression parameter lies between them, including at integer $t$. Both endpoints increase by $\varphi(W)$ under $m\mapsto m+W$. It follows that $c$ is bounded, periodic and of bounded variation on compact intervals. For every real coefficient $A$,
$$
 A(N-Vt)\le |A|D_m/2+A c(t).
$$
The centre is independent of every chosen residue. Replacing it by a function of the actual start would invalidate the cancellation below.

I used two integer checks. For the first, the prefix $R(j)=W N(0,j)-5760j$ is periodic and has minimum $-106530$ at $j=19001$ and maximum $100770$ at $j=11030$. Hence
$$
 D_m\le\left\lfloor\frac{2(100770+106530)+5760}{30030}\right\rfloor=13
$$
for all $m$. For the second, I started each of the 30,030 counts at zero. At each step $m$ I saved the old minimum, added the unit vector cyclically shifted by $m$ and took the new maximum. Subtracting gave the following histogram.

| Width | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Number of $0\le m<512$ | 2 | 4 | 2 | 4 | 4 | 12 | 32 | 88 | 198 | 138 | 22 | 6 |

The sum of these 512 widths is 4,528 and $\sum_{m=0}^{511}(m+1)D_m=1222432$. The numerical bound below uses the widths in their original order.

## Orthogonal weights and their mass

For the **upper** bound assume exactly one deletion per prime and strict cutoff $z\ge\sqrt x$. Write $y=\sqrt x$, $h(n)=(1-n/y)_+$ and
$$
 g(n)=\frac{\mu(n)^2}{\varphi(n)}\,\mathbf 1_{(n,W)=1},\qquad
 G_i=\sum_n g(n)h(n)^i,\qquad
 A_d=\mu(d)d g(d)\sum_{(b,d)=1}g(b)h(db).
$$
Every prime used on the support of a nonzero coefficient is strictly below $z$. In the inversion of [SIEVE.LEM001](../Chapters/Sieve.md#SIEVE.LEM001) use $Y_n=\mu(n)g(n)h(n)/G_1$ on this support. This gives $\lambda_d=A_d/G_1$, $A_1=G_1$ and $\sum_{d,e} A_d A_e/[d,e]=G_2$. The square majorizes survival once the six frozen tests have passed. For $l=[d,e]$, the remaining joint hits select one progression of step $l$ and real parameter length $x/l$. The wheel estimate therefore bounds the surviving count times $G_1^2$ by
$$
 xVG_2+\frac12\sum_{d,e}|A_d A_e|D_{\lfloor x/[d,e]\rfloor}
      +\sum_{d,e}A_d A_e c(x/[d,e]).
$$
Here and below $[d,e]$ is the least common multiple. There is only one factor of $V$ attached to the main term. The discrepancy was already measured in numbers of sites.

Put
$$
 c_0=\gamma+\sum_p\frac{\log p}{p(p-1)},\qquad
 c_W=c_0+\sum_{p\mid W}\frac{\log p}{p},\qquad
 A=\prod_{p\nmid W}(1+p^{-2}).
$$
The required asymptotics are
$$
 G_1=V(\log y+c_W-1)+o(1),\quad
 G_2=V(\log y+c_W-3/2)+o(1),\quad
 \sum_d|A_d|=(VA+o(1))y/2 .
$$
For $\sum_{n\le u} g(n)$ factor out the harmonic sequence. The remaining polynomial at $p$ is $1+(X-X^2)/(p(p-1))$ off the wheel and $1-X/p$ on it. Its coefficients have finite absolute logarithmic moment. The total mass is $V$. At a removed prime the contribution to the negative logarithmic moment divided by the mass changes from $\log p/(p(p-1))$ to $\log p/(p-1)$. The difference is $\log p/p$. Hence the unsmoothed sum is $V(\log u+c_W)+o(1)$, and partial summation against the two tapers gives the displayed shifts.

All summands defining $A_d$ have sign $\mu(d)$ when nonzero. Thus $\sum |A_d|=\sum_n g(n)\sigma(n)h(n)$ by summing $d$ over the divisors of $n$. After factoring out the constant sequence, the local polynomials of $g(n)\sigma(n)$ are $(1-X)(1+(p+1)X/(p-1))$ off the wheel and $1-X$ on it. Their product is absolutely convergent at $X=1/p$ prime by prime, giving the mean $VA$. The taper has integral $1/2$.

## Why the signed term is small

The objective is $o(y^2)$ uniformly, for $y=\sqrt x$. The same proof works with any fixed multiplier $k>0$ in $y=k\sqrt x$. No rate of Möbius cancellation is used.

* The expansion $n/\varphi(n)=\sum_{d\mid n}\mu(d)^2/\varphi(d)$ gives $\sum_{n\le u}n/\varphi(n)\ll u$ because $\sum_d1/(d\varphi(d))$ converges. Thus the absolute mass of $A_d$ below $\epsilon y$ is $O(\epsilon y(1+\log(1/\epsilon)))$ by dyadic subdivision and $\sum_{n\le u}g(n)\ll1+\log u$. The small indices can be discarded at a cost tending to zero in units $y^2$. Keep $0<\epsilon<1$ fixed for the next steps.
* On $[\epsilon y,y]$ the sum of $|A_e|$ on multiples of $r$ is $O_\epsilon(y/\varphi(r))$. Write $e=rn$ and use $\varphi(rn)\ge\varphi(r)\varphi(n)$.
* For **fixed** $r$, the signed partial sums on those multiples are $o_{\epsilon,r}(y)$ uniformly in their endpoint. Expand the inner sum of $A_e$ over $b\le1/\epsilon$. Only squarefree $r$ coprime to $bW$ need be considered. Upon writing $e=rn$ the Möbius factor reduces, up to the fixed multiplier $\mu(r)r/\varphi(r)$, to
$$
 f(n)=\mu(n)\frac n{\varphi(n)}\mathbf 1_{(n,rbW)=1}.
$$
Write $a=f*1$ for Dirichlet convolution with the constant sequence. At every $j\ge1$ one has $a(p^j)=-1/(p-1)$ off $rbW$ and $a(p^j)=1$ on its prime factors. Hence $\sum |a(n)|/n<\infty$. Since $f=a*\mu$, ordinary Möbius cancellation gives $\sum_{n\le u}f(n)=o(u)$ by truncation. This is uniformly $o(y)$ on initial intervals through $y$. Multiplying by the monotone factor $h(rnb)$ preserves the assertion by partial summation.

For clarity, the last input follows from the same prime number theorem already used for the singleton list. The identity
$$
 \sum_{n\le u}\mu(n)\log n=-\sum_{d\le u}\mu(d)\psi(u/d),
 \qquad \psi(t)=\sum_{p^j\le t}\log p
$$
follows by convolution. Replacing $\psi(u/d)$ by $u/d$ gives $O(u)$ since $\sum_{d\le u}\mu(d)/d=O(1)$ by the floor identity. The replacement error for $d\le u/K$ is $O(u\log u)\sup_{v\ge K}|\psi(v)/v-1|$. For $d>u/K$ it is $O(u(1+\log K))$. Take $u$ to infinity first, then $K$. Replacing $\log n$ by $\log u$ costs $O(u)$, so $\sum_{n\le u}\mu(n)=o(u)$.

For each pair one has the exact expansion
$$
 c(x/[d,e])=\sum_{r\mid d,\,r\mid e}\ \sum_{a\mid r}\mu(r/a)c(xa/(de)).
$$
The terms with $r>B$ cost $O_\epsilon(y^2\sum_{r>B}\tau(r)/\varphi(r)^2)$ by the absolute estimate. This series converges by its local factors $1+O(p^{-2})$. For fixed $r\le B$ and $a\mid r$, as $e$ runs through $[\epsilon y,y]$, $xa/(de)$ varies monotonically within $[0,a/\epsilon^2]$ for $y=\sqrt x$ or $[0,a/(k^2\epsilon^2)]$ in general. Thus the total variation of the centre is bounded uniformly in $d\ge\epsilon y$. Partial summation over $e$ on multiples of $r$ gives $o_{\epsilon,r,a}(y)$. Summing over $d$ costs $O(y)$. The limits in order are $y\to\infty$, $B\to\infty$ and $\epsilon\downarrow0$. This proves the claimed cancellation.

## Which pairs pay less than the maximum?

Charge width 13 to every pair. On coprime pairs alone the length is exactly $x/(de)$. To **subtract** the savings on these pairs use the lower weights $B_d=d g(d)h(d)\le|A_d|$ coming from $b=1$. Both the restriction and the direction matter. Charging the full width with $B_d$, or using $x/(de)$ for a pair with common factors, would be unjustified.

Let $Z=\prod_{p\nmid W}(1-p^{-2})$. On the unit square the measures with masses $B_d B_e/y^2$ at $(d/y,e/y)$ for $(d,e)=1$ converge to
$$
 V^2 Z(1-u)(1-v)\,du\,dv .
$$
Here is a derivation. For fixed squarefree $r$ coprime to $W$, the sequence $n g(n)\mathbf 1_{r\mid n}$ has mean $V/r$. Factor out the constant sequence as above. The local polynomial at $p\mid r$ becomes $(1-X)pX/(p-1)$ with value $1/p$ at $X=1/p$. Other primes off the wheel have local value one. Partial summation gives the marginal law restricted to multiples of $r$. Forbidding a shared prime through any fixed bound now gives the finite product by inclusion and exclusion on rectangles. For primes $p>B$ the removed mass is $O(\sum_{p>B}(p-1)^{-2})$ by the estimate on multiples, applied to $n g(n)$. This justifies taking the limit and also using regions whose boundaries have area zero.

For $0<r<1$, the normalized measure of $uv\ge r$ under density $4(1-u)(1-v)$ is
$$
 P(r)=2\int_r^1(1-u)(1-r/u)^2\,du
     =1+4r-5r^2+(4r+2r^2)\log r .
$$
Use $P(r)=0$ for $r\ge1$, and $P(+\infty)=0$. Write $P_0=0$ and $P_m=P(1/m)$ for $m\ge1$. The band with integer part $m$ has probability $P_{m+1}-P_m$ in the limit. The strict and weak endpoints have the same limit, even at $m=1$. Set
$$
 J=\sum_{m=0}^{511}(13-D_m)(P_{m+1}-P_m).
$$
Discarding savings at higher $m$ is safe. With the factor $1/2$ from the midpoint, the absolute contribution is at most
$$
 \frac{V^2 y^2}{8}(13A^2-ZJ+o(1)).
$$
As $y^2=x$, $G_1=V(\ell/2+c_W-1)+o(1)$ and $G_2=V(\ell/2+c_W-3/2)+o(1)$ for $\ell=\log x$, division by $G_1^2$ gives the upper estimate
$$
 S(x,z)\le \frac{2x}{\ell}-(C+o(1))\frac{x}{\ell^2},
 \qquad C=4\left(c_W-\frac12-\frac{13A^2-ZJ}{8}\right).
$$
In particular the square of $V$ cancels. There is no factor counting 5,760 separate progressions.

## Directed arithmetic

I recomputed the constants independently of the book test. For each logarithm of an integer $n=2^j v$ with $1\le v<2$, use $j\log2+\log v$. At $1\le u\le2$ and $t=(u-1)/(u+1)$, sum $2\sum_{k=0}^{25}t^{2k+1}/(2k+1)$ and add at most $2t^{53}/(53(1-t^2))$ for the tail. I rounded outwards in units of $10^{-22}$ before combining these bounds. At $m\ge2$ the logarithm in $P_m$ is $-\log m$, so the **upper** logarithm gives the lower $P_m$. Subtract the upper $P_m$ from the lower $P_{m+1}$ when bounding $J$ from below. This gives
$$
 7.571246206751<J<7.571246206752.
$$
I used the 303 primes through 2000, $\gamma> \sum_{j=1}^{2000}1/j-\log 2001$ and the telescoping tail $\prod_{n>2000}(1-n^{-2})=2000/2001$. This last quantity bounds the remaining factors of $Z$ below and its reciprocal bounds the remaining factors of $A$ above. The resulting enclosures are
$$
 c_0>1.331836270112,\qquad
 Z>.983141781946,\qquad A<1.017119163423.
$$
Even with $1.3318$, $.983$, $1.0172$ and $7.5712$ in the respective directions I find $c_W>3.059746709213$ and $C>7.234708676853$. All these computations are for the coefficients of asymptotic estimates.

## The same parameter after every strike

Use $b=18/5$, so $2b<C$. Define $R(x)=\log x+b$, $T=\log R(x)$, $y_0=\exp(R(x)/T)$ and $s=R(x)/\log z$. Here $y_0$ is the initial cutoff for first strikes, separate from the square support $y$. Normalize by $R(x)S(x,z)/x$. Write $U(s),L(s)$ for the profiles in [SIEVE.THM001](../Chapters/Sieve.md#SIEVE.THM001) and $w(s)=\exp(-(s-3)_+)$. Only the logarithm changes. The interval length in the count is still $x$.

For $1\le s\le2$ the cutoff is at least $e^{b/2}\sqrt x$. The upper estimate just proved and $2b<C$ put the normalized count below two for all sufficiently large $x$. Positivity gives the other side. There is no one-sided error to propagate on this range. At $y_0$ the parameter for [CH22.THM004](../../Chapters/CH22.md#CH22.THM004) is $\log(x+O(1))/\log(\lceil y_0\rceil-1)=T(1-b/R(x))+o(1)$. The primorial exceeds $x+1$ eventually by the prime number theorem. The relative error is $O(R(x)^{-7})$ because the cap is fixed and $T\log T$ dominates $T$. The Mertens estimate with logarithmic remainder gives $e^{-\gamma}T+O(R(x)^{-5})$ after normalization. Both profiles have this value to the same accuracy by their factorial bounds.

The first strike at $q$ acts on an interval of length $x/q$. Let $v=R(x)/\log q$. One has
$$
 R(x/q)=R(x)-\log q,\qquad
 \frac{R(x)}{qR(x/q)}=\frac{v}{q(v-1)},\qquad
 1\le v-1\le T-1\le\log R(x/q)\quad(2\le v\le T).
$$
Indeed $R(x/q)\ge R(x)/2$ and $\log2<1$. Also $x/q\ge e^{-b/2}\sqrt x$. This proves that the child at parameter $v-1$ is in the required domain and still diverges. A first strike exchanges the roles of the upper and lower inequalities because its count is subtracted. The two main integrals give the delay equations for $U,L$ with the unchanged measure $dv/v$.

For completeness let $\eta=1/100$ and induct with one-sided errors $K w(s)/R(x)^{1+\eta}$. On $v\ge3$ the propagated allowance divided by $K/R(x)^{1+\eta}$ is at most
$$
 (3/2)^\eta\int_{\max(2,s-1)}^\infty w(t)\frac{t+1}{t^2}\,dt
    +O(R(x)^{-5}).
$$
The extra factor comes from $R(x)/R(x/q)$. All three prime sums use the logarithmic remainder in (S1) and partial summation on the same variable $v$. The inserted smooth factor has bounded variation on $v\ge3$, and a cut at three contributes just a bounded jump. The supremum plus variation of the remaining factors is $O(1+T^2)$. The strong prime remainder rather than merely the qualitative prime number theorem is used here.

To recheck the integral put $a=\max(2,s-1)$. Divided by $w(s)$ it is $e/a$ for $a\ge3$ and $e^{a-2}(\log(3/a)+1/a)$ on $[2,3]$. The latter derivative has sign $\log(3/a)-1/a^2$, nonincreasing there and negative by $13/5$. At its maximum the expression is at most $(11/6)(90/169)<49/50$ using $e^{3/5}<11/6$. The endpoints obey the bound as well. Since $(3/2)^\eta(49/50)<99/100$ and $w(s)\ge1/R(x)$, the remaining errors are absorbed for sufficiently large $x$. First fix a threshold where the short-range upper estimate holds, then a larger threshold beyond which every child exceeds the first. A finite increase in $K$ covers the intermediate lengths. Induction on $\lfloor x\rfloor$ closes because each $x/q\le x/2$.

Finally take $z=6\sqrt x+1$. Then $2<s<3$ eventually since $b>2\log6$. The lower profile is $2\log(s-1)$ and the preceding error is $o(1/\ell)$ on this scale. Consequently
$$
 S(x,z)\ge(4b-8\log6-o(1))\frac{x}{\ell^2},\qquad
 4b-8\log6>.065924246175>1/16 .
$$
Extension of the list to all primes below this $z$ proves the assertion for inclusive cutoffs and arbitrary omissions. Omissions would **not** be justified in the upper estimate. Consecutive runs of $\lceil p^2/36\rceil$ integers now prove the corresponding upper bound for gaps between primorial units at all sufficiently large $p$.

For [CELL.COR001](../Chapters/Cells.md#CELL.COR001) the exact parameter interval has length $H/D$ in a progression of step $D$. If $Y=(36H)^{1/(j+2)}$ and $D\le Y^j$, then $Y\le6\sqrt{H/D}$. All earlier tested primes are coprime to this step. Complete the omitted tests in the parameter, including at the new primes dividing $D$, and use the real length throughout. This bypasses rounding at small primes and holds also for $j=0$.

## Earlier candidates and the scope of the comparison

The signed cancellation works even on the empty initial wheel. In that case $c(t)=1/2-\{t\}$ and all widths are one. For the untapered square at $y=(2/3)\sqrt x$ the upper saving is $4(c_0+\log(2/3)-2A_0^2/9)>41/25$, where $A_0=\prod_p(1+p^{-2})$. For the linear taper at $y=(4/3)\sqrt x$ it is $4(c_0+\log(4/3)-1/2-2A_0^2/9)>2.4228880$. In the second calculation unavailable products below $y$ for a cutoff at least $\sqrt x$ are just primes. Their removal changes each $G_i$ by $O(1/\log x)$ and the unnormalized vector of $A_d$ by $O(y/\log x)$ in absolute sum, since each prime $p$ contributes only at $1,p$ with combined weight at most $(1+p)/(p-1)$. Both earlier proposals are consistent with the shifted argument.

For the wheel $210$, the prefix range from $-318$ to $270$ gives a width at most five. With $k=7/8$, $y=k\sqrt x$ and no narrower-band savings, the same computation gives $4(c_{210}+\log k-1/2-5 k^2 A_{210}^2/8)>6.0067$ where $A_{210}=\prod_{p\nmid210}(1+p^{-2})$. The wheel through thirteen and the 512 widths give the stronger result above. No optimum over wheels, weights or signed groupings is claimed. Neither proof gives a result on intervals of length $2p$, or a strict variance excess at the fully prescribed twin origin.
