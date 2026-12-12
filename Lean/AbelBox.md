# CH06 · Prefix constants and the mixed differences of a box

**12 December 2026.** [AbelBox.lean](Checked/AbelBox.lean) checks 46 theorems for [Chapter 6](../Chapters/CH06.md) in Lean 4.36.0 with its bundled `Std` library. The [certificate](../Certificates/ch06_abel.py) compares independent finite calculations. The [source statement GEN.P31](../Sources/ACV_General_Primorial_Theory_2026-12-11.html#P31) needs a quantitative hypothesis on the order of its samples.

## Which prefixes determine the best constant?

For a test set of $t$ among $Q$ cells, use the integer test $f_i=Q\mathbf 1_{\{y_i\in S\}}-t$. The largest absolute set error equals half the sum of absolute cell errors because the error vector sums to zero. This total variation is in mass units until divided by the total mass.

With $w_N=0$ the finite identity is
$$
 \sum_{i<N} f_i w_i
 =\sum_{i<N}(w_i-w_{i+1})\sum_{j=0}^i f_j .
$$
For decreasing nonnegative weights the coefficients on the right sum to $w_0$. The step that is one on the first $m$ positions and zero elsewhere selects exactly the $m$th prefix. Thus the largest absolute prefix error is the best constant multiplying $w_0$. The same step argument works for total variation by taking the supremum over test sets.

In a period containing $k$ copies of each cell, full periods have zero error. Suppose the last $r$ entries hit the test set $h$ times. The feasible counts satisfy $0\le h\le r$, $h\le kt$ and $r-h\le k(Q-t)$. Then
$$
 |Qh-rt|\le kt(Q-t)\le k\lfloor Q^2/4\rfloor.
$$
Collecting all $kt$ hits at the beginning attains the first inequality. Taking $t=\lfloor Q/2\rfloor$ attains the second. Hence, for total mass $W>0$, the normalized total variation is at most $k\lfloor Q^2/4\rfloor w_0/(QW)$. The single-cell error in mass units is at most $k(Q-1)w_0/Q$. The compiler checks the cleared estimates under the explicit final-period hypotheses. For a permutation alone, a prefix with remainder $r$ has total variation in count units exactly $r(Q-r)/Q$, attained by the set of visited cells.

The period $00001111$ with weights $11110000$ gives zero-cell mass 4 and uniform target 2. Thus period balance by itself allows an error of 2 even when $w_0=1$.

## All dimensions, including the last faces

A shape `ds` is a list of side lengths. Each legal index $i$ has one coordinate for each side, starting at zero. Write $B(i)=\sum_{0\le j\le i} f(j)$ for the inclusive rectangular prefix. For each axis $a$ apply $\Delta_a w(i)=w(i)-w(i+e_a)$, taking zero outside the box. Write $\Delta w$ for the product of those operators, each applied once. The general identities checked by `rectangle` and `rectangle_bound` give
$$
 \sum_i f(i)w(i)=\sum_i B(i)\Delta w(i),
 \qquad
 \left|\sum_i f(i)w(i)\right|\le\sum_i b(i)|\Delta w(i)|\quad
 \text{if } |B(i)|\le b(i).
$$
A product test factors its prefixes as $\prod_a\sum_{j=0}^{i_a} f_a(j)$. A complete zero-sum axis kills its corresponding terminal face. The weight may depend jointly on all coordinates.

For positive side lengths, $\sum_i\Delta w(i)=w(0)$. If every mixed drop is nonnegative, the error is bounded by $w(0)\max_i|B(i)|$. The rectangular indicator of the prefix with corner $m$ has just one nonzero drop at $m$. That realizes the sharp constant. Decreasing in each coordinate alone does not ensure the required sign. The square with rows $(1,1)$ and $(1,0)$ has mixed drop $-1$ at the origin. For comparison, the square with rows $(6,3)$ and $(3,2)$ has mixed drop $2$ there, exactly its alternating checker sum.

The code uses integer arrays. Common scaling transfers these finite identities and inequalities to rational data. The real and complex formulations and the sign of the physical mixed differences via the Laplace integral are treated in the written chapter. The sharpness statements here range over all permitted decreasing weights or rectangular steps, without imposing a particular physical law.

## Compiler record

P, C and Q denote `propext`, `Classical.choice` and `Quot.sound`. Every declaration in the table has its own `#print axioms` line.

| Theorems | Scope | Axioms |
|---|---|---|
| `total_zero`, `clumped` | Zero total and explicit period counterexample | None |
| `total_congr`, `total_add`, `total_mul`, `mag_add`, `mag_total` | Finite sums and their absolute bounds | P, Q |
| `total_scale`, `mag_mul`, `drops_nonneg` | Scaling and signs of differences | P |
| `telescope`, `drop_sum`, `step_attains` | Mass of the differences and prefix step | P, Q |
| `abel_edge`, `abel`, `monotone_bound` | Summation by parts with explicit and absorbed edge terms | P, C, Q |
| `permutation_test`, `permutation_peak`, `visited_peak` | Sharp permutation remainder costs | P, C, Q |
| `balanced_test`, `grouped_attains`, `balanced_weighted` | Corrected periodic bound and grouped equality case | P, C, Q |
| `box_zero`, `box_add`, `box_scale`, `mag_box`, `peel`, `pref_box` | Multidimensional sums and exchange of finite order | P, Q |
| `rectangle`, `rectangle_bound` | Arbitrary-dimensional identity and signed variation estimate | P, C, Q |
| `tensor_box`, `tensor_prefix`, `product_bound` | Full and partial product factorization | P, C, Q |
| `inside_length`, `terminal_zero` | Compatible lengths and vanishing face | P |
| `mixed_sum`, `mixed_zero`, `stair_drop`, `stair_mixed` | Total difference and support of a rectangular step | P, Q |
| `total_point`, `box_point`, `box_congr` | Evaluation at an individual corner | P, Q |
| `positive_mixed_bound`, `stair_attains` | Nonnegative mixed differences and sharpness | P, C, Q |
| `elbow_mixed`, `checker` | Two explicit $2\times2$ mixed differences | P |

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Source SHA-256 `27cd59c00c6ed25b5227e2bef2974a114096555e987a2a1aa251fafb5ee4c949`. The independent Python checks include 82,621 weighted words, 4,790 balanced periods with 84,314 prefixes, 106,919 partial set counts, 20,736 signed square pairs and 335 rectangular steps. All comparisons use exact arithmetic.

From the project directory run

```sh
python3 -B Certificates/ch06_abel.py
cd Lean
lean -DwarningAsError=true Checked/AbelBox.lean
```
