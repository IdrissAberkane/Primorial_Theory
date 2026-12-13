# Chapter 24 · FrontierDetection

**13 December 2026.** The [Lean unit](Checked/FrontierDetection.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part H.

**Checked components.** Cell cancellation, refinement, the root comparison, seed weights, strict thresholds and cutoff algebra. Infinite sums and rates use the written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch24_detection.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/FrontierDetection.lean` in this directory.

**SHA-256** `b6d6d8d1515188bfa9795105925707f688908864ed448b0f4ae6e7b6f725abcb`

## Compiler report

```text
'Primorial.FrontierDetection.cell_loss' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDetection.finer' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDetection.root_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDetection.lost_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDetection.cell_enclosure' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDetection.odd_cell' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDetection.vertical' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDetection.seed' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDetection.strict_prefix' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDetection.last_excluded' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDetection.late_split' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDetection.finite_example' does not depend on any axioms
```
