# CH04 · Pairing pure launches from opposite roots

**12 December 2026.** [RootPair.lean](Checked/RootPair.lean) checks six declarations in `Primorial.RootPair` for CH04.THM009 in [Chapter 4](../Chapters/CH04.md). The formal scope includes the boundary correction at each positive pure length for every finite launch interval starting at the first positive index.

Write $x_t=V^t(1)$ and $z_t=V^t(-1)$. The sign parameter of `hits` is $-1$ for A and $1$ for C. At length $j$ the test is divisibility of the launch minus the sign by $3^j$. The function `count` sums that test over $1\le t\le T$. The identification of these tests with legal pure words uses the pure-run law in [Chapter 4](../Chapters/CH04.md).

| Declaration | Verified statement | Axioms |
|---|---|---|
| `pairing` | $2(z_t+1)=-(x_t-1)$ and $z_{t+1}-1=-2(x_t+1)$ for every $t$. | `propext`, `Classical.choice`, `Quot.sound` |
| `cancel` | $3^j$ divides $-2x$ exactly when it divides $x$. | `propext`, `Classical.choice`, `Quot.sound` |
| `correspondence` | The C test at $x_t$ equals the A test at $z_t$. The A test at $x_t$ equals the C test at $z_{t+1}$. | `propext`, `Classical.choice`, `Quot.sound` |
| `boundary` | At each $j\ge1$, the C count from 1 equals the A count from $-1$. The A count from 1 exceeds the C count from $-1$ by the A indicator at $x_T$. | `propext`, `Classical.choice`, `Quot.sound` |
| `costs` | The two paired exponent differences, negative root minus positive root, are $2+j$ and $-j$. | `propext`, `Classical.choice`, `Quot.sound` |
| `starts` | The launches at 5, $-3$ and $-11$, the outputs 3 and $-15$, and the two edges between $-5$ and $-7$. | None |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified this unit with bundled `Std`. The file includes `#print axioms` checks for all six declarations. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/RootPair.lean
```

SHA-256 of `Checked/RootPair.lean` is `9dff8e5113ac83506374868bca2ea328ed4b2861422e836bb63c538915f6c90d`.
