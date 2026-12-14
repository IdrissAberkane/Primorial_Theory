# Chapter 26 · HarmonicWindow

**14 December 2026.** The [Lean unit](Checked/HarmonicWindow.lean) checks 39 declarations for [Chapter 26, Sections IV–V](../Chapters/CH26.md#harmonic-window). Each declaration also compiled separately after importing Std. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Run `lean -DwarningAsError=true Checked/HarmonicWindow.lean` from this directory.

## IV · The harmonic half-window

| Record | Declaration | Checked scope |
|---|---|---|
| LEM005 | `cellDensity` | For rational $\tau>0$, a weight $w/R$ factors as $(\tau/R)(w/\tau)$. The application takes $w=1/d$ and $R>0$. |
| | `cellEndpoints` | Clipping $x-a$ to $[0,w]$ gives zero at $a$ and $w$ at $a+w$ for all rational $w\ge0$. |
| PROP005 | `partitionCells` | Splitting any finite list of rational weights by a Boolean label partitions the sum exactly, even with a partly used last cell. |
| | `gapTwelve` | Among the first five labels only 5 fails to divide 12. The unoccupied length is $1/5$, and $H_4/(7/3)=25/28$. |
| LEM006 | `exchangeOrder` | For natural numbers the cleared comparison $(s+1)p<(p+1)s$ implies $p<s$. |
| | `trainBound` | Induction on $j$ gives $\sum_{i=1}^{j}q^i<2q^j$ for $q\ge2$. |
| | `coveredPower` | If $p<2q^{a+1}$, $q>0$ and $q^b$ divides a positive $d\le p/2$, then $b\le a$. |
| LEM007 | `upperExchange` | With $x=q^{a-l+1}$ and $u=q^l$, the cleared inequality implies $xu+r<(r+1)u$ and $x<r+1$. |
| | `primeBudget` | Natural $r<2p$ gives $r(r+1)<(2p)^2$. |
| | `entranceCut` | The rational bounds $(8/3)^2>7$, $(8/3)^5>100$, $5/2<42/16$ and $1/5<7/16$ support the comparison at five. |
| THM007 | `halfMass` | From $2RM=\tau$ and $R>0$ deduce $M=\tau/(2R)$. |
| | `halfThreshold` | For positive rational $R,E$, the test $1/(2E)<\tau/(2R)$ is equivalent to $R<E\tau$. |
| | `secondCell` | For $2<\tau<3$, the fraction $\tau-2$ is strictly between zero and one. The first cell and that fraction of the second yield $\tau/(2R)$ at $R=39/10$. |
| COR004 | `firstGap` | Assume every missing integer has an obstructing power $q^{a_q+1}$ and all such powers are at least $m$. Every positive integer below $m$ then divides $n$. The eligible bases form an arbitrary predicate. |
| | `gap10080` | The first ten positive integers divide 10080, and 11 does not. |

## V · The Dickman comparison and the side of approach

| Record | Declaration | Checked scope |
|---|---|---|
| PROP006 | `couplingBounds` | For $q\ge2$, $b=1/(q-1)>0$ and $1/(q+1)\le a\le1/q$, one has $0\le b-a$ and $(q^2-1)(b-a)\le2$. |
| | `couplingExcess` | If $0\le z<1$, $y\le1$ and $x(1-z)=y-z$, then $x\le y$. This bounds a truncated geometric tail with $z=q^{-a_q-1}$ and $y=q^{-j}$ for $j\le a_q+1$. |
| | `binaryFive` | The six binary weights sum to 63. Positive exponents carry 31, the weighted excess beyond one is 26, and the weighted distance to the constant Bernoulli value 1 is 58. |
| LEM008 | `harmonicOffset` | For $x\le l\le h\le x+1$ and $0\le u\le1$, the interpolation $l+u(h-l)$ belongs to $[x,x+1]$. |
| | `scaleChange` | For $\tau,L>0$, the scaled difference $\tau(y/\tau-x/L)$ equals $y-x+(L-\tau)x/L$. |
| THM008 | `switchCost` | When $\delta=0$ the switch costs zero. For $\delta\ge1$ its numerator $1+\delta l$ is bounded above by $(1+l)\delta$. |
| | `suffixFloor` | For a list of pairs $(a_i,b_i)$ with $0\le a_i\le b_i$, induction gives $0\le\prod_i a_i\le\prod_i b_i$. |
| | `scaleCDF` | The assumptions $a\ge1$ and $tf\le1$ imply $(at-t)f\le a-1$. |
| COR005 | `roundedLog` | If $1\le k\le x<k+1$, then $x/2\le k\le x$. The logarithmic comparison follows in the text. |
| | `varianceComplement` | Errors of at most $a$ for $G$ relative to $H$ and $b$ for $v$ relative to $1-H$ give error at most $a+b$ for $G+v$ relative to one. |
| THM009 | `overlapMass` | For $c>0$, $c\min(1,f/c)=\min(c,f)$. |
| | `overlapControl` | If $f\le c$, then $0\le f-\min(d,f)\le\max(0,c-d)$. |
| | `overlapLoss` | At any $0<f<c$ the difference $fc-f^2$ is positive. |
| LEM009 | `twoSquares` | For positive rational $x$, $(1-x)^2>1-2x$. |
| | `nextPrime` | If $r+1\le2p$, then $2pr\le(r+1)(2p-1)$. |
| LEM010 | `labelRescale` | For a product $u$ of primes removed by inclusion and exclusion, the weight $1/(udM)$ equals $(1/u)(1/(dM))$. |
| | `harmonicCenter` | If $l<z<l+w$ and $0\le u\le1$, then $-w<(l+uw)-z<w$. Here $l=H_{m-1}$, $w=1/m$ and the analytic estimate puts $z=\gamma+\log m$ strictly between the endpoints. |
| THM010 | `smoothDifference` | On successive breakpoints $u<v$ the difference $(v^2-u^2)/2-H(v-u)$ equals $(v-u)((u+v)/2-H)$ and is negative when the midpoint lies below $H$. |
| | `kernelBound` | For $0\le x,y\le A$, the difference $x-y$ lies in $[-A,A]$. The two terms in the integration by parts formula take these roles with $A=\gamma^2/2$. |
| COR006 | `centeredGap` | The linear term with coefficient $d$ cancels in $(dt-u-z)-t(d-v-c)=ct-z-u+tv$. |
| PROP007 | `tiltSigns` | For $0<m<1$ and $\varepsilon>0$, the two expressions $m(1\pm\varepsilon(1-m))$ lie strictly on opposite sides of $m$. |
| | `recordTurn` | At the three supplied ratios $39/10,248/63,1612/385$, the middle half-window wins even with its $1000\tau$ lowered to 2264 and the other two raised to 2222 and 2391. The input bounds on the logarithms are separate. |
| COR007 | `allRecords` | A pointwise equivalence on any set of integers induces an equivalence after universal quantification on that set. |
| | `signMargin` | The strict test $c/2<m$ is equivalent to $2m-c>0$. |

**Partial formal coverage.** The unit checks integer and rational statements and one logical equivalence. The text proves the geometric and probabilistic interpretations, the coverage argument using prime factorization and Bertrand’s postulate, the estimates on real logarithms, the limiting law and the uniform discrepancy bounds. Robin’s criterion enters as a classical theorem. No check establishes the sign at every superabundant integer.

**SHA-256** `07049ec5bbb3d86e8ef2ddcccef72c9cbb2328d117e38237f208c4d2c0e40ecb`

## Compiler report

```text
'Primorial.HarmonicWindow.cellDensity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.cellEndpoints' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.partitionCells' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.gapTwelve' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.exchangeOrder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.trainBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.coveredPower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.upperExchange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.primeBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.entranceCut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.halfMass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.halfThreshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.secondCell' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.firstGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.gap10080' depends on axioms: [propext]
'Primorial.HarmonicWindow.couplingBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.couplingExcess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.binaryFive' does not depend on any axioms
'Primorial.HarmonicWindow.harmonicOffset' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.scaleChange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.switchCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.suffixFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.scaleCDF' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.roundedLog' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.varianceComplement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.overlapMass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.overlapControl' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.overlapLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.twoSquares' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.nextPrime' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.labelRescale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.harmonicCenter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.smoothDifference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.kernelBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.centeredGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.tiltSigns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.recordTurn' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HarmonicWindow.allRecords' does not depend on any axioms
'Primorial.HarmonicWindow.signMargin' depends on axioms: [propext, Classical.choice, Quot.sound]
```
