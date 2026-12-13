# Chapter 13 · NoetherCube

**13 December 2026.** The [Lean unit](Checked/NoetherCube.lean) checks 17 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM002, THM002, PROP002 and COR002.

The checks cover the orthogonal split on integer arrays, conservation through any list of lawful binary splits, the ordered-pair difference identity, two-sided subset inversion at every dimension, the scalar triangle sum, integer bounds after termwise comparison, and inversion of a finite chain of any depth. The Fourier decomposition, probability interpretation, extremizers and profinite argument have written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/NoetherCube.lean` in this directory. The [finite certificate](../Certificates/ch13_cube.py) computes energies via exact primitive character sums and compares projections, shifts and both inversions.

**SHA-256** `dbfb5bb7638a5d44aa34d8849a0f9c02391a2a1c9f178ed0a87191be5a6d10d0`

## Compiler report

```text
'Primorial.NoetherCube.number_of_sectors' depends on axioms: [propext, Quot.sound]
'Primorial.NoetherCube.sector_energy' depends on axioms: [propext]
'Primorial.NoetherCube.cross_term' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.NoetherCube.orthogonal_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.NoetherCube.Cube.undo_pair' depends on axioms: [propext]
'Primorial.NoetherCube.Cube.redo_pair' depends on axioms: [propext]
'Primorial.NoetherCube.Cube.recover_upper' depends on axioms: [propext]
'Primorial.NoetherCube.Cube.upper_recover' depends on axioms: [propext]
'Primorial.NoetherCube.row_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.NoetherCube.ordered_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.NoetherCube.all_shifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.NoetherCube.triangle' depends on axioms: [propext, Quot.sound]
'Primorial.NoetherCube.tv_telescope' depends on axioms: [propext, Quot.sound]
'Primorial.NoetherCube.counted_orders' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.NoetherCube.exact_layers' depends on axioms: [propext]
'Primorial.NoetherCube.three_prime_energy' does not depend on any axioms
'Primorial.NoetherCube.two_depths' does not depend on any axioms
```
