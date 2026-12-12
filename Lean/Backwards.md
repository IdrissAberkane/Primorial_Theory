# CH07 · Inverse Baker laws and exact periods

**12 December 2026.** [Backwards.lean](Checked/Backwards.lean) checks 23 theorems for [Chapter 7](../Chapters/CH07.md). It uses the bundled Std of Lean 4.36.0. Formal coverage is partial.

## Common itineraries and input digits

The cleared inverse congruence is $Ma\equiv Dx+d\bmod Q$ with $M$ a unit. The theorem `match_cell` tests whether two outputs agree. The criterion is $Q\mid D(x-y)$, reducing to $Q\mid D$ for a unit difference. Thus a common itinerary of inverse ACV actions erases all initial variation modulo $3^r$ exactly when it contains at least $r$ occurrences of A or C.

The finite moment calculation uses integer scales. In one binary Haar step the label multiplicities are $2,1,1$ out of four. The three inverse maps multiply the ternary distance by $1/3,1/3,1$. Clearing the scale by 12 gives $2+1+3=6$. The theorem `acv_distance` checks the product identity for all lengths, conditional on multiplying the label weights independently.

## Inverse law and cycle identity

Let $P$ act on columns of masses on $\mathbb Z/3^r$ in the $u$ coordinate. The integer transfer $B=4P$ adds the inverse images under A, C and V with respective multiplicities $2,1,1$. The formal calculation for one trit gives the stationary masses in ascending residue order, $(11,8,2)/21$. For two trits the program verifies the fixed vector equation directly. See [Figure 7.10](../Figures/Original/CH07-10.svg).

Here is the algebra in `lift_period`. Suppose the difference $a=B^q x-x$ lies in a kernel $K$, the restriction of $B$ to this kernel equals a map $V$ preserving $K$, and each vector in $K$ has zero orbit sum under $p$ successive shifts by $V^q$. Then

$$
 B^{qp}x-x=\sum_{j=0}^{p-1}B^{qj}a=\sum_{j=0}^{p-1}V^{qj}a=0.
$$

The theorem `period_tower` iterates this step under compatible projections. In ACV one projects onto the preceding ternary level, uses zero sums on all fibres as the kernel, and takes the neutral map $V$ to be the permutation induced by the **inverse** V branch. The two other branches send a fibre to a single residue each. The complete V cycle makes each orbit sum a fibre sum. These identifications are supplied by the chapter. For $Q=3^r$ and a point mass $\delta$, the cleared stationary vector $B^Q\delta-\delta$ is independent of the starting point. Its total is $4^Q-1$. Theorems `stationary_candidate` and `candidate_independent` prove the needed linear identities under the cycle hypothesis.

[Figure 7.11](../Figures/Original/CH07-11.svg) compares two laws at modulus nine with a coupling using the same letters. At step nine, starts 0 and 1 have total variation $4^{-9}$. The common itinerary leaves the two states distinct with probability $28\cdot4^{-9}$.

## Checked declarations

| Declarations | Content |
|---|---|
| `match_cell`, `two_letters`, `erase`, `unit_pair` | Exact finite congruences, composition and erasure |
| `linear_eval`, `iid_moment`, `acv_distance` | Cleared products of moments at arbitrary length |
| `first_trit`, `acv_equilibrium`, `equilibrium_witness`, `stationary_nine` | Trit maps, stationary ratios and concrete checks at moduli 3 and 9 |
| `iter_add`, `iter_comm`, `iter_sub`, `iter_scale`, `telescope` | Iteration and telescoping under linearity |
| `on_kernel`, `orbit_kernel`, `lift_period`, `period_tower` | Conditional lifting step and induction at prime powers |
| `stationary_candidate`, `candidate_independent`, `repeat_cycle` | Cleared stationary vector and recurrence on signed differences |

All 23 declarations passed with warnings as errors. Each has a `#print axioms` command. The proofs of `equilibrium_witness`, `iter_comm`, `iter_sub`, `iter_scale` and `on_kernel` use no axioms. The proofs of `match_cell`, `two_letters`, `first_trit` and `acv_equilibrium` use `propext`, `Classical.choice` and `Quot.sound`. The proofs of `unit_pair`, `telescope`, `orbit_kernel`, `lift_period`, `stationary_candidate`, `candidate_independent` and `period_tower` use `propext` and `Quot.sound`. The others use only `propext`.

The formal results leave the construction on infinite products, the proof of the branch probabilities, the specialization of the abstract tower and the mixing argument to the written proofs.

## Independent finite checks

[The certificate](../Certificates/ch07_backwards.py) enumerates 196,608 carrier inputs and 139,820 joint label and remainder cells. Across the tested resolutions it checks 26,227 inverse itineraries and 131,135 state pairs. The mixed radix-16 example assigns denominator 3 to eight branches, 5 to seven and 1 to the last. Its erasure test uses the joint multinomial law.

The cycle test covers ACV through $Q=243$ and a second radix-16 code whose first fifteen branches have denominator 15 and whose last branch is the clock. It verifies all 569 point mass columns, 12 independent stationary solves with rational elimination and 37 marginal reductions. The two radix-16 codes have different denominator assignments. Only the second is used for the cycle identity.

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Source SHA-256 `bc25b7a2ad6411fb9c6f5d4091cf0ebc9d5e43fb5b583a3c80acbb1f6985c0bc`.

Run from the project root.

```sh
python3 -B Certificates/ch07_backwards.py
python3 -B Tools/ch07_inverse.py
cd Lean
lean -DwarningAsError=true Checked/Backwards.lean
```
