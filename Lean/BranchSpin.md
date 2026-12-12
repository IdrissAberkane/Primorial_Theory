# Chapter 12 · BranchSpin

**12 December 2026.** The [Lean unit](Checked/BranchSpin.lean) checks 19 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses it for CH12.LEM008, THM008, PROP008 and COR008.

- The odd power, signed count and paired cancellation identities, the affine outputs of the two example words and a cleared boundary crossing are verified exactly.
- The rational kernel entries are `same r = (1+r)/2` and `flip r = (1-r)/2`. The checks include normalization, signed mean and composition.
- The three-sector transition counts are enumerated by the kernel on all nine pairs. The unit checks the two-class projection, stationary proportions and the lag recurrence for the number of returns to the middle sector after starting there.
- The cyclic cell sums, quadratic balance reduction, difference factorization and stationary example are checked with cleared denominators.

The passage to prime-indexed limits, the identification of the stochastic laws and the entropy arguments are written proofs. Formal coverage remains partial. Run `lean -DwarningAsError=true Checked/BranchSpin.lean` in this directory.

**SHA-256** `589c310bef5eaec61461728ad72da49126af3a5f429245a382d502dcb70ee43f`

## Compiler report

```text
'Primorial.BranchSpin.power_three_odd' depends on axioms: [propext, Quot.sound]
'Primorial.BranchSpin.sign_excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.even_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.adjacent_branches' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.boundary_step' depends on axioms: [propext, Quot.sound]
'Primorial.BranchSpin.two_same' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.two_flip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.stationary_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.compose_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.gap_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.sector_counts' does not depend on any axioms
'Primorial.BranchSpin.lumped' does not depend on any axioms
'Primorial.BranchSpin.stationary_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.middle_lag' depends on axioms: [propext, Quot.sound]
'Primorial.BranchSpin.covariance_num' depends on axioms: [propext, Quot.sound]
'Primorial.BranchSpin.cyclic_cells' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.balance_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BranchSpin.stationary_type' does not depend on any axioms
```
