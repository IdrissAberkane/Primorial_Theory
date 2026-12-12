# CH04 · Verification of affine rotations and digit lifts

[Checked unit](Checked/Spiral.lean) · [Chapter 4](../Chapters/CH04.md) · [Notation](../Foundations/NOTATION.md) · [Proof audit](../PROOF_AUDIT.md)

**12 December 2026.** Lean checked 27 theorems in `Primorial.Spiral`. The unit imports only `Std` from [Lean 4.36.0](lean-toolchain), compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. It uses no Mathlib or network access.

## What the checks mean

Write $F(x)=ax+b$ with integer coefficients, $[x]_m=x\bmod m$, and $\sigma_m(x)$ for the unique representative in $(-m/2,m/2]$. Thus the half-turn for an even modulus is positive. For $m>0$ the carry $C_m(F,x)=\lfloor F(x)/m\rfloor$ includes the whole integer quotient, even for a negative input or slope. The terms follow [ARC §04](../Archive/S04.md).

The new digit over $x$ is $i$ in the lift $x+mi$. Its image digit is $[C_m(F,x)+ai]_q$. For example, take $F(x)=13x$, $m=q=3$, $x=2$. Then $26=2+3\cdot8$. The lifted inputs $2,5,8$ yield residues $8,2,5$ modulo $9$ and hence image digits $2,0,1$. The old residue stays at $2$. The offset of the new digit comes from the quotient $8$.

## Scope of the checks

Here `isUnit m a` means $\gcd(\lvert m\rvert,\lvert a\rvert)=1$. Moduli and radices are positive in the manuscript. A period of one and precision $k=0$ are allowed. The last column reports `#print axioms`. **P** stands for `propext`, **C** for `Classical.choice` and **Q** for `Quot.sound`.

| Theorem | Precise content | Axioms |
|---|---|---|
| `centred_residue` | $\sigma_m(x)$ and $x$ have the same remainder. | P, Q |
| `centred_bounds` | For $m>0$, $-m<2\sigma_m(x)\le m$. | P, C, Q |
| `centred_unique` | Any representative satisfying these two bounds equals $\sigma_m(x)$. | P, C, Q |
| `centred_refine` | If $m\mid n$, centring first at $n$ and then at $m$ agrees with centring directly at $m$. | P, Q |
| `centred_add` | Centring each operand before addition preserves the centred result. | P, Q |
| `centred_mul` | Centring each factor before multiplication preserves the centred result. | P, Q |
| `power_unit` | A unit modulo $q$ is a unit modulo every $q^k$. | P, Q |
| `composite_unit` | Multiplication of two units preserves the unit condition. | P, Q |
| `compose` | For $G(y)=cy+d$, the composite $G\circ F$ has slope $ca$ and offset $cb+d$. | P, C, Q |
| `bezout` | Euclidean recursion on natural $m,n$ gives integer coefficients for $\gcd(m,n)$. | P, C, Q |
| `inverse_coefficients` | For signed integers with the unit condition there are $s,t$ with $as+mt=1$. | P, C, Q |
| `affine_inverse` | One $s$ gives the two-sided inverse $y\mapsto s(y-b)$ modulo $m$. | P, C, Q |
| `preserve` | Any integer affine map preserves congruence modulo $m$. | P, C, Q |
| `reflect_iff` | For a unit slope, $m\mid F(x)-F(y)$ iff $m\mid x-y$. | P, C, Q |
| `residue_iff` | The same equivalence expressed as equality of remainders. | P, C, Q |
| `rotation_period` | A unit step $a$ returns to $x$ after $t$ steps exactly when $m\mid t$. | P, C, Q |
| `orbit` | For $m>0$ and unit slope, each target residue occurs at a unique $i$ with $0\le i<m$. | P, C, Q |
| `isometry` | A unit slope modulo $q$ preserves and reflects divisibility of differences by $q^k$ for every natural $k$. | P, C, Q |
| `exact_shell` | Divisibility at level $k$ together with failure at level $k+1$ holds for the images iff it holds for the inputs. | P, C, Q |
| `split_output` | $F(x+mi)=[F(x)]_m+m(C_m(F,x)+ai)$ as an integer equality. | P, C, Q |
| `carry_lift` | For $m\ne0$, $C_m(F,x+mi)=C_m(F,x)+ai$. | P, C, Q |
| `child` | For positive $m,q$, the residue modulo $mq$ is $[F(x)]_m+m[C_m(F,x)+ai]_q$. | P, C, Q |
| `digit_permutation` | With $m\ne0$, $q>0$ and $\gcd(a,q)=1$, every output digit is attained exactly once for $0\le i<q$. | P, C, Q |
| `carry_compose` | For $m\ne0$, $C_m(G\circ F,x)=C_m(G,[F(x)]_m)+cC_m(F,x)$. | P, C, Q |
| `thirteen_layers` | At $3,5,7,11$ the centred residues of $13$ are $(1,-2,-1,2)$. At their squares they are $(4,-12,13,13)$. At $2$ the tie is $+1$. | None |
| `thirteen_stable` | All moduli $m\ge26$ give $\sigma_m(13)=13$. | P, C, Q |
| `thirteen_isometry` | At every power of $3,5,7,11$, slope $13$ with any integer translation preserves and reflects congruence. | P, C, Q |

For a prime $q$, `exact_shell` describes finite $q$-adic valuations. The all-level statement `isometry` also covers equal inputs. No completed metric space is constructed. The check of a digit permutation does not compute its sign, establish quadratic reciprocity or estimate Fourier energy.

## Reproduction

From the project directory, check all units with

```sh
python3 -B Lean/check.py
```

For this unit alone, run the following from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Spiral.lean
shasum -a 256 Checked/Spiral.lean
```

Verified SHA-256 of `Checked/Spiral.lean`

`e0ae83e5dcf655a09aacdac4dcb3111f42c7b5cc8cbfc04a4f6177f80aa68e49`
