# Chapter 12 · WordIntegral

**12 December 2026.** The [Lean unit](Checked/WordIntegral.lean) checks 19 declarations under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses it for CH12.LEM003, THM003, PROP003 and COR003.

The unit checks chronological iteration, scalar compensation and coverage algebra, waiting remainders and costs, geometric factors, three clock formulas, a positive comparison, the two rational moment thresholds and the packet and terminal budgets. The integral identity, entropy argument and construction of the balanced family are written proofs. The two pressure tables are tested by [the separate integer certificate](../Certificates/ch12_words.py). Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/WordIntegral.lean` in this directory.

**SHA-256** `959dfed761131c95108bbb9b5bddec090b33caeae7b610ada8f9324e9c68096a`

## Compiler report

```text
'Primorial.WordIntegral.compose' depends on axioms: [propext, Quot.sound]
'Primorial.WordIntegral.compensated' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.defect' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.packet_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.unique_packet' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.cost' depends on axioms: [propext, Quot.sound]
'Primorial.WordIntegral.geometric_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.entropy_cancel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.successor_A' depends on axioms: [propext, Quot.sound]
'Primorial.WordIntegral.successor_C' depends on axioms: [propext, Quot.sound]
'Primorial.WordIntegral.successor_blocked' depends on axioms: [propext, Quot.sound]
'Primorial.WordIntegral.tail_constants' does not depend on any axioms
'Primorial.WordIntegral.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.reset' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WordIntegral.dilution' does not depend on any axioms
'Primorial.WordIntegral.last_pair' depends on axioms: [propext, Quot.sound]
'Primorial.WordIntegral.budget' depends on axioms: [propext, Quot.sound]
'Primorial.WordIntegral.three_aligned' depends on axioms: [propext, Quot.sound]
```
