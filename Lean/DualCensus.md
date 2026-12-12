# CH08 · Phase multiplicities and inverse multiplier sums

**12 December 2026.** [DualCensus.lean](Checked/DualCensus.lean) checks 41 theorems in `Primorial.DualCensus` for [Chapter 8](../Chapters/CH08.md). All the stated arithmetic uses bundled Std in Lean 4.36.0. Formal coverage of the chapter is partial.

## One V on the unpruned phase space

In the integer variable $u=(x+1)/2$, `Ok` means that an X move is possible. The digit test must succeed before the integer quotients in `A` or `C` denote actual arithmetic steps. The relation `Run` includes the test at each step. The three comparisons in the code follow the two schedules in [Figure 8.5](../Figures/Original/CH08-05.svg).

| Declarations | Scope |
|---|---|
| `divergence`, `launch`, `first_pair` | First disagreement gives C and VA, with states $y,2y$. |
| `before`, `before_step`, `lift_A` | While both schedules continue horizontally before the delayed V, the only joint choice is A. Division preserves doubling. |
| `change`, `change_step` | Inserting the delayed V forces C on both sides. The new states are $2z-1,z$. |
| `after`, `after_step`, `lift_C` | The only joint horizontal continuation now uses C, preserving the relation. |
| `overlap` | Every legal $VA^{r+1}C^{s+1}$ gives a legal $CA^rVC^{s+1}$ with output $2b-1$ if the earlier V gave $b$. |
| `pair_count`, `occupied` | The pair recurrence gives $2^k-k-1$ double hits. Subtracting these from $k2^k$ gives the support for $k\ge1$. |

The manuscript proves that the two roles are disjoint, the split of each word is unique and the recurrence counts exactly the double hits. For $u=4$, VACC and CVCC end at 17 and 33. A double hit concerns the shared **input** class. Its two output values can be different.

## When the ceiling and the exact budget have the same support

The inductive predicate `Hit k v u` describes an unpruned legal path with exactly $k$ X actions, exactly $v$ V actions and final X. Only the empty word is allowed at $k=0$. A wait can be prepended only when at least one X follows. The code defines `X` by its two branches and always checks `Ok` before calling it.

| Declarations | Scope |
|---|---|
| `two_cells`, `two_hit`, `two_extra` | The three two-X schedules with two waits cover all input classes modulo nine. Extra initial waits realize every exact vertical budget above two. |
| `pure_dichotomy`, `wait_pure` | For a pure run either one wait can be inserted or the doubling identities give a replacement after a preceding V. A leading V followed by at least two X actions can always gain one V. |
| `pad`, `pad_zero`, `support` | Any successful positive vertical count can increase by one when $k\ge2$. A zero count can jump to two. Consequently for every integer input and $k,v\ge2$, the existence of an exact-$v$ path is equivalent to the existence of a path with at most $v$ waits. |

The support theorem quantifies over all integers. Restricting its initial value to a positive integer keeps every legal intermediate value positive. The theorem permits the unpruned C loop and allows the endpoint to change. Its conclusion concerns existence, independently of the multiplicities and final residues.

## Weights, sections and the first crossing

The integer row `row a b n j` is the coefficient of $x^j$ in $(a+bx)^n$. The quantity `gaps k v` counts distributions of $v$ vertical actions before **$k+1$** horizontal actions, with no tail. Thus it is $\binom{k+v}v$. The formal code uses a shifted index to include the case of one X with no subtraction.

| Declarations | Scope |
|---|---|
| `factor`, `cutoff`, `partial_row`, `binomial` | Finite sums, row support, a truncated Pascal recursion and its complete evaluation. |
| `gap_zero`, `gap_one`, `pascal`, `budgets` | Boundary values, recursion and the ceiling sum. |
| `dual_total` | Summing over the C count gives $2^{k+1}\binom{k+v}v$ incidences before division by the number of input phases. |
| `weighted_cell`, `rank_mass` | For a final X, summing over all counts at length $n+1$ gives $q(q+t)^n$ for horizontal and vertical weights $q,t$. |
| `fac_succ`, `fac_pos`, `gap_factorial`, `slice_ratio`, `increasing` | Factorial normalization and monotonicity in the exact V budget. |
| `crossing`, `forty` | The exact integer test for mean multiplicity at least one, and the change between six and seven Vs at forty X actions. |
| `unit_rank` | At $s=1,2$ the scaled weight pairs $(3,1)$ and $(15,1)$ give length sums $3\cdot4^n$ and $15\cdot16^n$ before division by $4^{n+1}$ and $16^{n+1}$. |

The homogeneous identities in natural weights also apply to nonnegative rational weights by clearing a common denominator. The deductions for real exponents, the entropy asymptotic and the Hausdorff dimension have written proofs. [Figure 8.6](../Figures/Original/CH08-06.svg) draws the length ratio at a mesh of $1/64$ in the exponent, using rational approximations from integer power comparisons. The numbers at $9/8$ are rounded from certified rational intervals.

## Independent tests

[The certificate](../Certificates/ch08_dual.py) runs 1,715 schedules on 2,142,063 input trials. It verifies all 141,568 legal pairs by inverse congruences and tests their next lifts. It compares the exact and cumulative supports on 42 budgets. It enumerates 90,114 one-V words through depth twelve, matching the predicted 8,100 double hits with their actual endpoints, then checks the 8,190 pure words when zero waits are also permitted. The 2,046 exact and cumulative crossings run from two to 1,024 horizontal letters. Rational bounds on logarithms enclose the entropy threshold. For the inverse multiplier it checks 3,280 cells, 160 length sums and six rational intervals at $9/8$.

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file with warnings treated as errors. Each theorem has a `#print axioms` entry. The theorems `gap_zero` and `fac_succ` use no axioms. The others use a subset of `propext`, `Classical.choice` and `Quot.sound`. Reproduce from the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/DualCensus.lean)
python3 -B Certificates/ch08_dual.py
python3 -B Tools/ch08_dual.py
```

SHA-256 of `Checked/DualCensus.lean` is `c438dda3c91c83708dc01185f1a7eb70152bf41a2df272474cdd18aaae3a3ee1`.
