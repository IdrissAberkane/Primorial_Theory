# Chapter 27 · PrimeFiltration

**15 December 2026.** The [Lean unit](Checked/PrimeFiltration.lean) checks 26 declarations for [Chapter 27, Sections X–XIII](../Chapters/CH27.md). Each declaration compiled independently with just `import Std`. The reports for individual declarations agree with the joint axiom report below. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. From this directory run `lean -DwarningAsError=true Checked/PrimeFiltration.lean`.

## X · Conditional scores

| Record | Declaration | Checked scope |
|---|---|---|
| LEM008 | `cellScore` | If a cell has positive rational mass $m$ and accepted mass $a$, the equation $tm=a$ forces $t=a/m=1-(m-a)/m$. |
| | `scoreAtFive` | Among the fifteen residues, the test for divisibility by three or five accepts seven. In the class two modulo three it accepts one of five. Requiring residue zero modulo five leaves only five, which passes. |
| PROP008 | `localCancellation` | For exclusive counts $a,b$ and common count $c$, the absolute difference between $a+c$ and $b+c$ plus twice the smaller exclusive count is $a+b$. This proves the local contraction after scaling by the common denominator. |
| | `contractionAtFifteen` | The count difference for divisibility by three versus divisibility by five is two before the split. Summing the absolute differences by residue modulo three gives six, the size of the symmetric difference. |

## XI · Refinement and certainty

| Record | Declaration | Checked scope |
|---|---|---|
| THM013 | `equalChildren` | If each child has the same positive rational mass and their accepted masses sum to the parent's accepted mass, the child scores sum to the parent score times the number of children. |
| | `threeChildren` | The three classes have sizes $5,5,5$ and accepted counts $5,1,1$. Averaging the three scores gives $7/15$. |
| COR011 | `disagreementDrop` | On a finite list of rational scores with zero sum of deviations from the parent, the sum of the drops in $2t(1-t)$ equals twice the sum of squared deviations. |
| | `twoOrders` | The initial disagreement is $112/225$. Reading three first leaves $48/225$ and reading five first leaves $80/225$. Both constant answers have zero disagreement. |
| THM014 | `quadraticLoss` | A binary event of mass $t$ predicted by $s$ has squared loss $t(1-t)+(s-t)^2$ in expectation. |
| | `firstCrossingBound` | Given a finite list of cell masses and their error masses, assume that each error mass is at least the threshold times its cell mass. If the total error mass is at most $\delta$, then the threshold times the sum of cell masses is at most $\delta$. |
| LEM009 | `nestedCertificate` | On any type, if a predicate agrees with a fixed proposition throughout a cell, that agreement persists on every subset. |
| | `boundaryCriterion` | Given a sequence of neighbourhoods that refines every neighbourhood of a point, every cell in the sequence has both answers exactly when every neighbourhood has both answers. |
| PROP009 | `denseExceptions` | Given any countable list of sequences and any valid prefix in radices at least two, a diagonal construction gives a valid continuation outside the list. At digit $k+n$ it differs from sequence $n$, with zero-based indexing. |
| | `progressionFive` | For every natural $n$, the integer $5+15n$ has residues two, zero and five modulo three, five and fifteen respectively. |

## XII · Waiting and certificate costs

| Record | Declaration | Checked scope |
|---|---|---|
| THM015 | `tailStep` | With $a=\varphi(M_j)$ and $b=M_j$, the bounds $2b\le(j+2)a$ and $3^j\le b$ propagate under $(a,b)\mapsto(a(q-1),bq)$ if $q\ge j+3$. |
| | `waitingBounds` | For any nonnegative rational sequence starting at $1/15$ and decreasing by a factor of at least three, every finite initial sum plus $1+1/3$ is at most $43/30<3/2$. Apply this to $w_k=W_{k+2}$. |
| PROP010 | `swapPrime` | For positive $p<q$, the zero-search miss factor $(p-1)/p$ is smaller than $(q-1)/q$. The nonzero-search miss factor $1/p$ is larger than $1/q$. Both comparisons use cross multiplication. |
| | `menuSeven` | Minimizing each miss probability over all two-prime subsets of $\{3,5,7\}$ gives $8/15$ for the zero search and $1/35$ for the nonzero search. |
| THM016 | `leastWitness` | The product of a finite list of positive integers is at least one and dominates every member. This bounds the product of specified primes below by the cost factor of any witness in the list. |
| | `witnessExamples` | Among $3,5,7$, the least zero and nonzero witnesses are respectively $3,7$ for fifteen and $5,3$ for ten. |
| COR012 | `budgetComparison` | For paired lists of positive integers with each first entry no larger than the corresponding second entry, the first product is no larger. The same order holds for the products of $(p-1)/p$, by cross multiplication. |
| | `budgetThirty` | Exhausting odd squarefree products up to thirty gives largest product $29$. The fraction of units is at least $8/15$ in every case and equals $8/15$ at fifteen. Divisibility by squares from $2^2$ through $5^2$ suffices for this range. |

## XIII · What survives refinement

| Record | Declaration | Checked scope |
|---|---|---|
| THM017 | `allocateChildren` | For natural numbers with $n\le m\le qn$, induction constructs a list of $n$ child counts from one through $q$ summing to $m$. The step reserves at least one child for every later parent. |
| | `halfPrefixes` | For $N(d)=\lfloor(d+1)/2\rfloor$, the counts on $1,3,15,105$ are $1,2,8,53$. For every natural $d$ the doubled count lies between $d$ and $d+1$. |
| COR013 | `unitBridge` | The identities $Mv=a$ and $Mw=1$ are preserved with $M$ multiplied by $q$, $a$ by $q-1$, $v$ by $1-1/q$ and $w$ divided by $q$. |
| | `robinBridge` | Direct counting gives unit density $2/3$ at three and $48/105=16/35$ at 105. With numerator $156/175$ the corresponding divisor ratio is $39/10$. |

**Partial formal coverage.** The logical arguments use arbitrary types and the diagonal construction uses functions on natural numbers. The counts, inequalities and algebra use natural numbers or rationals. The written proofs establish the measure and topology hypotheses in the arithmetic space, convergence, the infinite waiting and price laws, adaptive optimality, realization of the entire sequence of occupied prefixes and the link to the modulus of continuity. The comparison with forcing is a research analogy. The strong Primorial Conjecture remains open. Robin’s inequality for every integer above 5040 follows from the [external proof of RH](https://alpo.ge/remark.pdf) through Robin’s criterion.

**SHA-256** `c859376a9f685dab07db88e76de449d5950f24ceb371f7d74425a66bd308e337`

## Compiler report

```text
'Primorial.PrimeFiltration.cellScore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.scoreAtFive' does not depend on any axioms
'Primorial.PrimeFiltration.localCancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.contractionAtFifteen' does not depend on any axioms
'Primorial.PrimeFiltration.equalChildren' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.threeChildren' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.disagreementDrop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.twoOrders' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.quadraticLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.firstCrossingBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.nestedCertificate' does not depend on any axioms
'Primorial.PrimeFiltration.boundaryCriterion' does not depend on any axioms
'Primorial.PrimeFiltration.denseExceptions' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeFiltration.progressionFive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.tailStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.waitingBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.swapPrime' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.menuSeven' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.leastWitness' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeFiltration.witnessExamples' does not depend on any axioms
'Primorial.PrimeFiltration.budgetComparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.budgetThirty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.allocateChildren' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.halfPrefixes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.unitBridge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeFiltration.robinBridge' depends on axioms: [propext, Classical.choice, Quot.sound]
```
