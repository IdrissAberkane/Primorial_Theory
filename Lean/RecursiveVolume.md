# Chapter 16 · RecursiveVolume

**13 December 2026.** The [Lean unit](Checked/RecursiveVolume.lean) checks 17 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part H.

**Checked components.** Legality guards, branch loss, distinct digits and the two-level threshold. Formal coverage is partial. The [finite checks](../Certificates/ch16_recursive.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/RecursiveVolume.lean` in this directory.

**SHA-256** `6e3fef14cff9d440bd139405885d30ecff1ff47d375c701cb46f39957c5d8f53`

## Compiler report

```text
'Primorial.RecursiveVolume.halve_shift' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.halve_guard' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.transported' depends on axioms: [propext]
'Primorial.RecursiveVolume.phase_count' does not depend on any axioms
'Primorial.RecursiveVolume.heavy_min' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.child_min' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.monotone_step' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.adjacent_caps' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.suffix_test' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.radix_next' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.digit_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RecursiveVolume.full_rows' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.two_hit_arithmetic' depends on axioms: [propext]
'Primorial.RecursiveVolume.one_survives' depends on axioms: [propext, Quot.sound]
'Primorial.RecursiveVolume.marginal_case' depends on axioms: [propext]
'Primorial.RecursiveVolume.gap_at_six' does not depend on any axioms
'Primorial.RecursiveVolume.hard_rows' does not depend on any axioms
```
