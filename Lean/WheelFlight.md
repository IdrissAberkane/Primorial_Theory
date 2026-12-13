# CH09 · A bounded phase forces the exact Mersenne target

**13 December 2026.** [WheelFlight.lean](Checked/WheelFlight.lean) checks 25 declarations for CH09.THM021 in [Chapter 9](../Chapters/CH09.md) using Lean 4.36.0 and bundled Std. The definition `Hit v x` builds exactly the reduced positive odd ACV endpoints from 1 at a ceiling of $v$ Vs. It puts any unused allowance on the empty word, excludes $C(1)$ and charges one for V. The predicates `Early` and `Covered` bound the value at the endpoint. Intermediate values are unrestricted.

- **Three possible representatives.** For $q\equiv1\pmod4$ and $q>1$, `three_lifts` and `fork` identify the odd residues $-1\bmod q$ strictly below $8q-1$ and the three images of $z=(3q-1)/2$ under C, VA and V in chronological order. By `peel_A` and `peel_V`, either upper image gives back the parent $z$ with a spare V. The result `merge` produces $2q-1$ within the original allowance.
- **General equivalence.** By induction, `descent` gives the same reachability at each V ceiling for $2\cdot3^r n-1$ and $2\cdot2^r n-1$ for every $n>0$. With $q=3^{2t}$ and $t>0$, `early_iff` proves that one early representative exists exactly when $2^{2t+1}-1$ is reached. The corollary `wheel81` gives $31,41,27$ from any full wheel below 647.
- **Checking an actual wheel.** The backward procedure `cost` counts Vs when it gets to 1 within the given number of letters. If it returns a value $k$, `cost_iff` proves that the endpoint is reachable precisely for ceilings $v\ge k$. No assertion of termination on every odd input is required. The table certificate `table_sound` checks the parity, residue, endpoint ceiling and V expenditure of one witness at each of the 81 residues.
- **Independent implication.** The six-V list `reps6` has maximum 647. At eight Vs `rep8` replaces its entries in positions $10,40,71,80$ by $91,283,395,161$. The new maximum is 513. The proof of `eight` uses at most 42 letters for each entry, stopping by the arrival at 161. Thus `flight` can deduce reachability of 31 and 27 from this bounded wheel without checking either target as a representative. Independently, `first31` and `first27` compute the exact cost of eight Vs by peeling 46 and 48 letters.
- **Sharp thresholds.** Substituting 27 for 513 and 137 for 461 gives the wheel `eight_low` through 453. At phase 48, the only smaller odd candidates are 129 and 291. Their V costs are 9 and 10. Consequently `obstruction48` rules out any smaller bound at eight Vs. Through seven Vs, `threshold` rules out any bound below 647 using `wheel81` and the exclusion of 31. The theorem `sharp` establishes all three minima $647,647,453$ at six, seven and eight Vs.

Run `lean -DwarningAsError=true Checked/WheelFlight.lean` in this directory.

SHA-256 `dca816c8da45439ecbe184055204c030e4a9ed5b77759b4476b36e238e74ef9f`

## Verification output

```text
'Primorial.WheelFlight.Hit.odd' depends on axioms: [propext, Quot.sound]
'Primorial.WheelFlight.Hit.extra' does not depend on any axioms
'Primorial.WheelFlight.peel_A' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.peel_V' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.even_wheel' depends on axioms: [propext, Quot.sound]
'Primorial.WheelFlight.three_lifts' depends on axioms: [propext, Quot.sound]
'Primorial.WheelFlight.fork' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.merge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.descent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.early_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.wheel81' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.numbers' does not depend on any axioms
'Primorial.WheelFlight.peel_C' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.cost_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.table_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.six' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.eight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.flight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.first31' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.first27' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.eight_low' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.obstruction48' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.seven' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WheelFlight.sharp' depends on axioms: [propext, Classical.choice, Quot.sound]
```
