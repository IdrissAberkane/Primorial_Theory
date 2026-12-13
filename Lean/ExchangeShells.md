# Chapter 19 · ExchangeShells

**13 December 2026.** The [Lean unit](Checked/ExchangeShells.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH19.md) uses it in Part C.

**Checked components.** Conservation of a timing budget, the integer comparison, the quotient and remainder bounds, clipping, shell examples and a two-level weight split. The global partition, binomial bound and growing-depth estimates use the written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch19_exchange.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/ExchangeShells.lean` in this directory.

**SHA-256** `05af5c78b20e131b57b64e558c05ba2fc920fcf2bb934684e11459e3670a4c6d`

## Compiler report

```text
'Primorial.ExchangeShells.shift' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.offset' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.separate' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.seats' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.reserve' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.rectangles' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.corner' depends on axioms: [propext]
'Primorial.ExchangeShells.clipped' does not depend on any axioms
'Primorial.ExchangeShells.count' does not depend on any axioms
'Primorial.ExchangeShells.lower_shell' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.next_shell' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeShells.layer' depends on axioms: [propext, Classical.choice, Quot.sound]
```
