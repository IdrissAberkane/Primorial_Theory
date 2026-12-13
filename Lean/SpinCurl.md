# Chapter 14 · SpinCurl

**13 December 2026.** The [Lean unit](Checked/SpinCurl.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM001, THM001, PROP001 and COR001.

The unit checks the periodic spin staircase, endpoint sums, the complementary interval bound, cancellation along a seam, integer identities for gradients and the squared norm, and the variance polynomial. The two-dimensional incidence sum, Fourier analysis and asymptotic energy estimates use the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/SpinCurl.lean` in this directory. The [finite certificate](../Certificates/ch14_curl.py) supplies independent numerical checks.

**SHA-256** `69a8b046014b43d0755c3fcb84feb0525e11881ddb2f70e34e57187b30f5c354`

## Compiler report

```text
'Primorial.SpinCurl.step' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCurl.height' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.endpoints' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCurl.complementary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.mixed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.seam' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.faces' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCurl.hole' does not depend on any axioms
'Primorial.SpinCurl.gradient' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCurl.gram' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.pythagoras' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.variance_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.ramp' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCurl.mean_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCurl.reciprocal_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
```
