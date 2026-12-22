# Structured families · Working audit

[Crosswalk rows 20–44](crosswalk.tsv#L20-L44) split six source families into 25 experiments. The source tables are [NEG 2516–2524](../../NextVersion/Negentropy_Tariffs.tex#L2516-L2524), [NEG 2616–2620](../../NextVersion/Negentropy_Tariffs.tex#L2616-L2620) and [MIX 1443–1488](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1443-L1488). The last table gives six consecutive blocks beginning at 1443, 1451, 1459, 1467, 1475 and 1483. Chart names below refer to the [index](../../NextVersion/chart-index.tsv). Numbers abbreviate ch25 entries in the [prime charts](../Charts/CH25.md).

## What the Demon can change

For $m$ distinct sites in $W_p=[p+1,p^2)$, [TARIFF.THM005](../Chapters/Tariffs.md#TARIFF.THM005) charges $J$ for marking every occupied nonzero class at every prime through $p$. Each missing reading costs either a zero or a collision. Charging the prime divisors of sites and pair differences gives $0\le m\pi(p)-J\le m(m+1)\log_2 p$. Under the weaker demand of one hit per site, a single mark clears all odd sites. MIX 904–911 conflates these demands. Multiplying $J$ by a log period (MIX 1519–1522) supplies no bound on interval discrepancy.

The actual prime test fixes **zero** as the forbidden output residue. FINOGA asks which permutations preserve the joint law, what survives a projection, and which symmetries remain after fixing a phase. A common shift gives independent prime coordinates under CRT. Sites using one coordinate share its strike. When a coefficient is fixed, exponent periods can overlap. A translated void price $I=-\log_2\Pr(\text{void})$ is in bits. Primality certification uses the physical address.

Use [TARIFF.PROP002 and THM007](../Chapters/Tariffs.md#TARIFF.PROP002) for the shapes. Write $Y=2^n$ with $n=\lceil\log_2p\rceil$, $\alpha=p/(2Y)$, $x=Y/(2p)$ for odd $p$, $D=p^2/\log p$, $f(t)=t-t^2/2$, $d=2V_1(p)$ and $H'=\lceil\log_2(p\#/2)\rceil$. For the last two signs put $c=e^{-\gamma}/\log 2$.

| Key | Strongest chart or companion | What the stated experiment gives |
|---|---|---|
| slice-sierpinski | foot-sierpinski, all-axis-cover, sign-endpoints | Positive odd $k$ at fixed $n$. $m=\alpha p+O(1)$ and $J\sim f(\alpha)D$. |
| all-sierpinski | whole-sierpinski | Factor the exact power of two out of $N-1$. All odd sites occur, hence eventually $J=\sum_{q\le p}(q-1)\sim D/2$. |
| affine-sierpinski | slice-plus, linear-affine, sign-label, sign-prime, sign-floor, sign-hidden, sign-peak, sign-loss, sign-band | Shift $j$ in $k=2j+1$. A void loses $md$, forces $B_*\ge md/(2H')$ and costs $I\gg\sqrt p$. |
| period-sierpinski | sierpinski, 112–116 | On the specified six primes, 48 of 2,211,840 unit coefficients cover all 24 slots. All six are needed. |
| erase-sierpinski | one-axis-cover | One mark $1\bmod2$ for a nonempty set. |
| slice-proth | foot-proth, all-axis-cover, sign-endpoints | The same plus slice already satisfies $k<Y$. $J\sim f(\alpha)D$. |
| all-proth | whole-proth, sign-proth, sign-edge | $m=p(x+1/(2x))+O(\sqrt p)$ and $J\sim C(x)D$ by the uncovered lengths in THM007. |
| proth-row | proth, linear-proth, 118–119, 121–122 | All $z/2$ odd coefficients below $z=2^n$, cutoff $z$. $\mu=zV_1(z)$, variance divided by $\mu$ tends to $1-e^{-\gamma}$, $I\gg\sqrt z$. |
| erase-proth | one-axis-cover | One parity mark, including for the union of exponents. |
| slice-riesel | foot-riesel, all-axis-cover, sign-endpoints | The minus slice has $m=\alpha p+O(1)$ and $J\sim f(\alpha)D$. Its endpoints may differ. |
| all-riesel | whole-riesel | Factor $N+1$ instead. All odd sites occur, $J\sim D/2$. |
| affine-riesel | slice-minus, linear-affine, sign-label, sign-prime, sign-floor, sign-hidden, sign-peak, sign-loss, sign-band | The same one-class bound with the actual minus length $m$. |
| period-riesel | riesel, 112–113, 115–117 | Reflect the unit coefficient class by $k\mapsto-k$. Both signs cost $\log_2 46080$ bits each. |
| erase-riesel | one-axis-cover | One parity mark on a nonempty set. |
| foot-pierpont | foot-pierpont, all-axis-cover | Include both exponent axes. $m\sim3\log^2p/(2\log2\log3)$ and $J\sim mp/\log p$. |
| pier-add | pierpont, 124, 131, 133, 140–143, 146–149 | Interior $X<2^a3^b<X^2$, $a,b>0$. Additive shift zero at 2 and 3. $S/\mu\to W$ almost surely and $\mathbb E(S-\mu W)^2\sim\mu$. |
| pier-other | 132, 134–135 | At $X=10$ the exponent mean is 5, additive mean $192/35$. On $a=0$ only 2 can be prime. On $b=0$ inspect Fermat candidates. |
| pier-thin | 130, 144–145 | Interior $X<2^a3^b<2X$. Mixed Poisson limit of parameter $3e^{-\gamma}W/\log3$. Disjoint bands have independent limiting counts conditional on $W$. |
| erase-pierpont | pierpont-erase | Two marks $1\bmod2$ and $1\bmod3$ for the full shape at odd $p$. The odd-only chart applies to the interior. |
| foot-cullen | foot-cullen, all-axis-cover | $m\sim\log p/\log2$, $J\sim p/\log2$. |
| output-cullen | cullen, output-even, thin-joint, thin-full, thin-sharp, thin-physical, label-event, label-table, label-full, label-void | $z<n2^n+1\le z^2$, one common additive shift. Even shifts give a Poisson limit of mean $2c$. Odd shifts clear the row. |
| erase-cullen | one-axis-cover | One parity mark whenever nonempty. |
| foot-woodall | foot-woodall, all-axis-cover | $m\sim\log p/\log2$, $J\sim p/\log2$. |
| output-woodall | woodall, output-even, thin-joint, thin-full, thin-sharp, thin-physical, label-event, label-table, label-full, label-void | $z<n2^n-1\le z^2$. As for Cullen, mean tends to $c$ and the void probability tends to $(1+e^{-2c})/2$. |
| erase-woodall | one-axis-cover | One parity mark whenever nonempty. |

## Proof and endpoint checks

**Odd coefficients.** NEG 1940–2066 uses a slice inside the full family. MIX 916–978 fixes the exponent throughout. MIX 916–928 predicts at least seven odd coefficients at $p=17$, where the plus and minus counts are four and five. The per-prime conclusion at MIX 953–970 survives. For $p\ge5$, $Y\le2(p-1)$ gives
$$
m_+=\left\lceil\frac{(p^2-1)/Y-1}{2}\right\rceil\ge\lfloor p/4\rfloor .
$$
Only $p=Y-1$ loses the first minus coefficient, giving $m_-=Y/2-2\ge\lfloor p/4\rfloor$. The invertible step $2Y$ thus gives at least $\min(q-1,\lfloor p/4\rfloor-1)$ nonzero readings at odd $q$. Use the prime number theorem on $(p/2,p]$ for the sum. In MIX 943–949 a lower bound inside the subtracted integral points the wrong way.

[The affine price](../Chapters/Sieve.md#SIEVE.COR002) and [full-row variance](../Inserts/CH25.THM008.md) use a common coefficient-index translation. The [six-prime test](../../Chapters/CH25.md#L1828-L1921) and [exact enumeration](../Inserts/CH25.PROP011.md) instead sample units modulo $2\cdot3\cdot5\cdot7\cdot13\cdot17\cdot241$. Take $k>241$ for proper divisors. Once a covering class is selected, exponent failure is certain.

**Pierpont.** NEG 2067–2122 and MIX 980–1003 concern footprints. For the weaker cover at $p\ge5$, $Y+1$ and $2Y+1$ lie inside the window and differ by a power of two. No odd prime can cover both. Taking $b=\lfloor\log_3p\rfloor+1$ gives an even site $3^b+1\le3p+1<p^2$. At $p=3$ use $4,5,7$. At $p=2$ only 3 remains.

For [the two translations](../../Chapters/CH25.md#L1981-L2056), keep the shell inequalities on the product before adding one. In the [thick shell](../../Chapters/CH25.md#L2208-L2303), $\mu\sim9e^{-\gamma}\log X/(2\log2\log3)$ and the limiting void probability $\Pr(W=0)$ remains unknown. See [residual and thin laws](../Inserts/CH25.THM009.md). Through $y=\exp((\log X)^\beta)$, the [typical conditional price](../Inserts/CH25.THM010.md) divided by $\mu$ tends almost surely to $W/\log2$ for $1/3<\beta<1$. The [uniform estimate](../../Chapters/CH25.md#L2304) uses $1/2<\beta<1$ and the actual prefix count.

**Cullen and Woodall.** Two consecutive indices differ in output by $(n+2)2^n$. The witnesses in NEG 2123–2218 give only a lower bound at 2212. MIX 1005–1027 needs $2s=-1$ in the minus case at 1015, still forcing $n\equiv-2$. [TARIFF.THM009](../Chapters/Tariffs.md#TARIFF.THM009) treats each sign separately. At cutoff 5 the output test includes the Cullen value 25, which the footprint window excludes.

## Independent review of the structured family extensions

**Session 092 update.** The three proposals below are kept as the original review record. The [sign comparison and enclosed minimum](../Chapters/Signs.md) and [joint shifted law](../Chapters/Thinning.md) now give checked arguments, with stronger conclusions. See [the conditional calculation](ConditionalSlice.md) and [the joint calculation](SparseSigns.md) for additional derivations. Session 093 checked the additional limits in both notes. See [the signed pair calculation](../Chapters/Labels.md) for what remains visible on a single label. The questions at the physical origin remain open.

### Exchange the two signs on a fixed slice

Let $J_\pm=\{j\ge0:p<(2j+1)Y\pm1<p^2\}$ with $p\ge5$ and $[a,b]=J_+\cap J_-$ on the integer grid. The only possible extra sites are plus at $a-1=0$ for $p=Y-1$, or minus at $b+1=Y/8$ for $p=Y/2+1$. Indeed the upper difference needs an odd coefficient with $kY=p^2-1$. Of $p-1,p+1$ one has 2-adic valuation one, so the other must have valuation $n-1$. In $Y/2<p<Y$ this leaves $p=Y/2+1$. The endpoint $p=Y-1$ has total valuation $n+1$.

On any menu $Q$ of odd primes through $p$, put $M=\prod_{q\in Q}q$, $F_\pm(t)=\mathbf1_{\gcd((2t+1)Y\pm1,M)=1}$ and $C_\pm(u)=\sum_{j\in J_\pm}F_\pm(j+u)$. Let $\rho u=-1-a-b-u$ and sample $u$ uniformly modulo $M$. Compare
$$
 ((u,C_+(u)),(\rho u,C_-(u)))
$$
with its swap. Reindexing by $\rho$ and reversing the common interval pairs all its sites by $F_+(t)=F_-(-1-t)$. Without extras the labelled pair is exchangeable. With one extra, the two deterministic records over each first label agree precisely when both reflected endpoint tests fail. The total variation distance is then
$$
 \eta=2d_Q-H,\qquad d_Q=\prod_{q\in Q}(1-1/q),\qquad
 H=d_Q\prod_{\substack{q\in Q\\ q\nmid\delta}}\frac{q-2}{q-1},
 \qquad \delta=Y(b-a+2)-1 .
$$
Indeed the two endpoint values at $a-1,b+1$ with signs plus and minus differ by $2\delta$. Their strikes coincide exactly when $q\mid\delta$. Adding a fresh $q$ lowers $\eta$ by $\eta/q$ in that case and $2(d_Q-H)/q$ otherwise. Relative to $d_Q$ the defect can only increase. With all odd primes through $p$, $\eta\sim2d_Q$ along any unbounded sequence of exceptional endpoints. Primes above $\log^2p$ dividing $\delta=O(p^2)$ have reciprocal sum $o(1)$, while the reciprocal sum over all primes from $\log^2p$ through $p$ diverges.

Hiding the labels can reduce the distance. At $p=5$ the common index is 0 and the extra minus site is 1. The count pairs $(1,1),(0,1),(0,2),(1,0)$ occur $6,4,3,2$ times in 15 shifts. The distance falls from $8/15$ to $1/3$. At physical zero, 9 fails and 7 and 23 pass. Conversely $p=23$ gives exact exchange under translation but physical counts two and three.

### A joint output law for the two sparse signs

Use the **same** shift for Cullen and Woodall. The proposed limit conditional on even parity consists of two independent Poisson counts of mean $2c$. Without conditioning, the shared odd branch gives a joint void limit $(1+e^{-4c})/2$ and limiting covariance $c^2$.

For mixed factorial orders $k,l$, choose independent tuples from the two strings, distinct within each sign. Repeated indices across signs are allowed. Set $h=k+l$ and let $H$ be the shorter length. In THM009 use all $h$ outputs for $\nu_q$. The conditional factorial moment is the product of the two falling factorials of row lengths, the odd-prime density to power $h$ and the expected normalized product $G(2,z)$.

For $y=\sqrt{\log H}$, a uniform index modulo $P=\operatorname{lcm}_{2<q\le y}q(q-1)$ has uniform independent output readings for either sign by peeling the largest prime. Replacing independent period samples costs $O_h(P/H+1/H)$ in total variation, negligible against $G(2,y)\ll_h(\log y)^h$. For $q\le H$, the same-sign collision bound with replacement is $O(1/q)$ including the diagonal. It bounds the squared norms of both residue histograms, hence their cross collision by Cauchy–Schwarz. Above $H$ every cross difference is nonzero since successive $n2^n$ differ by at least six. Its log size is $O(H)$.

The tail estimate of THM009 now uses $h$ in place of $k$ and $A=(\log H)^{h+2}$. The mean errors up to $A$, from $A$ to $H$ and above $H$ are respectively $O_h((\log y)^h/y)$ after the small primes, $O_h((\log H)^h/A)$ and $O_h(1/\log H)$. Thus the predicted mixed factorial moments tend to $(2c)^h$. Higher moments ensure tightness and uniform integrability of each fixed power. For any subsequential limit $(U,V)$ the nonnegative binomial expansions give $\mathbb E(1+s)^U(1+t)^V=e^{2c(s+t)}$ for $s,t\ge0$, identifying the law.

### Narrower bounds on the full Proth coefficient

In THM007 write $J_0(x)=\int_x^1\operatorname{length}(I(s,x))\,ds$. A proposed enclosure is
$$
 1/2-J_0(x)/2\le C(x)\le 1/2-J_0(x)/16 .
$$
For positive width $\ell\le s/2$, choose $K\ge2$ with $\ell/2\le s/2^K\le\ell$. The final segment of length $s/2^K-x/4^K$ misses the first $K$ unions. Later ones cost at most $x/2^{K+1}$, leaving at least $\ell/8$. Integrating gives the enclosure. The integral is $(1-1/(2x))^2$ up to $(\sqrt5-1)/2$. Subtract $(1-1/x+x)^2/2$ from this expression until $1/\sqrt2$, then use $(1-x)^2/2$. Differentiation puts its maximum at $2x^3(1+x)=1$, giving a uniform lower bound about $0.47568$ and a strict upper bound below $1/2$ for interior $x$.

**Independent check.** With $u=1-r/s$ and $A=x/s$ as in [SIGN.THM004](../Chapters/Signs.md#SIGN.THM004), put $L=\ell/s$ and choose $B=2^{-K}\le1/4$ with $L/2\le B\le L$. Through $[0,B]$ the level $K$ and later strips cover at most $AB^2(1+\sum_{j\ge1}2^{j-1}4^{-j})\le3B^2/2$. Earlier levels miss the interior. This leaves at least $5B/8\ge5L/16$, giving the stronger $C(x)\le 1/2-5J_0(x)/32$. The middle formula for $J_0$ has derivative $(1/2-x^3-x^4)/x^3$ and the outside pieces are respectively increasing and decreasing. The derivative vanishes once in the middle interval. The certified enclosure of the minimum in the book is stronger than the lower estimate from $J_0$ alone.

## Local checks

Direct enumeration covered 95 primes from 5 through 509 and 9,310 sign and prime-axis comparisons. The exceptional windows were $5,7,17,31,127,257$. At $p=17$ the full Proth union had 18 sites and 50 readings. The six-prime enumeration found 48 complete covers among 55,296 active class choices. All shifts were checked for the sign swap at $5,7,11,13,17$. At the same cutoffs mixed factorial orders $k,l\in\{1,2\}$ agreed with direct enumeration of even output shifts. The corresponding joint void fractions were $0,3/35,4/55,19/1001,8291/255255$. These are finite checks only.
