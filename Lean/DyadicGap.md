# CH04 · The dyadic mass gap between the two roots

**12 December 2026.** [DyadicGap.lean](Checked/DyadicGap.lean) checks six declarations in `Primorial.DyadicGap` for CH04.COR004 in [Chapter 4](../Chapters/CH04.md). These are finite bounds at every depth. The passage to the infinite series is in the written proof.

For an odd integer $x$, let $H_x(N)$ be the sum of $2^{-e}$ over all legal addresses from $x$ with at most $N$ letters, including the empty address. Here $e$ counts one per A and two per C or V. The recurrence deletes the fixed steps at $-1$ and $1$. It counts addresses with multiplicity. The checked integer `mass x N` is $4^N H_x(N)$, so an A child carries coefficient 2 and a V or C child carries coefficient 1.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `subtree` | $H_x(N)\le4$ for every root and depth. | `propext`, `Quot.sound` |
| `negative_prefix` | For $N=n+3$, the cleared mass at $-1$ equals $84\cdot4^n$ plus the cleared masses at $-43$ and $-15$ through $n$ letters. | `propext`, `Quot.sound` |
| `negative_bound` | $H_{-1}(N)\le23/16$ for $N\ge3$. | `propext`, `Quot.sound` |
| `ray` | $H_x(N)\ge (4-4^{-N})/3$ by retaining the V ray. | `propext`, `Quot.sound` |
| `two_rays` | $H_1(N)\ge 3/2-4^{-N}$ for $N\ge2$ by retaining the V rays through 21 and 3 and their common initial path. | `propext`, `Quot.sound` |
| `gap` | $H_1(N)-H_{-1}(N)\ge1/16-4^{-N}$ for every $N\ge3$. | `propext`, `Quot.sound` |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all six declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/DyadicGap.lean
```

SHA-256 of `Checked/DyadicGap.lean` is `19d9c7538dedd1e34da706baae6d4cd40fc76272162a3568e484dbbe1b94caec`.
