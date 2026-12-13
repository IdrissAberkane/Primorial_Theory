# Chapter 23 · LegendrePrices

**13 December 2026.** The [Lean unit](Checked/LegendrePrices.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses these components in the fixed-orientation Legendre argument.

**CH23.LEM010.** Seven checks cover the window width, the half-grid variance numerator, the nonnegative square and cross-term inequality, and the two energy estimates. `kernel_budget` assumes the reciprocal-square sum is at most two and deduces the row bound $25/4$. In `sparse_budget` the quantities $J,X,Y,S$ denote the subset size, centred energy, squared bias and total energy after multiplication by a common denominator. The weighted square has slack $2(2x-5y)^2$, giving $4S\le49J$.

**CH23.THM011.** Four checks count disagreements between two rows, reduce the product of repeated factors to a power in the integer model, bound the squared increment and control the gap between consecutive sixth powers.

**CH23.COR010.** Five checks factor the second difference at $k=r+s+2$, prove its nonnegativity for each row and for a sum over rows after clearing denominators, propagate a strict increase and prove that every sublevel set of a convex integer sequence on $0,\ldots,k$ is an interval.

**Scope.** Formal coverage is partial. Fourier analysis, averaging over orientations, the passage to an almost sure Gaussian limit and the limiting total variation calculation remain written proofs.

Run `lean -DwarningAsError=true Checked/LegendrePrices.lean` in this directory.

**SHA-256** `7586212c41bf4fa153ed2ddeba52bed01b3432e9864c4c078779aaf83cd886b3`

## Compiler report

```text
'Primorial.LegendrePrices.window_width' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePrices.half_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.square_nonnegative' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePrices.cross_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.kernel_budget' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePrices.weighted_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.sparse_budget' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePrices.overlap_identity' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePrices.pair_power' depends on axioms: [propext]
'Primorial.LegendrePrices.increment_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.sixth_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.likelihood_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.likelihood_convex' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.mixture_convex' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.rising_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePrices.sublevel_interval' depends on axioms: [propext, Classical.choice, Quot.sound]
```
