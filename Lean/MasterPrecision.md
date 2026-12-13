# Chapter 23 · MasterPrecision

**13 December 2026.** The [Lean unit](Checked/MasterPrecision.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part A.

**Checked components.** Centred scores, pairing over two stages, common denominators, distinct ratios, ACV precision and the extremal odds identity. The support reduction and the Fourier argument are written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch23_precision.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/MasterPrecision.lean` in this directory.

**SHA-256** `718e736b429b56fb9a3b1653f5e47cd87d558940082068fb64c2a108c311aba0`

## Compiler report

```text
'Primorial.MasterPrecision.centre' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.centred_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.two_stage' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.signed_price' depends on axioms: [propext, Quot.sound]
'Primorial.MasterPrecision.yield_fixed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.combine' depends on axioms: [propext, Quot.sound]
'Primorial.MasterPrecision.zero_branch' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.match_bound' depends on axioms: [propext]
'Primorial.MasterPrecision.intercept' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.separate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.trit_price' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.odds_numerator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.odds_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterPrecision.parity' does not depend on any axioms
```
