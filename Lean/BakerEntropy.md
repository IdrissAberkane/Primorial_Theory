# Chapter 10 · BakerEntropy

**12 December 2026.** [The checked Lean unit](Checked/BakerEntropy.lean) contains 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH10.md) uses it at CH10.LEM006, CH10.THM007, CH10.PROP006 and CH10.COR005.

The first group checks one-bit Jacobian mass arithmetic, cancellation on a shared tilt, the splitting of integer scores and a finite weighted sum bound. The stopping-word results prove that every full-cost leaf starts chronologically with A or C and continues exclusively through A. Other leaves consume fewer trits. The final group checks triple cancellation, the two-to-one marginal weighting, scaling and the four exceptional output cells of the last example. These are partial formal checks. Logarithms, KL inequalities and the full transport statement are proved in the chapter.

Run `lean -DwarningAsError=true Checked/BakerEntropy.lean` in this directory. The [exact certificate](../Certificates/ch10_baker.py) checks transport on a basis of changes of the last trit and verifies KL decompositions by factoring rational arguments of logarithms.

**SHA-256** `7d83cbec23508a65f90e11d9387efe8d2cf2826393a2873b36079a044f38b86b`

## Compiler report

```text
'Primorial.BakerEntropy.row_sums' depends on axioms: [propext, Quot.sound]
'Primorial.BakerEntropy.balanced' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerEntropy.haar' depends on axioms: [propext, Quot.sound]
'Primorial.BakerEntropy.cancel_tilt' depends on axioms: [propext]
'Primorial.BakerEntropy.split_score' depends on axioms: [propext, Quot.sound]
'Primorial.BakerEntropy.weighted_bound' depends on axioms: [propext, Quot.sound]
'Primorial.BakerEntropy.budget' depends on axioms: [propext, Quot.sound]
'Primorial.BakerEntropy.equal_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerEntropy.full_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerEntropy.other_stop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerEntropy.cancel_triple' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerEntropy.overrun' does not depend on any axioms
'Primorial.BakerEntropy.grouped' depends on axioms: [propext, Quot.sound]
'Primorial.BakerEntropy.two_packets' depends on axioms: [propext]
'Primorial.BakerEntropy.stronger' depends on axioms: [propext, Quot.sound]
'Primorial.BakerEntropy.extra_cells' does not depend on any axioms
```
