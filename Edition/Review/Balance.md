# Tests on parents, late primes and arithmetic hosts

## A maximum over all measured sets

The physical mass of a reached point in [Chapter 11](../../Chapters/CH11.md) is proportional to $(3x+1)^{-s}$ for $s>1$. The root waits when the parent map is applied to it. Its empty address has horizontal count zero and V count zero. The waiting loop must contribute to the parent mass and must contribute zero to each reduced count.

- **CH11.PROP007.** Apply (51) first to each *bounded* tail indicator. The correction at 1 cancels on adding the loop. Only the births at depth $j$ enter the horizontal tail, and each of their completed terminal V rays has total mass $1/(1-d)$ times the mass of its birth. The vertical tail has only the crossing from $j-1$ with ratio $d$. For clipped counts, sum the indicators up to a finite cutoff. The limits follow on the probability side without interchanging an unbounded statistic with a signed difference.
- **CH11.COR007.** There is only one possible nonvertical child, including the root waiting loop. Thus the parent and the indicator of the V event reconstruct the endpoint. The conditional entropy accounts exactly for the loss. Positivity at 1 and certainty at 3 give the strict inequalities. For the height identity the density ratio is bounded above and bounded away from zero. At $s>1$ the remaining logarithmic moment converges by the integer comparison.
- **[MASS.THM007 and MASS.COR001](../Inserts/CH11.COR007.md).** Maximizing over the sign of the density difference is exact. The C parent threshold is finite because $4^{-s}+(3/4)^s<1$. Equality at a boundary point costs nothing whichever side is selected. The ratio at 1 is different from the one at 5, so the first binary grouping discards strictly positive divergence. A V child has its parent distributed as the original endpoint law, even at the root. This gives the weighted contrast in (M2). It measures the information about the binary V event. A complete last-letter observation could reveal more. For $t$ ancestors the conditional all-V law uses the complete branch $V^t$, so it has weight $d^t$ exactly. The displacement of a clipped length is bounded by $t$. No finite first moment is needed.

[balances.py](../Checks/balances.py) compares the signs using rational enclosures. In the finite experiments it sums entire terminal rays and retains only the horizontal children actually included in the sample. A discarded child changes the parent multiplier. Ten finite examples, three ancestor depths and 1,057 pointwise sign checks test the calculation. These tests complement the countable argument.

## Ordered packets and late strikes

[Seats](Seats.md) gives the ordered packet test for CH15.THM006 and distinguishes the numerical ordering from exact phase coverage.

For [TARIFF.COR001](../Chapters/Tariffs.md) and [PAIR.COR001](../Chapters/Prices.md) take $\delta=1/4.27=100/427$. The estimate $.003<R_w$ at the early cutoff is uniform over proper menus with at most two forbidden residues. The bound inside a single later residue class in (P1) only sees those menus through $w$. When $z>H$, apply this part of (P1) with cutoff $H$ and retain the original sieve for the rest. The estimate $V_z\gg V_w$ for the truncated product must not be used for arbitrary $z$. The later deletion argument needs only $V_z\le V_w$. Summing the class cap up to $H^{\delta+2\epsilon}$ uses a bounded reciprocal prime sum that tends to zero as $\epsilon$ decreases. Above this cutoff use the elementary count per residue. This prices the number of striking primes even without a distribution on starts. The bit estimate uses a different experiment. For consecutive gaps the early power is taken on the reserved progression length.

## Independent tests in the Mersenne Forest

[Chapter and proof](../Chapters/Forest.md). The internal experiment keeps donor lengths and receiver targets fixed, while the external experiment uses residue pairs at new primes. The actual tuple is deterministic in both.

- **MF.THM001.** The factor $b-1$ must be restored before reducing a repunit condition to a power. With $b=7,N=45$ the return lengths are 12 and 36. A full lap balances exactly. In every partial lap the Euclidian remainder gives error less than one for each return count.
- **MF.PROP001.** Each prime of the forbidden product blocks at most one odd prime index. A divisor of a prime-length repunit either has that exact order or is the index itself with valuation one. The repunit exceeds the index. This also covers composites as seeds.
- **MF.PROP002.** Test each prime separately. The donor at its own prime contributes zero. The terms of the two-adic sum are positive integers for odd exponents, giving the square criterion for odd $k$ and the two congruences modulo four when $k=2$.
- **MF.LEM002.** Keep the overflow bin before extracting the receiver coefficient. Two of 18 units at 3 give valuation exactly two. At 5 the length-three polynomial has no unit root, so the joint price at $N=45,k=2$ is infinite.
- **MF.EX001.** The exceptional second coordinates solve disjoint quadratics. Direct unit-pair counts give $4,26,124$ out of $36,900,15876$, respectively. Multiplication gives $403/16074450$ of the external volume. At $(5,3)$ the residual is $-12$, a rejection at all three primes. This describes the worked tuple. It has no implication of nonexistence for all tuples.

The same [finite check](../Checks/balances.py) verifies the return, coprimality, valuation, parity and filter calculations. The mixed-length obstruction for actual solutions remains open.
