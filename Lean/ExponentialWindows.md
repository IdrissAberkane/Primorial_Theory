# Chapter 25 · ExponentialWindows

**14 December 2026.** The [Lean unit](Checked/ExponentialWindows.lean) checks twenty-four declarations for [Chapter 25, Part IV](../Chapters/CH25.md). Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, uses the bundled Std library. From this directory run `lean -DwarningAsError=true Checked/ExponentialWindows.lean`. Each declaration also checks independently after `import Std`.

| Declaration | Checked scope |
|---|---|
| `coverPeriod` | Each $n$ from 0 to 23 belongs to at least one of the classes $1\bmod 2$, $0\bmod 4$, $2\bmod 3$, $6\bmod 12$, $6\bmod 8$, $10\bmod 24$. |
| `coverLocal` | For the six classes $r\bmod m$ in that order, with respective divisors $q=3,5,7,13,17,241$, the kernel verifies $m\mid24$, $2^m\equiv1\pmod{q}$ and $271129\cdot2^r+1\equiv0\pmod{q}$. |
| `coefficientClass` | The progression modulus $M=2\cdot3\cdot5\cdot7\cdot13\cdot17\cdot241$ equals $11184810$, and $\gcd(271129,M)=1$. |
| `coefficientTrial` | The inequalities $520^2<271129<521^2$ hold. Every divisor candidate from 2 through 520 leaves a nonzero remainder. |
| `prothRange` | For natural numbers $0<k<z$, one has $z<kz+1<z^2$. The inequality applies to each odd coefficient when $z=2^n$. |
| `prothFour` | At $z=16$, precisely $k=1,7,15$ among the positive odd coefficients below 16 give $\gcd(16k+1,30030)=1$. |
| `squareStep` | For natural $n$, the upper boundary $(2^n)^2$ of one window equals the lower boundary $2^{2n}$ of the window at exponent $2n$. |
| `pierpontTen` | For $1\le a\le5$, $1\le b\le3$, filtering on $10<2^a3^b<100$ yields $2^a3^b+1=19,55,13,37,25,73,49,97$ in lexicographic order of $(a,b)$. The list includes composite values. |
| `oddCube` | For integral $x$, the factorization $x^3+1=(x+1)(x^2-x+1)$ gives the obstruction when both exponents are multiples of three. |
| `orderCollision` | For natural $a,h,d$ with $\gcd(d,2^a)=1$, divisibility of $2^{a+h}-2^a$ by $d$ implies $d\mid 2^h-1$. |
| `pairRatio` | For rational $q\ne1$, the normalized factor for two distinct residues satisfies $(q-2)q/(q-1)^2=1-1/(q-1)^2$. |
| `collisionFactor` | For rational $q\ne2$, the multiplier for merging two residues is $(q-1)/(q-2)=1+1/(q-2)$. |
| `momentBound` | For rationals $x,y,h$ with $h>0$, if $ht^2-2xt+y\ge0$ for every rational $t$, then $x^2\le hy$. The proof evaluates the quadratic at $x/h$. |
| `cartesianRatio` | For rationals $x,y$ with $y\ne0$ and natural $k$, the Cartesian power identity is $(x/y)^k y^k=x^k$. |
| `menuResidues` | The offsets $(0,2,6)$ occupy $1,2,3,3,3,3$ distinct classes modulo $2,3,5,7,11,13$ respectively. |
| `interiorSandwich` | If the total count $A$ splits into consecutive occurrences $C$ and spoiled occurrences $S$, with $S\le U$, then $\max(0,A-U)\le C\le A$. All counts are natural. |
| `freeShiftMean` | Summing the number of occupied classes over all $5^3$ ordered triples modulo 5, including repetitions, gives $5(5^3-4^3)=305$. The mean is $305/125$. |
| `tripleAtThirteen` | Among $14\le n\le163$, exactly $17,41,101,107$ satisfy $\gcd(n(n+2)(n+6),30030)=1$. |
| `lateVariance` | For rational $u,v,a$ with $u>0$, the bound $v\le u+au^2$ gives $v/u^2\le1/u+a$. This step needs no lower bound on $v$. |
| `projectionGap` | For rational $y,w,c$, if the cross moment $c$ equals $w$, then $y-2c+w=y-w$. The projection identity $c=w$ is a hypothesis. |
| `gridShell` | For natural $j\ge3$, one has $(j+1)^2<2j^2$. |
| `singleStrike` | For rational $s,r$ with $s<1$ and $rs\ge0$, induction on natural $N$ proves $(1-s)^N(1+Nrs/(1-s))\le (1-s+rs)^N$. This retains the terms of degrees zero and one in $rs$. |
| `hitOdds` | For rational $q,N$ with $q\ne0$ and $q\ne N$, one has $(1-N/q)(1/(q-N))=1/q$. |
| `tripleVoid` | Rational arithmetic gives $270/30030=9/1001$ and $150(64/3003)=3200/1001$. The check reduces the void fraction and the mean from the supplied counts. |

**Partial formal coverage.** The manuscript extends the period check to all exponents, invokes the trial-division criterion and Dirichlet’s theorem, and interprets the finite sieve counts. The bounds for sums over orders, the probabilistic hypotheses for the moment estimate and the conclusions about repeated windows require separate arguments.

**SHA-256** `e06966f287cecbf693ac3bd167ffafaa0a93333c3a87b27752d193a7c1605260`

## Compiler report

```text
'Primorial.ExponentialWindows.coverPeriod' does not depend on any axioms
'Primorial.ExponentialWindows.coverLocal' does not depend on any axioms
'Primorial.ExponentialWindows.coefficientClass' does not depend on any axioms
'Primorial.ExponentialWindows.coefficientTrial' does not depend on any axioms
'Primorial.ExponentialWindows.prothRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.prothFour' does not depend on any axioms
'Primorial.ExponentialWindows.squareStep' depends on axioms: [propext]
'Primorial.ExponentialWindows.pierpontTen' does not depend on any axioms
'Primorial.ExponentialWindows.oddCube' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.orderCollision' depends on axioms: [propext, Quot.sound]
'Primorial.ExponentialWindows.pairRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.collisionFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.momentBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.cartesianRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.menuResidues' does not depend on any axioms
'Primorial.ExponentialWindows.interiorSandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.freeShiftMean' does not depend on any axioms
'Primorial.ExponentialWindows.tripleAtThirteen' does not depend on any axioms
'Primorial.ExponentialWindows.lateVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.projectionGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.gridShell' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.singleStrike' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.hitOdds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExponentialWindows.tripleVoid' depends on axioms: [propext, Classical.choice, Quot.sound]
```
