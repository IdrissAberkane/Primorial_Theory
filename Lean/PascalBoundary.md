# Chapter 17 · PascalBoundary

**13 December 2026.** The [Lean unit](Checked/PascalBoundary.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part G.

**Checked components.** The first split and trit rotation arithmetic, deletion of complete triples under the zero-sum hypothesis, residual length, quadratic bound on sibling counts, sign and exponent changes for negative budgets, minimum total of positive waits and the blocked second action. Formal coverage is partial. The spectral identities, generating functions and induction on legal words use written proofs. The [finite checks](../Certificates/ch17_pascal.py) use direct integer paths and modular recursions.

Run `lean -DwarningAsError=true Checked/PascalBoundary.lean` in this directory.

**SHA-256** `b3893efc454bedd56c7d7910c333d782097954627ae58968ddd278c74d72feb8`

## Compiler report

```text
'Primorial.PascalBoundary.cut' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.first_launch' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalBoundary.trit' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.third_copy' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.active_count' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.fold_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalBoundary.triangle_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalBoundary.triangle_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalBoundary.degree_step' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.flip' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.relative_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalBoundary.flip_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalBoundary.strict_waits' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.blocked_next' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalBoundary.blocked_forward' does not depend on any axioms
'Primorial.PascalBoundary.shared_window' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.borrowed' depends on axioms: [propext, Quot.sound]
'Primorial.PascalBoundary.erase_three' depends on axioms: [propext, Quot.sound]
```
