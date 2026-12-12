# CH04 · Twisted moments and collision energy

**12 December 2026.** [Chords.lean](Checked/Chords.lean) checks the pair counts and algebra used by [Chapter 4](../Chapters/CH04.md). The radix $R$ is written as `n` in the polynomial identities. The code clears all denominators.

## Pair counts

Given positions $0\le a,b<L$, fix the signed displacement $d=Rt-j$ for an integer $t$. Mapping $(a,b)$ to $v=\min(a,b)$ gives a bijection with the first $\max(0,L-|d|)$ nonnegative integers. The inverse sends $v$ to $(v+\max(d,0),v+\max(-d,0))$. In particular,

$$
\#\{(a,b):a-b+j=Rt\}=\max(0,L-|Rt-j|).
$$

For $L=R$ and $0\le j\le R$ the sole possible terms have $t=0,1$, with counts $R-j,j$. Thus the unnormalised complex moment has coordinates $(R-j+jx,jy)$ when $x+iy=\mathrm e_1(\theta)$. Dividing by $R$ gives the point at fraction $j/R$ along the chord from $1$ to $\mathrm e_1(\theta)$.

## Formal scope

The 13 theorems belong to `Primorial.Chords`. The polynomial identities work in a commutative ring. The bound also requires a linear order compatible with the ring operations. Set $x^2+y^2=1$ and $1-x=2s$. For the exponential this gives $s=\sin^2(\pi\theta)$.

| Declarations | Verified statement |
|---|---|
| `decode_encode`, `encode_decode`, `pair_count` | The two maps above are mutual inverses for all natural $R,L,j$ and integer $t$. |
| `complete_coefficients`, `no_other_twists` | At $L=R$, $0\le j\le R$, the two surviving coefficients are $R-j,j$ and all others vanish. |
| `moment_coordinates`, `chord_identity` | The two coefficients give the stated coordinates, with squared norm $C_j=R^2-4s j(R-j)$. |
| `telescope`, `weighted` | The difference of $g(j)=j(j-1)(3R-2j+1)$ at consecutive integers is $6j(R-j)$. Hence $6\sum_{j=0}^{R-1}j(R-j)=R(R^2-1)$. |
| `collision` | Summing the chord energies gives $3\sum_{j=0}^{R-1}C_j=3R^3-2R(R^2-1)s$. |
| `half_angle_range`, `cancel_positive`, `collision_bound` | The unit equation forces $0\le s\le1$. For $R>0$ and $R^3 E=\sum_j C_j$, the code derives $3R^2 E=3R^2-2(R^2-1)s$ and $R^2+2\le3R^2 E$. |

The chapter identifies $E$ with the sum of squared extension weights by Fourier orthogonality. This identification enters `collision_bound` as its last hypothesis. The [row identity](Redistribution.md) is verified separately. The specialisation to complex exponentials and the trigonometric half-angle formula are in the written argument.

## Reproduction

From the project directory, run

```sh
cd Lean
lean -DwarningAsError=true Checked/Chords.lean
```

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Under `#print axioms`, `no_other_twists` reports `propext` and `Quot.sound`. The remaining 12 theorems report `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/Chords.lean` is `cb3b24608647db5cfce979ff52b0fcf4ad4b8e72fdc22d7aa1738ac07806d431`.
