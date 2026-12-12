# CH06 · Cancellation of the constant components

**12 December 2026.** [Residual.lean](Checked/Residual.lean) checks 15 theorems in `Primorial.Residual` for [Chapter 6](../Chapters/CH06.md). The component calculations use Std and the ring laws. Formal coverage of the chapter is partial.

| Declarations | Scope |
|---|---|
| `remove`, `interchange`, `preserved`, `all_axes` | Translation by a list of integer offsets over a commutative ring. If every list annihilates the same test at every translate, subtracting an arbitrary constant from each list of weights preserves the composed result in any finite dimension. |
| `two_axes`, `three_uniform`, `nine` | Two-factor subtraction, the balanced three-point test and the centred count in the three-by-three square. |
| `dominant`, `lower_projection` | For nonnegative residual counts, one cell carries the strict excess when the leading mass dominates the rest by the stated factor. Cleared lower bound for the reverse triangle estimate. |
| `spread_quarter`, `five_suffice`, `six_or_more`, `small_even`, `small_odd` | Rational arithmetic after bounding the normalized phase change. The four parity cases compare the resulting bounds with 7/20. |
| `fortieth` | Cleared submeasure estimate at the 39/40 coverage threshold. |

The chapter supplies the analytic identities, positivity, legality, growth and estimates of the physical weights. No floating-point identity is used as a proof. [The certificate](../Certificates/ch06_residual.py) encloses physical weights by integer root comparisons.

Run `lean -DwarningAsError=true Checked/Residual.lean` from this directory using Lean 4.36.0. All 15 declarations passed. The axiom report for `spread_quarter` is empty. The declarations `three_uniform`, `lower_projection` and `fortieth` use `propext` and `Quot.sound`. The others also use `Classical.choice`.

SHA-256 `9de06c510a13dc3cdaca6cc61276c5c3a73d04e1a39b9ccb339d0f6e3f580ec0`
