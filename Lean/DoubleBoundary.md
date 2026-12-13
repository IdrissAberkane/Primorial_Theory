# Chapter 14 · DoubleBoundary

**13 December 2026.** The [Lean unit](Checked/DoubleBoundary.lean) checks 20 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM002, THM002, PROP002 and COR002.

The checks cover the overlap arithmetic, its quadratic cap, intersection of signed bounds, integer layer crossings, prefix differences, common shortest lengths given divisibility, and finite cycle and tail estimates. A kernel evaluation gives all three column sums in Figure 14.3. The angular supremum, the real-weight argument, the analytic CCT inputs, the coprimality deduction and the moving horizon asymptotics are proved in the manuscript. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/DoubleBoundary.lean` in this directory. The [finite certificate](../Certificates/ch14_bands.py) compares centred angular traces and the bounds for 3,987 runs, checks 15,625 weighted rows and 6,292 pairs of folded weights, and computes clipped windows with both square conventions.

**SHA-256** `4ce0234ae41fb6e050170f8117403f267a58467574773b5258bde2fc15f902c9`

## Compiler report

```text
'Primorial.DoubleBoundary.cycles' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.arc_max' depends on axioms: [propext, Quot.sound]
'Primorial.DoubleBoundary.arc_tight' depends on axioms: [propext]
'Primorial.DoubleBoundary.arc_quarter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.run_example' does not depend on any axioms
'Primorial.DoubleBoundary.spin_cap' depends on axioms: [propext, Quot.sound]
'Primorial.DoubleBoundary.horizontal_sum' depends on axioms: [propext, Quot.sound]
'Primorial.DoubleBoundary.two_sides' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.half_spin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.signed_example' does not depend on any axioms
'Primorial.DoubleBoundary.crossing_total' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.variation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.prefix_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.tight_parts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.short_span' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.grid_center' depends on axioms: [propext]
'Primorial.DoubleBoundary.tail_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.atom_lower' depends on axioms: [propext, Quot.sound]
'Primorial.DoubleBoundary.two_scales' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DoubleBoundary.short_column' depends on axioms: [propext, Quot.sound]
```
