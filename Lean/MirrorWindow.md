# Chapter 2 · Midpoint reflections of consecutive integers

**12 December 2026.** [MirrorWindow.lean](Checked/MirrorWindow.lean) checks 22 declarations for [Chapter 2](../Chapters/CH02.md). The source is [ARC §03, part II](../Archive/S03.md), especially the short-window inequality. The count at one residue also supplies the interval census used in CH01.PROP001.

## Mathematical scope

Translate the observed interval to $0,\ldots,L-1$. Given $N=QR$ with positive coprime factors, reverse the $Q$ coordinate about the midpoint and hold the $R$ coordinate fixed. The reflected cell of $x$ contains $y$ precisely when

$$
[x+y]_Q=[L-1]_Q,\qquad [x]_R=[y]_R.
$$

The formal count `overlap Q R L` enumerates the starting positions $x$ for which at least one such $y$ appears. For $1\le L\le N$ the uniform interval has distinct cells. In this case its total variation distance from its image is $(L-\mathrm{overlap})/L$. For $L>N$, repeated visits require the separate histogram calculation. The elementary counting and pair identities also apply to the simultaneous residue tests without a coprimality assumption. Interpreting those tests as a permutation modulo $N$ uses CRT.

For $1\le L\le R$, write $L=mQ+b$, $0\le b<Q$. The declaration `short_census` proves

$$
\mathrm{overlap}(Q,R,L)=
\begin{cases}
m+[b]_2 & Q\text{ odd},\\
0 & Q\text{ even and }L\text{ even},\\
2m+1 & Q\text{ even and }L\text{ odd}.
\end{cases}
$$

The held coordinate determines each starting point inside the window. Hence only $[2x]_Q=[L-1]_Q$ can contribute. In the odd case a full block contributes one hit. The final $b$ positions add one if and only if $b$ is odd.

## Verified declarations

All names belong to `Primorial.MirrorWindow`. The last column reports the axioms from `#print axioms`. P means `propext`, C means `Classical.choice` and Q means `Quot.sound`.

| Declaration | Scope | Axioms |
|---|---|---|
| `cancel_shift` | Adding the same natural number preserves and reflects equality modulo a positive integer. | P, Q |
| `complementary_pair` | Exchanging $Q,R$ sends a target $y$ to $L-1-y$ when $y<L$. | P, Q |
| `complement` | The count of starting positions with a partner is unchanged under exchanging the factors, at every length. | P, Q |
| `short_pair` | When $x,y<L\le R$, the pair test is equivalent to $x=y$ and the doubled-residue condition. | P |
| `short_overlap` | In that regime the enumerated count equals the count satisfying the doubled-residue condition. | P, Q |
| `one_residue` | In the first $L$ positions, residue $r<Q$ occurs $\lfloor L/Q\rfloor+\mathbf 1_{r<[L]_Q}$ times. | P, Q |
| `predecessor` | Reduction of $L-1$ accounts for the case $Q\mid L$ when $L>0$. | P, Q |
| `odd_residue` | For odd $Q$ the fixed class has representative $(b-1)/2$ for odd $b$, and $(b+Q-1)/2$ for even $b$. | P, C, Q |
| `odd_overlap` | The first case of the displayed formula. | P, C, Q |
| `even_disjoint` | The second case. | P, C, Q |
| `half_residue` | For $Q=2H>0$ and odd $L$, the fixed class modulo $H$ has representative $(b-1)/2$. | P, C, Q |
| `half_count` | The resulting single-class count modulo $H$ is $2m+1$. | P, Q |
| `even_overlap` | The third case. | P, C, Q |
| `short_census` | All three cases combined for the enumerated overlap. | P, C, Q |
| `odd_loss_bound` | For odd $Q$ and $1\le L\le R$, the count satisfies $Q\,\mathrm{overlap}\le L+Q$. | P, C, Q |
| `period_visits` | Adding $t$ full periods of size $N$ adds $t$ visits to each cell. | P, Q |
| `period_loss` | The positive part of the count difference at any two cells is unchanged by that extension. | P, Q |
| `period_pair` | For $L>0$ the residue-pair test is unchanged by adding periods of length $QR$. | P, Q |
| `mean_polynomial` | The polynomial $((QR)^2-1)-(Q^2-1)-(R^2-1)$ factors as $(Q^2-1)(R^2-1)$ over the integers. | P, C, Q |
| `short_30` | For $Q=3,R=10,L=10$ exactly the positions $0,3,6,9$ return. | None |
| `legendre_30` | For the translated window $6,\ldots,25$ and $Q=1,2,3,5,6,10,15,30$ in that order, the counts are $20,10,14,12,12,14,10,20$. | None |
| `total_loss_30` | For $Q=3,R=10$, summing $L-\mathrm{overlap}$ over $L=1,\ldots,30$ gives 132. | None |

The chapter supplies the translation to the midpoint convention, the probabilistic normalization, and the proof of the general mean formula. The finite sum and polynomial identity verify specific parts of that argument.

## Reproduction

From the project directory, with Lean 4.36.0 installed, run

```sh
cd Lean
lean -DwarningAsError=true Checked/MirrorWindow.lean
```

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, bundled `Std` only. All 22 declarations passed with warnings treated as errors.

SHA-256 of `Checked/MirrorWindow.lean` is `625c4e245c90e5be54401b27d6f1c7c37d4b165c73d094d318da25efc006b5a6`.
