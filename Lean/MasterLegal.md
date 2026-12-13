# Chapter 23 · MasterLegal

**13 December 2026.** The [Lean unit](Checked/MasterLegal.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part F.

**Checked components.** Affine composition and shifts, cost of the two completions, lift multiplicities, loss from absent records, normalized contrast, price exchanges, clock and bit bounds. The carrier bijection, distributional optimization and asymptotic threshold have written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch23_legal.py) for exact launch, budget and wait comparisons.

Run `lean -DwarningAsError=true Checked/MasterLegal.lean` in this directory.

**SHA-256** `3ee6c98f14079c5fa36527db8bf4e67c0e150941af83032af5ea6ca96d0e9c16`

## Compiler report

```text
'Primorial.MasterLegal.affine_join' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterLegal.class_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterLegal.completion_cost' does not depend on any axioms
'Primorial.MasterLegal.uniform_lifts' depends on axioms: [propext]
'Primorial.MasterLegal.equalize' depends on axioms: [propext]
'Primorial.MasterLegal.hard_tail' depends on axioms: [propext, Quot.sound]
'Primorial.MasterLegal.contrast' does not depend on any axioms
'Primorial.MasterLegal.cheap_first' depends on axioms: [propext, Quot.sound]
'Primorial.MasterLegal.surplus' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterLegal.marginal_price' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterLegal.example_budget' does not depend on any axioms
'Primorial.MasterLegal.hit_clock' depends on axioms: [propext, Quot.sound]
'Primorial.MasterLegal.split_clock' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterLegal.stage_bits' depends on axioms: [propext, Classical.choice, Quot.sound]
```
