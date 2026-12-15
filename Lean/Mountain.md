# CH09 · The original Fibonacci–Muhammad family

**12 December 2026.** [Mountain.lean](Checked/Mountain.lean) checks 21 theorems under Lean 4.36.0 with the bundled Std. The relevant claims in [Chapter 9](../Chapters/CH09.md) are CH09.LEM001 and CH09.THM001. Formal coverage of both is partial.

## Legal waits and continuations

- `clock`, `first_range`, `waits` and `recover` give the complete arithmetic progression of vertical waits in the half-coordinate, with the packet count recovered by integer division. `charge` adds the initial V, the earlier cost bound and the last launch on a row of length $q$.
- `one_launch` assumes that equal output residues imply equal launch indices modulo $q$. Under this input the first $q$ launches give exactly one visit to each target by finite counting. The arithmetic implication follows in the written argument from CH07.LEM002.
- `immediate` proves the legal iteration from $3^r a+c$ to $m^r a+c$ for the relation $3(u'-c)=m(u-c)$ on nonnegative translates. The two specializations $(m,c)=(2,0),(4,1)$ give the A and C runs. Positivity, root pruning, the fixed-depth binomial count and uniqueness of the reduced integer addresses are handled in the chapter.

## Enumeration under the charged cap

A `Plan` contains a final direction, with any earlier directions and their packet counts. Each earlier letter costs $2+3j$ for $j$ packets. The final direction costs zero in the free budget because its wait is already reserved.

For free budget $B+3$, prepend either direction with no packets to a plan at budget $B+1$. The third class takes a plan at budget $B$, increases the first packet count by one when an earlier direction exists, and leaves each final-only plan fixed. Thus the third class contains the two final-only plans as well as all choices beginning with a positive packet count.

- `packet_inj`, `free_iff`, `sole`, `last_in`, `no_packet`, `with_packet`, `mapped` and `grow_nodup` check the decomposition.
- `no_repetition` and `inventory` prove for every budget that the explicit list has no repeated entries and contains exactly the plans satisfying the charge inequality.
- `recurrence`, `lower_rec`, `size` and `fibonacci` prove (3) for the length of this list by induction. The argument does not require the asymptotic formula. The [independent certificate](../Certificates/ch09_mountain.py) compares the list recurrence, first-letter counts, depth sums and Fibonacci numbers at budgets 0 to 512. It also checks the physical construction and the two immediate continuations.

Run `lean -DwarningAsError=true Checked/Mountain.lean` in this directory. The printed dependencies of `waits`, `charge` and `fibonacci` are `propext` and `Quot.sound`. The declaration `immediate` uses `propext`. The declarations `one_launch`, `no_repetition` and `inventory` also use `Classical.choice`.

SHA-256 `ad68b371d5b02a69432ef6e7ad22455cfcd028ae5073b17c42650df28be85507`

## Session 049 · 15 December 2026

Lean 4.36.0 compiled [the unit](Checked/Mountain.lean) with warnings treated as errors. The direct report for first_range uses propext and Quot.sound. All earlier proof terms are unchanged.

SHA-256 `c1ec34ccb389818c57eea7141e1160e0ea296ff33ba7b1040ac80f87cca6f69d`
