# Chapter 15 · ForwardSurvival

**13 December 2026.** The [Lean unit](Checked/ForwardSurvival.lean) checks 19 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM003, THM003, PROP003 and COR003.

The unit checks integer quota and timing constraints, the nine-seed residue table, the exact continuations in the one-bit example, the extra-bit inequality, geometric tail arithmetic and square completion. The physical comparison, prefix distribution and limiting profile have written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/ForwardSurvival.lean` in this directory. The [finite certificate](../Certificates/ch15_forward.py) supplies independent numerical checks.

**SHA-256** `fd7f0e866f072e6a80fd6a7e9b27987800f4d37a1e28b3417db02997d24c3fef`

## Compiler report

```text
'Primorial.ForwardSurvival.quota' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.budget' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.nine' does not depend on any axioms
'Primorial.ForwardSurvival.last_trit' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.precision' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.full_rows' depends on axioms: [propext]
'Primorial.ForwardSurvival.joint_quota' does not depend on any axioms
'Primorial.ForwardSurvival.two_completions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ForwardSurvival.excess' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.code_zero' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.signed_sum' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.seed_identity' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.product_error' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.sum_tail' depends on axioms: [propext, Quot.sound]
'Primorial.ForwardSurvival.ratio_control' depends on axioms: [propext]
'Primorial.ForwardSurvival.sign_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ForwardSurvival.half_variance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ForwardSurvival.likelihood_crossing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ForwardSurvival.separation' depends on axioms: [propext, Quot.sound]
```
