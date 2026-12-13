# Chapter 23 · PredictionBudget

**13 December 2026.** The [Lean unit](Checked/PredictionBudget.lean) checks eight theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in CH23.COR011.

**Checked components.** The two Bayesian updates, their weighted mean, the squared change of price with denominators cleared (`price_energy`), the centered second moment, the law of total variance, the change in dispersion about a fixed reference and the finite telescoping bound all use rational arithmetic. The two-row example gives prices 5/8 and 3/8 with residual variance 3/64 in either branch.

Formal coverage is partial. The telescoping lemma assumes the one-step balance at each stage and a nonnegative final variance. The probabilistic interpretation, averaging across histories and application to stopping rules remain written arguments.

Run `lean -DwarningAsError=true Checked/PredictionBudget.lean` in this directory.

**SHA-256** `1b0847e850dd68913d4eaef96dc7a28ddf28eaf8afc756dddc50f6575c5bc5dd`

## Compiler report

```text
'Primorial.PredictionBudget.updates' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PredictionBudget.fair_price' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PredictionBudget.price_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PredictionBudget.centered_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PredictionBudget.total_variance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PredictionBudget.dispersion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PredictionBudget.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PredictionBudget.two_rows' depends on axioms: [propext, Classical.choice, Quot.sound]
```
