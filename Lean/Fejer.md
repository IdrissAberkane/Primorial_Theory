# CH05 · Fejér expansion and angular discrepancy

**12 December 2026.** [Fejer.lean](Checked/Fejer.lean) checks 19 theorems in `Primorial.Fejer`. The [Chapter 5](../Chapters/CH05.md) proof uses this algebra to pass from frequency bounds to intervals, a step required by [ARC §07](../Archive/S07.md).

## Finite algebra

For $z,w$ in a commutative ring with $zw=1$, set $G_H(z)=\sum_{j=0}^{H-1}z^j$. The code proves
$$
 G_H(z)G_H(w)=H+\sum_{h=1}^H (H-h)(z^h+w^h).
$$
Induction uses $G_{H+1}(z)=1+zG_H(z)$. Each side sum increases by $zG_H(z)$ or $wG_H(w)$ respectively. The expression includes the zero coefficient at $h=H$, so the algebra also applies at $H=0$.

For $H>0$ the Fejér kernel arises by substituting $z=\exp(2\pi i x)$ and $w=\exp(-2\pi i x)$, then dividing by $H$. The checked polynomial difference formula becomes
$$
 (1-z)(1-w)G_H(z)G_H(w)=(1-z^H)(1-w^H).
$$
At $z=w=1$ the unnormalized value is $H^2$. These identities supply the coefficients and the numerator of the pointwise tail bound. The complex specialization, integral and trigonometric estimates are given in the manuscript.

For the frequency calculation take $t=2\pi i h$ with $h\ne0$. At an observation $x$ put $z=\exp(-2\pi i h x)$. The Fourier coefficients $a$ of the step at $x$ and $b$ of the linear function $u\mapsto u$ satisfy $ta=z-1$ and $tb=-1$. Under these two hypotheses the code proves $t(a-b)=z$, then allows the identity to be summed over observations. Removing triangular weights from an upper bound requires nonnegative summands and weights at most one.

## Shifted bounds and endpoints

Let $F$ be the centred counting function of $N$ angles, with lower and upper bounds $m,M$ and mean $\mu$. Write $E=N/H$, let $\alpha$ be the kernel mass outside the central interval of radius $4/H$, and suppose the smoothed function differs from its mean by at most $B$. For two values $U,V$ of $F$, the smoothed values $P,Q$ at the two shifts are assumed to satisfy
$$
 (1-\alpha)(U-8E)+\alpha m\le P\le\mu+B,
 \qquad
 \mu-B\le Q\le(1-\alpha)(V+8E)+\alpha M.
$$
With $E,\alpha\ge0$, `shifted_pair` gives
$$
 (1-\alpha)(U-V)-\alpha(M-m)\le2B+16E.
$$
This formulation allows the extremal values to be approached by limits. Under the corresponding inequalities for $U=M,V=m$, the left side becomes $(1-2\alpha)(M-m)$. The code proves
$$
 3(M-m)\le 8B+64E
$$
provided $m\le M$ and $8\alpha\le1$. The ordered part uses a linearly ordered commutative ring. Applying the same trace convention at both endpoints of $[a,b)$ expresses the interval count error as the difference of two values of $F$ and transfers the bound. The kernel mass estimate, the integration that gives the assumed inequalities, and any limiting step at a jump are part of the written proof.

## Compiler record

| Theorems | Checked algebra |
|---|---|
| `total_add`, `total_mul` | Finite sums and constant factors |
| `geometric_step`, `geometric_difference` | Geometric progression and its cleared denominator |
| `side_step`, `triangular_expansion` | Induction on the triangular Fourier weights |
| `kernel_difference`, `kernel_origin`, `symmetric` | Cleared two-sided formula, value at the origin and exchange of factors |
| `remove_ramp`, `clear_frequency` | Coefficient identities under the two integral evaluations |
| `total_le`, `drop_weights` | Monotonicity and upper bound on the weighted sum |
| `one_sided` | Linear loss after subtraction of a ramp from a monotone function |
| `shifted_pair`, `shifted_extrema` | Comparison of two shifts and the extremal version |
| `tail_absorption`, `oscillation_bound`, `sector_bound` | Constants and passage to the two endpoints |

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Source SHA-256 `391ae2f479b12cae781812e8926814221dc6f9e75166b4730a03941d66496424`. Compilation passed with warnings treated as errors. Each of the 19 `#print axioms` reports lists `propext`, `Classical.choice` and `Quot.sound`. From the project root run

```sh
cd Lean
lean -DwarningAsError=true Checked/Fejer.lean
```
