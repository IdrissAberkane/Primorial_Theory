# Chapter 10 · CRTEntropy

**12 December 2026.** [Checked unit](Checked/CRTEntropy.lean) for CH10.LEM001, CH10.THM001 and CH10.PROP001 in [Chapter 10](../Chapters/CH10.md). Lean 4.36.0 with Std verifies 13 theorems.

The score identities are linear in individual formal logarithm coefficients for lists with integer multiplicities. Apply them to occupied cells after expanding the logarithms. The minority bound applies to every row of integer counts per column in the given range whose sum is half the total of an odd number of equal columns. The extremal row, its sum and distance, and the six-visit example are checked separately.

The manuscript proves the real logarithm inequalities, the support arguments and the extension to arbitrary real probabilities. Formal coverage is partial. [Exact tests](../Certificates/ch10_first.py) compare exponentiated log sums by rational arithmetic.

Run `lean -DwarningAsError=true Checked/CRTEntropy.lean` in this directory.

**SHA-256** `6aef4dc6d3aaf7214c6a4128865f2238144861082bc8a60d8a8b552b2b5281a7`

## Compiler report

```text
'Primorial.CRTEntropy.score_add' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.score_const' depends on axioms: [propext]
'Primorial.CRTEntropy.score_chain' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.chain_kl' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.capacity' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.total_correlation' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.near_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CRTEntropy.odd_gap' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.minority' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CRTEntropy.sharp_length' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.sharp_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CRTEntropy.sharp_distance' depends on axioms: [propext, Quot.sound]
'Primorial.CRTEntropy.six_cells' does not depend on any axioms
```
