# CH07 · Parent descent and numerical coverage

**12 December 2026.** [Descent.lean](Checked/Descent.lean) checks 26 theorems in `Primorial.Descent` for [Chapter 7](../Chapters/CH07.md). It proves the exact numerical coverage test for the fixed-width family and two explicit examples in [Figure 7.7](../Figures/Original/CH07-07.svg).

## Formal scope

The natural number $B$ satisfies $B\ge 2$. At each $0\le j<B$ the assigned integer $D_j$ satisfies $1\le D_j<B$ and $\gcd(B,D_j)=1$. The offset is computed as $B-1-((D_jj+B-1)\bmod B)$. This equals the least nonnegative representative of $-D_jj$ modulo $B$. An edge labelled $j$ has a positive output $y$ and satisfies $Bx=D_jy+d_j$. The parent is $P(y)=\lceil D_{y\bmod B}y/B\rceil$. Paths omit self-loops. Lean stores the last label first, so that induction removes the last action. The [certificate](../Certificates/ch07_descent.py) replays the labels in chronological order.

| Declarations | Verified conclusion |
|---|---|
| `offset_lt`, `offset_value`, `offset_residue` | The offset lies below $B$, gives the required congruence and clears the ceiling exactly. |
| `cancel_label`, `edge_iff` | Every positive output has precisely the label $y\bmod B$ and the parent $P(y)$. |
| `parent_positive`, `parent_bound`, `strict_iff`, `fixed_iff`, `one_fixed` | For $y>0$ the parent lies between 1 and $y$. Equality holds exactly at the positive $j<B$ with $(B-D_j)j<B$, including 1. |
| `descent_test`, `half_test` | The sharp finite test is equivalent to strict parent descent above one. The historical half bound suffices. |
| `component`, `path_fixed`, `unique_component` | Every positive output has a unique fixed root and a unique reduced path from that root. |
| `coverage_iff` | The tree from 1 covers all positive integers exactly when $(B-D_j)j\ge B$ for $2\le j<B$. |
| `table_code`, `table_good`, `ordinary_coverage`, `improved_coverage` | Both the original table at $B=16$ and its variant with $D_3=9$ have full coverage. |
| `two_trapped`, `two_excluded`, `trap_roots`, `vertical` | With $D_2=9$ the only positive fixed roots are 1 and 2, and 2 is excluded from the tree at 1. The designated vertical branch acts by $16x-1$. |
| `witness`, `sibling` | In the second table $1,5,14,43,137,242$ is a legal path whose endpoint agrees with 2 modulo 16, 3 and 5. The first variant has path $1,2,3$. |

The two variants change a single denominator each from the original table. The clock and density arguments use the chapter’s separate steering results. No general numerical coverage of the original ACV system is asserted.

## Reproduction

Run from the project directory with Python 3 and Lean 4.36.0.

```sh
python3 -B Certificates/ch07_descent.py
python3 -B Tools/ch07_descent.py
cd Lean
lean -DwarningAsError=true Checked/Descent.lean
```

The integer checks cover 17,940 residue tests, 143,520 inversions, 100,000 positive integers in each of three codes and 37,536 phase witnesses across both components with 130 clock cycles. The largest initial wait among those phase witnesses is 3,596. In the table with $D_2=9$, the first 100,000 integers split into 89,231 descendants of 1 and 10,769 descendants of 2. These counts apply to that interval.

All 26 Lean declarations passed with warnings treated as errors. The axiom reports for `table_code`, `two_trapped`, `witness` and `sibling` are empty. The proofs of `strict_iff`, `fixed_iff`, `one_fixed`, `descent_test`, `coverage_iff`, `ordinary_coverage`, `improved_coverage`, `trap_roots` and `vertical` use `propext`, `Classical.choice` and `Quot.sound`. The others use `propext` and `Quot.sound`.

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Source SHA-256 `bf464d917f914612b681858da35c016d769623c517b159d6b8990adafdb57e33`.
