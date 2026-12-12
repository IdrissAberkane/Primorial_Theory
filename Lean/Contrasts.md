# CH01 · Pair differences and alternating contrasts

**12 December 2026.** [Contrasts.lean](Checked/Contrasts.lean) checks the integer identity used along each coordinate in CH01.THM002 of [Chapter 1](../Chapters/CH01.md). It also checks a two-row specialization and the five parent fibres in the Legendre window for $p=5$.

## Formal scope

For any list of $r$ signed integers $x_0,\ldots,x_{r-1}$, the main declaration proves

$$
\sum_{0\le i<j<r}(x_i-x_j)^2
= r\sum_{i=0}^{r-1}x_i^2 - \left(\sum_{i=0}^{r-1}x_i\right)^2.
$$

The recursion pairs the head with every later entry and proceeds on the tail. Each unordered pair of positions occurs once, even when values repeat. The identity covers empty lists and singletons. No distribution or independence condition is needed.

All five declarations belong to `Primorial.Contrasts`.

| Declaration | Verified statement |
|---|---|
| `from_head` | Expanding the differences from $x$ to a tail $y$ of length $m$ gives $m x^2-2x\sum_j y_j+\sum_j y_j^2$. |
| `pair_identity` | The displayed identity for every integer list. |
| `two_rows` | For columns $(u_j,v_j)$ take $x_j=u_j-v_j$. The left side sums squares of four-corner differences $u_i-v_i-u_j+v_j$. The last term on the right is the square of the difference of the two row totals. |
| `legendre_fibres` | Direct enumeration of $6,\ldots,25$ gives quotient list $(0,1,2,3)$ for each parent $n=6+a+5t$, $0\le a<5$. |
| `legendre_contrasts` | Indexing those quotients by $t\bmod 2$ and $t\bmod 3$ produces the table below and squared contrast sum 6. |

| $t\bmod 2$ | $t\bmod 3=0$ | $t\bmod 3=1$ | $t\bmod 3=2$ |
|---|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 0 |
| Difference | 0 | −1 | 1 |

The three pairs of columns contribute $1+1+4=6$ per parent. The row and column labels refer to the quotient $t$, measured from the first member of the parent. The manuscript gives the general iteration over several coordinates and its analytic normalization.

## Reproduction

From the project directory, with Lean 4.36.0 already installed, run

```sh
cd Lean
lean -DwarningAsError=true Checked/Contrasts.lean
```

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Each of the first three declarations reports `propext`, `Classical.choice` and `Quot.sound` under `#print axioms`. The two finite examples report no axioms. No holes or additional axioms appear.

SHA-256 of `Checked/Contrasts.lean` is `9e6b003d9a3173f084fb03a47dfe205304d1067b5272889489e05caf58e180d1`.
