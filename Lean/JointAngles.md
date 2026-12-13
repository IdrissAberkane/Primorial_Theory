# Chapter 20 · JointAngles

**13 December 2026.** The [Lean unit](Checked/JointAngles.lean) checks 13 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH20.md) uses it in Part E.

**Checked components.** Absorption, frequency spacing, weighted bounds, square differences, the pair denominator and phase, the finite moving interval, reciprocal expansion and the cleared quartet. Formal coverage is partial. Fourier estimates, Cauchy–Schwarz counting and limit laws use the written proofs. The [finite checks](../Certificates/ch20_angles.py) use integer and rational arithmetic.

Run `lean -DwarningAsError=true Checked/JointAngles.lean` in this directory.

**SHA-256** `6060897ad26041dac36c456bcd5e4ebe18c76ffdf0c3537312599caa2f3692c1`

## Compiler report

```text
'Primorial.JointAngles.absorb' depends on axioms: [propext, Quot.sound]
'Primorial.JointAngles.spacing' depends on axioms: [propext, Quot.sound]
'Primorial.JointAngles.weighted' does not depend on any axioms
'Primorial.JointAngles.remaining' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.denominator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.pair_num' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.pair_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.boundary_example' does not depend on any axioms
'Primorial.JointAngles.linear_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.remainder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.two_sums' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.quartet' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointAngles.example_quartet' does not depend on any axioms
```
