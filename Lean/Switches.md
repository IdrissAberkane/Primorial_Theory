# CH06 · Simultaneous ACV switches and terminal packets

**12 December 2026.** [Switches.lean](Checked/Switches.lean) checks 29 theorems in `Primorial.Switches` for [Chapter 6](../Chapters/CH06.md). The [companion certificate](../Certificates/ch06_switches.py) independently evaluates legal words and encloses physical comparisons by rational intervals.

## What the unit proves

Work in odd coordinates with $Z(x)=3x+1$, $V(x)=4x+1$ and $Z(X(x))=b x$, where $b=2$ for A and $b=4$ for C. All powers below are exact. Time indices are nonnegative integers. The variable $r$ in the switch calculation counts the current X and all X letters to its right.

| Theorems | Scope |
|---|---|
| `turn_Z`, `turn_mod`, `next_slot`, `latest_slot` | Vertical multiplication, phase advance, existence of a legal seat within two ticks and the last available seat before a specified deadline. |
| `reserved_gap`, `closed_budget`, `cost`, `terminal_room` | Preservation of order by disjoint reserves, the exact sum of the powers of three, the bit expenditure and the final two-tick allowance. |
| `four_unit`, `first_lift`, `primitive_shift`, `displacement`, `positive_shift`, `suffix_unit` | $4^{3^r j}=1+3^{r+1}(j+3a)$ for an integer $a$. The displacement contributed by a suffix factor $B$ has residue $Bj$ and is positive for positive $B,j$. A power of two is a ternary unit. |
| `single_row`, `sum_displacements`, `simultaneous` | Alignment of the individual correction terms over a common denominator. If the two schedules satisfy the cleared endpoint equations, the integer endpoint shifts add and their $Z$ shifts are three times as large. |
| `horizontal_block`, `preserves_odd`, `terminal_packet` | The exact block identity and the legality of all final choices $t+3j$ for $0\le j<q$ with a common budget $2+3(q-1)$ and positive odd output. |
| `terminal_gap`, `terminal_separation`, `terminal_isometry` | The difference of two block equations preserves the valuation of the index gap. Here $3^k$ is the exact power dividing the gap, independently of the size of the packet. |
| `growth`, `padded_growth`, `iterated_growth` | For legal steps satisfying the displayed launch bounds, $5^dY\ge3^d4^T x$. For the ordinary two-V block, $Y-1/29\ge(32/3)(x-1/29)$. The second inequality iterates under the block equations. |
| `terminal_width`, `spread_ratio`, `third_threshold` | The terminal spread is bounded by $64\cdot4^E/3$ in the $Z$ coordinate for extra budget $E$. Cross multiplication cancels the shared scale. The bound $(8/5)(5/48)^d$ is below $1/40$ from $d=2$. |

The last comparison uses $x=5$ after the initial $V(1)=5$ and $s=9/8$. The algebraic comparisons in the code are cleared of denominators. The analytic passage to physical weights, the parent-based count of distinct words, the outer-face orientation argument and the treatment of the whole launch schedule have written proofs in the manuscript. Formal coverage is partial.

## Independent finite evidence

The certificate takes roots 5, 7 and 9 and horizontal depths one through six. It checks all binary reserve counts $0\le m\le d$ and final resolutions $q=3^k$ for $0\le k\le4$. It evaluates letters in chronological order and compares them with the separated endpoint formula. It also checks two counterexamples involving incompatible signed moves and a legal shift with zero phase change.

| Test | Count |
|---|---:|
| Complete binary exchange cubes | 2,304 per schedule |
| Binary vertices | 32,382 per schedule |
| Binary physical Fourier comparisons at $d\le5$, $m\le3$ | 720 per schedule |
| Complete terminal packets | 1,890 |
| Terminal vertices | 45,738 |
| Pairs of terminal choices tested for equal valuation | 1,372,140 |
| Positive-precision terminal packets at $d\ge2$ tested against the $1/40$ criterion | 1,488 |
| Decision faces with a specified terminal index or all indices at $k\le2$ | 52,416 |

For $s=9/8$ the certificate rescales every weight by a common positive constant. Three nested integer square roots and a final pair of integer inequalities enclose $(z/h)^{9/8}$ between consecutive multiples of $2^{-60}$. A similar enclosure for $2^{9/8}$ gives the reference orientation factor $\rho=(2^{9/8}-1)/(2^{9/8}+1)$. On a face with $f$ free choices the tested physical orientation has the sign of the fixed choices times $(-1)^f$ and absolute value between $(83/138)\rho^f$ and $(340/253)\rho^f$. The interval for each measured value is required to lie inside these bounds.

### Calculations behind the additional tests

The binary schedules use the same total budget. One places all unused waits at the end as in DIA.L44. The other pads each local block to $2+P_i$ with $P_i$ the reserved gap. With padding, the $i$th launch $z_i$ has at least $2(i-1)$ preceding V steps and exactly $i-1$ X steps. Hence $z_i\ge x(48/5)^{i-1}$ by `growth`. The last $m$ blocks contain all the switches. Their logarithmic corrections give
$$
 1-Z_{\min}/Z_{\max}
 \le \log(Z_{\max}/Z_{\min})
 \le \sum_{i>d-m}\frac1{3x}(5/48)^{i-1}
 \le \frac{16}{43x}(5/48)^{d-m}.
$$
The certificate tests the two outside quantities by cross multiplication. For a lower check on the normalized first ternary coefficient, compare the product in the Laplace integral at $t$ with its value at zero. Each factor has modulus at most one, so telescoping bounds the difference by $t\sum_i\delta_i$. The integral of the error is at most $sZ_{\min}^{-s-1}\sum_i\delta_i$ by integration by parts. The zero-time product has modulus one. Dividing by the upper bound $2^m Z_{\min}^{-s}$ on the total weight gives the tested lower bound $2^{-m}(1-s(Z_{\max}/Z_{\min}-1))$ whenever this is positive.

For the orientation test use the first $d-1$ padded two-V blocks of DIA.L17 and a fixed terminal index. Put $a=3/32$, $A=x-1/29$ and $D=s/(3A(1-a))$. By `iterated_growth`, $z_i\ge A a^{1-i}$. The physical weight relative to reference is $W_d$ with
$$
 W_0=1,\qquad W_i=\prod_{j=1}^i(1+1/(3z_j))^s,\qquad
 0\le W_i-W_{i-1}\le\frac{s e^D}{3A}a^{i-1}.
$$
These inequalities follow by summing $\log(1+t)\le t$ and using $1-e^{-u}\le u$ for $u\ge0$. Under normalized reference weights the decisions are independent and each free decision contributes $-\rho$ to the expected orientation. Since the $i$th difference depends only on decisions through $i$, multiplying it by the orientation and averaging over the future gives an absolute bound by its displayed majorant times $\rho^{\max(f-i,0)}$. The resulting signed expectation differs from its reference value by at most
$$
 \rho^f\frac{s e^D}{3A(\rho-a)}.
$$
Here $x\ge5$, $s=9/8$, $D\le1/12$, $e^D\le12/11$ and $\rho>1/3$. Thus the fraction is at most $87/253$. The mean of $W_d$ lies between 1 and $12/11$. Division preserves the sign and gives the tested constants above. Combining the common-index slices by their positive masses preserves these inequalities. These estimates concern the chosen families only.

## Compiler record

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, used bundled `Std`. All 29 declarations have a `#print axioms` line. Ten report only `propext` and `Quot.sound`. The other nineteen also report `Classical.choice`.

From the project directory run

```sh
python3 -B Certificates/ch06_switches.py
cd Lean
lean -DwarningAsError=true Checked/Switches.lean
```

SHA-256 of `Checked/Switches.lean` is `94a87d269fe49f251c99dcd5200943490fdac43192d7e75246f348f344ffb6a4`.
