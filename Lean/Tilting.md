# CH06 · Exponential tilting and the physical exchange cube

**12 December 2026.** [Tilting.lean](Checked/Tilting.lean) checks 28 theorems for [Chapter 6](../Chapters/CH06.md). The [companion certificate](../Certificates/ch06_tilting.py) compares the finite inequalities with direct sums. The Lean namespace is `Primorial.Tilting`.

## One alphabet

For phases $z_i$ of modulus one and offsets $0\le u_i\le U$, write $r_i=\exp(-tu_i)$, $p=\exp(-tU)$, $d=(1-p)/(1+p)$ and $y=tU$. The unweighted and tilted mean magnitudes are $c$ and $B$. The written argument supplies $0\le 2d\le y$ for $t\ge0$.

- `projection` and `arbitrary_odds` sum the comparisons of the two projections $1\pm x_i$. The projections $x_i$ lie between $-1$ and $1$, their unweighted mean is at most $c$, and their tilted mean is $B$. After cancellation of a positive mass, the conclusion is $p(1-c)(1+B)\le(1+c)(1-B)$. It includes the endpoints $B=1$ and $c=1$.
- `arbitrary_relax` deduces $B(1+cd)\le c+d$ and $2B\le 2c+(1-c^2)y$.
- `reflected_mass` and `reflected_deficit` use a permutation $\sigma$ of a list, $r_i r_{\sigma(i)}=p$, and a nonnegative kernel $k_{ij}$ preserved by simultaneous permutation. They prove
  $$
  2\sum_i r_i\le(1+p)N,\qquad
  p\sum_{i,j}k_{ij}\le\sum_{i,j}r_i r_j k_{ij}.
  $$
  Here $N$ counts list entries with multiplicity. In the application $k_{ij}=1-\Re(z_i\overline{z_j})$. Substituting these identities for the two deficits is part of the written proof.
- `reflected_ratio` converts the mass and deficit inequalities to $B^2\le c^2+(1-c^2)d^2$. The results `reflected_relax` and `zero_relax` give $8cB\le8c^2+(1-c^2)y^2$ and the separate bound $2B\le y$ when $c=0$.
- `binary_ratio` verifies exact equality for a pair of unit phases after clearing denominators. `ternary_chord` checks $1-r+r^2\le1$ and its normalized identity. `ternary_relax` gives $16B\le 8+3y^2$ for either primitive ternary phase.

## Combining the axes

`product_bound` multiplies the local nonnegative bounds. `moment_expansion` verifies a recursion for substituting moments into the polynomial
$$
 t^j\prod_i(c_i+a_i t^{q_i}).
$$
A term taking $a_i$ increases the index by $q_i$, allowing different powers on different axes. `moment_bound` checks monotonicity in every input moment for nonnegative coefficients. For the physical weight $Z^{-s}$ the written argument integrates the polynomial against a mixture of gamma densities. It gives the moment of degree $k$ as
$$
 (s)_k\,\frac{\sum_J Z_J^{-s-k}}{\sum_J Z_J^{-s}}
 \le (s)_k Z_0^{-k},\qquad (s)_k=s(s+1)\cdots(s+k-1).
$$
The empty product is one. The finite recursion uses ordered ring arithmetic. The exponential function, the choice of direction, the integral and its evaluation belong to the written proof.

## The first switched launch

Let $L$ count the X-letters from this launch through the end. `tail_gap` checks $9j\le 3^L$ for every $0\le j<L$. The reserved shift thus gives a geometric comparison for the launch corrections on this tail. `geometric_cap` proves the required finite geometric inequality. Write $b\ge16$ for the launch coordinate, $a$ for the sum of corrections after dividing out the common multiplier, $z=b-a$ for the baseline and $u\le a$ for the spread in the same units. The last two theorems give the following bounds.

| Theorem | Input | Consequence |
|---|---|---|
| `tail_margin` | $125a\le128$ | $117u\le8z$ |
| `tail_margin_sharp` | $524285a\le524288$ | $491517u\le32768z$ |

The input on $b$ excludes the loop at one. Both conclusions concern the chosen packet. Their application to ACV requires the ordering and reserve conditions proved in the chapter.

## Reproduction

Run from the project directory.

```sh
python3 -B Certificates/ch06_tilting.py
cd Lean
lean -DwarningAsError=true Checked/Tilting.lean
```

The exact checks cover 168,420 projected lists, 2,420 reflected ternary lists including 230 zero modes, 1,093 moment polynomials with 55,987 subset terms, and 762 ACV cubes with 11,532 addresses. Direct numerical comparisons at $s=9/8$ include 20 Laplace quadratures. For these the substitution $Z_0t=v^8$ removes the fractional power at zero. The script integrates on $[0,2]$ using the composite Simpson rule and 512 subdivisions. The tolerance $2\cdot10^{-12}$ is an empirical regression threshold. The analytic estimate does not depend on these comparisons.

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. The compiler passed with warnings treated as errors. Under `#print axioms`, `tail_gap` reports `propext` and `Quot.sound`. The other 27 report `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/Tilting.lean` is `be64fed2ea4c72eb4ce295972c69f697dda4329854366f20d2df27fb1b14d65c`.
