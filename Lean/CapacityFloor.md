# Chapter 10 · CapacityFloor

**12 December 2026.** [The Lean unit](Checked/CapacityFloor.lean) checks 14 theorems with Lean 4.36.0 and Std. [Chapter 10](../Chapters/CH10.md) uses it for CH10.LEM005, CH10.THM006, CH10.PROP005 and CH10.COR004.

The unit proves monotone reservation and maximality over rational masses. It sums a supplied pointwise chord bound and checks the rational algebra of the two relative entropy bounds, including the two gap identities. Logarithms are represented by variables with stated relations. The analytic inequalities and strict convexity arguments are proved in the manuscript. Two weight identities treat the normalization of a mixture. The integer transfer is legal and decreases the product of the two affected counts. Three exact comparisons and the trit images check the examples.

Run `lean -DwarningAsError=true Checked/CapacityFloor.lean` in this directory. The [certificate](../Certificates/ch10_capacity.py) checks the finite populations, integer optimizations and logarithm enclosures. Coverage is partial.

**SHA-256** `11a65567f859e5be69b8c17c4afed84d7d84715ac6fdf73551dfb6919964c791`

## Compiler report

```text
'Primorial.CapacityFloor.nested' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.maximal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.chord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.forward' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.reverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.gap_forward' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.gap_reverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.split_weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CapacityFloor.seven_greater_eight' does not depend on any axioms
'Primorial.CapacityFloor.reversed_order' does not depend on any axioms
'Primorial.CapacityFloor.trit_image' does not depend on any axioms
'Primorial.CapacityFloor.selected_increase' does not depend on any axioms
```
