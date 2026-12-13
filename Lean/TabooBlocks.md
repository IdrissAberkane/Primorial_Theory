# Chapter 22 · TabooBlocks

**13 December 2026.** The [Lean unit](Checked/TabooBlocks.lean) checks 14 theorems under Lean 4.36.0 with Std. [Part D](../Chapters/CH22.md) uses these components for the relative sieve estimate.

**Checked components.** Alternating cubic, product differences and the two-block lower inequality, width and boundary counts, two residual inequalities, subtraction, conditional errors, slice lengths and examples. Formal coverage is partial. The bounds for arbitrary blocks and trees, prime estimates and asymptotic analysis have written proofs. See the [finite checks](../Certificates/ch22_blocks.py).

Run `lean -DwarningAsError=true Checked/TabooBlocks.lean` in this directory.

**SHA-256** `6fa30e36aa5a4d8b409156558c551f31f2955d5891f0c860121ef71cad24bada`

## Compiler report

```text
'Primorial.TabooBlocks.alternate_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.product_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.two_blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.boundary_count' does not depend on any axioms
'Primorial.TabooBlocks.widths' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.residual_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.stop_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.residual_example' does not depend on any axioms
'Primorial.TabooBlocks.recursion' depends on axioms: [propext, Quot.sound]
'Primorial.TabooBlocks.quotient_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.shifts_example' does not depend on any axioms
'Primorial.TabooBlocks.slice_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.slice_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooBlocks.slice_example' does not depend on any axioms
```
