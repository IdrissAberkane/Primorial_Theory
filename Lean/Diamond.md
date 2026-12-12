# CH02 · The mirror diamond and disjoint Legendre histograms

[Checked unit](Checked/Diamond.lean) · [Chapter 2](../Chapters/CH02.md) · [ARC §03](../Archive/S03.md) · [Finite checks](../Certificates/ch02_mirrors.py)

**12 December 2026.** The 22 declarations of `Primorial.Diamond` check the integer correspondence and the exact criterion for a partial midpoint mirror to lose every observation. Let $Q,R,L$ be positive integers. Reflect the $Q$ coordinate and keep the $R$ coordinate fixed. For coprime $Q,R$ the Chinese remainder theorem identifies these two coordinates with a single residue modulo $QR$. The integer tests below also make sense without coprimality.

## The correspondence

A hit is a pair $0\le x,y<L$ for which $Q\mid x+y-(L-1)$ and $R\mid y-x$. Its signed coordinates $m,n$ satisfy

$$
Qm=x+y-(L-1),\qquad Rn=y-x.
$$

The allowed coordinates form the diamond
$$
\lvert Qm\rvert+\lvert Rn\rvert\le L-1,\qquad
Qm+Rn\equiv L-1\pmod 2.
$$

The inverse sends $(m,n)$ to $\big((L-1+Qm-Rn)/2,(L-1+Qm+Rn)/2\big)$. The parity test makes both divisions exact. When $L$ is odd, the origin supplies a match. When $L$ is even, a match exists precisely when at least one of the two factors is odd and strictly less than $L$. A single unit step on that axis suffices.

| Declarations | Scope |
|---|---|
| `encoded_products`, `encode_inside` | Recover both signed products and check the radius and parity. |
| `decode_encode` | A hit round-trips through the diamond. |
| `decoded_products`, `decode_hit` | The inverse has the specified products and belongs to the interval. |
| `encode_decode` | Every point of the diamond round-trips for positive factors. |
| `pair_iff_diamond` | An admissible pair exists exactly when the diamond contains a point. |
| `small_even` | If the given factor is even or at least $L$, its multiples of magnitude at most $L-1$ are even. |
| `no_pair_iff`, `odd_even_iff` | Full emptiness criterion, then the specialization to odd $Q$, even $R$ and even $L$. |

## The actual window

For every integer $p\ge2$ the window $(p,p^2]$ has even length $L=p^2-p$. Its midpoint mirror has parameter $p^2+p+1$. The formal histogram uses the list of original addresses $([y]_Q,[y]_R)$ and the list of reflected addresses $([p^2+p+1-x]_Q,[x]_R)$ of all observations. The function `common` sums the smaller of the two counts in each distinct original cell. Omitted cells have original count zero.

| Declarations | Scope |
|---|---|
| `legendre_shift`, `legendre_length` | Translate to indices starting at zero and prove that the window has positive even length. |
| `legendre_iff`, `legendre_odd_even` | Determine precisely when the original window has no matching pair. |
| `shared_zero_iff`, `overlap_zero_iff` | A zero sum of overlap counts is equivalent to disjoint support, first on the listed cells and then on the original support. |
| `shared_gap` | On a common list of cells, twice the overlap plus the sum of absolute count differences equals the combined mass. |
| `mem_window`, `address_match` | Check exact numerical membership and both congruences for equality of addresses. |
| `common_zero_iff` | Vanishing common mass is equivalent to absence of a hit in the numerical window. |
| `legendre_disjoint`, `legendre_disjoint_odd_even` | Common mass vanishes exactly when every odd member of $\{Q,R\}$ is at least $p^2-p$. When $Q$ alone is odd, this reduces to $Q\ge p^2-p$. |

With unit counting, both histograms have total $L$. Summing the gap identity over the entire support and dividing by $2L$ yields $\mathrm{TV}=1-\mathrm{common}/L$. This probability normalization and the CRT interpretation are written steps. The unit checks integer overlap and its exact zero set. It makes no primality or asymptotic assumption about $p$.

## Reproduction and integrity

From the project directory, with Lean 4.36.0 installed, run

```sh
cd Lean
lean -DwarningAsError=true Checked/Diamond.lean
```

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. All 22 declarations compiled with warnings treated as errors. Each has a `#print axioms` command. The first declaration, `encoded_products`, reports `propext`. The four declarations `decode_encode`, `small_even`, `legendre_shift` and `address_match` report `propext` and `Quot.sound`. The other 17 report those two plus `Classical.choice`.

SHA-256 of `Checked/Diamond.lean` is `e96874c33cbbc2cb573af14939d86d36c5370bdc9f5bd1bd4d06c22d18a6d4fb`.
