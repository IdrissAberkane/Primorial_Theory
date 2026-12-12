# Chapter 10 · PhaseAveraging

**12 December 2026.** [The Lean unit](Checked/PhaseAveraging.lean) verifies 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH10.md) uses it for CH10.LEM003, THM003, PROP003 and THM004.

For rational data, the unit verifies the backward conditional equality test at positive output masses, block mass preservation, idempotence, reindexing and the weighted sum identity in a mixture. The final theorem proves that the first m moments determine m rational coefficients at distinct rational slopes. Its induction removes a slope by subtracting consecutive scaled moments. The written proof supplies the entropy identities, logarithmic differentiation, the passage to real slopes and the classification of every transition satisfying (18). Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/PhaseAveraging.lean` in this directory. The [finite tests](../Certificates/ch10_mix.py) cover the six observations modulo six, a random binary flip and two complete rational grids of stationary kernels on three states. Equation (19) is checked with exact prime exponents and (20) with integer moments.

**SHA-256** `5a4793a7d2b6e4de0c0ea3ace9208ff49ce5a0d4ca5288dae4e6317cce719a46`

## Compiler report

```text
'Primorial.PhaseAveraging.total_cons' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.total_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.scaled' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.permuted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.backward' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.reset_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.twice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.fibre_term' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.pooled' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.pooled_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.moment_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.remove' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseAveraging.separation' depends on axioms: [propext, Classical.choice, Quot.sound]
```
