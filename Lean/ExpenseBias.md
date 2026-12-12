# CH08 · Integer rigidity at fixed expenditure

**12 December 2026.** [ExpenseBias.lean](Checked/ExpenseBias.lean) checks six declarations in `Primorial.ExpenseBias` for CH08.THM012 in [Chapter 8](../Chapters/CH08.md). The written argument derives the recurrence from the hypothesized eventual phase balance and uses the growth of the ACV tree.

Shift the sequence of counts so that the recurrence holds from index zero. Put $d_n=T_{n+6}-T_n$ and $v_n=d_{n+1}+d_n$. The equation $3v_{n+1}=4v_n$ forces every term to be divisible by 3. Dividing the whole sequence by 3 preserves the same recurrence. Any nonzero term would thus give a smaller nonzero absolute value at the same index, indefinitely. This proves $v_n=0$, so $d_n$ alternates. The counts grow at most linearly on each progression of step six.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `ratio` | $3d_{n+2}=d_{n+1}+4d_n$ implies $3v_{n+1}=4v_n$. | `propext`, `Quot.sound` |
| `descent` | An integer solution of the latter recurrence satisfies $v_i=0$ given any natural strict upper bound on $\lvert v_i\rvert$. | `propext`, `Quot.sound` |
| `vanishes` | Every term is zero by taking the upper bound $\lvert v_i\rvert+1$. | `propext`, `Quot.sound` |
| `alternating` | $d_{n+1}=-d_n$ at every index. | `propext`, `Quot.sound` |
| `repeat_six` | $d_{n+6j}=d_n$ for every $n,j$. | `propext`, `Quot.sound` |
| `linear` | $T_{n+6j}=T_n+j(T_{n+6}-T_n)$ whenever the six-step differences alternate. | `propext`, `Quot.sound` |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all six declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/ExpenseBias.lean
```

SHA-256 of `Checked/ExpenseBias.lean` is `bfc64a4ecbb6d756a9d8ea5966d4c38febe00e46e49c95fd16e4fb320f98d74f`.
