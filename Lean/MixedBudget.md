# CH08 · Mixed budgets, aligned blocks and collisions

**12 December 2026.** [MixedBudget.lean](Checked/MixedBudget.lean) checks 31 theorems in `Primorial.MixedBudget` for [Chapter 8](../Chapters/CH08.md). The statements below describe the hypotheses and the coverage of the formal checks.

## Two waits and a fixed sum

For $V(u)=Bu-1$ write $S_n=1+B+\cdots+B^{n-1}$ with $S_0=0$. The function `move` is the cleared numerator of $V^j((MV^i(u)-d)/D)$. It is defined on **every** pair of waits, even before testing divisibility. The chapter uses a common clock and the input-prime conditions of [Chapter 7](../Chapters/CH07.md). When the sum of the waits is fixed, `trade` proves the exact difference

$$
 \operatorname{move}(i+n,j)-\operatorname{move}(i,j+n)
 =-[M-D-(B-1)d]B^jS_n .
$$

A following suffix multiplies that difference by a unit $L$. The theorem `diagonal` assumes the whole multiplier is a unit modulo the chosen period $P$ and that $P\mid S_n$ exactly when $P\mid n$. Under these hypotheses two outputs agree at this precision exactly when their first waits agree modulo $P$. The geometric clock law and the finite permutation deduction are proved in the manuscript.

For an output phase, each residual budget $0\le r<P$ therefore has one pair $(i,j)$ with $0\le i,j<P$ and $i+j\equiv r\bmod P$. The number of lifts to total budget $hP+r$ is $h+\mathbf 1_{i\le r}$. In the grid the first legal wait is $a\bmod D$ with $0\le a<D$ and $D$ the first denominator. For one target the second waits and sum residues each traverse all classes, and each eligible first wait occurs $D$ times. Consequently

$$
 \sum j=\sum r,\qquad 2\sum i+PD=P(P+2a).
$$

These are the two moment hypotheses in `block_balance`. The proof sums the wrap equation for all pairs. It gives $2Ph+P+D-2a$ for **twice** the hit count in one block. The theorem `aligned_count` obtains $PH^2+(D-2a)H$ for twice the count through $PH-1$.

| Declarations | Scope |
|---|---|
| `geometric`, `shifted`, `linearized`, `trade`, `unit_cancel`, `diagonal` | Affine identity, exchange at fixed sum and cancellation under the stated unit and divisibility hypotheses. |
| `lifts`, `lifted_range`, `unique_lift`, `wrap`, `sum_wrap` | Exact range of lifts, uniqueness of the lift index and the finite sum of wrap identities. |
| `block_balance`, `aligned_count`, `two_orders` | Counts from the marginal sums above and the sum over the two orders. |
| `shift_increase`, `repeated_shift`, `least_period`, `period_225` | A period shift adds a constant. If that constant is coprime to the period, a second affine representation on multiples of $q$ requires $P\mid q$. |
| `mixed_units`, `mixed_offsets`, `first_witnesses` | Unit tests, obstruction for the repeated X and four specific congruence witnesses. The minimality computation is in the certificate. |
| `inner_shift`, `two_values`, `geom_nonneg`, `geom_increasing`, `same_order`, `collision`, `thickness`, `budget_separation`, `distinct_count`, `two_terminal_values` | Endpoints within and across orders, disjoint budget ranges, removal of doubles from the supplied counts, and the two cleared forms with a terminal V run. |

## Comparing the two orders

At $u=1$, $B=16$, $X(u)=(2u-1)/3$ and $Y(u)=(4u-1)/5$, both initial waits have $a=2$. Take $Q=15$ and $P=225$. [Figure 8.9](../Figures/Original/CH08-09.svg) gives the least budgets. [Figure 8.10](../Figures/Original/CH08-10.svg) marks each first-block hit. For orders XY and YX ending at the second horizontal letter, the cleared endpoints are $8V^v(1)-7-64S_j$ and $8V^v(1)-7-32S_j$, with $j$ the inner wait. Two such outputs at equal budget coincide across orders exactly when both inner waits are zero. Different budgets have disjoint ranges. The manuscript counts $H$ doubles per phase through $225H-1$ using the common composite. The resulting number of distinct endpoints is $225H^2-H$ per phase.

The [independent certificate](../Certificates/ch08_mixed.py) tests 456,300 schedules through budget 674, with 30,375 legal paths and 45 doubles. When an arbitrary terminal run is also allowed, direct integer execution through 224 gives 8,440 XY and 8,551 YX paths per phase, 118 doubles and 16,873 distinct endpoints. A modular calculation over twelve grids with one to seven wait slots counts 4,600,004 legal grid vectors. Independent iteration by single V steps checks 80,186 coefficients. Under the block unit condition the code makes 23,222 conditional moment comparisons and 108,308 comparisons of signed phase gaps at fixed and cumulative budgets. The repeated X case with a terminal run gives the nonuniform counts $3035,3035,3037,3036,3037$ by residue modulo five, repeated three times modulo 15.

The formal coverage is partial. In particular the general counting of grid representatives, the deductions about quasi-polynomials and the interpretation of hexadecimal digits with terminal runs are written arguments in the chapter.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using bundled Std with warnings treated as errors. All 31 theorems have `#print axioms` entries. The three closed arithmetic checks `mixed_units`, `mixed_offsets` and `first_witnesses` use no axioms. The other declarations use a subset of `propext`, `Classical.choice` and `Quot.sound`. Run from the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/MixedBudget.lean)
python3 -B Certificates/ch08_mixed.py
python3 -B Tools/ch08_mixed.py
```

SHA-256 of `Checked/MixedBudget.lean` is `5522478c598ae24509a5d15971e13c917cfd87d1bd180bf016e924febe8471f0`.
