# CH03 · Verification of the Diophantine atlas

[Checked unit](Checked/Atlas.lean) · [Chapter 3](../Chapters/CH03.md) · [Notation](../Foundations/NOTATION.md) · [Proof audit](../PROOF_AUDIT.md)

**12 December 2026.** Lean checked 16 theorems in `Primorial.Atlas`. The unit imports only `Std` from [Lean 4.36.0](lean-toolchain), compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. It uses no Mathlib or network access.

## What the words mean

A letter $a=(M,d,D)$ imposes $Dy=Mx-d$ over $\mathbb Z$. The word $a::w$ applies $a$ first and $w$ afterwards. The empty word acts as the identity. The predicate `runs` supplies an integer at every step. The condition `separated` asks that each $D$ be nonzero and coprime to the multiplier of the suffix strictly after that letter. This lets the proof recover the intermediate integers one by one from the last equation. In particular, cancellation of a denominator by a later multiplier can hide an illegal prefix.

For an aggregate $a$ write $N_a=M_a-d_a$. The root is $1$, so `rooted a u` means $D_a u=N_a$. For the odd-integer arithmetic of the chapter the common coordinate is $u=(n+1)/2$. The comparison uses $\Delta(a,b)=N_aD_b-N_bD_a$. The predicate `cylinder a u` allows any integer input to the aggregate. The condition is $M_a\mid D_a u+d_a$. These conventions specialize [ARC §11](../Archive/S11.md) and the affine laws of [CH01](../Chapters/CH01.md).

## Scope of the checks

The last column reports `#print axioms`. **P** stands for `propext`, **C** for `Classical.choice` and **Q** for `Quot.sound`.

| Theorem | Precise content | Axioms |
|---|---|---|
| `chain_sound` | Two satisfied letter equations imply the composite equation with coefficients $(M_bM_a,M_bd_a+D_ad_b,D_aD_b)$. | P, C, Q |
| `chain_split` | If $D_a\ne0$ and $\gcd(D_a,M_b)=1$, every integral solution of the composite equation admits an integer intermediate value. | P, C, Q |
| `word_sound` | Every integer execution of any finite word satisfies its aggregate equation. | P, C, Q |
| `word_iff` | For a separated word, the aggregate equation is equivalent to integer execution with the given endpoints. | P, C, Q |
| `hidden_half` | For $x\mapsto x/2$ followed by $x\mapsto 2x$, the aggregate accepts $1\to1$ while no integer intermediate exists. | P, Q |
| `rooted_iff` | The root equation agrees with the aggregate evaluated at $1$. | P |
| `determinant` | Given root equations with endpoints $u,v$, one has $\Delta(a,b)=D_aD_b(u-v)$. | P, C, Q |
| `same_endpoint` | With both denominators nonzero and both root equations satisfied, $\Delta=0$ is equivalent to $u=v$. | P, C, Q |
| `anchor` | Given an integral root witness for $a$ at $u$ and $D_a\ne0$, $\Delta(a,b)=0$ is equivalent to the root equation for $b$ at $u$. | P, C, Q |
| `rooted_family` | A finite list of separated words all run from $1$ to the chosen anchor endpoint exactly when every aggregate has zero determinant against that anchor. | P, C, Q |
| `cylinder_iff` | Cylinder membership is equivalent to the existence of some integer input satisfying the aggregate equation. | P, Q |
| `ancestry_class` | Given a cylinder member $r$ and $\gcd(M,D)=1$, the cylinder consists precisely of the $u$ with $M\mid u-r$. | P, C, Q |
| `bezout` | Euclidean recursion on natural $m,n$ gives integer $s,t$ with $\gcd(m,n)=ms+nt$. | P, C, Q |
| `pair_crt` | For integer moduli $m,n$, the classes of $r,s$ meet exactly when $\gcd(m,n)\mid r-s$. The proof constructs a common integer from Bézout coefficients. | P, C, Q |
| `ancestry_pair` | With a known member in each cylinder and coprime coefficients in each aggregate, the two cylinders meet precisely under the preceding gcd test with $m=M_a,n=M_b$. | P, C, Q |
| `modular_separation` | For two known rooted endpoints with nonzero denominators, $m\mid\Delta$ is equivalent to endpoint equality if $\lvert\Delta\rvert<\lvert m\rvert$. | P, C, Q |

The unit distinguishes two questions. Do two descriptions from $1$ end at the same integer? Can two descriptions from possibly different integers reach a common output? The latter can hold when the former fails. For example $x\mapsto2x$ and $x\mapsto3x$ both reach $6$ from suitable inputs, while their values at $1$ differ.

The CRT check covers two cylinders. The finite-family check concerns rooted words with a supplied anchor. Neither check supplies the extra carrier, positivity, branch or reduction conditions of a particular arithmetic. Dimension, action costs and numerical coverage lie outside this unit.

## Reproduction

From the project directory, check all units with

```sh
python3 -B Lean/check.py
```

For this unit alone, run the following from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Atlas.lean
shasum -a 256 Checked/Atlas.lean
```

Verified SHA-256 of `Checked/Atlas.lean`

`87de51b5c80fb8c05f1646193d1b3fbb184789248ad71c9c1ac86bc8ce332135`
