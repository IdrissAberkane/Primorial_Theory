# CH06 · Inherited precision along a common suffix

**12 December 2026.** [Inherited.lean](Checked/Inherited.lean) checks 26 theorems in `Primorial.Inherited` for [Chapter 6](../Chapters/CH06.md). The graphs use signed integers and allow negative displacements.

## What the proof checks

For a step $w=(B,D,c)$, `Graph w x y` means $Dy=Bx-c$. A list executes in chronological order. `Runs` asks for an integer at every intermediate division. `Compatible` requires each letter denominator to be nonzero and coprime to the multiplier of the suffix following that letter. The carrier hypothesis in the chapter implies this condition.

| Declarations | Scope |
|---|---|
| `unit_dvd`, `exists_out`, `unique_out` | Cancellation by a unit, integral output criterion and uniqueness for a nonzero denominator. |
| `composition`, `split`, `terminal` | For a compatible list, all intermediate integer equations hold for some path exactly when the cleared composite equation holds. |
| `difference`, `legal_fibre`, `lift`, `exact_layer` | Given a legal baseline, the legal inputs form one class modulo $D$ when $B$ is a unit there. For two legal inputs and $\gcd(B,DQ)=1$, congruence of the outputs modulo $Q$ is equivalent to input congruence modulo $DQ$. The exact layer test uses $Q$ and $Qp$. |
| `inherited`, `selected`, `child_graph`, `inherited_packet` | The two-index proof works within a finite packet. For an integer-indexed sequence preserving congruences at $D$ and $DQ$, a legal index $i_0$ gives all legal indices $i_0+Dj$. The daughter indexed by $j$ preserves congruences at $Q$. |
| `empty_choice`, `singleton_choice`, `all_multiple`, `switch_test` | Given a legal base and $\gcd(B,D)=1$, every subset sum is admissible exactly when each signed increment is divisible by $D$. Repeated sums are allowed. |
| `transport`, `add_increments` | The output increment $B(a/D)$ is additive on multiples of $D$. |
| `same_residue`, `full_cycle` | For positive $Q$, every block of $Q$ consecutive indices of a congruence-preserving and reflecting sequence visits each residue exactly once. |
| `mixed_legal`, `mixed_row` | Division by three and then five gives the line $x=14+15j\mapsto 7+8j$ in [Figure 6.4](../Figures/Original/CH06-04.svg). |
| `blocked`, `recovered` | At 5 the three-step shift blocks the common C. With the nine-step shift both branches take C and the output gap is 2 modulo 3, as in [Figure 6.6](../Figures/Original/CH06-06.svg). |

The proofs concern integral paths. Restrictions from positivity, pruning or other domain rules need separate checks. The cycle theorem is unweighted. The contrast estimates and general result on increasing precision have written proofs in the chapter.

## Finite evidence

The [independent certificate](../Certificates/ch06_inherited.py) tests 85 words on 170 ordered lists, including nonlinear inputs $5+2i+30i^2$. The 188,500 tests of prefix legality give 8,500 survivors, with 833,000 valuation comparisons and 34,680 complete cycles. The certificate also checks 5,100 clipped intervals, 2,401 cubes of signed shifts, 969 suffix fibres and 3,042 labelled ACV arrangements. The 27 labels in [Figure 6.7](../Figures/Original/CH06-07.svg) are among these cases. No numerical uniqueness assumption enters the count.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the unit with bundled `Std`. All 26 declarations have `#print axioms` entries. `exists_out` and `empty_choice` use no axioms. The others use a subset of `propext`, `Classical.choice` and `Quot.sound`. Run from the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/Inherited.lean)
python3 -B Certificates/ch06_inherited.py
python3 -B Tools/ch06_transport.py
```

SHA-256 of `Checked/Inherited.lean` is `384d4ba3135eccb2794baa0da6d1001c59f7b2f811150de645b3bfde4dbe8f25`.
