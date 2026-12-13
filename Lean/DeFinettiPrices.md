# Chapter 23 · DeFinettiPrices

**13 December 2026.** The [Lean unit](Checked/DeFinettiPrices.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) gives the full arguments.

**Checked components**

| Result | Scope | Excerpt |
| --- | --- | --- |
| CH23.LEM009 | Additivity from the two portfolio signs, anonymous singleton prices, ordered binary word counts with replacement, posterior normalization and the four-digit middle-square cycle | `middle_cycle` |
| CH23.THM009 | Two odd blocks, their signed majority count, induction for the central mass bound, the fair-sign second moment and the likelihood remainder recurrence | `two_blocks` |
| CH23.THM010 | The square-root gap identity, tensor powers of binary affinity, weighted conditioning, the two-row mixing inequality, rationalization and two-sided bounds on the tensor deficit | `hellinger_gap` |

Formal coverage is partial. Prices, recurrences and tensor bounds use rationals. Count and polynomial identities use natural numbers or integers. The real-valued probability arguments, the total variation estimates and the application to fixed-width binary questions on arbitrary intervals remain written proofs.

Run `lean -DwarningAsError=true Checked/DeFinettiPrices.lean` in this directory.

**SHA-256** `a1045268f5229204afa00446553032df64d01d714731cb15228315c418f9c5b7`

## Compiler report

```text
'Primorial.DeFinettiPrices.additive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.anonymous' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.word_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.posterior' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.middle_cycle' does not depend on any axioms
'Primorial.DeFinettiPrices.odd_blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.two_blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.central_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.likelihood_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.likelihood_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.hellinger_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.affinity_power' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.conditioning' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.mixing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.rationalize' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DeFinettiPrices.power_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
```
