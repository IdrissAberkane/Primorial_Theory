# CH05 · Finite angular rows, bands and spin

**12 December 2026.** [CentralRows.lean](Checked/CentralRows.lean) checks 30 theorems in `Primorial.CentralRows` for [Chapter 5](../Chapters/CH05.md). The proofs use Lean 4.36.0 and its bundled `Std`. The CCT uses the moving prime spectrum of [ARC §07](../Archive/S07.md) with the odd-prime spin convention of [ARC §08](../Archive/S08.md).

## Counting both sides of a jump

Let a row have $K$ angles $x_i/Q$ for integers $0\le x_i<Q$ and $Q>0$. Any multiple of all denominators works. At the grid point $t/Q$ use both errors
$$
 B^-(t)=Q\,\#\{i:x_i<t\}-tK,\qquad
 B^+(t)=Q\,\#\{i:x_i\le t\}-tK .
$$
The second is a limit of half-open interval errors as the right endpoint decreases to $t/Q$ from above. Its count includes all copies of the point. In particular a zero contributes to $B^+(0)$.

The checked identity is
$$
 \sum_{t=0}^{Q-1}\big(B^-(t)+B^+(t)\big)=Q\big(QK-2\sum_i x_i\big).
$$
For each numerator $x$, the strict test succeeds $Q-1-x$ times and the weak one $Q-x$ times. Their total contribution after subtracting the linear part is $Q(Q-2x)$. Under the two bounds $|B^\pm(t)|\le B$, the left side has magnitude at most $2QB$. Thus for $K>0$ the mean differs from $1/2$ by at most $B/(QK)$. The code clears denominators. A bound on the angular discrepancy $\mathscr D$ supplies the hypotheses with $B=QK\mathscr D$, or with its integer part since both traces are integral.

For odd axes, choose $Q=2m$ and omit $x=m$, which cannot be the numerator of an odd-denominator half-turn. The signed sum is
$$
 \#\{0\le x<m\}+\#\{0<x<m\}-K.
$$
This gives zero spin at $x=0$. Each of the two counts has expected value $K/2$ in continuous angular measure. Bounds of $B$ in ordinary count units give a spin bound of $2B$. The checked form uses integral $B$ for the bound on each sector. One can retain half-integer precision by using the exact spin identity with the doubled sector errors. The relation between open and half-open sectors follows from the one-sided limits in the written argument.

## Bands, squares and powers

For a sector of width $w/d$ use $dN-wK$ with observed count $N$. The verified band estimate adds the two absolute prefix budgets. Appending $M$ arbitrary axes increases a cleared count budget by at most $dM$. The corresponding probability comparison uses the updated size $K+M$. At $n=q^2$ the appended prime phase is zero. It changes the denominator and leaves the sum of numerators unchanged. An odd zero contributes no spin.

Reducing $n\bmod q^{b+c}$ modulo $q^b$ recovers $n\bmod q^b$. On the circle this is the pullback by multiplication by $q^c$. The theorem `folded_errors` adds the count budgets for $P$ intervals of the same width when their union is disjoint. The geometric description of those intervals and validity of a common multiplier across the chosen sample must be supplied separately.

## Verified declarations and compiler record

The symbols P, C and Q in the last column denote `propext`, `Classical.choice` and `Quot.sound`. The four worked rows use explicit lists of axes. Prime enumeration is independently tested in [the exact certificate](../Certificates/ch05_rows.py). The formal unit does not establish the analytic bound for prime exponential sums.

| Theorems | Scope | Axioms |
|---|---|---|
| `Within.add`, `Within.sub`, `total_bound` | Addition, subtraction and summation of two-sided absolute budgets | P, C, Q |
| `total_add` | Linearity of the finite sum | P, Q |
| `sector` | Angular interval from two CDF errors | P, C, Q |
| `pair_partial`, `pair_total`, `trace_cons`, `trace_identity`, `mean_from_sectors` | Exact grid summation and the centrality bound | P, C, Q |
| `odd_no_half`, `spin_identity` | Exclusion of half-turns and the two counts giving signed spin | P, Q |
| `spin_from_sectors`, `spin_band` | Two half-sector errors and subtraction of spin prefixes | P, C, Q |
| `spins_append` | Spin of a concatenation | P |
| `err_add`, `band_from_prefixes`, `extra_axes` | Sector error under disjoint unions, differences and arbitrary additions | P, C, Q |
| `square_cut`, `square_update` | Equality at the square cutoff and the count correction from one zero | P, C, Q |
| `square_phase`, `square_spin` | Extra phase and its spin contribution | P |
| `power_pullback` | Nested remainders | P |
| `folded_errors` | Summed error for a disjoint family of equal widths | P, C, Q |
| `grid_exact`, `grid_range` | Common denominator and range of grid numerators | P |
| `row_49`, `row_209`, `row_1000`, `power_row_209` | Exact examples including both cutoffs at 49 and the powers 4, 8, 9 at 209 | None |

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Source SHA-256 `bb74a9828ca6dd38ed4917274c3a2795a3ecc514301178e1a800b986baa59f20`. Compilation passed with warnings treated as errors. Each theorem has a `#print axioms` command. From the project root run

```sh
cd Lean
lean -DwarningAsError=true Checked/CentralRows.lean
```
