# CH09 · Signed digits and the product of moments

**13 December 2026.** [RollBound.lean](Checked/RollBound.lean) checks eight components with Lean 4.36.0 and bundled Std. Formal coverage of [Chapter 9](../Chapters/CH09.md) is partial.

- **CH09.THM019.** In a list of signs, `true` denotes a negative coefficient. `flip` complements the ordinary digit when its coefficient is negative. `signed_box` proves by quotient and remainder that for every sign list of length $n$ and positive radix $D$, every integer from zero through $D^n-1$ is a signed sum of the place values with digits in $[0,D)$, translated by the fixed sum of $(D-1)D^i$ over negative positions.
- **CH09.THM020.** `clear_X` and `three_steps` check the affine recurrence for $Z(x)=3x+1$ and the expansion for three letters. In `three_steps`, $u$ multiplies the initial coordinate by the first V run. The factors $a,b,c$ each include one X and its following V run. `append_moment`, `stretch_moment` and `double_moment` verify the product factor $3^{hj}+3^dw$ at any moment order $j$. Each pair holds an integral coefficient and the argument raised to power $j$. At a fixed ternary precision, inverse powers of two can be represented by integers before reducing the identity modulo that precision. `first_digit` verifies that the perturbation $q(u+3t)$ is divisible by $q$ and indivisible by $3q$ if $q>0$ and $u$ is a unit modulo three.

The choice of wait indices and legal lifts, the valuation estimates and the resulting cost bounds use the written proofs.

Run `lean -DwarningAsError=true Checked/RollBound.lean` in this directory.

SHA-256 `a0abc01790562f4de479bcecdeabed5026a8f460d68c8472c0ff42543d3da191`

## Verification output

```text
'Primorial.RollBound.clear_X' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollBound.three_steps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollBound.flip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollBound.signed_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollBound.append_moment' depends on axioms: [propext, Quot.sound]
'Primorial.RollBound.stretch_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollBound.double_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollBound.first_digit' depends on axioms: [propext, Classical.choice, Quot.sound]
```
