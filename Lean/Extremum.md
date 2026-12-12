# CH09 · Vertical ceilings and the first tied maximum

**12 December 2026.** [Extremum.lean](Checked/Extremum.lean) checks 18 theorems under Lean 4.36.0 using bundled Std. It gives partial formal coverage of [Chapter 9](../Chapters/CH09.md). The variable $u$ denotes $(x+1)/2$.

## Scope of verification

| Declarations | Scope |
|---|---|
| `one_slot`, `last_caps`, `two_trits` | Uniqueness under a strict upper bound on the next possible representative, four numerical ceilings and three refinements modulo nine using the final letter. |
| `undo_A`, `undo_C`, `undo_V`, `factor_run` | The three parent tests and the replacement of a terminal power of two by the corresponding power of three. |
| `frontier_check`, `at_seven`, `last_three`, `no_next_depth`, `length_limit` | Kernel evaluation of all births at X depths at least 34 in the scan with V ceiling eight and at most 48 further letters after the compulsory V. Each list item is $(k,v,e,u)$. The scan has 23 reported births, of which one uses seven Vs. The length bound covers every possible depth-41 birth. |
| `tied_addresses`, `first_rail` | Decoding both depth-70 examples to 1 with 13 Vs each. Decoding the initial path at 81 and 769. |
| `ascending_depths`, `mirror_pair`, `whole_staircase`, `last_mirrors` | The first two depths, doubling between rails, all eleven chosen factorizations from 769, the costs and both final mirror pairs. |

The argument relating the search to reduced paths, the stopping rule and the general clock are written in the chapter. The [integer certificate](../Certificates/ch09_extremum.py) compares independent positive-integer and modular enumerations up to V ceiling 13. Only the eight-V frontier is exhaustively evaluated by Lean. The check of two addresses with 13 Vs proves existence within the decoder test. Maximality at 13 and the earlier uniqueness assertions use the exhaustive integer certificate.

## Reproduction

From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Extremum.lean
```

All eighteen declarations print their axioms. The ten named `frontier_check`, `at_seven`, `last_three`, `no_next_depth`, `last_caps`, `tied_addresses`, `first_rail`, `ascending_depths`, `whole_staircase` and `last_mirrors` use none. The declaration `factor_run` uses `propext`. The declarations `length_limit`, `one_slot` and `mirror_pair` use `propext` and `Quot.sound`. The remaining four use these and `Classical.choice`.

SHA-256 of `Checked/Extremum.lean` is `07c49e2694d184c82418d701958bfd910a4962d674d2e4fcc8461b96628c5028`.
