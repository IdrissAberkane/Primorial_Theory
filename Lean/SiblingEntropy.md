# Chapter 19 · SiblingEntropy

**13 December 2026.** The [Lean unit](Checked/SiblingEntropy.lean) checks 19 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH19.md) uses it for CH19.LEM007, THM007, PROP007 and COR007.

The integer identities cover affine offsets and trit shifts, the size of the binary strip, telescoping and counting disjoint blocks, the exponential comparison by powers, a factorization in the curvature estimate and the four lifted residues. The probability laws, entropy arguments, differentiation and asymptotic comparisons use the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/SiblingEntropy.lean` in this directory. The [finite certificate](../Certificates/ch19_entropy.py) uses integers for the exponent decoder and rational bounds for the example at 13,000 steps. It uses floating-point tolerances for the entropy comparisons and small histograms. Its bounded independent exponents test (50)–(52) separately from the geometric-law estimate (53).

**SHA-256** `c19ffae6a19ffa2c27252be1a4a0b7087d955be36430db116693d83c25ecef97`

## Compiler report

```text
'Primorial.SiblingEntropy.affine_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.append_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.first_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.parity_decode' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.next_observation' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.fibre_reflect' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.entropy_cancel' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.prefix_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.binary_strip' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.deficit_bound' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.base_comparison' does not depend on any axioms
'Primorial.SiblingEntropy.growth_margin' does not depend on any axioms
'Primorial.SiblingEntropy.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.lower_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.blocks' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.capacity' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingEntropy.local_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.variance_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingEntropy.example_offsets' does not depend on any axioms
```
