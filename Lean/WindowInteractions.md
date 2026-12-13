# Chapter 21 · WindowInteractions

**13 December 2026.** The [Lean unit](Checked/WindowInteractions.lean) checks 14 theorems under Lean 4.36.0 with Std. [Part E](../Chapters/CH21.md) uses these components for the labelled window law.

**Checked components.** Two-coordinate expansion, the labelled XOR example, multiplication of truncated blocks, signed costs, a three-position omitted sum, the first terms of the geometric depth budget, a cubic moment and a product obstruction with its band example. Formal coverage is partial. The norm estimates on arbitrary tensors, prime estimates and asymptotic threshold have written proofs. See the [finite checks](../Certificates/ch21_interactions.py).

Run `lean -DwarningAsError=true Checked/WindowInteractions.lean` in this directory.

**SHA-256** `2bb705e00eaa0ea342db891d4c2468fce692b5731a8a62f14049cfd6f888709d`

## Compiler report

```text
'Primorial.WindowInteractions.anchored' depends on axioms: [propext, Quot.sound]
'Primorial.WindowInteractions.paired_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.xor_example' does not depend on any axioms
'Primorial.WindowInteractions.truncation_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.cost_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.cost_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.omitted_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.cost_example' does not depend on any axioms
'Primorial.WindowInteractions.block_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.geometric_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.third_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowInteractions.cutoff_product' depends on axioms: [propext, Quot.sound]
'Primorial.WindowInteractions.three_labels' depends on axioms: [propext, Quot.sound]
'Primorial.WindowInteractions.band_example' does not depend on any axioms
```
