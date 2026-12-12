# Two directions of refinement · Lean verification

[Square.lean](Checked/Square.lean) · Book I, chapter 1 · 12 December 2026

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked all 11 declarations in the namespace `Primorial.Square` with the bundled `Std` library. The source SHA-256 is `624ceab65102eb071bf7be9c4b0c769e015ecbf462c503daa3ffffbd25e0a60d`.

From the project directory, reproduce the individual check with the pinned toolchain installed locally.

```sh
cd Lean
lean -DwarningAsError=true Checked/Square.lean
```

## Boundary energy

For natural $L$ and positive $D$, put $B(D)=(L\bmod D)(D-L\bmod D)$. With $j=L\bmod Dr$, write $j=w+mD$ where $0\le w<D$. Put $z=D-w$ and $n=r-m-1$. Then $Dr-j=z+nD$, so

$$
B(Dr)=rB(D)+mz^2+nw^2+mnD^2.
$$

The formal proof expands this identity, then shows strict growth $B(Dr)>rB(D)$ for every $r\ge2$ when $Dr\nmid L$. Applying the inequality along both incoming edges of the square proves the sign and equality classification in integer arithmetic.

| Declaration | Verified statement |
|---|---|
| `split_identity` | Polynomial expansion for all four natural variables $w,z,m,n$. |
| `strict_growth` | The strict growth inequality for all positive $D$, all $r\ge2$ and every incomplete block. |
| `zero_on_blocks` | Divisibility implies $B(D)=0$. |
| `mixed_sign` | For $Q>0$ and $r,s\ge2$, the signed integer $B(Qrs)+B(Q)-B(Qr)-B(Qs)$ is nonnegative. It is zero exactly when $Qrs\mid L$. The arithmetic statement also allows overlapping factors. |
| `mixed_3_2_3_7` | At $L=7$, the four values for $3,6,9,18$ are $2,5,14,77$, giving $60$. |

## Integer condition for entropy equality

A balanced count vector of total $N$ in $k$ cells uses $\lfloor N/k\rfloor$ and, precisely when $k\nmid N$, the next integer. The predicate `occurs` encodes these possible counts. For an independent table with $N>0$, the count at a row of size $a$ and column of size $b$ must equal $ab/N$. The predicate `passes` asks whether $N\mid ab$ for every pair of possible marginal counts. Empty tables pass by convention.

| Declaration | Verified statement |
|---|---|
| `interior_count` | For $N,k\ge2$ some possible count lies strictly between $0$ and $N$. |
| `uniform_margin` | If $N\ge2$ and the table passes, the row count is uniform. Subtracting $ac$ from $(a+1)c$ for an interior column count $c$ would force $N\mid c$. |
| `pass_iff` | For coprime $r,s\ge2$, the test passes exactly when $N\le1$ or $rs\mid N$. |
| `square_test` | For $Q>0$ and coprime $r,s\ge2$, all possible parent counts of a balanced $L$-sample histogram modulo $Q$ pass exactly when $L\le Q$ or $Qrs\mid L$. |

Integrality alone cannot certify independence of an arbitrary table. In a unit-step interval the full child counts are also balanced, so the complete-block case has uniform joint counts. A singleton has deterministic labels. The manuscript supplies the passage from intervals to these counts and the identification with conditional mutual information.

## Character branches

`binary_branches` lists the inherited frequencies $0,2$ and the two restriction classes $\{0,2\},\{1,3\}$ modulo four. For all integer masses $a,b,c,d$, `binary_parseval` verifies

$$
(a+b+c+d)^2+(a-b+c-d)^2+2\big((a-c)^2+(b-d)^2\big)
=4(a^2+b^2+c^2+d^2).
$$

The identification of the summands with character energies, and the general relation between $B(D)$ and Fourier energy, are proved in the chapter.

## Compiler evidence

The two finite declarations `mixed_3_2_3_7` and `binary_branches` use no axioms. The declaration `zero_on_blocks` uses `propext`, and `interior_count` uses `propext` and `Quot.sound`. All other declarations report `propext`, `Classical.choice` and `Quot.sound`. Each declaration has a corresponding `#print axioms` command.
