# Chapter 15 · BinaryPolarization

**13 December 2026.** The [Lean unit](Checked/BinaryPolarization.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM005, THM005, PROP005 and COR005.

The unit checks the two-sided budget algebra, the affine formulas for terminal blocks, the valuation threshold, exact shell cut, reconstruction identity and finite overlap arithmetic. The simplex comparison, conditional concentration, limiting laws and general code bijection use the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/BinaryPolarization.lean` in this directory. The [finite certificate](../Certificates/ch15_binary.py) supplies independent numerical checks.

**SHA-256** `d87b6f27bf9cbda03b64390425bc7f44b98b8b33901f8f0360ad31d238a79b53`

## Compiler report

```text
'Primorial.BinaryPolarization.box_upper' depends on axioms: [propext, Quot.sound]
'Primorial.BinaryPolarization.suffix_lower' depends on axioms: [propext, Quot.sound]
'Primorial.BinaryPolarization.suffix_upper' depends on axioms: [propext, Quot.sound]
'Primorial.BinaryPolarization.split_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.terminal_delete' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.terminal_v' depends on axioms: [propext, Quot.sound]
'Primorial.BinaryPolarization.last_a' depends on axioms: [propext, Quot.sound]
'Primorial.BinaryPolarization.last_c' depends on axioms: [propext, Quot.sound]
'Primorial.BinaryPolarization.repeat_v' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.scaled_parity' depends on axioms: [propext]
'Primorial.BinaryPolarization.shallower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.shell_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.birth_even' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.birth_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.remove_shell' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.cylinders' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BinaryPolarization.clipped_order' depends on axioms: [propext, Quot.sound]
'Primorial.BinaryPolarization.example_overlap' does not depend on any axioms
```
