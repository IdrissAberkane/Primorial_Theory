# Chapter 20 · ConductorLaw

**13 December 2026.** The [Lean unit](Checked/ConductorLaw.lean) checks 13 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH20.md) uses it in Part B.

**Checked components.** Boundary expansion, divisor cancellation, the three small primes, geometric sums, mixed differences, omission and Euler factor identities. The [finite checks](../Certificates/ch20_conductors.py) cover exact conductor counts. The Fourier analysis, extremal estimates and limiting probability laws have written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/ConductorLaw.lean` in this directory.

**SHA-256** `3c473f2ce25b523d3c769a5950665d14edbd2386520646846b84785b3fdc6726`

## Compiler report

```text
'Primorial.ConductorLaw.boundary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorLaw.no_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorLaw.two_axes' depends on axioms: [propext, Quot.sound]
'Primorial.ConductorLaw.small_sieve' depends on axioms: [propext, Quot.sound]
'Primorial.ConductorLaw.compensation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorLaw.ratio_example' does not depend on any axioms
'Primorial.ConductorLaw.mixed' depends on axioms: [propext, Quot.sound]
'Primorial.ConductorLaw.lower' depends on axioms: [propext, Quot.sound]
'Primorial.ConductorLaw.conditioning' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorLaw.omission' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorLaw.local_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorLaw.euler_cancel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorLaw.variance_term' depends on axioms: [propext, Classical.choice, Quot.sound]
```
