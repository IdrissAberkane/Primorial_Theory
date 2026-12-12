# CH05 · Truncated convolution and the finite shift inequality

**12 December 2026.** [Vaughan.lean](Checked/Vaughan.lean) contains 30 checked theorems in `Primorial.Vaughan` for [Chapter 5](../Chapters/CH05.md). The starting point is the prime sum in [ARC §07](../Archive/S07.md).

## The two truncations

In the first two theorems take the commutative ring of arithmetic functions under Dirichlet convolution. Its unit is $\delta$, while $z$ is the constant arithmetic function one. The inputs are $\mu*z=\delta$, $\Lambda*z=\log$ and additive decompositions into short and long parts, with subscripts 0 and 1. The formal identity allows independent cutoffs for the two functions.

$$
\Lambda=\mu_0*\log+\Lambda_0-\mu_0*\Lambda_0*z+(\mu_1*z)*\Lambda_1.
$$

The unit and logarithm identities and the ring structure are hypotheses here. The chapter gives their arithmetic proofs. If the short supports are $d\le U$ and $e\le V$, then $de\le UV$. A term on the other side has factors greater than $U$ and $V$.

For $M<m\le N$ the two product constraints $Y<mk\le Z$ and $Y<m(k+d)\le Z$ are equivalent to

$$
\max\!\left(M,\left\lfloor Y/k\right\rfloor\right)<m
 \ \le\ \min\!\left(N,\left\lfloor Z/(k+d)\right\rfloor\right).
$$

The precise requirements are $k>0$ and $d\ge0$. This interval may be empty. The proof covers $d=0$.

## The finite shift calculation

Here the scalar ring uses ordinary addition and multiplication. Let $a_j=(f_j,g_j)$ be a pair of components in a linearly ordered commutative ring, supported on $0\le j<N$. Values outside the range are zero. Take $H$ shifts and a padded length $L$ with $N+H\le L+1$. Put

$$
W_u=\sum_{i=0}^{H-1}a_{u-i},\qquad
C_d=\sum_{j=0}^{N-1}(f_jf_{j+d}+g_jg_{j+d}).
$$

The sum of the $L$ windows is $H\sum_j a_j$. Pairs of shifts with directed difference $d$ occur $H-|d|$ times for $|d|<H$. The checked result is

$$
H^2\left\|\sum_j a_j\right\|^2
\le L\sum_{u=0}^{L-1}\|W_u\|^2
= L\left(H C_0+2\sum_{d=1}^{H-1}(H-d)C_d\right).
$$

For two real components $C_d$ is the real part of the ordinary complex correlation. The proof keeps the sign of each correlation. It applies to a row with internal zeroes, including a product constraint whose two endpoints depend on that row. The chapter handles the summation over rows, reciprocal phase cancellation and the final analytic estimates.

| Declarations | Checked content |
|---|---|
| `truncated`, `long_coefficient` | Ring identity for the two splits and the complementary coefficient $\mu_1*z=\delta-\mu_0*z$. |
| `short_support`, `moving_interval`, `common_columns`, `reciprocal_step` | Support bounds, exact moving intersection and numerator of the reciprocal difference after clearing denominators. |
| `acc_back`, `acc_front`, `acc_eq`, `acc_const`, `acc_add`, `acc_scale`, `acc_scale_right`, `acc_swap`, `acc_sub` | Finite sums over $0,\ldots,n-1$, with linearity, both endpoint recursions and exchange of indices. |
| `acc_extend`, `shifted_sum`, `padded_sum`, `shift_product`, `paired_shift` | Translation without wrap-around and the shifted product as a single lag. |
| `more_shifts`, `square_split`, `difference_counts` | Exact diagonal and off-diagonal multiplicities for any square of shift pairs. |
| `window_sum`, `window_pairs` | Recovery of the linear sum and the full signed expansion of the window products. |
| `squares`, `acc_nonneg`, `cauchy`, `shift_bound`, `complex_shift` | Cauchy's inequality by a sum of squares, then the scalar and two-component shift estimates. |

## Reproduction

From the project directory, run

```sh
python3 -B Certificates/ch05_vaughan.py
cd Lean
lean -DwarningAsError=true Checked/Vaughan.lean
```

The [independent certificate](../Certificates/ch05_vaughan.py) compares formal vectors of coefficients of $\log p$ through $n=4096$ at twelve pairs of cutoffs, giving 49,152 exact truncations. It reconstructs 182,621 ordered phase pairs across 479 product boxes using rational arithmetic modulo one. Of 5,385 moving intersections, 2,501 are empty. It also checks 2,418 two-component sequences and shift lengths, including $H>N$.

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Under `#print axioms`, `short_support` and `acc_back` report no dependencies. The theorem `acc_eq` reports `propext` and `Quot.sound`. The other 27 report `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/Vaughan.lean` is `049a0c2c87857110fe7780aacf356156c1d9932fe422ee43671c98494a605252`.
