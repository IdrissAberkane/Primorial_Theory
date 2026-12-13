# Chapter 15 · PhysicalShield

**13 December 2026.** The [Lean unit](Checked/PhysicalShield.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM008, THM008, PROP008 and COR008.

The unit checks one-bit shifts, seed parities, the peak budget, a machine arithmetic bound, several induction steps and the final cleared inequalities. The exhaustive first-hit induction, grouped parity sums and interval enclosures are separate calculations. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/PhysicalShield.lean` in this directory. The [finite certificate](../Certificates/ch15_shield.py) supplies independent numerical checks.

**SHA-256** `f252e850191826a0a1af1be1a53226fd066784493305cf43d58c30c0e0a3a107`

## Compiler report

```text
'Primorial.PhysicalShield.even_shift' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.odd_shift' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.v_excluded' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.seeds' does not depend on any axioms
'Primorial.PhysicalShield.large_power' does not depend on any axioms
'Primorial.PhysicalShield.peak_budget' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.first_hit' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.guard' does not depend on any axioms
'Primorial.PhysicalShield.prefilter' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.budget' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.residue_step' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalShield.drop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalShield.geometric' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalShield.threshold' does not depend on any axioms
'Primorial.PhysicalShield.total_missing' does not depend on any axioms
```
