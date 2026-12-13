# CH09 · Iterated phase shifts on the path through 121

**13 December 2026.** [RollPhase.lean](Checked/RollPhase.lean) checks 26 declarations with Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, and bundled Std. The formal coverage of [Chapter 9](../Chapters/CH09.md) is partial.

- **CH09.THM018.** In odd coordinates `walk` evaluates each legal letter from 1, omitting the C loop. The tuple gives the final odd, V count, A count, C count and largest odd seen. The named paths for 3077, 1619, 121, 161, 31, 27, 485 and 63 evaluate the complete words. The trit depths at the two exits from 121 are four and five respectively. The general identities `split`, `rollA` and `rollC` use cleared integer equations for legal transitions. The evaluations in `four_steps` check the three A runs. The identity `progression` verifies the change in the step size from 1458 to 288 over four A letters. The predicate `tick n x q` tests $4^{n+1}\equiv3x+1\pmod{3q}$. The results `one_phase`, `three_lifts` and `vertical_costs` check the stated congruences. The induction in `clock` gives $3(V^m(1)+1)=2(2^{2m+1}+1)$. The proof of `half_power` repeats the elementary cube induction in [PhaseFold](PhaseFold.md). Then `half_hit` proves the hit at $2m+1=3^r$. The minimality statement `first_hit` assumes the V clock is injective on the first $3^r$ positions, as established in the written argument.
- **CH09.PROP008.** The witness `path1457` uses six Vs. The result `six_trits` gives its exact ternary depth. The kernel calculation `five_v_exclusion` evaluates the entire reduced tree at a ceiling of five Vs, checking $x+1\not\equiv0\pmod{243}$ at each visited node. The recursion requires successful tests at the current node, its V descendant if the allowance permits, and its horizontal descendant if legal. The zero-fuel case returns false, so a true result certifies that no branch was left unfinished. The interpretation of this recursion and the saturation counts are supplied in the chapter.
- **CH09.THM019.** The lemma `complement` checks the range and additive displacement of a reflected radix digit. The lemma `signed_shift` verifies a signed translation after multiplication by a positional weight. The construction of the positions, their ACV interpretation and the quantitative bound are written proofs.

Run `lean -DwarningAsError=true Checked/RollPhase.lean` in this directory.

SHA-256 `83145cb79fb84ea5e283f72a951a4c8002d74e9ce430a15fe242cd87e0040230`

## Verification output

```text
'Primorial.RollPhase.path121' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path161' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path31' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path27' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path485' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path63' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.trit_depths' depends on axioms: [propext]
'Primorial.RollPhase.split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.rollA' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.rollC' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.clock' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.half_power' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.half_hit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.first_hit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path3077' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path1619' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.path1457' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.six_trits' depends on axioms: [propext]
'Primorial.RollPhase.four_steps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.progression' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.one_phase' does not depend on any axioms
'Primorial.RollPhase.three_lifts' does not depend on any axioms
'Primorial.RollPhase.vertical_costs' does not depend on any axioms
'Primorial.RollPhase.complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.signed_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RollPhase.five_v_exclusion' does not depend on any axioms
```
