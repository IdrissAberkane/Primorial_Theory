# Chapter 26 · RobinLayers

**14 December 2026.** The [Lean unit](Checked/RobinLayers.lean) checks 38 declarations for [Chapter 26, Sections I–III](../Chapters/CH26.md). Each declaration also compiled on its own after importing Std. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Run `lean -DwarningAsError=true Checked/RobinLayers.lean` from this directory.

## I · Robin’s threshold

| Declaration | Checked scope |
|---|---|
| `robinRatio` | For rational $S,n,y,e$ with $n,y>0$, the inequalities $S/(ny)<e$ and $S/n<ey$ are equivalent. |
| `scoreShift` | For rationals $u,v,c$, $u-v<c$ exactly when $u<c+v$. This checks the rearrangement after taking logs. |
| `entranceValues` | Geometric factors at $2,3,5,7$ give $R(5040)=403/105$, $R(7560)=80/21$ and $R(10080)=39/10$ by cross multiplication. |
| `entranceCases` | Divisor pairs give $R(9240)=288/77$, $R(6300)=806/225$, $R(2520)=26/7$ and ratios below $80/21$ at $8400,7920,9360$. Each input is a nonsquare below $99^2$, so the smaller divisors lie among the 98 positions tested. |
| `entranceOrder` | The three fractions satisfy $80/21<403/105<39/10$. |
| `entranceTaylor` | The two upper comparisons for $B$, the lower comparison using $A$ and the strict rational test $3.811>80/21$ in (10), with $H_{10}=7381/2520$ supplied as a fraction. |
| `recordTransfer` | For rational-valued $r,b$ with $b$ nondecreasing, $j\le n$, $r(n)\le r(j)$ and $r(j)<b(j)$ imply $r(n)<b(n)$. |
| `primorialBudget` | $2\cdot3\cdot5\cdot7=210$ and $10080=210\cdot48=210\cdot6\cdot2^3$. |

## II · Exchanging digits and forming layers

| Declaration | Checked scope |
|---|---|
| `divisorPair` | On the divisors of positive $n$, $d\mapsto n/d$ stays in that set and is its own inverse. |
| `trainSum` | For natural $q,a$ and $s=\sum_{i=0}^a q^i$, $qs+1=s+q^{a+1}$. |
| `gainStep` | For positive rational $d$, $(d+1)/d=1+1/d$. |
| `gainOrder` | Natural $d<e$ imply $(e+1)d<(d+1)e$. This compares the positive gain factors after clearing denominators. |
| `stepDepth` | For positive natural $q$, $\sum_{i=1}^j q^i$ increases strictly with $j$ starting at zero. |
| `stepPrime` | For natural $q<r$, $\sum_{i=1}^{j+1}q^i<\sum_{i=1}^{j+1}r^i$. |
| `squarefreeSwap` | For $q<r$ and positive $m$, $qm<rm$ and $(r+1)q<(q+1)r$. |
| `exchangeGain` | For natural $d<e$, $q<r$ and $m>0$, both $mq<mr$ and $d(e+1)<(d+1)e$ hold. |
| `layerProduct` | Extracting one power of each base from a list of positive-exponent factors gives $\prod_i q_i^{a_i+1}=(\prod_i q_i)\prod_i q_i^{a_i}$. |
| `budget210` | Direct divisor sums give $R(210)=96/35<3=R(120)<91/30=R(180)$. |
| `greedy210` | The prescribed purchases $2,3,2,5,2$ give 120. Doubling 120 exceeds 210, while replacing 7 by $2\cdot3$ in 210 gives $180=30\cdot6$. |
| `factorialCases` | The explicit decompositions of 55440 and 10810800 give the residual factors $4!$ and $360$ after the largest primorial. Also $6!>360$. |
| `factorialBarrier` | A list of terms each equal to one or even has product one or even. Multiplying such a product by $120$ cannot give $360$. |

## III · Charts, divisors and invariant mass

| Declaration | Checked scope |
|---|---|
| `lineCount` | For $q>0$, $(q-1)\sum_{i=0}^a q^i+1=q^{a+1}$. |
| `freeSlots` | When $j\le a$, $q^j q^{a-j}=q^a$. |
| `chartTwelve` | The product of strata of sizes $4,2,1$ and $3,1$ has 28 points, its first chart has 12 and $12/28=3/7$. |
| `digitCRT` | Reading the two low binary digits and the low ternary digit and reconstructing with coefficients 9 and 4 returns every input from 0 to 11. |
| `stratumProduct` | For any finite list of natural pairs $(x_i,y_i)$, $(\prod_i x_i)(\prod_i y_i)=\prod_i(x_i y_i)$. |
| `divisorTwelve` | The six labels $1,2,3,4,6,12$ map to $12,6,4,3,2,1$ by complementary division. Both lists sum to 28. |
| `primitiveTwelve` | Modulo 72, exactly 56 residues avoid divisibility by 8 and by 9, and 24 are units. Dividing by two gives 28 and 12. |
| `hnfShear` | For integer coefficients, replacing $b$ by $b+ka$ in the second column $(b,c)$ changes the first coefficient $x$ to $x+ky$ in the original basis with first column $(a,0)$. |
| `chartShare` | Positive rational sizes satisfy $(n/s)(s/n)=1$. |
| `densityRatio` | For rational $s>0$ the chart density multiplies $1/s$ by $s/n$ to give $1/n$, used with $n>0$. |
| `chartTV` | For positive rational sizes, $n(1/n-1/s)+(s-n)/s=2(1-n/s)$. In the chart calculation $s\ge n$ gives the required signs. |
| `reciprocalTest` | For positive rational $n,s,y,e$, $s/n<ey$ exactly when $1/(ey)<n/s$. |
| `massProduct` | For a finite list of positive rational masses the product times the product of their reciprocals equals one. |
| `extensionCount` | The sums $S_a=\sum_{i=0}^a q^i$ satisfy $S_{a+1}=qS_a+1$. |
| `extensionRatio` | With $m>0$, $qms<m(qs+1)$, the cross-product comparison of successive chart fractions. |
| `saturationBound` | For finite lists of rationals in $[0,1]$, $\prod_i(1-x_i)\ge1-\sum_i x_i$. |
| `finiteTrain` | For rational $x$, $(1-x)\sum_{i=0}^a x^i=1-x^{a+1}$, including the specialization $x=1/q$. |

**Partial formal coverage.** The algebraic checks over rational inputs isolate the order and cancellation steps used in the real comparisons. The [finite certificate](../Certificates/ch26_layers.py) and the text address the enumeration of records and the logarithmic comparisons. Robin’s criterion is an external theorem. The projective group action, invariant probability law and limiting statements use the manuscript arguments.

**SHA-256** `9a56ae08d1f63bbdf2b14c2ff95e497f0f31944582a702a695221465254c6ea0`

## Compiler report

```text
'Primorial.RobinLayers.robinRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.scoreShift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.entranceValues' does not depend on any axioms
'Primorial.RobinLayers.entranceCases' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.entranceOrder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.entranceTaylor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.recordTransfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.primorialBudget' does not depend on any axioms
'Primorial.RobinLayers.divisorPair' depends on axioms: [propext]
'Primorial.RobinLayers.trainSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.gainStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.gainOrder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.stepDepth' depends on axioms: [propext, Quot.sound]
'Primorial.RobinLayers.stepPrime' depends on axioms: [propext, Quot.sound]
'Primorial.RobinLayers.squarefreeSwap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.exchangeGain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.layerProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.budget210' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.greedy210' does not depend on any axioms
'Primorial.RobinLayers.factorialCases' does not depend on any axioms
'Primorial.RobinLayers.factorialBarrier' depends on axioms: [propext, Quot.sound]
'Primorial.RobinLayers.lineCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.freeSlots' depends on axioms: [propext]
'Primorial.RobinLayers.chartTwelve' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.digitCRT' does not depend on any axioms
'Primorial.RobinLayers.stratumProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.divisorTwelve' does not depend on any axioms
'Primorial.RobinLayers.primitiveTwelve' does not depend on any axioms
'Primorial.RobinLayers.hnfShear' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.chartShare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.densityRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.chartTV' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.reciprocalTest' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.massProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.extensionCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.extensionRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.saturationBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinLayers.finiteTrain' depends on axioms: [propext, Classical.choice, Quot.sound]
```
