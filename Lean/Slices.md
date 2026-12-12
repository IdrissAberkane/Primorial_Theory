# CH04 · Exact numerical slices and ternary cylinders

**12 December 2026.** [Slices.lean](Checked/Slices.lean) checks 19 theorems in `Primorial.Slices` for [Chapter 4](../Chapters/CH04.md). It sharpens the period bound in [GEN P28](../Sources/ACV_General_Primorial_Theory_2026-12-11.html#P28) under explicit trace and isometry hypotheses.

## The occupied index class

Let $M>0$ be coprime to 6. Write $z=3x+1$, $s=3^k$ and suppose the sequence has residues

$$
Y_j\equiv c+uz4^{sj}\pmod M,\qquad \gcd(M,u)=1 .
$$

Subtracting the terms at $j+n$ and $j$ leaves $u4^{sj}z(4^{sn}-1)$. The first two factors are units, while $z$ may lose part of the modulus. Put

$$
M_*=\frac{M}{\gcd(M,z)},\qquad \tau=\operatorname{ord}_{M_*}(4),
\qquad T=\frac{\tau}{\gcd(\tau,s)} .
$$

At $M_*=1$ set $\tau=1$. The formal proof checks that $Y_i\equiv Y_j\bmod M$ holds exactly when $i\equiv j\bmod T$. Hence every occupied residue selects one entire index class. The result also follows directly from the cleared congruence

$$
B+3^{k+1}Y_j\equiv C+2^e4^{t_0}(3x+1)4^{3^k j}\pmod M.
$$

The two offsets can absorb a correction of either sign. This second route avoids constructing any modular inverse. The supplied congruence must hold for every $j$.

## What survives on a slice

For $Q>0$ assume that, for every $q\mid Q$, equality of two output residues modulo $q$ is equivalent to equality of their indices modulo $q$. For $Q=3^a$ this tests the ternary precisions up to $a$.

Fix a starting point $j_0$ and take $j=j_0+Tn$. Put $g=\gcd(Q,T)$ and $K=Q/g$. The output modulo $Q$ has exact period $K$ in $n$. Every value has residue $Y_{j_0}\bmod g$. Dividing the least nonnegative residues by $g$ gives $K$ distinct quotients in $K$ possible slots. A finite injection argument proves that each slot occurs once. Thus a period contains every residue in the indicated cylinder exactly once.

For $M=109$ and $x=1$ the order is 18. At $Q=27$ the arithmetic is

| Horizontal depth $k$ | Index period $T$ | Fixed modulus $g$ | Slice period $K$ |
|---|---|---|---|
| 0 | 18 | 9 | 3 |
| 1 | 6 | 3 | 9 |
| 2 | 2 | 1 | 27 |

At $x=145$ we instead have $3x+1=436=4\cdot109$. The same external modulus then sees a constant residue at every depth.

The unit proves these implications for natural-valued sequences under the specified hypotheses. Deriving the cleared congruence from a legal ACV suffix, establishing its ternary isometry, and bounding discrepancies in incomplete periods belong to the chapter arguments.

## Formal scope and axioms

The symbols **P**, **C** and **Q** in the axiom column denote `propext`, `Classical.choice` and `Quot.sound`. Write $\operatorname{cut}(m,z)=m/\gcd(m,z)$.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `cut_pos` | For $m>0$ the reduced modulus is positive. | P, Q |
| `cut_dvd` | For $m>0$, $m\mid zn$ exactly when $\operatorname{cut}(m,z)\mid n$. | P, Q |
| `shift` | Adding $n$ preserves a residue modulo $m$ exactly when $m\mid n$. | P, Q |
| `collisions` | A return law at every start gives the complete pairwise collision test. | P, Q |
| `progression` | On $j_0+Ti$, equality modulo $m>0$ is equality of $i$ modulo $\operatorname{cut}(m,T)$. | P, Q |
| `trivial_order` | The return criterion for 4 holds at modulus 1 with period 1. | P |
| `trace_shift` | Under the trace assumption with unit $u$ and 4, every shift $n$ returns exactly when $\operatorname{cut}(\tau,s)\mid n$. | P, C, Q |
| `trace_classes` | Equal output residues under that assumption are exactly the pairs of indices in one class modulo $\operatorname{cut}(\tau,s)$. | P, C, Q |
| `acv_slice` | The collision test holds for $s=3^k$, $z=3x+1$ and $M$ coprime to 6. | P, C, Q |
| `cleared_acv` | The displayed cleared congruence suffices for the same collision test. | P, C, Q |
| `slice_period` | Under the isometry hypothesis the progression has the exact collision law modulo $K$. | P, Q |
| `slice_residue` | All resulting residues belong to the class of $Y_{j_0}$ modulo $g$. | P, Q |
| `finite_onto` | An injective self-map of `Fin K` hits every slot. | P, C, Q |
| `quotient_inj` | Equal quotient and remainder determine equal integers. | P |
| `slice_cylinder` | For each $y<Q$ in the cylinder there is precisely one index in `Fin K` with output residue $y$. | P, C, Q |
| `four_109` | For every $n$, $109\mid4^n-1$ exactly when $18\mid n$. | P, Q |
| `root_109` | The trace from $x=1$ has index classes modulo $\operatorname{cut}(18,3^k)$. | P, C, Q |
| `periods_109` | The three index periods and three slice periods in the table are exact reductions. | None |
| `constant_109` | At $x=145$ all indices in the assumed trace give the same residue modulo 109. | P, C, Q |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using only bundled `Std`. Warnings were treated as errors and every theorem was inspected using `#print axioms`. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Slices.lean
```

SHA-256 of `Checked/Slices.lean` is `30335357e8fb15688121ab505adbadc2cdfcc5b52cb5c5e5ee05ef4d414389f1`.
