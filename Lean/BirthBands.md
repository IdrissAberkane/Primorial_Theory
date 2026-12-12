# CH08 · Two horizontal letters at a fixed launch height

**12 December 2026.** [BirthBands.lean](Checked/BirthBands.lean) checks five declarations in `Primorial.BirthBands` for CH08.PROP005 in [Chapter 8](../Chapters/CH08.md). The formal scope covers the representative table and its repeated counts. The chapter justifies the height selection and reduction of waits to that table.

For the band of $23+54m$ bits take a total V budget of $11+27m$. Represent the first wait by $1\le t\le27$ and the second by the least nonnegative residue of $11-t$ modulo 27. The expression $(38-t)\bmod27$ keeps the subtraction nonnegative. At each horizontal action the program checks $3y+1=bx$ where $b=2$ for A and $b=4$ for C. The second letter uses the other numerator. A table entry records the first wait, the first numerator and the final residue of the odd integer modulo three.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `legal_rows` | Testing both chronological orders at each of 27 representative waits gives exactly six legal triples. | None |
| `repeat_rows` | A further 27 positions prepend one full representative block to the list. | `propext`, `Quot.sound` |
| `partial_block` | Residue counts in order $0,1,2$ are $(0,1,2)$ through position 11 and $(2,2,2)$ through position 27. | None |
| `count_blocks` | The count for each target through $11+27m$ positions equals $m$ full blocks plus the first eleven positions. | `propext`, `Quot.sound` |
| `counts` | The resulting counts are $(2m,2m+1,2m+2)$ for every natural $m$. | `propext`, `Quot.sound` |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all five declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/BirthBands.lean
```

SHA-256 of `Checked/BirthBands.lean` is `119b7b91d5207c31653b5d08dbd92c291027f2c0012bc2d45411b49cb3cd9c0e`.
