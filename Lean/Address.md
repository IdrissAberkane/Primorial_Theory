# CH03 · Reduced ACV addresses and the first hit of 1

**12 December 2026.** [Address.lean](Checked/Address.lean) checks 25 theorems in `Primorial.Address` for [Chapter 3](../Chapters/CH03.md). The starting point is the unique-parent rule in [DIA L01](../Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l01). We use chronological words, as in [ARC §11](../Archive/S11.md), and the [shared coordinates](../Foundations/NOTATION.md).

## The two stopping rules

The variables $u,y$ are positive integers. Their odd points are $2u-1$ and $x=2y-1$. Given $y$, the unpruned decoder `peel` returns the unique last letter and its input $u$.

| Output test | Letter | Parent $u$ |
|---|---|---|
| $y$ even | A | $3y/2$ |
| $y\equiv1\pmod4$ | C | $(3y+1)/4$ |
| $y\equiv3\pmod4$ | V | $(y+1)/4$ |

To recover a **reduced address**, stop on arriving at 1. This discards precisely the initial copies of C. If the word has any letters left, it starts with V. Every reachable point has exactly one such word.

For an **accelerated step**, peel all terminal V letters, then peel one horizontal letter $b$. With $a(A)=1$ and $a(C)=2$, the forward block $bV^t$ from $u$ to $y$ exists precisely when

$$
3x+1 = 2^{2t+a(b)}(2u-1).
$$

The exponent is exact since the last factor is odd. The decoder always finishes one block because a V peel strictly lowers $y$. This argument gives no bound on the number of successive blocks needed to reach 1. `reaches_iff` proves the equivalence between a reduced address from 1 and a finite accelerated orbit to 1, leaving universal reachability open.

For a **nonempty** reduced word $w$, restoring the single leading C completes the last reverse block. Thus the first hit takes $k(w)+1$ accelerated steps and removes $e(w)+2$ factors of two in total. Here $k$ counts A and C, and $e$ charges A one unit and C and V two units each. The empty address already sits at 1 and incurs zero cost.

For example, $VA$ carries the odd point $1$ to $5$ and then to $3$. Backwards, $3\cdot3+1=2\cdot5$ and $3\cdot5+1=2^4\cdot1$. The reduced cost is $3$, while the two accelerated steps cost $1+4=5$. The full second block is $CV$. Its C accounts for the two extra factors.

## Scope of the checks

The columns use P for `propext`, C for `Classical.choice` and Q for `Quot.sound`. All dependencies below were reported by `#print axioms`.

| Theorem | Verified statement | Axioms |
|---|---|---|
| `peel_edge` | Decoding any positive output yields a legal edge. | P, C, Q |
| `edge_peel` | Decoding a legal edge recovers its letter and input. | P, Q |
| `parent_unique` | Two legal edges ending at the same point agree. | P, Q |
| `from_one` | The only outgoing edges from 1 are C to 1 and V to 3 in the $u$ coordinate. | P, Q |
| `reduced_prefix` | Every prefix of a reduced word is reduced. | P |
| `first_V` | A reduced rooted path is empty at 1 or begins with V. | P, Q |
| `root_empty` | A reduced rooted path ending at 1 is empty. | P, Q |
| `reduced_unique` | Reduced words from 1 with a common endpoint coincide. | P, Q |
| `empty_end` | The empty rooted path ends at 1. | P |
| `strip` | Every rooted word is an initial string of C letters followed by a reduced rooted word with the same endpoint. | P, Q |
| `block_exists` | Each positive output ends some full unpruned block. | P, C, Q |
| `block_equation` | A legal block gives the displayed factorization with positive coordinates and horizontal $b$. | P, C, Q |
| `valuation` | $2^e(2u-1)$ for $u>0$ is divisible by $2^e$ and indivisible by $2^{e+1}$. | P, Q |
| `exact_unique` | The exact exponent is unique. | P |
| `block_cost` | The exact exponent for a block is $2t+a(b)$. | P, C, Q |
| `decomposition_unique` | Two such factorizations agree in exponent and odd coordinate. | P, Q |
| `block_iff` | The factorization with the stated domain is also sufficient for the block. | P, C, Q |
| `block_unique` | A given endpoint determines the horizontal letter, V count and input. | P, C, Q |
| `extend` | A legal block extends any rooted word ending at its input. | P |
| `step_iff` | A reverse accelerated step is equivalent to a forward block with reversed endpoints. | P, C, Q |
| `rooted_hits` | Any rooted endpoint reaches 1 by accelerated steps. | P, C, Q |
| `reaches_iff` | Existence of a reduced rooted word is equivalent to a finite accelerated orbit to 1. | P, C, Q |
| `hit_unique` | First hits agree in both step count and total expenditure. | P, Q |
| `hit_vertical` | A final V adds two factors to a positive-length first hit without increasing its step count. | P, Q |
| `first_hit` | Every nonempty reduced rooted word has first-hit counts $(k+1,e+2)$. | P, C, Q |

## Reproduction

The file imports only the bundled `Std`. Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked all declarations with warnings treated as errors. Run from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Address.lean
```

SHA-256 of `Checked/Address.lean` is `d937bda93323d883278224bfc2bce96a3ca4569caef710622e511f9607000814`.
