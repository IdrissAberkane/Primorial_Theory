# CH03 · ACV addresses with at most eight V letters

**12 December 2026.** [Section.lean](Checked/Section.lean) checks ten finite computations in `Primorial.Section`. The proofs use `decide +kernel`. The [chapter](../Chapters/CH03.md) proves why enumeration by horizontal strings gives the reduced addresses, using the [uniqueness result](Address.md).

## Enumeration

A vertex $(x,k)$ records the positive odd integer $x$ and the number $k$ of A and C letters used to reach it. At $v=0$ the reduced path stays at $(1,0)$. For an additional V, begin at $(4x+1,k)$ and visit each vertex in the ensuing horizontal string, including the first and last. The next horizontal step, if present, raises $k$ by one.

| Current $x\bmod 3$ | Horizontal continuation |
|---|---|
| 0 | Stop the string. |
| 1 | C gives $(4x-1)/3$. |
| 2 | A gives $(2x-1)/3$. |

`walk` applies this rule recursively for each remaining V. It visits all continuations from a vertex before moving on to the next vertex of the same string. At the requested depth, `singleton` counts one endpoint. The function `combine` adds counts, keeps all endpoints tied at the largest $k$, and concatenates the lists of vertices with $k\ge38$. It preserves repeated entries.

Each horizontal string has a budget of 41 steps. With no steps left, a terminal vertex still contributes to the census. A vertex allowing another horizontal step returns `none`, which propagates through all combinations. The theorem `fuel_guard` checks both cases. In particular, zero fuel fails at $(5,0)$ and succeeds at $(3,1)$. One step from $(5,0)$ gives exactly row 1. The nine successful computations below show that the budget sufficed for these rows.

## Exact kernel results

Each `row` theorem compares the full result with `some` of a literal census. The third field lists all maximizers. It has length one in every row.

| Theorem | Exact V count | Size | Maximum $k$ | Maximizing $x$ | All $(x,k)$ with $k\ge38$ |
|---|---:|---:|---:|---:|---|
| `row0` | 0 | 1 | 0 | 1 | ∅ |
| `row1` | 1 | 2 | 1 | 3 | ∅ |
| `row2` | 2 | 6 | 5 | 9 | ∅ |
| `row3` | 3 | 18 | 9 | 57 | ∅ |
| `row4` | 4 | 41 | 12 | 135 | ∅ |
| `row5` | 5 | 130 | 21 | 897 | ∅ |
| `row6` | 6 | 399 | 31 | 993 | ∅ |
| `row7` | 7 | 1,186 | 34 | 4,719 | ∅ |
| `row8` | 8 | 3,591 | 40 | 27 | $(31,38),(41,39),(27,40)$ |

For example, the three deep vertices form the final three entries of one horizontal string. C sends 31 to 41, A sends 41 to 27 and divisibility by 3 ends the string. The calculations cover only $0\le v\le8$. The kernel checks the outputs of the stated recursion. The mathematical proof of its coverage and interpretation is in the chapter.

## Reproduction

The file imports only `Std`. Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, compiled the file with warnings treated as errors. Each of the ten `#print axioms` checks reported `propext` alone. Run from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Section.lean
```

SHA-256 of `Checked/Section.lean` is `dc8fec4df520e44af5290d13cb43c3a8eff7a824b44eade43ef25207d4df9ae5`.
