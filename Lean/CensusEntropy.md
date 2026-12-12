# Chapter 10 · CensusEntropy

**12 December 2026.** [The Lean unit](Checked/CensusEntropy.lean) checks 13 theorems under Lean 4.36.0 using Std for [Chapter 10](../Chapters/CH10.md), CH10.PROP007 and CH10.COR006.

The product identity clears the denominators after multiplying (45) by the total mass and exponentiating. The one-wait example checks the nonempty multiplicities. Repeated prefix sums give the placement rows. The unit proves positivity, the first two difference signs and the three inequalities for the trit counts, then checks the limiting example by integer arithmetic. The passage to logarithms, the combinatorial identification and the analytic limit have written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/CensusEntropy.lean` in this directory. The [integer certificate](../Certificates/ch10_census.py) independently enumerates phase multiplicities.

**SHA-256** `ca31b3490e2f9a91369cd392f49683a89f65505218e3c881567e7dac19499cdb`

## Compiler report

```text
'Primorial.CensusEntropy.scale' depends on axioms: [propext]
'Primorial.CensusEntropy.balance' depends on axioms: [propext]
'Primorial.CensusEntropy.one_wait' does not depend on any axioms
'Primorial.CensusEntropy.level_step' depends on axioms: [propext]
'Primorial.CensusEntropy.positive' depends on axioms: [propext, Quot.sound]
'Primorial.CensusEntropy.decreasing' depends on axioms: [propext, Quot.sound]
'Primorial.CensusEntropy.strict' depends on axioms: [propext, Quot.sound]
'Primorial.CensusEntropy.convex' depends on axioms: [propext, Quot.sound]
'Primorial.CensusEntropy.wheel_dec' depends on axioms: [propext, Quot.sound]
'Primorial.CensusEntropy.wheel_strict' depends on axioms: [propext, Quot.sound]
'Primorial.CensusEntropy.wheel_convex' depends on axioms: [propext, Quot.sound]
'Primorial.CensusEntropy.trit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CensusEntropy.limit_fifth' does not depend on any axioms
```
