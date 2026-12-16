# CH02 · Signed coordinate symmetries and the Peano difference

**Updated 16 December 2026.** [Symmetry.lean](Checked/Symmetry.lean) contains 28 checked declarations in `Primorial.Symmetry`. The [chapter](../Chapters/CH02.md) takes up [ARC §03](../Archive/S03.md), especially ARC.S03.03, ARC.S03.04 and ARC.S03.06, and the exponent lattice of [ARC §05](../Archive/S05.md), ARC.S05.01.

## Formal scope

Represent a signed affine map by $g=(b,u)$ with $b$ Boolean and $u$ integral. Write $\epsilon_b=(-1)^b$, interpreting true as 1. Then $g(x)=\epsilon_b x+u$. The product $gh$ applies $h$ first. The proof of `same_action` recovers the offset by testing at zero. If the signs disagree, equality on the whole residue space forces $1\equiv-1\pmod m$.

All rows below identify the checked declaration and its reported axioms. **P** denotes `propext`, **C** denotes `Classical.choice` and **Q** denotes `Quot.sound`.

| Declaration | Scope | Axioms |
|---|---|---|
| `action_law` | $(b,u)(d,v)=(b\mathbin{\mathrm{xor}}d,u+\epsilon_b v)$ acts by composition. | P, Q |
| `associative` | Composition is associative on the parameter pairs. | P, Q |
| `unit_law` | $(0,0)$ is a two-sided identity. | P |
| `inverse_law` | $(b,-\epsilon_b u)$ is a two-sided inverse. | P, C, Q |
| `descent` | Reducing the input and offset before acting gives the same reduced result. | P, Q |
| `conjugate` | $g(g^{-1}(x)+t)=x+\epsilon_b t$ for every integral step $t$. | P, Q |
| `sign_kernel` | For $m\ge2$, reversal fixes every residue exactly when $m=2$. | P, Q |
| `same_action` | For $m\ge2$, two maps agree modulo $m$ everywhere exactly when their offsets agree modulo $m$ and either their signs agree or $m=2$. | P, Q |
| `mirror_xor` | With the same parameter $c$, the optional mirrors $x\mapsto c-x$ compose by exclusive or. | P, Q |
| `mirror_twice` | Two reflections, first with parameter $d$ and then with $c$, translate by $c-d$. | P, Q |
| `mirror_two` | Modulo 2, the mirror with parameter $c$ translates by $c$. | P, Q |
| `commute` | Two coordinate steps commute on arbitrary integer arrays with decidable equality of indices. | P, C, Q |
| `selected_steps` | A list of distinct axes increments the selected coordinates by 1 and leaves the others unchanged. | P |
| `peano` | When those axes exhaust the indices, every coordinate advances by 1. | P, Q |
| `reflected_successor` | Conjugating that compound step by independent coordinate actions gives the prescribed signed steps. | P, Q |
| `reverse_chain` | On $0\le a\le k$, the map $a\mapsto k-a$ reverses order, is involutive and exchanges minimum with maximum. | P, C, Q |
| `complemented` | An exponent has a lattice complement on this chain exactly at $a=0$ or $a=k$. | P, C, Q |
| `by_order` | The number of size-$j$ selections from a list of $n$ positions is the Pascal recursion at $(n,j)$. | P, C, Q |
| `all_orders` | Iterating differences over every selected sublist yields the original function followed by the list of nonempty mixed differences. | P |
| `diff_commute` | Integer translation differences commute on integer-valued functions. | P, Q |
| `mixed_count` | The number of nonempty terms plus 1 equals $2^n$. | P, Q |
| `expansion` | The sum of the nonempty terms is $f(x+\sum_i d_i)-f(x)$ for any list of integral steps and any integer-valued function. | P, Q |
| `peano_difference` | If $\sum_i d_i\equiv1\pmod m$, the mixed expansion applied to $t\mapsto f([t]_m)$ equals $f([x+1]_m)-f([x]_m)$. | P, Q |
| `idempotents_30` | The residues $15,10,6$ are idempotent and pairwise orthogonal, with sum 1 modulo 30. | None |
| `successor_30` | For every $x$, adding each idempotent increments its own axis and fixes the complementary residue. The compound step gives $x+1$ modulo 30. | P, C, Q |
| `expansion_30` | The seven mixed terms for steps $15,10,6$ give the successor difference for any 30-periodic integer-valued function. | P, Q |
| `r3_30` | For all $c,x$, the map $x\mapsto 11x+10c$ modulo 30 reverses the 3-axis about $c/2$, fixes the residue modulo 10, squares to the identity and conjugates the successor to addition by 11. | P, C, Q |
| `peano_rigidity` | A directed successor recurrence modulo $M$ with $f(0)<M$ forces $f(n)=[f(0)+n]_M$ at every natural index. | P |

The list recursion retains the identity of positions, even if step values repeat. The integer-valued difference expansion uses no coprimality assumption. Its specialization to a modulus uses only the congruence of the sum of steps. General CRT reconstruction, the factorization of divisor lattices into exponent chains and the extension to real or complex observables are in the written argument. The finite examples apply the resulting algebra at modulus 30.

## Reproduction

The installed Lean 4.36.0 compiler, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, used only its bundled `Std`. All checks passed with warnings treated as errors. Each declaration includes a `#print axioms` command. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Symmetry.lean
```

SHA-256 of `Checked/Symmetry.lean` is `57c88402b91c1c4e5ebff7bbd13985840f892754c5cd2854c6eea6af3da352a7`.
