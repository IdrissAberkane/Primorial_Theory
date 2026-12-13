# Chapter 14 · WindowCurrent

**13 December 2026.** The [Lean unit](Checked/WindowCurrent.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM008, THM008, PROP008 and COR008.

The proofs cover one-step side tests and counts, the prefix sign via the complementary suffix, an integer incidence sum for arbitrary edge lists, finite depth arithmetic, the V-child residue, the tilted split and overshoot arithmetic, the 64-point excursion example, a logarithmic comparison in integer form and transfer after clearing factors. The weighted limit, the interpretation of the current for infinite depth, the exact dyadic law, the stopping argument and the asymptotic comparison in each phase remain written proofs.

Run `lean -DwarningAsError=true Checked/WindowCurrent.lean` in this directory. The [independent certificate](../Certificates/ch14_window.py) checks concrete positive integers, rational weights, branch probabilities and boundary fluxes.

**SHA-256** `41e8bffb05c4e4d894a4640136713998c3c52ff56cc4413ffbc08dd680e3d9b4`

## Compiler report

```text
'Primorial.WindowCurrent.upper_side' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowCurrent.lower_side' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowCurrent.both_counts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowCurrent.suffix_charge' depends on axioms: [propext, Quot.sound]
'Primorial.WindowCurrent.boundary_step' depends on axioms: [propext]
'Primorial.WindowCurrent.boundary_sum' depends on axioms: [propext, Quot.sound]
'Primorial.WindowCurrent.missing_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowCurrent.invisible_child' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowCurrent.depth_increment' depends on axioms: [propext, Quot.sound]
'Primorial.WindowCurrent.tilted_split' depends on axioms: [propext, Quot.sound]
'Primorial.WindowCurrent.overshoot' depends on axioms: [propext, Quot.sound]
'Primorial.WindowCurrent.sample_excursions' does not depend on any axioms
'Primorial.WindowCurrent.mean_gap' does not depend on any axioms
'Primorial.WindowCurrent.cap_transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
```
