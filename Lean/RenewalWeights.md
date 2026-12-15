# CH08 · Reference and physical mass

**12 December 2026.** [RenewalWeights.lean](Checked/RenewalWeights.lean) checks 12 theorems in Std under Lean 4.36.0. All [chapter claims](../Chapters/CH08.md) retain partial formal status.

| Checked statements | Scope |
|---|---|
| `three_lifts`, `refinement` | Three distinct lifts at a unit multiplier give the same total for every prefix. Use integer weights after clearing finite denominators. |
| `diagonal`, `signed_pair`, `shifted_pair` | Size recurrence and the two S identities, including the affine update by 49. |
| `two_runs`, `tail_product` | Cleared two-run example and the order in the exponents of the cell expansion. |
| `rotate`, `tail_mass` | Three positive V tails with a common denominator and their total. |
| `colour_bound` | Combine two active share bounds for the same population. |
| `exponents`, `contraction` | Integer comparisons for the four rational power enclosures and the two sides of the threshold. |

The nonnegative sums, the limiting argument and the decomposition of the missing population use the written proofs. No assumption on actual missing-colour shares is discharged by these checks.

Run `lean -DwarningAsError=true Checked/RenewalWeights.lean` in this directory. The printed reports for `refinement`, `two_runs`, `tail_product` and `rotate` use `propext`, `Classical.choice` and `Quot.sound`. The two numerical comparisons depend on no axioms. The [certificate](../Certificates/ch08_renewal.py) independently verifies the threshold with rational intervals, and checks 112 truncated kernel identities.

SHA-256 `41ba40c90936f829f4e609b4363b7b6da24dcb551c8574af0c19237fecb38b46`

## Session 048 · 15 December 2026

Lean 4.36.0 compiled [the unit](Checked/RenewalWeights.lean) with warnings treated as errors. The direct dependency report for ‘shifted_pair’ lists propext, Quot.sound. The earlier proof terms are unchanged.

SHA-256 `cac59f35483ead8d34ddf1630ef15fe6a4078140869531be43fb1f5333042e4b`
