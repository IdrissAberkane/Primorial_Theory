# CH04 · Energy in a row of extensions

**12 December 2026.** [Redistribution.lean](Checked/Redistribution.lean) checks the finite algebra behind [Chapter 4](../Chapters/CH04.md), [CH01.LEM003](../Chapters/CH01.md) and [ARC §04](../Archive/S04.md). It works with unnormalised sums. For an interval of positive length $L$, divide the row energy by $L^2$ to recover the probability convention.

## Formal scope

The 24 theorems belong to `Primorial.Redistribution`. The finite sums take values in a commutative ring. The map $z\mapsto\bar z$ preserves zero, addition and multiplication. The code writes $N(z)=z\bar z$. A `Frame` has distinct column labels and assumes

$$
\sum_k K_{ki}\overline{K_{kj}}=c\,\mathbf1_{i=j}.
$$

The row list may repeat labels with their multiplicity. For $Tf(k)=\sum_i K_{ki}f(i)$ the proof expands a finite double sum, swaps the two sums and retains the diagonal. It gives

$$
\sum_k N(Tf(k))=c\sum_i N(f(i)).
$$

For the interval application take $c=r$, the radix. Put $L=rm+j$ with $0\le j<r$ and let $p(m)$ be the squared modulus of a length-$m$ fibre sum, with $p(0)=0$. If all such fibres agree in energy, their phases may differ. The exact action on the energy profile is

$$
(T_r p)(L)=r\big((r-j)p(m)+j p(m+1)\big).
$$

The code proves $T_r(T_s p)=T_{rs}p$ for every profile and all positive radices. The case where the longer fibre crosses a multiple of $s$ is included by allowing the endpoint $j=r$ in the auxiliary identity.

| Declarations | Verified statement |
|---|---|
| `total_cons`, `total_eq`, `total_zero`, `total_add`, `total_mul`, `mul_total`, `total_swap`, `total_append`, `total_constant`, `total_delta`, `bar_total` | Finite sums respect the ring operations, list decompositions, exchange of indices, diagonal selection and conjugation. |
| `one_column`, `parseval` | Pairing column $i$ with the transformed vector yields $c\overline{f(i)}$. Summing after multiplication by $f(i)$ gives the row formula. |
| `tensor_parseval` | For independent transforms in two coordinates the squared norms scale by the product of the column constants. |
| `two_lengths`, `complete`, `row_split` | The two fibre classes contribute their respective counts times their common energies, scaled by $c$. A complete row with common energy $p$ and $c=r$ has sum $r^2p$. |
| `split_at`, `full_blocks`, `product_split` | The profile formula holds at the carry boundary, gives $r^2p(m)$ at $L=rm$ and composes at product radix. |
| `length_identity`, `incomplete` | For $p(m)=m^2$, the numerator is exactly $L^2+j(r-j)$, both for prescribed lengths and for quotient and remainder. |
| `quarter`, `boundary_bound` | The integer inequalities $4j(r-j)\le r^2$ and $4(T_r p)(L)\le4L^2+r^2$ for $p(m)=m^2$ hold. |

The chapter supplies the geometric sum giving column orthogonality for complex exponentials, the progression phases and the triangle inequality $p(m)\le m^2$. The formal upper bound treats the resulting integer majorant. The normalized estimates require $L>0$. The algebra of `splitEnergy` also applies to $L=0$.

## Reproduction

From the project directory, run

```sh
cd Lean
lean -DwarningAsError=true Checked/Redistribution.lean
```

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Under `#print axioms`, `total_cons` and `bar_total` report only `propext`. The theorem `total_eq` reports `propext` and `Quot.sound`. The remaining 21 report `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/Redistribution.lean` is `e7f67c7443ff7ef94fc1c648e124af2ef542f8b4429dcacf0a3f961060b2ee51`.
