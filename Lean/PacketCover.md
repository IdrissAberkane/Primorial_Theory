# Chapter 19 · PacketCover

**13 December 2026.** The [Lean unit](Checked/PacketCover.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH19.md) uses it in part A.

**Checked components.** Conservation, centring, point cost, the two-column price identity, weak pricing and zero slack. The arithmetic example includes the half weights, the integral maximum bound and the separation argument. The final identities cover layer costs and a sharpness calculation. Formal coverage is partial. Linear optimization, the complete mass construction and the discrepancy bounds use the written proofs. The [finite checks](../Certificates/ch19_cover.py) supply independent evidence.

Run `lean -DwarningAsError=true Checked/PacketCover.lean` in this directory.

**SHA-256** `bc33b27debad24eb91ebdb4ced92850be9f363f438e4f9b7268058365263030a`

## Compiler report

```text
'Primorial.PacketCover.conservation' depends on axioms: [propext, Quot.sound]
'Primorial.PacketCover.centered' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.point_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.paid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.price_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.weak_price' depends on axioms: [propext]
'Primorial.PacketCover.equality' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.two_edges' depends on axioms: [propext, Quot.sound]
'Primorial.PacketCover.halves' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.whole' depends on axioms: [propext, Quot.sound]
'Primorial.PacketCover.separate' depends on axioms: [propext, Quot.sound]
'Primorial.PacketCover.binary_digit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.pair_layers' depends on axioms: [propext, Quot.sound]
'Primorial.PacketCover.active_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.residual_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCover.sharp' depends on axioms: [propext, Quot.sound]
```
