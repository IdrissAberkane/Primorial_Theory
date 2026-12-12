# CH04 · The integer at tick 121

**12 December 2026.** [TickLabels.lean](Checked/TickLabels.lean) checks five declarations in `Primorial.TickLabels` for the worked example in [CH04.PROP005](../Chapters/CH04.md). The full proposition has partial formal coverage.

At tick $p$ the wheel displays the class of $V^p(1)$. To apply A and keep five output trits, take six trits of the input. If $x=485+729n$, then
$$
 A(x)=323+486n\equiv80\pmod{243}.
$$
The [full trajectory](Semicircle.md) uses the integer launch $V^{121}(1)$ and checks the five A steps.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `at_121` | No integer solves $3y+1=2\cdot121$. The C equation holds at $y=161$. | `propext`, `Classical.choice`, `Quot.sound` |
| `launch` | $V^{121}(1)$ has residues 485 modulo 729 and 242 modulo 243. | None |
| `lifted_step` | If $x\equiv485\pmod{729}$ and $3y+1=2x$, then $y\equiv80\pmod{243}$. | `propext`, `Quot.sound` |
| `next_tick` | $V^{202}(1)\equiv80\pmod{243}$. | None |
| `run_485` | All five A steps from the integer 485, their six tick labels modulo 243 and the final multiple of three. | None |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all five declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/TickLabels.lean
```

SHA-256 of `Checked/TickLabels.lean` is `597320fca719bd86c575c1bc6bad3065217e8e6361dc8e4b378ee6e0735faca5`.
