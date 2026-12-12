# Chapter 11 · PhaseEnsemble

**12 December 2026.** The [Lean unit](Checked/PhaseEnsemble.lean) checks 18 declarations under Lean 4.36.0 with Std. Run `lean -DwarningAsError=true Checked/PhaseEnsemble.lean` in this directory.

- CH11.LEM003. Finite geometric balance, normalization and activity factors.
- CH11.THM003. Rational response identities and cancellation in the covariance inverse.
- CH11.PROP003. Geometric digit probabilities, mean under three refinements and entropy algebra.
- CH11.COR003. Mean-cost identity and fourth-power expansion used for independent centred increments.

The [finite checks](../Certificates/ch11_mean.py) compare the phase counts, covariance and geometric-digit calculations, then enclose the entropy crossing by rationals. The infinite sums, derivatives, concentration estimates and singularity argument are proved in the [chapter](../Chapters/CH11.md). Formal coverage is partial.

**SHA-256** `da0af81af2127abcb0f00acd67119296a3a94b41b852b8b177ad80f311e75dbc`

## Compiler report

```text
'Primorial.PhaseEnsemble.finite_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.stop_law' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.two_orders' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.mean_response' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.dual_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.iso_v_birth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.inverse_entry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.hessian_entry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.iso_x' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.geometric_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.double_power' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.geometric_digit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.gear_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.refine_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.entropy_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.mean_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.fourth_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseEnsemble.fourth_power' depends on axioms: [propext, Classical.choice, Quot.sound]
```
