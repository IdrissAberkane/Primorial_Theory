# CH01 · The AC launch clock

**12 December 2026.** [Clock.lean](Checked/Clock.lean) checks the positive integer orbit in the [shared coordinate](../Foundations/NOTATION.md) $u=(x+1)/2$. The word $AC$ acts chronologically, first $A$ then $C$.

$$
u_0=1,\qquad u_{t+1}=4u_t-1,\qquad
A(u)=2u/3,\qquad C(v)=(4v-1)/3.
$$

For every natural $t$, both steps of $AC$ are legal on $u_t$ exactly when $t\equiv7\pmod9$. For every natural $j$, the output $C(A(u_{7+9j}))$ has residue $j+1$ modulo 3. Thus three consecutive legal launches visit all trits. The initial cycle is

| $t$ | $u_t\bmod 27$ | $C(A(u_t))\bmod 3$ |
|---:|---:|---:|
| 7 | 15 | 1 |
| 16 | 6 | 2 |
| 25 | 24 | 0 |

## Formal scope

The ten declarations below belong to `Primorial.Clock`.

| Declaration | Verified statement |
|---|---|
| `positive` | $u_t>0$ for every natural $t$. |
| `ac_cylinder` | For any natural $u$, $u\equiv0\pmod3$ and $2u/3\equiv1\pmod3$ together are equivalent to $u\equiv6\pmod9$. |
| `ac_formula` | On that cylinder, $9C(A(u))=8u-3$. The code interprets divisions as natural-number quotients and requires both legality checks for the formula. |
| `cycle_27` | The first 27 residues are distinct and $u_{27}\equiv1\pmod{27}$. |
| `period_27`, `reduce_time` | $u_{t+27}\equiv u_t\equiv u_{t\bmod27}\pmod{27}$ for all natural $t$. |
| `launch_times` | Every and only the times $t\equiv7\pmod9$ give legal $AC$ launches from the specified root. |
| `first_launches` | Direct evaluation gives the three input and output residues in the table. |
| `daughter_trit` | The output law $(j+1)\bmod3$ holds for every natural $j$ by time reduction, the launch condition and the affine formula. |
| `adjacent_sum` | For the separate recurrence $f_0=f_1=1$, $f_{n+2}=f_{n+1}+2f_n$, induction gives $f_{n+1}+f_n=2^{n+1}$ for every natural $n$. |

The clock proof treats this root, this word and the indicated precisions. The recurrence declaration starts with the recurrence as a definition. Its interpretation as an address count belongs to [Chapter 1](../Chapters/CH01.md).

## Reproduction

From the project directory, with Lean 4.36.0 installed, run

```sh
cd Lean
lean -DwarningAsError=true Checked/Clock.lean
```

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Under `#print axioms`, `cycle_27` and `first_launches` report no axioms. The other eight declarations report `propext` and `Quot.sound`. Three of these also report `Classical.choice`, namely `ac_cylinder`, `launch_times` and `daughter_trit`. No holes or additional axioms appear.

SHA-256 of `Checked/Clock.lean` is `9234f34bcbfdd2f9426c13eef19960426524eacb68a65a26c8473e77b0c027fc`.
