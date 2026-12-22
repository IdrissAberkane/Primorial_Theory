# SR5 · Common integer directions on a stopped history

**Decision. Include the block argument and revise the physical comparison.** The source is Shifts.md with the shift tables inside the [static review archive](../../NextVersion/StaticReview.md#provenance). Place this reading after the two physical populations are defined, independently of the choice of terminal assignments. The relevant tests always run in increasing prime order, charging exactly through the first strict crossing, or through the last prime if there is none.

## Scope of the results

| Evidence | Decision | Location and reason |
|---|---|---|
| Signed scores and tie heights | Include | SHIFT.LEM001. Test every maximizing residue of $N_qF_q-2R_qE_q$. These need not maximize $F_q$. Requiring $t$ divisible by six introduces an extra CRT condition. It does not recompute the sieve. |
| Consecutive block minima and their dual | Include | SHIFT.THM001. Prefix increments cover every interval constraint. The dual certifies the strongest nonnegative weighted sum with unit capacity on each test, even when some blocks are absent. It does not show that the full common loss equals that sum. |
| Common residues and competing directions | Include | SHIFT.THM001 and SHIFT.PROP001. Restricting to cells improves the lower bound without charging any two alternative cells together. The second-direction estimate uses only genuine unique peaks. |
| Comparison with the fixed address | Revise | SHIFT.THM002 and SHIFT.COR001. Use the actual signed zero reading and keep the post-crossing population distinct from completed twins. Each valid incompatibility subtraction raises the necessary bill under extinction. |
| Finite comparisons | Include | SHIFT.EX001. Verify full-range maxima by integer loss and a strict bound on possible rounding inversions. The ranges with $Y=z^2$ at 5000 and 8192 are independent extensions. |
| Asymptotic upper estimate | Defer | The finite costs give no upper bound for the lower limit of $\Xi_z/\log z$. Fixed-scale floored losses eventually vanish. A useful limiting subtraction needs real losses or scales appropriate to each window. |

## Direct mathematical checks

The translation in [CH25.PROP002](../../Chapters/CH25.md#CH25.PROP002) changes which centres are tested. Here the old populations before each prime are held fixed. The height calculation for signed peaks also differs from the paired maxima entering the terminal assignment theorem. Substituting one type of peak for the other is unjustified.

The [early count estimate](../Chapters/Prices.md#PAIR.THM001) applies twice. At the prefix $x=H^{100/427}$ the count after each test is $\gg H/(\log q)^2$. In each progression for a single late prime there are $\gg\sqrt H$ sites, so the shorter cutoff $H^{1/10}$ is admissible. The upper half of the same estimate gives $F_q(a)/R_q\ll(\log z)^{-3}$ regardless of the residue. The squared errors for the paired logarithm on this part are therefore $o(1)$ by the telescoping bound $\sum b_q\le\log(H/U)$. In the individual population [CH22.THM005](../../Chapters/CH22.md#CH22.THM005) applies uniformly at $u=2\log z/\log Q$ in a compact interval above one. The endpoints omitted near the boundaries number at most two after restricting to $(z,z^2]$. Thus $N_*\sim 6H\omega(u)/\log Q$. In the initial product the missing factor at three changes $\rho_w/\sigma_w^2$ to $(4/3+o(1))C_2$. With $N_0\sim2H\sigma_w$ this gives $R_0/N_0^2\sim C_2/(3H)$, hence the factor $12C_2$ in the stopped expression. The comparison uses natural logs throughout.

The limiting adjustment works in one direction. For a common-direction upper bound $\Xi_z-V_z$, inclusion of zero implies $\Lambda_z\le\Xi_z-V_z$. The compulsory lower price under a last pair thus increases by $V_z$. The argument gives no upper estimate on $\Xi_z$ itself and no conclusion about infinitude without an additional strict estimate on an unbounded sequence.

## Independent finite evidence

The archive hash agrees with the intake note. Only Markdown and CSV data were read. No executable source from the archive was used. Reconstruction from the true residue classes agrees with all 1,908 signed rows and 1,916 tied residues. The recomputed CRT representatives match all 30 height entries across the three tie conventions and two steps. The mathematical height uses all alternatives, while the other two conventions are diagnostics.

Each of the 3,791 stored block prices was checked at its witness. To exclude smaller losses, keep only pairs on the last two clocks with strictly smaller combined integer loss and enumerate their lifts. The resulting numbers of strict candidate lifts at the five sizes were $748$, $68\,889$, $2\,435\,104$, $82\,662\,568$ and $283\,108\,509$. The 1,908 unit-capacity dual prices agree with the successive prefix differences. The marked disjoint families reach the dual total. All 52 directional range enclosures and maximizing arguments were reproduced. No discrepancy was found in the SR5 prices.

For the additional large ranges the following integer certificate records the smallest floored sum $d$ and its separation from the second smallest. Each gap exceeds the number of tests. Consequently the indicated argument is the unique winner at exact rational precision. The interval for each value is $(\Xi_z-(d+m)/10^{14},\Xi_z-d/10^{14}]$.

| $z$ | Reading | Step | Argument | $d$ | Gap |
|---|---|---|---|---|---|
| 5000 | Clipped | 1 | −2 | 7717248528640 | 129775450716 |
| 5000 | Clipped | 6 | 10812690 | 13327774205614 | 8553606050 |
| 5000 | Signed | 1 | −2 | 10614320565686 | 41000283626 |
| 5000 | Signed | 6 | −18289830 | 14611257188044 | 13381641186 |
| 8192 | Clipped | 1 | −2 | 5833125982319 | 294950545733 |
| 8192 | Clipped | 6 | −4938468 | 12328676065427 | 8244552355 |
| 8192 | Signed | 1 | −2 | 8568196021557 | 222730870004 |
| 8192 | Signed | 6 | 23636742 | 13419552381288 | 7050903516 |

The direct small check uses only standard Python. The larger CSV replay uses NumPy to group populations by the index modulo each prime. The independent full-range extension enumerates every allowed shift using periodic arrays in strips. All five stop decisions hold by the simpler upper bound $\log q<0.7\,\mathrm{bitlength}(q)$. The calculations do not assume eventual monotonicity of any normalized price.

## Integrating the signed comparisons

[SHIFT.THM002](../Chapters/Shifts.md#SHIFT.THM002) uses the uniform logarithmic comparison already proved in [STOP.THM001](../Chapters/Static.md#STOP.THM001). Applying the rough-number law at the actual last prime supplies the Buchstab factor. The [prime endpoint argument](../Chapters/Static.md#STOP.THM006) then raises the necessary normalized lower limit after any valid subtraction from $200/427$ to $1/2$. This gives no upper estimate.

[SHIFT.THM003](../Chapters/Shifts.md#SHIFT.THM003) bounds the absolute error for the normalized completed twin count. The choice of the splitting point balances the relative sieve error and the quadratic losses. After exponentiation the small remaining population cancels the reciprocal loss in the absolute error. At a crossing both terms are small in absolute units, so a relative estimate cannot be inferred. Convergence of the signed price to zero remains open.
