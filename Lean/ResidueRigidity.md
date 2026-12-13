# Chapter 13 · ResidueRigidity

**13 December 2026.** The [Lean unit](Checked/ResidueRigidity.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM008, THM008, PROP008 and COR008.

The integer comparison controls both orientations of each legal edge and both endpoints of the lifted pair. The unit checks the vertical identity, signed digit induction, path cost, degree bound, real rational quadratic identities, tent norm, slope estimate and numerical energy bounds. The choice of lifts, continuity, finite norm comparisons, Dirichlet argument and Fourier construction are proved in the manuscript. This is partial formal coverage.

Run `lean -DwarningAsError=true Checked/ResidueRigidity.lean` in this directory. The [certificate](../Certificates/ch13_rigid.py) verifies signed routes, finite graph comparisons, packet weights and the numerical example.

**SHA-256** `8589b4f022c78a028b973bd1adde6f82a8cb24c7e31015f3fd7116726b8e9c0f`

## Compiler report

```text
'Primorial.ResidueRigidity.join' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.seven_edges' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.vert_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.fixed_slice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.climb' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.lifted_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.digit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.radix_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.path_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.shift_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.pair_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.centered_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.degree_bound' depends on axioms: [propext, Quot.sound]
'Primorial.ResidueRigidity.square_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.tent_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.slope_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ResidueRigidity.packet_energy' does not depend on any axioms
'Primorial.ResidueRigidity.example_bound' does not depend on any axioms
```
