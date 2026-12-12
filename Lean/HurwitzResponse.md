# Chapter 11 · HurwitzResponse

**12 December 2026.** [The Lean unit](Checked/HurwitzResponse.lean) checks 17 theorems under Lean 4.36.0 using Std for [Chapter 11](../Chapters/CH11.md), CH11.LEM005, THM005, PROP005 and COR005.

The integer identities verify the ordering of exponents and the physical numerator in the AC cell. Rational algebra proves the rectangle identity and strict sign, two-draw and tilt identities and the mixed derivative numerator after clearing the denominator. The two-variable factor and derivative calculations check the terms surviving at the corner. The last comparisons certify a geometric majorant for the degree tail and a scaled coefficient error below $10^{-18}$. The normalized mixture, conditional association, analytic differentiation and limiting arguments use the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/HurwitzResponse.lean` in this directory. The [certificate](../Certificates/ch11_physical.py) checks the finite sums and bounds on the infinite mixture.

**SHA-256** `b6b0beaa35224bf811698df3f1ca5340d60cd6163abc1481e0aff6410fcad893`

## Compiler report

```text
'Primorial.HurwitzResponse.exponent_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.coordinates' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.base' does not depend on any axioms
'Primorial.HurwitzResponse.upper_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.rectangle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.strict_rect' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.two_draws' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.tilted_diff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.mixed_cov' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.first_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.second_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.derivative_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.coeff_next' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.partial_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.error_numerator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HurwitzResponse.majorant' depends on axioms: [propext, Quot.sound]
'Primorial.HurwitzResponse.tiny_tail' does not depend on any axioms
```
