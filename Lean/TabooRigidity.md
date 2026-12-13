# Chapter 22 · TabooRigidity

**13 December 2026.** The [Lean unit](Checked/TabooRigidity.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH22.md) uses it in Part H.

**Checked components.** Spectral comparisons, local inversion, median bounds, product averaging, integer variance identities, the spread after conditioning and the rational rounding bounds. Formal coverage is partial. The full operator norm argument, the induction on the cutoff and the asymptotic laws have written proofs. See the [finite checks](../Certificates/ch22_rigidity.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/TabooRigidity.lean` in this directory.

**SHA-256** `66881cf5cd8137302628203a4bbc1d117196ae4652906fb293f1b3d15bc08d75`

## Compiler report

```text
'Primorial.TabooRigidity.spectral_step' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRigidity.avg_inverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.local_inverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.row_norm' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRigidity.remove_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.median_cost' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRigidity.two_directions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.add_energy' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRigidity.exact_cycle' depends on axioms: [propext]
'Primorial.TabooRigidity.rounding' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.round_nonneg' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRigidity.round_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.variance_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.one_less' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.thirty' does not depend on any axioms
'Primorial.TabooRigidity.remove_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRigidity.breakpoint_lower' does not depend on any axioms
'Primorial.TabooRigidity.two_prime_cost' does not depend on any axioms
```
