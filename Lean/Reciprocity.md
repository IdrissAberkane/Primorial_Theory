# CH04 · The sign of multiplication on opposite pairs

**12 December 2026.** [Reciprocity.lean](Checked/Reciprocity.lean) checks 57 theorems in `Primorial.Reciprocity` for [Chapter 4](../Chapters/CH04.md). They formalize the reciprocal orientations in [ARC §04](../Archive/S04.md), with an extension to composite odd moduli and a floor identity for even as well as odd multipliers. The proofs use only Lean's bundled `Std`.

## What the sign counts

Let $q$ be odd, $h_q=\lfloor q/2\rfloor$ and $\gcd(q,r)=1$. For $1\le i\le h_q$, write $z_i=[ri]_q$. Take $u_i=\min(z_i,q-z_i)$ and $b_i=1$ if $z_i>h_q$, otherwise $b_i=0$. Define

$$
N_q(r)=\sum_{i=1}^{h_q} b_i,\qquad
\epsilon_q(r)=(-1)^{N_q(r)},\qquad
F_q(r)=\sum_{i=1}^{h_q}\left\lfloor\frac{ri}{q}\right\rfloor .
$$

These expressions correspond to `flips q r`, `sign q r` and `floors q r`. The formal variables are natural numbers. The signs are integers. The unit hypothesis ensures that multiplication takes each opposite pair to another such pair. The code proves that $(u_i)$ permutes $1,\ldots,h_q$.

Each negative representative replaces $u_i$ by $q-u_i$ and hence reverses the parity of that summand. Summing the division identities gives

$$
F_q(r)\equiv (r-1)\frac{q^2-1}{8}+N_q(r)\pmod2.
$$

For $q=5,r=2$, the two products are 2 and 4. The second crosses the halfway mark, so $N_5(2)=1$. Both floors vanish. The triangular correction is 3, making the right side even. Theorems `floor_parity_all` and `floor_sign` include precisely this correction. For odd $r$ the correction is even.

## Reciprocity and prime powers

For coprime odd $q,r$, each point in $1\le i\le h_q$, $1\le j\le h_r$ satisfies exactly one of $jq<ri$ and $ri<jq$. Counting the two parts gives

$$
F_q(r)+F_r(q)=h_qh_r,\qquad
\epsilon_q(r)\epsilon_r(q)=(-1)^{h_qh_r}.
$$

The sign is multiplicative in a unit multiplier. Using reciprocity twice also gives $\epsilon_{qs}(r)=\epsilon_q(r)\epsilon_s(r)$ for odd $q,s$ coprime to $r$. The two moduli can share factors. For even $r$ the proof first adds $qs$ to $r$, preserving both residue classes. In particular, `modulus_power` gives $\epsilon_{q^k}(r)=\epsilon_q(r)^k$ for every $k\ge0$. This sign uses **all** nonzero opposite pairs modulo $q^k$, including pairs divisible by $q$.

The supplementary laws give $\epsilon_q(-1)=(-1)^{h_q}$ and $\epsilon_q(2)=-1$ exactly when $q\bmod8$ is 3 or 5. The theorem `examples` checks the following entries by kernel computation.

| $q$ | $r$ | $\epsilon_q(r)$ |
|---:|---:|---:|
| 3 | 2 | $-1$ |
| 3 | 4 | $+1$ |
| 3 | 7 | $+1$ |
| 7 | 3 | $-1$ |
| 5 | 13 | $-1$ |
| 13 | 5 | $-1$ |
| 3 | 13 | $+1$ |
| 7 | 13 | $-1$ |
| 11 | 13 | $-1$ |

## Legendre interpretation

For an odd $q>1$, `FieldUnits q` explicitly requires that every integer $i$ with $0<i<q$ is coprime to $q$. This is the prime case. A proper nontrivial divisor would violate this condition. The Legendre proof uses this hypothesis for cancellation and for unique division in the nonzero residues.

Multiplying the signed pair identities and cancelling the product of representatives yields $r^{h_q}\equiv(-1)^{N_q(r)}\pmod q$. To determine the sign, the code pairs each nonzero residue $x$ with the unique $y$ satisfying $xy\equiv r\pmod q$. For $r=1$ the only fixed points are $1,-1$. Removing them and multiplying the remaining pairs proves Wilson's product congruence. If $r$ is a nonsquare there are no fixed points. Multiplication then gives $r^{h_q}\equiv-1\pmod q$, so the sign is $-1$. A unit square has sign $+1$ by multiplicativity. Thus `legendre` and `nonsquare_sign` identify the sign on units without assuming the Euler criterion, Wilson's theorem or a primitive root. No square test for composite moduli is asserted.

## Formal inventory

The final column records `#print axioms`. Here P denotes `propext`, C denotes `Classical.choice` and Q denotes `Quot.sound`.

| Theorem | Checked statement | Axioms |
|---|---|---|
| `mem_segment` | The summation list contains exactly the integers from 1 to $h$. | P, C, Q |
| `total_succ` | Enlarging the list adds the last term. | P |
| `total_congr` | Equality on the list implies equal sums. | P, Q |
| `total_parity` | Pointwise parity agreement implies equal parity of sums. | P, Q |
| `total_add` | Sums distribute over pointwise addition. | P, Q |
| `total_const` | The sum of $h$ copies of $k$ equals $hk$. | P |
| `transpose` | The two orders of rectangular summation agree. | P, Q |
| `cut` | The count of $j\le x$ in $1,\ldots,m$ is $\min(m,x)$. | P, Q |
| `nonzero` | A unit times a nonzero residue remains nonzero. | P, Q |
| `folded_mem` | The folded image lies in the positive half. | P, C, Q |
| `cancel_mod` | Equality after unit multiplication implies the required order bound. | P, Q |
| `folded_injective` | Folding after unit multiplication distinguishes positive representatives. | P, C, Q |
| `nodup_map_on` | Injection on a list preserves distinctness. | P, Q |
| `pairs_permute` | Folded multiplication permutes the whole half-list. | P, C, Q |
| `permute_total` | Summing a function over the folded images preserves its total. | P, C, Q |
| `odd_mul` | Multiplication by an odd number preserves parity. | P |
| `local_parity` | For odd multipliers the flip plus index agrees in parity with the quotient plus folded image. | P, Q |
| `floor_parity` | Odd unit multipliers have $F_q(r)\equiv N_q(r)\pmod2$. | P, C, Q |
| `floor_bound` | Each floor in the first half lies between 0 and $h_r$. | P, C, Q |
| `row_count` | Counting $jq\le ri$ in one row gives its floor. | P, C, Q |
| `opposite_cells` | Coprimality rules out equality on the diagonal. | P, Q |
| `rectangle` | The two floor sums add to $h_qh_r$. | P, C, Q |
| `power_parity` | Powers of $-1$ depend only on exponent parity. | P |
| `reciprocity` | The reciprocal sign product is $(-1)^{h_qh_r}$. | P, C, Q |
| `two_count` | The number of flips at 2 is $h_q-\lfloor q/4\rfloor$. | P, Q |
| `supplement_two` | The sign at 2 is negative in residues 3 and 5 modulo 8. | P, Q |
| `examples` | The nine signs displayed above. | None |
| `opposite` | Opposite nonzero residues have representatives summing to $q$. | P, Q |
| `flip_product` | The two successive flip indicators add modulo two. | P, Q |
| `multiplicative` | Signs multiply on composing unit multipliers. | P, C, Q |
| `supplement_minus` | The residue $q-1$ has sign $(-1)^{h_q}$. | P, Q |
| `half_product` | $h_{qs}\equiv h_q+h_s\pmod2$ for odd factors. | P, Q |
| `sign_square` | Each sign squares to 1. | P, Q |
| `swap` | Reciprocity solves for either sign. | P, C, Q |
| `modulus_odd` | Signs multiply across odd moduli for an odd unit. | P, C, Q |
| `sign_period` | Congruent multipliers have equal signs. | P, Q |
| `modulus_product` | The product-of-moduli law holds for every unit. | P, C, Q |
| `modulus_power` | The law extends to every power of an odd modulus. | P, C, Q |
| `negative_residue` | Multiplication by $q-1$ takes $i$ to $q-i$. | P, Q |
| `signed_pair` | Reintroducing the local sign reconstructs the residue. | P, Q |
| `signed_product` | Multiplication of signed residues works for any finite list. | P, Q |
| `product_unit` | A product of units is a unit. | P, Q |
| `euler_congruence` | When the positive half consists of units, $r^{h_q}\equiv(q-1)^{N_q(r)}\pmod q$. | P, C, Q |
| `mem_residues` | The residue list is $1,\ldots,q-1$. | P, C, Q |
| `solve_product` | A unit multiplier has a preimage for every nonzero residue. | P, C, Q |
| `cancel_residues` | Under the field hypothesis that preimage is unique. | P, C, Q |
| `paired_product` | A distinct list of $2n$ nonzero residues admitting distinct partners of common product $r$ has product $r^n$ modulo $q$. | P, C, Q |
| `triangle` | Twice the sum through $h$ is $h(h+1)$. | P, Q |
| `triangle_odd` | The sum through $h_q$ is $(q^2-1)/8$. | P, Q |
| `total_mul` | A constant factor can be taken out of the index sum. | P |
| `floor_parity_all` | The full parity formula holds for all unit multipliers. | P, C, Q |
| `square_one` | The only square roots of 1 in the nonzero list are $1,q-1$. | P, C, Q |
| `wilson` | The product of nonzero residues is $q-1$ modulo $q$. | P, C, Q |
| `nonsquare_euler` | A nonsquare representative has half-power $q-1$ modulo $q$. | P, C, Q |
| `nonsquare_sign` | A nonsquare unit has sign $-1$. | P, C, Q |
| `legendre` | A unit has sign $+1$ exactly when it is a square modulo the prime. | P, C, Q |
| `floor_sign` | The sign of the floor sum factors into the triangular correction and the Gauss sign. | P, C, Q |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, compiled the standalone unit with warnings treated as errors. Run from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Reciprocity.lean
```

SHA-256 of `Checked/Reciprocity.lean` is `7721b6095d779baeb4f06e6a276a225e6eb07998c7ff6a68e642ed7aca176c44`.
