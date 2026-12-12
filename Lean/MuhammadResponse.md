# Chapter 11 · MuhammadResponse

**12 December 2026.** [The Lean unit](Checked/MuhammadResponse.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH11.md) uses it for CH11.LEM006, THM006, PROP006 and COR006.

The unit checks the first rows of the reduced endpoint recursion, finite counting and pole identities, coefficient smoothing and algebraic steps in the response comparisons. The [integer certificate](../Certificates/ch11_muhammad.py) separately verifies the full finite enumeration, stochastic inequalities, weight enclosures and determinant signs. The analytic passage to the boundary and the global sign arguments remain manuscript proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/MuhammadResponse.lean` in this directory.

**SHA-256** `244a0bae46cb6843a250baaa320d934f807bf211a37dde32b0d4db1233e0a9d2`

## Compiler report

```text
'Primorial.MuhammadResponse.one_wait' does not depend on any axioms
'Primorial.MuhammadResponse.two_waits' does not depend on any axioms
'Primorial.MuhammadResponse.next_wait' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadResponse.blocked' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadResponse.terminal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MuhammadResponse.continuation_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MuhammadResponse.padded_cut' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadResponse.first_infinite' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadResponse.pole_numerator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MuhammadResponse.cutoff_order' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadResponse.smooth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MuhammadResponse.first_drop' does not depend on any axioms
'Primorial.MuhammadResponse.tail_gap' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadResponse.root_enclosure' does not depend on any axioms
'Primorial.MuhammadResponse.cross' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MuhammadResponse.common_degree' depends on axioms: [propext]
'Primorial.MuhammadResponse.compensate' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadResponse.reverse_mean' depends on axioms: [propext, Quot.sound]
```
