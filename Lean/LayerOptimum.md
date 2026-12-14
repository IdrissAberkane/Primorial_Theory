# Chapter 26 · LayerOptimum

**14 December 2026.** The [Lean unit](Checked/LayerOptimum.lean) checks 41 declarations for [Chapter 26, Sections VI–VII](../Chapters/CH26.md#fixed-support). Each declaration also compiled separately after importing Std, with warnings treated as errors. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Run `lean -DwarningAsError=true Checked/LayerOptimum.lean` from this directory.

## VI · A finite optimization at each prime

| Record | Declaration | Checked scope |
|---|---|---|
| LEM011 | `costSplit` | With $m=-\log V_p$, $h=\log\log\theta$ and $H=\log\log s$ as formal inputs, rearrange the logarithmic score into the unit term minus the two charges. |
| | `costSign` | From $F-\gamma=E-(T+B)$, deduce $F<\gamma$ exactly when $E<T+B$. |
| PROP008 | `productCap` | Induction gives $(n+2)\prod_{k=2}^{n+1}k^2=2(n+1)\prod_{k=2}^{n+1}(k-1)(k+1)$ for natural $n$. The comparison of the prime product with this larger product appears in the chapter. |
| | `sortingGain` | A strict gain in the first term and a strict decrease in the subtracted term strictly increase the score. |
| THM011 | `tangentWinner` | Assume optimality $T+f\le U+h$ and a strict supporting-line inequality $h<f+m(t-s)$. The linear objective at $s$ is strictly smaller. |
| | `lastBought` | A strict linear loss from removing a digit of weight $w$ and gain $g$ forces $mw<g$. |
| | `firstOmitted` | A strict linear loss from adding a digit forces $g<mw$. |
| LEM012 | `digitCeiling` | If $u,D>0$, $gu<1$ and $w<Dg$, then $uw<D$. Here $u=q^j$ and $w=\log q$. |
| | `unbrokenTie` | Two rates with equal values get the same decision under a common strict threshold. |
| LEM013 | `minimumBox` | If $l_i\le x_i\le u_i$ for every index, the minimum lower bound bounds the true minimum below and any upper bound bounds it above. The minimizing indices are inputs. |
| | `separateBoxes` | When $x\le a<b\le y$, the computed gap $b-a$ is positive and at most $y-x$. |
| PROP009 | `profileSizes` | Integer products give $30030\cdot24=720720$ and, for $p=29$, $n=p\#\cdot1440=9316358251200$ and $7n=65214507758400$. |
| | `crossedPrices` | At $p=29$, apply the supplied rational bounds to place the digit rate between the two prices and bound the cost difference below by $714992180/10^{12}$. Rates are scaled by $10^8$ and costs by $10^{12}$. The logarithmic enclosures are checked separately in the [finite certificate](../Certificates/ch26_optimum.py). |
| THM012 | `baselineOrder` | Two decisions with opposite cost comparisons $x\le y+f$ and $y+g\le x$ cannot coexist when the new charge $f$ is strictly below the old charge $g$. |
| | `nestingThreshold` | A rate above the higher threshold is above the lower one. |
| | `latticeExchange` | Given equality of the two log-ratio sums and the strict concavity comparison on the penalty sums, the combined score strictly improves at the gcd and lcm. |
| COR008 | `restrictedRecord` | Optimal score and a strictly larger size penalty imply strictly larger log ratio. |
| | `linearRecord` | For positive price $m$, $s<t$ and $x-ms\le y-mt$ imply $x<y$. Applying this across all smaller integers requires the linear comparison on that domain. |

## VII · How narrow is the optimal exchange?

| Record | Declaration | Checked scope |
|---|---|---|
| LEM014 | `tailSplit` | For $u\ge2$ the inequality $u^2\le(u+2)(u-1)$ gives the cleared upper estimate for $1/(u-1)$ with $u=q^2$. |
| | `partialTail` | Finite summation by parts for two rational sequences, including both boundary terms, by induction. |
| LEM015 | `chargeBounds` | Each nonnegative component of a bounded total is bounded by the same upper bound. |
| | `sizeInverse` | If $y>0$ and $b=x/y$ then $(b-1)y=x-y$, with $x=\log s$, $y=\log\theta$ and $b=e^B$ as formal inputs. |
| PROP010 | `trialRanges` | For natural $q\ge2$, $q^3\le p$ implies $q^2\le2p$. |
| | `trialBudget` | If every item of a finite list costs at most $w$, then the base cost plus the sum is at most the base cost plus the length times $w$. |
| LEM016 | `excludeBounded` | A fixed positive lower bound $Tu\ge1$ forces $KT>M$ once $K>Mu$, for $K,u>0$. |
| | `lowerCutoff` | If $yL\le Cx\mu$ with $\mu\le L$, $L>0$ and $Cx\ge0$, then $y\le Cx$. This is the scale comparison after the tail bounds. |
| THM013 | `squareGap` | For rational $t>0$ and arbitrary rational $r$, prove $t(t+r^2/t-2r)=(t-r)^2$. The written proof specializes the real identity to $r=\sqrt2$. |
| | `costGap` | For normalized costs with $tT\ge r^2+tu$ and $B+e\ge t+v$, the squared displacement plus $t(u+v)$ is at most $t(T+B-2r+e)$. |
| COR009 | `stability` | From $(t-r)^2\le te$, $t\le M$ and $e\ge0$, obtain $(t-r)^2\le Me$. |
| | `splitBalance` | If both terms are at least $r-e$ and their sum is at most $2r+e$, each is at most $r+2e$. |
| THM014 | `trainCeiling` | For $q\ge2$ and $m=j+1$, induction gives $q^m\le S$ and $S+1\le 2q^m$ where $S=q+\cdots+q^m$. |
| | `omittedPower` | For $u,D>0$, $2ug>1$ and $Dg\le w$ imply $D<2uw$. |
| PROP011 | `radiusScale` | From $t^2\mu=L$ and $2\mu=L+2a$ with $a=\log t$ and $L=\log p$ as inputs, deduce $t^2(L+2a)=2L$. |
| | `tailSeries` | Three supplied integration-by-parts identities reduce to $I_1=b(1-z+2z^2)-6I_4$. |
| COR010 | `radiusExpansion` | From the two coefficient equations, the first two corrections to the normalized radius are $-a/2$ and $(3a^2+4a)/8$, with $a=\log2$ as a formal parameter. |
| | `totalExpansion` | Substituting these into the cost coefficients gives $-(2+a)$ and $8+4a+3a^2/4$. |
| THM015 | `digitMinimum` | The minimum of the two charges is at most the cost of either binary choice. |
| | `sumMinimum` | Induction compares the sum of pointwise minima with the total cost of any rule on a finite list of cost pairs. |
| | `residualBox` | From $C\le s-a$ and $s\le C+b$, deduce $a\le s-C\le b$ and $s-t-b\le C-t\le s-t-a$ for any subtotal $t$. |
| COR011 | `oddSeparation` | Two odd natural numbers with distance strictly below two are equal. |
| | `sevenSixths` | From $s\ge6$, $g>0$ and $sg<1$ deduce $6(s+1)g<7$. |

**Partial formal coverage.** The checks use natural numbers, rational arithmetic, finite lists and logical implications. Real logarithmic inputs, differentiability, strict concavity, estimates on primes, infinite sums, remainder estimates, completeness of the candidate search and all asymptotic statements rely on the written arguments. The numerical comparisons are restricted to the stated bounds. These declarations do not establish the strict Robin inequality at all supports.

**SHA-256** `6303246ba5a166eb606e8d954e0edc40fe923eb7508cf862f29488dfee10ab15`

## Compiler report

```text
'Primorial.LayerOptimum.costSplit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.costSign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.productCap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.sortingGain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.tangentWinner' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.lastBought' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.firstOmitted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.digitCeiling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.unbrokenTie' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.minimumBox' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.separateBoxes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.profileSizes' does not depend on any axioms
'Primorial.LayerOptimum.crossedPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.baselineOrder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.nestingThreshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.latticeExchange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.restrictedRecord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.linearRecord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.tailSplit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.partialTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.chargeBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.sizeInverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.trialRanges' depends on axioms: [propext, Quot.sound]
'Primorial.LayerOptimum.trialBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.excludeBounded' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.lowerCutoff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.squareGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.costGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.stability' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.splitBalance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.trainCeiling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.omittedPower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.radiusScale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.tailSeries' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.radiusExpansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.totalExpansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.digitMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.sumMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.residualBox' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LayerOptimum.oddSeparation' depends on axioms: [propext, Quot.sound]
'Primorial.LayerOptimum.sevenSixths' depends on axioms: [propext, Classical.choice, Quot.sound]
```
