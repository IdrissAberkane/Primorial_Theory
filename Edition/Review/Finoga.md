# FINOGA · From a permutation to a claim about a volume

[Opening](../Chapters/Census.md) · [Mathematics](../Chapters/Finoga.md) · [Historical sources](FinogaGiants.md) · [Finite mixtures](Transport.md) · [Full uniform window](TransportBottom.md)

## Reading the author's brief

The nine parts of the French note dated 21 December 2026 inform the following decisions. The supplied original is preserved with the working notes outside the repository. The reader receives a single argument with hypotheses attached.

| Part | Mathematical treatment | What remains to check when applying it |
|---|---|---|
| 1. Three perspectives | Identify the admissible arithmetic action, its conserved orbit masses and the law of an ordered observation. The [Giants](../Chapters/Giants.md) explain the analogy. | A common index or prime menu by itself implies no probability symmetry. |
| 2. Local mirrors | Use the total variation of the reversed ordered pair and measure it at every pivot. For a prescribed arc [two pivots suffice](../Inserts/CH14.THM001.md). | Partial exchanges can be perfect in an empty window. Signed representation of exchangeable words is a separate question. |
| 3. Haar | Average conditional reflections on each coordinate. Use a cylinder argument for the product over primes. | Squarefree moduli miss higher digits. Exact invariance on a proper orbit permits a nonuniform full law. |
| 4. Chinese Central Theorem | Read the strict menu below the square root and state the sampling law before anonymising any prime. | Changing the integer can change all old votes. At 49 seven is still absent. |
| 5. Recursion | Compare exact projection at fixed sites, insertion in a shuffled word and movement of the prior on sites. | Check FTR.COR001 and FTR.EX001 before assuming stationarity. A bound for fixed old coordinates need not be uniform in their number. |
| 6. Algebra | Use the additive clock's function algebra with inversion and record the signed change of the law as a cocycle. | An antipode is exact. A predictive law of local failures still needs additional input. |
| 7. Legendre window | Condition on the actual survivors. Bound the very same excess by either mirror loss or the signed price of a named hit. | A shuffled angular vote and an actual endpoint strike answer different questions. [Keeping the prime](../Inserts/CH18.THM002.md) can expose cancellations in the angular vote. |
| 8. Proposed tests | Compare the three physical menus at 210, 2310 and 30030. Compute an optimum over all strike orders, and a separate calculation where the two bounds jointly certify survival. | The [5,040 orders at 23](../Inserts/CH20.LEM001.md#FOLD.EX001) give another finite test. The unbounded question, including a uniform sufficient cost bound, stays open. |
| 9. Method | State each observing experiment, its symmetry group and the price of changing it. Transfer an estimate only after establishing the common event and measure. | A universal negentropic interpretation remains a question. |

## Direct review

* **FINOGA.EX001.** Translating starts to centres is a bijection. The pair law for the zero pivot has two equally weighted atoms. The pivot at one leaves one atom fixed and sends the other to a previously absent atom. The thirty-start calculation uses actual pairwise separations of the three allowed classes in a complete turn of 30.
* **FINOGA.LEM001.** CRT allows an arbitrary independent nonzero multiplier at each prime, so support of zero coordinates specifies the orbit. To preserve the product of twin masks, it is necessary and sufficient to preserve every local mask. This follows by projecting the nonempty product, including the prime two.
* **FINOGA.THM001.** The exchange identity counts each unordered unequal pair once via its midpoint. The product of reflections at distinct pivots generates the entire prime cycle. The two paths between the minimum and maximum imply the factor two in the variation estimate. If the strike consumes all mass, the crossing contribution is exact and the internal sum is minimized only by uniform weights on the fatal classes.
* **FINOGA.THM002.** The prediction and true survivor masses differ by the sum of conditional excesses with precisely the remaining reference factors. An order change redistributes those summands. The subset recurrence is valid because every prefix with the same set of tests retains exactly the same weights. The value after extinction is zero in subsequent charges.
* **FINOGA.COR001.** Resolve a fixed axis before the free-axis test. In the Gauss–Green argument, aggregation contracts the sum of absolute boundary differences. The direction must act by a generator on the observed clock. Apply the estimate to the updated weights including newly formed holes.
* **FINOGA.PROP001.** Independent coordinate replacements commute. Telescope using contraction. Marginal defects alone cannot bound the resulting joint discrepancy. The example modulo four explains the need for prime powers on the full profinite integers.
* **FINOGA.PROP002.** Check the coproduct, counit and antipode on functions. Inversion is the exact mirror. A shifted reflection generally does not fix zero. The discrepancy cocycle is the difference of two probability laws and its total mass is zero.

The [reread of Books IV–VII](MiddleFour.md) uses FINOGA.THM001 for the average over all pivots and FINOGA.THM002 for the ordering. Two new details matter. First, the two outside half-steps attain the sharp coefficients on a specified arc. Second, the true histograms giving the charges and the lower bounds passed to the next prime serve different purposes. At the final step of the example at 23, take the charge on 28 actual centres and apply it to a guarantee of 16.

The [reread of Books VIII–IX](LastTwo.md) asks what can be recovered when a new label becomes visible. The same collection of votes can be [split to choose a cheaper estimate](../Inserts/CH23.THM031.md#FOLD.THM002). The same two digits, exchangeable on their own, can become [distinguishable when the answer is kept](../Inserts/CH27.COR011.md#ANSWER.THM001). At the end, given the total number of failures, [two lists of mixed lines](../Inserts/CH27.COR011.md#ANSWER.EX002) suffice to locate every one. The total is an input to that calculation. The passage from an estimate on average to a bound at a prescribed origin is still the central difficulty.

### Additional checks on the interfaces

In FTR.THM003 the prefix of a central-band mixture can be nearly free at the fixed-count threshold. Conditioning an iid fair law on the central band perturbs its total variation by the excluded probability. Projection contracts that error and multiplication by the largest degree-$m$ coefficient still tends to zero at $m=\lfloor\sqrt{k}\rfloor$ for the band used there. This is compatible with the full-word exponential bound. In FTR.PROP002, taking the smaller majorant separately at every step is justified by the common conditional charge. Multiplying two estimated failure probabilities would require a further joint argument.

[Python](../Checks/finoga.py) checks all starting phases, both orders in the opening, small weighted event bounds and four-prime subset minima. [Lean](../Checks/finoga.lean) checks the finite mirror vector, the reflection and telescope identities, the two sums and all thirty-start origins. The [offline exercise](../Checks/finoga.cjs) tests the two readings of the same finite example. The signed representation proofs and analytic estimates are written arguments. The proof ranking is a reading guide and supplies no independent proof verification.
