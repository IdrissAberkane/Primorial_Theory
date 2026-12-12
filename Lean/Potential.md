# CH03 · A ternary potential for horizontal paths

**12 December 2026.** [Potential.lean](Checked/Potential.lean) checks the finite table, its lift to all admissible inputs and the resulting path estimates in [Chapter 3](../Chapters/CH03.md). This unit uses the original odd integer $x$. A step records an exponent $1\le e\le6$ and a successor $y$ satisfying

$$
2^e x=3y+1,\qquad 3\nmid y,\qquad 2e+h(y)\le5+h(x).
$$

The 81 entries of `heights` give $h(x)$ in order of $x\bmod81$ starting at zero. The test needs one more ternary digit because finding $y$ divides by 3. For each of the 162 units $r\bmod243$, the kernel checks that at least one exponent works. Replacing $r$ by $r+243q$ adds $81\cdot2^e q$ to $y$, so both heights and the successor's unit condition persist.

A step spends one horizontal letter. Odd $e$ starts with $A$, even $e$ with $C$. Then $\lfloor(e-1)/2\rfloor$ copies of $V$ follow. Thus a route of length $n$ contributes $n$ horizontal letters **after** the seed. The seed 5 is $V(1)$. The seed 31 has 38 earlier horizontal letters, checked separately in [Witnesses.md](Witnesses.md).

## Formal scope

The 19 theorems belong to `Primorial.Potential`. A seed $a>1$ must be odd and coprime to 3. Each `Route a es x` records the newest exponent first, so $n$ is the list length and $E$ its sum. Every such route satisfies

$$
2E+h(x)\le5n+h(a),\qquad
3^n x\le a\,2^E\le a\,2^{\lfloor(5n+h(a))/2\rfloor}.
$$

The unit proves existence at every finite length. It also proves that each valid endpoint remains eligible for a further step. The estimates apply to routes that obey the potential inequality. The proofs make no optimality claim about the table or exponent bound.

| Declarations | Verified statement |
|---|---|
| `parameters`, `finite_certificate`, `local_choice` | There are 81 heights with $h(5)=5$ and 162 tested residues. Each unit $r<243$ admits $e\in\{1,\ldots,6\}$ with $(2^e r-1)\bmod9\in\{3,6\}$ and the required budget. |
| `step_word` | The six exponents give a legal $A$ or $C$ followed by zero, one or two $V$ actions. The output is positive and odd. |
| `h_period`, `lift`, `step_exists` | The residue calculation lifts to every natural number prime to 3. |
| `endpoint_seed`, `route_exists` | Every prefix ends at an odd unit strictly above 1. Induction constructs a route of each prescribed length from any seed. |
| `route_budget`, `route_growth`, `route_bounds` | The potential telescopes. Multiplying $3y\le2^ex$ along the route gives the growth inequality. Natural division implements the floor. |
| `path_exists`, `budget`, `growth`, `path_bounds` | The seed $5$ gives $2E+h(x)\le5n+5$ and $3^nx\le5\cdot2^{\lfloor(5n+5)/2\rfloor}$. |
| `seed31`, `path31_exists`, `path31_bounds` | The seed $31$ has $h(31)=6$. Its continuations satisfy $2E+h(x)\le5n+6$ and $3^nx\le31\cdot2^E\le31\cdot2^{\lfloor(5n+6)/2\rfloor}$. |

## Reproduction

From the project directory, run

```sh
cd Lean
lean -DwarningAsError=true Checked/Potential.lean
```

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. The two finite checks use `by decide` with local resource limits. Each theorem has a `#print axioms` command.

| Dependencies | Theorems |
|---|---|
| `propext` | `parameters`, `finite_certificate`, `h_period`, `seed31` |
| `propext`, `Quot.sound` | `route_budget`, `route_growth`, `route_bounds`, `budget`, `growth`, `path_bounds`, `path31_bounds` |
| `propext`, `Classical.choice`, `Quot.sound` | `local_choice`, `step_word`, `lift`, `step_exists`, `endpoint_seed`, `route_exists`, `path_exists`, `path31_exists` |

SHA-256 of `Checked/Potential.lean` is `8a55119a104d843ef7d58adec10f115b3e5936ad4f6a1f344211c62ff1d4ad06`.
