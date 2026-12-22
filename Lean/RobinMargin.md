# Chapter 26 · RobinMargin

**15 December 2026.** The [Lean unit](Checked/RobinMargin.lean) checks 36 declarations for [Chapter 26, Sections VIII–IX](../Chapters/CH26.md#signed-margin). All 36 also compiled individually with only Std imported and warnings treated as errors. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. From this directory run `lean -DwarningAsError=true Checked/RobinMargin.lean`.

## VIII · The arithmetic error that decides the sign

| Record | Declaration | Checked scope |
|---|---|---|
| LEM017 | `cutoffCap` | The integer products for the first five primes give $2310/480=77/16<4813/1000$ by cross multiplication. |
| | `sortedCounts` | Filter exponents 0 through 21 for $10080\le2^j<3000000$. The result is 14 through 21. The five subtotals add to 272. The [finite certificate](../Certificates/ch26_margin.py) enumerates the other four supports and checks the logarithmic comparisons. |
| THM016 | `exactSlack` | The identity $F-\gamma=E-(T+B)$ and $C\le T+B$ give $\gamma-F=(C-E)+(T+B-C)\ge C-E$. |
| | `attainedMinimum` | For any index type and any supplied minimizing index $x$, $\forall i,\ E<u_i$ is equivalent to $0<u_x-E$. |
| THM017 | `radiusCap` | If $p\ge13$ and $32s^3\le243p^5$ then $s<p^2$. |
| | `missingDigit` | Given $m,v>0$, $2u\le v$ and $sv\le f<2mu$, conclude $s<m$. The inputs represent $u=\log q$ and $v=\log s$. |
| LEM018 | `movingDefect` | Subtracting the change in prime weight from the length of an interval gives the difference of the two endpoint defects. |
| | `squareSurvivors` | Filtering the 42 integers in $(7,49]$ by coprimality with 210 gives exactly the eleven listed primes. |
| PROP012 | `endpointSign` | Finite summation by parts for two rational sequences, with the increment weighted at its right endpoint. Both boundary terms and the sign of the interior sum are checked by induction. |
| | `tailCorrection` | Given $\gamma=A-h+U+H-d-I$, rearrange $A+U-\gamma-b$ as $I+(d-b+h)-H$. The inputs are the reciprocal sum, two height terms, the two parts of the logarithm correction, a boundary term and the integral. |
| THM018 | `activeEnvelope` | From $I+j_i-v_i\ge0$ at every index and equality at $x$, deduce that the maximum of $v_i-j_i$ occurs at $x$ and equals $I$. |
| | `inverseEnvelope` | Given $I(y)+j(y)\ge v$ for every rational $y$ with equality at $p$, the sum reaches its minimum there. |
| COR012 | `comparisonSandwich` | From $E+H=I+J$ and $T-E-H=U$ with $J,U\ge0$ obtain $I\le E+H\le T$. |
| | `scaleTransfer` | If $K>0$, $x\le y+e$ and $Ly\le M$, then $Kx\le M+(K-L)y+Ke$. |
| PROP013 | `primeSteps` | On every finite list, $\sum w_i(a_i-b)=\sum w_i a_i-b\sum w_i$. This collects the common endpoint contribution. |
| | `squareMesh` | The width of $(k^2,(k+1)^2]$ is at most $3k$ for every natural $k\ge1$. |
| PROP014 | `delayBound` | An integer $q$ in that interval reaches the right endpoint after a delay of at most $2k$. |
| | `countOnlySlack` | With $0\le y-x\le4+e$ and $x\le2+\beta+e$, deduce $y\le6+\beta+2e$ and the reverse comparison $y-(4+e)\le x$. |
| | `midpointBias` | The expression $4(\alpha-1/2)$ gives $-2,0,2$ at $\alpha=0,1/2,1$. |
| LEM019 | `primorialTransfer` | If $u\le v$, $y\le x$ and $s,t>0$, then $(u-x)s\le((v-y)t)(s/t)$. The application supplies the totient ratios, thresholds and square roots. |
| | `bothSigns` | Excursions $x\ge b$ and $y\le-b$ yield $-Kx<-M$ and $-Ky>M$ whenever $K>0$ and $Kb>M$. |
| THM019 | `scaledMargin` | A two-sided error at most $e$ for $KC$ about $a$, combined with either one-sided bound at distance $e$ for $KE$ about $b$, gives the corresponding bound at distance $2e$ for $K(C-E)$ about $a-b$. |
| | `sharpBounds` | Given enclosures of width $10^{-9}$ for the two inputs standing for $\sqrt2,\beta$, the combination $2\sqrt2-2-\beta$ lies strictly between $0.782235706$ and $0.782235709$. |
| COR013 | `boundedBelow` | On rational sequences with $0\le A_i\le M$, the differences $A_i-E_i$ are bounded below if and only if $E_i$ is bounded above. |
| | `peakContradiction` | When $x_i\le y_i+e$ for a fixed $e$, arbitrarily late unbounded positive excursions of $x$ give the same property for $y$. |
| | `finiteDoubling` | For $T=F/K+U$, $F\le B$, $U\le 2B/L$ and $B\ge0$, the scale change $L\ge2K>0$ implies $T\le2B/K$. |
| THM020 | `localCancellation` | For $A=d(D+S)+U$, $B=cD+R$ and $vc=d$, the difference $A-vB=dS+U-vR$ eliminates the common term $D$. |
| | `boundedRecurrence` | If $M\ge4(C+1)$ then $C+(3/4)M+1\le M$. |

## IX · What survives when the locations disappear?

| Record | Declaration | Checked scope |
|---|---|---|
| PROP015 | `successiveStep` | Given $F=E+t-u$, $L=rK$ and $0\le Lt,Lu\le d$, the difference $LF-rKE$ is between $-d$ and $d$. |
| | `crossing` | At an upward crossing $x\le t\le y$ with $y=rx+e$ and $r\ge1$, the bound $(r-1)t+e\le d$ places both endpoints in $[t-d,t+d]$. |
| LEM020 | `oscillationError` | If $A,B$ differ from $a,2+W$ by at most $u,v$ respectively, $A-B$ differs from $a-2-W$ by at most $u+v$. |
| | `pairedBound` | For a finite list with $-a_i\le x_i\le a_i$, induction gives $-2\sum a_i\le2\sum x_i\le2\sum a_i$. |
| THM021 | `weightedShift` | The finite weighted sum of $a-x_i$ equals $a\sum w_i-\sum w_i x_i$. |
| | `diagonalVariance` | In the double sum with entries $2a_i a_j$ on the diagonal and zero elsewhere, the sum is $2\sum a_i^2$ for every finite number of indices. The analytical reduction to the diagonal is in the written argument. |
| COR014 | `repeatedMinimum` | If $b-W\le e/2$ and $G-(a-W)\le e/2$, then $G\le a-b+e$. |
| | `finiteTail` | For a discarded coefficient mass $0\le b\le r$ and discarded oscillation $-b\le y\le b$, the full deficit $(a+b)-(x+y)$ exceeds the truncated deficit $a-x$ by a quantity in $[0,2r]$. |

**Partial formal coverage.** The unit uses natural numbers, rational parameters, arbitrary index types and finite lists. It verifies the displayed reductions for the indicated domains. The real logarithms, integration by parts for the prime staircase, prime estimates, existence of the optimizing profiles, limiting arguments, theorems of Robin and Nicolas, and recurrence of the zero phases enter through the written proofs and cited inputs. The strict sign for all integers above 5040 follows from Robin’s criterion and the [external proof of RH](https://alpo.ge/remark.pdf).

**SHA-256** `92a1c46213aafeac517d4ffdcca4a5c01688fa9fde17d23fec3b6b12c2a9fe30`

## Compiler report

```text
'Primorial.RobinMargin.cutoffCap' does not depend on any axioms
'Primorial.RobinMargin.sortedCounts' does not depend on any axioms
'Primorial.RobinMargin.exactSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.attainedMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.radiusCap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.missingDigit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.movingDefect' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.squareSurvivors' does not depend on any axioms
'Primorial.RobinMargin.endpointSign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.tailCorrection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.activeEnvelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.inverseEnvelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.comparisonSandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.scaleTransfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.primeSteps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.squareMesh' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.delayBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.countOnlySlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.midpointBias' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.primorialTransfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.bothSigns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.scaledMargin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.sharpBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.boundedBelow' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.peakContradiction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.finiteDoubling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.localCancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.boundedRecurrence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.successiveStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.crossing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.oscillationError' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.pairedBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.weightedShift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.diagonalVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.repeatedMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RobinMargin.finiteTail' depends on axioms: [propext, Classical.choice, Quot.sound]
```
