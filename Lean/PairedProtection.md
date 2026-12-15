# Chapter 15 · Paired physical colour tests

The [checked unit](Checked/PairedProtection.lean) accompanies [Chapter 15](../Chapters/CH15.md), CH15.COR008. The first result verifies the prefix budget and number of records after the combinatorial count. The next three verify the inequality from nesting, the choice of partner endpoint for an upper bound and the signed normalization identity after clearing denominators. The last theorem compares the two final products. The [paired certificate](../Certificates/ch15_paired.py) separately verifies the 558 parity states and the seven prices, using the earlier [first-hit certificate](../Certificates/ch15_shield.py). The real series, signed transfer and pairing arguments are written proofs.

## Session 053 · 15 December 2026

Lean 4.36.0, with warnings treated as errors, reports no axioms for prefix_budget and final_bounds. The direct reports for nesting and pair_score list propext and Quot.sound. The signed_identity report also includes Classical.choice.

SHA-256 `d0203de628badaf330fc8c3b02e6099152905db28af0de70d071e46b6e52ce67`
