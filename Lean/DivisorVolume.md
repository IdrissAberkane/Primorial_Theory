# Chapter 16 · DivisorVolume

**13 December 2026.** The [Lean unit](Checked/DivisorVolume.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part F.

**Checked components.** Exponent clipping, scaled cancellation, unit counts and total variation. Formal coverage is partial. The [finite checks](../Certificates/ch16_divisors.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/DivisorVolume.lean` in this directory.

**SHA-256** `38801cf9cad75d64f7989a5b363fb5e62801fe572d5f921a9fc81293b1f7f901`

## Compiler report

```text
'Primorial.DivisorVolume.clip_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DivisorVolume.clip_top' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DivisorVolume.saturated_length' depends on axioms: [propext, Quot.sound]
'Primorial.DivisorVolume.cancel_scaled_residue' depends on axioms: [propext]
'Primorial.DivisorVolume.floor_sum' depends on axioms: [propext, Quot.sound]
'Primorial.DivisorVolume.unit_floor' depends on axioms: [propext]
'Primorial.DivisorVolume.no_zero' depends on axioms: [propext, Quot.sound]
'Primorial.DivisorVolume.vertex_floor' does not depend on any axioms
'Primorial.DivisorVolume.units15' does not depend on any axioms
'Primorial.DivisorVolume.counts15' does not depend on any axioms
'Primorial.DivisorVolume.floor15' does not depend on any axioms
'Primorial.DivisorVolume.tail_comparison' depends on axioms: [propext, Quot.sound]
'Primorial.DivisorVolume.interiors' depends on axioms: [propext, Quot.sound]
'Primorial.DivisorVolume.final_step' depends on axioms: [propext, Quot.sound]
'Primorial.DivisorVolume.last_prime' depends on axioms: [propext, Quot.sound]
```
