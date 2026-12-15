# Chapter 27 · OrderedTrials

**15 December 2026.** The [Lean unit](Checked/OrderedTrials.lean) checks 26 declarations for [Chapter 27, Sections VII–IX](../Chapters/CH27.md). Each declaration also compiled separately with only `import Std`. The separate axiom reports agree with the joint report below. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. From this directory run `lean -DwarningAsError=true Checked/OrderedTrials.lean`.

## VII · Repetition and quantification

| Record | Declaration | Checked scope |
|---|---|---|
| LEM005 | `repetitionStep` | An additional draw adds $u(1-u)^r$ to the probability of at least one success. It multiplies the probability of success on every draw by $u$. |
| | `repetitionExample` | At $u=4/15$ and $r=3$ the two values are $2044/3375$ and $64/3375$. |
| PROP006 | `primeColumns` | The two digit columns read from residues modulo 9 and 25 can be inverted. Both compositions are checked on all 225 inputs. Each column uses the label $5d_3+d_5$. |
| | `fallbackColumns` | With unresolved draws sent to index one, the counts in a single column are 11 and 4. The two ordered columns have counts 121, 44, 44 and 16 for the four possible outputs. |
| LEM006 | `prefixLoss` | For $0\le u\le1$ and every natural $L$, induction proves $1-(1-u)^L\le Lu$. The application takes $u=1/M_k$. |
| | `lostPairs` | Exactly 29 of the 225 two-column addresses have at least one unresolved reading. This equals $225-14^2$ and is strictly below 30. |
| THM009 | `sharedError` | For arbitrary finite lists of trials and rows, the count of trials missing any row is bounded by the sum of the row miss counts. Rows may overlap and repeat. |
| | `sharedExample` | With target masses $2/3$ and $4/15$, the shared two draws give $16/45$. Two separate lists of two draws give $832/2025$, strictly more. |
| COR008 | `ontoQuantifiers` | Pullback through any surjection preserves both existential and universal truth for an arbitrary predicate on its codomain. |
| | `repeatedName` | Combining the first two names gives mass $14/15$. Relative to name one alone the mass increases by a factor $7/5$ and its complement decreases by a factor five. |

## VIII · The order of the limits

| Record | Declaration | Checked scope |
|---|---|---|
| THM010 | `finiteOrder` | For any two lists of natural numbers with maxima $m,n$, both finite orderings of the question about $y>x$ hold exactly when $m<n$. |
| | `tiedMaxima` | The finite sum of $2F_i(F_{i+1}-F_i)+(F_{i+1}-F_i)^2$ is $F_n^2-F_0^2$. The application uses the distribution function of one list maximum. |
| THM011 | `twoLevels` | For masses $a,b$ and residual mass $e$ summing to one, let $0\le t\le e^2$ bound the residual contribution to ties. Then $(1-a^2-b^2-t)/2$ lies between $a(1-a)$ and $a(1-a)+e$, and $a(1-a)\le1/4$. |
| | `diffuseStep` | If $0\le G\le F\le1$ and $(q-1)(F-G)=1-F$, then $(q-1)(F^r-G^r)\le1-F^r\le1$. Induction uses only multiplication by nonnegative factors. |
| | `diffuseTies` | For any finite list of masses between zero and $B$, the sum of their squares is at most $B$ times their sum. |
| COR009 | `twinStart` | Testing divisors verifies that the first eligible start above one is three. Its first-nonzero weight is $6/105=2/35$. |
| | `witnessMiss` | If $w\le u\le1$, then $(1-u)^r\le(1-w)^r$ for every natural $r$. The example takes $w$ to be the mass of one witness. |

## IX · Costs under a change of names

| Record | Declaration | Checked scope |
|---|---|---|
| LEM007 | `sumBounds` | Both multiplicative inequalities on individual cell masses with a common factor $B$ pass to any finite sum of the paired masses. |
| | `swappedLaw` | Swapping $2/3$ and $1/3$ gives a factor two for acceptance and the reciprocal for rejection. Cubing the larger-to-smaller ratio gives eight. |
| THM012 | `productBound` | Given paired factors $0\le a_i\le B b_i$ on a finite list of length $r$, their products satisfy $0\le\prod_i a_i\le B^r\prod_i b_i$. Exchange the two lists for the opposite inequality when its assumptions hold. |
| | `boundedPowers` | If $R\ge1$ and $R^n\le C$ for all positive integers $n$, then $R=1$. The proof uses $1+n(R-1)\le R^n$ and an integer strictly above $C/(R-1)$ when $R>1$. |
| PROP007 | `adjacentRatios` | For positive scales and $3\le q<p$, the first-nonzero ratio is $(q-1)p/(p-1)>q-1$ and the first-zero ratio is $p/(q-1)$. |
| | `swapPrice` | At the first two indices the ratio is $5/2$ in either reading. For the first-nonzero reading the larger-to-smaller complement ratio is $11/5$. |
| COR010 | `tailMultiplier` | The product of unit density and wheel size increases by the factor $q-1$ at the next prime. The first three factors give 48. |
| | `jointCells` | Two laws agreeing on the masses in any finite list of cells give equal sums on the sublist selected by any Boolean test. |
| CONJ001 | `orbitRefinement` | Replicating each entry of a finite list $m$ times multiplies the accepted count and the total size by $m$. Cross multiplication verifies equality of the shares when the original list is nonempty and $m\ge1$. This supports the uniform refinement requirement only. The conjecture stays open. |

**Partial formal coverage.** The algebraic bounds use rational parameters. The logical pullback and the finite union bound allow arbitrary types. The computations with digit columns use natural numbers and kernel reduction. The manuscript proves the general CRT construction, the exact total variation statement, the infinite and ordered limits, the diagonal accumulation sets, the logarithmic interpretation of recoding costs and the classification of permitted permutations. The checks give no decision procedure for the universal conjecture or the infinitude of twin primes.

**SHA-256** `b8b8414c09b8dc2c5bc39d689f5f1efd94333dcfb8c3c9adb04e636f071e8e5c`

## Compiler report

```text
'Primorial.OrderedTrials.repetitionStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.repetitionExample' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.primeColumns' does not depend on any axioms
'Primorial.OrderedTrials.fallbackColumns' does not depend on any axioms
'Primorial.OrderedTrials.prefixLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.lostPairs' does not depend on any axioms
'Primorial.OrderedTrials.sharedError' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.sharedExample' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.ontoQuantifiers' does not depend on any axioms
'Primorial.OrderedTrials.repeatedName' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.finiteOrder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.tiedMaxima' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.twoLevels' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.diffuseStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.diffuseTies' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.twinStart' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.witnessMiss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.sumBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.swappedLaw' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.productBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.boundedPowers' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.adjacentRatios' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.swapPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.tailMultiplier' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.jointCells' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedTrials.orbitRefinement' depends on axioms: [propext, Classical.choice, Quot.sound]
```
