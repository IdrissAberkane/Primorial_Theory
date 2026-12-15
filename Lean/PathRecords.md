# Chapter 12 · Finite path comparisons

The [checked unit](Checked/PathRecords.lean) accompanies [Chapter 12](../Chapters/CH12.md). The theorem split_ranks compares three binomial products and the integer numerators of their exponentiated actions in CH12.THM002. In CH12.COR006, distance_counts counts unequal signs from the overlap, and range_budget bounds the final sum after clearing the denominator. The identity cut_correction collects the four cyclic terms in CH12.COR008. The analytic estimates, conditional exponential moment argument and passage to the prime row are written proofs.

## Session 051 · 15 December 2026

Lean 4.36.0, with warnings treated as errors, reports no axioms for split_ranks. The direct report for distance_counts lists propext and Quot.sound. Both range_budget and cut_correction also use Classical.choice.

SHA-256 `816d99694b6d7e627bcd173311bbae62f7b9d5d73b2b4e84317e970389ed6ac1`
