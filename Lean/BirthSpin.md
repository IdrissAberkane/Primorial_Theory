# Chapter 18 · BirthSpin

**13 December 2026.** The [Lean unit](Checked/BirthSpin.lean) checks seventeen theorems under Lean 4.36.0 with Std. [Part C](../Chapters/CH18.md) uses these components for the moving square-root cutoff.

**Checked components.** The primitive off the half-turn, the two initial ticks, cancellation of the old integral terms, the two error budgets, the arc and monomial algebra, the period and all thirty values of the floor combination, the positivity implication and example arithmetic. The CCT, integral calculations, prime-power estimates, convergence and conditional use of the prime number theorem rely on the written proofs. The [finite checks](../Certificates/ch18_birth.py) independently verify exact row errors, signed profiles and endpoint counts on the stated samples.

Run `lean -DwarningAsError=true Checked/BirthSpin.lean` in this directory.

**SHA-256** `339388bad18c093539ce5de0cda94ce2c2a80ccfb78b07f3c80ab8cfe5ff37ae`

## Compiler report

```text
'Primorial.BirthSpin.spin_primitive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BirthSpin.starts' depends on axioms: [propext, Quot.sound]
'Primorial.BirthSpin.cancel_old' depends on axioms: [propext, Quot.sound]
'Primorial.BirthSpin.band_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BirthSpin.expense' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BirthSpin.profile' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BirthSpin.arc_max' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BirthSpin.power_moment' depends on axioms: [propext, Quot.sound]
'Primorial.BirthSpin.leading_examples' does not depend on any axioms
'Primorial.BirthSpin.period' depends on axioms: [propext, Quot.sound]
'Primorial.BirthSpin.values' does not depend on any axioms
'Primorial.BirthSpin.short_band' depends on axioms: [propext, Quot.sound]
'Primorial.BirthSpin.gap' does not depend on any axioms
'Primorial.BirthSpin.interval_sum' does not depend on any axioms
'Primorial.BirthSpin.eventual_sign' depends on axioms: [propext, Quot.sound]
'Primorial.BirthSpin.leading_ratio' depends on axioms: [propext, Quot.sound]
'Primorial.BirthSpin.million' does not depend on any axioms
```
