# Chapter 25 · MirrorsCubes

**14 December 2026.** The [Lean unit](Checked/MirrorsCubes.lean) checks thirty-eight declarations for [Chapter 25, Part V](../Chapters/CH25.md). It uses the bundled Std library in Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Run `lean -DwarningAsError=true Checked/MirrorsCubes.lean` from this directory. Each declaration also checks independently after `import Std`.

| Declaration | Checked scope |
|---|---|
| `clearRow` | Over the integers the equation $axyz=n(xy+xz+yz)$ is equivalent to $(ax-n)yz=nx(y+z)$. |
| `buildMirror` | If $B=ud=ve$ and $At=u+v$, the pair $y=te,\ z=td$ satisfies $Ayz=B(y+z)$. The proof uses integer polynomial identities. |
| `recoverMirror` | In natural numbers, $\gcd(A,B)=1$ and $Aguv=B(u+v)$ imply $A\mid u+v$. |
| `triple73` | Exact rational equality $4/73=1/20+1/292+1/730$. |
| `triple61` | Exact rational equality $5/61=1/14+1/122+1/427$. |
| `failedResidues` | All four positive divisors of $1387$ are $1\bmod3$. All four positive divisors of $793$ are $1\bmod4$. |
| `weightsSeven` | The positive divisors of $1460$ have multiplicities $(0,2,2,2,2,2,2)$ on residues $0$ through $6$ modulo seven. |
| `weightsNine` | The positive divisors of $854$ have multiplicities $(0,1,1,0,1,2,0,2,1)$ on residues $0$ through $8$ modulo nine. |
| `mirrorOverlap` | For natural counts $(a,b)$ the sum of the two truncated differences and $2\min(a,b)$ equals $a+b$. |
| `signEdge` | If the integers $1$ and $-1$ have equal remainders modulo $d$, then $d\mid2$. |
| `uniformBoundary` | The four positive divisors of $319$ occupy exactly the four residues $1,4,11,14$ modulo $15$. |
| `flipMass` | For rational $p$ and natural $m$, multiplying the share $p/2^m$ by $2^m$ recovers $p$. |
| `crtRows` | The eight integers $1,229,208,436,875,1103,1082,1310$ give the eight prescribed sign vectors modulo $3,19,23$. |
| `scaleTriple` | Replacing $(n,x,y,z)$ by $(cn,cx,cy,cz)$ preserves the cleared three-denominator equation in natural numbers. |
| `firstFive` | For integers satisfying $p=5x-3$, the identity $p+x=3(2x-1)$ gives divisibility by three. |
| `rowDifference` | Every common divisor of $iL-1$ and $jL-1$ divides $j-i$. |
| `inputStrike` | In natural numbers, $p+b=ax$, $q\mid p+b$ and $\gcd(q,a)=1$ imply $q\mid x$. |
| `menuEleven` | Among the divisors of $11+1$, only $3$ is $-1\bmod4$ and only $4$ is $-1\bmod5$. |
| `primeMenu` | Direct trial division of positive candidates from $2$ through $146$ gives the explicit list of eighteen primes congruent to $3\bmod4$. |
| `liftThree` | The integer identity $(r+3t)^3=r^3+9r^2t+27(rt^2+t^3)$ exhibits the multiple of nine in the change of a cube. |
| `cubeNine` | Cubing all nine residues modulo nine gives exactly $0,1,8$ as distinct values. |
| `bannedNine` | Among the nine residues exactly $4$ and $5$ are missing from the sums of three elements of $\{0,1,8\}$. |
| `barycentre` | For integers $x,y,z,b$, the equation $x^3+y^3+z^3=3b$ is equivalent to the vanishing sum of the deviations of the three cubes from $b$. |
| `cubeLine` | For all integers $t,c$, the ordered triple $(t,-t,c)$ represents $c^3$. |
| `noWrap` | For integer quantities with $-3K\le F\le3K$, $-K\le N\le K$ and $q>4K$, divisibility $q\mid F-N$ forces equality $F=N$. |
| `cubeDifference` | The polynomial identity $(x+h)^3-x^3=3hx^2+3h^2x+h^3$ holds over a commutative ring. |
| `cubicReduce` | In a commutative ring, $z^2=az+b$ gives $z^3=(a^2+b)z+ab$. |
| `eliminateZ` | The equations $z^2=az+b$ and $Az+C=0$ imply $C^2+aAC-bA^2=0$ over a commutative ring. The argument includes $A=0$. |
| `slopeChoice` | The integer expressions $(1+1)^2-b^3$ and $(1-1)^2-b^3$ differ by four. |
| `positiveKernel` | The identity $3+4t+(2t^2-1)=2(t+1)^2$ holds over a commutative ring. Nonnegativity uses a separate order. |
| `lineForces` | The only integer solution of $u+v=u+w=v+w=0$ is $(0,0,0)$. |
| `cubicMoment` | The identity $(u+v)^3-3uv(u+v)=u^3+v^3$ holds over a commutative ring. |
| `surfaceFive` | Each of the five targets modulo five receives exactly 25 of the 125 ordered triples under $(x,y,z)\mapsto x^3+y^3+z^3$. |
| `hitMoment` | For rationals $p>0,m,v$, nonnegativity of $v-2mt+pt^2$ for all rational $t$ implies $m^2\le pv$ by evaluation at $t=m/p$. |
| `heightSum` | For a natural upper bound $J$, twice the sum from $1$ to $J$ is $J(J+1)$. |
| `shellCount` | For integral $B$, the difference $(2B+1)^3-(B+1)^3$ is $7B^3+9B^2+3B$. |
| `shellBands` | For natural $B,q,r$, the bounds $q<8B^3$ and $4(2B)^3<r$ imply $q<r$. |
| `shellPrice` | A list of $m$ copies of the rational factor $1-p$ has product $(1-p)^m$. |

**Partial formal coverage.** The manuscript supplies the positivity and denominator bounds for the fraction criterion, recovers the divisor pair from a solution, and proves the entropy and input-menu estimates. The cubic checks cover the modular obstruction, polynomial reductions and numerical or algebraic steps. The general surface count, intersection bound, shell probabilities, independence argument and asymptotic price require their written proofs.

**SHA-256** `3f82b254b2120337e8e908de018d65220b88488076b8573debb54f5970255023`

## Compiler report

```text
'Primorial.MirrorsCubes.clearRow' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.buildMirror' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.recoverMirror' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorsCubes.triple73' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.triple61' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.failedResidues' does not depend on any axioms
'Primorial.MirrorsCubes.weightsSeven' does not depend on any axioms
'Primorial.MirrorsCubes.weightsNine' does not depend on any axioms
'Primorial.MirrorsCubes.mirrorOverlap' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorsCubes.signEdge' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorsCubes.uniformBoundary' does not depend on any axioms
'Primorial.MirrorsCubes.flipMass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.crtRows' does not depend on any axioms
'Primorial.MirrorsCubes.scaleTriple' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.firstFive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.rowDifference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.inputStrike' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorsCubes.menuEleven' does not depend on any axioms
'Primorial.MirrorsCubes.primeMenu' does not depend on any axioms
'Primorial.MirrorsCubes.liftThree' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.cubeNine' does not depend on any axioms
'Primorial.MirrorsCubes.bannedNine' does not depend on any axioms
'Primorial.MirrorsCubes.barycentre' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.cubeLine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.noWrap' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorsCubes.cubeDifference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.cubicReduce' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.eliminateZ' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.slopeChoice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.positiveKernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.lineForces' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.cubicMoment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.surfaceFive' does not depend on any axioms
'Primorial.MirrorsCubes.hitMoment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.heightSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.shellCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.shellBands' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorsCubes.shellPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
```
