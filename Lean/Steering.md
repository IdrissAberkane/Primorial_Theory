# CH07 · First waits for joint ACV phases

**12 December 2026.** [Steering.lean](Checked/Steering.lean) checks 25 theorems in `Primorial.Steering` for [Chapter 7](../Chapters/CH07.md). The [certificate](../Certificates/ch07_steering.py) independently evaluates the first waits by congruences and actual legal divisions. Formal coverage is partial.

## Conventions

Use $u=(x+1)/2$. The radius counts the initial V steps before a suffix chosen by stopping the backwards decoder at $m$ bits. The decoder may spend one extra bit. It reads letters in reverse chronological order. In the formal predicate `Stop`, a last unresolved odd bit always chooses V. This gives a sufficient competing path for the upper bound. The numerical certificate keeps both C and V and takes the smaller first wait for each cell. The unrestricted shortest-word problem is separate.

| Declarations | Verified scope |
|---|---|
| `bit_cost`, `a_route`, `a_depth`, `depth_le`, `unique_max`, `competitor_depth` | With the stated tie convention, each route of the decoder spends $m$ or $m+1$ bits and at most $m$ actions. Only the all-A route consumes $m$ trits. |
| `runner_up` | Every route consuming $m-1$ trits consists in forward order of V then only A letters, or one C among A letters. |
| `binary_codes`, `tie_formula`, `tie_overlap`, `ambiguity`, `loop_one`, `zero_step` | Output residues, the exact relation $V(u)=3C(u)$ on a C launch, the corresponding pure-A divisibilities, the loop and the backwards step from zero. |
| `last_lift`, `radius_upper`, `last_dominates`, `competitor` | For $Q\ge2$, a route with fewer trits has its first wait strictly before $t+3^m(Q-1)$ under the stated period bound. |
| `spacing`, `runner_dominates`, `short_suffix`, `gap_count` | Separated congruent candidates dominate every route of depth at most $m-2$ at $r=0$. Counting admissible distances in a cyclic gap gives the corresponding truncated difference. |
| `launch_target`, `single_c` | Affine target divisibility in both directions and the precise numerator of a word with one C. |
| `example_aaa`, `example_ac` | At $u=2$ the first waits for AAA and AC are two and five respectively at binary precision three and ternary precision zero. |

The full correspondence between binary cells and accepted words, the clock isometry, the global maximization and the cyclic ordering of the first waits are proved in the manuscript. The certificate checks every root class at each tested precision. It includes the root-1 loop during initial decoding and verifies each relevant deletion by comparing endpoints.

## Verification

Run the following inside the project with Python 3 and Lean 4.36.0.

```sh
python3 -B Certificates/ch07_steering.py
cd Lean
lean -DwarningAsError=true Checked/Steering.lean
```

The certificate checks 20 pairs of resolutions, 422 stopping leaves, 54,604 direct launches, 7,650 root tests and 1,315,683 joint cells. It compares all 20 radius histograms with the formulas. The first three positive roots supply 4,296 direct endpoint comparisons, including 43 deletion tests.

All 25 theorems passed with warnings treated as errors. Each has a `#print axioms` command. The proofs of `a_route`, `loop_one`, `example_aaa` and `example_ac` use no axioms. The proofs of `a_depth` and `tie_overlap` use `propext`. All other declarations use `propext` and `Quot.sound`. The eight declarations `bit_cost`, `runner_up`, `binary_codes`, `spacing`, `runner_dominates`, `launch_target`, `single_c`, `short_suffix` also use `Classical.choice`.

SHA-256 `0c5d544978bfa3d59136a7134e283b00110ade40bb2e35fc13eaf3f812398817`
