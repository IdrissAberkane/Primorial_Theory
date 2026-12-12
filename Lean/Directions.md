# CH08 · Cuts, mixed budgets and free shuffles

**12 December 2026.** [Directions.lean](Checked/Directions.lean) checks 23 theorems in `Primorial.Directions` for [Chapter 8](../Chapters/CH08.md) using the bundled Std of Lean 4.36.0. Formal coverage of the chapter is partial.

## The word calculation

Select an arbitrary subset of letters using the Boolean predicate $p$. A cut consists of one initial gap and an ordered list of pairs. Each pair is a selected letter followed by the next gap. Gaps may be empty. Every gap contains only letters outside the subset. In particular, when every letter is selected there is still an empty final gap, and when none is selected the initial gap contains the entire word.

| Theorems | Checked statement |
|---|---|
| `plain_run`, `assemble`, `disassemble`, `cuts` | For every finite word and every proposed cut, equality to the computed cut is equivalent to validity and exact reassembly. |
| `marked_count` | The number of pairs equals the number of selected letters. |
| `execute_append`, `factor_word`, `noncommutative`, `recut` | Arbitrary partial actions on any state space compose chronologically. Evaluating through either of two cuts gives the same result, including failure. |
| `budget_read`, `mixed_section`, `closed_axis` | Any family of additive natural charges is preserved, independently choosing an equality or a ceiling on each axis. A ceiling is equivalent to existence of a nonnegative slack. |
| `final_letter` | Appending a last letter records its terminal test and acts on exactly the successful prefixes. |

For a fixed ordered list of $k$ selected letters and another ordered list of $v$ complementary letters, a mask of length $k+v$ places the first list in its true slots and the second list in its false slots. The theorems `masks_exact` and `masks_nodup` prove that the recursive enumeration contains precisely these masks, each once. The proof of `simplex_step` separates the two first positions. With `fac_succ`, the theorem `simplex_count` proves the cleared factorial identity

$$
\#\mathrm{masks}(k,v)\,k!\,v!=(k+v)!
$$

for all $k,v$, including zero. The passage from ordered cuts to formal series, the iteration to a multivariate multinomial and the general operator coefficients are written arguments in the manuscript.

## Reduced ACV

In [Figure 8.1](../Figures/Original/CH08-01.svg), the words VAVCV and VVVCA start at $u=1$ and end at 35 and 38. Both end in residue 2 modulo three. Their residues modulo nine are 8 and 2. In [Figure 8.2](../Figures/Original/CH08-02.svg) the two triangles use horizontal orders AC and CA. Their ten wait triples each account for all placements of three V letters. Each base consists of the four triples whose last coordinate vanishes.

`acv_section`, `acv_ceiling` and `terminal_section` check the computed lists for these two horizontal patterns. Exactly two of 20 placements survive at $v=3$, one of the eight X-ending placements survives, and three of 40 survive at $v\le3$. The extra survivor is VAVC with output 9. `order_matters` checks the different results from VA and AV at 1. `first_resolution` checks the two final phases.

The [independent certificate](../Certificates/ch08_directions.py) compares chronological enumeration with all direction cuts for alphabets of size one through four. It checks 384 budgets, 9,261 free words, 115,678 reassemblies and 4,518 mixed sections with difference inversion. A finite partial action compares 2,688 transfer rows against direct execution, keeping the terminal label and the accumulated cost. The 21,857 legal paths include 4,403 contributions beyond one per occupied bin. The reduced ACV check through twelve V letters finds 82 survivors in 910 placements with one A and one C.

## Reproduction

Run in the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/Directions.lean)
python3 -B Certificates/ch08_directions.py
python3 -B Tools/ch08_directions.py
```

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked all 23 declarations with warnings treated as errors. Each has a `#print axioms` entry. The declarations `closed_axis`, `fac_succ`, `order_matters` and `first_resolution` use no axioms. The others use a subset of `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/Directions.lean` is `7abfb63ca1d23eb4b859f45d82f725e26598f7c15016a5dea5fa02b6aed7f413`.
