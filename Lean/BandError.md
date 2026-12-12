# CH08 · Signed physical band errors

**12 December 2026.** [BandError.lean](Checked/BandError.lean) checks 16 theorems for [Chapter 8](../Chapters/CH08.md) in `Primorial.BandError`. Formal coverage is partial. The general periodicity of suffix counts, real-power inequalities and limiting argument are written proofs. The formal unit supplies exact cleared identities and finite bounds.

## What the factor calculation checks

Let $Z=3x+1$. Vertical motion multiplies $Z$ by four and an X move sends $Z$ to $h(Z-1)/3$ with $h=2$ or $4$. The relative correction to the weight at that move is $F=(1-1/Z)^{-s}$. For a list of factors $a_i/b_i\ge1$ with positive denominators, multiply the following identity by the product of all denominators.

$$
\prod_i F_i=1+\sum_i(F_i-1)\prod_{h<i}F_h .
$$

The result is the natural-number identity in `telescope`. The $i$th term in the cleared sum contains all earlier numerators, the difference $a_i-b_i$, and all later denominators. Theorems `append_num`, `append_den`, `split_extra` and `next_term` split the products and sum at any chosen prefix. The division-free identity is also the polynomial calculation used for real factors in the manuscript.

The theorem `acv` gives the X identity in $Z$. The inductive predicate `Reach` starts at $Z=4$ and permits the two X multipliers for any valid next $Z\ge4$. For $i$ previous X moves and $j$ previous V moves, `launch_bound` gives

$$
4^{j+1}\le 2^i Z.
$$

For a fixed $s\ge0$ put $m=\lceil s\rceil$. Monotonicity of powers gives $1\le F\le (Z/(Z-1))^m$. For a rational factor $a/b$ obeying these same inequalities, `power_gap`, `factor_gap` and `factor_upper` imply $Z(a-b)\le ma$ and $a\le2^m b$. Combining `product_upper` with `prefix_size` gives the cleared rational version of

$$
(F_{i+1}-1)\prod_{h=1}^i F_h
   \le \frac{2^i m\,2^{m(i+1)}}{4^{j+1}}.
$$

Hence each correction is small when many vertical moves have already occurred. For the weighted ACV calculation the real factors satisfy the same inequalities by the chapter proof.

`homothety` verifies the simultaneous cancellation of $n\mapsto n+2P$ and $v\mapsto v+P$ in the common weight. `equal_increments` identifies a preserved signed difference. `cycle` advances every term of a finite integer-weighted sum by the same period under its stated suffix hypotheses and cutoff. `trit_range` bounds the sum of the three absolute deviations from uniform by $4/3$ of the range, before normalization.

## Independent finite bands

The [certificate](../Certificates/ch08_banderror.py) starts at $V(1)=5$ and enumerates actual births with exactly $k$ X moves, retaining every possible terminal V run. At a prefix with $i$ X moves completed we allow up to $N+k-i$ bits. Indeed each legal X at $x>1$ leaves at least $x/2$ and V increases $x$. This includes every possible return to $x<2^N$. Each terminal V then raises binary length by two, adds one modulo three in $x$ and preserves the scaled mass. Independent enumeration in $u=(x+1)/2$ checks the full rows through $N$ for the first two depths and through 60 bits at depth three.

| $k$ | $N$ | Births | Prefix products | Endpoints | Tested period in bits | Bound on scaled change |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 120 | 39 | 39 | 1,200 | 18 | $1.40\cdot10^{-9}$ |
| 2 | 216 | 2,580 | 2,652 | 93,942 | 54 | $4.12\cdot10^{-9}$ |
| 3 | 376 | 330,736 | 338,800 | 15,750,777 | 162 | $3.22\cdot10^{-9}$ |

Every pairwise count difference repeats over the tested range $1\le n\le N-P$, where $P$ is the displayed period. The last column bounds the change in each scaled pairwise mass difference under $n\mapsto n+P$ for $24\le n\le N-P$ at $s=9/8$. To enclose each mass, compute

$$
b=\left\lfloor \left(\frac{2^{9n+8\cdot96}}{(3x+1)^9}\right)^{1/8}\right\rfloor
$$

using three successive integer square roots and check the eighth powers of $b$ and $b+1$. The sum of the endpoint counts in both bands bounds the total rounding error in units of $2^{-96}$. All comparisons use integers. The finite checks support the examples and do not supply a limiting argument.

[Figure 8.13](../Figures/Original/CH08-13.svg) plots $A-C$ for $24\le n\le131$ at depth two. In numerical residue order $0,1,2$ of $x$ the counts are $(16,14,17)$ at $n=41$ and $(84,82,85)$ at $n=95$. The signed difference equals three in both bands.

## Reproduction

Run in the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/BandError.lean)
python3 -B Certificates/ch08_banderror.py
python3 -B Tools/ch08_banderror.py
```

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using bundled Std with warnings treated as errors. Each of the 16 declarations has a `#print axioms` entry and uses a subset of `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/BandError.lean` is `e2eeae829fc5462fdeffb7e64e012393159ccaf09d7bea8eef6b4a2a8178a659`.
