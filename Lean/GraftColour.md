# ACV Graft · GraftColour

**13 December 2026.** [GraftColour.lean](Checked/GraftColour.lean) has 10 checked theorems for [Chapter 7](../Chapters/CH07.md). Formal coverage is partial.

The first six results verify divisibility, transport of the defect, the return tests modulo nine and the sign at a terminal vertex. Four cleared scalar identities check the normalizations for level mass, geometric partial sum, correlation and mismatch. The residue splitting, Fourier expansion and limiting autocorrelation are proved in the chapter.

Run `lean -DwarningAsError=true Checked/GraftColour.lean` from this directory using Lean 4.36.0. All declarations passed. The reported dependencies use at most `propext`, `Classical.choice` and `Quot.sound`. The [numerical certificate](../Certificates/ch07_graft.py) provides independent examples.

SHA-256 `a85eebcf954e9954f7fd91ebf55e88f323aa78aa98bb51876d19d701e4cb1003`
