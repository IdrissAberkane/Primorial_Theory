# Chapter 23 · MasterEnvelopes

**13 December 2026.** The [Lean unit](Checked/MasterEnvelopes.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part H.

**Checked components.** Finite price comparisons, input and output budget certificates, additive batch deficits, corrected ratios and the complementary averaging example. The cone argument, finite generation and the general composition theorem have written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch23_envelopes.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/MasterEnvelopes.lean` in this directory.

**SHA-256** `a2adc731b50ea23ae7d2b58143551706f4be6ba9c945d87d9c65f028d638562d`

## Compiler report

```text
'Primorial.MasterEnvelopes.price' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.signed_price' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.six_margins' does not depend on any axioms
'Primorial.MasterEnvelopes.dual_add' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.budget' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.pay_output' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.tight' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.batch_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterEnvelopes.repeat_size' does not depend on any axioms
'Primorial.MasterEnvelopes.replace_yield' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.compare_losses' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterEnvelopes.odd_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterEnvelopes.product_loss' depends on axioms: [propext]
'Primorial.MasterEnvelopes.six_cells' depends on axioms: [propext, Quot.sound]
'Primorial.MasterEnvelopes.opposite_signs' depends on axioms: [propext, Quot.sound]
```
