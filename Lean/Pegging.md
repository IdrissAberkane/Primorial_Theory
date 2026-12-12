# CH05 · The cost of pegging residues

**12 December 2026.** [Pegging.lean](Checked/Pegging.lean) checks 33 theorems in `Primorial.Pegging` for [Chapter 5](../Chapters/CH05.md), starting with the fixed residue argument in [ARC §07](../Archive/S07.md).

## The product and the number of hits

For a list $S$ of pairwise coprime natural moduli, write $P(S)=\prod_{q\in S}q$. An empty product equals one. The unit derives the joint divisibility criterion from two-factor coprimality. For signed integers $n\ne a$ it proves

$$
 \left(\forall q\in S,\ n\equiv a\bmod q\right)
 \quad\Longrightarrow\quad
 P(S)\mid |n-a|,\qquad P(S)\le |n-a|.
$$

If the observed moduli form a sublist of an ordered row $T$, the product of the first $\#S$ moduli in $T$ is at most $P(S)$. The proof compares sublists by deleting or keeping their initial element. For the target $-1$, the complete condition is $n+1=kP(S)$. When $P(S)>0$ the least nonnegative solution is $P(S)-1$. With the first four primes this gives 209, whose inclusive relative row admits the two further primes 11 and 13.

A divisibility test $q\mid G(n)$ costs at most $|G(n)|$ in product whenever $G(n)\ne0$. The function $G$ can be any integer-valued function. If different axes select different members of a finite list of nonzero values, the product of their absolute values bounds the simultaneous cost.

## A window around a rational grid

Write $x=bn-a$ and $R\ge0$. For every retained modulus assume there is an integer $k$ with $|x-qk|\le R$. If $|x|>R$, the interval of integers from $x-R$ to $x+R$ omits zero. The unit proves, for $w=2R+1$,

$$
 P(S)\le \prod_{r=-R}^R |x-r|\le (|x|+R)^w.
$$

If $\gcd(P(S),w!)=1$, the first bound strengthens to

$$
 w!\,P(S)\le\prod_{r=-R}^R|x-r|.
$$

For example, the coprimality condition holds when all the moduli are primes exceeding $w$. The factorial divisibility is itself formalized. For $F_m(z)=z(z-1)\cdots(z-m+1)$, use

$$
 F_{m+1}(z+1)-F_{m+1}(z)=(m+1)F_m(z).
$$

Starting at zero and moving in both directions proves $(m+1)!\mid F_{m+1}(z)$ by induction in $m$. The bound for $w!P(S)$ then follows by coprimality. Taking $x=2$ and $R=1$ shows why the extra hypothesis matters. The product $1\cdot2\cdot3$ is divisible by 3. Its quotient by $3!$ is one.

## Prime powers

If the highest retained depth on axis $q$ is $e(q)$, every lower power divides $q^{e(q)}$. For a positive integer $z$ with $q^{e(q)}\mid z$ on every axis and a common lower bound $q\ge A$, the formal result is

$$
 A^{\sum_{q\in S} e(q)}\le \prod_{q\in S}q^{e(q)}\le z.
$$

The exponents count all hits for a complete tower with a fixed target, provided $e(q)$ is the last hit. With omitted levels they bound the count from above. The example $2,4,8\mid8$ shows why multiplying all three moduli would give an incorrect cost.

The formal inputs include the selected moduli, their pairwise coprimality, the sorted row for the sharp count, and the relevant divisibility hypotheses. The analytic passage to logarithmic capacities, prime-count estimates and angular discrepancy belongs to the written arguments. [The independent certificate](../Certificates/ch05_pegging.py) constructs finite rows by sieving and compares exact integer and rational quantities.

## Compiler record

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, using only the bundled `Std`, checked the file with warnings treated as errors. Each declaration has a `#print axioms` command. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Pegging.lean
```

SHA-256 of `Checked/Pegging.lean` is `0ae0a5f0e59497c232b87edbc2d0ae927eac734499dfcff63eea6d6444d83a3c`.

| Reported axioms | Theorems |
|---|---|
| propext, Quot.sound | `coprime_prod`, `crt_dvd`, `crt_iff`, `minus_one_class`, `first_minus_one`, `cheapest`, `cost_bound`, `window_mem`, `grid_hit`, `falling_front`, `falling_step`, `fac_dvd_falling`, `powers_coprime`, `power_dvd`, `layer_cost`, `power_budget` |
| propext | `factor_dvd`, `cost_pos`, `falling_back`, `cost_abs`, `layers_iff`, `repeated_axis` |
| propext, Classical.choice, Quot.sound | `residual`, `congruence`, `fixed_residue`, `sharp_count`, `trap`, `choice_dvd`, `choice_budget`, `discount`, `grid_budget`, `grid_discount` |
| None | `four_pegs` |
