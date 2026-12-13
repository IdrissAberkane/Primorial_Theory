# CH09 · Chaining the two phase intervals

**13 December 2026.** [PhaseFold.lean](Checked/PhaseFold.lean) checks 25 integer and interval results with Lean 4.36.0 and bundled Std. Formal coverage of [Chapter 9](../Chapters/CH09.md) is partial.

- **CH09.THM016.** `conjugacy`, `pair` and `ratio` relate the child phases to the clock $Z(y)=3y+1$. The induction `half_power` proves that $2^q+1$ is divisible by $3q$ at $q=3^r$. The matching and reflection identities clear the factors of three before reducing the modulus. `balanced_product` checks the quadratic identity at the central input. For adjacent launches, `cost` includes the one extra V needed to start the A interval. `cover` proves the exact threshold $\max(d-1,q-d)$ for $0<d<q$, `coincident` treats zero, `half` characterizes the minimal cut at odd size and `cut` proves that the two selected pieces partition the wheel.
- **CH09.THM017.** `linear_power` proves the first-order expansion whenever the square of the increment vanishes modulo the chosen modulus. `lift_sum`, `steer_sum` and `lift_target` verify the two-index congruence, with $a,b$ representing the two $Z$ coordinates. `steer` gives the quotient and remainder construction.
- **CH09.COR006.** `cube_coefficient` relates the powers of 4 and 64. `C_slope` and `C_shift` transfer a prescribed slope to the output of C using the input lift. `final_phase` gives the divisibility test for either terminal letter, `distinct_births` separates the two integer outputs and `birth_cap` checks the two tail allowances.

The manuscript proves the clock periods, availability and choice of the arithmetic inputs, the global budget estimates and the distinct counts for the selected families.

Run `lean -DwarningAsError=true Checked/PhaseFold.lean` in this directory.

SHA-256 `f3efe9e6d57acab5b7aecbe3d33e92407695a943696ec80e45e30e2edb63a131`

## Verification output

```text
'Primorial.PhaseFold.conjugacy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.half_power' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.match_inputs' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseFold.match_lift' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseFold.reflection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.reflected_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.mirror_indices' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.balanced_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.cover' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseFold.coincident' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseFold.half' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.cut' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseFold.lift_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.steer_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.lift_target' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.linear_power' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.cube_coefficient' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.C_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.C_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.steer' depends on axioms: [propext]
'Primorial.PhaseFold.final_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseFold.distinct_births' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseFold.birth_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
```
