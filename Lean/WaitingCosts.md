# CH09 · Waiting costs and recurrence bounds

**12 December 2026.** [WaitingCosts.lean](Checked/WaitingCosts.lean) checks 19 theorems under `Primorial.WaitingCosts` in Lean 4.36.0 with Std. The [chapter](../Chapters/CH09.md) gives the arithmetic interpretation. Formal coverage remains partial.

## Common period and comparison

- `packet_split`, `wait_read` and `one_charge` verify packet division, recovery at positive step size and the change after one common period in CH09.LEM002.
- `conv_mono` and `propagate` prove the comparison principle on an arbitrary list of positive lags bounded by the initial window size. A lag repeated twice is counted twice. The convolution at index $n$ sums $a_{n-t}q^t$ over the lag list.
- `lift_conv`, `grow_conv`, `lifted_solution`, `rational_lower` and `rational_upper` compare solutions of the recurrence to rational exponentials. Clearing denominators converts $p^n\le C a_n q^n$ and $a_n q^n\le p^n$ into two applications of the comparison principle, with opposite characteristic inequalities. Each inequality needs only finitely many starting comparisons and a polynomial evaluation.

## Two different divisors

For CH09.COR001, `bracket` evaluates the two integer signs at the rational bounds. `initial_counts` checks every coefficient up to the start of the homogeneous recurrence. `initial_bracket` bounds the starting terms on the entire bracket. `first_bounds` and `mixed_bounds` give the following conclusion for every solution with the indicated initial data and lags.
$$
 \frac12\left(\frac{1440899}{10^6}\right)^n
 \le a_n\le \left(\frac{1440900}{10^6}\right)^n .
$$
The chapter gives the stronger bounds with the true real root, proved by averaging. Formal series, the real-root argument, inversion and phase steering are written proofs.

`parent_unique`, `expand`, `path_grows` and `addresses` verify the parent, strict growth and uniqueness of every finite legal address. The inductive type `Path` stores the latest action at the head of the list. The [integer certificate](../Certificates/ch09_costs.py) separately checks the recurrence and the actual endpoint construction.

Run `lean -DwarningAsError=true Checked/WaitingCosts.lean` in this directory. The printed dependencies of `packet_split`, `initial_counts` and `initial_bracket` are `propext`. Those of `propagate`, `mixed_bounds` and `addresses` are `propext` and `Quot.sound`.

SHA-256 `619230220cabacd27c89c5d5743bc64f359c078aff3ed7b892a704bbdb93b788`

## Session 049 · 15 December 2026

Lean 4.36.0 compiled [the unit](Checked/WaitingCosts.lean) with warnings treated as errors. The direct report for bracket uses no axioms. The report for parent_unique uses propext and Quot.sound. All earlier proof terms are unchanged.

SHA-256 `a0af3d34a4b27d7426e17ae4b1e9442460cdfa51eabb74aa8005c146ebe85f1f`
