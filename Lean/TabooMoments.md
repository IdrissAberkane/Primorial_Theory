# Chapter 22 · TabooMoments

**13 December 2026.** The [Lean unit](Checked/TabooMoments.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH22.md) uses it in Part A.

**Checked components.** The unit covers local inclusion and exclusion, the two-label product, mixture and pair arithmetic, the first and second differences of the positive part, the span length calculation, the histogram total, mean, variance, top ratio and span thresholds. Formal coverage is partial. The general product law, cyclic double count and sampling assertions use written proofs. The [finite checks](../Certificates/ch22_moments.py) independently verify the census and examples.

Run `lean -DwarningAsError=true Checked/TabooMoments.lean` in this directory.

**SHA-256** `98d89acd4a14a5a181deac5ddd469fd1da28a45f5a701c4c86807a497630b9dc`

## Compiler report

```text
'Primorial.TabooMoments.two_shifts' depends on axioms: [propext, Quot.sound]
'Primorial.TabooMoments.repeat_shift' depends on axioms: [propext, Quot.sound]
'Primorial.TabooMoments.three_shifts' depends on axioms: [propext, Quot.sound]
'Primorial.TabooMoments.repeated_label' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooMoments.mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooMoments.triangular_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooMoments.pair_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooMoments.tail_indicator' depends on axioms: [propext, Quot.sound]
'Primorial.TabooMoments.span_recovery' depends on axioms: [propext, Quot.sound]
'Primorial.TabooMoments.span_count' depends on axioms: [propext, Quot.sound]
'Primorial.TabooMoments.gap_example' does not depend on any axioms
'Primorial.TabooMoments.histogram_total' does not depend on any axioms
'Primorial.TabooMoments.histogram_mean' does not depend on any axioms
'Primorial.TabooMoments.histogram_variance' does not depend on any axioms
'Primorial.TabooMoments.top_count' does not depend on any axioms
'Primorial.TabooMoments.span_extrema' depends on axioms: [propext, Classical.choice, Quot.sound]
```
