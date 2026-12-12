# CH03 · Two power clocks and a pure A suffix

**12 December 2026.** [Clocks.lean](Checked/Clocks.lean) checks 15 theorems in `Primorial.Clocks` for [Chapter 3](../Chapters/CH03.md). This standalone file uses natural numbers. The proof of `four_lift` adapts the integer expansion from [PhaseCube.lean](Checked/PhaseCube.lean).

## When a power returns to 1

For every $h,m\ge0$ the two exact return criteria are

$$
4^m\equiv1\pmod{3^{h+1}}\iff 3^h\mid m,\qquad
9^m\equiv1\pmod{2^{h+3}}\iff 2^h\mid m.
$$

Lean records each congruence by an equality $x^m=1+Mk$ for some natural $k$. Both bases are positive, so this covers every return, including time zero. Cubing for the first clock and squaring for the second give expansions

$$
x^{p^n}=1+p^{n+s+1}(1+pa)
$$

with $(x,p,s)=(4,3,0)$ and $(9,2,2)$. Raising the expansion to the power $c$ changes the final factor to $c+pb$ for some natural $b$. Thus once the exponent is known to be $p^n c$, a return one digit deeper requires $p\mid c$. This is the induction step that excludes earlier positive returns.

## When a run of A can start

In $u=(x+1)/2$, each A requires an exact solution of $3v=2u$. The recursive predicate `aRun r u y` checks every step. A run of length $r$ starts at $3^r k$ and ends at $2^r k$. At $k=1$ the corresponding odd endpoints are $2\cdot3^r-1$ and $2^{r+1}-1$. Another A is impossible there. This is a statement about the suffix from the specified input. It does not assert that every such input has a known reduced path from the root.

For the vertical orbit $u_0=1$, $u_{t+1}=4u_t-1$, we have $3u_t=2\cdot4^t+1$. The factorization

$$
4^{2t+1}-1=3u_t(3u_t-2)
$$

has $3u_t-2\equiv1\bmod 3$. The criterion for 4 therefore gives $3^r\mid u_t$ exactly when $3^r\mid 2t+1$. The first such time is $(3^r-1)/2$. At that time the available A run has length exactly $r$.

For example, the first two-A launch occurs at time four, with $u_4=171$. The two steps go from 171 to 114 to 76, and a third step fails. A different input, $u=9$, goes to 6 and then 4. It gives the Mersenne endpoint $x=7$. The first launch condition controls the length of the run without fixing its output to a Mersenne number.

## Formal scope and axioms

The symbols **P**, **C** and **Q** denote `propext`, `Classical.choice` and `Quot.sound`. All parameters are natural numbers.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `four_lift` | $4^{3^j}=1+3^{j+1}(1+3a)$ for some $a$. | P, C, Q |
| `nine_lift` | $9^{2^j}=1+2^{j+3}(1+2a)$ for some $a$. | P, C, Q |
| `first_digit` | $(1+gp(1+pa))^m=1+gp(m+pb)$ for some $b$. | P, C, Q |
| `multiple` | The expansion above at $p^n$ gives $x^{p^n m}=1+p^{n+s+1}(m+pb)$. | P, C, Q |
| `return_iff` | For $p>0$ and the expansion at every $n$, $x^m=1+p^{n+s+1}k$ for some $k$ exactly when $p^n\mid m$. | P, C, Q |
| `four_order` | The exact return criterion for 4 holds for every $h,m$. | P, C, Q |
| `nine_order` | The exact return criterion for 9 holds for every $h,m$. | P, C, Q |
| `a_run_iff` | A run $u\to y$ of $r$ successive A steps exists exactly for $(u,y)=(3^rk,2^rk)$. | P, C, Q |
| `a_legal` | Some output exists after $r$ A steps exactly when $3^r\mid u$. | P, C, Q |
| `mersenne_suffix` | From $3^r$ exactly $r$ A steps are available and give $2^r$. | P, C, Q |
| `orbit_formula` | $3u_t=2\cdot4^t+1$. | P, Q |
| `square_factor` | $4^{2t+1}=1+3u_t(3u_t-2)$. | P, C, Q |
| `launch_times` | An A run of length $r$ is legal from $u_t$ exactly when $3^r\mid2t+1$. | P, C, Q |
| `half_power` | $2\lfloor(3^r-1)/2\rfloor+1=3^r$. | P, Q |
| `first_launch` | $(3^r-1)/2$ is the least launch time for $r$ A steps and does not permit an additional A. | P, C, Q |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using only bundled `Std`. Warnings were treated as errors and every theorem was inspected using `#print axioms`. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Clocks.lean
```

SHA-256 of `Checked/Clocks.lean` is `992c27f742fcaacba7d29cf89242601fdaf1edd8fdfac0b7e4546820de56c7e9`.
