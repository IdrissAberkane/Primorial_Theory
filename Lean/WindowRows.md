# Chapter 21 · WindowRows

**13 December 2026.** The [Lean unit](Checked/WindowRows.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH21.md) uses it in Part D.

**Checked components.** Rational approximation determinants, spacing, triangular weights, block and prefix inequalities, the local factor inequality for pairs of primes, the grouping identity and the two groups at 31. The analytic sieve, Fourier estimates, discrepancy bounds and asymptotic comparisons use written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch21_rows.py) for numerical examples.

Run `lean -DwarningAsError=true Checked/WindowRows.lean` in this directory.

**SHA-256** `e12ed31af97f181019ac891035443d8fa74f1bb5756cca392aea5d7ccf76e70c`

## Compiler report

```text
'Primorial.WindowRows.determinant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.nonzeroSpacing' depends on axioms: [propext, Quot.sound]
'Primorial.WindowRows.centralWeight' depends on axioms: [propext, Quot.sound]
'Primorial.WindowRows.tailMass' depends on axioms: [propext, Quot.sound]
'Primorial.WindowRows.prefixDifference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.twoSquares' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.dyadicRounding' depends on axioms: [propext, Quot.sound]
'Primorial.WindowRows.spacing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.pairFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.divisorFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.clockStep' depends on axioms: [propext, Quot.sound]
'Primorial.WindowRows.groupGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.centredRun' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowRows.groupExample' does not depend on any axioms
```
