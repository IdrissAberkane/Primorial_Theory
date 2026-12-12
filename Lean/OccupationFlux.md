# Chapter 11 · OccupationFlux

**12 December 2026.** [The Lean unit](Checked/OccupationFlux.lean) checks 16 theorems under Lean 4.36.0 using Std for [Chapter 11](../Chapters/CH11.md), CH11.LEM007, THM007, PROP007 and COR007.

The integer identities verify the V, A and C changes of coordinate, the tail indicator jump and the increment of a clipped count. Rational algebra verifies the local balance identity, the root correction, the layer equations and the additive entropy identities after logarithms have been split. The infinite sums, covariance limits and real entropy bounds use the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/OccupationFlux.lean` in this directory. The [certificate](../Certificates/ch11_flux.py) checks exact finite variants with their boundary corrections and nine numerical entropy comparisons.

**SHA-256** `7e5dacf27ae036b483a406a7706408792562cbed36b0201d73a8e5b1bdaa7a89`

## Compiler report

```text
'Primorial.OccupationFlux.Vscale' depends on axioms: [propext, Quot.sound]
'Primorial.OccupationFlux.Ascale' depends on axioms: [propext, Quot.sound]
'Primorial.OccupationFlux.Cscale' depends on axioms: [propext, Quot.sound]
'Primorial.OccupationFlux.incoming' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.root_loop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.cov_adjust' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.cut' depends on axioms: [propext, Quot.sound]
'Primorial.OccupationFlux.clip' depends on axioms: [propext, Quot.sound]
'Primorial.OccupationFlux.layer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.first_birth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.joint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.split_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.binary_chain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OccupationFlux.conditional_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
```
