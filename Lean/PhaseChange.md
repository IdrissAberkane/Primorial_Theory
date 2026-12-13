# Chapter 13 · PhaseChange

**13 December 2026.** The [Lean unit](Checked/PhaseChange.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM003, THM003, PROP003 and COR003.

The unit checks the point test for a commuting observation, pair polarization, decoding of lists of any fixed length, majority and repair inequalities, and the complete frequency exchange modulo seventeen. The full CRT hierarchy classification, simultaneous extension argument and characterization of real quadratic forms are written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/PhaseChange.lean` in this directory. The [finite certificate](../Certificates/ch13_change.py) supplies independent numerical checks.

**SHA-256** `76cd5b0f2bc73514b4ad86dcc73bc2f3952cb3f44d55eaba1f8d706c4a445e02`

## Compiler report

```text
'Primorial.PhaseChange.square' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseChange.test' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseChange.square_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseChange.pair_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseChange.first_bit' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseChange.decode' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseChange.collision' does not depend on any axioms
'Primorial.PhaseChange.mass_pair' depends on axioms: [propext]
'Primorial.PhaseChange.square_cell' depends on axioms: [propext]
'Primorial.PhaseChange.majority' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseChange.heavy_bound' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseChange.conflict' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseChange.double_orbit' does not depend on any axioms
'Primorial.PhaseChange.sign_orbit' does not depend on any axioms
'Primorial.PhaseChange.triple_switch' does not depend on any axioms
'Primorial.PhaseChange.acv_switch' does not depend on any axioms
'Primorial.PhaseChange.three_order' does not depend on any axioms
'Primorial.PhaseChange.exchange' depends on axioms: [propext, Quot.sound]
```
