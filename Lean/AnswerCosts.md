# Chapter 27 · AnswerCosts

**15 December 2026.** The [Lean unit](Checked/AnswerCosts.lean) checks 23 declarations for [Chapter 27, Sections I–II](../Chapters/CH27.md). Each declaration also compiled on its own with only Std imported. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. From this directory run `lean -DwarningAsError=true Checked/AnswerCosts.lean`.

## I · The two costs

| Record | Declaration | Checked scope |
|---|---|---|
| LEM001 | `answerMass` | For positive $N$, the fractions $m/N$ and $(N-m)/N$ sum to one. |
| | `pairEndpoints` | When two masses sum to one, each is zero precisely when the other is one. |
| THM001 | `likelihoodFactor` | For $u,t>0$, the conditional weight $u/t$ is positive and $q/u$ factors as $(q/(u/t))(1/t)$. The application restricts this calculation to the event on the reference support. |
| | `conditionalMinimum` | On any index type, if $D=R+c$ with $R$ nonnegative and vanishing only at a given index, the minimum is $c$ and the minimizer is unique. The written proof supplies the hypotheses for relative entropy. |
| COR001 | `conditionalProduct` | A positive intermediate count $m$ cancels in $(m/N)(r/m)=r/N$. The interpretation as fractions of a population requires $N>0$. |
| | `nestedPrices` | Consecutive differences telescope for three supplied rational scores. |

## II · Arithmetic and continuity

| Record | Declaration | Checked scope |
|---|---|---|
| PROP001 | `equalAtoms` | Equal weights with $nw=1$ and $n>0$ force $w=1/n$. |
| | `uniformLift` | A common positive multiplier in the two counts leaves their ratio unchanged. |
| THM002 | `dyadicSandwich` | A decreasing cost with given values $j+1,j$ on two positive endpoints stays between them on the intermediate input. |
| | `powerSqueeze` | If $nx,ny$ both lie in $[j,j+1]$ for $n>0$, each difference of the two scores is at most $1/n$. |
| THM003 | `offsetCount` | For $0\le h<p$ and $p\ge5$, the offset $h+2$ coincides with zero modulo $p$ exactly when $h=p-2$, and with two exactly when $h=0$. |
| | `localChoices` | For every integer $p\ge5$, the multiplicities $1,2,p-3$ sum to $p$. Weighting by $p-2,p-3,p-4$ gives $(p-2)^2$. |
| PROP002 | `smallFactor` | For $q\ge5$, the factor $q(q-4)/(q-2)^2$ equals $1-4/(q-2)^2$. |
| | `oddProductStep` | At $k\ge3$, multiplication by $1-4/(k+2)^2$ takes $(k+2)/(3k)$ to $(k+4)/(3(k+2))$. |
| COR002 | `twinStarts` | Testing $\gcd(x(x+2),210)=1$ on $0\le x<210$ yields the displayed list of fifteen starts. |
| | `threeShifts` | Filtering that list by membership after shifts $0,6,2$ modulo 210 gives respectively the full list, $11,101,191$ and the empty list. |
| | `overlapSpectrum` | For the same list, compute all 210 intersections under translation. The multiplicities of sizes 0 through 15 are $175,0,0,8,4,2,8,0,4,4,2,0,2,0,0,1$. |
| LEM002 | `changeBounds` | Removing the common mass $c$ bounds both signed differences by the sum of the two exclusive masses. |
| | `booleanChange` | All 16 choices of four Boolean inputs satisfy the pointwise disagreement identity for complement and inequalities for conjunction and disjunction. |
| THM004 | `priceRatio` | If $0<a\le u$, $d\ge0$ and $v\le u+d$, then $v/u\le1+d/a$. |
| | `nestedEquality` | The ratio for masses $a,a+d$ with $a>0$ attains $1+d/a$. |
| COR003 | `jointRange` | Four nonnegative cell masses with total one bound the first cell above by both marginals and below by their sum minus one and by zero. |
| | `jointTable` | For $w$ in that range, the four masses $w,u-w,v-w,1-u-v+w$ are nonnegative, sum to one and recover both marginals. |

**Partial formal coverage.** The declarations use rationals for the algebra and order comparisons, natural numbers for residues and Boolean values for single-address tests. The three computations modulo 210 use kernel reduction. Each explicitly supplies the same list of fifteen starts or verifies that list. The chapter gives the support argument, real logarithms, entropy inequalities, limiting argument, CRT decomposition, event constructions and integration of the pointwise bounds. The choice of an intrinsic arithmetic experiment for every logical question remains conjectural.

**SHA-256** `5286253710fe5453961160b3b84b4e30f9d440fe186d81effc43bfc78f54ad6c`

## Compiler report

```text
'Primorial.AnswerCosts.answerMass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.pairEndpoints' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.likelihoodFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.conditionalMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.conditionalProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.nestedPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.equalAtoms' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.uniformLift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.dyadicSandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.powerSqueeze' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.offsetCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.localChoices' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.smallFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.oddProductStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.twinStarts' does not depend on any axioms
'Primorial.AnswerCosts.threeShifts' does not depend on any axioms
'Primorial.AnswerCosts.overlapSpectrum' does not depend on any axioms
'Primorial.AnswerCosts.changeBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.booleanChange' does not depend on any axioms
'Primorial.AnswerCosts.priceRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.nestedEquality' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.jointRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AnswerCosts.jointTable' depends on axioms: [propext, Classical.choice, Quot.sound]
```
