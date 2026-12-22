# Chapter 27 · PrimeReadings

**15 December 2026.** The [Lean unit](Checked/PrimeReadings.lean) checks 28 declarations for [Chapter 27, Sections III–VI](../Chapters/CH27.md). Each declaration also compiled separately with only Std imported. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. From this directory run `lean -DwarningAsError=true Checked/PrimeReadings.lean`.

## III · Two readings of one address

| Record | Declaration | Checked scope |
|---|---|---|
| LEM003 | `twoSteps` | At a prime $q\ge3$ the first-zero reading spends $V/q$ of a previous tail $V$. The first-nonzero reading spends $(q-1)T/q$ of a previous tail $T$. |
| | `tailSum` | Induction on the number of terms proves the finite sum of consecutive differences equals the first tail minus the last. |
| PROP003 | `jointWheel` | On all 105 addresses, count the two stopping indices at 3, 5 and 7. Row 1 contains $0,28,6,1$. Column 1 contains $0,14,8,48$. All other entries vanish. Index 4 denotes every address still reading after the first three primes. |
| | `oppositeFirst` | The two first-position tests are complementary on both possible inputs. |

## IV · The range and the code

| Record | Declaration | Checked scope |
|---|---|---|
| THM005 | `greedyStep` | With $0\le v\le V$, subtract $v$ exactly when the residual $r$ is at least $v$. Every residual in $[0,v+V]$ ends in $[0,V]$ and never increases. |
| | `intervalCover` | For a prefix contribution $p$ the two continuation intervals $[p,p+V]$ and $[p+v,p+v+V]$ cover precisely the parent interval when $0\le v\le V$. |
| COR004 | `strictOverlap` | For $v>0$ and $q\ge3$ the tail $(q-1)v$ strictly exceeds the weight $v$. |
| | `safeDecision` | If the bounds enclosing a valid residual have width less than $V-v$, one of the two strict tests succeeds. Either successful test gives a residual in $[0,V]$. |
| THM006 | `codeGap` | For two tails $a,b\in[0,T]$ and $w>T$, the difference $w+a-b$ lies between $w-T>0$ and $w+T$. |
| | `safeDecode` | When the true residual lies at or below $T$ or at or above $w$, an approximation with error less than $(w-T)/2$ selects the correct side of the midpoint. |
| COR005 | `exceptionBounds` | With $T=1/M_m$, the first exception contributes $(q-1)T$. The full mass lies between this value and $qT$. Subtracting $T$ from the first weight gives $(q-2)T$. |
| | `exceptionRatio` | The ratio of the two bounds is $q/(q-1)$ for $q\ge3$ and $T>0$. |
| PROP004 | `booleanFactor` | From $2b\le a$ and $0\le u\le a$, $0\le v\le b$, both signed differences of $u,v$ are at most $2(a-b)$. |
| | `sharpFirst` | With $a=2/3,b=1/3$, both $a-0$ and $1-b$ are twice the positive input difference. |

## V · Continuity at primorial scales

| Record | Declaration | Checked scope |
|---|---|---|
| LEM004 | `childIntervals` | Orders the endpoints of both child intervals and gives the intervening gap $w-T$ when $0<T<w$. |
| | `coverDecay` | If a cover has length $L\ge0$, the next length $2L/q$ is at most $2L/3$ for $q\ge3$. |
| THM007 | `prefixExclusion` | For a first difference with $q\ge5$, any radius $0<r\le T$ falls strictly below any distance of at least $(q-2)T$. |
| | `firstScale` | At the first position a crossing within $1/3$ forces the two residuals to be $0$ and $1/3$. Its input gap exceeds $1/15$. The output gap $2/3-1/3$ is below $2/3$. |
| | `matchedTails` | Two tails in $[0,V]$ after a common prefix differ by at most $V$ in either order. The endpoint tails attain the bound. |
| PROP005 | `signedGap` | With $q\ge5$ and $T>0$, a leading coefficient advantage of at least one with weight $(q-1)T$ leaves a gap at least $(q-3)T>0$ even if the two signed tails differ by $-2T$. |
| | `signedExample` | The kernel checks $4/15-1/15=1/5$, $2/5+2/15=8/15$ and $(8/15)(1-1/7)=16/35$. |
| COR006 | `tailControl` | Two signed difference bounds at most $V$ imply both strict bounds at every tolerance above $V$. |
| | `growthStep` | For $q,z\ge3$, the factor $(1-1/q)z$ is at least two. The written argument takes $z=q^\alpha$ for sufficiently large $q$. |

## VI · Robin’s inequality

| Record | Declaration | Checked scope |
|---|---|---|
| THM008 | `restoreTwo` | Reinstating the missing factor $1-1/2$ in the denominator gives $2B/V$. The application uses $V>0$. |
| | `robinDirection` | For positive $V,E,L$, the strict inequality $2B/V<EL$ holds exactly when $2E^{-1}B/L<V$. The argument uses $E=e^\gamma$ and $L=\log\log n$. |
| COR007 | `extraPrime` | A common positive factor in $B$ and $V$ cancels in $2B/V$. |
| | `recordDivisors` | Direct enumeration through 10080 verifies the factorization, divisor count 72, sum 39312 and ratio $39/10$ by cross multiplication. |
| | `recordWheel` | At $p=7$, the four digit factors give $156/175$. The three odd unit factors give $16/35$. The resulting quotient $2B/V$ equals $39/10$. |

**Partial formal coverage.** The algebra and order checks use rational parameters. The wheel and divisor counts use natural numbers and kernel reduction. The manuscript supplies the probability law from CRT, convergence of both tails, passage from finite steps to infinite constructions, computability arguments, the full optimization over signed sequences, and the real analytic estimates. Robin’s criterion and the [proof of RH](https://alpo.ge/remark.pdf) enter as external theorems. Together they imply the strict bound (83) for every integer above 5040.

**SHA-256** `92c1dab2e5f3be01b9e74ad67fbceebac1b8e506ac7af0610d7469aeedfdf3b4`

## Compiler report

```text
'Primorial.PrimeReadings.twoSteps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.tailSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.jointWheel' does not depend on any axioms
'Primorial.PrimeReadings.oppositeFirst' does not depend on any axioms
'Primorial.PrimeReadings.greedyStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.intervalCover' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.strictOverlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.safeDecision' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.codeGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.safeDecode' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.exceptionBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.exceptionRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.booleanFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.sharpFirst' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.childIntervals' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.coverDecay' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.prefixExclusion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.firstScale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.matchedTails' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.signedGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.signedExample' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.tailControl' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.growthStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.restoreTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.robinDirection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.extraPrime' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeReadings.recordDivisors' does not depend on any axioms
'Primorial.PrimeReadings.recordWheel' depends on axioms: [propext, Classical.choice, Quot.sound]
```
