# Chapter 17 · SpiralBoundary

**13 December 2026.** The [Lean unit](Checked/SpiralBoundary.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part F.

**Checked components.** Affine rails, orbit arithmetic, the six-cycle extremizer, prime-power tail comparisons, the loss bound for good prefixes and the two-level example. Formal coverage is partial. Fourier orthogonality, the trigonometric maximum and the selection argument use the written proofs. The [finite checks](../Certificates/ch17_spiral.py) give separate evidence.

Run `lean -DwarningAsError=true Checked/SpiralBoundary.lean` in this directory.

**SHA-256** `f28c9f60dd0d5f9e35857410ee141ec5a4ff8c4109907c75fb45f3d2b2ae06c0`

## Compiler report

```text
'Primorial.SpiralBoundary.step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpiralBoundary.orbit_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpiralBoundary.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpiralBoundary.cycle' does not depend on any axioms
'Primorial.SpiralBoundary.extremal' depends on axioms: [propext]
'Primorial.SpiralBoundary.complement' depends on axioms: [propext]
'Primorial.SpiralBoundary.half' depends on axioms: [propext, Quot.sound]
'Primorial.SpiralBoundary.partial_lap' depends on axioms: [propext, Quot.sound]
'Primorial.SpiralBoundary.prime_power' depends on axioms: [propext, Quot.sound]
'Primorial.SpiralBoundary.small_tail' depends on axioms: [propext, Quot.sound]
'Primorial.SpiralBoundary.distinct' depends on axioms: [propext, Quot.sound]
'Primorial.SpiralBoundary.prefix_loss' depends on axioms: [propext]
'Primorial.SpiralBoundary.good' depends on axioms: [propext, Quot.sound]
'Primorial.SpiralBoundary.two_levels' does not depend on any axioms
```
