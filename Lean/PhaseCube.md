# CH02 · The A/C choice cube and its ternary phase

**12 December 2026.** [PhaseCube.lean](Checked/PhaseCube.lean) checks 23 declarations in `Primorial.PhaseCube`. The comparison in [Chapter 2](../Chapters/CH02.md) uses [DIA L06](../Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l06), [L07](../Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l07), [L11](../Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l11) and [L39](../Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l39). The formal unit is independent of the earlier checked files.

## Two signs and their coordinates

Write $u=(x+1)/2$ for the odd input $x$ and $V(u)=4u-1$. A chronological pure word $w$ has length $d$, number of A letters $k$, binary cost $e=2d-k$, and orientation $\sigma=(-1)^k$. The predicate `runs w u y` requires an integer solution to every successive equation $3v=2u$ for A or $3v=4u-1$ for C. This uses full integrality domains and retains $C(1)=1$.

For a legal launch $w(u)=y$ and $j\ge0$, let $z=w(V^{3^{d+j}}(u))$. The checked result gives the existence of this next launch and the congruences

$$
z-y\equiv-\sigma\,3^j\pmod{3^{j+1}},\qquad
(2z-1)-(2y-1)\equiv\sigma\,3^j\pmod{3^{j+1}}.
$$

The slope of the word on the free input index is $2^e\equiv\sigma\bmod3$. In the $u$ coordinate a clock jump has negative leading trit. The conversion back to $x$ multiplies the difference by $2\equiv-1\bmod3$, restoring the sign in DIA L06.

## Depth two from 1

The clock residues for times 0 through 8 in the $u$ coordinate are $1,3,2,7,0,8,4,6,5$ modulo 9. The formal theorem `seats` handles every natural time by proving periodicity before checking the nine cases.

| Chronological word | Legal $u\bmod9$ | Time modulo 9 | Orientation |
|---|---:|---:|---:|
| AA | 0 | 4 | $+1$ |
| AC | 6 | 7 | $-1$ |
| CA | 7 | 3 | $-1$ |
| CC | 1 | 0 | $+1$ |

For instance $V^2(1)=11$ has residue 2 modulo 3 and cannot start either letter. At time three $V^3(1)=43$, so C gives 57 and A gives 38.

## Formal scope and axioms

The abbreviations **P**, **C** and **Q** in the last column denote `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `expenditure` | $e+k=2d$ for every word. | P, Q |
| `sign_cons` | Prepending A negates the sign and prepending C preserves it. | P |
| `sign_cases` | The sign is 1 or $-1$. | P, Q |
| `orientation` | $2^e\equiv\sigma\bmod3$. | P, Q |
| `edge` | A single A/C toggle between any common prefix and suffix reverses the sign. | P |
| `words_count` | The recursively constructed list of length-$d$ words has $2^d$ entries. | P, Q |
| `balanced` | For each fixed prefix, the list with $d+1$ more decisions contains $2^d$ entries of each sign. | P, C, Q |
| `v_compose` | $V^{t+s}(u)=V^s(V^t(u))$. | None |
| `v_linear` | $3V^t(u)-1=4^t(3u-1)$. | P, C, Q |
| `four_lift` | For each $j\ge0$ some integer $a$ satisfies $4^{3^j}=1+3^{j+1}(1+3a)$. | P, C, Q |
| `u_jump` | $V^{3^j}(u)-u=3^j(-1+3s)$ for some integer $s$. | P, C, Q |
| `x_jump` | The corresponding displacement in the original odd variable is $3^j$ modulo $3^{j+1}$. | P, C, Q |
| `slope` | Two legal runs satisfy $3^d(z-y)=2^e(v-u)$. | P, C, Q |
| `translated_run` | A run $u\mapsto y$ lifts to $u+3^dt\mapsto y+2^et$ for any integer $t$. | P, C, Q |
| `daughter_jump` | For the pair of launches above $z-y=3^j(-\sigma+3a)$ for some integer $a$. | P, C, Q |
| `phase_lift` | The corresponding displacement in the odd coordinate is $\sigma 3^j$ modulo $3^{j+1}$. | P, C, Q |
| `launch_lift` | A single legal launch suffices for existence of the second launch with the stated odd-coordinate phase. | P, C, Q |
| `aa` | AA is legal exactly on $u\equiv0\bmod9$. | P, Q |
| `ac` | AC is legal exactly on $u\equiv6\bmod9$. | P, Q |
| `ca` | CA is legal exactly on $u\equiv7\bmod9$. | P, Q |
| `cc` | CC is legal exactly on $u\equiv1\bmod9$. | P, Q |
| `period` | Nine further ticks preserve the residue modulo 9 from root 1. | P, C, Q |
| `seats` | The four time classes in the table are necessary and sufficient for every natural time. | P, C, Q |

The balance result counts formal choices. It makes no claim about the frequencies of distinct physical endpoints in a numerical window. The general existence of the first launch at any depth, the labelled order of columns and the interpretation of the resulting permutations are supplied by the chapter arguments.

## Reproduction

The installed Lean 4.36.0 compiler, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, used only its bundled `Std`. All checks passed with warnings treated as errors. Each theorem has a `#print axioms` command. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/PhaseCube.lean
```

SHA-256 of `Checked/PhaseCube.lean` is `855d76ed0fb04492b4a1ee7ba5ffcfaf180eb70329e7c0b513cebec8c63cdea3`.
