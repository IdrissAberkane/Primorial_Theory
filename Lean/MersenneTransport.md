# Chapter 23 · MersenneTransport

**14 December 2026.** The [Lean unit](Checked/MersenneTransport.lean) checks 26 finite components of [Part N](../Chapters/CH23.md#mersenne-transform) in Lean 4.36.0 with Std.

- CH23.THM024 and CH23.THM025 cover shifts, the group law, the V iterate and affine lifting.
- CH23.PROP015 covers the projective determinant identity and the failure of uncorrected Fibonacci residues.
- CH23.THM026 and CH23.COR017 cover factor products, overshoot, the two local certificates and an independent division check for all integers from 2 through 90 against 8191.
- CH23.THM027 covers the cofactor invariant and the two mirror polynomials.
- CH23.THM028, CH23.THM029 and CH23.PROP016 cover parts of the finite variation, frequency separation and one-visit arguments.

- CH23.THM030 covers the binary product identity, the full two-tick grid modulo 31 and the progression product behind the simultaneous-axis bound.

The general order, valuation, orbit, limit and sieve arguments are written proofs. These snippets check finite steps within them.

Run `lean -DwarningAsError=true Checked/MersenneTransport.lean` here.

**SHA-256** `1ffc06f4ab36a23dfe367e0cf8199ced9928106fb34b5b8b0db0c5263fb7c296`

## Compiler report

```text
'Primorial.MersenneTransport.compose' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.jump' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.transported_mirror' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.v_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.v_iterate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.affine_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.overlap' depends on axioms: [propext, Quot.sound]
'Primorial.MersenneTransport.projective_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.fib_counter' does not depend on any axioms
'Primorial.MersenneTransport.ap_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.local_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.one_turn' depends on axioms: [propext, Quot.sound]
'Primorial.MersenneTransport.eleven' does not depend on any axioms
'Primorial.MersenneTransport.thirteen' does not depend on any axioms
'Primorial.MersenneTransport.no_small_factor' does not depend on any axioms
'Primorial.MersenneTransport.cofactor_invariant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.mixed_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.image_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.tv_ceiling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.support_loss' depends on axioms: [propext]
'Primorial.MersenneTransport.separated' depends on axioms: [propext, Quot.sound]
'Primorial.MersenneTransport.reciprocal_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.one_visit' depends on axioms: [propext, Quot.sound]
'Primorial.MersenneTransport.binary_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MersenneTransport.two_ticks' does not depend on any axioms
'Primorial.MersenneTransport.subset_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
```
