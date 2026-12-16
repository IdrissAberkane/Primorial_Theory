# Chapter 23 A–H · Resolution and conditioning

[MasterResolution](Checked/MasterResolution.lean) checks five local deductions. The centred integral in CH23.LEM001 is an integer polynomial identity. For CH23.LEM004 the signed masses sum to zero. Maxima encode absolute values, and the four-child bound is cleared of its denominator. For CH23.COR008 the recurrence uses four times the marked count plus the signed term that doubles. The last inequality compares two normalized event probabilities by cross multiplication under the stated order of the masses.

[Finite enumeration](../Certificates/ch23_resolution.py) and [additional checks](../Certificates/ch23_regression.py) test the examples and finite special cases. The optimum over probability laws, asymptotic statements and general master theorem are written proofs. GEN.P05's archived snippet checks only an inequality for denominators.

## Session 059 · 16 December 2026

Lean 4.36.0 compiled all five declarations with warnings treated as errors. The diagnostics for three_cells, grid_four and branching list propext and Quot.sound. The reports for centred_event and event_ratio additionally list Classical.choice.

SHA-256 `205b868b2ec40868d3eeaad09e35f431bd683b5d6662dddce5a4bb92beea8c8e`
