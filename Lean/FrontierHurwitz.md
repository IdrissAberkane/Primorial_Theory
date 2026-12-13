# Chapter 24 · FrontierHurwitz

**13 December 2026.** The [Lean unit](Checked/FrontierHurwitz.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part G.

**Checked components.** Histogram identities, the equilibrium bracket, positive-part and budget arithmetic, the three-error maximum and the last bound. Formal coverage is partial. The equilibrium and transport proofs use the written arguments. The [finite checks](../Certificates/ch24_hurwitz.py) verify the dual witnesses and directed estimates independently.

Run `lean -DwarningAsError=true Checked/FrontierHurwitz.lean` in this directory.

**SHA-256** `fd09489164316754438a0fb44fb4618eccd5f7c1df28c9ee728db373f2b20631`

## Compiler report

```text
'Primorial.FrontierHurwitz.histogram' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierHurwitz.projected' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierHurwitz.balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierHurwitz.bracket' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierHurwitz.normalize' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierHurwitz.separation' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierHurwitz.strict_drop' does not depend on any axioms
'Primorial.FrontierHurwitz.seed_words' does not depend on any axioms
'Primorial.FrontierHurwitz.signed_price' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierHurwitz.positive_cost' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierHurwitz.tail_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierHurwitz.three_errors' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierHurwitz.tariff' depends on axioms: [propext]
'Primorial.FrontierHurwitz.final_budget' does not depend on any axioms
```
