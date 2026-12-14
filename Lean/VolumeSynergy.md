# Chapter 23 · VolumeSynergy

**14 December 2026.** The [Lean unit](Checked/VolumeSynergy.lean) checks 25 finite components of [Part O](../Chapters/CH23.md#mixing-audit) in Lean 4.36.0 with Std.

- CH23.THM031 and CH23.THM032 cover telescoping, splits of the quadratic energy, lengths of levels and the extrema of two cyclic bounds.
- CH23.THM033 and CH23.PROP017 cover consecutive translations, the diagonal boundary, the first two active axes and the triangle counts.
- CH23.THM034 and CH23.THM035 cover the tile inequality, the exchange coefficient, the two-stage clock conservation identity and support loss.
- CH23.COR018 covers an exponent shift and the two terms in a product comparison.
- CH23.THM036 and CH23.COR019 cover the tilt numerator, two prices, orientation, the fixed-axis polynomial and the strict early-product gap.

The probabilistic, analytic and general counting theorems have written proofs. These integer identities verify components only.

Run `lean -DwarningAsError=true Checked/VolumeSynergy.lean` here.

**SHA-256** `6f2e513a3d5cacbda7fac5bce6777cf58171c20b0f3ce65a6fe69caac5217ba9`

## Compiler report

```text
'Primorial.VolumeSynergy.split_loss' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeSynergy.path_loss' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeSynergy.split_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.level_scale' depends on axioms: [propext]
'Primorial.VolumeSynergy.half_turn' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.hellinger_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.slide' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeSynergy.balanced_even' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.diagonal_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.first_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.mixed_edge' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeSynergy.triangular_counts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.tile_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.clock_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.joint_example' does not depend on any axioms
'Primorial.VolumeSynergy.phase_graph' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeSynergy.fibre_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.graph_support' depends on axioms: [propext]
'Primorial.VolumeSynergy.angle_carry' depends on axioms: [propext]
'Primorial.VolumeSynergy.repeat_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.tilt_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.tilt_example' does not depend on any axioms
'Primorial.VolumeSynergy.orientation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.fixed_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeSynergy.early_gap' depends on axioms: [propext, Quot.sound]
```
