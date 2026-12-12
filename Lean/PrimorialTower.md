# Chapter 10 · PrimorialTower

**12 December 2026.** [The Lean unit](Checked/PrimorialTower.lean) checks 15 theorems with Lean 4.36.0 and Std for [Chapter 10](../Chapters/CH10.md), CH10.THM002, CH10.PROP002, CH10.LEM002 and CH10.COR001.

The declarations cover normalized comparison and telescoping for integer data, count reconstruction, the reciprocal tangent after clearing denominators, and polynomial comparisons including the three exceptional integer pairs. Formal coverage is partial. The logarithm estimates, integration, equality criteria and limiting arguments use the manuscript proofs.

Run `lean -DwarningAsError=true Checked/PrimorialTower.lean` in this directory. The [rational certificate](../Certificates/ch10_refine.py) encloses logarithms by the odd-power series with an explicit tail bound. It verifies 69,069 pairs, 1,012 ties and 45,540 interpolation comparisons.

**SHA-256** `40d5ccb4d29af54c2c443b608301173afcb699b1e5f875c978858e4778116ab6`

## Compiler report

```text
'Primorial.PrimorialTower.normalized_change' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.sign_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.defect_split' depends on axioms: [propext, Quot.sound]
'Primorial.PrimorialTower.tower' depends on axioms: [propext, Quot.sound]
'Primorial.PrimorialTower.tail_split' depends on axioms: [propext]
'Primorial.PrimorialTower.balanced_total' depends on axioms: [propext]
'Primorial.PrimorialTower.linear_tangent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.tangent_nonnegative' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.middle_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.quarter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.first_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.middle_compare' depends on axioms: [propext, Quot.sound]
'Primorial.PrimorialTower.last_compare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.small_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PrimorialTower.finite_edges' does not depend on any axioms
```
