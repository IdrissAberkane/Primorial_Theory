# CH04 · The matrix of directed phase differences

**12 December 2026.** [PhaseMatrix.lean](Checked/PhaseMatrix.lean) checks six declarations in `Primorial.PhaseMatrix` for CH04.PROP006 in [Chapter 4](../Chapters/CH04.md). Its formal scope is the relative phase description modulo 27.

For phases $p$ and $q$ represented by arbitrary integers, $d(p,q)=[q-p]_{27}$ is the clockwise shift of the first column needed to reach the second. For a family of columns with a chosen label $a$, two phase assignments $p$ and $q$ have the same directed differences exactly when a common rotation takes one to the other. The proof supplies the shift $q_a-p_a$. The [phase table](PhaseComb.md) records the first 27 launches separately.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `rotation` | Adding the same integer to both phases preserves their difference. | `propext`, `Quot.sound` |
| `cocycle` | The shifts from $p$ to $q$ and from $q$ to $r$ sum to the shift from $p$ to $r$ modulo 27. | `propext`, `Quot.sound` |
| `reversal` | Reversing the ordered pair negates the shift modulo 27. | `propext`, `Quot.sound` |
| `coincidence` | Zero shift is equivalent to equality of the phases modulo 27. | `propext`, `Classical.choice`, `Quot.sound` |
| `alignment` | A shift $s$ takes $p$ to $q$ precisely when $[s]_{27}=d(p,q)$. | `propext`, `Classical.choice`, `Quot.sound` |
| `complete` | Equality of all labelled directed differences is equivalent to the existence of a common rotation. | `propext`, `Quot.sound` |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all six declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/PhaseMatrix.lean
```

SHA-256 of `Checked/PhaseMatrix.lean` is `6498b2f4149a69191e22fe4d3c4df7751c4df81dad0611cbf67aff3c362058e1`.
