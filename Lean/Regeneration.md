# CH07 · Finite-window regeneration

**12 December 2026.** [Regeneration.lean](Checked/Regeneration.lean) checks 20 theorems in `Primorial.Regeneration`. [Chapter 7](../Chapters/CH07.md) supplies the affine cylinder structure and the probabilistic interpretation. The formal coverage is partial.

## Integer units

For a stopping suffix with multiplier $M$, denominator $D$, and observed modulus $Q$, let $P_w=1/M$ and $J=D/M$. The raw cell mass is $Jc_r$. The reference mass before normalization is $LP_w/Q$ on a length-$L$ input window. Write $L=nDQ+t$ with $0\le t<DQ$. Exactly $h$ cells have count $n+1$ and the others have count $n$. After multiplying the raw differences by $MQ$, the total positive and total negative defects in this row are
$$
 h(DQ-t),\qquad (Q-h)t.
$$
Both are bounded by $k(D(Q+1-k)-1)$ for $k=\lceil Q/2\rceil$. The proof uses $|Dh-t|<D$, which expresses the one-class launch count. It also covers $Q=1$ and rows containing no launches.

| Declarations | Verified scope |
|---|---|
| `pos_difference`, `mass_difference` | The difference of the positive and negative defects equals the difference of the totals, for an arbitrary finite list. |
| `scaled_pos`, `scaled_mass`, `normalized_tv` | Scale two equal-total nonnegative arrays by $W,L$. Their unscaled positive defect times $\max(W,L)$ is at most the larger of the two opposite scaled defects. Apply to the normalized measured and target laws after clearing denominators. |
| `projection` | Combining two cells can only decrease the sum of their positive defects. |
| `cell_error`, `signed_row` | Exact local defects and their signed sum in integer units. |
| `discrete_peak`, `row_upper`, `row_envelope` | Sharp integer maximizer and bounds on both sides for an arbitrary row. |
| `averaged`, `quadratic` | The arithmetic of averaging the two defects when the sum of $h$ over $D$ starting phases equals $t$, and the quadratic bound for $t(DQ-t)$. |
| `zeros_append`, `digit_count`, `overshoot`, `acv_coupling` | In the auxiliary code A, C, V correspond to 0, 10, 11. The number of zeroes is the X count. Removing at most one final auxiliary bit changes the denominator by a factor at most three. |
| `closed_budget` | Closed form of the scaled recurrence with initial values 2 and 10 and coefficients 3 and 4. The scaled quantity is $2^{m+1}\sum_w J_w$ at ACV stopping precision $m$. |
| `overlap_large`, `overlap_small` | Low-cell overlap inequalities for both orderings of the measured mass $W$ and window length $L$. The variable $Y$ denotes the raw measured cell mass and $P$ its target probability. |

The full decoding law, interpretation of the recurrence, occurrence counts under random starts and asymptotic bounds are proved in the chapter.

## Reproduction

Run from the project root.

```sh
python3 -B Certificates/ch07_regeneration.py
cd Lean
lean -DwarningAsError=true Checked/Regeneration.lean
```

[The certificate](../Certificates/ch07_regeneration.py) uses integer arithmetic and exact fractions. It compares fine and projected distributions in ACV, a ternary carrier with a binary input clock, and a carrier of size 16 with input clocks 3 and 5. The ACV experiment retains the C loop and counts transported incidences with the Jacobian. It checked 12,557 windows, 415,759 suffix rows, 312 averages over starting phases and 187 ACV overlap averages. Of these windows 9,950 had $W\ne L$ and 9,688 had strictly smaller variation after projection. The local peak was attained in all 357 tested pairs of moduli. The auxiliary digit bijection was checked on 4,095 ACV carrier labels over precisions zero through eleven.

All declarations compiled with Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The axiom report lists `propext` for `zeros_append` and `digit_count`. The proofs of `pos_difference`, `mass_difference` and `projection` also use `Quot.sound`. The other fifteen declarations use `propext`, `Quot.sound` and `Classical.choice`.

SHA-256 `35157c60d84c9c8159b8eae68f72a34671c38438444dedba0969c316459463d1`
