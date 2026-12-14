# Chapter 25 · PrimeWitnesses

**14 December 2026.** The [Lean unit](Checked/PrimeWitnesses.lean) checks thirty-six declarations for [Chapter 25, Part VI](../Chapters/CH25.md). It uses the bundled Std library in Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Run `lean -DwarningAsError=true Checked/PrimeWitnesses.lean` from this directory. Each declaration also passed in a separate file after `import Std`.

| Declaration | Checked scope |
|---|---|
| `smallTerms` | Direct recurrence gives $F_1,\ldots,F_6=1,1,2,3,5,8$. The first two prime-indexed Mersenne terms are $3,7$. |
| `compositeIndex` | If both factors of $n=ab$ are at least two and $n>4$, some proper divisor is at least three. |
| `properWitness` | From a divisor $1<d<U$, produce two factors exceeding one with product $U$. |
| `plusFloor` | For positive natural $h,R$, the inequality $hk+1\le R$ is equivalent to $k\le\lfloor(R-1)/h\rfloor$. |
| `minusFloor` | For natural $R$ and positive $h$, the inequality $hk-1\le R$ is equivalent to $k\le\lfloor(R+1)/h\rfloor$. Subtraction here is truncated at zero. |
| `splitSign` | When $p$ is coprime to two, a multiple of both two and $p$ is a multiple of $2p$. |
| `fibExamples` | Recurrence and exact products verify $F_{19}=37\cdot113$, $F_{31}=557\cdot2417$ and $F_{37}=73\cdot149\cdot2221$. |
| `productSigns` | Over the integers, $(hk+e)(hj+f)=ef+h(kf+(hk+e)j)$ for both sign choices and arbitrary $e,f$. |
| `mTrials` | The integer square roots at $11,13$ are $45,90$ and the progression cutoffs are $2,3$. Check $23\cdot89=2047$ and all potential divisors of $8191$ from $2$ through $90$. |
| `cofactorFace` | On the face of modulus $21$, the first cofactor indices for $23,53,79$ are $4,17,9$. The respective ceilings are $4,5,3$. |
| `mFilter` | Of $53,79$ only $79$ lies in the classes $\pm1\bmod8$. Both $23$ and $89$ pass. |
| `fibFilter` | Each listed factor at indices $19,31,37$ is $1\bmod4$. Its sign modulo $2p$ matches the appropriate pair of residue classes modulo five. |
| `sumSquares` | In a commutative ring, $a^2+b^2=0$ and $bc=1$ imply $(ac)^2=-1$. |
| `cyclotomic` | The identity $(x-1)(x^4+x^3+x^2+x+1)=x^5-1$ holds over a commutative ring. |
| `twoMeans` | Exact rational arithmetic checks the target means $1/22680$ and $1/10977120$, and the unfiltered prime hit probability $1-(1-1/53)(1-1/79)=131/4187$. |
| `phaseUnique` | If $q$ is coprime to $h$ and divides both $N+ht$ and $N+hu$, it divides the natural difference $t-u$. Exchange $t,u$ for the other ordering. |
| `countExcess` | For rational $K>0$ and $H\ge1$, the normalized excess $H/K-L/K$ is at least $(1-L)/K$. |
| `hitBounds` | With rational $0\le x_i\le1$ and $S=\sum_i x_i$, the quantity $A=1-\prod_i(1-x_i)$ satisfies $0\le A\le S$ and $2S-S^2\le2A$. |
| `shellSize` | For positive natural $p,J$ and $k\ge J$ the lower trial $2pk-1$ is at least $pJ$. |
| `dyadicCost` | The algebraic simplification $(CJ/L)/(pJ)=C/(pL)$ holds for rational $C$ and positive rational $J,p,L$. |
| `distinctPrime` | A common natural divisor of two coprime terms must equal one. |
| `sharedPhases` | The hit residues for $514229$ with stride $58$ at $59,173$ are $44,127$. For $433494437$ with stride $86$ at $173,257$ they are $66,168$. |
| `matchingCount` | Summing the assigned counts $257$ at $66$, $59$ at $127$ and one at each other residue modulo $173$ gives $487$. The product $59\cdot173\cdot257$ is $2623199$. |
| `twoRowSum` | For rational weights, adding the collision summand $bc$ to $ac+ad+bd$ gives $(a+b)(c+d)$. |
| `sharedSquare` | For $25+t,49+t$ with prime sets $\{3,5\},\{3,7\}$, enumerate all $105$ phases. Simultaneous hits occur at $37$ phases and distinct representatives at $13$. |
| `privateProduct` | If paired rational masses satisfy $0\le a_i\le b_i$, their products satisfy $0\le\prod_i a_i\le\prod_i b_i$. |
| `determinant` | An integer dividing $N+2pt$ and $M+2rt$ divides $rN-pM$. |
| `conditionInflation` | For rational $m<q$, the inflation factor $q/(q-m)$ equals $1+m/(q-m)$. |
| `ratioGrowth` | For naturals $p>2$, $N>0$ and $3N\le2M$, the determinant inequality $(p+1)N<pM$ is strict. |
| `twoSigns` | Doubling each entry in a list of $m$ rational weights multiplies its product by $2^m$. |
| `squareGcd` | For all natural $m,n$, $\gcd(m^2,n^2)=\gcd(m,n)^2$. |
| `squareHit` | For natural $p,t$, divisibility of $p^2+t$ by $p$ is equivalent to divisibility of $t$ by $p$. |
| `squareRows` | Of $385$ shifts, the sole residue $t=0$ passes all three divisibility tests at $5,7,11$. |
| `blockProduct` | Concatenating lists of natural moduli multiplies the two products. |
| `toyGcd` | Directly, $\gcd(73^2\cdot41\cdot11,73^2\cdot113^2\cdot13)=73^2$. |
| `productLoss` | For $0\le a_i\le b_i\le1$ rational, the difference $\prod_i b_i-\prod_i a_i$ lies between zero and $\sum_i(b_i-a_i)$. |

**Partial formal coverage.** The written proofs establish the trial supports, the finite-field signs, the correspondence with prime terms, the probability spaces and the matching interpretation. The general sieving and progression estimates, limiting information costs and conclusions about dependence also use the manuscript arguments. The Lean checks isolate exact finite computations and algebraic steps.

**SHA-256** `cc84ac5b2d82abe473189ea2020efcbdc3b736e91352b4f9c67bac681ce5fd8d`

## Compiler report

```text
'Primorial.PrimeWitnesses.smallTerms' does not depend on any axioms
'Primorial.PrimeWitnesses.compositeIndex' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeWitnesses.properWitness' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeWitnesses.plusFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.minusFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.splitSign' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeWitnesses.fibExamples' does not depend on any axioms
'Primorial.PrimeWitnesses.productSigns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.mTrials' does not depend on any axioms
'Primorial.PrimeWitnesses.cofactorFace' does not depend on any axioms
'Primorial.PrimeWitnesses.mFilter' does not depend on any axioms
'Primorial.PrimeWitnesses.fibFilter' does not depend on any axioms
'Primorial.PrimeWitnesses.sumSquares' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.cyclotomic' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.twoMeans' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.phaseUnique' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeWitnesses.countExcess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.hitBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.shellSize' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeWitnesses.dyadicCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.distinctPrime' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeWitnesses.sharedPhases' does not depend on any axioms
'Primorial.PrimeWitnesses.matchingCount' does not depend on any axioms
'Primorial.PrimeWitnesses.twoRowSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.sharedSquare' does not depend on any axioms
'Primorial.PrimeWitnesses.privateProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.determinant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.conditionInflation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.ratioGrowth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.twoSigns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeWitnesses.squareGcd' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeWitnesses.squareHit' depends on axioms: [propext]
'Primorial.PrimeWitnesses.squareRows' does not depend on any axioms
'Primorial.PrimeWitnesses.blockProduct' depends on axioms: [propext]
'Primorial.PrimeWitnesses.toyGcd' does not depend on any axioms
'Primorial.PrimeWitnesses.productLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
```
