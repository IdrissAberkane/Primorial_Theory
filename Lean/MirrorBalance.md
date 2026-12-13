# Chapter 13 · MirrorBalance

**13 December 2026.** The [Lean unit](Checked/MirrorBalance.lean) checks 20 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM004, CH13.THM004, CH13.PROP004 and CH13.COR004.

The unit proves the integral square expansion, overlap and centre-coset formulas, the adjacent signed test on periodic integer arrays, block sign invariance and one modulus-15 comparison. It checks the shifted affine identities, the opposite parity test, conditioning arithmetic, the lag threshold and the twelve distinct shifted frequencies modulo 81. The Fourier inversion, primitive root argument, general valuation estimates, uniformity on cosets and dimension calculation have written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/MirrorBalance.lean` in this directory. The [finite certificate](../Certificates/ch13_mirror.py) checks all arrays with entries 0, 1 or 2 at moduli 2 through 9, the two positive densities modulo 15 and the complete unpruned ACV columns from 1 at depths one through five and precisions one through four.

**SHA-256** `32d8dbca1fe419b598ca371dd94f39be8f85a15eeb18e3fc72e9a4769bc8d4ce`

## Compiler report

```text
'Primorial.MirrorBalance.profile_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.mirror_overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.centre_coset' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorBalance.signed_cancellation' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorBalance.unit_period' does not depend on any axioms
'Primorial.MirrorBalance.adjacent_signed' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorBalance.sign_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.one_centre' does not depend on any axioms
'Primorial.MirrorBalance.shifted_increment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.shifted_column' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.aligned_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.opposite_sign' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorBalance.scaled_progression' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.orbit_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.lag_digit' depends on axioms: [propext, Quot.sound]
'Primorial.MirrorBalance.shifted_parity' depends on axioms: [propext]
'Primorial.MirrorBalance.balanced_signs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorBalance.all_tracks' does not depend on any axioms
'Primorial.MirrorBalance.distinct_tracks' does not depend on any axioms
'Primorial.MirrorBalance.repeat_three' does not depend on any axioms
```
