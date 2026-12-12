# Chapter 10 · PrimeSchedule

**12 December 2026.** The [Lean unit](Checked/PrimeSchedule.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH10.md) uses it for CH10.LEM004, THM005, COR002, PROP004 and COR003.

The signed finite difference and telescoping identities use integer entries. The weighted charge comparison and chord step use cleared nonnegative integer data. Kernel checks of powers, the affine V recurrence and its iterations support the two pooling arguments. The real chain rule, convexity, limiting construction and Fourier asymptotics are in the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/PrimeSchedule.lean` in this directory. The [finite tests](../Certificates/ch10_schedule.py) check actual CRT distributions and waits.

**SHA-256** `a25f44050bc222e4b040f3f517ae2caa83b80b28408536b8cf6b13cbeab7fcea`

## Compiler report

```text
'Primorial.PrimeSchedule.gain_drop' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeSchedule.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeSchedule.collect' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeSchedule.hidden' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeSchedule.chord' depends on axioms: [propext]
'Primorial.PrimeSchedule.support_bound' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeSchedule.survivor' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeSchedule.mode_power' depends on axioms: [propext]
'Primorial.PrimeSchedule.powers_drop' does not depend on any axioms
'Primorial.PrimeSchedule.four_axis' depends on axioms: [propext]
'Primorial.PrimeSchedule.contraction_split' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeSchedule.signed_row' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimeSchedule.phase_mass' depends on axioms: [propext, Quot.sound]
'Primorial.PrimeSchedule.phase_iter' depends on axioms: [propext]
```
