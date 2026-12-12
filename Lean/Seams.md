# CH07 · Joining two progressions across arithmetic systems

**12 December 2026.** [Seams.lean](Checked/Seams.lean) checks 22 theorems for [Chapter 7](../Chapters/CH07.md). It works over the integers and treats every intermediate division as a domain condition. It allows both strides of a legal graph to have a common factor.

## Formal scope

A line $(a,b,D,M)$ represents $(x,y)=(a+Dt,b+Mt)$ with one shared $t\in\mathbb Z$. The next line $(c,f,E,N)$ has $(y,z)=(c+Es,f+Ns)$. Write $g=\gcd(M,E)$. The code requires nonzero strides for a proper line. Haar volumes in the chapter use positive strides.

| Declarations | Verified conclusion |
|---|---|
| `bezout`, `compatible` | An integer combination gives the gcd. The two middle progressions meet exactly when $g$ divides $c-b$. |
| `kernel`, `offsets` | From any meeting pair the parameter differences run through $(E/g,M/g)j$ for one integer $j$. |
| `handoff`, `proper_attach`, `jacobian` | The full relational composite is a progression with strides $D(E/g)$ and $N(M/g)$. They stay nonzero. Their ratio equals $(D/M)(E/N)$ after cross multiplication. |
| `chain` | A finite list of proper lines has either an empty graph or a single proper line as its graph, including both directions of the equivalence. |
| `endpoint_equation`, `hidden_index` | For a line of strides $H,K$ with $h=\gcd(H,K)$, the endpoint equation admits steps $H/h,K/h$. The legal graph keeps exactly indices divisible by $h$, relative to the chosen seed. |
| `pair_index` | Under $\gcd(D,M)=\gcd(E,N)=1$, the common divisor of the composite strides is exactly $\gcd(D,N)$. |
| `prefix_minimum`, `loss` | The local minimum update for a prime coordinate, assuming the old stride exponents and the coprime exponents of the next letter. The common exponent is $\min(0,s)-\mathrm{low}$ for cumulative slope valuation $s$ and its smallest prefix value $\mathrm{low}$. |
| `return_identity`, `blocked` | Doubling followed by ordinary halving gives the identity. Doubling followed by subtracting one and halving gives an empty graph. |
| `from_A`, `hidden_third`, `false_positive`, `incompatible_A` | In ACV coordinates the first step is $y=2x/3$. Following by $(5y-4)/6$ gives $(3+9j,2+6j,1+5j)$. Following by $(3y-2)/4$ gives $(3+6j,2+4j,1+3j)$, excluding $x=5$ even though the simplified equation gives $z=2$. Following by $(3y-1)/4$ gives an empty graph. |
| `cancel_unit`, `terminal_compatible`, `empty_triple` | For two individually coprime branches, an integral solution to the composite equation implies compatibility. A third letter can conceal an impossible division. |

The Haar interpretation, valuation theory behind the exponent recurrence and numerical domain restrictions are in the written argument. The chain theorem proves the progression description for arbitrary finite lists. The exponent identities verify a single update and the common exponent, with the induction supplied by the chapter.

## Finite evidence

[The certificate](../Certificates/ch07_seams.py) compares both orders of grouping, the least common multiple of the reduced prefix denominators and direct execution on two signed integer periods. It uses no numerical tolerances. The input ranges concern divisibility alone.

| Word length | Words | Nonempty graphs | Nonempty with hidden index above one | Input tests | Integral final values with failed prefixes |
|---|---:|---:|---:|---:|---:|
| 2 | 19,600 | 17,204 | 3,321 | 591,872 | 20,504 |
| 3 | 512 | 318 | 127 | 31,250 | 1,350 |
| 4 | 4,096 | 1,869 | 945 | 781,250 | 24,436 |
| Total | 24,208 | 19,391 | 4,393 | 1,404,372 | 46,290 |

The 19,391 nonempty graphs supply 77,564 prime profiles at 2, 3, 5 and 7. Among words with no legal path, zero pairs, 54 triples and 777 quadruples admitted an integral endpoint after rational simplification.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, compiled this unit with bundled `Std` and warnings as errors. All 22 declarations have `#print axioms` entries. The reports for `loss`, `return_identity`, `blocked`, `false_positive`, `incompatible_A` and `empty_triple` list `propext` and `Quot.sound`. The others also list `Classical.choice`.

Run from the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/Seams.lean)
python3 -B Certificates/ch07_seams.py
```

SHA-256 of `Checked/Seams.lean` is `a0c50e46af9361b8c89e35aadbd10f1b7fcd913a691817c0beb517a93b32ea73`.
