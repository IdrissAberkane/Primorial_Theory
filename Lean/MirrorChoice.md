# Chapter 17 · MirrorChoice

**13 December 2026.** The [Lean unit](Checked/MirrorChoice.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part E.

**Checked components.** Integer expansions for the paired density and aggregation of child scores, the square sum bounds on a centred list, the obstruction from the six displayed triples, both count penalties, the minimization of the split arc formula and the position of the joining endpoint. Formal coverage is partial. Identification of the functions with probabilities, the chain construction, Fourier variance and the counting interpretation use the written proofs. The [certificate](../Certificates/ch17_mirror.py) checks examples separately.

Run `lean -DwarningAsError=true Checked/MirrorChoice.lean` in this directory.

**SHA-256** `281a2adaa14cfb7c51d0253421fd8f04ae9fed55f2a34d322ca1de9b6c298349`

## Compiler report

```text
'Primorial.MirrorChoice.pooled' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.pair_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.lift_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.sum_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.one_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.square_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.weighted_drop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.branch_drop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.obstruction' does not depend on any axioms
'Primorial.MirrorChoice.total_scores' does not depend on any axioms
'Primorial.MirrorChoice.square_penalty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.low_penalty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.high_penalty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.optimal_arc' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorChoice.joined' depends on axioms: [propext, Classical.choice, Quot.sound]
```
