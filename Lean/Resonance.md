# CH05 · Exact frequency cells

**12 December 2026.** [Resonance.lean](Checked/Resonance.lean) checks 18 theorems with Lean 4.36.0 and its bundled Std for [Chapter 5](../Chapters/CH05.md).

For positive denominators the floor defining a cell encodes two integer inequalities. The proof of `same_cell` multiplies these in opposite orders to bound the determinant. The more general `in_strip` accepts the inequalities directly. When two partners give the same determinant, `partner_step` uses an explicit Bézout identity for the reduced fraction and proves the exact spacing in both coordinates. The phase calculation clears all denominators.

The archive and degree lemmas check integer-scaled exponents. The bin comparison clears the three positive denominators at exponent one. The unit does not establish trigonometric estimates, primality, the prime number theorem or convergence. The real-variable arguments and the summation over the bins are supplied in the chapter. The [finite tests](../Certificates/ch05_cells.py) independently count all pairs on selected grids.

From the Lean directory run `lean -DwarningAsError=true Checked/Resonance.lean`. The compiler passed without warnings. SHA-256 is `aaf763811c205c51b67b69e26a343ddfb0487af86e6c60c5ea139d4a11a930ef`.

The printed axiom reports for `archive_saving` and `collision_example` are empty. `critical_case` uses `propext`. `bucket_interval` and `degree_step` use `propext` and `Quot.sound`. The other thirteen declarations use `propext`, `Classical.choice` and `Quot.sound`.
