# Chapter 21 · WindowDirections

**13 December 2026.** The [Lean unit](Checked/WindowDirections.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH21.md) uses it in Part F.

**Checked components.** Slot translations, overlap and ceiling inequalities, block composition, the cleared small-phase congruence, balancing identities and the four offsets modulo five. The probability laws, asymptotics, Fourier estimates and joint discrepancy bounds use written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch21_directions.py).

Run `lean -DwarningAsError=true Checked/WindowDirections.lean` in this directory.

**SHA-256** `ccddc4f5ed5bf3d964b217f4b127879566aa2e35b2184973ae223cf0bc6603c2`

## Compiler report

```text
'Primorial.WindowDirections.slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.excess' depends on axioms: [propext, Quot.sound]
'Primorial.WindowDirections.overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.later' depends on axioms: [propext, Quot.sound]
'Primorial.WindowDirections.repeat_bound' depends on axioms: [propext, Quot.sound]
'Primorial.WindowDirections.compose' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.recover' depends on axioms: [propext, Quot.sound]
'Primorial.WindowDirections.twoCosts' depends on axioms: [propext, Quot.sound]
'Primorial.WindowDirections.flip' depends on axioms: [propext, Quot.sound]
'Primorial.WindowDirections.squareCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.period_sum' depends on axioms: [propext, Quot.sound]
'Primorial.WindowDirections.small_lifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.doubling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.singleton' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.balanced' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowDirections.five' does not depend on any axioms
```
