# CH07 · Affine codings and a whole-word exchange

**12 December 2026.** [Exchange.lean](Checked/Exchange.lean) contains fourteen declarations for [Chapter 7](../Chapters/CH07.md). It uses the $u$ coordinate and the clock $Bu-1$. The formal results are components of the written proofs.

| Declarations | Scope |
|---|---|
| `tick`, `converted`, `physical` | Clock coordinates of one letter, including the ACV correction in the physical weight |
| `difference`, `scaled`, `lift` | Cancellation of the offset and transport of a whole progression with one common free index |
| `swap`, `shifted` | Exact comparison of two seat positions after clearing the denominator and factoring the geometric sum |
| `composite`, `step_unit`, `acv_offsets` | Composition of offsets and reduction at every spent prime, including the three ACV letters and AC |
| `root_loop`, `code_cases`, `recover_parent` | Fixed C point, disjoint carrier classes and the three possible inverse formulas |

Run `lean -DwarningAsError=true Checked/Exchange.lean` in this directory with Lean 4.36.0. All declarations passed. The axiom report for `acv_offsets` is empty. The others use `propext`, `Classical.choice` and `Quot.sound`. The valuation proof, the phase-space statements, the numerical coverage qualifications and the measure arguments appear in the chapter. The [certificate](../Certificates/ch07_exchange.py) tests the lattice and clock laws by direct evaluation.

SHA-256 `3664cbb79c6b8e26d2343b72d08e7834efec4df4aefc078bf1d41183a018e2f1`
