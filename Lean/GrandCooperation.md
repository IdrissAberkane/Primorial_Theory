# Chapter 19 · GrandCooperation

**13 December 2026.** The [Lean unit](Checked/GrandCooperation.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH19.md) uses it in Part H.

**Checked components.** Adjacent exchanges, a conditional tail estimate, the anchor identity for a ternary packet and the arithmetic of the costs. The entropy argument, prime estimates, population construction and asymptotic bounds use the written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch19_cooperation.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/GrandCooperation.lean` in this directory.

**SHA-256** `635a41fdae338df4ced3f2971977f8cffbdeac4a2fbb9e9d0aa431a50a576448`

## Compiler report

```text
'Primorial.GrandCooperation.change' depends on axioms: [propext, Quot.sound]
'Primorial.GrandCooperation.append' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GrandCooperation.crossing' depends on axioms: [propext, Quot.sound]
'Primorial.GrandCooperation.pair_tail' depends on axioms: [propext, Quot.sound]
'Primorial.GrandCooperation.coarsen' depends on axioms: [propext, Quot.sound]
'Primorial.GrandCooperation.double_price' depends on axioms: [propext, Quot.sound]
'Primorial.GrandCooperation.missing' depends on axioms: [propext, Quot.sound]
'Primorial.GrandCooperation.spin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GrandCooperation.fibre' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GrandCooperation.complement' depends on axioms: [propext, Quot.sound]
'Primorial.GrandCooperation.mixed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GrandCooperation.threshold' depends on axioms: [propext, Quot.sound]
```
