# Chapter 15 · SpectralSurvival

**13 December 2026.** The [Lean unit](Checked/SpectralSurvival.lean) checks 20 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM004, THM004, PROP004 and COR004.

The unit checks the squared pair loss for arbitrary integer lists, the radix expansion step, strict decrease of squared counts on balancing, the equal-overlap calculation, differences of residue sets modulo seven, and the nine-label example including the integer tilt. General real and spectral comparisons, the prime-field count and the conditional entropy minimax argument rely on the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/SpectralSurvival.lean` in this directory. The [finite certificate](../Certificates/ch15_spectrum.py) independently verifies the enumerations.

**SHA-256** `43a4526e63a8d41869f6ede4ec8da26e2ac7fdf4a05f2f21556b751b1cbdf661`

## Compiler report

```text
'Primorial.SpectralSurvival.pooled_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.row_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.pair_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.product_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.radix_step' depends on axioms: [propext]
'Primorial.SpectralSurvival.radix_bound' depends on axioms: [propext, Quot.sound]
'Primorial.SpectralSurvival.clip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.balanced_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.boundary_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.nine_labels' does not depend on any axioms
'Primorial.SpectralSurvival.incidence_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.norm_test' depends on axioms: [propext, Quot.sound]
'Primorial.SpectralSurvival.square_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.flat_differences' does not depend on any axioms
'Primorial.SpectralSurvival.adjacent_differences' does not depend on any axioms
'Primorial.SpectralSurvival.no_flat_nine' depends on axioms: [propext, Quot.sound]
'Primorial.SpectralSurvival.event_under' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpectralSurvival.event_over' depends on axioms: [propext, Quot.sound]
'Primorial.SpectralSurvival.tilt_mass' does not depend on any axioms
'Primorial.SpectralSurvival.tilt_gap' does not depend on any axioms
```
