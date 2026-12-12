# CH08 · Binary bands of single-letter launches

**12 December 2026.** [PureBands.lean](Checked/PureBands.lean) checks six declarations in `Primorial.PureBands` for CH08.THM011 in [Chapter 8](../Chapters/CH08.md).

Put $c_0=1$, $c_{j+1}=64c_j+49$ and $a_j=2c_j+1$. The first two equalities below identify the actual odd outputs after one X letter. The reduced addresses omit $c_0=C(1)$ and retain $a_0=A(5)=3$. The binary bands of $c_j$ and $a_j$ have indices $6j+1$ and $6j+2$ since $64^j=2^{6j}$. The final check uses numerical hypotheses on the two counts. Estimating those counts and passing to a density statement are written arguments.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `launches` | $3c_j+1=4V^{3j}(1)$ and $3a_j+1=2V^{3j+1}(1)$. | `propext`, `Classical.choice`, `Quot.sound` |
| `closed` | $9c_j+7=16\cdot64^j$. | `propext`, `Quot.sound` |
| `bands` | $64^j\le c_j<2\cdot64^j$ and $2\cdot64^j\le a_j<4\cdot64^j$. | `propext`, `Classical.choice`, `Quot.sound` |
| `colours` | $c_j\equiv j+1$ and $a_j\equiv2j$ modulo three. | `propext`, `Classical.choice`, `Quot.sound` |
| `read_band` | $6j+1\equiv1\pmod{18}$ implies $c_j\equiv1\pmod3$. | `propext`, `Classical.choice`, `Quot.sound` |
| `singletons` | If $N\le3F+E$ and $6G\le N+E$, then $N\le6\max(F-G,0)+3E$ for natural numbers. | `propext`, `Quot.sound` |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all six declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/PureBands.lean
```

SHA-256 of `Checked/PureBands.lean` is `8a0ff941f17c3e4f2efd49981b9c31ab6949c005443d4890c24bcb1b498b9943`.
