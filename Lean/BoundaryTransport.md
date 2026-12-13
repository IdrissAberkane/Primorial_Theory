# Chapter 17 · BoundaryTransport

**13 December 2026.** The [Lean unit](Checked/BoundaryTransport.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part B.

**Checked components.** Centred products, transport and cross terms, pairwise loss and equality, clipping signs, legal ternary lifts and quadratic costs on two three-cell fibres. Formal coverage is partial. The [finite checks](../Certificates/ch17_transport.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/BoundaryTransport.lean` in this directory.

**SHA-256** `b8e82d04e19449e53aa42d05e62400f8fcfbd333a70fcc96a6f4a46160339ea3`

## Compiler report

```text
'Primorial.BoundaryTransport.row_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.hidden_zero' depends on axioms: [propext, Quot.sound]
'Primorial.BoundaryTransport.event_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.chain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.cross' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.collision' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.equality_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.cut_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.clipping' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.simplex' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.c_lifts' depends on axioms: [propext, Quot.sound]
'Primorial.BoundaryTransport.a_lifts' depends on axioms: [propext, Quot.sound]
'Primorial.BoundaryTransport.one_surplus' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.three_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTransport.six_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
```
