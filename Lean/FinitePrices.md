# Chapter 23 · FinitePrices

**13 December 2026.** The [Lean unit](Checked/FinitePrices.lean) checks eight theorems under Lean 4.36.0 with Std for CH23.PROP010 in the [manuscript](../Chapters/CH23.md).

**Checked components.** Integer identities for the update, covariance, variance, impossible extension and binary entropy bound after clearing denominators. Three arithmetic steps concern the central likelihood ratio and the width of the central band. Sampling laws, entropy comparison, sharpness and the application of CH05.THM002 remain written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch23_finite.py) for exact numerical tests.

Run `lean -DwarningAsError=true Checked/FinitePrices.lean` in this directory.

**SHA-256** `25bad42bc20131f2bd399b1e02335e5aa7f776ab802cd023fe690d48149c6bf1`

## Compiler report

```text
'Primorial.FinitePrices.price_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FinitePrices.covariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FinitePrices.sum_variance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FinitePrices.impossible_extension' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FinitePrices.chi_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FinitePrices.middle_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FinitePrices.away_from_middle' depends on axioms: [propext, Quot.sound]
'Primorial.FinitePrices.central_fraction' depends on axioms: [propext, Quot.sound]
```
