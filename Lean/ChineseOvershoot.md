# Chapter 23 · ChineseOvershoot

**14 December 2026.** The [Lean unit](Checked/ChineseOvershoot.lean) checks 22 finite components of [Part P](../Chapters/CH23.md#chinese-overshoot) in Lean 4.36.0 with Std.

- CH23.THM037–038 cover a prefix, a refinement, a square entry and the Peano boundary polynomial.
- CH23.PROP018 and CH23.THM039 cover the example at 30, the successor and the inverse congruence with a strict upper-side condition.
- CH23.THM040–041 and CH23.PROP019 cover exponential weights, the centred primitive, the reflected area and count inequalities.
- CH23.THM042–043 cover doubling, the polynomial bound for a hybrid coefficient and a divisor expansion.
- CH23.THM044–045 cover product differences, resonance, the budget inequality and a joint excess.

The probabilistic, analytic and general counting theorems have written proofs. These integer identities verify components only.

Run `lean -DwarningAsError=true Checked/ChineseOvershoot.lean` here.

**SHA-256** `94075b9938f73674c4e1b892847a739124c91dd39ed471d22ff296bfa4ce0365`

## Compiler report

```text
'Primorial.ChineseOvershoot.clip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.refine' depends on axioms: [propext, Quot.sound]
'Primorial.ChineseOvershoot.entry' depends on axioms: [propext, Quot.sound]
'Primorial.ChineseOvershoot.boundary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.thirty' does not depend on any axioms
'Primorial.ChineseOvershoot.successor' depends on axioms: [propext, Quot.sound]
'Primorial.ChineseOvershoot.mirror' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.flip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.offset' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.reverse_weight' depends on axioms: [propext]
'Primorial.ChineseOvershoot.primitive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.telescoping' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.area' depends on axioms: [propext, Quot.sound]
'Primorial.ChineseOvershoot.retention' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.moments' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.doubling' depends on axioms: [propext, Quot.sound]
'Primorial.ChineseOvershoot.hybrid_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.expansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.fibre_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.resonance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ChineseOvershoot.information' depends on axioms: [propext, Quot.sound]
'Primorial.ChineseOvershoot.excess' depends on axioms: [propext, Quot.sound]
```
