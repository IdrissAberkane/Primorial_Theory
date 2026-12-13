# Chapter 23 · MasterWindows

**13 December 2026.** The [Lean unit](Checked/MasterWindows.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part B.

**Checked components.** Boundary rises, interpolation, supporting inequalities, the incomplete turn and its loss, the reference correction, cell contributions under clipping, and extremal quadratics. Formal coverage is partial. Layer decomposition, the optimal choices of intervals, the global clipping argument and the growing-order limit have written proofs. See the [finite checks](../Certificates/ch23_windows.py).

Run `lean -DwarningAsError=true Checked/MasterWindows.lean` in this directory.

**SHA-256** `b0cd238cb29eda9227d10873693049d7a9639ed4b30d18b7005d081c46f762e0`

## Compiler report

```text
'Primorial.MasterWindows.layer_charge' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWindows.chord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWindows.priced_merge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWindows.split_turns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWindows.peak_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWindows.ambient_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWindows.filled_overlap' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWindows.clipping_rank' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWindows.bonus_first' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWindows.price_max' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWindows.resolution_growth' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWindows.clipped_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
```
