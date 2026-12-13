# Chapter 14 · RailCurrent

**13 December 2026.** The [Lean unit](Checked/RailCurrent.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM007, THM007, PROP007 and COR007.

The formal coverage includes scalar telescoping, centering, physical height arithmetic, dipole comparison, concrete legal ACV words, two clock censuses, shared slopes for all nonnegative lift parameters in the example and the arithmetic of both tail factors. The Fourier and total variation arguments, infinite sums and general conditional identities are proved in writing. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/RailCurrent.lean` in this directory. The [finite certificate](../Certificates/ch14_rails.py) checks currents, dipoles, conditional charges and conductor energy after tail completion.

**SHA-256** `b0f301ede0b4aa912393170420fc7081c4cf8efa43e8597c5709e8a39cfb05c5`

## Compiler report

```text
'Primorial.RailCurrent.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.RailCurrent.leakage' depends on axioms: [propext, Quot.sound]
'Primorial.RailCurrent.height' depends on axioms: [propext, Quot.sound]
'Primorial.RailCurrent.starters' does not depend on any axioms
'Primorial.RailCurrent.joined_clock' does not depend on any axioms
'Primorial.RailCurrent.aligned_clock' does not depend on any axioms
'Primorial.RailCurrent.dipole_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailCurrent.odd_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailCurrent.dipole_increment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailCurrent.aligned_tv' does not depend on any axioms
'Primorial.RailCurrent.three_tones' does not depend on any axioms
'Primorial.RailCurrent.phase_words' does not depend on any axioms
'Primorial.RailCurrent.shared_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailCurrent.clock_repeat' depends on axioms: [propext, Quot.sound]
'Primorial.RailCurrent.factor_nine' does not depend on any axioms
'Primorial.RailCurrent.factor_three' does not depend on any axioms
```
