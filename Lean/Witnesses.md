# CH03 · Two exact addresses in each arithmetic

**12 December 2026.** [Witnesses.lean](Checked/Witnesses.lean) checks the examples in [Chapter 3](../Chapters/CH03.md) and [ARC §11](../Archive/S11.md). It works in $u=(x+1)/2$ for both arithmetics. Lists are chronological. Recursion on the reversed list exposes the last edge while executing the earlier edges first.

The common ACV segment is

```text
VAVVAAAVCVCCCVAAAAVAAAAACACAAAVCAAACAACACCAAAA
```

This is the whole address of 31. Append $CA$ to reach 27. The final two steps take $u$ from 16 to 21 to 14, hence $x$ from 31 to 41 to 27.

| $x$ | SG word | SG actions | SG runs | ACV actions | $A,C,V$ counts | $X$ | $e$ | ACV runs | $X/V$ runs |
|---:|---|---:|---:|---:|---|---:|---:|---:|---:|
| 31 | SSSS | 4 | 1 | 46 | 27, 11, 8 | 38 | 65 | 25 | 14 |
| 27 | SSGS | 4 | 3 | 48 | 28, 12, 8 | 40 | 68 | 27 | 14 |

A run starts at the first letter or after a change of letter. For the last column, replace both $A$ and $C$ by $X$ before counting changes. The multiplier exponent is $e=\#A+2\#C+2\#V$.

## Formal scope

The unit contains 19 theorems under `Primorial.Witnesses`. A successful step requires a positive input and the appropriate residue. Removing $G(1)=1$ in SG and $C(1)=1$ in ACV enforces reduction. The inverse decoder recovers the last letter and its parent from the output. Induction therefore proves equality of two successful reduced paths ending at the same value. This argument assumes neither global reachability nor termination of all inverse orbits.

| Declarations | Verified statement |
|---|---|
| `last_edge`, `rooted_unique` | Any step system with the stated left inverse and outputs strictly above 1 has at most one rooted path per endpoint. |
| `sg_inverse`, `acv_inverse` | Parity for SG and the even, $1\bmod4$, $3\bmod4$ cases for ACV recover every successful edge. |
| `acv_endpoints`, `sg_endpoints`, `exact_addresses` | All four reduced words execute legally. Each is the unique reduced word for its target in that arithmetic. |
| `exact_costs` | List counts and adjacent comparisons give every cost in the table. |
| `edge_balance`, `push_balance`, `affine_balance`, `rooted_balance` | For a legal ACV word, the recursively computed triple $(M,d,D)$ satisfies $Mu=d+Dy$ from input $u$ to output $y$. |
| `edge_shift`, `rooted_shift` | Every rooted success with output $b$ lifts to inputs $1+Dn$ with outputs $b+Mn$, retaining all guards. |
| `affine_forms`, `integer_equations` | The two triples below follow from the letters. The identities $2^{65}-d_{31}=16\cdot3^{38}$, $2^{68}-d_{27}=14\cdot3^{40}$ and $d_{27}=8d_{31}+2\cdot3^{38}$ hold exactly. |
| `rooted_cylinder`, `exact_cylinders` | With coprime $D,M$ every successful positive input occurs in that progression. The two words satisfy the hypothesis. |
| `codes` | Each listed $b$ lies in $[0,M)$ and satisfies $Db+d\equiv0\pmod M$. The Gödel sums are as shown. |

| $x$ | $M$ | $d$ | $D$ | $b$ | $M+b$ |
|---:|---:|---:|---:|---:|---:|
| 31 | $2^{65}$ | 15279860664651229808 | $3^{38}$ | 16 | 36893488147419103248 |
| 27 | $2^{68}$ | 124940588752555822642 | $3^{40}$ | 14 | 295147905179352825870 |

## Reproduction

From the project directory, run

```sh
cd Lean
lean -DwarningAsError=true Checked/Witnesses.lean
```

Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. Compilation passed with warnings treated as errors. Each theorem has a `#print axioms` command.

| Dependencies | Theorems |
|---|---|
| None | `acv_endpoints`, `sg_endpoints`, `exact_costs`, `affine_forms`, `integer_equations`, `codes` |
| `propext` | `last_edge` |
| `propext`, `Quot.sound` | `rooted_unique`, `edge_balance` |
| `propext`, `Classical.choice`, `Quot.sound` | `sg_inverse`, `acv_inverse`, `exact_addresses`, `push_balance`, `affine_balance`, `rooted_balance`, `edge_shift`, `rooted_shift`, `rooted_cylinder`, `exact_cylinders` |

SHA-256 of `Checked/Witnesses.lean` is `ad759e0a5edf4e5f15c03a0027552ab27e9c74a8b3d64d57fc3c04a1980874ec`.
