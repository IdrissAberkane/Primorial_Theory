# Chapter 17 · Signed corners and colour tests

[BoundaryCorners](Checked/BoundaryCorners.lean) accompanies CH17.LEM003 and CH17.LEM004 in [Chapter 17](../Chapters/CH17.md). The first theorem clears the balanced-reference and loss inequality in common units. The next two check a rectangular corner identity and the polynomial norm factorization for one ternary direction after clearing a denominator. The last three check the colour threshold, the ratio cutoff at five and six switches, and the sample deletions. The shared integral, general inclusion and exclusion over corners, and sharpness arguments are in the written proof. The [finite tests](../Certificates/ch17_corners.py) also enumerate the masks and compare squared charges with the bound in (26a).

## Session 055 · 16 December 2026

Lean 4.36.0 with warnings treated as errors. The direct report for single_cut lists no axioms. The report for corner lists propext and Quot.sound. Reports for balanced_cut, ternary_norm, colour_test and five_six additionally list Classical.choice.

SHA-256 `cb4ace8ba53f119186062e2a8a1b1ba877f8631d0f95e8b90c2eaa45bb5c2ccf`
