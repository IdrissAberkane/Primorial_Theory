# Chapter 11 · BandPressure

**12 December 2026.** The [Lean unit](Checked/BandPressure.lean) checks 15 theorems under Lean 4.36.0 with Std. Run `lean -DwarningAsError=true Checked/BandPressure.lean` in this directory.

- CH11.LEM008. Induction over a finite cut with unary and binary expansions bounds the initial mass by the leaf count times a common upper bound. Nonnegative scaling preserves a split, and a discount in the unit interval decreases with depth.
- CH11.THM008. Integer powers certify the three downward roundings with denominator 1,048,576. The ratio check compares the reported maximum with 291 times the root entry. A rational implication converts each assumed integer row bound into a growth inequality, and using a larger child than the minimum preserves the lower bound.
- CH11.PROP008. The budget inequality includes both allowed horizontal counts and every nonnegative precision. The power comparisons check the shrinkage and slope margins, and the dyadic scale yields a quotient of at least 128.
- CH11.COR008. A finite geometric block telescopes at arbitrary starting index. Consecutive powers of four separate the bands.

The row enumeration, the origin of the reported entries, and the extremum checks belong to the separate computational certificate. The [chapter](../Chapters/CH11.md) proves the tree and phase constructions, the interpretation by real powers and logarithms, and the infinite-series argument. Formal coverage is partial.

**SHA-256** `f21f62a8eeeb5d9e8f25a7aafae5d4a62ac8cdd48f7603b59fa2895c207a530b`

## Compiler report

```text
'Primorial.BandPressure.cut_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BandPressure.split_weight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BandPressure.depth_discount' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BandPressure.grid_floors' does not depend on any axioms
'Primorial.BandPressure.root_ratio' does not depend on any axioms
'Primorial.BandPressure.row_growth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BandPressure.minimum_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BandPressure.steering_budget' depends on axioms: [propext, Quot.sound]
'Primorial.BandPressure.power_of_three_budget' depends on axioms: [propext, Quot.sound]
'Primorial.BandPressure.shrink_margin' does not depend on any axioms
'Primorial.BandPressure.slope_bounds' does not depend on any axioms
'Primorial.BandPressure.steering_scale' depends on axioms: [propext]
'Primorial.BandPressure.sum_exponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BandPressure.tail_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BandPressure.separated_bands' depends on axioms: [propext, Quot.sound]
```
