# CH05 · Shifting the short side of a product window

**12 December 2026.** [Differences.lean](Checked/Differences.lean) checks 37 theorems in `Primorial.Differences` for [Chapter 5](../Chapters/CH05.md), specifically the differencing argument in [ARC §07](../Archive/S07.md). It works over any linearly ordered commutative ring for the inequalities, and over natural numbers for the endpoint and denominator bounds.

## What is checked

For an $m\times k$ array $z_{ij}=x_{ij}+\mathrm i y_{ij}$ and real outer weights $a_i$, set $z_{ij}=0$ outside $0\le j<k$. Define

$$
 S=\sum_{i<m}a_i\sum_{j<k} z_{ij},\qquad
 C_d=\sum_{i<m}\sum_{j<k}\Re\!\left(z_{ij}\overline{z_{i,j+d}}\right).
$$

All indices here start at zero. For $R=t+1\ge1$ the result `bilinear_shift` gives

$$
 R^2|S|^2\le
 \left(\sum_{i<m}a_i^2\right)(k+R-1)
 \left(RC_0+2\sum_{d=1}^{R-1}(R-d)C_d\right).
$$

The code uses two real coordinates and does not assume the shift inequality. In particular $C_d$ sums **over rows before taking absolute values**. This permits cancellation in the long variable. The final zero weight at $d=R$ in the code has no effect. Choosing $R\le k$ bounds $k+R-1$ by $2k$.

| Declarations | Content |
|---|---|
| `distribute`, `scale`, `constant`, `transpose`, `telescope`, `no_boundary` | Elementary finite-sum laws and the correction for a one-place shift. |
| `multiplicity`, `first_term`, `shorter`, `padded_edge`, `copies`, `mixed_terms`, `square_sum` | The sliding sums count each original entry $R$ times. Their square sum counts each positive gap $d$ with multiplicity $2(R-d)$ and the diagonal $R$ times. |
| `lagrange`, `total_nonnegative`, `cauchy`, `average_bound`, `scalar_shift`, `shift_bound` | A sum of squared minors proves weighted Cauchy–Schwarz. Applying its unweighted case to the two coordinates proves the shifted inequality on padded rows. |
| `pad_ok`, `pad_index`, `total_ext`, `translate`, `pad_sum`, `pad_corr`, `finite_shift` | Prepend $R-1$ zeroes to a clipped row. The length becomes $k+R-1$ and the original sum and correlations survive exactly. This removes every padding hypothesis. |
| `combine`, `total_le`, `summed_shift`, `outer_cauchy`, `bilinear_shift` | Exchange the sum over gaps with the sum over rows and combine the two Cauchy estimates. |
| `product_window` | For fixed $\ell>0,d\ge0$, requiring $L<m\ell\le U$ and $L<m(\ell+d)\le U$ on $(M,N]$ gives exactly $\max(M,\lfloor L/\ell\rfloor)<m\le\min(N,\lfloor U/(\ell+d)\rfloor)$. This can be empty. |
| `reciprocal_difference`, `general_difference`, `curvature_scale`, `power_gap`, `power_curvature` | Cleared phase differences, the inverse-linear curvature denominator between $M^3 K^2$ and $32M^3 K^2$, and the inverse-power analogues. |

For the inverse-power application use `general_difference` with the three denominator variables equal to $m^b,\ell^b,(\ell+d)^b$. The numerator gap for $b\ge1$ is between $bd\ell^{b-1}$ and $bd(\ell+d)^{b-1}$. The second derivative uses the same denominator with two additional powers of $m$. The differentiation, the analytic estimate for an exponential sum and its application to primes are in the written proof.

## Reproduction

Run in the project directory with the installed compiler and Python 3.

```sh
python3 -B Certificates/ch05_differences.py
cd Lean
lean -DwarningAsError=true Checked/Differences.lean
```

The [independent certificate](../Certificates/ch05_differences.py) compares triangular correlations and the exact sum of squared pair differences for 26,367 Gaussian integer rows and shift counts, with 71 equalities. It compares 480 bilinear tests and formal rational phase sums, including 9,816 moving intervals, 4,604 of them empty. It checks 125,880 derivative scale comparisons for powers one through four and derivative orders two through four. These are exact finite checks.

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Under `#print axioms`, `shorter`, `padded_edge`, `power_curvature`, `pad_ok`, `pad_index` and `total_ext` report only `propext` and `Quot.sound`. The other 31 theorems report `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/Differences.lean` is `49c3d35bde9cd15dc013a0441f14f905992c32dde8c904c7bbcd842ca81e5ee4`.
