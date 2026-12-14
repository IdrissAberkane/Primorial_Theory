# Chapter 23 · Parking

**14 December 2026.** The [Lean unit](Checked/Parking.lean) checks 19 finite components of [Part L](../Chapters/CH23.md#maxwells-demon) in Lean 4.36.0 with Std.

- CH23.LEM013 and CH23.PROP013 cover escape counting, fibre pairs, balancing, the integer minimum and the two spectral weights.
- CH23.THM018 covers the interval variance, a two-term square identity, the inverse bound and vertical factors.
- CH23.THM019 and CH23.COR015 cover telescoping, overlap accounting, conditional counts, the two edges and complementation.
- CH23.THM020 covers the ternary grid and deletion counts.

The discrete Fourier argument, entropy comparisons, ACV interpretation and limiting statements are written proofs. The snippets check arithmetic within them.

Run `lean -DwarningAsError=true Checked/Parking.lean` here.

**SHA-256** `5e4097aff2aff0c043b24558a683071af4b7647e55ae220eec8a3c34d8205c4f`

## Compiler report

```text
'Primorial.Parking.escape' depends on axioms: [propext, Quot.sound]
'Primorial.Parking.paired_counts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.smoothing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.min_variance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.shadow_partition' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.squarefree_weight' depends on axioms: [propext, Quot.sound]
'Primorial.Parking.interval_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.cauchy_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.rise' depends on axioms: [propext, Quot.sound]
'Primorial.Parking.vertical_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.chain' depends on axioms: [propext, Quot.sound]
'Primorial.Parking.overlap' depends on axioms: [propext, Quot.sound]
'Primorial.Parking.conditional_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.between_tiles' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.phase_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.Parking.retained' depends on axioms: [propext, Quot.sound]
'Primorial.Parking.missing' depends on axioms: [propext, Classical.choice, Quot.sound]
```
