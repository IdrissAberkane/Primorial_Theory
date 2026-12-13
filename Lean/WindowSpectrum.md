# Chapter 21 · WindowSpectrum

**13 December 2026.** The [Lean unit](Checked/WindowSpectrum.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH21.md) uses it in Part B.

**Checked components.** The unit covers integer identities for active supports, a reflected boundary, bounds on atom weights, ratios of successive products, the dyadic comparison and inversion at a sixth of a period. Formal coverage is partial. Fourier analysis, prime selection and analytic limits have written proofs. See the [finite checks](../Certificates/ch21_spectrum.py) for numerical comparisons.

Run `lean -DwarningAsError=true Checked/WindowSpectrum.lean` in this directory.

**SHA-256** `1232f6174ccd4af185cd8f85dbc0e0c3a9441b06162465101450e7a55db87bf6`

## Compiler report

```text
'Primorial.WindowSpectrum.flip_boundary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSpectrum.lift_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSpectrum.trimmed' depends on axioms: [propext, Quot.sound]
'Primorial.WindowSpectrum.residual_example' does not depend on any axioms
'Primorial.WindowSpectrum.weighted_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSpectrum.second_atom' does not depend on any axioms
'Primorial.WindowSpectrum.ratio_swap' depends on axioms: [propext]
'Primorial.WindowSpectrum.complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSpectrum.compensation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSpectrum.dyadic_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSpectrum.initial_gap' does not depend on any axioms
'Primorial.WindowSpectrum.triple_inversion' depends on axioms: [propext, Quot.sound]
'Primorial.WindowSpectrum.euler_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSpectrum.sixth_example' does not depend on any axioms
```
