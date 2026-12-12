# CH06 · Character products and independent directions

**12 December 2026.** [PhaseBoxes.lean](Checked/PhaseBoxes.lean) checks 31 theorems for [Chapter 6](../Chapters/CH06.md). The [companion certificate](../Certificates/ch06_boxes.py) uses integer polynomial remainders for roots of unity and integer recurrences for the actual launches.

## Formal scope

A list of axes contains one list of choices per axis. The function `box` enumerates the Cartesian product by adding each choice to each accumulated base point. Repeated endpoints retain every address. The empty family gives the base point alone. An empty axis gives zero observations.

The sum `wave` is unnormalized. For a character $\chi$ with $\chi(x+y)=\chi(x)\chi(y)$, the sum on a box with initial point $a$ is

$$
 \chi(a)\prod_j\sum_{u\in U_j}\chi(u).
$$

The formal proof works with an additive domain and a commutative ring of values, using the supplied character identity. One may take $\chi(x,H)=\mathrm e_Q(kx)\exp(-tH)$ on displacements and additive height increments. The analytic passage from exponentials to physical weights is separate.

| Declarations | Scope |
|---|---|
| `box_size`, `wave_append`, `distribute`, `tensor` | Counts and sums with every parameter address retained. |
| `split_product`, `joint`, `zero_axis`, `zero_iff_axis` | Exact multiplication across separate lists of axes. One zero factor suffices. Necessity uses a nonzero initial value and absence of zero divisors. |
| `line`, `geometric`, `trivial_phase`, `geometric_zero` | The geometric sum on a progression, including the trivial ratio. The zero criterion requires the length to have nonzero image in the ring and no zero divisors. |
| `consecutive`, `two_radices`, `mixed_radix` | Adjacent intervals add with their translation phases. A positional ladder with successive radices $r_j$ equals the geometric sum of length $\prod_jr_j$. |
| `turn_plus`, `turn_comp`, `turn_energy`, `sum3_append` | Integer arithmetic with pairs $(a,b)$ representing $a+b\omega$ for $\omega^2+\omega+1=0$. Multiplying by $\omega$ takes $(a,b)$ to $(-b,a-b)$. |
| `binary_step`, `binary_size`, `translate`, `ternary_energy`, `two_bits` | The unnormalized sum has squared modulus $4^s$ for $s$ shifts divisible by three. Dividing by $4^m$ gives $4^{s-m}$ for $m$ switches. |
| `mod30` | For $i<2$, $j<3$, $k<5$ with nonnegative digits the inverse to $15i+10j+6k$ modulo 30 is reduction modulo 2, 3 and 5. |
| `adjacent`, `odd_power`, `strip_twos`, `inverse_twos`, `pair_injective`, `pair_surjective` | The two [PFM L18](../Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L18) words on $7+18s$ have exact divisions and outputs $49+128s$ and $51+128s$. The coordinates $24+64s+i$ give every residue modulo $2\cdot3^r$ once as $s$ ranges modulo $3^r$ and $i$ ranges over 0 and 1. |

For the ternary example, independent shifts of 1 and 2 give four points $0,1,2,3$ with character sum one. Forcing both decisions to use the same bit gives $0,3$ with sum two. The normalized moduli are $1/4$ and $1$. Thus the linear factors refer to independent choices. The pair norm used by the code is $a^2-ab+b^2$.

The rooted example uses $V^{6+9j}(1)=7+18s_j$. The general launch permutation uses the complete clock of CH01.LEM005. The Lean file proves the address bijection and the arithmetic of the two words. The certificate independently checks both the launch permutation and the paired outputs for $0\le r\le8$.

## Reproduction

The installed Lean 4.36.0 compiler, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, used only its bundled `Std`. All checks passed with warnings treated as errors. Each theorem has a `#print axioms` command. The declarations `trivial_phase` and `two_bits` need no axioms. The declarations `box_size` and `binary_step` use only `propext`. The declarations `turn_plus`, `sum3_append`, `binary_size` and `odd_power` use `propext` and `Quot.sound`. The other declarations also use `Classical.choice`.

```sh
python3 -B Certificates/ch06_boxes.py
cd Lean
lean -DwarningAsError=true Checked/PhaseBoxes.lean
```

SHA-256 of `Checked/PhaseBoxes.lean` is `f35ddc7e06c9be0015c5eff58c53e51a4cbae9f4e497dfe002d87a2d700e9afd`.

The certificate compares 15,477 direct, factorized and two-block evaluations with 37,587 local factors, including 1,162 zero products and 7,370 evaluations with nonconstant exponential weights. It checks 12,665 geometric sums on 85 radix lists, 9,840 ternary energies and 9,841 rooted pairs. The finite computations use exact integers, including for the damped tests after a common denominator has been cleared.
