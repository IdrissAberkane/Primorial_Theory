# Chapter 16 · Conditional variation

The [checked unit](Checked/SliceVariation.lean) accompanies CH16.THM005 in [Chapter 16](../Chapters/CH16.md). The first two comparisons check the sign split for integer masses after clearing both row denominators. Taking complements supplies the opposite discrepancy. The next two results check a one-cell overlap bound and subadditivity of positive excess. The last checks both bounds for integer rows in Figure 16.9a. The [finite check](../Certificates/ch16_conditioning.py) also enumerates the optimizers. The compact translation proof and the general extremum constructions for real weights are written arguments.

## Session 054 · 16 December 2026

Lean 4.36.0 with warnings treated as errors. Direct reports for overlap and cost_split list propext and Quot.sound. Reports for heavier, lighter and example_bounds also include Classical.choice.

SHA-256 `92a468ec6dfc4e4fdf221b093903e8cf1d7d00145096afc210a6c705a488d41b`
