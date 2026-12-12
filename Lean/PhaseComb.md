# CH04 · The first 27 launches and their output rays

**12 December 2026.** [PhaseComb.lean](Checked/PhaseComb.lean) checks five declarations in `Primorial.PhaseComb` for CH04.EX002 in [Chapter 4](../Chapters/CH04.md). The example has partial formal coverage.

Row $i$ begins with the exact integer $V^{i+1}(1)$ for $0\le i<27$. A zero multiplier marks a multiple of three. Otherwise the multiplier $b$ stays at 2 for A or 4 for C throughout that row. At each step the checker verifies $3y+1=bx$ and matches $y$ modulo 27 to the displayed tick $p$ via $V^p(1)$. It stops when the same letter becomes illegal. A column starting at that tick displays $V^{p+s}(1)$ modulo 27 after $s$ further V steps.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `ray_shift` | If $y\equiv V^p(1)\pmod{27}$, then $V^s(y)\equiv V^{p+s}(1)\pmod{27}$ for all natural $s$. | `propext`, `Quot.sound` |
| `wheel` | The orbit of 1 returns at step 27 and its first 27 residues are distinct. | None |
| `first_lap` | The complete table has 27 launch rows. Every positive-length row verifies its fixed letter, all intermediate phases and its stopping condition. Every empty row starts at a multiple of three. | None |
| `totals` | The table contains 18 nonempty rows and 26 pure prefixes yielding 21 distinct output phases. | None |
| `layers` | For each letter there are 9, 3 and 1 legal prefixes of lengths 1, 2 and 3, respectively. | None |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all five declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/PhaseComb.lean
```

SHA-256 of `Checked/PhaseComb.lean` is `7898a1328fd01e8e480e42971b1e73e047223ad95ba3a3991073eccdd923b635`.
