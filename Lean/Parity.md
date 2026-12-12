# Chapter 2 · Mirror parity and the exact defect

**12 December 2026.** [Parity.lean](Checked/Parity.lean) checks the integer form of the reflection identities in [Chapter 2](../Chapters/CH02.md). The setting comes from the independent CRT mirrors of [ARC §03](../Archive/S03.md) and the orthogonal decompositions of [ARC §09](../Archive/S09.md). The operators used here average a point with its mirror. A full coordinate average can differ from this two-point average.

## What is verified

Fix a list of $k$ commuting involutions $R_i$ and a finite list $X$ of cells permuted by every $R_i$, with multiplicity. For an integer-valued function $f$ let $E(f)=\sum_{x\in X} f(x)^2$. Write $U_i f=f\circ R_i$. A Boolean mark on each position selects the product $P$ of the mirrors in $S$. For $A\subseteq\{1,\ldots,k\}$ set

$$
g_A=\prod_{i=1}^{k}(I+(-1)^{\mathbf 1_{i\in A}}U_i)f.
$$

Each $g_A$ is $2^k$ times the usual parity component. With this choice the equations use only integers. The checked identities include

$$
\sum_A g_A(x)=2^kf(x),\qquad \sum_A E(g_A)=4^k E(f),
$$

$$
4\sum_{\#(A\cap S)\ \mathrm{odd}} E(g_A)
=4^k E(f-f\circ P).
$$

The recursion visits both signs at each split. A difference branch changes the required parity in the tail exactly when that axis is marked. The proof moves this test through each split by commutation and involutivity. Repeated axes, identity mirrors and empty lists are allowed. The invariant list $X$ typically contains the full residue space. The sampled population enters through $f$ and need not be invariant.

## Declaration record

All 19 theorems are in `Primorial.Parity`. The last column records each `#print axioms` report, with P for `propext`, C for `Classical.choice` and Q for `Quot.sound`.

| Declaration | Scope | Axioms |
|---|---|---|
| `branch_sign` | A sum is even and a difference odd under the involution. | P, Q |
| `branches_commute` | Branch operators on commuting maps commute. | P, Q |
| `same_axis` | Equal successive signs give twice the branch, opposite ones give zero. | P, Q |
| `sum_perm` | A list permutation preserves integer sums. | P, Q |
| `orthogonal` | A mirror-even and mirror-odd function have zero pairing on an invariant list. | P, Q |
| `parallelogram` | The sum of both branch energies equals twice the sum of the energies before and after the map. | P, C, Q |
| `energy_step` | For a permutation of the cell list this is four times the original energy. | P, C, Q |
| `picked_commutes` | Commutation with each axis implies commutation with their marked product. | P |
| `pull_test` | Commuting the parity test through one split gives the Boolean update. | P, Q |
| `selected_split` | Induction for any integer statistic satisfying the specified scaling laws at identity and at each split. | P, Q |
| `sum_all` | The total statistic on all leaves scales by $c^k$ when each split scales by $c$. | P, Q |
| `reconstruction` | All branches together sum to $2^kf$ pointwise. | P, Q |
| `selected_reconstruction` | Twice the sum over either parity class gives $2^k(f\pm f\circ P)$. | P, Q |
| `total_energy` | All squared norms together sum to $4^k E(f)$. This uses invariance of $X$ alone. | P, C, Q |
| `neutral_energy` | The identity mirror contributes energy $4E(f)$ to the even part and zero to the odd part. | P, C, Q |
| `mirror_defect` | The displayed formula for every marked subproduct of commuting involutions. | P, C, Q |
| `legendre_actions` | The three explicit maps below have the prescribed CRT coordinates, with product $31-n$ modulo 30. | P, C, Q |
| `legendre_defects` | The indicator has squared norm 20 and individual squared defects 20, 12 and 16. | None |
| `legendre_parities` | All eight scaled parity energies by direct evaluation. | None |

## The twenty integers from 6 to 25

Use $X=\{0,\ldots,29\}$ and $f=\mathbf 1_{[6,25]}$. For the midpoint parameter 31 the three mirrors are $n+15$, $11n+10$ and $19n+6$ modulo 30, on the axes 2, 3 and 5 respectively. The full mirror preserves $f$. After dividing the checked squared norms by $4^3$, the four even-cardinality sectors have energies

| $A$ | $\varnothing$ | $\{2,3\}$ | $\{2,5\}$ | $\{3,5\}$ |
|---|---:|---:|---:|---:|
| $E(g_A/8)$ | 14 | 2 | 3 | 1 |

Every odd-cardinality sector has zero energy. The 3-coordinate defect is $4(2+1)=12$. The energies in this table use counting measure on the indicator. For the probability histogram divide them by $20^2$. The [shared notation](../Foundations/NOTATION.md) specifies the separate Haar scaling of the density.

The abstract proofs treat integer functions. Rescaling to probability, extension to arbitrary real weights and the general CRT construction belong to the written arguments. The three numerical maps act on canonical residues and the example is evaluated directly.

## Reproduction

Run these commands from the project directory with [Lean 4.36.0](lean-toolchain) and its bundled `Std` installed locally.

```sh
cd Lean
lean -DwarningAsError=true Checked/Parity.lean
```

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. All declarations compiled with warnings treated as errors. SHA-256 of `Checked/Parity.lean` is `ff44ba924d2292e434202ab00a88283f5bcb36be5322c3df8e45bf38b92ea747`.
