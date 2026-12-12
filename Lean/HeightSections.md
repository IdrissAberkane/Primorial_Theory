# CH08 · Physical height and binary sections

**12 December 2026.** [HeightSections.lean](Checked/HeightSections.lean) checks 25 theorems under `Primorial.HeightSections`. [Chapter 8](../Chapters/CH08.md) supplies the application to a reduced root, the analytic estimates and the interpretation of the resulting populations. Formal coverage is partial.

## Physical correction

`Path a b k v M s` is a chronological ACV path from $a$ to $b$ in the positive integer coordinate $u=(x+1)/2$. Its counts are $k$ horizontal letters and $v$ vertical letters, with multiplier numerator $M=2^{k+c+2v}$. The list $s$ contains the inputs to the horizontal actions, latest first. The inductive constructors exclude the C step at 1. Put $Z(u)=6u-2$, $F=\prod_{u\in s} Z(u)$ and $G=\prod_{u\in s}(Z(u)-1)$. The theorem `physical` gives the integer identity
$$
  3^k Z(b) F = M Z(a) G .
$$
For distinct members of $s$, `height_loss` proves
$$
 4(M Z(a))^9 \le (9k+4)(3^k Z(b))^9 .
$$
The second inequality uses distinct launch values. [Chapter 7](../Chapters/CH07.md) gives this condition through uniqueness of the reduced path from 1. The formal theorem accepts distinctness as an explicit hypothesis.

| Declarations | Verified scope |
|---|---|
| `rank_bound`, `rank_step`, `capacity` | Rank the allowed values $3,4,6,7,9,10,\ldots$ by $2\lfloor u/3\rfloor+(u\bmod3)-1$. Bound the length of a list of distinct admissible inputs in decreasing order. |
| `power_gap`, `one_launch` | Bound the power increment at $z$ and derive $a z^9\le(a+9)(z-1)^9$ whenever $a+9\le z$. |
| `product_perm`, `telescoping`, `logarithmic_loss` | Sort the input list, apply the adjacent factors $9j-5$ and $9j+4$ and transport the product bound to arbitrary order. The order of the ACV actions stays fixed. |
| `positive`, `launches` | Positivity, list length and the allowed launch residues along every such path. |
| `z_vertical`, `z_left`, `z_right`, `charge`, `physical` | Affine actions and product identity in integer units. |
| `charges_pos`, `charges_le`, `upper`, `height_loss` | Positivity of $F$, the bound $G\le F$ and both sides of the height comparison. |
| `growth`, `ceiling`, `band_wait` | If $k\le K$ and $b\le B$ then $2^K 3^v a\le3^K B$. For the six-bit census with $K=7$ and root 1, every hit has $v\le5$. |
| `rail` | For odd $q=2m+1$, the integer boundary inequality $4j(q-j)\le q^2-1$. The phase permutation used with this bound is established in the chapter. |
| `band_six`, `excursion` | Evaluate the budget-limited recursion in the kernel and check the path to 51. The recursion visits upper excursions, using the final band only to decide which vertices to record. |

[Figure 8.7](../Figures/Original/CH08-07.svg) uses $Z=16,34,40,52,88,232$ in sorted order. The correction $G/F=56133/65536$ is exact. [Figure 8.8](../Figures/Original/CH08-08.svg) uses the six-bit band and the single-A row in the 52-bit band.

## Reproduction

Run from the project root.

```sh
python3 -B Certificates/ch08_heights.py
python3 -B Tools/ch08_heights.py
cd Lean
lean -DwarningAsError=true Checked/HeightSections.lean
```

[The certificate](../Certificates/ch08_heights.py) checks 17,436 reduced paths and 140,117 horizontal launches. Its 1,890 lattice comparisons use both exact vertical costs and cumulative budgets with the opening V reserved. It compares 130 band censuses with 40,960 independent parent tests. Of the 2,154 band incidences, 532 return from above the cutoff. It also checks 2,465 rail and modulus pairs.

A second enumeration fixes the waits before all but the last X and moves that final X within the available vertical budget. It checks 116 bands, including 88 direct comparisons, with 4,863 nonempty rows, 19,841 hits and 24,315 phase comparisons. The 52-bit single-X row has all nine residues once. At 128 bits and exactly three X actions, the count is 6,700 and the total variation modulo nine is $1/180$. These computations use integer bounds and exact rational discrepancy. [The generator](../Tools/ch08_heights.py) uses the same integer data. Percentages on the plates are rounded.

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, compiled the unit with warnings treated as errors. The axiom report gives no axioms for `charges_le`, `band_six` and `excursion`. The other declarations use subsets of `propext`, `Quot.sound` and `Classical.choice`.

SHA-256 `959140dccf433daad93f2d338c19b5bebd00f0c7a9b83b986a8f8f4ec54512d4`
