# Chapter 22 · TabooVariance

**13 December 2026.** The [Lean unit](Checked/TabooVariance.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH22.md) uses it in Part C.

**Checked components.** Local moments, the count excess and its equality cases, the remainder identity, the initial local polynomial, integer bounds used at the projection threshold, the half-period identity and the rational comparisons at 13. The Fourier decomposition, probability laws, asymptotic sieve estimates, limiting constants and tilting argument use written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch22_variance.py) for numerical examples.

Run `lean -DwarningAsError=true Checked/TabooVariance.lean` in this directory.

**SHA-256** `525611bdcce582db70a0aff93da55d875bfa74ff2c9773ad25b19f6d7443f6e4`

## Compiler report

```text
'Primorial.TabooVariance.localMean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.localCorrelation' depends on axioms: [propext, Quot.sound]
'Primorial.TabooVariance.collision' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.excess' depends on axioms: [propext, Quot.sound]
'Primorial.TabooVariance.balanced' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.quotient' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.atom' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.primeCorrection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.stopLoss' depends on axioms: [propext, Quot.sound]
'Primorial.TabooVariance.tailBound' depends on axioms: [propext, Quot.sound]
'Primorial.TabooVariance.halfPeriod' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.moment' depends on axioms: [propext, Quot.sound]
'Primorial.TabooVariance.intervalTilt' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooVariance.integrated' depends on axioms: [propext, Quot.sound]
'Primorial.TabooVariance.varianceAtThirteen' does not depend on any axioms
'Primorial.TabooVariance.ratioAtThirteen' does not depend on any axioms
```
