# CH02 · Divisor inversion and the parity of the mirrors

**12 December 2026.** [Equipartition.lean](Checked/Equipartition.lean) checks the finite integer algebra behind the cycle and parity formulas in [Chapter 2](../Chapters/CH02.md). The source questions concern the independent reflections in [ARC §03](../Archive/S03.md) and the orthogonal decomposition in [ARC §09](../Archive/S09.md).

## From the cycle to a single conductor

The unit clears the denominator 6 of the cycle sums. For $N=QR$ the total centred energy minus the mirror loss has scaled value

$$
(N^2-1)-(Q^2-1)(R^2-1)=(Q^2-1)+(R^2-1).
$$

On a prime-power axis let $J_2(1)=1$ and $J_2(q^{i+1})=q^{2i}(q^2-1)$. The sum through exponent $n$ is $q^{2n}$. Iterating over all axes in either factor and removing the all-zero tuple gives the two terms on the right. To read a tuple as one divisor, take distinct prime bases and use unique factorization.

The declaration `divisor_recovery` checks that agreement of cumulative sums on each divisor of $d$ determines the single value at $d$. In the manuscript the exact-conductor cycle correlations, after multiplication by 6, are integers by subtracting proper-divisor contributions recursively from the displayed integral totals.

## The two vertices

Order the $k=\omega(d)$ prime axes of a conductor $d>1$. Each list of $k$ Boolean values selects one subset. For mask $A$ the recursion `walsh` computes the unnormalized sum $\sum_S(-1)^{\#(A\cap S)}f(S)$. The empty and full vertices each carry the same scaled correlation $J=J_2(d)$. Their transform is

$$
J+(-1)^{\#A}J=
\begin{cases}
2J,&\#A\ \text{even},\\
0,&\#A\ \text{odd}.
\end{cases}
$$

Division by $6\cdot 2^k$ gives $J_2(d)/(3\cdot 2^k)$ on each even sector. For $d=6$, $J=24$ and $k=2$. The scaled transform is 48 on the empty and two-axis masks. Their cycle energies are each 2.

## Formal scope

All 16 theorems use the namespace `Primorial.Equipartition`. In the table **P**, **C** and **Q** denote `propext`, `Classical.choice` and `Quot.sound` as reported by `#print axioms`.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `cycle_correlation` | The displayed polynomial identity for any two integers. | P, C, Q |
| `jordan_sum` | The one-axis sum through any nonnegative exponent. | P, C, Q |
| `scalar_sum` | A constant factor can be taken out of an integer list sum. | P |
| `grid_sum` | The iterated sum over all exponent tuples equals the square of the product of the maximal powers. | P, C, Q |
| `split_sum` | The polynomial difference equals the two grid sums with the constant term removed from each. | P, C, Q |
| `divisor_recovery` | Two integer functions whose positive divisor sums agree on every divisor of $d>0$ agree at $d$. | P, Q |
| `walsh_add`, `walsh_scale` | Additivity and multiplication by an integer scalar. | P, C, Q |
| `walsh_zero` | The transform of the zero function vanishes. | P |
| `walsh_twice` | Applying the transform twice multiplies each entry by $2^k$. | P, C, Q |
| `walsh_product` | A product of weights $(x_i,y_i)$ transforms into a product of the corresponding $x_i\pm y_i$. | P, C, Q |
| `empty_vertex` | The mass at the empty vertex contributes $J$ to every mask. | P, Q |
| `full_vertex` | The mass at the full vertex contributes $(-1)^{\#A}J$. | P, C, Q |
| `parity_power` | The power of $-1$ is determined by the exponent modulo 2. | P, Q |
| `equipartition` | Two equal vertex masses yield the displayed parity formula. | P, C, Q |
| `recover_parities` | If observed and predicted integer arrays have equal divisor sums at every divisor, and the predicted top layer has the two given masses, the observed top transform has the prescribed parity values. | P, C, Q |

The last theorem uses an array indexed by all Boolean lists. Arrays on the fixed cube may be extended by zero to other lengths before applying it. The two vertices are distinct for $k\ge1$. The formal recursion also accepts an empty list, in which case both masses occupy the same vertex. The chapter supplies the generating function, the period comparison across resolutions, the identification with projected correlations and the conversion to squared norms.

## Reproduction

Run these commands from the project directory with the [pinned compiler](lean-toolchain) installed.

```sh
cd Lean
lean -DwarningAsError=true Checked/Equipartition.lean
```

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. The file compiled with warnings treated as errors. SHA-256 of `Checked/Equipartition.lean` is `f847b3d7c215b3685d2c161b3c30b3e4cc36d8e604afed492f9c613f888e680b`.
