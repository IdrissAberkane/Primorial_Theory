# CH08 · Endpoint fibres and colliding words

**12 December 2026.** [AtlasFibre.lean](Checked/AtlasFibre.lean) checks 30 declarations for [Chapter 8](../Chapters/CH08.md) with the bundled Std of Lean 4.36.0. The sign convention is $Dy=Mu-d$. For the odd ACV coordinate of PFM.L16 the signed remainder is $b=-d$ when the coordinate stays fixed.

| Declarations | Scope |
|---|---|
| `exact_at`, `phase_at`, `fibre_count`, `phase_count` | An exact target selects $d=Mu-Dy$. A residue target selects $d\equiv Mu-Dr\bmod DQ$. The prefiltered list may contain repeated offsets. |
| `order_change`, `bridge`, `paired_rails` | Offset change from reversing adjacent letters, SG and ACV equations for 31 and 27 in the $u$ coordinate, and the CA, CVC, VAVA progressions. |
| `carrier`, `preserving`, `put_length`, `put_offset`, `put_canonical`, `normal_length`, `normal_offset`, `normal_canonical` | The three partial affine maps with offsets $3,0,7$. Replacing $YZ$ by $XX$ preserves length and offset, and the result has no $YZ$. |
| `odd_power`, `impossible_pair`, `last_unique`, `clean_unique`, `canonical_unique` | Recovery from the last two offset congruences. At fixed length the canonical word classifies the exact offset. |
| `stays`, `divide_four`, `runs_iff`, `endpoint_equivalence`, `strict_increase`, `strict_path` | The endpoint equation tests all intermediate divisions. Given one legal path, another word of that length has the same endpoint precisely when its canonical word agrees. Starting at $u\ge8$ gives strict increase. |
| `pure_lift`, `pure_fibre`, `collision_counts`, `lift_collision` | The family $3+3^ns\mapsto3+4^ns$, the six permutations and the two paths from $30+27j$ to $67+64j$. |

In the formal three-letter example, lists contain the letters in reverse order. Thus `[Z,Y,X]` means the chronological word $XYZ$. The terminal letter is the list head. The general coefficient statements treat all prior guards and word reductions as already imposed. The full tiling count, Laurent recurrence and Fourier projection have written proofs. Formal coverage is partial.

[Figure 8.11](../Figures/Original/CH08-11.svg) shows the two witnesses of 67. [Figure 8.12](../Figures/Original/CH08-12.svg) compares two charts and four suffixes. The [certificate](../Certificates/ch08_atlas.py) checks tiling multiplicities by budget and terminal letter for every three-letter word through length ten. It also checks the ACV Laurent recurrence through exponent twelve, projected counts, odd blocks of lengths 2, 3, 4 and 11, and the SG and ACV witnesses.

Run `lean -DwarningAsError=true Checked/AtlasFibre.lean` in this directory. The axiom report for `bridge` is empty. The others use subsets of `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 `3b7105ba5d68c17d2a13997315f4ba98519d7b6a0d8255b20cceb4daee74b3ed`
