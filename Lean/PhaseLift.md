# CH09 · Exact precision costs and memory of a phase

**12 December 2026.** [PhaseLift.lean](Checked/PhaseLift.lean) checks 18 theorems under Lean 4.36.0 for [Chapter 9](../Chapters/CH09.md). The arithmetic, assignment and history arguments have partial formal coverage.

## CH09.LEM004

For one fixed placement of the letter, `slice_test` uses the cleared equation $py=Mu-c$. The multiplier in this equation includes the full power of the clock. The theorem proves that equal output residues modulo $H$ correspond exactly to equal input residues modulo $pH$ under the unit hypothesis. Changing a representative by $pHh$ moves the image by $MHh$ as verified by `hidden_shift`. The manuscript proves the count on each slice and the iteration across prescribed letters.

## CH09.THM006

Use $D=p^r$, $H=D/p$, $L=p^{g+1}$ and $Q=HL$. One input row has $D$ parents. The verified identities in `packet_size` and `full_quota` show the cardinality calculations for the two output quotas. The capacity argument of `reserve_bound` applies to a row of slots starting at $t$ with spacing $D$. If all $L$ labels occur by budget $T$, then $t+D(L-1)\le T$. For an inaccessible target, the label at one slot is the unique hidden input lift that hits the target there. The arithmetic fact identifying these labels and their spacing follows from (26) in the chapter.

`aligned_slot` and `short_slot` bound the prewaits of rows of length $L$ and $L-1$. The property `Assigned` encodes a list of compatible distinct labels when coupled with `Nodup`. The first $L-q$ requests may each forbid one arbitrary label and the last $q$ have no restriction. Theorems `uncovered`, `select` and `assign_all` prove an assignment exists for any positive $q$ in this setting. Put $q=L/p$ to obtain the chapter's allocation.

`blind_support` checks the implication from single-row translation invariance to constant occupancy in a fibre, once the varying target translations exhaust its labels. The lower bound on the number of placements follows in `blind_minimum`. Theorems `budget_gap` and `example_costs` compare the three costs.

## CH09.PROP003

The structure `Law` records the congruence and separation assumptions at a block of input precision $s$. In `law_of_exchange` these follow from two hypotheses. At equal least wait, changing settings preserves the cleared equation modulo $p^s$ with a common unit multiplier. At fixed actual input the settings are separated modulo $p^{s+g}$. The manuscript verifies both properties for (27) using the exchange clock of Chapter 7.

In `reach` the latest setting is at the head of the list. Theorem `preserved` proves that any two histories of length $\ell\le r$ agree modulo $p^{r-\ell}$ in their outputs from one start. Theorem `decode` recovers the full setting history given the starting integer, the length and the final residue. Theorem `lag_size` checks the cardinality for a complete family of lifts. The interpretation as a uniform distribution on these lifts, the calculation of total variation and the conditioning on successive observation times are written proofs.

## Reproduction

```sh
(cd Lean && lean -DwarningAsError=true Checked/PhaseLift.lean)
python3 -B Certificates/ch09_lift.py
python3 -B Tools/ch09_lift.py
```

The [integer certificate](../Certificates/ch09_lift.py) uses the two ACV letters in $u$, the map $3u/2$ with clock $5u-1$, and $(4u-1)/5$ with clock $16u-1$. It retains one extra input digit before each division. The 99 prepared rows give 6,126 selections using actual lifts and 23,664 choices using only the observed residues. At one wait below the first threshold it tests 98 explicit adverse populations and 333,772 legal placements, each missing the prescribed phase. At one wait below the second threshold it checks 25,011 placements in the limiting slices. It checks 2,506,754 descendants in 210 tests of the support and multiplicity formulas, through one block beyond the initial precision.

[Figure 9.7](../Figures/Original/CH09-07.svg) uses $u=3,\dots,11$. [Figure 9.8](../Figures/Original/CH09-08.svg) starts at $u=3$. Their generator computes the trajectories as full integers independently of the certificate's modular method.

The checked file uses bundled Std of Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. All 18 `#print axioms` reports use subsets of `propext`, `Quot.sound` and `Classical.choice`.

SHA-256 of `Checked/PhaseLift.lean` is `b2f9b62c3370f62ec06cd1bd89235bedb8a1f058db85d5e0a22202d624a12fe6`.
