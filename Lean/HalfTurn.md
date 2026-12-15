# Chapter 5 · HalfTurn

**15 December 2026.** [HalfTurn.lean](Checked/HalfTurn.lean) supports the fixed prime cutoff calculation in [CH05.PROP003](../Chapters/CH05.md), prompted by ARC.S07.06. It uses Std with Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. The project pin and dependencies are unchanged.

The numerator identity for the first half of each turn and the difference of the reciprocal squares are checked after clearing denominators in a commutative ring. The ordered calculation bounds the factor $4z(z+1)/(2z+1)^2$ between $8/9$ and one for $z$ at least one, in cleared form. The last two finite sum lemmas give telescoping and accumulation between common multiples of the differences. The interpretation of the probability law, positivity of the denominators, strictness after summation and limit use the written argument. [Figure 5.13](../Figures/Original/CH05-13.svg) has a separate [rational check](../Tools/ch05_half_turn.py).

Run `lean -DwarningAsError=true Checked/HalfTurn.lean` here.

**SHA-256** `9e1fcdda15ceb72d07b7e86bc446044ce3ab42f1855e52f633a359b6e1b8f4ae`

## Compiler report

```text
'Primorial.HalfTurn.half_excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HalfTurn.square_drop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HalfTurn.half_multiplier' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HalfTurn.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HalfTurn.sum_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
```
