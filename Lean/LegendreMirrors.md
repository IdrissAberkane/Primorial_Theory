# Chapter 20 · LegendreMirrors

**13 December 2026.** The [Lean unit](Checked/LegendreMirrors.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH20.md) uses it in Part C.

**Checked components.** Uniqueness under a held residue, the nearest-even formula's threshold and error, the finite mirror census, large-factor comparisons, a Walsh identity, the forced bit and two-set inclusion and exclusion. Formal coverage is partial. The [finite checks](../Certificates/ch20_mirrors.py) compare residues and joint energies directly. The asymptotic arguments and the full spectral calculation use the written proofs.

Run `lean -DwarningAsError=true Checked/LegendreMirrors.lean` in this directory.

**SHA-256** `b452efddb17f86b66bf1bcab0c1c6eec8c816f7d1fb83b17f1206ab402b68452`

## Compiler report

```text
'Primorial.LegendreMirrors.fixed_partner' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreMirrors.tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreMirrors.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreMirrors.rounding' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreMirrors.census' does not depend on any axioms
'Primorial.LegendreMirrors.two_large' does not depend on any axioms
'Primorial.LegendreMirrors.tail_grid' does not depend on any axioms
'Primorial.LegendreMirrors.walsh_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreMirrors.local_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreMirrors.one_axis' does not depend on any axioms
'Primorial.LegendreMirrors.parity_condition' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreMirrors.invert_two' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreMirrors.fibre_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreMirrors.three_choices' depends on axioms: [propext, Quot.sound]
```
