# Chapter 16 · DirectionalGaps

**13 December 2026.** The [Lean unit](Checked/DirectionalGaps.lean) checks 17 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part D.

**Checked components.** Cyclic spacing, coverage thresholds and arithmetic of unit directions. Formal coverage is partial. The [finite checks](../Certificates/ch16_gaps.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/DirectionalGaps.lean` in this directory.

**SHA-256** `3f1843b90dd3b14719a717d1cc2f2b7d84df5a67f3285efc7fe816fa9ff1c63a`

## Compiler report

```text
'Primorial.DirectionalGaps.interval_hit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DirectionalGaps.last_start' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DirectionalGaps.split_gap' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.visits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DirectionalGaps.count_indices' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.gap_window' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.deficit_step' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.layer_cost' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.lap_shift' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.balanced_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DirectionalGaps.phase_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DirectionalGaps.floor_phase' depends on axioms: [propext]
'Primorial.DirectionalGaps.min_growth' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.fringe' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DirectionalGaps.strict_gain' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.one_short' depends on axioms: [propext, Quot.sound]
'Primorial.DirectionalGaps.thirteen' does not depend on any axioms
```
