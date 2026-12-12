# CH08 · Births in the full odd benchmark

**12 December 2026.** [FullLaunch.lean](Checked/FullLaunch.lean) checks seven declarations in `Primorial.FullLaunch` for CH08.COR005 in [Chapter 8](../Chapters/CH08.md). The benchmark assumes that every odd integer in the relevant band occurs. The computation makes no assertion of that coverage.

Put $n=k+4$ and $m=2^k$. For each $m\le t<2m$, the three candidates are $8t+1,8t+3,8t+7$. The function `count t b l` counts the candidates of residue $b$ modulo three in $l$ consecutive blocks starting at $t$. Write $I_b(t)$ for the indicator of $8t+5\equiv b\pmod3$. In each residue the count over the band is $m+I_b(2m)-I_b(m)$. The final signed difference depends only on the parity of the bit length.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `classes` | Odd integers outside residue 5 modulo eight occupy precisely classes 1, 3 and 7. | `propext`, `Classical.choice`, `Quot.sound` |
| `exchange` | Each block contributes $1+I_b(t+1)-I_b(t)$ for $b<3$. | `propext`, `Quot.sound` |
| `telescope` | The indicator differences cancel on every consecutive set of blocks. | `propext`, `Quot.sound` |
| `parity` | $2^k$ is 1 modulo three for even $k$ and 2 for odd $k$. | `propext`, `Quot.sound` |
| `profile` | In residue order $0,1,2$ the counts are $(m+1,m-1,m)$ at even $n$ and $(m-1,m+1,m)$ at odd $n$. | `propext`, `Classical.choice`, `Quot.sound` |
| `total` | The three counts sum to $3m$. | `propext`, `Classical.choice`, `Quot.sound` |
| `obstruction` | Nine never divides $3\cdot 2^k$. | `propext`, `Quot.sound` |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all seven declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/FullLaunch.lean
```

SHA-256 of `Checked/FullLaunch.lean` is `02b1cb7a425221cc16f7e3e9c7abbdf5859f3bf0717c5e1cfcb3e88816f1ad8a`.
