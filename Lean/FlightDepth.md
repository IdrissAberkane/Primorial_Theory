# CH09 · Exact horizontal counts at a common V budget

**13 December 2026.** [FlightDepth.lean](Checked/FlightDepth.lean) checks eleven components with Lean 4.36.0 and bundled Std. The scope of these checks in [Chapter 9](../Chapters/CH09.md) is partial.

- CH09.THM022 uses `layer` and `first_layer` for the integer identities after clearing denominators in the half-coordinate. The variable `e` there denotes the multiplier numerator. The general integrality domains and the unique peeling argument are written proofs.
- CH09.THM023 uses `depth_split`, `double_step` and `branch_count` for the conditional doubling argument with zero surplus. The two interval identities `spare` and `fixed_run` verify how to spend one extra X and how to continue from 27 using the first two 13-X branches. The weaker direct concatenation from 27 is `from27`. The discrete coverage tests are separate, in [the exact count certificate](../Certificates/ch09_runway.py).
- CH09.COR007 uses `packed` to check the counts in both coordinates. The existence of the small final reserve and its uniform asymptotic use are written arguments.
- CH09.THM024 uses `Cut` to represent prefix-incomparable sets with bounds on both counts. Its `stop` rule counts a leaf. The up and across rules allow one child, and the split rule takes both. The theorem `cut_bound` proves $mn32^k\le f(x)2^v43^k$ for every such set given the local assumptions with $f\ge m$. Taking the actual minimum gives the ratio in (127). The rate comparison `short_rate` is exact. Verification of the table and its sharper constants uses the [integer checks](../Certificates/ch09_flight.py).

Run `lean -DwarningAsError=true Checked/FlightDepth.lean` in this directory.

SHA-256 `556267e83048b3c917a60d15237c2a039c78d843287e3c98de4bbe6851c92ea2`

## Verification output

```text
'Primorial.FlightDepth.layer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FlightDepth.first_layer' depends on axioms: [propext, Quot.sound]
'Primorial.FlightDepth.depth_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FlightDepth.double_step' depends on axioms: [propext, Quot.sound]
'Primorial.FlightDepth.branch_count' depends on axioms: [propext, Quot.sound]
'Primorial.FlightDepth.from27' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FlightDepth.short_rate' does not depend on any axioms
'Primorial.FlightDepth.cut_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FlightDepth.spare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FlightDepth.packed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FlightDepth.fixed_run' depends on axioms: [propext, Classical.choice, Quot.sound]
```
