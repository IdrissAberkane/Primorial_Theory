# Chapter 24 · FrontierPhases

**13 December 2026.** The [Lean unit](Checked/FrontierPhases.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part F.

**Checked components.** One wait inequality, telescoping, integer caps, bounds for the exponential factors, the final comparison in the typical range, the birth supply at eleven Vs and phase refinement costs. Formal coverage is partial. The [independent certificate](../Certificates/ch24_phases.py) verifies the trit table. The word counts and asymptotic arguments have written proofs.

Run `lean -DwarningAsError=true Checked/FrontierPhases.lean` in this directory.

**SHA-256** `72bc7fcbd9a2bb64945bd6975493b86ddf4bc9186a36ec910d2423363b634fd8`

## Compiler report

```text
'Primorial.FrontierPhases.one_wait' depends on axioms: [propext]
'Primorial.FrontierPhases.telescoping' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPhases.cutoff' does not depend on any axioms
'Primorial.FrontierPhases.ceiling' does not depend on any axioms
'Primorial.FrontierPhases.majorant' does not depend on any axioms
'Primorial.FrontierPhases.trit_bits' does not depend on any axioms
'Primorial.FrontierPhases.weight_bits' does not depend on any axioms
'Primorial.FrontierPhases.multiplicity_bits' does not depend on any axioms
'Primorial.FrontierPhases.fraction_bits' does not depend on any axioms
'Primorial.FrontierPhases.exponent' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPhases.terminal_cap' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPhases.binary_room' does not depend on any axioms
'Primorial.FrontierPhases.triple' does not depend on any axioms
'Primorial.FrontierPhases.census' does not depend on any axioms
```
