# Chapter 9 · PhaseAccess

**12 December 2026.** [The Lean unit](Checked/PhaseAccess.lean) verifies 9 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH09.md) uses it for CH09.THM011 and COR003.

The inductive birth relation has a horizontal last letter. The split theorem decomposes the exact counts, including the last move as a separate case. The universal predicate can be advanced by any number of extra vertical moves. The certificate checks the finite masks and witnesses in (49)–(51). The last arithmetic comparison verifies the rounding in (52).

Run `lean -DwarningAsError=true Checked/PhaseAccess.lean` in this directory. The [integer tests](../Certificates/ch09_access.py) complement the Lean declarations. Formal coverage remains partial.

**SHA-256** `f5095553bd2e9fb14caa0ef5981c22d16ff41955cff7ef9d48b014b9687fbf66`

## Compiler report

```text
'Primorial.PhaseAccess.positive' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseAccess.zero_X' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseAccess.split' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseAccess.extra' does not depend on any axioms
'Primorial.PhaseAccess.more' does not depend on any axioms
'Primorial.PhaseAccess.sharp' depends on axioms: [propext]
'Primorial.PhaseAccess.divA' depends on axioms: [propext]
'Primorial.PhaseAccess.count' does not depend on any axioms
'Primorial.PhaseAccess.complete_count' does not depend on any axioms
```
