# A guide to the proofs · FINOGA

**Which results should a reader meet first, and which deserve the most care during a revision?** A widely used lemma can support much of the book. A theorem at the end of a proof may have no later users and still decide the question on a whole family of windows. This editorial guide keeps the two judgments separate.

[All 1,015 ranked results](RankingIndex.md) · [Data and proof links](ranking.tsv) · [Individual judgments](ranking-judgments.tsv) · [Source comparisons](ranking-sources.tsv) · [Rebuild instructions](#reproduction)

[Manual review of the leading proofs](RankingReview.md) · [Five manuscript rankings](SourceRanking.md)

## The reader’s route

**An example to read before sorting.** On [six centres](../Edition/Chapters/Transport.md#L275), the separate mirror and signed bounds cost $5/3$ and $13/9$. Taking the tighter bound on each common charge gives $5/6$ and proves survival. This calculation is a proposition, so filtering for the highest ranked theorems alone would miss it.

Start with the three FINOGA questions. Which observations can we exchange under the stated law? Which quantities must those exchanges conserve? Which permutations are actually available on the arithmetic volume? The selections below follow these questions. Their order has no effect on a score.

**Use** and **power** in the tables are ranks among all 344 lemmas and 671 theorems. First place is 1. Equal scores share a rank, so two entries tied for first leave the next rank at 3. Follow a result ID to the statement and check its hypotheses. The problem behind a proved bound may remain open.

### Which symmetries actually force Haar?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [CH01.LEM001](../Chapters/CH01.md#L67) | 1 | 1 | Fix the CRT coordinates and the available lifts before changing resolution. |
| [FINOGA.LEM001](../Edition/Chapters/Finoga.md#L23) | 739 | 120 | Classify the unit orbits. A multiplier preserving the twin predicate has extra restrictions. |
| [CH13.THM001](../Chapters/CH13.md#L122) | 20 | 1 | Identify the mass conserved by moves on a component. Direction can block delivery. |
| [FINOGA.THM001](../Edition/Chapters/Finoga.md#L33) | 75 | 1 | On an odd prime clock two distinct mirrors generate a full translation. Their defects bound event bias. |
| [PIVOT.LEM001](../Edition/Chapters/Pivots.md#L29) | 297 | 1 | Split cell pairs at the uniform weight. The within-part differences measure how much the mean defect exceeds total variation. |
| [PIVOT.THM001](../Edition/Chapters/Pivots.md#L50) | 384 | 1 | Locate the perfect pivot on the accessible clock, even after an incomplete turn. |
| [LOGICFLOW.THM009](../Edition/Inserts/CH27.CONJ001.md#L1) | 843 | 1 | Check when recurring permutations determine the weights. Only the proved formula (133a) from the conjecture heading is used. |

### Which window have we observed?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [FINOGA.THM003](../Edition/Chapters/Finoga.md#L173) | 535 | 1 | Read all pass probabilities through a chosen order. The first broken exchange has an exact cost even with adaptive questions. |
| [FINOGA.THM004](../Edition/Chapters/Finoga.md#L227) | 739 | 120 | The two boundary words classify every nearby shift that preserves the observed counts. |
| [CH06.LEM001](../Chapters/CH06.md#L62) | 20 | 1 | Identify the independent choices before taking a product of local cancellations. |
| [CH08.THM011](../Chapters/CH08.md#L1297) | 535 | 120 | Separate the pooled ternary residue from its conditional law at a fixed bit length. |
| [LAUNCH.THM001](../Edition/Inserts/CH08.THM011.md#L1) | 843 | 120 | A swap with a fresh uniform answer is almost perfectly distinguishable once the height travels with the record. |

### What can an exchangeable observation predict?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [CH23.LEM009](../Chapters/CH23.md#L1796) | 51 | 1 | Specify a hidden row and independently relabel the draws. Passing to infinitely many exchangeable bits needs consistency at every length. |
| [FTR.LEM001](../Edition/Chapters/Transport.md#L11) | 75 | 120 | Separate the probabilities of actual words from the signed weights used to represent them. |
| [FTR.THM001](../Edition/Chapters/Transport.md#L38) | 297 | 1 | Reading an entire shuffled row has an exact minimum cost depending on both its length and its count. |
| [FTR.THM002](../Edition/Chapters/Transport.md#L61) | 617 | 120 | Distinguish the square-root scale for a signed representation from the longer range for word frequencies. |
| [FTR.THM003](../Edition/Chapters/Transport.md#L113) | 617 | 465 | Pooling may cancel signs. Uniformly central count support still leaves an exponential cost. |
| [WIDE.LEM001](../Edition/Chapters/Wide.md#L37) | 535 | 120 | Build one polynomial ticket for every occupied count. Its price survives cancellation between neighbouring counts. |
| [WIDE.THM002](../Edition/Chapters/Wide.md#L126) | 843 | 465 | An exponential cost survives every weighting of the complete Legendre interval on the fixed set of prime clocks. |
| [PREC.THM001](../Edition/Chapters/Precision.md#L11) | 739 | 1 | Exact multiplicities prevent cancellation on the uniform volume and recover the full exponent. |
| [FTR.THM004](../Edition/Chapters/Transport.md#L146) | 739 | 120 | Adding a bit at one fixed integer preserves the old named answers. The anonymous law changes. |
| [CH05.THM002](../Chapters/CH05.md#L584) | 1 | 465 | Use the actual angular discrepancy estimate for the specified moving prime list. |
| [CH23.THM010](../Chapters/CH23.md#L1939) | 218 | 465 | Pass from a bound on a row of angles to predictions for repeated readings under the stated partition limits. |

### What can be recovered from a count?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [ANSWER.THM001](../Edition/Inserts/CH27.COR011.md#L1) | 535 | 120 | Keep the binary answer and exchange the actual digit with a fresh one. Test the decrease of disagreement. |
| [ANSWER.THM002](../Edition/Inserts/CH27.COR011.md#L26) | 739 | 1 | Follow the marked path. The other children must share an integer number of votes. |
| [ANSWER.THM003](../Edition/Inserts/CH27.COR011.md#L71) | 739 | 1 | After orienting the line counts by the given total, look for a rectangle whose diagonals can be exchanged. |
| [PROBE.LEM001](../Edition/Chapters/Profiles.md#L9) | 617 | 120 | Pooling the two directions of a boundary crossing can hide every exchange defect. Retaining a label separates the signs. |
| [PROBE.THM001](../Edition/Chapters/Profiles.md#L45) | 617 | 120 | Choose the label and the far endpoint so the exchange defect is the physical twin fraction. This recovers the conserved numerator in every filtered history. |
| [PROBE.LEM002](../Edition/Chapters/Profiles.md#L87) | 843 | 1 | Recover a mask from a labelled count at every launch when one prime supplies a zero on each orbit. |
| [NOISE.LEM001](../Edition/Chapters/Fluctuations.md#L9) | 297 | 120 | Write the variance at a given length as a positive sum indexed by divisors. |
| [PROBE.THM002](../Edition/Chapters/Profiles.md#L126) | 843 | 120 | Prescribe a square-scale length before choosing masks. A small budget and polynomial period still permit large count errors of both signs. |
| [PROBE.LEM003](../Edition/Chapters/Profiles.md#L170) | 739 | 1 | Balance all cyclic lengths simultaneously by rounding a linear prefix count. |
| [PROBE.THM003](../Edition/Chapters/Profiles.md#L185) | 843 | 1 | Identify the only products on several active clocks whose greatest error is exactly one site. |

### How much can simultaneous voids share?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [SCAN.LEM001](../Edition/Chapters/Scans.md#L28) | 384 | 1 | Extend a pair of exchangeable bits to any prescribed length. The next arithmetic probe can still break the symmetry. |
| [SCAN.THM001](../Edition/Chapters/Scans.md#L60) | 617 | 120 | Bound the surviving mass from the rises of a folded weight and the longest spacing on the wheel. |
| [SCAN.LEM002](../Edition/Chapters/Scans.md#L97) | 297 | 120 | Charge a loss to a portion of the list using a conditional estimate valid after every earlier history. |
| [SCAN.THM002](../Edition/Chapters/Scans.md#L129) | 218 | 120 | Combine these estimates on one address. The best bound from the interval constraints subtracts each repeated prime capacity. |
| [SCAN.THM003](../Edition/Chapters/Scans.md#L176) | 114 | 465 | A void and a count of one thousandth require different margins. Sieve each new class on its own progression. |

### What can the next prime distinguish?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [CELL.LEM001](../Edition/Chapters/Cells.md#L23) | 617 | 120 | Fit all earlier tests inside one progression, including the endpoint of the allowed prime range. |
| [CELL.THM001](../Edition/Chapters/Cells.md#L39) | 843 | 465 | Read residues of one survivor. Bound the error on every branch and the cost of exchanging leaves. |
| [CHOICE.THM001](../Edition/Chapters/Choices.md#L23) | 455 | 120 | Move to a uniform address. At free answers maximize, at charged answers average. A tilt gives the exact partial price. |
| [CHOICE.LEM001](../Edition/Chapters/Choices.md#L70) | 535 | 465 | Spend part of the permitted margin on a longer prefix. |
| [CHOICE.THM002](../Edition/Chapters/Choices.md#L88) | 455 | 465 | Permit late changes even after the whole address has been disclosed. The uniform tail price survives. |
| [CHOICE.THM003](../Edition/Chapters/Choices.md#L147) | 455 | 465 | Couple each reply to a fresh uniform answer. A forced void requires many broken exchanges along the observed path. |

### Which labels can still be exchanged after a prime strike?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [SIGN.THM001](../Edition/Chapters/Signs.md#L28) | 535 | 465 | Reflect the two coefficient rows. At a broken endpoint compute the exact price of exchanging the fully labelled records. |
| [SIGN.THM002](../Edition/Chapters/Signs.md#L76) | 739 | 120 | Condition on the endpoint passing. The divisor controlling the variance changes its inclusion probabilities. |
| [SIGN.THM005](../Edition/Chapters/Signs.md#L197) | 739 | 120 | Hide any set of sufficiently late prime labels. The peak of a Poisson law gives the visible share and its complement gives even the first lost mass. |
| [THIN.LEM001](../Edition/Chapters/Thinning.md#L24) | 455 | 1 | Recover the full group on surviving labels by inverting the inclusion probabilities. |
| [THIN.THM001](../Edition/Chapters/Thinning.md#L61) | 297 | 120 | Replace the clocks in reverse order. A variance difference plus a calculable correction controls the law of the entire subset. |
| [THIN.THM002](../Edition/Chapters/Thinning.md#L154) | 384 | 465 | Use the pair bound on the actual survivors of any prescribed prefix for the shifted exponential rows. |
| [THIN.THM003](../Edition/Chapters/Thinning.md#L218) | 843 | 120 | A growing prefix is necessary and sufficient on an active row. A bounded prefix can hide its defect from any one swap. |
| [LABEL.LEM001](../Edition/Chapters/Labels.md#L25) | 617 | 120 | Recover a signed change of mass from each pair of strike probabilities. The cost of the remainder starts with triples. |
| [LABEL.THM001](../Edition/Chapters/Labels.md#L89) | 617 | 465 | A fixed subset event has a uniform estimate. Retaining the centred expression keeps enough precision for one name. |
| [LABEL.THM002](../Edition/Chapters/Labels.md#L187) | 739 | 465 | For a prescribed permutation add the changes of the pair entries and their row sums. |
| [LABEL.THM003](../Edition/Chapters/Labels.md#L229) | 617 | 120 | Choose the labels to move. A random cycle reaches the leading bound on any fixed positive share. |

### What can a boundary tell us?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [TARIFF.LEM001](../Edition/Chapters/Tariffs.md#L9) | 20 | 120 | Reduce a progression to its accessible clock before pricing a void. |
| [CH14.THM001](../Chapters/CH14.md#L94) | 51 | 120 | Turn a weighted interior count into an oriented boundary sum and track the signs. |
| [FOLD.THM001](../Edition/Inserts/CH14.THM001.md#L1) | 384 | 1 | Choose the two mirrors before inspecting the histogram. For twins the same two pivots work at every odd prime. |
| [FOLD.THM002](../Edition/Inserts/CH23.THM031.md#L1) | 617 | 1 | Assign two labels before choosing the cheaper mirror allowance. Common rounding makes the best split integral. |
| [GAIN.THM001](../Edition/Inserts/CH10.THM002.md#L1) | 535 | 120 | Price a fresh-digit exchange by the entropy increment, with the entire old label retained. |
| [CH23.THM031](../Chapters/CH23.md#L4571) | 161 | 1 | On one observation tree, measure exactly what additional discrepancy a split exposes. |
| [CH23.THM032](../Chapters/CH23.md#L4616) | 297 | 1 | Convert failures of permutation invariance into predictive error with sharp constants at each uniform split. |
| [CH23.THM033](../Chapters/CH23.md#L4658) | 535 | 120 | Transport the bound to a physical lattice or diagonal. The reference lives on the reachable coset. |
| [CH23.THM045](../Chapters/CH23.md#L5534) | 75 | 1 | Charge what two observations share before adding their information costs. |
| [TARIFF.THM003](../Edition/Chapters/Tariffs.md#L124) | 617 | 1 | Test a proposed uniform estimate against an explicit empty half-period with few taboos. |

### Can every twin be lost at the physical origin?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [FINOGA.THM002](../Edition/Chapters/Finoga.md#L69) | 161 | 120 | Use the actual surviving mass at each strike. Sum each loss with its remaining reference factors. |
| [PIVOT.THM002](../Edition/Chapters/Pivots.md#L76) | 617 | 120 | Group the old survivors into arcs. Count how much cancellation the low labels can force at the next prime. |
| [CH25.LEM002](../Chapters/CH25.md#L212) | 6 | 120 | Bound the number of early survivors that any one later prime can delete. |
| [EXCH.THM002](../Edition/Chapters/Exchange.md#L140) | 161 | 465 | Find one common population with simultaneous biases, keeping the allowed prime list visible. |
| [ALIGN.THM002](../Edition/Chapters/Alignment.md#L135) | 455 | 465 | Follow the extra primes required on opposite sides under a void. |
| [REUSE.THM005](../Edition/Chapters/Reuse.md#L331) | 297 | 120 | On a filter retaining every twin, count single hits and pair intersections after the same deletions. |
| [ZERO.THM001](../Edition/Chapters/Zero.md#L21) | 161 | 465 | Every history preserves one sum. Its vanishing is the twin-free condition itself. |
| [ZERO.THM004](../Edition/Chapters/Zero.md#L158) | 739 | 465 | Measure information in an actual large family of factors. Exchanging these factors differs from querying prime names. |
| [FACT.THM001](../Edition/Chapters/Factors.md#L46) | 617 | 1 | Extend a shuffle of three factors. A balanced list attains both positive distances. |
| [FACT.THM002](../Edition/Chapters/Factors.md#L125) | 617 | 1 | Permit negative coefficients. The exact cost at each length survives mixing with constant words. |
| [FACT.THM003](../Edition/Chapters/Factors.md#L184) | 617 | 465 | Draw an incidence. The marked cost recovers the conserved sum when the full population size is known. |
| [READ.LEM002](../Edition/Chapters/Readings.md#L37) | 739 | 465 | Treat the two nested lists in their own departure orders. This variance concerns random readings of the physical lists. |
| [READ.THM001](../Edition/Chapters/Readings.md#L64) | 843 | 465 | Quantify how rare a costly address is even though the arithmetic address must be costly at a crossing. |
| [PART.THM001](../Edition/Chapters/Partners.md#L118) | 455 | 465 | With a large surviving population, a price near the bound specifies the distribution of prime names. |
| [PART.THM002](../Edition/Chapters/Partners.md#L187) | 739 | 120 | Keep only the scales of two readings. A switch of their partners becomes detectable under the two stated lower bounds. |
| [HEIGHT.THM001](../Edition/Chapters/Heights.md#L56) | 617 | 465 | Measure how cheaply one polynomial can describe the chosen residues. The same list must satisfy both square budgets. |
| [ZERO.THM005](../Edition/Chapters/Zero.md#L274) | 843 | 1008 | A chain of witnesses certifies a finite parameter range. Its last endpoint leaves the unbounded question open. |

### Which part survives in a different problem?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [ROLE.THM001](../Edition/Inserts/CH24.LEM008.md#L1) | 739 | 465 | Swap the retained and ambient draws. Seeing the pair of residues gives three sharp rates of recovery. |
| [COORD.THM001](../Edition/Inserts/CH25.THM005.md#L82) | 843 | 465 | Compare a common integer shift with one redraw through the entire Goldbach block. Follow the total as its bias changes sign. |
| [CH03.THM002](../Chapters/CH03.md#L247) | 1 | 120 | Move to the ACV tree. First hits require a unique legal address and a specified root. |
| [CH07.THM010](../Chapters/CH07.md#L1311) | 455 | 465 | On the prescribed ray read the aperiodic stopping sequence through its compatible clocks. |
| [INDEX.LEM001](../Edition/Chapters/Indices.md#L22) | 535 | 1 | Add one prime. Identical columns preserve the full law of success. Identical column masses suffice once the other digits are erased. |
| [MATCH.LEM002](../Edition/Chapters/Matching.md#L34) | 297 | 120 | Mark changes of assignment around a cycle. Two orientations explain one observation. |
| [MATCH.THM001](../Edition/Chapters/Matching.md#L164) | 297 | 465 | Retain the repeat and cycle correction to get a relative matching probability even on unfiltered Fibonacci rows. |
| [COMPAT.THM001](../Edition/Chapters/Compatibility.md#L76) | 535 | 465 | Use the two possible Frobenius permutations to bound the primes asking for exactly the same digit. |
| [ORIENT.THM001](../Edition/Chapters/Orientations.md#L60) | 617 | 465 | Separate choices between private witnesses from simultaneous cycle reversals on a successful address. |
| [ORIENT.THM002](../Edition/Chapters/Orientations.md#L99) | 739 | 465 | Check uniqueness and mean multiplicity separately. Both need relative estimates. |
| [ORIENT.THM003](../Edition/Chapters/Orientations.md#L131) | 739 | 465 | Refresh each digit. The sum of exchange defects measures which primes cannot be released by any change of witnesses. |
| [CH25.THM024](../Chapters/CH25.md#L4528) | 455 | 465 | Carry one address through growing heights in the Mersenne and Fibonacci tests. Keep the physical origin separate. |
| [MF.LEM002](../Edition/Chapters/Forest.md#L163) | 218 | 465 | At one receiver fix the other exponents. Count exact valuations, including the overflow bin. |
| [MF.THM006](../Edition/Chapters/Forest.md#L378) | 297 | 465 | Keep the same short digits and test for a compatible lift. Each short tuple can pay only once. |
| [MF.LEM009](../Edition/Chapters/Forest.md#L491) | 617 | 120 | Keep the outcomes of every nested test together. Two thresholds at 117 detect much more under exchange when kept as a pair. |
| [MF.THM020](../Edition/Chapters/Forest.md#L544) | 843 | 120 | Hide the prime names. The draws are exchangeable in time while unequal sampling weights can still reveal the prime swap. |
| [MF.THM021](../Edition/Chapters/Forest.md#L1763) | 739 | 465 | Add a prime to the divisor. A collision of residues can attenuate the exchange of two earlier labels. |
| [MF.THM014](../Edition/Chapters/Forest.md#L1715) | 617 | 120 | Test whether fixed CRT projections can conceal increasing discrepancy in a growing forest. |
| [MF.THM022](../Edition/Chapters/Forest.md#L2245) | 739 | 465 | Count exceptions to the common length. Every large cyclotomic factor must find a receiver. |
| [MF.THM024](../Edition/Chapters/Forest.md#L2389) | 739 | 465 | For mixed lengths retain the row frequencies. The entropy cost comes from optimizing a common exponent. |
| [MF.THM018](../Edition/Chapters/Forest.md#L1949) | 739 | 1 | Return to one board. Optimizing the sampling weights cannot remove the atom where every test passes. |

### Can a shuffle preserve a strict inequality?

| Result | Use | Power | What the next argument can take from it |
|---|---:|---:|---|
| [ROB.THM002](../Edition/Chapters/Robin.md#L124) | 75 | 465 | Pay for truncation and log size on the same record. The prime product determines which side wins. |
| [EXCHG.THM004](../Edition/Chapters/Exponents.md#L361) | 535 | 465 | Ask one hidden prime repeatedly. The directing law separates changed heights from the arrival of the new prime. |
| [BLOCK.LEM001](../Edition/Chapters/Recursion.md#L16) | 384 | 465 | Remove the first primorial and shift the entire gain table before searching for records. |
| [OPT.THM002](../Edition/Chapters/Optima.md#L70) | 739 | 120 | Measure how much gain a rival of adjacent width can buy. At every other width concavity strengthens that comparison. |
| [OPT.THM003](../Edition/Chapters/Optima.md#L115) | 843 | 465 | At support optima, sum the change on old columns. The word length sets the scale of the observable loss. |
| [HARM.THM007](../Edition/Chapters/Harmonics.md#L51) | 617 | 465 | At one integer exchange two reports. A single flag retains the whole defect of the chosen set of primes. |
| [HARM.LEM002](../Edition/Chapters/Harmonics.md#L95) | 617 | 1 | With two zeros excluded, measure the exact cost of a signed mixture from the probability of two ones. |
| [HARM.THM008](../Edition/Chapters/Harmonics.md#L113) | 739 | 465 | Shuffling the reports keeps the strict comparison. The signed price difference loses one logarithm on records. |
| [HARM.THM009](../Edition/Chapters/Harmonics.md#L137) | 739 | 120 | Four positions suffice at every integer above 5040. At three, the example at 8192 already compares two equal prices. |
| [BAND.THM004](../Edition/Chapters/Bands.md#L90) | 843 | 465 | Allow random shifts of the starting point. Control their second moment to keep both limiting edges of the mean. |
| [CH26.THM019](../Chapters/CH26.md#L4329) | 384 | 979 | The proof of RH selects the positive branch. The scaled Robin margin has lower limit approximately 0.7822357068. |
| [CH27.THM010](../Chapters/CH27.md#L1869) | 455 | 1 | A common finite table can yield opposite answers under different orders of limits. |

## Editorial priorities

These are the first three Pareto layers out of 21. Within a layer the table puts recorded use first. For example, the CRT address lemma CH01.LEM001 supplies a common language for 163 direct users and settles the inverse construction at every finite resolution. A result can have much higher power than its use rank suggests. New chapters have had few opportunities to accumulate downstream references.

| Result | Title | Use | Power | Front | Scope | Conclusion |
|---|---|---:|---:|---:|---|---|
| [CH01.LEM001](../Chapters/CH01.md#L67) | Finite addresses and hereditary cylinders | 1 | 1 | 1 | general | criterion |
| [CH03.THM002](../Chapters/CH03.md#L247) | The ACV parent and the exact first-hit count | 1 | 120 | 2 | family | criterion |
| [CH01.THM002](../Chapters/CH01.md#L485) | Mixed energy at every order and a sharp integer lower bound | 20 | 1 | 2 | general | criterion |
| [CH02.LEM001](../Chapters/CH02.md#L49) | Faces, divisor intervals and true complements | 20 | 1 | 2 | general | criterion |
| [CH03.LEM001](../Chapters/CH03.md#L88) | Integer domains of arbitrary affine words | 20 | 1 | 2 | general | criterion |
| [CH03.THM001](../Chapters/CH03.md#L119) | Simultaneous constraints in the Diophantine atlas | 20 | 1 | 2 | general | criterion |
| [CH06.LEM001](../Chapters/CH06.md#L62) | Which independent directions cancel a character? | 20 | 1 | 2 | general | criterion |
| [CH13.THM001](../Chapters/CH13.md#L122) | The discrete arithmetic conservation theorem | 20 | 1 | 2 | general | criterion |
| [CH18.LEM001](../Chapters/CH18.md#L64) | The exact cost of a circular test | 20 | 1 | 2 | general | criterion |
| [CH05.THM002](../Chapters/CH05.md#L584) | Pointwise relative spectral Haarness with an improved exponent | 1 | 465 | 3 | family | estimate |
| [CH01.LEM003](../Chapters/CH01.md#L267) | Two ways to group the Fourier modes | 4 | 120 | 3 | general | identity |
| [CH10.LEM002](../Chapters/CH10.md#L286) | Entropy lost at the boundary of a segment | 51 | 1 | 3 | general | criterion |
| [CH23.LEM009](../Chapters/CH23.md#L1796) | The concealed integer is the mixing variable | 51 | 1 | 3 | general | criterion |

## How to read the ranks

### Use in the current manuscript

Read the graph from each result to the arguments that use it. Collapse multiple paths to the same downstream result. Keep original chapters, companion chapters and inserts in one graph. Assign an insert to the numbered chapter containing it. A named companion chapter has its own home. Ignore edges touching an open assertion for this calculation, including links that rely only on a proved intermediate equation under an open heading. The input column preserves the complete list.

| Contribution | Rule | Reason |
|---|---|---|
| Direct users | Binary digit count of the number of distinct direct users | Reward a proof that supplies inputs repeatedly. |
| Further users | Half the binary digit count, rounded down, of the additional reachable records | Indirect uses deserve less weight. A direct user stays direct even if there is another path. |
| Other homes | One point per different outside home among direct users, up to three | Measure cross-chapter reuse. |
| Subjects | One point per distinct subject among the result’s own atlas entries, up to two | Several charts on one subject count once. |
| Registered questions | Two points for being an explicit argument in at least one [formal question](formal-questions.tsv) | Give an endpoint credit even if no later proof cites it. |

Add the contributions. Zero has digit count zero. For example, four direct users, seven further users, one outside home, one subject and one registered question give $3+1+1+1+2=8$. In this inventory the highest use score is 17. A score can change when proofs move or references are added. It measures the documented structure of this book.

### Mathematical power within the hypotheses

Each [individual assessment](ranking-judgments.tsv) records an editorial choice of breadth and principal conclusion. The [full table](ranking.tsv) supplies the evidence passage, review location, chart labels and source location for checking the choice. Add the two point values. Scores measure what the stated conclusion can do under its assumptions. They do not measure originality, proof difficulty, numerical size or confidence in an open claim.

| Breadth | Points | Intended scope |
|---|---:|---|
| general | 3 | The method transfers across different volumes, laws or actions. |
| family | 2 | The principal payoff controls a specific arithmetic family across parameters. |
| restricted | 1 | The payoff is tied to a special regime or configuration within a family. |
| finite | 0 | A fixed example, search or explicit finite range. Its size alone cannot raise the breadth score. |

| Principal conclusion | Points | Editorial reading |
|---|---:|---|
| criterion | 4 | An exact test, classification, extremum or sharp scale. |
| obstruction | 4 | A decisive counterexample or exclusion of a proposed inference. |
| identity | 3 | A representation, conservation law or exact computation. |
| estimate | 3 | A quantitative bound, asymptotic or verified guarantee. |
| transfer | 3 | An explicit passage from one measurement to another. |
| reduction | 2 | A further input or unresolved alternative determines the payoff. |
| ingredient | 1 | A local construction or enabling step. |

A single label records the main use. A result may have more than one. For example, the complete-row extremum in FTR.THM001 applies to binary rows independently of the arithmetic producing them. The finite witness chain in ZERO.THM005 proves a very strong numerical statement on a fixed range. The second rating leaves its certified endpoint intact.

| Power score | Number of results |
|---:|---:|
| 7 | 119 |
| 6 | 345 |
| 5 | 514 |
| 4 | 29 |
| 3 | 8 |

### Reading the two scores together

A result belongs to the first Pareto layer if none has at least as many points on both scales and strictly more on one. Remove that layer and repeat. The two axes have no imposed exchange rate. Within one layer a choice between proofs depends on the question being asked. The score columns and ranks make that choice reversible.

## Coverage and proof status

The [full table](ranking.tsv) contains 1,770 unique registered headings. The 755 propositions, corollaries, examples, observations and conjectures are included with blank ranks. They retain their links and their roles in the graph. The original ledger supplies the register status of numbered results. **Companion** identifies a source register. Chart statuses describe questions, often several for one result. A refuted chart can record a proved counterexample. An open chart may accompany a necessary condition.

The [source map](ranking-sources.tsv) checks 276 primary passages and 746 declarations from five submitted manuscripts, including 357 explicit lemma and theorem occurrences there. It shows the review decision, destination and evidence for each. U and P in this file belong only to ranked destinations. A rejected or restricted source statement does not inherit the destination’s status or scores. Historical material can have no mathematical destination. Repetitions and replacements receive no extra votes in the rankings.

## Reproduction

Run the following from the repository root after the inventory and proof inputs are current.

~~~sh
python3 -B Tools/rank_finoga.py
python3 -B Tools/rank_finoga.py --check
~~~

For an offline search page beside an existing integrated reader, add the option below. The target book must already contain all the result and chart anchors. The page links to that file by name.

~~~sh
python3 -B Tools/rank_finoga.py --reader ../Build/Primorial_Theory.html
~~~

When adding or renaming a lemma or theorem, review its statement and record its ID, breadth, principal conclusion and exact title in [the judgments](ranking-judgments.tsv). Run the script again. It checks every heading, destination and assessment, the dependency order, all primary source hashes and the TeX declaration locations. The checks concern coverage and arithmetic of the rankings. The mathematical arguments still need individual review.
