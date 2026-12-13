# Chapter 13 · ExchangeLaw

**13 December 2026.** The [Lean unit](Checked/ExchangeLaw.lean) checks 21 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM006, THM006, PROP006 and COR006.

It checks affine composition, the terminal congruence, the two types of suffix split, both mirror identities and the first pincer step. It verifies the common displacement of the two swaps, its translation equation, the unit tests at two and three, the criterion for an output gap and the cleared equations on the three eleven-term progressions. It also checks block order, within-block residue separation, suffix differences and the launch budget. The general Fourier and valuation proofs, formal word enumeration, maximality census and isometry of replicated packets have written or independent computational support. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/ExchangeLaw.lean` in this directory. The [finite certificate](../Certificates/ch13_exchange.py) reconstructs the remainder sets by both ends of a word and checks the actual three eleven-term lists, including root paths.

**SHA-256** `03a158990307bcbf713d8939974134445694bea7b13c33ac7ea9bb212cb8ade7`

## Compiler report

```text
'Primorial.ExchangeLaw.affine_join' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.phase_iff' does not depend on any axioms
'Primorial.ExchangeLaw.suffix_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.odd_split' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.double_split' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.mirror_A' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.mirror_C' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.pincer' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.pair_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.common_translation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.odd_after_division' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.first_digit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.gap_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.lift_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.first_eleven' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.second_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.same_block' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.order_blocks' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.suffix_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ExchangeLaw.budget' depends on axioms: [propext, Quot.sound]
'Primorial.ExchangeLaw.example_grid' does not depend on any axioms
```
