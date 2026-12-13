# CH09 · Orthogonal V launches

**13 December 2026.** [OrthogonalLaunch.lean](Checked/OrthogonalLaunch.lean) checks eight theorems with Lean 4.36.0 and bundled Std. Its coverage of [Chapter 9](../Chapters/CH09.md) is partial.

- **CH09.PROP007.** Given the count hypotheses, `local_growth` gives the three-term lower bound. The identity `surplus` splits the excess into the two nonnegative remainders. The chapter justifies the count hypotheses in the arithmetic tree.
- **CH09.THM014.** For a nonempty reduced word, the first V is implicit. The list `hs` contains the completed X runs and `a` is the current run. The pair `launch hs a` gives the horizontal coordinates and total X count. The theorem `read_back` recovers the inputs for any finite list. The equations `x_step` and `v_step` describe one vertical move and a new horizontal coordinate. By `lower_face`, the total height equals the sum of the completed runs exactly when the last run is empty. The geometric statements about real convex hulls are proved in the chapter.
- **CH09.COR005.** The lemmas `steps_add` and `ternary` show that three consecutive blocks of $3^k$ iterations give $3^{k+1}$ iterations of the same operator. The chapter identifies the operator for legal V launches.

Run `lean -DwarningAsError=true Checked/OrthogonalLaunch.lean` in this directory.

SHA-256 `38c2674bf652e349e420200f0d1a5943d09121383ec33cf4bb1227446bb73321`

## Verification output

```text
'Primorial.OrthogonalLaunch.local_growth' depends on axioms: [propext, Quot.sound]
'Primorial.OrthogonalLaunch.surplus' depends on axioms: [propext, Quot.sound]
'Primorial.OrthogonalLaunch.read_back' depends on axioms: [propext, Quot.sound]
'Primorial.OrthogonalLaunch.x_step' depends on axioms: [propext]
'Primorial.OrthogonalLaunch.v_step' depends on axioms: [propext]
'Primorial.OrthogonalLaunch.lower_face' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrthogonalLaunch.steps_add' does not depend on any axioms
'Primorial.OrthogonalLaunch.ternary' depends on axioms: [propext, Quot.sound]
```
