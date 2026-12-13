# CH04 · One-based labels of embedded topes

**13 December 2026.** [TopeLabels.lean](Checked/TopeLabels.lean) checks six declarations for CH04.PROP007 and CH04.COR005 in [Chapter 4](../Chapters/CH04.md) using the bundled Std of Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. The formal scope is partial.

| Declaration | Verified statement | Axioms |
|---|---|---|
| project | Reducing a positive label through an intermediate multiple gives the same representative. | propext |
| colour | The $m$th position $D(m)$ is congruent to $m$ modulo 3. | propext, Quot.sound |
| loss | The relation $3(u-v)=2^e(x-y)$ makes agreement of the child values modulo $3^k$ equivalent to agreement of the parents modulo $3^{k+1}$. | propext, Classical.choice, Quot.sound |
| depth | Along any chain of $r$ such relations the total loss is $r$ digits. | propext, Classical.choice, Quot.sound |
| pair | The two adjacent outputs satisfy $b=2z+1$ and $b+1=2(z+1)$. | propext, Classical.choice, Quot.sound |
| pairs9 | The entire list of pairs in Figure 4.20 follows by finite calculation from $D$. | None |

The relation Along receives the indicated difference identity at each step. The written proof derives it from the launch formulas, guarantees common legal choices, identifies the full labelled display and proves the matching pair assertion at every precision.

To reproduce, run the following from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/TopeLabels.lean
```

SHA-256 of TopeLabels.lean is 0d3229c3772a10e201dbbe70ff654f2b882a87d1e854f2b6d99f3a24813f44bc.
