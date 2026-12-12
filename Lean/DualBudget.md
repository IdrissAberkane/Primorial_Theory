# CH05 · The dual phase and the powers in the discrepancy estimate

**12 December 2026.** [DualBudget.lean](Checked/DualBudget.lean) checks 19 theorems in `Primorial.DualBudget` for [Chapter 5](../Chapters/CH05.md). The [companion certificate](../Certificates/ch05_dual.py) evaluates exact examples and compares finite exponential sums numerically.

## The stationary point

Take $c,\nu>0$ and $a=\sqrt{c/\nu}$. Let $z=\sqrt x$, $b=\sqrt a$, $u=(x-a)/\sqrt x$ and $w=2z^3/(z^2+b^2)$. The code verifies the algebraic identities after clearing denominators in a commutative ring.

- `square_phase` and `endpoint_gap` give the phase $c/x+\nu x=2\nu a+\nu u^2$ and the factorization $\nu x^2-c=\nu(x-a)(x+a)$.
- `amplitude`, `saddle_quotient` and `same_scale` give
  $$
  (w-b)(z^2+b^2)(z+b)=u z(2z^2+bz+b^2).
  $$
  The fraction multiplying $u$ after division is a smooth function of $z/b$ near the stationary point. The polynomial identity holds there as well.
- `fifth_scale` checks the scaling of the squared fifth derivative by $M^2/W^8$ when $c=M^2W$ and $\nu$ is on the scale $W$.

## The derivative estimate

`derivative_step` checks the exponent denominators for successive differencing. `derivative_five` and `dual_exponents` check the fifth-order exponents after substitution of $\lambda=M/W^4$. The two terms in the bound become
$$
 \sqrt{MW}\left(\lambda^{1/30}+W^{-1/8}\lambda^{-1/30}\right)
 =M^{8/15}W^{11/30}+M^{7/15}W^{61/120}.
$$

## The four contributions

Set $\delta=7/82$, $r=Y/X$, $t=K/\sqrt Y$, $U=X^{2\delta}r$ and $P=\min(K,U/t)$. Use $X^{-\delta}\le r\le1$ and $U\le K\le\sqrt Y$. In the code the letters `r` and `t` denote the **exponents** of these ratios. More precisely, the exponents of $X,r,t,U,K,M,W$ are represented by $82z,r,t,u,k,m,w$ in common integer units. For $MK=Y$ this means $2m=82z+r-2t$. Constants in comparisons of scales are handled in the written estimates.

| Declarations | Verified arithmetic |
|---|---|
| `cell_range`, `dual_range` | $U\le P\le K$ and the exponent of $W$ is bounded by the exponent of $X^{2\delta}/(rt)$ when $W\le X^2P/Y^2$. |
| `short_divisor` | The two short-divisor terms have powers at most $X^{145/164}r^{3/2}$ and $X^{1/2}r^{3/2}$. |
| `diagonal` | $(Y^2/P)/X^{2-2\delta}=\max(rU/K,rt)$. |
| `first_budget`, `second_budget` | After division by $X^{2-2\delta}$, the two terms from the dual bound have powers at most $r^{7/5}t^{1/10}$ and $X^{-3/328}r^{49/40}t^{1/40}$. |
| `budget` | All four contributions meet the target power for the squared estimate. |
| `order_line`, `single_order_peak` | For every integer $d\ge2$ the leading-term constraint $\delta\le (2^{d-1}-2)/(6\cdot2^d-4d-8)$ permits at most $7/82$, with equality only at $d=5$. This comparison concerns the specific single derivative test after the dual transformation. |
| `clean_rate_gap` | The margin $7/164-1/24$ equals $1/984$. |

The analytic steps, including Fourier summation, integration by parts, differencing, estimates of derivatives, dyadic summation and absorption of logarithmic factors, use the written proofs. The Lean results concern exact algebra and inequalities between exponents. The floating-point diagnostic uses the Fresnel value $(1+i)/2$ for the integral of $\exp(2\pi i u^2)$ over the line. The proof of the bound only requires finiteness of the integral.

## Reproduction

Run from the project directory.

```sh
python3 -B Certificates/ch05_dual.py
cd Lean
lean -DwarningAsError=true Checked/DualBudget.lean
```

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Under `#print axioms`, `derivative_five` and `clean_rate_gap` have no dependencies. The five declarations `derivative_step`, `dual_range`, `diagonal`, `first_budget` and `second_budget` report `propext` and `Quot.sound`. The other 12 report `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/DualBudget.lean` is `34157a329ddf993de3516e9964b3f71bc7c89502529b08b585a3b51021ee7430`.

The power comparison holds with $\gamma=0$. Equation (20) in the chapter also balances the logarithmic powers by multiplying $U_0$ by $\mathcal L^{30/41}$ before choosing the cell width. The [cell certificate](../Certificates/ch05_cells.py) checks this extra rational arithmetic.
