# Chapter 9 · VerticalCuts

**12 December 2026.** [The Lean unit](Checked/VerticalCuts.lean) verifies 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH09.md) uses it for CH09.PROP002, THM005, THM010, COR002 and PROP005.

Cuts count occurrences of a designated letter and require it at the end of each nonempty word. The proof recovers a cut and its suffix, verifies product counts, block powers under supermultiplicativity and the telescoping comparison with denominators cleared. The finite-resolution reduction, limit, strict improvement of a feasible table and identification of the rate are written arguments.

Run `lean -DwarningAsError=true Checked/VerticalCuts.lean` in this directory. The [integer tests](../Certificates/ch09_cuts.py) complement the Lean declarations. Formal coverage remains partial.

**SHA-256** `2a78ed33cb1c971ec1b683ef75dff4a0790db985b9f63805214ed2042d95d07e`

## Compiler report

```text
'Primorial.VerticalCuts.strip' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.recover' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.appendCut' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.splitBirth' depends on axioms: [propext]
'Primorial.VerticalCuts.budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VerticalCuts.joint_card' depends on axioms: [propext]
'Primorial.VerticalCuts.fibres' depends on axioms: [propext]
'Primorial.VerticalCuts.terminal_reserve' does not depend on any axioms
'Primorial.VerticalCuts.powers' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.block_floor' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.subweight' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.transfer' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.ceiling_three' depends on axioms: [propext, Quot.sound]
'Primorial.VerticalCuts.example_lower' does not depend on any axioms
```
