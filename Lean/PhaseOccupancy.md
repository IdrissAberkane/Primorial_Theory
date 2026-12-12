# Chapter 10 · PhaseOccupancy

**12 December 2026.** [Checked unit](Checked/PhaseOccupancy.lean) for the signed launch laws in [Chapter 10](../Chapters/CH10.md). Lean 4.36.0 with Std verifies 22 theorems.

- CH10.LEM007. The square increments handle a pair of indicators and the single reference label separately. The recurrence for `pairCost` evaluates $4\sum_{i=1}^r (2i-1)3^{r-i}$. The final addition includes the singleton.
- CH10.THM008. The affine shifts of the inverse numerators and the A and C formulas are exact over the integers. Cubing yields the recurrence for $D_n$ in $4^{3^n}=1+3^{n+1}D_n$, including its congruence at the previous precision.
- CH10.THM009. The two-stream count at scale $3^n$ is $3^n-1$. The decomposition at a cutoff and the numerator and denominator updates check the finite geometric sums and the finite products of squared miss probabilities.
- CH10.COR007. For any list of nonnegative integer counts with mean one, the sum of absolute deviations equals twice the number of empty cells. The scaling estimate then uses the trivial upper bound by list length for the number of empty cells.
- CH10.THM010. The iterated affine identity for a shifted rational pole retains its fixed denominator. For covariance row sums scaled to integers the diagonal sum is checked under the common row-sum hypothesis.

The distributional and Fourier arguments, independence in the limit, asymptotics, and the link from legal launches to the finite arithmetic identities are established in the manuscript. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/PhaseOccupancy.lean` in this directory.

**SHA-256** `77e748e282200f2c38c704fa490963f6a993e4e75933a4ccf2bfc206325ef353`

## Compiler report

```text
'Primorial.PhaseOccupancy.square_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.pair_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.one_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.second_moment' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseOccupancy.center_cost' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseOccupancy.linear_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.poleA' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.poleC' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.cubic_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.power_law' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.lift_remainder' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseOccupancy.hit_count' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseOccupancy.tail' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseOccupancy.split_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.trial_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.miss_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.miss_first' does not depend on any axioms
'Primorial.PhaseOccupancy.lOne_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.empty_tv' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.tv_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.pole_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseOccupancy.diagonal_sum' depends on axioms: [propext]
```
