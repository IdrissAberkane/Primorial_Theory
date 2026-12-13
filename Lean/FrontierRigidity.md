# Chapter 24 · FrontierRigidity

**13 December 2026.** The [Lean unit](Checked/FrontierRigidity.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part D.

**Checked components.** The unit covers affine transport at the cut, the vertical quotient, block bounds, the run invariant, simplex slack and the cleared moment equations. The full digit argument, generating function, coupling and distribution limits have written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch24_rigidity.py) for exact arithmetic examples.

Run `lean -DwarningAsError=true Checked/FrontierRigidity.lean` in this directory.

**SHA-256** `cd82c9f9c34bdc18d186402a8e6f47145ab44aad628ca68d195741b8d82ea031`

## Compiler report

```text
'Primorial.FrontierRigidity.affine_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.vertical_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.block_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.transitions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.binary_block' does not depend on any axioms
'Primorial.FrontierRigidity.pump_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.run_invariant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.binary_ceiling' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRigidity.one_horizontal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.slack' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRigidity.rounding' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.simplex_gap' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRigidity.scaled_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRigidity.mean_identity' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRigidity.variance_identity' depends on axioms: [propext, Quot.sound]
```
