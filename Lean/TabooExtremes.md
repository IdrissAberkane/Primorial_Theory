# Chapter 22 · TabooExtremes

**13 December 2026.** The [Lean unit](Checked/TabooExtremes.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH22.md) uses it in Part G.

**Checked components.** Differences, product thresholds, conditional counts, complementary windows and finite examples. The uniform logarithmic estimates have written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch22_extremes.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/TabooExtremes.lean` in this directory.

**SHA-256** `8f9968a2ff7a8495144798196193465932ff1cd45bce013464dd266685e7d00d`

## Compiler report

```text
'Primorial.TabooExtremes.pair_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooExtremes.first_crossing' does not depend on any axioms
'Primorial.TabooExtremes.mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooExtremes.two_completions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooExtremes.missing_tail' depends on axioms: [propext, Quot.sound]
'Primorial.TabooExtremes.unavailable' depends on axioms: [propext, Quot.sound]
'Primorial.TabooExtremes.remove_weights' depends on axioms: [propext, Quot.sound]
'Primorial.TabooExtremes.split_record' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooExtremes.stopped_visits' depends on axioms: [propext, Quot.sound]
'Primorial.TabooExtremes.stopped_mass' depends on axioms: [propext, Quot.sound]
'Primorial.TabooExtremes.leaf' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooExtremes.complete_turns' depends on axioms: [propext, Quot.sound]
'Primorial.TabooExtremes.opposite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooExtremes.band_example' does not depend on any axioms
'Primorial.TabooExtremes.worst' does not depend on any axioms
```
