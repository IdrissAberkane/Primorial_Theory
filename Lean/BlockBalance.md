# CH08 · Budget blocks and periodic differences

**12 December 2026.** [BlockBalance.lean](Checked/BlockBalance.lean) checks 13 theorems under Lean 4.36.0 with Std. The formal scope is the polynomial step of CH08.THM005 and the arithmetic of CH08.THM006, with the marginal equalities as inputs.

For each phase let a list contain its good rows in the common period cube. Use one column function for each negative wait and one for the residual total. Their sum is $-Pw$ for the carry $w$. The predicate `Match` requires equality of totals of products of at most $d$ chosen columns, with repeats allowed. It follows from the two completion counts in the written argument. Fixing the residual total leaves it as a constant column.

- `distribute`, `scale`, `total_congr`, `zero_total` and `linear_step` prove finite linearity on these lists. `affine_products` replaces selected columns by affine functions of their sum, one factor at a time.
- `aligned` proves equality of total lift products at any block number with $d=m-1$. The product is $P^d d!$ times the lift count. `block_index` and `empty_lift` cover the floor and zero cases.
- `periodic_gap` takes $d=m-2$ at a fixed residual total. In the two consecutive lift products the outer factor changes while the $m-2$ middle factors persist. Their equal sums cancel the change in signed difference.
- `last_cell`, `phase_index` and `ratio_gap` cover the displacement implication, unique lifting and a comparison of bounded factors. The grid marginals, real estimates and counting interpretation are proved in [Chapter 8](../Chapters/CH08.md).

Run `lean -DwarningAsError=true Checked/BlockBalance.lean` in this directory. The printed dependencies of `affine_products`, `aligned`, `periodic_gap`, `empty_lift` and `phase_index` are `propext` and `Quot.sound`. The independent [mixed tests](../Certificates/ch08_mixed.py) compare moments across phases, including a failed exchange condition.

SHA-256 `9b831fd9decf262a1866f6d6cf931dd05385a041769792dcb2929e8126a4027b`

## Session 048 · 15 December 2026

Lean 4.36.0 compiled [the unit](Checked/BlockBalance.lean) with warnings treated as errors. The direct dependency report for ‘last_cell’ lists propext, Classical.choice, Quot.sound. The earlier proof terms are unchanged.

SHA-256 `435ccd8a587c896eb8844577b144fddef73c702c84e964f706018dc5e987ecd5`
