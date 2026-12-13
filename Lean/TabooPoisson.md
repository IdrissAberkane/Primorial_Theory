# Chapter 22 · TabooPoisson

**13 December 2026.** The [Lean unit](Checked/TabooPoisson.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH22.md) uses it in Part F.

**Checked components.** Short separations, deletion mass, arithmetic of bounds, the odd-prime pair factor, presence versus count, and exact census identities. Formal coverage is partial. Distributional estimates, analytic inputs and convergence have written proofs. See the [finite checks](../Certificates/ch22_poisson.py).

Run `lean -DwarningAsError=true Checked/TabooPoisson.lean` in this directory.

**SHA-256** `4537eb07e4c14a2890242bee5376bce44f80ede41cc4a288af58801af794821a`

## Compiler report

```text
'Primorial.TabooPoisson.single_deletion' depends on axioms: [propext, Quot.sound]
'Primorial.TabooPoisson.distinct_ticks' depends on axioms: [propext, Quot.sound]
'Primorial.TabooPoisson.mass_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPoisson.deletion_example' does not depend on any axioms
'Primorial.TabooPoisson.second_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPoisson.square_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPoisson.combine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPoisson.translated_counts' does not depend on any axioms
'Primorial.TabooPoisson.pair_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPoisson.anchoring' depends on axioms: [propext]
'Primorial.TabooPoisson.lost_sites' depends on axioms: [propext, Quot.sound]
'Primorial.TabooPoisson.count_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPoisson.empty_difference' depends on axioms: [propext, Quot.sound]
'Primorial.TabooPoisson.two_sides' does not depend on any axioms
'Primorial.TabooPoisson.gap_tail' does not depend on any axioms
```
