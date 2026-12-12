# CH04 · Lifted digits and separation of frequencies

**12 December 2026.** [ArcLifts.lean](Checked/ArcLifts.lean) checks six declarations for CH04.THM008 in [Chapter 4](../Chapters/CH04.md). Coverage is partial.

Take integers $0\le a<L$, $0\le u<M$ and $0\le e<D$. A tick and its refinement satisfy
$$
 \frac{u}{M}\le\frac{a+uL}{ML}
 \le\frac{(a+uL)D+e}{MLD}<\frac{u+1}{M}.
$$
The correction is nonnegative and strictly smaller than $1/(ML)$. Negative corrections could cross the left endpoint when $a=0$. The frequency lemma uses signed integers, so it covers either sign of the difference.

| Declaration | Verified statement |
|---|---|
| `lift_bounds` | $uL\le a+uL<(u+1)L$. |
| `lift_digit` | The quotient of $a+uL$ by $L$ is $u$. |
| `sub_tick` | $aD+e<LD$. |
| `refined_digit` | The quotient of $(a+uL)D+e$ by $LD$ is $u$. |
| `refined_box` | $uLD\le(a+uL)D+e<(u+1)LD\le MLD$. |
| `frequency_unit` | For $3\nmid b$ and $d\ge0$, also $3\nmid 9^{d+1}a-b$. |

All six declarations use `propext` and `Quot.sound`. The first, fourth, fifth and sixth also use `Classical.choice`. The orthogonality argument and density statements for ACV runs belong to the written proof.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified the unit using bundled `Std`. Axiom checks are included for all six declarations. Run from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/ArcLifts.lean
```

SHA-256 of `Checked/ArcLifts.lean` is `2ac80b420764433ed971c9e357e32315c53bb423ef5869aef4292fec80b4a68b`.
