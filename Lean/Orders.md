# CH04 · Multiplicative orders at prime powers

**12 December 2026.** [Orders.lean](Checked/Orders.lean) checks 27 theorems in `Primorial.Orders` for [Chapter 4](../Chapters/CH04.md). It uses the multiplicative action in [ARC §04](../Archive/S04.md).

## What the proof assumes

The parameters are natural numbers. A return `Hit a m n` means $a^n=1+mk$ for some natural $k$. For $m>1$ this agrees with the congruence $a^n\equiv1\bmod m$. The predicate `Order a m d` requires $d>0$ and checks every exponent, with a return exactly when $d\mid n$.

The hypothesis `Exact x p s` supplies $x=1+p^s u$ with $\gcd(p,u)=1$. For a prime $p$ this encodes a finite exact valuation $s=v_p(x-1)$. The tower proof takes the initial order and this exact factorization as data. It requires no primality library. Its odd case works even for an odd composite modulus satisfying those hypotheses. The constant base $a=1$ has no finite initial valuation, so its trivial order is outside the lifting theorem.

## Why the order can stay fixed

For $p>1$ odd, $d=\operatorname{ord}_p(a)$ and $s=v_p(a^d-1)$ with the coprime quotient above, the order at precision $h\ge1$ is

$$
d\,p^{\max(0,h-s)}.
$$

While $h\le s$, exponent $d$ still gives a return and every return must already work modulo $p$. At the next digit, raising $1+p^s u$ to an exponent $n$ gives $1+p^s(nu+pk)$ for some $k$. The next digit vanishes exactly when $p\mid n$. To repeat the argument one needs the new leading coefficient to remain coprime to $p$. The proof expands to second order with an exact cubic remainder. For odd $p$, the quadratic coefficient $p(p-1)/2$ is divisible by $p$. For doubling, divisibility of the increment by 4 starts the same induction.

Every odd base has order 1 modulo 2. At precision $h\ge2$ the two binary cases are

| Base | Exact height | Order modulo $2^h$ |
|---|---|---|
| $a\equiv1\bmod4$ | $s=v_2(a-1)$ | $2^{\max(0,h-s)}$ |
| $a\equiv3\bmod4$ | $s=v_2(a^2-1)\ge3$ | $2\cdot2^{\max(0,h-s)}$ |

At 11 the first power of 3 that returns is $3^5=243=1+2\cdot11^2$. The period is therefore 5 at both 11 and 121, then 55 at 1331. By contrast $2^{36}=4^{18}=1+109\cdot630453915$ with quotient coprime to 109. Both periods grow by 109 immediately after the first level.

## Formal scope and axioms

**P**, **C** and **Q** denote `propext`, `Classical.choice` and `Quot.sound`. All subtractions in exponents truncate at zero.

| Declaration | Verified statement | Axioms |
|---|---|---|
| `hit_mod` | For $m>1$, returns are equivalent to residue 1. | P |
| `hit_weaken` | A return descends to any divisor of the modulus. | P |
| `hit_mul` | Multiples of a returning exponent also return. | P, C, Q |
| `of_minimal` | One positive return and the absence of earlier positive returns imply the full order criterion. | P, C, Q |
| `tri_odd` | The recursively summed quadratic coefficient at $2c+1$ equals $(2c+1)c$. | P, C, Q |
| `expansion` | $(1+t)^n=1+nt+\operatorname{tri}(n)t^2+zt^3$ for some natural $z$. | P, C, Q |
| `unit_shift` | Replacing $u$ by $u+pk$ preserves coprimality with $p$. | P, Q |
| `odd_step` | At any exact height $s\ge1$ and odd $p$, raising to $p$ increases the height by one. | P, C, Q |
| `binary_step` | At binary height $s\ge2$, squaring increases the height by one. | P, C, Q |
| `next_digit` | With exact height $s\ge1$ and $p>0$, the next level returns exactly at multiples of $p$. | P, C, Q |
| `plateau` | From initial precision $b$ through height $s$, the initial order persists. | P, C, Q |
| `order_step` | When the exact height equals the precision, one more digit multiplies the order by $p$. | P, C, Q |
| `tower` | Given exact lifting above $b\ge1$, the formula holds for all $h\ge b$ from the supplied order and height $s\ge b$. | P, C, Q |
| `exact_bound` | For $p>1$, a return of $x$ at exponent 1 modulo $p^b$ forces its exact height to be at least $b$. | P, Q |
| `odd_order` | The odd order formula above holds for all $h\ge1$. | P, C, Q |
| `binary_order` | Starting with the order at 4 and its exact height gives the entire tower $h\ge2$. | P, C, Q |
| `binary_mod_two` | An odd base has order 1 modulo 2. | P, C, Q |
| `binary_one` | The first binary case in the table holds. | P, C, Q |
| `odd_square` | The square of every odd number is 1 modulo 8. | P, Q |
| `binary_three` | The second binary case holds, including $s\ge3$. | P, C, Q |
| `two_109` | The order of 2 modulo 109 is 36. | P, C, Q |
| `four_109` | The order of 4 modulo 109 is 18. | P, C, Q |
| `three_11` | The order of 3 modulo 11 is 5. | P, C, Q |
| `tower_109` | For all $h\ge1$ the orders at $109^h$ are $36\cdot109^{h-1}$ and $18\cdot109^{h-1}$. | P, C, Q |
| `tower_11` | For all $h\ge1$ the order of 3 at $11^h$ is $5\cdot11^{\max(0,h-2)}$. | P, C, Q |
| `three_121` | The order of 3 modulo 121 is 5. | P, C, Q |
| `three_1331` | The order of 3 modulo 1331 is 55. | P, C, Q |

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using only bundled `Std`. Warnings were treated as errors and every theorem was inspected using `#print axioms`. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Orders.lean
```

SHA-256 of `Checked/Orders.lean` is `1b3926a9e28582ebdea9be4319f9e18d24500b4e1842babab359349e4ef6df0f`.
