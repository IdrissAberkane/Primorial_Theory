# Chapter 21 · WindowProjection

**13 December 2026.** The [Lean unit](Checked/WindowProjection.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH21.md) uses it in Part A.

**Checked components.** The unit covers signed event and slice counts, the polynomial identity for a peak, the range of candidate replacements, nearest-integer inequalities, cluster diameter, the quarter bound, the next half-integer and two examples. Formal coverage is partial. Maximization over real scales, asymptotics over primes and the general conditioning argument use written proofs. See the [finite checks](../Certificates/ch21_projection.py) for numerical comparisons.

Run `lean -DwarningAsError=true Checked/WindowProjection.lean` in this directory.

**SHA-256** `177cbb3ecb14dfa8b24a4c380bf0b0e9ee1a3c3fc756eef26d073adec79182d6`

## Compiler report

```text
'Primorial.WindowProjection.mask_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.slice_excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.slice_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.peak_defect' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.reciprocal_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.strip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.near_left' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.near_right' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.cluster_diameter' depends on axioms: [propext, Quot.sound]
'Primorial.WindowProjection.quarter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.next_half' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowProjection.example_peak' does not depend on any axioms
'Primorial.WindowProjection.example_pair' does not depend on any axioms
```
