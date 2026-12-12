# CH09 · Finite horizontal choices and a rate of 29/10

**12 December 2026.** [BirthPotential.lean](Checked/BirthPotential.lean) checks 19 theorems under `Primorial.BirthPotential` with bundled Std. Formal coverage of [Chapter 9](../Chapters/CH09.md) is partial. The smaller table and the growth argument are checked directly in Lean. The finite inequalities on the larger table are checked by an independent [integer certificate](../Certificates/ch09_potential.py).

## Formal scope

For a total map $V$, partial map $X$ and integer $M$, `block` returns in order the targets of the legal words $X^jV$ for $0\le j<M$. Results are lists with one entry per address. The function `gen` iterates this operation by concatenation. No assumption of independence or injectivity is used for the list bounds.

| Theorems | Scope |
|---|---|
| `mass_cons`, `mass_append`, `mass_bound`, `credit_mono`, `block_mass` | List weights, the capacity of a list, monotone evaluation of a partial successor and decomposition at the first horizontal move |
| `stopped_or_long`, `stop_bound` | Either the total weight $W$ of $i$ options satisfies $p f(a)\le qW$, or $W\ge i m$. The cutoff $pR\le qi m$ gives the former conclusion in either case. |
| `transport`, `iterate`, `capacity` | The block inequality implies $p^t f(a)\le q^t R$ times the size of the generation for all $t$. |
| `lower_table`, `short_bound`, `large_count`, `constants` | The lower recursion for the first 19 options implies the all-depth bound under the certified inequalities. Direct checks of the cutoff 62 and both ratio comparisons. |
| `bounds`, `vperiod`, `xperiod`, `local9`, `small_count` | Explicit nine-state function, period checks, the one-step inequality for all positive half-coordinates and the growth bound from 3 with seven options per V. |

In the small table calculation the Lean functions operate on natural numbers. The extra case $u=0$ uses truncated subtraction. The proof checks inputs $0$ through $27$ individually and applies periodicity from positive inputs onward. The physical application starts at $u=3$ after the compulsory V. The written proof uses positivity, unique addresses and phase steering to convert the resulting lists into distinct births.

## Finite calculation

Use natural order of $u$ modulo $3^{14}$. Both the floor recursion and the subsequent stopping calculation use integer arithmetic throughout. Until the fourteenth update a row after $i$ steps depends only on the first $i$ trits. This follows by induction from the constant initial row, since V preserves trit precision and X consumes just one trit. The certificate therefore expands this row by threefold repetition before the next update. Afterwards the array length stays fixed.

For $n=3^d$, $h=n/3$, the three candidates for the horizontal successor are spaced by $h$. The optimized update takes elementwise minima of three contiguous thirds. It then uses indices $2j\bmod h$ for input $3j$ and $(4j+1)\bmod h$ for input $3j+1$. The last trit $2$ admits no X. Vertical indices are $4a-1\bmod n$. The final comparisons use scalar residue arithmetic on every index, independent of the array rearrangements. The Python arrays reject overflow.

| Quantity | Certified value |
|---|---:|
| Number of input classes | 4,782,969 |
| $\min f$, $\max f$, $f(3)$ | 2,208, 46,512, 6,740 |
| Failures of $29f\le10\mathcal Vf+29\mathcal Xf$ | 0 |
| Failures of $29f\le10G_{18}$ | 194 |
| Failures of $29f\le10G_{19}$ | 0 |
| Equalities in $29f\le10G_{19}$ | 3,507 |

Nineteen options are sufficient. The failures at eighteen concern the certificate being tested and do not rule out another construction. [Figure 9.11](../Figures/Original/CH09-11.svg) checks the nine-class inequalities and compares the three lower bounds at fixed excess budgets.

## Reproduction

Run in the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/BirthPotential.lean)
python3 -B Certificates/ch09_potential.py
python3 -B Tools/ch09_potential.py
```

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file with warnings treated as errors. Each theorem has a `#print axioms` entry and uses a subset of `propext` and `Quot.sound`.

SHA-256 of `Checked/BirthPotential.lean` is `c4d0c3f8acaebc70d83b8b599e32cc09127fb922845f6ba5871ae9346226e9e4`.
