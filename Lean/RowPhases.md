# CH09 · Reproduction from a complete Muhammad row

**13 December 2026.** [RowPhases.lean](Checked/RowPhases.lean) checks four statements with Lean 4.36.0 and bundled Std. Its coverage of [CH09.THM015](../Chapters/CH09.md) is partial.

- `recover` proves that two words with the same number of Vs can be recovered uniquely along with their added waits and final letters. They need no condition on their last letters.
- `window` checks both endpoints of the allowed terminal range.
- `row_growth` gives the comparison with twice the tribonacci sequence, assuming the three initial counts and the row recurrence inequality for finite counts. `strict_gain` checks the resulting strict inequality.

The chapter proves that all the terminal launches exist and characterizes their image. It also handles infinite rows and the exponential rates.

Run `lean -DwarningAsError=true Checked/RowPhases.lean` in this directory.

SHA-256 `319a49358bb874d9fb3eefc31eefb6a78778c1bcd126be35546369e2e4f091a6`

## Verification output

```text
'Primorial.RowPhases.recover' depends on axioms: [propext, Quot.sound]
'Primorial.RowPhases.window' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RowPhases.row_growth' depends on axioms: [propext, Quot.sound]
'Primorial.RowPhases.strict_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
```
