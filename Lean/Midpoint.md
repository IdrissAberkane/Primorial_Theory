# CH04 · The midpoint launch

**12 December 2026.** [Midpoint.lean](Checked/Midpoint.lean) checks seven theorems in `Primorial.Midpoint` for CH04.PROP004 in [Chapter 4](../Chapters/CH04.md). Coverage is partial.

Write $w_i=x_i+1$ for an A run and $w_i=x_i-1$ for a C run. In either case $3w_{i+1}=bw_i$, with $b=2$ or $4$ respectively. The midpoint input satisfies $V^{(3^k-1)/2}(1)+1=2(2^{3^k}+1)/3$. Its first nonzero ternary digit after adding one follows from the first theorem below.

| Declaration | Verified statement |
|---|---|
| `leading_unit` | For every $k\ge0$ there is an integer $a$ with $2^{3^k}+1=3^{k+1}(1+3a)$. |
| `a_step` | If $3y+1=2x$, then $3(y+1)=2(x+1)$ and $3(x-y)=x+1$. |
| `c_step` | If $3y+1=4x$, then $3(y-1)=4(x-1)$ and $3(y-x)=x-1$. |
| `pure_run` | Under the recurrence through step $n$, $3^n w_n=b^n w_0$. |
| `early_remainder` | For integers $H,w$, $3(1-(1+w)^2)+2(H-1)=2(H-(1+w)^3)+w^2(3+2w)$. |
| `c_fixed` | The sole integer C output from 1 is 1. |
| `example_27` | From $V^{13}(1)=89{,}478{,}485$, each of three A equations holds. Applying $V^{18},V^3,V^{23}$ to the respective outputs recovers the respective inputs modulo 27. |

The first five declarations use `propext`, `Classical.choice` and `Quot.sound`. The fixed point uses `propext` and `Quot.sound`. The numerical example uses no axioms. The conversion of general differences to rotations and the comparison between wheel precisions are proved in the manuscript.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the unit using bundled `Std`. Each declaration is followed in the file by an axiom report command. Run from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Midpoint.lean
```

SHA-256 of `Checked/Midpoint.lean` is `227380abffa6ba77e3f316a54f4a7d9cfc7ed1b66ce8b3c2d11aa18fdc2b610e`.
