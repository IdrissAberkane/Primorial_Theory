# Chapter 25 · LandauWindows

**14 December 2026.** The [Lean unit](Checked/LandauWindows.lean) checks twenty declarations for [Chapter 25, Part III](../Chapters/CH25.md). Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, uses the bundled Std library. From this directory run `lean -DwarningAsError=true Checked/LandauWindows.lean`. Each declaration also checks independently after `import Std`.

| Declaration | Checked scope |
|---|---|
| `squareGap` | For natural $m$, the count $(m+1)^2-m^2-1$ of integers strictly between consecutive squares equals $2m$. |
| `gapSum` | The sum of the lengths $2m$ for $1\le m\le M$ is $M(M+1)$, including the empty sum at $M=0$. |
| `quadraticRange` | For natural $H\ge2$ and $H\le n<2H$, one has $2H<n^2+1\le(2H)^2$. |
| `rootsThirteen` | Among $0,\ldots,12$, only 5 and 8 solve $n^2+1\equiv0\pmod{13}$. |
| `splitFactor` | For integral $q$, $(q-2)q=(q-1)^2-1$. Dividing by $(q-1)^2$ gives the split-prime correction for $q>2$. |
| `fixedTwo` | For every natural $n$, $2$ divides $n^2+n+2$. Primality at the exceptional value $n=0$ is consistent with the fixed divisor. |
| `secondDifference` | For $f(x)=ax^2+bx+c$ with integral coefficients and integer $n$, one has $f(n+2)-2f(n+1)+f(n)=2a$. |
| `sieveHalf` | At $t=2$, the rational expression $1-1/(2(t-1)^2)$ equals $1/2$. |
| `quadraticAtTen` | On $10\le n<20$, the kernel verifies that $\gcd(n^2+1,9699690)=1$ precisely for $10,14,16$. The modulus is the product of primes through 20. |
| `clippedJump` | On natural inputs, the drop from $h$ to the truncated difference $h-a$ is $\min(h,a)$. |
| `squarePhase` | For $0\le m<210$ and $1\le t\le14$, the kernel counts 652 pairs passing $\gcd(m^2+t,210)=1$ and 672 passing $\gcd(m+t,210)=1$. This verifies the two totals independently of a histogram. |
| `squareAtFortyThree` | At $n=1114142713427317$ and $P=13082761331670030$, the kernel verifies that the offsets $1\le j\le86$ with $\gcd(n^2+j,P)=1$ are exactly 54 and 58. This is a translated square-start test with cutoff 43. |
| `cappedLoss` | For natural numbers $x\le b$ the pointwise bound $x^2\le b x$ follows by multiplying by $x$. Its use in a conditional expectation is a separate argument. |
| `abelKernel` | For rational $r$ and natural $k$, $(r-r^2)r^k=r^{k+1}-r^{k+2}$. The finite algebraic identity also holds at $r=0$ and $r=1$. |
| `tentBound` | For $0\le j\le H$ in the natural numbers, $2H\le2(2H-j)$. This checks the pointwise lower bound on the central interval. |
| `shiftedGap` | For natural numbers $a=b+k$, the difference of the lengths $2a-2b$ equals $2k$. Bounding the contribution of the displaced positions requires the window argument in the manuscript. |
| `monicCubic` | With integral coefficients, set $f(x)=ax^3+bx^2+cx+d$ and $g(X)=X^3+bX^2+acX+a^2d$. Then $g(ax)=a^2f(x)$. A bijective substitution modulo a prime additionally requires that $a$ be invertible. |
| `oddsFactor` | For rational $p\ne1$, the factor $(1-p)(1+p/(1-p))$ equals $1$. |
| `clippedConstant` | In rational arithmetic, $((1/3)(1/2)-1/9)/(1/2)^2=2/9$. |
| `firstSite` | For integers $n,k,i$, the same value $(n+k)^2+1$ occurs at offset $k-i$ from the shifted origin $n+i$. The identity permits negative offsets. |

**Partial formal coverage.** The manuscript supplies the prime interpretations, the general root-counting and fixed-divisor arguments, the analytic estimates, the translation law and its probabilistic consequences. The finite computations concern the displayed inputs only.

**SHA-256** `1ca912a5e2f1ce5a4ef43d4fe8a952627488792fb2a1d5bf111107ce08be9e98`

## Compiler report

```text
'Primorial.LandauWindows.squareGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.gapSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.quadraticRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.rootsThirteen' does not depend on any axioms
'Primorial.LandauWindows.splitFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.fixedTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.secondDifference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.sieveHalf' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.quadraticAtTen' does not depend on any axioms
'Primorial.LandauWindows.clippedJump' depends on axioms: [propext, Quot.sound]
'Primorial.LandauWindows.squarePhase' does not depend on any axioms
'Primorial.LandauWindows.squareAtFortyThree' does not depend on any axioms
'Primorial.LandauWindows.cappedLoss' depends on axioms: [propext]
'Primorial.LandauWindows.abelKernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.tentBound' depends on axioms: [propext, Quot.sound]
'Primorial.LandauWindows.shiftedGap' depends on axioms: [propext, Quot.sound]
'Primorial.LandauWindows.monicCubic' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.oddsFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.clippedConstant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LandauWindows.firstSite' depends on axioms: [propext, Classical.choice, Quot.sound]
```
