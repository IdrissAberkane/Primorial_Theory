# Chapter 15 · PhasePackets

**13 December 2026.** The [Lean unit](Checked/PhasePackets.lean) checks 20 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM006, THM006, PROP006 and COR006.

The unit checks numerical strides, the paired output formulas and triple, wait budgets, the three affine height steps, displayed phase examples and geometric offsets. The valuation argument, rotation gaps, first-crossing count and physical protection bounds rely on the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/PhasePackets.lean` in this directory. The [finite certificate](../Certificates/ch15_packets.py) supplies independent numerical checks.

**SHA-256** `da66931f6cff2fd59aafdb51d3645d55f6df065d3f6b26d39ad1d8b3fbe73898`

## Compiler report

```text
'Primorial.PhasePackets.stride' does not depend on any axioms
'Primorial.PhasePackets.capacity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhasePackets.first_line' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.second_line' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.triple' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhasePackets.placements' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.slot' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.stepV' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.stepA' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.stepC' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.width' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.exampleNet' does not depend on any axioms
'Primorial.PhasePackets.budget' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.round_down' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.constants' does not depend on any axioms
'Primorial.PhasePackets.ratio' does not depend on any axioms
'Primorial.PhasePackets.coarse_phase' depends on axioms: [propext, Quot.sound]
'Primorial.PhasePackets.daughter_phases' does not depend on any axioms
'Primorial.PhasePackets.offset' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhasePackets.geometric' depends on axioms: [propext, Quot.sound]
```
