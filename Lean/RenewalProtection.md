# Chapter 15 · RenewalProtection

**13 December 2026.** The [Lean unit](Checked/RenewalProtection.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM007, THM007, PROP007 and COR007.

The unit checks the affine identities, ray averaging, three-child optimum with its slack, uniform component, telescoping and final contraction arithmetic. It also checks the 1,024 odd inputs below 2,049 directly using odd parents and at most 65 X steps. The probabilistic optimization, submultiplicativity, interval algorithm and infinite renewal argument use the mathematical proofs and separate integer certificate. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/RenewalProtection.lean` in this directory. The [finite certificate](../Certificates/ch15_renewal.py) scans the initial odds independently of the formal parent decoder, optimizes three small trit trees exhaustively and bounds the renewal factors through ten levels.

**SHA-256** `7c080bb9a6877bbf7ad50374ef45bb9142b5cfb5a253bc2d347ad49b09a95f4d`

## Compiler report

```text
'Primorial.RenewalProtection.Vscale' depends on axioms: [propext, Quot.sound]
'Primorial.RenewalProtection.legal_children' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.first_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.kernel_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.child_example' does not depend on any axioms
'Primorial.RenewalProtection.optimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.local_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.nonnegative' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.split_example' does not depend on any axioms
'Primorial.RenewalProtection.parent_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.rotation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.uniform_part' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RenewalProtection.strict_drop' depends on axioms: [propext, Quot.sound]
'Primorial.RenewalProtection.split_depth' depends on axioms: [propext]
'Primorial.RenewalProtection.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.RenewalProtection.excess' depends on axioms: [propext, Quot.sound]
'Primorial.RenewalProtection.initial_odds' does not depend on any axioms
'Primorial.RenewalProtection.budget' does not depend on any axioms
```
