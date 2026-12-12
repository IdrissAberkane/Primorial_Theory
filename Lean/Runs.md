# CH03 · Reduced SG addresses and run counts

**12 December 2026.** [Runs.lean](Checked/Runs.lean) checks 28 theorems in `Primorial.Runs` for [Chapter 3](../Chapters/CH03.md). The source questions come from [ARC §11](../Archive/S11.md).

## Which words count?

Read the letters from left to right with S represented by `true` and G by `false`. The state $p=(x-1)/2$ starts at zero. Each letter appends one binary digit. The expression `odd w` converts the final state back to the odd integer $x$. A reduced word is empty or starts with S, which removes exactly the initial copies of the loop $G(1)=1$.

The proof of `exists_address` divides a positive state by two and appends the letter specified by its remainder. The dyadic bound in `odd_bounds` forces any two reduced words with the same endpoint to have equal length. Then `read_injective` strips the leading digits by induction on the common length. Together these statements give exactly one reduced word for each positive odd integer.

For a nonempty address the first letter supplies one run. Every subsequent change of letter opens another run. In `row n` the first letter is fixed at S and the remaining $n$ choices are unrestricted. For all $n,k\ge0$, `count_runs` checks

$$
\#\{w\in\mathrm{row}(n) \mid r(w)=k+1\}=\binom nk .
$$

Here `binom` is defined by the initial row $(1,0,0,\ldots)$, first column 1 and Pascal recursion. The proof on the list of words splits the next letter according to whether it agrees with the preceding one. Membership and absence of duplicates are checked separately. For example, among the eight length-four addresses the run counts have frequencies $(1,3,3,1)$. The words SSSS and SSGS reach 31 and 27 with one and three runs respectively.

## Appending vertical steps

Since $G(S(x))=4x+1$, one V contributes the pair SG. The first S joins an existing run exactly when the prefix ends with S. For every prefix $w$ and $t\ge1$ this gives

$$
r\big(w(SG)^t\big)=r(w)+2t-\mathbf 1_{\{w\text{ ends with S}\}} .
$$

Lean uses the parameter $t-1$ and assigns an empty prefix the default previous letter G in this formula. Thus the empty prefix gives the full $2t$ runs. At $t=0$ the address of 1 is empty and has zero runs. The unit checks the SG side of the comparison. The ACV interpretation and its cost conventions belong to the chapter.

## Formal scope and axioms

The symbols **P**, **C** and **Q** denote `propext`, `Classical.choice` and `Quot.sound`. All integer parameters below are natural numbers. The letter $b$ denotes a previous digit and $\ell$ is the length of $w$.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `read_append` | Reading a concatenation equals reading the two words successively. | None |
| `actions` | Appending S, G and SG implements $2x+1$, $2x-1$ and $4x+1$ respectively. | P, Q |
| `read_bounds` | Reading $w$ from $p$ gives a state in $[p2^\ell,(p+1)2^\ell)$. | P, Q |
| `odd_bounds` | A reduced word has endpoint $2^\ell\le x<2^{\ell+1}$. | P, C, Q |
| `read_injective` | For equal lengths, equal final states force equality of both starting states and words. | P, C, Q |
| `unique_address` | Two reduced words with the same endpoint coincide. | P, C, Q |
| `exists_address` | Every $2z+1$ has a reduced address. | P, C, Q |
| `mem_words` | Membership in `words n` is equivalent to length $n$. | P, C, Q |
| `mem_row` | Membership in `row n` is equivalent to reduction and length $n+1$. | P, C, Q |
| `words_nodup` | The unrestricted list has no duplicate words. | P, Q |
| `row_nodup` | The reduced list has no duplicate words. | P, Q |
| `count_changes` | Exactly $\binom nk$ length-$n$ continuations of $b$ change letters $k$ times. | P, C, Q |
| `count_runs` | Exactly $\binom nk$ words in `row n` have $k+1$ runs. | P, C, Q |
| `changes_append` | The change counts add when the suffix starts from the preceding letter. | P |
| `last_append` | Computing the last letter respects concatenation with a supplied initial letter. | None |
| `changes_bound` | After $b$ the word $w$ makes at most $\ell$ changes. | P, Q |
| `runs_bound` | $r(w)\le\ell$ for every word. | P, Q |
| `changes_zero` | Zero changes after $b$ occur exactly for $\ell$ copies of $b$. | P |
| `changes_full` | Exactly $\ell$ changes after $b$ occur precisely for the alternating suffix starting opposite $b$, or the empty suffix at length zero. | P, Q |
| `extrema` | A word starting with S has one run exactly for pure S, and as many runs as letters exactly for full alternation. | P, C, Q |
| `append_pair` | Appending SG adds one run after S and two otherwise. | P |
| `vertical_last` | The last letter of $(SG)^t$ is G with G as the empty-word default. | None |
| `append_vertical` | The displayed suffix formula holds for all positive numbers of vertical steps. | P, Q |
| `vertical_extreme` | $(SG)^t$ is reduced, has length and run count $2t$, and gives $3x+1=4^{t+1}$. | P, C, Q |
| `pure_read` | Starting at $p$ and reading $S^m$ gives final state $2^m(p+1)-1$. | P |
| `pure_changes` | After S another $m$ copies of S give zero changes. | None |
| `pure_extreme` | $S^m$ is reduced, has length $m$, has one run for $m>0$ and zero otherwise, and gives $x+1=2^{m+1}$. | P, Q |
| `small_endpoints` | SSSS and SSGS give $(x,r)=(31,1)$ and $(27,3)$. | None |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using only bundled `Std`. Warnings were treated as errors and every theorem was inspected using `#print axioms`. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Runs.lean
```

SHA-256 of `Checked/Runs.lean` is `679d1c27434f8a22ed603d264cc89aeb510f26adfd8b4dce75b0d671314e542d`.
