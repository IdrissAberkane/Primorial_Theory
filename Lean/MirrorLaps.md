# Chapter 9 · Adjacent and complementary launches

16 December 2026. [MirrorLaps.lean](Checked/MirrorLaps.lean) was checked with Lean 4.36.0 and Std. Formal coverage of [Chapter 9](../Chapters/CH09.md) is partial.

- CH09.THM025 uses `poles` and `squareHit` for the two polynomial comparisons and the marked square hit. `twoLengths` derives the simultaneous arc lengths, maximum cost and A hit cost from the starting ticks.
- CH09.THM026 uses `cut` for the equivalence of the path budget and separation inequalities and `retry` for the second launch after a failed cut. `scaledRatio` and `permutationStep` are algebraic identities for the change in the affine coordinate and its reciprocal factor.

The valuation arguments, ternary permutation, boundary proof, cubic example, selection and disjointness use written proofs. Run `lean -DwarningAsError=true Checked/MirrorLaps.lean` inside Lean.

SHA-256 `4bc5a360057511dd0baa9b982e20e402456df165007f78711f1f3a140ff30163`

## Verification output

```text
'Primorial.MirrorLaps.poles' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorLaps.squareHit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorLaps.twoLengths' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorLaps.cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorLaps.retry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorLaps.scaledRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MirrorLaps.permutationStep' depends on axioms: [propext, Classical.choice, Quot.sound]
```
