# CH07 · Independent waits and residual phases

**12 December 2026.** [PhaseGrid.lean](Checked/PhaseGrid.lean) checks 24 theorems in `Primorial.PhaseGrid` for [Chapter 7](../Chapters/CH07.md). The calculation covers the triangular code for any finite number of stages, subject to the clock congruence hypotheses below.

## Reading the code

A row stores the positive denominator $D$, residual precision $R$, signed multiplier $M$, offset $d$ and launch function. Its wait is measured from the first allowed time. For a lower bound $\lambda$ and a clock $V$, use $\mathrm{launch}(x,t)=V^{\lambda+t}(x)$. With $P=DR$ the hypothesis `Ready` requires $\gcd(M,P)=1$ and

$$
P\mid \mathrm{launch}(x,i)-\mathrm{launch}(x,j)
\quad\Longleftrightarrow\quad P\mid i-j
$$

for every integer $x$ and nonnegative waits $i,j$. The manuscript proves this clock law under its prime conditions. A row computes $a=M\,\mathrm{launch}(x,t)-d$, writes $a=Dy+r$ by Euclidean division and records $(r,y\bmod R)$. This calculation extends to failed divisions for the purpose of coding the whole grid. A numerical path uses only zero remainders.

| Declarations | Scope |
|---|---|
| `unit_dvd`, `numerator_iso`, `same`, `cycle` | Transfer of the clock law to the numerator and coverage of one full period by finite counting. |
| `split_test`, `mark_test`, `mark_range` | The pair $(r,z)$ is read exactly on $a\equiv r+Dz\pmod{DR}$, including negative numerators. |
| `minimal_period`, `launch_unique`, `fibre` | Equality of records is equivalent to congruence of waits modulo $P$. Each compatible target occurs at one representative. A fixed affine suffix selects one class of waits per terminal phase. |
| `valid`, `triangular`, `zero_remainders` | Every grid point has a valid record. Prescribing all pairs recovers a unique vector of waits by forward substitution. Legality holds exactly when every recorded remainder vanishes. |
| `volume`, `disjoint`, `legal_keys`, `key_valid` | List enumeration of the Cartesian product has no duplicates and the number of phase keys is the product of the residual widths. |
| `legal_preimage`, `key_complete`, `key_injective`, `final_count` | Legal phase keys correspond bijectively to legal labels. Fixing the last key digit to a single value retains the product of the preceding widths. |
| `simultaneous` | If each launch respects input congruence at the row precision and the residual width equals the next period, concurrent shifts by multiples of the individual periods preserve the entire record. |
| `acv_card`, `mixed_card` | The width pairs $(9,3)$ and $(75,15)$ give 27 and 1,125 legal keys, respectively. Their counts per terminal phase are 9 and 75. |

`Linked` encodes the extra compatibility for `simultaneous`. The fixed-axis conclusion applies to an integral prefix followed by an affine suffix for which terminal divisibility tests all the intermediate letters. The formal statements concern labelled waits. Additional restrictions on paths or weights require their own proofs. Coverage of the chapter is partial.

## Examples and checks

[Figure 7.4](../Figures/Original/CH07-04.svg) uses $u=1$, the clock $4u-1$, A followed by C, and $Q=3$. The waits $(7,0)$ give intermediate residue 1 modulo 9 and final residue 1 modulo 3. In the two-prime example the two letters are $(2u-1)/3$ and $(4u-1)/5$, with common clock $16u-1$ and $Q=15$. The waits $(38,56)$ give intermediate residue 0 modulo 75 and final residue 0 modulo 15.

The [independent certificate](../Certificates/ch07_grid.py) computes 50 complete grids with 233,523 wait vectors and the same number of simultaneous lifts. Direct iteration stops on rejection and produces 10,741 legal vectors. It checks 100,708 fixed-axis targets and 27,522 recovered wait digits. It also tests signed inputs, exponents above one, a unit denominator, $Q=1$, and two clocks advancing at different rates.

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using bundled Std with warnings treated as errors. All 24 declarations have `#print axioms` entries. `key_injective` uses no axioms. The others use a subset of `propext`, `Classical.choice` and `Quot.sound`. Run from the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/PhaseGrid.lean)
python3 -B Certificates/ch07_grid.py
python3 -B Tools/ch07_grid.py
```

SHA-256 of `Checked/PhaseGrid.lean` is `e52bfc6216522dafc385ea417ea9ff8f52f654b5f7e5935712ab2d183bd77191`.
