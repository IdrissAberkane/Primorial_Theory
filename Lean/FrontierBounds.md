# Chapter 24 · Binary recovery and late mass

[FrontierBounds](Checked/FrontierBounds.lean) checks five local deductions. The edge inequality in CH24.CONJ001 transports a signed bound between two vertices. The finite one-colour comparison in CH24.COR007 is checked after clearing the denominators. For CH24.CONJ002 the comparison of two weighted sums, lower grid constants and an induction step of the geometric identity are local checks. The [integer certificate](../Certificates/ch24_frontier.py) independently evaluates the twelve allowed waits at each of the 531,441 possible inputs. No conjecture is a formal conclusion of this file.

## Session 061 · 16 December 2026

Lean 4.36.0 compiled the five declarations with warnings treated as errors. The diagnostics for cube_edge and next_term list propext, Classical.choice and Quot.sound. The reports for one_colour and transfer list propext and Quot.sound. The proof of lower_grid uses no axioms.

SHA-256 `9ff063547faccd747a307d25b4d0ab65ba5eb9c441f6dbd885906d91587588c8`
