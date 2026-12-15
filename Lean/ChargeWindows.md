# Chapter 9 · Normalized counts and waiting budgets

For [Chapter 9](../Chapters/CH09.md), slide subtracts two successive windows of a given length. The lemma shared_part bounds their range if each entry uses the same fixed share. The arithmetic comparison joint_cost underlies the charge in (22). The final calculation phase_count verifies the integer ceiling for twenty-one cuts in CH09.COR003. The choice of lags, shared coefficient, actual launch classes and table bounds rely on the written arguments and separate finite calculations.

## Session 049 · 15 December 2026

Lean 4.36.0 compiled [the unit](Checked/ChargeWindows.lean) with warnings treated as errors. The declarations slide and shared_part use propext, Classical.choice and Quot.sound. The declaration joint_cost uses propext and Quot.sound. The declaration phase_count uses no axioms.

SHA-256 `6d76cdced146ed668d11d73354c085df043aa411f5ea48f9bb4ebcfe196a81af`
