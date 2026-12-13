# Chapter 16 · AffineFibres

**13 December 2026.** The [Lean unit](Checked/AffineFibres.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part E.

**Checked components.** Character sums, lifts, integer deficits and an extremal slice. Formal coverage is partial. The [finite checks](../Certificates/ch16_slices.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/AffineFibres.lean` in this directory.

**SHA-256** `943a9701fe99162b9feaf782d457cbfa18b36c41fee11f0875da519d75516abd`

## Compiler report

```text
'Primorial.AffineFibres.mode' depends on axioms: [propext]
'Primorial.AffineFibres.mode_closes' depends on axioms: [propext, Quot.sound]
'Primorial.AffineFibres.mode_obstruction' depends on axioms: [propext, Quot.sound]
'Primorial.AffineFibres.kernel_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AffineFibres.full_lift' depends on axioms: [propext, Quot.sound]
'Primorial.AffineFibres.prime_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AffineFibres.counts' does not depend on any axioms
'Primorial.AffineFibres.doubled' depends on axioms: [propext]
'Primorial.AffineFibres.joint_excess' does not depend on any axioms
'Primorial.AffineFibres.deficit' depends on axioms: [propext, Quot.sound]
'Primorial.AffineFibres.one_move' depends on axioms: [propext]
'Primorial.AffineFibres.improvement' depends on axioms: [propext, Quot.sound]
'Primorial.AffineFibres.balanced' depends on axioms: [propext]
'Primorial.AffineFibres.strict_threshold' depends on axioms: [propext, Quot.sound]
'Primorial.AffineFibres.threshold_attained' does not depend on any axioms
```
