# CH08 · Resolving both budgets and the phase of a word

**12 December 2026.** [PhaseCensus.lean](Checked/PhaseCensus.lean) checks 24 theorems in `Primorial.PhaseCensus` with Lean 4.36.0 and bundled Std. The [chapter](../Chapters/CH08.md) retains partial formal coverage.

## What the recursions count

A test takes the terminal coordinate $u$ and total numerator cost $e$ and returns a natural number. The test `target r a n` returns one at a specified residue $u\bmod3^r=a$ and cost $e=n$, zero elsewhere. Applying the operator to this test reads a single coefficient. Applying it to `countAll` gives the unweighted count.

The functions `cap f k v u e` and `cell f k v u e` use exactly $k$ X actions. The first allows at most $v$ V actions and the second requires exactly $v$. The last action is X when $k>0$. At zero horizontal depth only the empty word contributes. Initially $e=0$ unless a prefix has already been paid for. All transitions are on integers in the $u$ coordinate. For a reduced address from 1, the first V changes $u$ to 3 and the initial cost to 2. Figure [8.4](../Figures/Original/CH08-04.svg) illustrates both cuts. The separate function `prefixCount` uses $x$ and any last letter for the unpruned [three-trit table](../Figures/Original/CH08-03.svg).

| Declarations | Scope |
|---|---|
| `distribute`, `vertical_add`, `horizontal_zero` | Addition and the zero test for the indicated branch operators. |
| `no_wait`, `ceiling_difference` | Exact and cumulative coefficients agree at $v=0$. Each increase in the ceiling adds a single exact row in the V variable. |
| `horizontal_regroup` | For arbitrary tests and budgets, the cumulative census splits into the pure X path and the terms organized by the first V. The latter terms use the recursion `firstV`. |
| `lift_V`, `lift_X`, `lift_sum` | Vertical steps preserve the required trits. Horizontal steps require one additional trit. |
| `precision_lift`, `target_period`, `cell_precision` | The accumulated and exact spectra depend on the input only modulo $3^{r+k}$. |
| `charge_floor`, `clear_two`, `sharp_precision` | With zero V and minimum cost the output-zero test returns one exactly on the multiples of $3^{r+k}$. This realizes the full precision requirement. |
| `three_trit_census`, `reduced_three` | Length-three prefix counts in all 27 classes sum to 125. The integer root retains two prefixes. The first six reduced $k=3$ coefficients in order of V count are $0,0,1,1,3,5$. |
| `any_next`, `next_bounds`, `worst_any`, `worst_chosen` | One wait is sufficient for some X and two suffice for either prescribed letter. The examples exhibit the respective maximal delays. |
| `reserve_succ`, `restore_five`, `restore_eight` | For all $r\ge0$, the strict comparisons $2^{r+4}<3^{r+1}$ and $2^{r+6}<3^{r+1}$ start at five and eight respectively. |

The argument from words to the two recurrences, the interpretation of the power comparisons as multiplier heights, and rational-series enumeration are given in the chapter. The [integer certificate](../Certificates/ch08_phasecensus.py) independently enumerates schedules on odd starts, checks the rational numerator against the finite census and tests the height cutoffs without floating-point comparisons.

## Reproduction

Run these commands from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/PhaseCensus.lean
```

The source prints the axioms for all 24 theorems. The five declarations `vertical_add`, `lift_sum`, `three_trit_census`, `worst_any` and `worst_chosen` use none. The declaration `distribute` uses `Quot.sound` alone and `target_period` uses `propext` alone. The other 17 use `propext` and `Quot.sound`.

SHA-256 of `Checked/PhaseCensus.lean` is `8b15a56545eb645d24ad498c5f16a7ae1097e2d2c508f0e8c0dd1e0ffb8115e2`.
