# Chapters 20 and 21 · Short windows and labelled samples

[ShortWindows](Checked/ShortWindows.lean) checks six local arguments in Book VII. The displacement identity is the last subtraction in CH20.LEM001. The list calculation in CH20.LEM006 lifts all surviving translations modulo successive primes through thirteen. At each prime it checks every row from 14 to the preceding integer before the square of that prime. The kernel evaluates the filtered list to the singleton zero. The equivalence between the first excluding prime test and equality of the two survivor counts is proved in the chapter.

For CH21.LEM001 the two entries of a mixed row determine any proportional row. The count bounds in CH21.LEM005 use a union of size at most the modulus. The final calculations check the step and cell count of the last row in CH21.PROP006 and the whole-unit gain before a target is reached in CH21.COR006. The full independence criterion, limiting theorems and optimal allocation argument have written proofs. [Clock calculations](../Certificates/book7_clocks.py) and [additional tests](../Certificates/book7_regression.py) cover finite cases.

## Session 057 · 16 December 2026

Lean 4.36.0 compiled all six declarations with warnings treated as errors. The diagnostics for unique_tie and strides list no axioms. The reports for displaced and leaf_gain list propext and Quot.sound. Those for mixed_row and cap additionally list Classical.choice.

SHA-256 `ab00c2d5567bb96c7dfae984be4333b6c1e72054146146c4ec568b8c8bec4223`
