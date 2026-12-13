# Chapter 18 · ZeroSector

**13 December 2026.** The [Lean unit](Checked/ZeroSector.lean) checks 15 components under Lean 4.36.0 with Std in [Part D](../Chapters/CH18.md).

**Scope.** The integer arguments check the two-clock gap for given grid indices, the quadratic correction, the square interval identity and the sum bound for newly admitted primes. They also cover the short and long arc implications from supplied bounds, arithmetic of the examples, the polynomial increment between consecutive resets, deletion stability, the conversion from first moment to spin and the exponent difference. For the two scales, the variable $u$ represents the sum of the centred angles after scaling. The occurrence of the indices, analytic estimates, full sweeps, range limits and asymptotic statements use separate arguments.

Run `lean -DwarningAsError=true Checked/ZeroSector.lean` in this directory.

**SHA-256** `fcbb396e4575b7b4d513b23b08c99e98da7834accc799e42ccad71f5860f259d`

## Compiler report

```text
'Primorial.ZeroSector.different_ticks' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.two_grids' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ZeroSector.square_slice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ZeroSector.new_mass' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.short_arc' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.long_arc' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.short_sweep' does not depend on any axioms
'Primorial.ZeroSector.long_sweep' does not depend on any axioms
'Primorial.ZeroSector.increasing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ZeroSector.deletion' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.deletion_example' does not depend on any axioms
'Primorial.ZeroSector.center_balance' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.spin_balance' depends on axioms: [propext, Quot.sound]
'Primorial.ZeroSector.power_gap' does not depend on any axioms
```
