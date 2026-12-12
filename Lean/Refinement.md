# CH01 · Lean verification for one refinement

**12 December 2026.** [Refinement.lean](Checked/Refinement.lean) compiles with Lean 4.36.0 and its bundled `Std`. The 14 declarations in `Primorial.Refinement` verify finite identities from [CH01](../Chapters/CH01.md). The source questions are the fibre split in [ARC §06](../Archive/S06.md), the symmetry and boundary terms in [§09](../Archive/S09.md) and entropy in [§10](../Archive/S10.md).

## What the proof checks

For signed counts $x_j$ in a list of length $r$, put $N=\sum_j x_j$. Given parent resolution $D$ and population size $L$, write $C=DN-L$ and $C_j=Drx_j-L$. The main declaration `energy_split` proves

$$
\sum_j C_j^2=rC^2+D^2\sum_j(rx_j-N)^2.
$$

For positive $D,r$, dividing by $(Dr)^2$ gives the split of the squared count error into the inherited contribution $(N-L/D)^2/r$ and the new contribution $\sum_j(x_j-N/r)^2$. Only the integer identity above is formalized. The child counts can be uneven and may vanish.

| Declaration | Inputs and exact scope |
|---|---|
| `unique_child` | For natural $n$ and positive natural $D,r$, a unique $0\le j<r$ satisfies $[n]_{Dr}=[n]_D+jD$. No coprimality is needed. |
| `projected_count` | For any list of natural observations and natural $D,r,a$, reduction first modulo $Dr$ and then modulo $D$ preserves the count at $a$ obtained by direct reduction modulo $D$. Use positive moduli for residue spaces. |
| `signed_boundary` | For any $f\colon\mathbb N\to\mathbb Z$ and natural $L$, summing $f(t+1)-f(t)$ from $0$ to $L-1$ gives $f(L)-f(0)$. Choosing an indicator along a progression counts its signed endpoint difference. |
| `affine_sum`, `affine_squares` | Sum and sum of squares under $x\mapsto ax+b$ for all signed integer lists and integer $a,b$. |
| `charge_point`, `charge_sum` | $C_j=C+D(rx_j-N)$ and $\sum_j C_j=rC$. The factor $r$ comes from scaling each level by its own modulus. |
| `energy_split` | The displayed sum of squares, for all signed lists and integer $D,L$. |
| `defect_sum`, `symmetry_split` | For paired signed integers $(u_j,v_j)$ let $b_j=u_j-v_j$ and $B=\sum_j u_j-\sum_j v_j$. Then $\sum_j b_j=B$ and $r^2\sum_j b_j^2=rB^2+\sum_j(rb_j-B)^2$. Interpreting $B$ as the coarse symmetry defect requires compatibility of the fine symmetry with projection. |
| `interval_increment` | If $s$ child counts equal $m+1$ and $r-s$ equal $m$, the sum of $(rx_j-N)^2$ is $rs(r-s)$. Lean checks the polynomial identity for arbitrary integer $r,m,s$. The count interpretation uses $r>0$, $m\ge0$, $0\le s<r$ and the stated distribution. |
| `change_base`, `entropy_split` | For natural counts and every formal integer coefficient table, the information sum decomposes through any intermediate size and in particular through the parent size. See below. |
| `interval_fibres` | Direct reduction of $0,1,2,3,4$ modulo 4 in parent order gives $(2,1)$ for residues $(0,2)$ and $(1,1)$ for $(1,3)$. The corresponding squared charge sums are 10 and 2. |

### How the entropy check works

Define $I_f(W,x)=\sum_j x_j(f(W)-f(x_j))$ for any $f\colon\mathbb N\to\mathbb Z$. Lean proves

$$
I_f(W,x)=N(f(W)-f(N))+I_f(N,x).
$$

Take $f$ to be the indicator of each positive integer $k$ in turn. This checks every coefficient of $\log k$ in the count form of Shannon’s chain rule. Multiplying those identities by $\log k$ and summing the finitely many relevant terms gives the logarithmic identity, with zero counts contributing zero. For probabilities, sum over all parents and divide by $W>0$. These real-valued steps, the entropy inequalities, Fourier analysis and the general arithmetic interpretation belong to the written proofs.

## Reproduction and integrity

Run from the project directory with the [pinned compiler](lean-toolchain) installed.

```sh
python3 Lean/check.py
```

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Compilation passed with warnings treated as errors. Each declaration has a `#print axioms` report. The finite example reports no axioms. The projection count, signed boundary and defect sum report `propext` and `Quot.sound`. The other declarations also report `Classical.choice`. No holes or additional axioms appear.

| File | SHA-256 |
|---|---|
| `Lean/Checked/Refinement.lean` | `efba4aadaaea5177edd4ea46a04a8f2ca5cbc24fd7fbd8f6dc72960533eb2e7a` |
| `Lean/check.py` | `bac0d59c3eafbfaf64b8eb70d9e279f237ae88a9d4b006409e2800550a879657` |
| `Lean/lean-toolchain` | `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` |
