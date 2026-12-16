# Primorial Theory · Theorem dependency ledger

[Proof audit](PROOF_AUDIT.md) · [Shared notation](Foundations/NOTATION.md) · [Master roadmap](ROADMAP.md) · [Record format](Templates/README.md)

## Manuscript claims

The live claim register is [claims.json](Ledger/claims.json). Each dependency points from the result to the claim it uses. The [forward references](Foundations/Edition/forward.tsv) give the outward and return routes, including the retired comparison. Imported references identify provenance. Only an explicit manuscript review can change the proof status.

| ID | Claim | Status | Uses | Lean |
|---|---|---|---|---|
| [CH01.LEM001](Chapters/CH01.md) | Finite addresses and hereditary cylinders | proved | — | partial |
| [CH01.LEM002](Chapters/CH01.md) | Independent coordinate symmetries | proved | CH01.LEM001 | partial |
| [CH01.THM001](Chapters/CH01.md) | The hereditary Primorial fractal theorem | proved | CH01.LEM001 | partial |
| [CH01.LEM003](Chapters/CH01.md) | Two ways to group the Fourier modes | proved | CH01.LEM001, CH01.THM001 | partial |
| [CH01.LEM004](Chapters/CH01.md) | Signed boundary charges and the cost of a broken symmetry | proved | CH01.LEM002, CH01.THM001 | partial |
| [CH01.PROP001](Chapters/CH01.md) | Intervals, nonunit steps and complete cycles | proved | CH01.THM001, CH01.LEM003 | partial |
| [CH01.PROP002](Chapters/CH01.md) | Additive boxes and the arithmetic of their faces | proved | CH01.LEM003, CH01.LEM004 | partial |
| [CH01.THM002](Chapters/CH01.md) | Mixed energy at every order and a sharp integer lower bound | proved | CH01.LEM001, CH01.LEM003, CH01.PROP001 | partial |
| [CH01.COR001](Chapters/CH01.md) | Which directions of an additive box cancel a joint interaction? | proved | CH01.THM002, CH01.PROP002 | partial |
| [CH01.THM003](Chapters/CH01.md) | The two equality laws for energy and information | proved | CH01.THM001, CH01.THM002, CH01.PROP001 | partial |
| [CH01.THM004](Chapters/CH01.md) | The affine Baker correspondence at every residual resolution | proved | CH01.LEM001, CH01.THM001, CH01.LEM003, CH01.LEM004, CH01.PROP001, CH01.THM002 | partial |
| [CH01.LEM005](Chapters/CH01.md) | A complete clock for the legal launch positions | proved | CH01.THM004, CH01.PROP001 | partial |
| [CH01.PROP003](Chapters/CH01.md) | Gödel addresses and the fixed-schedule ACV fractal | proved | CH01.THM004 | partial |
| [CH02.LEM001](Chapters/CH02.md) | Faces, divisor intervals and true complements | proved | CH01.LEM001 | partial |
| [CH02.LEM002](Chapters/CH02.md) | When two mirror instructions share a digit | proved | CH02.LEM001, CH01.LEM001, CH01.LEM002 | partial |
| [CH02.THM001](Chapters/CH02.md) | The Primorial symmetry algebra and the Peano successor | proved | CH02.LEM001, CH02.LEM002, CH01.LEM001, CH01.LEM002, CH01.LEM003 | partial |
| [CH02.LEM003](Chapters/CH02.md) | Conditional mirrors and the cost of seeing more digits | proved | CH02.THM001, CH01.LEM004 | partial |
| [CH02.THM002](Chapters/CH02.md) | The exact diamond count for an interval | proved | CH02.THM001, CH02.LEM003, CH01.PROP001 | partial |
| [CH02.COR001](Chapters/CH02.md) | The exact correction for repeated held residues | proved | CH02.THM002 | partial |
| [CH02.THM003](Chapters/CH02.md) | The two extremes of mirror loss | proved | CH02.THM001, CH02.THM002, CH02.COR001 | partial |
| [CH02.PROP001](Chapters/CH02.md) | Progressions, additive boxes and changed weights | proved | CH02.LEM003, CH02.THM002, CH01.PROP001, CH01.PROP002 | partial |
| [CH02.COR002](Chapters/CH02.md) | Almost every partial mirror separates the Legendre window | proved | CH02.THM003, CH02.LEM003 | partial |
| [CH02.THM004](Chapters/CH02.md) | Total loss over all lengths | proved | CH02.THM002, CH02.LEM001 | partial |
| [CH02.LEM004](Chapters/CH02.md) | Resolving a histogram by conductor and mirror parity | proved | CH02.THM001, CH02.THM002, CH01.LEM003 | partial |
| [CH02.THM005](Chapters/CH02.md) | Exact equipartition among the even mirror parities | proved | CH02.LEM004, CH02.THM002, CH02.THM004, CH01.LEM003, CH01.THM002 | partial |
| [CH02.PROP002](Chapters/CH02.md) | Prefix faces and the orientation of every launch column | proved | CH02.LEM001, CH01.THM004, CH01.LEM005, CH01.PROP003 | partial |
| [CH02.LEM005](Chapters/CH02.md) | Two physical paths from one ternary signature | proved | CH01.PROP003 | partial |
| [CH02.THM006](Chapters/CH02.md) | The alternating palindrome at every depth | proved | CH01.LEM005, CH02.PROP002, CH02.LEM005 | partial |
| [CH02.PROP003](Chapters/CH02.md) | The cost of complementing a word | proved | CH01.LEM005, CH02.PROP002, CH02.THM006 | partial |
| [CH03.LEM001](Chapters/CH03.md) | Integer domains of arbitrary affine words | proved | CH01.LEM001, CH01.THM004 | partial |
| [CH03.THM001](Chapters/CH03.md) | Simultaneous constraints in the Diophantine atlas | proved | CH03.LEM001, CH01.LEM001, CH02.LEM002, CH01.THM004 | partial |
| [CH03.PROP001](Chapters/CH03.md) | Radix addresses and the cost of a change of alphabet | proved | CH03.LEM001, CH03.THM001, CH01.LEM001 | partial |
| [CH03.LEM002](Chapters/CH03.md) | The two edges of the SG Pascal triangle | proved | CH03.PROP001 | partial |
| [CH03.THM002](Chapters/CH03.md) | The ACV parent and the exact first-hit count | proved | CH03.LEM001 | partial |
| [CH03.COR001](Chapters/CH03.md) | The rooted Gödel code and the joint binary suffix | proved | CH03.LEM001, CH03.LEM002, CH03.THM002, CH01.THM004, CH01.PROP003 | partial |
| [CH03.PROP005](Chapters/CH03.md) | The launch interval for a return below a binary ceiling | proved | CH01.THM004, CH02.LEM005 | partial |
| [CH03.PROP002](Chapters/CH03.md) | The exact addresses of 31 and 27 | proved | CH03.LEM001, CH03.THM001, CH03.LEM002, CH03.THM002, CH03.COR001, CH03.PROP005 | partial |
| [CH03.PROP003](Chapters/CH03.md) | The eight-V section closes exactly | proved | CH03.THM002, CH03.PROP002, CH03.COR001 | partial |
| [CH03.LEM003](Chapters/CH03.md) | Forced tails and the Mersenne ancestor | proved | CH03.LEM002, CH03.THM002, CH03.PROP002 | partial |
| [CH03.THM006](Chapters/CH03.md) | Every positive odd integer belongs to one pair of rails | proved | CH02.LEM005, CH03.THM002, CH02.PROP002, CH02.THM006 | partial |
| [CH03.THM003](Chapters/CH03.md) | Opposite changes on the same pair of reached points | proved | CH03.LEM002, CH03.THM002, CH03.LEM003 | partial |
| [CH03.LEM004](Chapters/CH03.md) | A bounded cost for continuing indefinitely | proved | CH03.THM002 | partial |
| [CH03.THM004](Chapters/CH03.md) | Relative arithmetic dimensionality and complexity inversion | proved | CH03.LEM002, CH03.THM002, CH03.PROP002, CH03.LEM004 | partial |
| [CH03.THM005](Chapters/CH03.md) | Reciprocal inversions in two fixed radix charts | proved | CH03.PROP001, CH03.LEM003, CH03.THM003, CH01.LEM001 | partial |
| [CH03.PROP004](Chapters/CH03.md) | An independent nine-step cost bound | proved | CH03.LEM002, CH03.THM002 | partial |
| [CH04.LEM001](Chapters/CH04.md) | The signed step and the complete digit action | proved | CH01.LEM001, CH01.LEM002 | partial |
| [CH04.THM001](Chapters/CH04.md) | The orbit spectrum at arbitrary prime powers | proved | CH04.LEM001, CH01.LEM005, CH01.LEM003 | partial |
| [CH04.LEM002](Chapters/CH04.md) | Orientation by opposite pairs and quadratic reciprocity | proved | CH04.LEM001 | partial |
| [CH04.THM002](Chapters/CH04.md) | Orientation at every precision | proved | CH04.LEM001, CH04.LEM002 | partial |
| [CH04.COR001](Chapters/CH04.md) | The sign of the Fourier relabelling | proved | CH04.THM002, CH04.LEM002, CH01.LEM001, CH02.THM001 | partial |
| [CH04.PROP001](Chapters/CH04.md) | The orientation inherited by a legal launch | proved | CH04.LEM001, CH04.THM001, CH01.THM004, CH01.LEM005, CH02.PROP002 | partial |
| [CH04.THM003](Chapters/CH04.md) | An exact period and the ternary digits retained by a numerical slice | proved | CH04.THM001, CH04.PROP001, CH01.PROP001, CH03.THM003 | partial |
| [CH04.LEM003](Chapters/CH04.md) | Weighted fibres and exact energy loss within a row | proved | CH01.LEM003, CH01.THM001 | partial |
| [CH04.THM004](Chapters/CH04.md) | Recursive spirality and spectral redistribution | proved | CH04.LEM001, CH04.THM001, CH04.LEM003, CH01.LEM003 | partial |
| [CH04.COR002](Chapters/CH04.md) | Fixed populations, longer populations and repeated splits | proved | CH04.THM004, CH01.LEM003, CH01.PROP001 | partial |
| [CH04.LEM004](Chapters/CH04.md) | The largest branch reads the orientation | proved | CH04.THM004, CH04.LEM002, CH01.LEM003 | partial |
| [CH04.THM005](Chapters/CH04.md) | The chord law and exact concentration | proved | CH04.LEM004, CH01.LEM003 | partial |
| [CH04.PROP002](Chapters/CH04.md) | The exact change of direction at an incomplete boundary | proved | CH04.THM004, CH04.LEM004, CH04.THM005, CH01.LEM003 | partial |
| [CH04.THM006](Chapters/CH04.md) | The orientation product with its boundary factor | proved | CH04.PROP002, CH04.LEM002 | partial |
| [CH04.COR003](Chapters/CH04.md) | Orientation on an exact prime-power conductor | proved | CH04.THM006, CH04.THM002, CH04.LEM002 | partial |
| [CH04.LEM005](Chapters/CH04.md) | A branch can be refined in any number of stages | proved | CH04.LEM004, CH04.THM004 | partial |
| [CH04.THM007](Chapters/CH04.md) | Exact folding of the infinite spectrum | proved | CH04.LEM005, CH04.THM004 | partial |
| [CH05.LEM001](Chapters/CH05.md) | From a row of angles to its centre and spin | proved | CH04.LEM001 | partial |
| [CH05.PROP001](Chapters/CH05.md) | CRT overshoot with an exact price for each prescribed tick | proved | CH01.LEM001 | partial |
| [CH05.COR001](Chapters/CH05.md) | A factorial saving for a window of allowed ticks | proved | CH05.PROP001 | partial |
| [CH05.LEM002](Chapters/CH05.md) | A Fourier inequality with a uniform interval endpoint | proved | CH05.LEM001, CH04.THM005 | partial |
| [CH05.LEM003](Chapters/CH05.md) | Finite shifts and the derivative tests | proved | — | partial |
| [CH05.LEM004](Chapters/CH05.md) | Resolving a prime sum into two geometries | proved | CH05.PROP001, CH05.LEM003 | partial |
| [CH05.PROP002](Chapters/CH05.md) | Audit of the archived bilinear estimate | proved | CH05.LEM003, CH05.LEM004 | partial |
| [CH05.THM001](Chapters/CH05.md) | The Chinese Central Theorem at the proposed rate | proved | CH05.PROP002, CH05.PROP001, CH05.LEM001, CH05.LEM002 | partial |
| [CH05.LEM005](Chapters/CH05.md) | A dual estimate for a reciprocal wave | proved | CH05.LEM003 | partial |
| [CH05.LEM006](Chapters/CH05.md) | Equal fractions and nearby fractions | proved | CH05.LEM004 | partial |
| [CH05.THM002](Chapters/CH05.md) | Pointwise relative spectral Haarness with an improved exponent | proved | CH05.LEM001, CH05.PROP001, CH05.LEM002, CH05.LEM004, CH05.LEM005, CH05.LEM006 | partial |
| [CH05.COR002](Chapters/CH05.md) | Spin confinement at every stopping point | proved | CH05.THM002, CH05.LEM001, CH05.PROP001 | partial |
| [CH05.LEM007](Chapters/CH05.md) | Cancellation over a range of reciprocal powers | proved | CH05.LEM003 | partial |
| [CH05.THM003](Chapters/CH05.md) | A joint Chinese Central Theorem for moving prime cutoffs | proved | CH05.LEM002, CH05.LEM004, CH05.LEM007, CH05.PROP001 | partial |
| [CH05.COR003](Chapters/CH05.md) | Prime-power layers and a pooled spectrum | proved | CH05.THM002, CH05.THM003, CH05.PROP001 | partial |
| [CH05.PROP003](Chapters/CH05.md) | The transition at the critical cutoff | proved | CH05.PROP001, CH05.THM003, CH05.COR003 | partial |
| [CH04.PROP003](Chapters/CH04.md) | Opposite turns on the ACV wheel | proved | CH01.LEM005, CH04.PROP001 | partial |
| [CH04.PROP004](Chapters/CH04.md) | Turns along a pure run from the midpoint | proved | CH03.THM003, CH04.PROP003, CH01.LEM005, CH04.PROP001, CH02.PROP003 | partial |
| [CH06.LEM001](Chapters/CH06.md) | Which independent directions cancel a character? | proved | CH01.LEM003, CH01.PROP002 | partial |
| [CH06.PROP001](Chapters/CH06.md) | Mixed radices on an interval and on a reached pair | proved | CH06.LEM001, CH01.THM004, CH01.LEM005, CH03.THM002 | partial |
| [CH06.LEM002](Chapters/CH06.md) | Precision through a prescribed suffix | proved | CH01.THM004, CH01.LEM005 | partial |
| [CH06.THM001](Chapters/CH06.md) | A legal exchange construction on any finite set of prime axes | proved | CH01.LEM005, CH04.PROP001, CH06.LEM001 | partial |
| [CH06.COR001](Chapters/CH06.md) | The two ACV cubes at fixed expenditure | proved | CH06.THM001, CH06.LEM001, CH03.THM002, CH06.LEM002 | partial |
| [CH06.PROP002](Chapters/CH06.md) | Conditioning an exchange box on legality | proved | CH06.LEM001, CH06.LEM002 | partial |
| [CH06.THM002](Chapters/CH06.md) | Reproduction and gain of precision | proved | CH06.LEM002, CH06.COR001 | partial |
| [CH06.LEM003](Chapters/CH06.md) | The sharp cost of a decreasing weight | proved | CH06.LEM002 | partial |
| [CH06.PROP003](Chapters/CH06.md) | Boundary terms in every dimension | proved | CH06.LEM003 | partial |
| [CH06.THM003](Chapters/CH06.md) | Physical cancellation for independent alphabets | proved | CH06.LEM001 | partial |
| [CH06.LEM004](Chapters/CH06.md) | The physical spread paid for by a legal reserve | proved | CH06.COR001, CH03.THM002 | partial |
| [CH06.THM004](Chapters/CH06.md) | Five binary switches are necessary and sufficient on a complete cube | proved | CH06.LEM001, CH06.COR001, CH06.THM003, CH06.LEM004 | partial |
| [CH06.COR002](Chapters/CH06.md) | Physical decay on the binary Double Hypercube | proved | CH06.COR001, CH06.LEM004, CH06.THM004 | partial |
| [CH06.THM005](Chapters/CH06.md) | Physical orientation on every outer face | proved | CH06.COR001, CH04.PROP001, CH06.LEM004, CH02.LEM005, CH02.THM006, CH02.PROP003 | partial |
| [CH06.THM006](Chapters/CH06.md) | The positive remainder after every complete direction cancels | proved | CH06.LEM001, CH06.THM003 | partial |
| [CH06.THM007](Chapters/CH06.md) | Compounded physical cancellation at growing precision | proved | CH06.COR001, CH06.THM005, CH06.THM006 | partial |
| [CH06.COR003](Chapters/CH06.md) | How much vertical cost buys a prescribed precision? | proved | CH06.THM007 | partial |
| [CH06.THM008](Chapters/CH06.md) | The Chinese Central Theorem on every divisor face | proved | CH02.LEM001, CH05.LEM001, CH05.THM002 | partial |
| [CH06.PROP004](Chapters/CH06.md) | What really contracts across overlapping faces | proved | CH06.THM008, CH06.LEM001 | partial |
| [CH06.COR004](Chapters/CH06.md) | Incidence accounting for a union | proved | CH06.THM006, CH06.THM004 | partial |
| [CH04.PROP005](Chapters/CH04.md) | The shortest arc containing a pure run | proved | CH04.PROP004, CH01.LEM005, CH04.PROP001 | partial |
| [CH04.THM008](Chapters/CH04.md) | The largest empty arc at almost all depths | proved | CH04.PROP005, CH04.THM001 | partial |
| [CH04.EX001](Chapters/CH04.md) | Following the integer 485 on the 243-tick wheel | proved | CH04.PROP003, CH04.PROP005 | partial |
| [CH04.EX002](Chapters/CH04.md) | All output phases on the first 27 launches | proved | CH01.LEM005, CH04.PROP001, CH04.PROP004 | partial |
| [CH07.LEM001](Chapters/CH07.md) | The two strips and the exact local scale | proved | CH01.THM004, CH04.PROP001 | partial |
| [CH07.THM001](Chapters/CH07.md) | The hereditary Baker theorem for a chain of carriers | proved | CH07.LEM001, CH03.LEM001 | partial |
| [CH07.PROP001](Chapters/CH07.md) | Joining two μ-arithmetics across a shared prime | proved | CH07.THM001, CH03.THM001 | partial |
| [CH07.COR001](Chapters/CH07.md) | Synchronized occupation and the boundary of addresses | proved | CH07.LEM001, CH03.THM002, CH06.PROP001, CH01.LEM005, CH02.LEM005 | partial |
| [CH07.PROP006](Chapters/CH07.md) | The binary cylinder of a mirror history | proved | CH03.THM006, CH07.COR001 | partial |
| [CH07.LEM002](Chapters/CH07.md) | A moving launch and a fixed-budget launch | proved | CH07.LEM001, CH01.LEM005, CH01.PROP001, CH04.PROP001, CH04.THM003, CH03.PROP005 | partial |
| [CH07.THM002](Chapters/CH07.md) | Independent residual digits at every intermediate stop | proved | CH07.LEM001, CH07.LEM002, CH06.LEM002 | partial |
| [CH07.LEM003](Chapters/CH07.md) | Stopping at a carrier resolution | proved | CH07.LEM001, CH01.PROP003 | partial |
| [CH07.THM003](Chapters/CH07.md) | First visits and the exact steering radius | proved | CH07.LEM001, CH07.LEM002, CH07.LEM003, CH07.COR001 | partial |
| [CH07.COR002](Chapters/CH07.md) | The last cell when at least one trit is requested | proved | CH07.THM003, CH04.PROP004 | partial |
| [CH07.PROP002](Chapters/CH07.md) | When only binary digits are requested | proved | CH07.THM003, CH07.COR002, CH07.LEM002 | partial |
| [CH07.THM004](Chapters/CH07.md) | An exact coverage criterion for fixed-width codes | proved | CH07.LEM001, CH03.PROP001 | partial |
| [CH07.COR003](Chapters/CH07.md) | Two disjoint dense components with the same code lengths | proved | CH07.THM004, CH07.THM003, CH07.LEM003 | partial |
| [CH07.THM005](Chapters/CH07.md) | Prepared Haar transport and its inverse | proved | CH07.LEM001, CH07.LEM002, CH07.LEM003, CH06.THM002 | partial |
| [CH07.LEM004](Chapters/CH07.md) | The exact finite-window boundary | proved | CH07.THM005, CH07.LEM003, CH01.PROP001 | partial |
| [CH07.THM006](Chapters/CH07.md) | The ACV window threshold at half the carrier precision | proved | CH07.LEM003, CH07.LEM004 | partial |
| [CH07.PROP003](Chapters/CH07.md) | The transition profile and the cost of a uniform guarantee | proved | CH07.THM006, CH07.LEM004 | partial |
| [CH07.LEM005](Chapters/CH07.md) | Permanent erasure on a shared inverse path | proved | CH07.LEM003, CH07.LEM001 | partial |
| [CH07.THM007](Chapters/CH07.md) | Exact periodic contraction of inverse distributions | proved | CH07.LEM005, CH07.LEM002 | partial |
| [CH07.COR004](Chapters/CH07.md) | Mixing at finite precision and on the full product | proved | CH07.LEM005, CH07.THM007, CH07.THM005 | partial |
| [CH04.PROP006](Chapters/CH04.md) | The matrix of directed phase differences | proved | CH01.LEM005, CH04.EX002 | partial |
| [CH08.LEM001](Chapters/CH08.md) | Chronological transfer with a terminal condition | proved | — | partial |
| [CH08.THM001](Chapters/CH08.md) | The multidimensional Pascal–Muhammad equation | proved | CH08.LEM001 | partial |
| [CH08.PROP001](Chapters/CH08.md) | Mixed sections, simplex multiplicity and signed expenditure | proved | CH08.LEM001, CH08.THM001 | partial |
| [CH08.THM002](Chapters/CH08.md) | The phase and cost polynomial | proved | CH08.THM001, CH08.PROP001, CH07.LEM001, CH07.COR001 | partial |
| [CH08.COR001](Chapters/CH08.md) | Sharp continuation costs after a reserve of A actions | proved | CH08.THM002, CH07.LEM002 | partial |
| [CH08.LEM002](Chapters/CH08.md) | The two budget sums and the diagonal refinement | proved | CH08.PROP001, CH01.PROP003, CH07.LEM001, CH07.LEM002, CH07.COR001 | partial |
| [CH08.THM003](Chapters/CH08.md) | An exact one-V overlap law and a budget padding theorem | proved | CH08.THM002, CH08.LEM002, CH08.COR001, CH07.COR001 | partial |
| [CH08.PROP002](Chapters/CH08.md) | Where the average first exceeds one | proved | CH08.LEM002 | partial |
| [CH08.THM004](Chapters/CH08.md) | Reference weights, complete refinements and the two balances | proved | CH08.LEM002, CH08.PROP001, CH07.LEM001 | partial |
| [CH08.LEM003](Chapters/CH08.md) | A logarithmic bound for the affine height loss | proved | CH08.PROP001, CH07.COR001 | partial |
| [CH08.PROP003](Chapters/CH08.md) | Cutting a numerical band without cutting the trajectory | proved | CH08.THM002, CH08.LEM003, CH07.LEM002 | partial |
| [CH08.LEM004](Chapters/CH08.md) | The rational series of a mixed arithmetic schedule | proved | CH08.THM001, CH08.THM002, CH07.THM002, CH07.LEM002 | partial |
| [CH08.THM005](Chapters/CH08.md) | Exact balance on complete budget blocks and periodic phase differences | proved | CH08.LEM004, CH07.LEM002, CH07.LEM001 | partial |
| [CH08.COR002](Chapters/CH08.md) | Two arithmetic directions and the cost of counting the same integer twice | proved | CH08.THM005, CH08.LEM004, CH08.LEM001 | partial |
| [CH08.THM006](Chapters/CH08.md) | A finite comparison for every fixed direction pattern | proved | CH08.PROP001, CH08.THM005, CH08.LEM004, CH07.LEM002 | partial |
| [CH08.COR003](Chapters/CH08.md) | Constructing a balanced subfamily inside a section | proved | CH08.THM006, CH08.COR001, CH07.LEM002, CH07.COR001, CH06.COR001 | partial |
| [CH08.LEM005](Chapters/CH08.md) | A remainder polynomial for every endpoint fibre | proved | CH08.LEM001, CH08.LEM004, CH07.LEM001, CH07.LEM002 | partial |
| [CH08.THM007](Chapters/CH08.md) | Exact multiplicities in a three-direction atlas | proved | CH08.LEM005, CH08.PROP001 | partial |
| [CH08.COR004](Chapters/CH08.md) | Recovering the charts of 27 and 31 | proved | CH08.LEM001, CH08.LEM005, CH03.THM001, CH03.THM002, CH03.PROP002, CH07.COR001, CH07.LEM003, CH07.LEM002, CH06.PROP001 | partial |
| [CH08.PROP004](Chapters/CH08.md) | The single uninterrupted diagonal | proved | CH08.LEM002, CH08.LEM003, CH07.LEM002, CH07.COR001 | partial |
| [CH08.THM008](Chapters/CH08.md) | Exact periodic differences in physical binary bands | proved | CH08.THM005, CH08.THM006, CH08.LEM003, CH08.PROP003, CH07.COR001, CH08.LEM004, CH06.PROP001, CH07.LEM001, CH07.LEM002, CH07.LEM003 | partial |
| [CH08.THM009](Chapters/CH08.md) | Physical Hurwitz balance at every fixed depth | proved | CH08.THM008, CH08.THM005, CH08.LEM003 | partial |
| [CH08.LEM006](Chapters/CH08.md) | From letter counts to an exact run kernel | proved | CH08.LEM004, CH08.LEM003, CH07.THM002 | partial |
| [CH08.THM010](Chapters/CH08.md) | What a colour bound buys at the working exponent | proved | CH08.LEM003, CH08.PROP003, CH03.THM002, CH07.COR001, CH08.LEM006 | partial |
| [CH04.THM009](Chapters/CH04.md) | Horizontal launches, vertical transfer and the two roots | proved | CH01.LEM005, CH04.EX002, CH04.PROP006, CH03.THM002 | partial |
| [CH04.COR004](Chapters/CH04.md) | A permanent loss in dyadic address mass | proved | CH04.THM009 | partial |
| [CH09.LEM001](Chapters/CH09.md) | Muhammad–Mountain at fixed horizontal depth | proved | CH07.COR001, CH07.LEM002 | partial |
| [CH09.THM001](Chapters/CH09.md) | The Fibonacci–Muhammad lower bound | proved | CH09.LEM001, CH07.COR001, CH08.LEM002, CH08.PROP002 | partial |
| [CH09.LEM002](Chapters/CH09.md) | Clearing unequal waiting periods with positive coefficients | proved | CH08.THM001, CH08.PROP001 | partial |
| [CH09.THM002](Chapters/CH09.md) | Generalized Fibonacci–Muhammad growth and its inverse | proved | CH09.LEM002 | partial |
| [CH09.COR001](Chapters/CH09.md) | Distinct births at simultaneous ternary and quinary precision | proved | CH07.LEM002, CH09.LEM002, CH09.THM002 | partial |
| [CH09.LEM003](Chapters/CH09.md) | Ordering the legal waits | proved | CH09.LEM001, CH07.COR001, CH08.COR001 | partial |
| [CH09.THM003](Chapters/CH09.md) | An ACV tribonacci bound with a horizontal cutoff | proved | CH09.LEM003, CH09.THM001, CH09.LEM002, CH09.THM002 | partial |
| [CH09.PROP001](Chapters/CH09.md) | The two launches for one target | proved | CH07.LEM002, CH07.THM003, CH09.LEM001 | partial |
| [CH09.THM004](Chapters/CH09.md) | The least universal budget for a single exchange | proved | CH09.PROP001, CH07.LEM002, CH08.COR003 | partial |
| [CH09.PROP002](Chapters/CH09.md) | Cutting each address at its last allotted V | proved | CH07.COR001, CH08.LEM002, CH09.LEM001 | partial |
| [CH09.THM005](Chapters/CH09.md) | The cost of independent observations | proved | CH09.PROP001, CH09.PROP002, CH09.THM004, CH07.THM003, CH07.LEM003, CH07.COR001, CH07.COR002, CH07.LEM002 | partial |
| [CH09.LEM004](Chapters/CH09.md) | The least wait is a recoverable digit | proved | CH07.LEM002, CH07.COR001, CH06.THM002, CH08.COR003 | partial |
| [CH09.THM006](Chapters/CH09.md) | The sharp price of gaining precision | proved | CH09.LEM004, CH07.LEM002, CH06.THM002, CH08.COR003, CH07.COR001 | partial |
| [CH09.PROP003](Chapters/CH09.md) | The exact time to a fresh phase | proved | CH09.THM006, CH09.LEM004, CH07.LEM002, CH03.PROP002 | partial |
| [CH09.LEM005](Chapters/CH09.md) | Numerical capacity and the backward block decoder | proved | CH07.COR001, CH03.THM002 | partial |
| [CH09.THM007](Chapters/CH09.md) | The eight-V extremum and the first tied maximum | proved | CH07.COR001, CH08.THM002, CH09.LEM005 | partial |
| [CH09.PROP004](Chapters/CH09.md) | The horizontal clock and the pincer staircase to 27 | proved | CH01.LEM005, CH07.COR001, CH09.LEM005, CH09.THM007, CH02.LEM005, CH03.PROP002 | partial |
| [CH09.LEM006](Chapters/CH09.md) | A local inequality for a finite set of horizontal choices | proved | CH07.COR001, CH09.PROP002 | partial |
| [CH09.THM008](Chapters/CH09.md) | A uniform reproduction factor of 29/10 | proved | CH09.LEM006, CH09.LEM001, CH09.PROP002, CH07.COR001 | partial |
| [CH09.LEM007](Chapters/CH09.md) | How much budget reaches the last half? | proved | CH07.LEM002, CH08.LEM003, CH08.PROP003 | partial |
| [CH09.THM009](Chapters/CH09.md) | A uniform height radius of order $K\log^2 K$ at fixed accuracy | proved | CH09.LEM007, CH08.PROP003, CH07.COR001 | partial |
| [CH09.THM010](Chapters/CH09.md) | A variational formula for the universal rate | proved | CH09.PROP002, CH09.LEM006, CH09.THM008, CH08.LEM002, CH07.LEM001, CH07.LEM002 | partial |
| [CH09.COR002](Chapters/CH09.md) | A fixed terminal phase has the same worst-case rate | proved | CH09.THM010, CH09.PROP001, CH09.PROP002, CH09.LEM001, CH07.LEM002 | partial |
| [CH09.PROP005](Chapters/CH09.md) | Buying many independent samples with a horizontal ceiling | proved | CH09.THM005, CH09.THM008, CH09.PROP002, CH08.LEM002, CH09.THM010, CH09.LEM006 | partial |
| [CH09.THM011](Chapters/CH09.md) | Sharp universal budgets for eight horizontal moves | proved | CH08.THM002, CH09.THM005, CH09.PROP001, CH07.COR001 | partial |
| [CH09.COR003](Chapters/CH09.md) | Exponential supply on the 27-phase wheel | proved | CH09.THM011, CH09.THM008, CH09.PROP002, CH09.THM005, CH07.COR001, CH09.THM007, CH09.THM010 | partial |
| [CH10.LEM001](Chapters/CH10.md) | Entropy of addresses, integers and observations | proved | — | partial |
| [CH10.THM001](Chapters/CH10.md) | The first principle of arithmodynamics | proved | CH10.LEM001, CH01.LEM001, CH01.LEM003 | partial |
| [CH10.PROP001](Chapters/CH10.md) | Dependence hidden by Haar marginals | proved | CH10.LEM001, CH10.THM001, CH01.LEM001 | partial |
| [CH10.THM002](Chapters/CH10.md) | The exact cost of a new digit | proved | CH01.THM001, CH10.LEM001, CH10.THM001, CH10.PROP001 | partial |
| [CH10.PROP002](Chapters/CH10.md) | Fixed populations and moving resolutions | proved | CH10.THM002, CH10.LEM001, CH10.THM001, CH01.PROP001 | partial |
| [CH10.LEM002](Chapters/CH10.md) | Entropy lost at the boundary of a segment | proved | CH01.PROP001, CH10.THM001 | partial |
| [CH10.COR001](Chapters/CH10.md) | Strict loss of normalized Haarness on a coprime progression | proved | CH01.PROP001, CH10.THM002, CH10.LEM002, CH10.THM001 | partial |
| [CH10.LEM003](Chapters/CH10.md) | What a transition forgets | proved | CH10.LEM001 | partial |
| [CH10.THM003](Chapters/CH10.md) | The second principle on a fixed Primorial | proved | CH10.LEM001, CH10.THM001, CH01.LEM002, CH10.LEM003, CH10.PROP001 | partial |
| [CH10.PROP003](Chapters/CH10.md) | Permutations and hidden choices | proved | CH10.LEM001, CH10.THM003, CH04.THM001, CH10.PROP001 | partial |
| [CH10.THM004](Chapters/CH10.md) | Which transitions obey the exact production law? | proved | CH10.LEM001, CH10.THM001, CH10.THM003 | partial |
| [CH10.LEM004](Chapters/CH10.md) | The gain from a direction depends on what is still observed | proved | CH10.LEM001, CH10.THM003, CH01.THM003, CH01.LEM001, CH10.THM001 | partial |
| [CH10.THM005](Chapters/CH10.md) | Sharp control by the chance of missing one direction | proved | CH10.LEM004, CH10.LEM001, CH10.THM001, CH10.THM003, CH10.PROP001 | partial |
| [CH10.COR002](Chapters/CH10.md) | A sharper rate when all low-order marginals are Haar | proved | CH10.LEM004, CH10.THM005, CH10.LEM001, CH01.LEM001, CH10.PROP001, CH10.THM001 | partial |
| [CH10.PROP004](Chapters/CH10.md) | The entropy decay rate after pooling schedules | proved | CH10.LEM004, CH10.THM005, CH01.LEM003, CH10.THM001 | partial |
| [CH10.COR003](Chapters/CH10.md) | The entropy gained on a vertical ACV ray | proved | CH04.THM009, CH10.PROP003, CH10.THM001, CH01.LEM005, CH10.LEM001 | partial |
| [CH10.LEM005](Chapters/CH10.md) | A balanced core can survive an entropy loss | proved | CH10.THM001, CH06.THM002, CH03.THM002, CH10.LEM001 | partial |
| [CH10.THM006](Chapters/CH10.md) | Sharp relative entropy bounds in both directions | proved | CH10.LEM001, CH10.LEM005 | partial |
| [CH10.PROP005](Chapters/CH10.md) | Exact finite capacity and fixed population size | proved | CH10.THM006, CH10.LEM005 | partial |
| [CH10.COR004](Chapters/CH10.md) | Entropy guaranteed after selecting legal suffixes | proved | CH06.THM002, CH10.THM001, CH10.THM006, CH10.PROP005 | partial |
| [CH10.LEM006](Chapters/CH10.md) | The input law seen by a transported address | proved | CH07.LEM003, CH07.THM005, CH07.LEM001 | partial |
| [CH10.THM007](Chapters/CH10.md) | Exact relative entropy balance for Baker regeneration | proved | CH10.LEM006, CH10.LEM001, CH10.THM001, CH10.LEM003 | partial |
| [CH10.PROP006](Chapters/CH10.md) | Sharp transmission of the last trit | proved | CH10.LEM006, CH10.THM001, CH07.LEM001, CH07.LEM003, CH07.THM005, CH10.THM007 | partial |
| [CH10.COR005](Chapters/CH10.md) | What unit total mass permits | proved | CH10.PROP006, CH10.LEM006, CH10.THM001, CH07.LEM001 | partial |
| [CH10.PROP007](Chapters/CH10.md) | The phase mean as a difference of entropies | proved | CH08.LEM002, CH08.THM003, CH10.LEM001, CH10.THM001 | partial |
| [CH10.COR006](Chapters/CH10.md) | Persistent first-trit bias above the phase threshold | proved | CH10.PROP007, CH08.PROP002, CH10.LEM001, CH07.LEM001, CH10.THM001 | partial |
| [CH10.LEM007](Chapters/CH10.md) | The complete layers and the residual count | proved | CH04.THM009, CH01.LEM005, CH10.THM001 | partial |
| [CH10.THM008](Chapters/CH10.md) | Joint distribution of inverse launch positions | proved | CH10.LEM007, CH01.LEM005, CH04.THM009 | partial |
| [CH10.THM009](Chapters/CH10.md) | The limiting occupancy law of a complete signed lap | proved | CH10.LEM007, CH10.THM008 | partial |
| [CH10.COR007](Chapters/CH10.md) | The exact precision criterion for horizontal launches | proved | CH10.LEM007, CH10.THM009, CH10.THM001 | partial |
| [CH10.THM010](Chapters/CH10.md) | Transfer from horizontal launches to consecutive vertical positions | proved | CH10.THM009, CH10.LEM007, CH10.COR003, CH04.THM009, CH10.THM001, CH10.COR007, CH04.COR004 | partial |
| [CH08.THM011](Chapters/CH08.md) | A Haar marginal with persistent information in the launch height | proved | CH04.THM009, CH08.PROP004, CH01.LEM005 | partial |
| [CH08.PROP005](Chapters/CH08.md) | Exact balance across consecutive heights of fixed-depth launches | proved | CH08.THM005, CH08.THM006, CH08.THM008, CH08.THM009, CH07.COR001 | partial |
| [CH08.THM012](Chapters/CH08.md) | No eventual exact balance at fixed expenditure | proved | CH08.THM002, CH07.COR001, CH01.LEM005 | partial |
| [CH08.COR005](Chapters/CH08.md) | What full coverage would predict for launch heights | proved | CH07.COR001, CH08.THM012, CH08.THM011 | partial |
| [CH08.THM013](Chapters/CH08.md) | All-depth transfer between endpoints and fresh launches | proved | CH08.PROP005, CH08.COR005, CH07.COR001 | partial |
| [CH11.LEM001](Chapters/CH11.md) | The legal address ensemble | proved | CH07.COR001, CH08.LEM001, CH08.THM001, CH08.THM002, CH10.LEM001, CH08.LEM003 | partial |
| [CH11.THM001](Chapters/CH11.md) | The arithmodynamic equations of state | proved | CH11.LEM001, CH10.LEM001 | partial |
| [CH11.PROP001](Chapters/CH11.md) | Which arithmetic means determine the fields? | proved | CH11.LEM001, CH11.THM001, CH10.LEM001 | partial |
| [CH11.COR001](Chapters/CH11.md) | The smallest budgets that separate the four fields | proved | CH11.LEM001, CH11.PROP001, CH11.THM001, CH07.COR001 | partial |
| [CH11.LEM002](Chapters/CH11.md) | The exact fixed-height section | proved | CH11.LEM001, CH11.THM001, CH08.COR001, CH10.PROP003, CH08.LEM003 | partial |
| [CH11.THM002](Chapters/CH11.md) | Strict entropy response of a compensated exchange | proved | CH11.LEM002, CH11.THM001, CH06.COR001, CH10.LEM001, CH11.LEM001, CH08.LEM003, CH07.LEM002 | partial |
| [CH11.PROP002](Chapters/CH11.md) | The leading cost of an incomplete lap | proved | CH11.THM002, CH06.LEM003, CH10.THM001 | partial |
| [CH11.COR002](Chapters/CH11.md) | The exponent that concentrates a timing packet | proved | CH11.THM002, CH11.PROP002, CH11.THM001, CH10.LEM001, CH10.THM001 | partial |
| [CH11.LEM003](Chapters/CH11.md) | A distribution on words with three activities | proved | CH11.LEM001, CH08.LEM002, CH08.THM004 | partial |
| [CH11.THM003](Chapters/CH11.md) | Inverting the equations of state and fixing either budget | proved | CH11.LEM003, CH11.THM001, CH08.THM004 | partial |
| [CH11.PROP003](Chapters/CH11.md) | Which starting trits are seen by a weighted word? | proved | CH11.THM003, CH08.THM004, CH10.LEM001, CH10.THM001, CH11.LEM003, CH08.LEM002 | partial |
| [CH11.COR003](Chapters/CH11.md) | A Haar input and a mass-selected input can have disjoint typical sets | proved | CH11.PROP003, CH11.LEM003, CH08.COR001, CH11.LEM001 | partial |
| [CH11.LEM004](Chapters/CH11.md) | The exact vertical susceptibility of a pattern | proved | CH11.LEM001, CH11.THM001, CH08.LEM004, CH08.COR001, CH07.COR001 | partial |
| [CH11.THM004](Chapters/CH11.md) | Every free wait suppresses phase error | proved | CH11.LEM004, CH07.LEM002, CH08.LEM004, CH09.THM009 | partial |
| [CH11.PROP004](Chapters/CH11.md) | The leading trit response and its cancellation | proved | CH11.LEM004, CH11.THM004, CH11.THM001 | partial |
| [CH11.COR004](Chapters/CH11.md) | The leading phase response survives physical weighting | proved | CH11.LEM004, CH11.THM004, CH11.PROP004, CH08.LEM003, CH11.LEM001 | partial |
| [CH11.LEM005](Chapters/CH11.md) | A physical cell is a mixture of geometric waits | proved | CH08.LEM006, CH11.LEM001, CH11.THM001, CH04.EX002, CH07.COR001, CH08.THM010 | partial |
| [CH11.THM005](Chapters/CH11.md) | Increasing the price of one internal wait shortens every internal wait | proved | CH11.LEM005, CH11.THM001 | partial |
| [CH11.PROP005](Chapters/CH11.md) | Successive orders of the affine response | proved | CH11.LEM005, CH11.THM005 | partial |
| [CH11.COR005](Chapters/CH11.md) | Certified error for the infinite physical mixture | proved | CH11.LEM005, CH11.PROP005, CH08.THM010 | partial |
| [CH11.LEM006](Chapters/CH11.md) | An exact increment at the next V | proved | CH11.LEM001, CH11.THM001, CH07.COR001, CH08.THM002, CH08.COR001 | partial |
| [CH11.THM006](Chapters/CH11.md) | The first infinite row would have a simple pole | proved | CH11.LEM006, CH09.THM007, CH09.THM010, CH07.COR001, CH09.THM008 | partial |
| [CH11.PROP006](Chapters/CH11.md) | Horizontal depth increases in stochastic order through thirteen Vs | proved | CH11.LEM006, CH09.THM007 | partial |
| [CH11.COR006](Chapters/CH11.md) | Reversal of the weighted response at seven Vs | proved | CH11.LEM006, CH11.PROP006, CH11.THM001 | partial |
| [CH11.LEM007](Chapters/CH11.md) | Incoming mass on the entire reached set | proved | CH03.THM002, CH07.COR001, CH11.LEM001 | partial |
| [CH11.THM007](Chapters/CH11.md) | Exact response of the two occupation cuts | proved | CH11.LEM007, CH11.LEM006 | partial |
| [CH11.PROP007](Chapters/CH11.md) | Tail fluxes without a moment assumption | proved | CH11.LEM007, CH11.THM007 | partial |
| [CH11.COR007](Chapters/CH11.md) | Entropy lost on passing to the parent | proved | CH10.LEM001, CH11.LEM007, CH11.PROP007 | partial |
| [CH11.LEM008](Chapters/CH11.md) | A first crossing converts growth into distinct integers | proved | CH03.THM002, CH07.COR001, CH11.LEM001 | partial |
| [CH11.THM008](Chapters/CH11.md) | A certified physical growth exponent above nine tenths | proved | CH11.LEM008, CH07.COR001, CH11.LEM001 | partial |
| [CH11.PROP008](Chapters/CH11.md) | Every sufficiently high binary band contains fresh launches in each phase | proved | CH11.THM008, CH11.LEM008, CH07.LEM002, CH07.COR001, CH11.LEM002, CH01.LEM005, CH11.LEM001 | partial |
| [CH11.COR008](Chapters/CH11.md) | One physical abscissa for the tree and every prescribed A phase | proved | CH11.THM008, CH11.PROP008, CH07.COR001, CH08.THM013, CH11.LEM001, CH11.LEM008 | partial |
| [CH12.LEM001](Chapters/CH12.md) | Exact lifts of a prescribed spin path | proved | CH01.LEM001, CH01.PROP001, CH05.LEM001 | partial |
| [CH12.THM001](Chapters/CH12.md) | Pascal bridges at prescribed prime cutoffs | proved | CH12.LEM001 | partial |
| [CH12.PROP001](Chapters/CH12.md) | Site fields, neutral steps and the full partition polynomial | proved | CH12.LEM001, CH11.THM001 | partial |
| [CH12.COR001](Chapters/CH12.md) | The exact peak with all neutral residues retained | proved | CH12.LEM001, CH12.PROP001 | partial |
| [CH12.LEM002](Chapters/CH12.md) | The entropy cost of one displacement | proved | CH12.LEM001, CH12.THM001 | partial |
| [CH12.THM002](Chapters/CH12.md) | Least action through checkpoints and the entropy of a bridge | proved | CH12.THM001, CH12.LEM002, CH10.LEM001 | partial |
| [CH12.PROP002](Chapters/CH12.md) | Exact first-contact reflection and maximal deviations | proved | CH12.LEM002, CH12.THM002 | partial |
| [CH12.COR002](Chapters/CH12.md) | A trajectory large-deviation principle and the shape of a rare crossing | proved | CH12.LEM002, CH12.THM002, CH12.PROP002 | partial |
| [CH12.LEM003](Chapters/CH12.md) | A chronological path kernel and its coverage defect | proved | CH07.LEM001, CH07.THM005, CH08.LEM001, CH08.THM001, CH11.LEM001 | partial |
| [CH12.THM003](Chapters/CH12.md) | Resolving the Pascal action into letters, short waits and full turns | proved | CH12.LEM003, CH07.LEM001, CH08.LEM002, CH08.PROP002, CH09.LEM004, CH10.LEM001, CH11.THM003 | partial |
| [CH12.PROP003](Chapters/CH12.md) | Uniform concentration of the least waits at a fixed input | proved | CH12.LEM003, CH12.THM003, CH07.LEM002, CH07.COR001, CH08.COR001 | partial |
| [CH12.COR003](Chapters/CH12.md) | Many central patterns at one exact V count in every final phase | proved | CH12.PROP003, CH07.LEM002, CH07.COR001, CH08.COR003, CH08.PROP002, CH11.PROP008 | partial |
| [CH12.LEM004](Chapters/CH12.md) | The exact boundary correction and the bridge law | proved | CH12.LEM003, CH11.LEM001 | partial |
| [CH12.THM004](Chapters/CH12.md) | Which changes of action can bridges detect? | proved | CH12.LEM004 | partial |
| [CH12.PROP004](Chapters/CH12.md) | A uniform bound on the affine loss along every simple ACV path | proved | CH03.THM002, CH07.LEM003, CH08.LEM003 | partial |
| [CH12.COR004](Chapters/CH12.md) | A bounded change from multiplier to physical weights | proved | CH12.LEM004, CH12.THM004, CH12.PROP004, CH07.COR001, CH11.LEM001, CH11.COR008 | partial |
| [CH12.LEM005](Chapters/CH12.md) | A common progression for every intermediate value | proved | CH07.LEM001, CH07.COR001, CH08.LEM002, CH11.LEM001 | partial |
| [CH12.THM005](Chapters/CH12.md) | The joint path integral over arithmetic time and prime coordinates | proved | CH12.LEM005, CH12.LEM001, CH12.THM001, CH12.PROP001, CH12.LEM003, CH08.LEM002 | partial |
| [CH12.PROP005](Chapters/CH12.md) | Exactly which temporal bits are independent? | proved | CH12.LEM005, CH12.THM005 | partial |
| [CH12.COR005](Chapters/CH12.md) | The exact large-prime criterion for joint temporal balance | proved | CH12.LEM005, CH12.THM005, CH12.PROP005, CH01.PROP001 | partial |
| [CH12.LEM006](Chapters/CH12.md) | The entropy cost of recording a row | proved | CH12.LEM001, CH12.THM001, CH12.LEM002, CH12.THM002 | partial |
| [CH12.THM006](Chapters/CH12.md) | The Pascal–CCT path-integral theorem | proved | CH12.LEM006, CH12.LEM001, CH05.PROP001, CH05.THM002, CH05.COR002 | partial |
| [CH12.PROP006](Chapters/CH12.md) | How many adaptive cuts preserve fertility? | proved | CH12.LEM006, CH12.THM006 | partial |
| [CH12.COR006](Chapters/CH12.md) | Numerical rows inside a fertile class | proved | CH12.LEM006, CH12.THM006, CH12.PROP006, CH12.LEM002, CH10.LEM001, CH05.COR002 | partial |
| [CH12.LEM007](Chapters/CH12.md) | A common prime horizon for several affine observations | proved | CH05.PROP001, CH05.LEM002, CH05.LEM003, CH05.LEM004, CH05.LEM005, CH05.LEM006, CH05.THM002 | partial |
| [CH12.THM007](Chapters/CH12.md) | A time history measured across primes at one input | proved | CH12.LEM007, CH12.LEM005, CH12.PROP005, CH05.PROP001 | partial |
| [CH12.PROP007](Chapters/CH12.md) | Independent bits along a growing legal path | proved | CH12.LEM005, CH12.PROP005, CH12.THM007 | partial |
| [CH12.COR007](Chapters/CH12.md) | The temporal Pascal law and its entropy action | proved | CH12.PROP007, CH12.LEM002, CH12.THM002, CH12.COR002, CH12.LEM003, CH12.THM007 | partial |
| [CH12.LEM008](Chapters/CH12.md) | The two costs that determine a spin correlation | proved | CH12.LEM005, CH12.PROP005, CH12.THM007, CH07.LEM001, CH05.PROP001 | partial |
| [CH12.THM008](Chapters/CH12.md) | The spin law at one binary expenditure | proved | CH12.LEM008, CH12.THM007, CH10.LEM001, CH12.LEM003 | partial |
| [CH12.PROP008](Chapters/CH12.md) | The disagreement process on two vertical rays | proved | CH12.LEM008, CH12.THM008, CH12.THM007, CH12.PROP007 | partial |
| [CH12.COR008](Chapters/CH12.md) | Least action for a prescribed number of branch disagreements | proved | CH12.PROP008, CH12.LEM002, CH10.LEM001, CH12.COR007, CH12.THM007 | partial |
| [CH11.THM009](Chapters/CH11.md) | What one generation inherits | proved | CH06.THM002, CH07.THM005, CH11.LEM003, CH03.THM002, CH08.PROP005 | partial |
| [CH11.PROP009](Chapters/CH11.md) | Two complete copies at the original precision | proved | CH01.LEM005, CH06.THM002, CH11.THM009, CH07.COR001, CH08.PROP005 | partial |
| [CH11.THM010](Chapters/CH11.md) | Haar balance forces doubling in consecutive physical bands | proved | CH08.THM013, CH07.COR001, CH08.LEM002, CH11.THM009, CH11.LEM003, CH08.PROP005, CH07.LEM001, CH11.LEM001, CH11.COR008, CH10.LEM001 | partial |
| [CH13.LEM001](Chapters/CH13.md) | The signed defect and its composition | proved | CH01.LEM004 | partial |
| [CH13.THM001](Chapters/CH13.md) | The discrete arithmetic conservation theorem | proved | CH13.LEM001, CH12.LEM004 | partial |
| [CH13.PROP001](Chapters/CH13.md) | Which signed readings come from one population? | proved | CH13.LEM001, CH13.THM001 | partial |
| [CH13.COR001](Chapters/CH13.md) | The sharp cost of approximate invariance | proved | CH13.LEM001, CH13.THM001, CH13.PROP001 | partial |
| [CH13.LEM002](Chapters/CH13.md) | The orthogonal Noether–Hypercube decomposition | proved | CH01.LEM001, CH01.LEM003, CH01.THM002 | partial |
| [CH13.THM002](Chapters/CH13.md) | Recovering every sector energy from mixed defects | proved | CH13.LEM001, CH13.LEM002 | partial |
| [CH13.PROP002](Chapters/CH13.md) | Sharp joint controls from directional tests | proved | CH13.LEM002, CH13.THM002 | partial |
| [CH13.COR002](Chapters/CH13.md) | Measuring exact prime-power conductors by restricted shifts | proved | CH01.LEM003, CH13.THM002 | partial |
| [CH13.LEM003](Chapters/CH13.md) | When does a change of coordinates transport the defect? | proved | CH13.LEM001, CH01.THM001 | partial |
| [CH13.THM003](Chapters/CH13.md) | A single quadratic test for the full hierarchy | proved | CH01.LEM001, CH01.LEM003, CH13.COR002, CH13.LEM003 | partial |
| [CH13.PROP003](Chapters/CH13.md) | Repairing a permutation from failed pair tests | proved | CH13.THM003, CH01.LEM001 | partial |
| [CH13.COR003](Chapters/CH13.md) | All quadratic invariants of an affine μ-arithmetic | proved | CH01.LEM003, CH03.LEM002, CH04.THM001, CH13.THM003 | partial |
| [CH13.LEM004](Chapters/CH13.md) | The loss as the mirror moves | proved | CH13.LEM001, CH01.LEM003, CH02.THM001 | partial |
| [CH13.THM004](Chapters/CH13.md) | The exact ambiguity of all squared mirror losses | proved | CH13.LEM004, CH01.LEM003, CH02.LEM004 | partial |
| [CH13.PROP004](Chapters/CH13.md) | Aligned ACV columns at every lag and conditioning depth | proved | CH02.PROP002, CH01.LEM003 | partial |
| [CH13.COR004](Chapters/CH13.md) | Correlation and dimension of the shifted columns | proved | CH13.PROP004, CH02.PROP002, CH01.LEM003 | partial |
| [CH13.LEM005](Chapters/CH13.md) | A conservation identity at each residual conductor | proved | CH07.THM001, CH01.LEM003, CH13.LEM001 | partial |
| [CH13.THM005](Chapters/CH13.md) | Exact loss when overlapping Baker images are pooled | proved | CH07.THM001, CH12.LEM003, CH13.LEM005 | partial |
| [CH13.PROP005](Chapters/CH13.md) | When do legal suffixes preserve the extremes? | proved | CH06.THM002, CH10.LEM005 | partial |
| [CH13.COR005](Chapters/CH13.md) | Sharp amplification before the selected ACV row becomes Haar | proved | CH11.PROP009, CH13.PROP005 | partial |
| [CH13.LEM006](Chapters/CH13.md) | Reading both ends of a word from its remainder | proved | CH08.LEM005, CH08.COR004, CH01.PROP003, CH07.LEM002 | partial |
| [CH13.THM006](Chapters/CH13.md) | Simultaneous exchanges preserve every output gap | proved | CH13.LEM006, CH07.COR001, CH02.LEM005 | partial |
| [CH13.PROP006](Chapters/CH13.md) | The first eleven consecutive outputs at a common cost | proved | CH13.LEM006, CH13.THM006, CH07.COR001, CH01.PROP003 | partial |
| [CH13.COR006](Chapters/CH13.md) | Repeating consecutive blocks at one multiplier height | proved | CH13.PROP006, CH07.LEM002, CH07.LEM001 | partial |
| [CH13.LEM007](Chapters/CH13.md) | Charges at the last root trit | proved | CH03.LEM001, CH07.LEM002 | partial |
| [CH13.THM007](Chapters/CH13.md) | Exact growth of the contribution of each root trit | proved | CH13.LEM007, CH07.LEM002, CH03.LEM001, CH01.LEM003 | partial |
| [CH13.PROP007](Chapters/CH13.md) | Signed numerical windows and the cost of physical weighting | proved | CH03.THM002, CH08.THM010, CH06.PROP003, CH06.THM003 | partial |
| [CH13.COR007](Chapters/CH13.md) | A signed criterion for full reach at the working exponent | proved | CH13.PROP007, CH08.THM004, CH08.THM010, CH03.THM002 | partial |
| [CH13.LEM008](Chapters/CH13.md) | A unit translation from seven legal edges | proved | CH13.LEM006, CH13.THM006, CH01.LEM001 | partial |
| [CH13.THM008](Chapters/CH13.md) | Rigidity of continuous ACV invariants | proved | CH13.LEM008, CH01.LEM001 | partial |
| [CH13.PROP008](Chapters/CH13.md) | Mean-square rigidity at every odd modulus | proved | CH13.LEM008, CH13.THM008 | partial |
| [CH13.COR008](Chapters/CH13.md) | The logarithmic loss is necessary | proved | CH13.THM008, CH13.PROP008, CH01.LEM003 | partial |
| [CH09.THM012](Chapters/CH09.md) | One independent run coordinate per V | proved | CH07.COR001, CH08.THM001, CH09.THM001, CH09.THM007 | partial |
| [CH09.PROP006](Chapters/CH09.md) | The triangular prism and its first six forbidden sites | proved | CH09.THM012 | partial |
| [CH14.LEM001](Chapters/CH14.md) | Two primitives and an exact interval maximum | proved | CH05.LEM001, CH01.LEM004 | partial |
| [CH14.THM001](Chapters/CH14.md) | Arithmetic Gauss–Green theorem | proved | CH14.LEM001, CH13.THM001 | partial |
| [CH14.PROP001](Chapters/CH14.md) | Which vector potential uses the least energy? | proved | CH14.THM001, CH01.LEM003 | partial |
| [CH14.COR001](Chapters/CH14.md) | The two leading energy terms on a primorial period | proved | CH14.LEM001, CH14.PROP001, CH01.LEM003, CH01.LEM001 | partial |
| [CH14.LEM002](Chapters/CH14.md) | The exact sector error of one run | proved | CH01.PROP001, CH05.LEM001 | partial |
| [CH14.THM002](Chapters/CH14.md) | The CCT double-boundary theorem | proved | CH05.LEM001, CH05.THM002, CH05.COR002, CH14.LEM001, CH14.LEM002 | partial |
| [CH14.PROP002](Chapters/CH14.md) | Weighted boundaries and simultaneous equality | proved | CH14.THM002, CH14.LEM002 | partial |
| [CH14.COR002](Chapters/CH14.md) | A moving square-root horizon | proved | CH05.PROP001, CH14.THM002 | partial |
| [CH14.LEM003](Chapters/CH14.md) | A network for simultaneous run bounds | proved | CH14.THM001, CH14.THM002 | partial |
| [CH14.THM003](Chapters/CH14.md) | Sharp joint boundary bound by a minimum cut | proved | CH14.LEM003 | partial |
| [CH14.PROP003](Chapters/CH14.md) | Signed weights and integral optimal decompositions | proved | CH14.LEM003, CH14.THM003, CH14.PROP002 | partial |
| [CH14.COR003](Chapters/CH14.md) | Unbounded improvement on relative prime regions | proved | CH14.THM003, CH14.THM002, CH14.LEM001, CH05.COR002 | partial |
| [CH14.LEM004](Chapters/CH14.md) | The covariance of two translates | proved | CH01.LEM001, CH14.LEM001, CH14.THM001 | partial |
| [CH14.THM004](Chapters/CH14.md) | The complete law for one interval in each fixed-prime slice | proved | CH14.LEM001, CH14.LEM004 | partial |
| [CH14.PROP004](Chapters/CH14.md) | A maximal bound with the exact variance | proved | CH14.LEM004, CH14.THM004 | partial |
| [CH14.COR004](Chapters/CH14.md) | Exactly when the normalized current becomes Gaussian | proved | CH14.THM004, CH14.PROP004 | partial |
| [CH14.LEM005](Chapters/CH14.md) | Signed incidence in every dimension | proved | CH14.THM001, CH13.THM001 | partial |
| [CH14.THM005](Chapters/CH14.md) | Two boundary estimates for an affine packet | proved | CH14.LEM005, CH14.LEM001, CH01.PROP001, CH05.COR002 | partial |
| [CH14.PROP005](Chapters/CH14.md) | Which strides cost only one spin? | proved | CH14.THM005, CH14.LEM001 | partial |
| [CH14.COR005](Chapters/CH14.md) | Legal packets with simultaneous cancellation and a spacing cost | proved | CH14.PROP005, CH14.THM005, CH06.LEM002, CH07.COR001, CH13.LEM006 | partial |
| [CH14.LEM006](Chapters/CH14.md) | Line balance and signed corners | proved | CH06.PROP003, CH13.LEM002, CH14.LEM001 | partial |
| [CH14.THM006](Chapters/CH14.md) | Sharp variation constants for an additive packet | proved | CH14.LEM006, CH07.COR001, CH13.PROP007 | partial |
| [CH14.PROP006](Chapters/CH14.md) | Spin detects the extremal error in every even order | proved | CH14.THM006, CH14.LEM001 | partial |
| [CH14.COR006](Chapters/CH14.md) | The parity correction and the large-cycle limit | proved | CH14.PROP006, CH01.LEM003, CH14.THM006 | partial |
| [CH14.LEM007](Chapters/CH14.md) | Start and exit currents on the ternary clock | proved | CH01.LEM005, CH03.THM002, CH07.LEM002, CH01.LEM003 | partial |
| [CH14.THM007](Chapters/CH14.md) | Sharp conversion of boundary imbalance into total variation | proved | CH14.LEM007 | partial |
| [CH14.PROP007](Chapters/CH14.md) | Resolving the six piano keys at every conductor | proved | CH13.LEM006, CH13.LEM007, CH14.LEM007 | partial |
| [CH14.COR007](Chapters/CH14.md) | Exact damping after lifting and completing the terminal tail | proved | CH13.THM003, CH14.LEM007, CH14.PROP007 | partial |
| [CH14.LEM008](Chapters/CH14.md) | A one-sided order hidden in the equal entrance counts | proved | CH03.THM002 | partial |
| [CH14.THM008](Chapters/CH14.md) | The missing population as an oriented boundary current | proved | CH03.THM002, CH13.PROP007 | partial |
| [CH14.PROP008](Chapters/CH14.md) | A sharp inverse law for recent high excursions | proved | CH03.THM002, CH12.PROP004, CH07.COR001 | partial |
| [CH14.COR008](Chapters/CH14.md) | A recent height ceiling preserving almost every reached A in each phase | proved | CH14.PROP008, CH11.PROP008, CH11.THM008 | partial |
| [CH09.THM013](Chapters/CH09.md) | Pascal and Muhammad as confocal parabolas | proved | CH08.THM001, CH09.THM012 | partial |
| [CH09.COR004](Chapters/CH09.md) | A fully occupied half of the budget grid | proved | CH09.THM013, CH09.LEM001, CH07.COR001 | partial |
| [CH15.LEM001](Chapters/CH15.md) | What a balanced mass carries through a transformation | proved | CH10.LEM005, CH10.LEM006 | partial |
| [CH15.THM001](Chapters/CH15.md) | The protected arithmetic mixing theorem | proved | CH15.LEM001, CH10.LEM003, CH13.THM001 | partial |
| [CH15.PROP001](Chapters/CH15.md) | Exact protection by sedimentation | proved | CH15.THM001, CH10.PROP005 | partial |
| [CH15.COR001](Chapters/CH15.md) | When entire packets must be removed together | proved | CH15.THM001, CH15.PROP001, CH14.LEM007 | partial |
| [CH15.PROP009](Chapters/CH15.md) | The physical colour weights of two rails | proved | CH03.THM006, CH08.LEM003, CH08.THM010, CH15.COR001 | partial |
| [CH15.LEM002](Chapters/CH15.md) | One trit per completed X and a binomial law per bit | proved | CH07.LEM003, CH07.LEM005, CH10.LEM001 | partial |
| [CH15.THM002](Chapters/CH15.md) | Exact loss of rank when the itinerary is hidden | proved | CH15.LEM002, CH07.THM007 | partial |
| [CH15.PROP002](Chapters/CH15.md) | Two stationary laws and the exact overlap identity | proved | CH15.THM002, CH07.COR004, CH07.THM007, CH14.LEM007 | partial |
| [CH15.COR002](Chapters/CH15.md) | Neither stationary law has a square-integrable Haar density | proved | CH15.PROP002, CH15.LEM002 | partial |
| [CH15.LEM003](Chapters/CH15.md) | The least single-A preparation for labelled regeneration | proved | CH03.THM002, CH06.LEM002, CH07.LEM002, CH07.LEM003, CH07.THM005, CH09.THM006 | partial |
| [CH15.THM003](Chapters/CH15.md) | Inherited contrast and the binary law of a changed exponent | proved | CH15.LEM003, CH06.THM002, CH07.THM006, CH10.COR004, CH13.PROP005 | partial |
| [CH15.PROP003](Chapters/CH15.md) | The physical correction is exponentially small on the packet | proved | CH15.LEM003, CH15.THM003, CH08.LEM003 | partial |
| [CH15.COR003](Chapters/CH15.md) | Sharp tolerance for a forward weight error | proved | CH15.THM003, CH15.PROP003, CH07.PROP003 | partial |
| [CH15.LEM004](Chapters/CH15.md) | The energy lost when a digit is discarded | proved | CH10.PROP003, CH13.LEM002, CH01.LEM003 | partial |
| [CH15.THM004](Chapters/CH15.md) | One arithmetic rule is optimal at every horizon and divisor | proved | CH15.LEM004, CH01.PROP001, CH01.THM002, CH10.LEM002 | partial |
| [CH15.PROP004](Chapters/CH15.md) | The sharp obstruction to contracting every spectral direction equally | proved | CH15.LEM004, CH15.THM004, CH01.LEM003 | partial |
| [CH15.COR004](Chapters/CH15.md) | Exact protection under a conditional entropy budget | proved | CH15.THM004, CH10.LEM001, CH10.LEM003 | partial |
| [CH15.LEM005](Chapters/CH15.md) | A two-sided estimate for the height left to a suffix | proved | CH09.LEM007, CH08.LEM003, CH07.LEM002 | partial |
| [CH15.THM005](Chapters/CH15.md) | Sharp rail density and the terminal waiting law | proved | CH15.LEM005, CH08.PROP003, CH03.THM002, CH09.LEM007 | partial |
| [CH15.PROP005](Chapters/CH15.md) | Reading a binary residue as a subset of bit positions | proved | CH15.THM005, CH03.THM002, CH07.COR001 | partial |
| [CH15.COR005](Chapters/CH15.md) | Successive thresholds for the overlap with joint Haar | proved | CH15.PROP005, CH15.THM005 | partial |
| [CH15.LEM006](Chapters/CH15.md) | Numerical capacity along synchronized lifts | proved | CH07.COR001, CH13.LEM006, CH06.THM001 | partial |
| [CH15.THM006](Chapters/CH15.md) | A complete packet of bounded diameter from every reached start | proved | CH15.LEM006, CH07.LEM002, CH13.PROP006, CH13.COR006 | partial |
| [CH15.PROP006](Chapters/CH15.md) | Many disjoint packets in every sufficiently high narrow band | proved | CH15.THM006, CH11.LEM008, CH11.THM008, CH07.COR001 | partial |
| [CH15.COR006](Chapters/CH15.md) | Permanent mass after an arbitrarily long vertical continuation | proved | CH15.PROP006, CH15.LEM006, CH10.LEM005 | partial |
| [CH15.LEM007](Chapters/CH15.md) | The two phase tests for outstanding mass | proved | CH03.THM002, CH08.THM010, CH14.LEM007, CH15.PROP009 | partial |
| [CH15.THM007](Chapters/CH15.md) | Exact worst case with conditional trit errors | proved | CH15.LEM007 | partial |
| [CH15.PROP007](Chapters/CH15.md) | A permanent improvement from vertical waiting | proved | CH15.THM007, CH15.LEM007, CH07.LEM002 | partial |
| [CH15.COR007](Chapters/CH15.md) | A ten-renewal test with exceptions | proved | CH15.LEM007, CH15.THM007, CH15.PROP007, CH03.THM002 | partial |
| [CH15.LEM008](Chapters/CH15.md) | A finite foundation with a sharp first-hit count | proved | CH03.THM002 | partial |
| [CH15.THM008](Chapters/CH15.md) | A lower bound on every missing number from its parity record | proved | CH15.LEM008, CH03.THM002 | partial |
| [CH15.PROP008](Chapters/CH15.md) | Three infinite seed-mass bounds by exact summation | proved | CH15.THM008, CH03.THM002, CH01.LEM001 | partial |
| [CH15.COR008](Chapters/CH15.md) | Permanent colour protection for complete rays and mirror families | proved | CH15.COR001, CH15.PROP008, CH14.LEM007, CH03.THM002, CH03.THM006, CH15.PROP009, CH15.LEM007, CH15.LEM008, CH15.THM008 | partial |
| [CH04.PROP007](Chapters/CH04.md) | Recovering a nested Pascal tope from one phase | proved | CH01.LEM005, CH04.PROP001, CH04.PROP004 | partial |
| [CH04.COR005](Chapters/CH04.md) | The unique matching pair of embedded phases | proved | CH04.PROP007, CH01.LEM005, CH04.PROP004, CH02.LEM005, CH02.THM006 | partial |
| [CH16.LEM001](Chapters/CH16.md) | The cost of forgetting addresses | proved | CH02.PROP001 | partial |
| [CH16.THM001](Chapters/CH16.md) | The complete occupancy table from bounded differences | proved | CH16.LEM001, CH01.PROP002 | partial |
| [CH16.PROP001](Chapters/CH16.md) | A finite family of progressions as complete turns and residual arcs | proved | CH16.LEM001, CH01.PROP001 | partial |
| [CH16.COR001](Chapters/CH16.md) | Counting a union once at the integer level | proved | CH16.PROP001, CH01.LEM001 | partial |
| [CH16.LEM002](Chapters/CH16.md) | The effective quotient and the surviving conductors | proved | CH01.PROP002, CH01.COR001, CH01.LEM003, CH16.THM001 | partial |
| [CH16.THM002](Chapters/CH16.md) | An exact product and a lower bound for each surviving frequency class | proved | CH16.LEM002, CH01.LEM003, CH01.LEM001 | partial |
| [CH16.PROP002](Chapters/CH16.md) | How much energy can certify repeated coverage? | proved | CH16.THM001, CH16.THM002, CH01.THM002 | partial |
| [CH16.COR002](Chapters/CH16.md) | A signed permutation gives one exceptional cell | proved | CH16.LEM002, CH16.THM002, CH16.PROP001, CH16.PROP002 | partial |
| [CH16.LEM003](Chapters/CH16.md) | Removing a complete direction | proved | CH16.LEM002, CH16.PROP001 | partial |
| [CH16.THM003](Chapters/CH16.md) | The multidimensional arithmetic volume theorem | proved | CH16.LEM002, CH16.LEM003, CH16.THM001 | partial |
| [CH16.PROP003](Chapters/CH16.md) | The least period is independent of every reduction choice | proved | CH16.THM003, CH16.LEM002, CH16.LEM003 | partial |
| [CH16.COR003](Chapters/CH16.md) | Minimum cost for exact balance with prescribed directions | proved | CH16.THM003, CH16.LEM003 | partial |
| [CH16.LEM004](Chapters/CH16.md) | The holes left between consecutive starts | proved | CH01.PROP001, CH01.PROP002 | partial |
| [CH16.THM004](Chapters/CH16.md) | All multiplicities from the ordered gaps | proved | CH16.LEM004 | partial |
| [CH16.PROP004](Chapters/CH16.md) | Which starts attain every optimal length? | proved | CH16.LEM004, CH16.THM004, CH16.PROP001 | partial |
| [CH16.COR004](Chapters/CH16.md) | The unique obstruction one phase short of guaranteed coverage | proved | CH16.LEM004, CH16.PROP004 | partial |
| [CH16.LEM005](Chapters/CH16.md) | A product before conditioning and a sum after it | proved | CH01.LEM003, CH01.PROP002 | partial |
| [CH16.THM005](Chapters/CH16.md) | The step of a constrained projection | proved | CH16.LEM005, CH01.LEM001 | partial |
| [CH16.PROP005](Chapters/CH16.md) | Energy charged only to accessible cells | proved | CH16.LEM005, CH16.THM005, CH01.LEM003, CH16.PROP002 | partial |
| [CH16.COR005](Chapters/CH16.md) | A sharp integer threshold for covering every slice | proved | CH16.PROP005, CH01.PROP001, CH16.PROP002 | partial |
| [CH16.LEM006](Chapters/CH16.md) | An exact histogram on each gcd stratum | proved | CH01.LEM001, CH02.LEM001, CH06.LEM001 | partial |
| [CH16.THM006](Chapters/CH16.md) | The least multiplicity is already visible on the units | proved | CH16.LEM006, CH01.LEM001 | partial |
| [CH16.PROP006](Chapters/CH16.md) | A size bound for divisor covers and its equality test | proved | CH16.LEM006, CH16.THM006, CH06.LEM001 | partial |
| [CH16.COR006](Chapters/CH16.md) | A sharp discrepancy floor that tends to one on primorials | proved | CH16.LEM006, CH16.THM006, CH06.LEM001, CH01.LEM001 | partial |
| [CH16.LEM007](Chapters/CH16.md) | The least input precision for a legal output | proved | CH07.LEM001, CH04.THM003 | partial |
| [CH16.THM007](Chapters/CH16.md) | Exact selection under lower and upper phase quotas | proved | CH16.LEM007 | partial |
| [CH16.PROP007](Chapters/CH16.md) | One order optimal at every divisor and every prefix | proved | CH16.THM007 | partial |
| [CH16.COR007](Chapters/CH16.md) | Two incomplete legal images at one expenditure | proved | CH07.LEM002, CH16.LEM007, CH16.PROP007 | partial |
| [CH16.LEM008](Chapters/CH16.md) | Counting through a sequence of legal prefixes | proved | CH03.LEM001 | partial |
| [CH16.THM008](Chapters/CH16.md) | Exact loss under local and global branch limits | proved | CH16.LEM008 | partial |
| [CH16.PROP008](Chapters/CH16.md) | A sharp coverage test for pruned mixed radices | proved | CH16.THM008, CH03.PROP001, CH01.PROP001 | partial |
| [CH16.COR008](Chapters/CH16.md) | Two generations suffice at the sharp radix | proved | CH16.PROP008 | partial |
| [CH09.PROP007](Chapters/CH09.md) | Column growth and the angle on the screen | proved | CH09.THM012, CH09.THM001 | partial |
| [CH09.THM014](Chapters/CH09.md) | Perpendicular V directions and the inherited face | proved | CH09.THM012, CH09.PROP006 | partial |
| [CH09.COR005](Chapters/CH09.md) | Ternary levels of the Muhammad family | proved | CH07.LEM002, CH09.THM008, CH09.THM012, CH09.THM014 | partial |
| [CH17.LEM001](Chapters/CH17.md) | How much imbalance can one refinement hide? | proved | CH01.THM001 | partial |
| [CH17.THM001](Chapters/CH17.md) | Exact orders of a single signed population | proved | CH01.LEM003, CH13.LEM002, CH17.LEM001 | partial |
| [CH17.PROP001](Chapters/CH17.md) | Best possible TV bound from a quadratic budget | proved | CH17.THM001 | partial |
| [CH17.COR001](Chapters/CH17.md) | The sharp envelope for indivisible votes | proved | CH17.PROP001, CH16.PROP001, CH16.PROP005 | partial |
| [CH17.LEM002](Chapters/CH17.md) | Three signed contributions to one update | proved | CH13.LEM003, CH17.LEM001 | partial |
| [CH17.THM002](Chapters/CH17.md) | Transport through a changing sequence of resolutions | proved | CH17.LEM002, CH17.THM001 | partial |
| [CH17.PROP002](Chapters/CH17.md) | Worst output with a prescribed fine energy budget | proved | CH17.LEM002 | partial |
| [CH17.COR002](Chapters/CH17.md) | A sharp plateau for one legal ACV choice | proved | CH17.LEM002, CH17.PROP002, CH03.LEM001 | partial |
| [CH17.LEM003](Chapters/CH17.md) | Centre each signed contribution at the actual mass | proved | CH16.PROP001, CH16.COR001, CH01.PROP001, CH15.COR001 | partial |
| [CH17.THM003](Chapters/CH17.md) | Pair intersections determine the whole energy tensor | proved | CH17.LEM003, CH17.THM001, CH17.PROP001, CH17.COR001, CH16.PROP001 | partial |
| [CH17.PROP003](Chapters/CH17.md) | Pair costs in logarithmically many divisions | proved | CH17.THM003 | partial |
| [CH17.COR003](Chapters/CH17.md) | A common direction needs only the endpoints | proved | CH17.THM003, CH14.LEM007, CH14.THM007 | partial |
| [CH17.LEM004](Chapters/CH17.md) | The energy left by a prescribed cube | proved | CH06.LEM001, CH17.THM001, CH06.THM003, CH06.THM004, CH17.LEM003 | partial |
| [CH17.THM004](Chapters/CH17.md) | The optimal choice after observing the boundary | proved | CH17.LEM004, CH17.THM001, CH01.LEM003 | partial |
| [CH17.PROP004](Chapters/CH17.md) | One dilation suffices on a prime wheel | proved | CH17.THM004, CH17.LEM004, CH15.PROP004 | partial |
| [CH17.COR004](Chapters/CH17.md) | The sharp compound loss at six cells | proved | CH17.LEM004, CH17.THM004 | partial |
| [CH17.LEM005](Chapters/CH17.md) | The cost of a mirror is a sum count | proved | CH13.LEM004, CH16.LEM001 | partial |
| [CH17.THM005](Chapters/CH17.md) | A single mirror with a saving along an entire chain | proved | CH17.LEM005 | partial |
| [CH17.PROP005](Chapters/CH17.md) | A weighted choice on the divisor lattice | proved | CH17.LEM005, CH17.THM001, CH01.LEM003 | partial |
| [CH17.COR005](Chapters/CH17.md) | All common optima for two parallel rails | proved | CH17.LEM005, CH01.PROP001, CH16.PROP001 | partial |
| [CH17.LEM006](Chapters/CH17.md) | The part of the error that no rotation can move | proved | CH04.LEM001, CH04.THM001, CH01.LEM003, CH01.PROP001 | partial |
| [CH17.THM006](Chapters/CH17.md) | Sharp energy loss for an incomplete turn | proved | CH17.LEM006 | partial |
| [CH17.PROP006](Chapters/CH17.md) | Exact savings from changing the generator | proved | CH17.LEM006, CH16.THM006, CH01.PROP001 | partial |
| [CH17.COR006](Chapters/CH17.md) | One stride for every digit of a nested spiral | proved | CH04.THM001, CH17.LEM006, CH17.THM006, CH17.PROP006 | partial |
| [CH17.LEM007](Chapters/CH17.md) | Three first waits erase the last observed trit | proved | CH07.LEM002, CH08.THM005, CH09.THM013 | partial |
| [CH17.THM007](Chapters/CH17.md) | Compounding the savings through all horizontal letters | proved | CH17.LEM007, CH07.LEM002, CH17.LEM001, CH17.THM001, CH08.THM005 | partial |
| [CH17.PROP007](Chapters/CH17.md) | The boundary at the opposite end of the period | proved | CH08.LEM004, CH08.THM005 | partial |
| [CH17.COR007](Chapters/CH17.md) | Simultaneous balanced layers in the reduced tree | proved | CH17.PROP007, CH08.THM005, CH07.COR001, CH09.THM013 | partial |
| [CH17.LEM008](Chapters/CH17.md) | The energy available at the next digit | proved | CH17.THM001 | partial |
| [CH17.THM008](Chapters/CH17.md) | The compounded boundary-energy theorem | proved | CH17.LEM008, CH17.PROP001, CH17.THM003 | partial |
| [CH17.PROP008](Chapters/CH17.md) | A logarithmic loss is necessary for rigid packets | proved | CH17.THM008, CH01.LEM003 | partial |
| [CH17.COR008](Chapters/CH17.md) | From the linear rail estimate to a square-root gain | proved | CH17.THM008, CH17.THM003, CH17.LEM001, CH17.PROP001, CH16.PROP001 | partial |
| [CH18.LEM001](Chapters/CH18.md) | The exact cost of a circular test | proved | CH05.LEM001 | partial |
| [CH18.THM001](Chapters/CH18.md) | Weighted integration with the grid bias kept signed | proved | CH18.LEM001, CH14.PROP002, CH05.THM002, CH16.PROP001, CH17.LEM001, CH16.LEM002 | partial |
| [CH18.PROP001](Chapters/CH18.md) | Filling holes at the exact cost of row information | proved | CH14.PROP003, CH18.THM001 | partial |
| [CH18.COR001](Chapters/CH18.md) | A geometric criterion and a row witness | proved | CH18.PROP001, CH18.LEM001, CH05.COR002, CH05.THM002 | partial |
| [CH18.LEM002](Chapters/CH18.md) | From a staircase to one common primitive | proved | CH18.LEM001, CH14.THM001 | partial |
| [CH18.THM002](Chapters/CH18.md) | Bidirectional arithmetic volume rigidity | proved | CH18.LEM002, CH18.THM001, CH14.THM001, CH05.THM002 | partial |
| [CH18.PROP002](Chapters/CH18.md) | Product saving on rectangles and a test at two integers | proved | CH18.THM002, CH05.PROP001, CH05.THM002 | partial |
| [CH18.COR002](Chapters/CH18.md) | A quantitative condition on a ragged edge | proved | CH18.THM002, CH18.LEM002, CH05.PROP001, CH05.THM002 | partial |
| [CH18.LEM003](Chapters/CH18.md) | An exact primitive for both square conventions | proved | CH14.LEM001, CH18.LEM001, CH18.THM001 | partial |
| [CH18.THM003](Chapters/CH18.md) | A single signed profile for every test of bounded variation | proved | CH18.LEM002, CH18.THM002, CH05.PROP001, CH05.THM002, CH14.COR002 | partial |
| [CH18.PROP003](Chapters/CH18.md) | Enough primes enter in a doubling window | proved | CH05.PROP001 | partial |
| [CH18.COR003](Chapters/CH18.md) | Positive mean spin and the limiting signed law | proved | CH18.LEM003, CH18.THM003, CH18.PROP003, CH05.PROP003 | partial |
| [CH18.LEM004](Chapters/CH18.md) | The loss incurred by a sector of positive length | proved | CH14.LEM002, CH05.PROP001 | partial |
| [CH18.THM004](Chapters/CH18.md) | Exact sector discrepancy of a long moving window | proved | CH18.LEM004, CH18.THM003, CH18.LEM002, CH05.PROP001, CH05.THM002, CH05.LEM001 | partial |
| [CH18.PROP004](Chapters/CH18.md) | A finite certificate and stability under deletions | proved | CH18.THM004, CH18.LEM004, CH05.LEM001 | partial |
| [CH18.COR004](Chapters/CH18.md) | Two different angular scales in the same volume | proved | CH18.THM004, CH18.PROP004, CH18.COR003, CH18.THM003, CH14.COR002, CH18.LEM004 | partial |
| [CH18.LEM005](Chapters/CH18.md) | Removing the repeated prime coordinates | proved | CH05.LEM001 | partial |
| [CH18.THM005](Chapters/CH18.md) | Two boundaries for a volume of prime tuples | proved | CH18.LEM005, CH05.THM002, CH05.LEM001, CH01.LEM001, CH01.PROP001, CH14.LEM002, CH18.LEM001 | partial |
| [CH18.PROP005](Chapters/CH18.md) | How many centred factors can cooperate? | proved | CH18.LEM005, CH18.THM005, CH05.THM002 | partial |
| [CH18.COR005](Chapters/CH18.md) | Preserving both marginals while forcing agreement | proved | CH18.LEM005, CH05.COR002, CH05.PROP001 | partial |
| [CH18.LEM006](Chapters/CH18.md) | Variation of the inverse difference on a band | proved | CH14.LEM006 | partial |
| [CH18.THM006](Chapters/CH18.md) | Multiplication of the wave savings | proved | CH18.LEM006, CH05.THM002, CH05.COR002 | partial |
| [CH18.PROP006](Chapters/CH18.md) | A binomial boundary for repeated boxes | proved | CH18.THM006, CH01.PROP002 | partial |
| [CH18.COR006](Chapters/CH18.md) | Exponential approach to the mixture of prime clocks | proved | CH18.PROP006, CH01.LEM003, CH14.LEM002, CH05.PROP001 | partial |
| [CH18.LEM007](Chapters/CH18.md) | The exact box error on a digit clock | proved | CH01.PROP001 | partial |
| [CH18.THM007](Chapters/CH18.md) | A simultaneous extremum on the zero faces | proved | CH18.LEM007, CH05.THM003 | partial |
| [CH18.PROP007](Chapters/CH18.md) | Sharp run maximum for a digit character | proved | CH18.THM007 | partial |
| [CH18.COR007](Chapters/CH18.md) | Two length scales under a moving cutoff | proved | CH18.THM007, CH18.PROP007, CH05.PROP001, CH14.COR002 | partial |
| [CH18.LEM008](Chapters/CH18.md) | A finite list for all angular sectors | proved | CH05.LEM001, CH05.THM002 | partial |
| [CH18.THM008](Chapters/CH18.md) | Sharp bidirectional rigidity with a shared phase in each column | proved | CH18.LEM008 | partial |
| [CH18.PROP008](Chapters/CH18.md) | The least pointwise constant forced by a volume score | proved | CH18.THM008, CH05.THM002 | partial |
| [CH18.COR008](Chapters/CH18.md) | An unmeasured row improves both bounds | proved | CH14.LEM001, CH18.LEM008, CH18.THM008, CH18.PROP008 | partial |
| [CH19.LEM001](Chapters/CH19.md) | Counting each available vote once | proved | CH16.LEM001, CH01.THM001, CH13.THM006 | partial |
| [CH19.THM001](Chapters/CH19.md) | The best certificate from a prescribed packet list | proved | CH19.LEM001, CH18.THM008 | partial |
| [CH19.PROP001](Chapters/CH19.md) | A strict gain from combining two families of progressions | proved | CH01.PROP001, CH19.THM001 | partial |
| [CH19.COR001](Chapters/CH19.md) | The exact cost when all transversals are available | proved | CH19.LEM001, CH19.THM001, CH16.LEM001 | partial |
| [CH19.LEM002](Chapters/CH19.md) | The exact location of a sibling fibre | proved | CH03.THM002, CH07.COR001 | partial |
| [CH19.THM002](Chapters/CH19.md) | Packing the odds with an arbitrary inherited label | proved | CH19.COR001, CH19.LEM002 | partial |
| [CH19.PROP002](Chapters/CH19.md) | Every deeper merger preserves the acquired balance | proved | CH19.LEM002, CH19.THM002 | partial |
| [CH19.COR002](Chapters/CH19.md) | A Pascal boundary for physical weights | proved | CH19.THM002, CH06.LEM003, CH13.LEM001 | partial |
| [CH19.LEM003](Chapters/CH19.md) | Disjoint exchanges and the order of the integers | proved | CH03.THM002, CH06.THM001, CH06.COR001, CH08.THM001 | partial |
| [CH19.THM003](Chapters/CH19.md) | An explicit packet boundary for every numerical cut | proved | CH19.LEM003, CH19.COR001, CH06.COR001 | partial |
| [CH19.PROP003](Chapters/CH19.md) | The physical annulus with every legal placement included | proved | CH19.THM003, CH19.LEM001, CH12.PROP004, CH03.THM002 | partial |
| [CH19.COR003](Chapters/CH19.md) | Growing depth and growing ternary precision together | proved | CH19.PROP003, CH03.THM002 | partial |
| [CH19.LEM004](Chapters/CH19.md) | Complementing the long sides of a prefix box | proved | CH06.COR001, CH06.PROP003, CH14.LEM006, CH06.THM005 | partial |
| [CH19.THM004](Chapters/CH19.md) | A physical bound using only the shorter sides | proved | CH19.LEM004, CH06.THM006 | partial |
| [CH19.PROP004](Chapters/CH19.md) | The sharp physical constant on three colours | proved | CH19.LEM004, CH19.THM004, CH06.COR001 | partial |
| [CH19.COR004](Chapters/CH19.md) | How much of a physical box can be removed? | proved | CH19.PROP004, CH06.COR004 | partial |
| [CH19.LEM005](Chapters/CH19.md) | The exact price of a repeated pattern at one clock | proved | CH18.LEM001, CH18.THM001 | partial |
| [CH19.THM005](Chapters/CH19.md) | A cost independent of the number of repeated blocks | proved | CH19.LEM005, CH01.LEM003 | partial |
| [CH19.PROP005](Chapters/CH19.md) | The product saving survives gaps | proved | CH19.LEM005, CH19.THM005, CH18.PROP002, CH18.LEM002, CH05.THM002 | partial |
| [CH19.COR005](Chapters/CH19.md) | Uniform angular control inside each ancestry and trit class | proved | CH19.PROP005, CH07.COR001, CH07.LEM003, CH18.THM001, CH01.PROP001 | partial |
| [CH19.LEM006](Chapters/CH19.md) | Equalizing the costs of unequal suffixes | proved | CH07.LEM001, CH07.LEM002, CH07.LEM003, CH07.COR001, CH06.COR001 | partial |
| [CH19.THM006](Chapters/CH19.md) | The exact number of complete packets | proved | CH19.LEM006, CH07.LEM003, CH07.THM006 | partial |
| [CH19.PROP006](Chapters/CH19.md) | Exact Baker proportions with indivisible endpoints | proved | CH19.LEM006, CH19.THM006, CH07.THM005 | partial |
| [CH19.COR006](Chapters/CH19.md) | Reproduction from 1 with a physical mass guarantee | proved | CH19.LEM006, CH19.THM006, CH19.PROP006, CH09.THM008, CH09.PROP005, CH06.COR001, CH07.COR001 | partial |
| [CH19.LEM007](Chapters/CH19.md) | The information in a block of new trits | proved | CH15.LEM002, CH19.LEM002, CH19.THM002 | partial |
| [CH19.THM007](Chapters/CH19.md) | Several disjoint blocks pay for the same final error | proved | CH19.LEM007 | partial |
| [CH19.PROP007](Chapters/CH19.md) | An explicit entropy bound from binary separation | proved | CH19.THM007, CH19.LEM007, CH01.LEM001 | partial |
| [CH19.COR007](Chapters/CH19.md) | The sharp loss in extracting balanced siblings | proved | CH19.COR001, CH19.THM002, CH19.LEM007, CH19.PROP007 | partial |
| [CH19.LEM008](Chapters/CH19.md) | Equal-cost switches on the other odd clocks | proved | CH19.LEM007, CH01.LEM003 | partial |
| [CH19.THM008](Chapters/CH19.md) | Joint Haarness inside the actual ancestor fibres | proved | CH19.LEM002, CH19.THM002, CH19.LEM007, CH19.PROP007, CH19.COR007, CH19.LEM008 | partial |
| [CH19.PROP008](Chapters/CH19.md) | Spin transported across a packet | proved | CH05.COR002, CH05.THM002, CH05.PROP001, CH13.LEM001, CH19.LEM001 | partial |
| [CH19.COR008](Chapters/CH19.md) | The grand cooperation theorem for arithmetic volumes | proved | CH19.THM002, CH19.COR002, CH19.THM008, CH19.PROP008, CH19.COR006, CH19.THM006, CH03.THM002, CH05.PROP001, CH19.PROP006 | partial |
| [CH20.LEM001](Chapters/CH20.md) | The two costs at any resolution | proved | CH01.PROP001, CH10.LEM002, CH01.LEM001 | partial |
| [CH20.THM001](Chapters/CH20.md) | The limiting law and sharp extremes for a pair of primes | proved | CH20.LEM001, CH10.PROP001, CH10.LEM002 | partial |
| [CH20.PROP001](Chapters/CH20.md) | Counting every subprimorial below a given error | proved | CH20.LEM001, CH01.LEM001 | partial |
| [CH20.COR001](Chapters/CH20.md) | The information supplied by the third coordinate | proved | CH20.LEM001, CH20.THM001, CH10.LEM001, CH10.THM002 | partial |
| [CH20.LEM002](Chapters/CH20.md) | An exact count at every interaction order | proved | CH01.LEM003, CH01.PROP001, CH01.THM002 | partial |
| [CH20.THM002](Chapters/CH20.md) | The sharp worst mean square over exact supports | proved | CH20.LEM002, CH01.LEM003 | partial |
| [CH20.PROP002](Chapters/CH20.md) | A quantitative law for the entire random support | proved | CH20.LEM002, CH01.LEM001 | partial |
| [CH20.COR002](Chapters/CH20.md) | The number and the product of the missing primes | proved | CH20.PROP002 | partial |
| [CH20.LEM003](Chapters/CH20.md) | The common mass is a rounded reciprocal | proved | CH02.LEM003, CH02.THM002, CH02.THM003, CH02.COR002 | partial |
| [CH20.THM003](Chapters/CH20.md) | The law of the exceptional mirrors | proved | CH20.LEM003, CH02.COR002, CH05.PROP001 | partial |
| [CH20.PROP003](Chapters/CH20.md) | The parity spectrum at one length | proved | CH20.LEM003, CH20.THM003, CH02.LEM004, CH02.THM005 | partial |
| [CH20.COR003](Chapters/CH20.md) | Which prime coordinates carry the odd signs? | proved | CH20.PROP003, CH02.LEM004, CH02.THM002, CH01.LEM003 | partial |
| [CH20.LEM004](Chapters/CH20.md) | The limiting row at a finite distance in units of p | proved | CH05.LEM001, CH05.PROP003 | partial |
| [CH20.THM004](Chapters/CH20.md) | The exact band maximum at the edge | proved | CH20.LEM004, CH05.PROP001, CH05.LEM001 | partial |
| [CH20.PROP004](Chapters/CH20.md) | A fixed-cutoff Chinese Central Theorem beyond the edge | proved | CH05.LEM002, CH05.LEM003, CH05.LEM004, CH05.LEM005, CH05.LEM006, CH05.THM002, CH05.PROP001 | partial |
| [CH20.COR004](Chapters/CH20.md) | Exactly when the two horizons agree on angular balance | proved | CH20.LEM004, CH20.THM004, CH20.PROP004, CH05.THM002, CH05.COR002, CH05.PROP001 | partial |
| [CH20.LEM005](Chapters/CH20.md) | A finite test for the joint angles | proved | CH05.LEM002, CH01.LEM003 | partial |
| [CH20.THM005](Chapters/CH20.md) | Typical prime tuples at growing order | proved | CH20.LEM005, CH01.LEM003, CH01.PROP001, CH05.PROP001, CH05.PROP003 | partial |
| [CH20.PROP005](Chapters/CH20.md) | The exact pair test and a moving diagonal | proved | CH20.LEM005, CH01.PROP001, CH05.PROP003 | partial |
| [CH20.COR005](Chapters/CH20.md) | A correlation invisible to every proper subtuple | proved | CH20.LEM005, CH05.PROP003, CH05.LEM001 | partial |
| [CH20.LEM006](Chapters/CH20.md) | Equal survival and unequal reference populations | proved | CH01.LEM001, CH20.THM004 | partial |
| [CH20.THM006](Chapters/CH20.md) | The cost of the missing zeros | proved | CH20.LEM006, CH05.PROP001 | partial |
| [CH20.PROP006](Chapters/CH20.md) | The logarithmic region for several simultaneous zeros | proved | CH20.THM006, CH01.PROP001, CH05.PROP001 | partial |
| [CH20.COR006](Chapters/CH20.md) | The TV limit when every zero keeps its prime label | proved | CH20.PROP006, CH20.THM006, CH01.LEM001 | partial |
| [CH20.LEM007](Chapters/CH20.md) | The three regions and their weights | proved | CH14.LEM001, CH14.THM001, CH18.LEM002, CH05.PROP003 | partial |
| [CH20.THM007](Chapters/CH20.md) | The signed density of the two boundaries | proved | CH20.LEM007, CH20.LEM004, CH18.LEM001, CH18.LEM002, CH05.THM002 | partial |
| [CH20.PROP007](Chapters/CH20.md) | How much prime spin the wedge cancels | proved | CH20.THM007, CH20.LEM007, CH14.LEM001, CH18.LEM003, CH20.LEM004 | partial |
| [CH20.COR007](Chapters/CH20.md) | The strongest sector after the grid correction | proved | CH20.THM007, CH20.LEM004, CH18.LEM001 | partial |
| [CH20.LEM008](Chapters/CH20.md) | A bound for simultaneous alignment on large denominators | proved | CH05.PROP001, CH05.PROP003, CH01.LEM003 | partial |
| [CH20.THM008](Chapters/CH20.md) | The sharp grid loss and its unique limiting length | proved | CH20.LEM008, CH20.LEM007, CH18.LEM004 | partial |
| [CH20.PROP008](Chapters/CH20.md) | The exact angular discrepancy of all three regions | proved | CH20.THM008, CH20.COR007, CH20.LEM007, CH18.LEM004, CH18.PROP004 | partial |
| [CH20.COR008](Chapters/CH20.md) | The Legendre window mixing theorem | proved | CH20.LEM007, CH20.THM007, CH20.PROP007, CH20.PROP008, CH20.THM001, CH20.COR001, CH20.THM002, CH20.COR003, CH20.COR004, CH20.THM005, CH20.COR005, CH20.LEM006, CH20.COR006 | partial |
| [CH07.PROP004](Chapters/CH07.md) | Which grafts change the board? | proved | CH03.THM002, CH07.COR001 | partial |
| [CH07.THM008](Chapters/CH07.md) | A single residue certifies an entire tree | proved | CH07.LEM001, CH07.LEM002, CH07.PROP004 | partial |
| [CH07.THM009](Chapters/CH07.md) | How long can the same exit repeat? | proved | CH07.PROP004, CH07.THM008 | partial |
| [CH07.COR005](Chapters/CH07.md) | How a card can keep reproducing | proved | CH07.THM008, CH07.THM009 | partial |
| [CH07.PROP005](Chapters/CH07.md) | A tiling by the opening fork | proved | CH07.PROP004, CH07.THM008, CH07.THM009 | partial |
| [CH07.THM010](Chapters/CH07.md) | Aperiodic order and its exact diffraction | proved | CH07.PROP005, CH07.THM008 | partial |
| [CH07.COR006](Chapters/CH07.md) | What repeats across the whole tree? | proved | CH07.LEM001, CH07.COR001, CH07.THM008, CH07.PROP005 | partial |
| [CH21.LEM001](Chapters/CH21.md) | The exact cost of a mask inside the accessible coset | proved | CH01.PROP001, CH16.PROP001, CH02.THM001, CH20.LEM001, CH07.LEM002 | partial |
| [CH21.THM001](Chapters/CH21.md) | A single prime exchange approaches the worst projection | proved | CH21.LEM001, CH01.LEM001 | partial |
| [CH21.PROP001](Chapters/CH21.md) | What a sparse set of active primes can conceal | proved | CH21.LEM001, CH21.THM001 | partial |
| [CH21.COR001](Chapters/CH21.md) | The sharp transition at every order | proved | CH21.LEM001, CH21.THM001, CH21.PROP001 | partial |
| [CH21.LEM002](Chapters/CH21.md) | Removing frozen primes and complete turns | proved | CH20.LEM002, CH01.LEM003 | partial |
| [CH21.THM002](Chapters/CH21.md) | Sharp upper bound and rigidity of the maximizing supports | proved | CH21.LEM002, CH20.LEM002, CH20.THM002 | partial |
| [CH21.PROP002](Chapters/CH21.md) | Attaining the bound throughout the short range | proved | CH21.THM002, CH21.LEM002 | partial |
| [CH21.COR002](Chapters/CH21.md) | A change of maximizing conductor at one sixth | proved | CH21.LEM002, CH21.THM002 | partial |
| [CH21.LEM003](Chapters/CH21.md) | The most visits a sector can collect | proved | CH01.PROP001, CH14.LEM002, CH18.THM001 | partial |
| [CH21.THM003](Chapters/CH21.md) | An exact sector maximum uniform in the translate | proved | CH21.LEM003, CH01.LEM001, CH18.LEM001 | partial |
| [CH21.PROP003](Chapters/CH21.md) | A weighted quantile for the grid correction | proved | CH21.LEM003, CH21.THM003, CH01.LEM001 | partial |
| [CH21.COR003](Chapters/CH21.md) | Two directions of control for a clipped window | proved | CH21.LEM003, CH21.THM003, CH05.THM002, CH14.THM003, CH18.THM001 | partial |
| [CH21.LEM004](Chapters/CH21.md) | Counting nearby prime frequencies | proved | CH05.LEM002, CH05.PROP001, CH20.LEM008, CH20.THM002 | partial |
| [CH21.THM004](Chapters/CH21.md) | A uniform estimate for the exceptional rows | proved | CH21.LEM004, CH05.LEM001, CH05.LEM002, CH05.PROP001, CH05.THM002 | partial |
| [CH21.PROP004](Chapters/CH21.md) | What consecutive integers gain from the prime gaps | proved | CH21.LEM004, CH01.LEM001, CH05.LEM002, CH05.PROP001, CH20.LEM008 | partial |
| [CH21.COR004](Chapters/CH21.md) | Sharpness and the cost of changing the stride | proved | CH21.LEM004, CH21.PROP004, CH01.LEM001, CH05.LEM002, CH05.PROP003, CH20.THM002 | partial |
| [CH21.LEM005](Chapters/CH21.md) | A finite expansion by the labels read together | proved | CH01.LEM001, CH01.PROP001 | partial |
| [CH21.THM005](Chapters/CH21.md) | A block estimate for the entire labelled law | proved | CH21.LEM005, CH01.LEM001, CH01.PROP001 | partial |
| [CH21.PROP005](Chapters/CH21.md) | A uniform rate for arbitrarily many sparse labels | proved | CH21.THM005 | partial |
| [CH21.COR005](Chapters/CH21.md) | The sharp threshold already occurs for divisibility | proved | CH21.PROP005, CH01.LEM001 | partial |
| [CH21.LEM006](Chapters/CH21.md) | The expenditure threshold at every start | proved | CH19.LEM002, CH19.THM002 | partial |
| [CH21.THM006](Chapters/CH21.md) | Joint residues with the expenditure of each pair disclosed | proved | CH21.LEM006, CH19.LEM002, CH19.LEM008, CH19.COR007 | partial |
| [CH21.PROP006](Chapters/CH21.md) | The cost of isolating a prescribed set of switches | proved | CH21.THM006, CH19.LEM002, CH19.LEM008, CH01.LEM003, CH04.THM003, CH21.LEM001 | partial |
| [CH21.COR006](Chapters/CH21.md) | Equal expenditure can attain the indivisible optimum | proved | CH21.PROP006, CH21.THM006, CH19.LEM008, CH01.LEM003, CH07.THM005, CH16.LEM007, CH07.LEM002 | partial |
| [CH21.LEM007](Chapters/CH21.md) | The shape of the unfinished turns | proved | CH21.PROP003, CH20.COR004, CH05.PROP003 | partial |
| [CH21.THM007](Chapters/CH21.md) | Every possible limiting profile of the grid error | proved | CH21.PROP003, CH21.LEM007, CH01.LEM001 | partial |
| [CH21.PROP007](Chapters/CH21.md) | Reciprocal prime weight on an interior sector | proved | CH05.LEM004, CH05.LEM002, CH20.THM008 | partial |
| [CH21.COR007](Chapters/CH21.md) | The sharp transition for continuous angular discrepancy | proved | CH21.THM003, CH21.LEM007, CH21.PROP007 | partial |
| [CH21.LEM008](Chapters/CH21.md) | One random start controls every sector | proved | CH01.LEM001, CH14.LEM004, CH21.LEM003, CH21.PROP003 | partial |
| [CH21.THM008](Chapters/CH21.md) | The limiting fluctuations of an ordinary translated interval | proved | CH21.LEM008, CH21.LEM007, CH20.COR004, CH21.PROP003, CH21.THM007 | partial |
| [CH21.PROP008](Chapters/CH21.md) | A stride that minimizes every sector at once | proved | CH01.LEM001, CH21.LEM003, CH21.THM003, CH21.PROP007 | partial |
| [CH21.COR008](Chapters/CH21.md) | The uniform short-window Primorial theorem | proved | CH01.LEM001, CH01.LEM003, CH05.THM002, CH16.LEM002, CH21.LEM001, CH21.COR001, CH21.LEM002, CH21.THM002, CH21.PROP002, CH21.THM003, CH21.COR003, CH21.THM004, CH21.THM005, CH21.COR005, CH21.LEM006, CH21.THM006, CH21.PROP006, CH21.COR007, CH21.PROP008 | partial |
| [CH22.LEM001](Chapters/CH22.md) | Which translates can survive together? | proved | CH01.LEM001, CH21.LEM001 | partial |
| [CH22.THM001](Chapters/CH22.md) | The joint law of translated windows | proved | CH22.LEM001, CH01.PROP001 | partial |
| [CH22.PROP001](Chapters/CH22.md) | Recovering the spans between survivors | proved | CH22.THM001, CH01.PROP001 | partial |
| [CH22.COR001](Chapters/CH22.md) | The three lengths with the Legendre range at thirteen | proved | CH22.LEM001, CH22.THM001, CH22.PROP001, CH20.LEM006, CH07.THM004, CH08.COR001 | partial |
| [CH22.LEM002](Chapters/CH22.md) | No missing frequencies on the active product | proved | CH01.LEM001, CH01.LEM003, CH22.LEM001 | partial |
| [CH22.THM002](Chapters/CH22.md) | One complex third-order measurement per prime | proved | CH22.LEM002, CH22.LEM001, CH01.LEM001, CH01.LEM003 | partial |
| [CH22.PROP002](Chapters/CH22.md) | Pair counts can agree beyond reflection | proved | CH22.LEM001, CH22.THM001, CH22.THM002, CH01.LEM001 | partial |
| [CH22.COR002](Chapters/CH22.md) | The sample cost of the compressed observation | proved | CH22.THM002, CH22.PROP002 | partial |
| [CH22.LEM003](Chapters/CH22.md) | A positive mixture of projection errors | proved | CH22.LEM001, CH01.PROP001, CH01.LEM003, CH21.LEM002 | partial |
| [CH22.THM003](Chapters/CH22.md) | The variance profile at all lengths | proved | CH22.LEM003, CH20.COR002, CH05.PROP001, CH22.LEM001 | partial |
| [CH22.PROP003](Chapters/CH22.md) | When the variance is smaller than the approximation error | proved | CH22.LEM003, CH22.THM003, CH21.COR005 | partial |
| [CH22.COR003](Chapters/CH22.md) | Where the Legendre interval sits among all translations | proved | CH22.LEM003, CH22.THM003, CH20.COR002, CH20.LEM006 | partial |
| [CH22.LEM004](Chapters/CH22.md) | Alternating bounds for several blocks at once | proved | CH22.LEM001, CH21.LEM005, CH21.THM005 | partial |
| [CH22.THM004](Chapters/CH22.md) | The uniform relative sieve estimate | proved | CH22.LEM004, CH22.LEM001, CH21.LEM005 | partial |
| [CH22.PROP004](Chapters/CH22.md) | Simultaneous survival and the price of an extra shift | proved | CH22.LEM001, CH22.THM004 | partial |
| [CH22.COR004](Chapters/CH22.md) | Every allowed address after survival | proved | CH22.THM004, CH22.PROP004, CH21.LEM005 | partial |
| [CH22.LEM005](Chapters/CH22.md) | A harmonic count for the smaller product | proved | CH20.LEM006, CH05.PROP001 | partial |
| [CH22.THM005](Chapters/CH22.md) | The zero-taboo law throughout a polynomial window | proved | CH22.LEM005, CH20.LEM006, CH21.LEM001, CH08.THM009, CH15.THM005 | partial |
| [CH22.PROP005](Chapters/CH22.md) | Both signs of the bias occur in every unit interval | proved | CH22.LEM005, CH22.THM005 | partial |
| [CH22.COR005](Chapters/CH22.md) | How small can the two extremes become? | proved | CH22.PROP005, CH22.THM005 | partial |
| [CH22.LEM006](Chapters/CH22.md) | When a clock can delete only one site | proved | CH01.LEM001, CH22.LEM001 | partial |
| [CH22.THM006](Chapters/CH22.md) | Independent Poisson counts on disjoint intervals | proved | CH22.LEM006, CH22.LEM003, CH20.LEM006 | partial |
| [CH22.PROP006](Chapters/CH22.md) | The view from a uniformly chosen survivor | proved | CH22.LEM001, CH22.THM006, CH20.LEM006, CH22.LEM003, CH22.LEM006 | partial |
| [CH22.COR006](Chapters/CH22.md) | The local point process and successive gaps | proved | CH22.THM006, CH22.PROP006, CH22.LEM001 | partial |
| [CH22.LEM007](Chapters/CH22.md) | Turning missing intersections into a single sieve event | proved | CH01.LEM001, CH21.LEM005, CH21.COR005, CH22.LEM001 | partial |
| [CH22.THM007](Chapters/CH22.md) | A uniform lower bound including the second logarithm | proved | CH22.LEM007, CH21.COR005, CH05.PROP001 | partial |
| [CH22.PROP007](Chapters/CH22.md) | Stopping at a product instead of a fixed number of hits | proved | CH21.LEM005, CH21.THM005, CH21.PROP005, CH01.LEM001 | partial |
| [CH22.COR007](Chapters/CH22.md) | The sharp logarithmic scale for individual events and labelled records | proved | CH22.THM007, CH22.PROP007, CH22.THM004, CH21.PROP005, CH21.COR005 | partial |
| [CH22.LEM008](Chapters/CH22.md) | The information in one translated test | proved | CH01.LEM003, CH13.LEM002, CH22.LEM002 | partial |
| [CH22.THM008](Chapters/CH22.md) | The sharp cost of undoing the zero sieve | proved | CH22.LEM008, CH01.LEM001 | partial |
| [CH22.PROP008](Chapters/CH22.md) | How several directions reduce the translated variance | proved | CH16.LEM002, CH17.THM008, CH21.LEM002, CH21.COR008, CH22.LEM002, CH22.LEM008 | partial |
| [CH22.COR008](Chapters/CH22.md) | The collective spectral rigidity theorem | proved | CH01.LEM001, CH16.LEM002, CH21.LEM001, CH21.COR001, CH22.LEM001, CH22.THM001, CH22.THM002, CH22.LEM003, CH22.THM003, CH22.COR003, CH22.THM004, CH22.PROP004, CH22.COR004, CH22.THM005, CH22.PROP005, CH22.THM006, CH22.COR007, CH22.LEM008, CH22.THM008, CH22.PROP008 | partial |
| [CH09.THM015](Chapters/CH09.md) | Two births per phase from every point of a Muhammad row | proved | CH07.COR001, CH09.LEM001, CH09.THM001, CH09.THM003, CH09.LEM006, CH09.THM008, CH09.THM012, CH09.PROP006, CH09.PROP007, CH09.PROP002, CH09.THM011, CH09.THM010, CH09.COR002 | partial |
| [CH23.LEM001](Chapters/CH23.md) | Carrying a signed error through changing totals | proved | CH13.THM001, CH15.LEM001, CH17.THM002 | partial |
| [CH23.THM001](Chapters/CH23.md) | Two pairs suffice to witness missing precision | proved | CH23.LEM001, CH15.THM001, CH01.LEM001 | partial |
| [CH23.PROP001](Chapters/CH23.md) | The least sufficient input modulus | proved | CH23.THM001, CH01.LEM003, CH13.THM001 | partial |
| [CH23.COR001](Chapters/CH23.md) | The exact price of a hidden change of weight | proved | CH23.THM001, CH23.PROP001, CH15.PROP001 | partial |
| [CH23.LEM002](Chapters/CH23.md) | Two intervals suffice for any prescribed score | proved | CH21.LEM001 | partial |
| [CH23.THM002](Chapters/CH23.md) | The sharp weighted progression envelope | proved | CH23.LEM002, CH21.LEM001, CH16.PROP001 | partial |
| [CH23.PROP002](Chapters/CH23.md) | Best and worst cuts at fixed retained mass | proved | CH23.THM002, CH21.LEM001, CH15.PROP001 | partial |
| [CH23.COR002](Chapters/CH23.md) | Effective length at a growing resolution | proved | CH23.THM002, CH21.COR001, CH21.THM001 | partial |
| [CH23.LEM003](Chapters/CH23.md) | The smallest set of sides visible through an error | proved | CH01.LEM003, CH01.PROP002, CH16.LEM001, CH16.LEM002, CH17.THM001, CH22.COR008 | partial |
| [CH23.THM003](Chapters/CH23.md) | The exact order of loss under independent perturbations | proved | CH23.LEM003, CH01.PROP002 | partial |
| [CH23.PROP003](Chapters/CH23.md) | Exact worst discrepancy when each side makes complete turns | proved | CH23.THM003, CH01.LEM003, CH17.THM001 | partial |
| [CH23.COR003](Chapters/CH23.md) | Minimum volume for a prescribed order of protection | proved | CH23.LEM003, CH23.THM003, CH16.THM003, CH16.COR003 | partial |
| [CH23.LEM004](Chapters/CH23.md) | The excess on an affine fibre | proved | CH01.LEM001, CH16.THM005, CH23.LEM001 | partial |
| [CH23.THM004](Chapters/CH23.md) | The sharp joint budget for all conditional errors | proved | CH23.LEM004 | partial |
| [CH23.PROP004](Chapters/CH23.md) | When votes are indivisible | proved | CH23.LEM004, CH23.THM004, CH17.COR001 | partial |
| [CH23.COR004](Chapters/CH23.md) | One divisor population optimal at every nested reading | proved | CH01.LEM001, CH16.LEM006, CH16.COR006, CH23.LEM004 | partial |
| [CH23.LEM005](Chapters/CH23.md) | The first unequal moment | proved | CH06.LEM003, CH13.PROP007 | partial |
| [CH23.THM005](Chapters/CH23.md) | The divisibility price of physical cancellation | proved | CH23.LEM005, CH01.LEM003, CH06.LEM001 | partial |
| [CH23.PROP005](Chapters/CH23.md) | The least possible first-order coefficient | proved | CH23.LEM005, CH23.THM005 | partial |
| [CH23.COR005](Chapters/CH23.md) | The best cut at a fixed legal expenditure | proved | CH23.THM005, CH06.COR001, CH06.THM006, CH06.THM007, CH19.LEM004 | partial |
| [CH23.LEM006](Chapters/CH23.md) | The least trit cost of each recorded history | proved | CH07.LEM001, CH07.LEM003, CH07.THM006 | partial |
| [CH23.THM006](Chapters/CH23.md) | The exact error under cumulative trit ceilings | proved | CH23.LEM006, CH07.THM005, CH15.THM003 | partial |
| [CH23.PROP006](Chapters/CH23.md) | The additional price of an average expenditure constraint | proved | CH23.LEM006, CH23.THM006 | partial |
| [CH23.COR006](Chapters/CH23.md) | Finite waiting on the actual ray from one | proved | CH23.LEM006, CH23.THM006, CH07.LEM002, CH07.THM003, CH07.COR001, CH07.PROP003 | partial |
| [CH23.LEM007](Chapters/CH23.md) | The largest reported prime is sufficient | proved | CH20.LEM006, CH20.COR008, CH22.THM005 | partial |
| [CH23.THM007](Chapters/CH23.md) | Exact separation from repeated readings of one survivor | proved | CH23.LEM007, CH20.LEM006, CH22.THM005 | partial |
| [CH23.PROP007](Chapters/CH23.md) | Sector readings after the sieve | proved | CH23.LEM007, CH23.THM007, CH21.THM004, CH22.THM005 | partial |
| [CH23.COR007](Chapters/CH23.md) | The sharp sector budget after unit multiplication | proved | CH23.LEM007, CH23.THM007, CH23.PROP007, CH01.LEM001, CH21.LEM001 | partial |
| [CH23.LEM008](Chapters/CH23.md) | The least bound certified by a list of observations | proved | CH18.THM008, CH18.PROP008, CH23.LEM001 | partial |
| [CH23.THM008](Chapters/CH23.md) | Sharp envelopes with a common expenditure budget | proved | CH23.LEM008, CH23.THM001, CH15.THM001, CH18.PROP008, CH19.THM001 | partial |
| [CH23.PROP008](Chapters/CH23.md) | The exact eventual correction for whole packets | proved | CH23.THM008, CH17.COR001, CH23.PROP004 | partial |
| [CH23.COR008](Chapters/CH23.md) | The general Primorial Haarness theorem | proved | CH01.LEM003, CH01.THM001, CH10.LEM001, CH15.COR007, CH15.COR008, CH17.THM002, CH19.COR008, CH21.LEM001, CH21.COR001, CH21.PROP002, CH22.COR008, CH23.LEM001, CH23.THM001, CH23.PROP001, CH23.COR001, CH23.THM002, CH23.PROP002, CH23.COR002, CH23.LEM003, CH23.THM003, CH23.COR003, CH23.LEM004, CH23.THM004, CH23.PROP004, CH23.COR004, CH23.LEM005, CH23.THM005, CH23.PROP005, CH23.COR005, CH23.THM006, CH23.PROP006, CH23.COR006, CH23.LEM007, CH23.THM007, CH23.PROP007, CH23.COR007, CH23.LEM008, CH23.THM008, CH23.PROP008 | partial |
| [CH08.THM014](Chapters/CH08.md) | Every phase vector at one physical height | proved | CH07.LEM002, CH07.COR001, CH08.THM001 | partial |
| [CH08.COR006](Chapters/CH08.md) | Uniform control when the number of observations grows | proved | CH08.THM014, CH07.COR001 | partial |
| [CH08.LEM007](Chapters/CH08.md) | The exact quotient of a legal ACV word | proved | CH07.LEM001, CH08.THM002 | partial |
| [CH08.THM015](Chapters/CH08.md) | Sharp budgets for eight horizontal moves at a common height | proved | CH08.LEM007, CH08.THM001, CH07.COR001, CH09.THM011 | partial |
| [CH08.THM016](Chapters/CH08.md) | Independent successive phases from every Muhammad row | proved | CH08.THM014, CH08.THM015, CH09.THM008, CH09.PROP002, CH09.THM012, CH07.COR001 | partial |
| [CH08.THM017](Chapters/CH08.md) | Whole populations at arbitrary joint budgets | proved | CH08.THM014, CH08.LEM007, CH07.COR001, CH08.THM001 | partial |
| [CH09.THM016](Chapters/CH09.md) | The exact A and C fold | proved | CH04.PROP001, CH04.PROP003, CH04.COR005, CH07.LEM002, CH09.THM012 | partial |
| [CH09.THM017](Chapters/CH09.md) | The cost of reaching a matching pair | proved | CH09.THM016, CH07.LEM002, CH04.PROP001 | partial |
| [CH09.COR006](Chapters/CH09.md) | From a folded wheel to Fibonacci–Muhammad births | proved | CH09.THM016, CH09.THM017, CH09.THM015, CH09.THM010, CH09.COR002, CH09.PROP002, CH09.THM004, CH07.COR001, CH07.LEM002 | partial |
| [CH24.LEM001](Chapters/CH24.md) | The fewest sites that can escape detection | proved | CH01.LEM001, CH01.THM001, CH23.COR008 | partial |
| [CH24.THM001](Chapters/CH24.md) | Rigidity at the first invisible size | proved | CH01.LEM001, CH24.LEM001 | partial |
| [CH24.PROP001](Chapters/CH24.md) | Shortest interval at minimal support | proved | CH01.LEM001, CH24.THM001 | partial |
| [CH24.COR001](Chapters/CH24.md) | Shortest interval with unlimited support | proved | CH01.LEM001, CH01.LEM003, CH24.LEM001, CH24.PROP001 | partial |
| [CH24.LEM002](Chapters/CH24.md) | The same prime list at both ends | proved | CH05.LEM001, CH05.LEM002, CH05.LEM003, CH05.LEM004, CH05.LEM005, CH05.LEM006, CH05.THM002 | partial |
| [CH24.THM002](Chapters/CH24.md) | From prime incidences to distinct integers | proved | CH24.LEM002, CH05.PROP001, CH20.LEM006 | partial |
| [CH24.PROP002](Chapters/CH24.md) | The location and size of the prime divisor | proved | CH24.LEM002, CH24.THM002, CH05.PROP003 | partial |
| [CH24.COR002](Chapters/CH24.md) | A hidden prime clock and an exact primality test | proved | CH24.LEM002, CH23.PROP007, CH20.LEM006, CH01.LEM001, CH05.PROP003 | partial |
| [CH24.LEM003](Chapters/CH24.md) | The two ends of the sieve count | proved | CH23.LEM002, CH22.THM001 | partial |
| [CH24.THM003](Chapters/CH24.md) | Sharp relative accuracy at every starting integer | proved | CH24.LEM003, CH22.COR007, CH22.THM004, CH21.COR005 | partial |
| [CH24.PROP003](Chapters/CH24.md) | The largest variance under the same cap | proved | CH22.LEM003, CH22.THM003, CH22.COR003, CH24.LEM003 | partial |
| [CH24.COR003](Chapters/CH24.md) | How much can be removed after the sieve is read? | proved | CH24.THM003, CH24.PROP003, CH23.PROP002, CH24.LEM003 | partial |
| [CH24.LEM004](Chapters/CH24.md) | The binary block forced by one ternary turn | proved | CH01.THM004, CH03.LEM002, CH03.COR001, CH03.THM003 | partial |
| [CH24.THM004](Chapters/CH24.md) | The exact generating function for two complexity measures | proved | CH24.LEM004, CH03.THM002, CH03.COR001, CH08.THM002 | partial |
| [CH24.PROP004](Chapters/CH24.md) | The complexity law at a fixed vertical expenditure | proved | CH24.THM004, CH03.THM002, CH08.PROP001 | partial |
| [CH24.COR004](Chapters/CH24.md) | A non-Gaussian limit for growing horizontal depth | proved | CH24.PROP004, CH24.LEM004 | partial |
| [CH24.LEM005](Chapters/CH24.md) | A complete test for stationary Haar | proved | CH07.LEM003, CH07.THM004, CH07.LEM005, CH07.COR004 | partial |
| [CH24.THM005](Chapters/CH24.md) | The exact split between two possible root counts | proved | CH24.LEM005, CH07.THM004, CH07.COR003, CH07.THM003, CH07.LEM002 | partial |
| [CH24.PROP005](Chapters/CH24.md) | Exact memory when all contracting labels are hidden | proved | CH24.LEM005, CH07.LEM005, CH15.LEM002, CH10.LEM001 | partial |
| [CH24.COR005](Chapters/CH24.md) | Arbitrarily many dense numerical components at exact equilibrium | proved | CH24.THM005, CH24.PROP005, CH15.PROP002 | partial |
| [CH24.LEM006](Chapters/CH24.md) | An upper bound for the number of continuations | proved | CH07.COR001, CH07.LEM002, CH09.LEM006 | partial |
| [CH24.THM006](Chapters/CH24.md) | One V per five bits leaves exponentially small density | proved | CH24.LEM006, CH07.COR001, CH07.LEM003, CH07.THM006, CH09.LEM005, CH09.THM007 | partial |
| [CH24.PROP006](Chapters/CH24.md) | Exponential supply within the sparse section | proved | CH09.THM015, CH09.COR006, CH09.LEM005, CH09.THM008, CH24.THM006 | partial |
| [CH24.COR006](Chapters/CH24.md) | Exact mixed phases with vanishing numerical occupation | proved | CH24.PROP006, CH24.THM006, CH09.COR006, CH23.LEM006, CH07.COR001 | partial |
| [CH24.LEM007](Chapters/CH24.md) | The signed reading and the mass still missing | proved | CH03.THM002, CH15.LEM007, CH15.LEM008, CH15.PROP008, CH08.THM010, CH15.COR007 | partial |
| [CH24.THM007](Chapters/CH24.md) | Exact equilibrium and two recurrent tests | proved | CH24.LEM007, CH13.COR007, CH15.COR007, CH15.COR008, CH23.COR008, CH03.THM002 | partial |
| [CH24.PROP007](Chapters/CH24.md) | A signed test on five trits of missing seeds | proved | CH24.LEM007, CH15.LEM007, CH15.THM008, CH15.PROP008, CH23.LEM008, CH23.COR008, CH15.PROP009 | partial |
| [CH24.COR007](Chapters/CH24.md) | A single colour suffices at the limit | proved | CH24.LEM007, CH24.THM007, CH24.PROP007, CH15.COR008 | partial |
| [CH24.LEM008](Chapters/CH24.md) | The exact mass concealed inside a residue | proved | CH01.THM001, CH11.LEM001, CH23.COR008 | partial |
| [CH24.THM008](Chapters/CH24.md) | A single weighted residue recovers numerical coverage | proved | CH03.THM002, CH11.LEM007, CH24.LEM008 | partial |
| [CH24.PROP008](Chapters/CH24.md) | A strict certificate for a numerical prefix | proved | CH03.THM002, CH15.LEM007, CH15.COR008, CH24.THM008 | partial |
| [CH24.COR008](Chapters/CH24.md) | Exponential mass convergence and logarithmic first hits | proved | CH03.THM002, CH11.LEM001, CH15.LEM008, CH24.THM008, CH15.LEM007, CH03.PROP004 | partial |
| [CH24.CONJ001](Chapters/CH24.md) | Polynomial stability below the first invisible size | open | CH24.LEM001, CH24.THM001 | partial |
| [CH24.CONJ002](Chapters/CH24.md) | Exponential decay of the late Hurwitz mass | open | CH03.THM002, CH24.COR008, CH24.PROP008 | partial |
| [CH09.THM018](Chapters/CH09.md) | Three lifts on the path through 31 to 27 | proved | CH03.PROP002, CH03.PROP003, CH03.LEM003, CH04.PROP001, CH04.PROP004, CH04.EX001, CH07.COR001, CH09.THM007, CH09.PROP004, CH03.PROP005 | partial |
| [CH09.PROP008](Chapters/CH09.md) | The price of testing five trits | proved | CH03.PROP003, CH04.PROP004, CH09.THM007, CH09.THM018 | partial |
| [CH09.THM019](Chapters/CH09.md) | Iterated folds with any prescribed A and C pattern | proved | CH04.PROP001, CH07.LEM002, CH09.COR006 | partial |
| [CH09.THM020](Chapters/CH09.md) | Complete phase coverage at one subpower V budget | proved | CH01.LEM005, CH03.THM002, CH04.PROP001, CH06.COR001, CH07.COR001, CH09.THM010, CH09.COR002, CH09.THM015, CH08.LEM002, CH09.PROP002 | partial |
| [CH23.LEM009](Chapters/CH23.md) | The concealed integer is the mixing variable | proved | CH01.LEM001, CH23.LEM007 | partial |
| [CH23.THM009](Chapters/CH23.md) | Two majorities detect hidden disagreement at the sharp scale | proved | CH23.LEM009 | partial |
| [CH23.THM010](Chapters/CH23.md) | A predictive form of the Chinese Central Theorem | proved | CH23.LEM009, CH05.THM002, CH05.COR002, CH23.PROP007 | partial |
| [CH23.PROP009](Chapters/CH23.md) | The price of changing sides along a prime row | proved | CH05.THM002, CH05.COR002 | partial |
| [CH23.COR009](Chapters/CH23.md) | The switching threshold in a Legendre window | proved | CH23.PROP009, CH14.LEM001, CH18.THM001, CH20.LEM007, CH05.PROP003 | partial |
| [CH23.PROP010](Chapters/CH23.md) | The price of drawing distinct primes | proved | CH05.THM002 | partial |
| [CH23.LEM010](Chapters/CH23.md) | A fair history in a nearly absent volume | proved | CH05.PROP001, CH21.LEM001, CH21.LEM004, CH23.LEM009, CH23.THM009, CH23.THM010 | partial |
| [CH23.THM011](Chapters/CH23.md) | Fixing the clocks once for every Legendre window | proved | CH23.LEM010, CH05.PROP001, CH01.LEM001 | partial |
| [CH23.COR010](Chapters/CH23.md) | The exact transition from fair prediction to detection | proved | CH23.LEM009, CH23.LEM010, CH23.THM011 | partial |
| [CH23.COR011](Chapters/CH23.md) | A conservation law for changes of prediction | proved | CH23.LEM009, CH23.THM010, CH23.LEM010 | partial |
| [CH09.THM021](Chapters/CH09.md) | A bounded phase forces the exact Mersenne target | proved | CH03.THM002, CH03.LEM003, CH03.PROP003, CH09.LEM005, CH09.PROP004 | partial |
| [CH09.THM022](Chapters/CH09.md) | What a complete V period embeds | proved | CH03.LEM001, CH03.THM002, CH04.PROP001, CH07.THM001, CH08.LEM002, CH09.THM020, CH09.THM021 | partial |
| [CH09.THM023](Chapters/CH09.md) | Exponentially many long flights at exact V expenditure | proved | CH03.THM002, CH03.PROP002, CH08.THM002, CH08.LEM002, CH08.THM003, CH08.PROP002, CH09.THM021 | partial |
| [CH09.COR007](Chapters/CH09.md) | Complete phase periods inside long flights | proved | CH03.THM002, CH09.THM020, CH09.THM022, CH09.THM023 | partial |
| [CH09.THM024](Chapters/CH09.md) | Short flights form an exponentially small share | proved | CH03.THM002, CH09.THM008, CH09.THM015, CH09.THM020, CH09.PROP002, CH09.THM010 | partial |
| [CH23.THM012](Chapters/CH23.md) | Simultaneous entropy optimality under adaptive prime readings | proved | CH01.PROP001, CH10.LEM001, CH10.LEM002, CH21.COR001, CH23.PROP010 | partial |
| [CH23.COR012](Chapters/CH23.md) | The sharp two-clock loss in the Legendre window | proved | CH23.THM012, CH10.LEM002, CH05.PROP003 | partial |
| [CH23.LEM011](Chapters/CH23.md) | The energy of the ordinary prime clocks | proved | CH23.LEM010, CH21.LEM004, CH21.PROP004, CH05.PROP001 | partial |
| [CH23.PROP011](Chapters/CH23.md) | The entropy of stirring and the information in the integer | proved | CH10.LEM001, CH23.LEM009, CH23.COR010, CH23.COR011 | partial |
| [CH23.THM013](Chapters/CH23.md) | The optimal entropy range for the ordinary Legendre cut | proved | CH23.LEM011, CH23.PROP011, CH05.THM003, CH23.LEM010 | partial |
| [CH23.THM014](Chapters/CH23.md) | Exactly when the hidden row conceals the most entropy loss | proved | CH23.LEM011, CH23.PROP011, CH23.THM013, CH23.THM011, CH23.COR010, CH23.PROP010 | partial |
| [CH23.LEM012](Chapters/CH23.md) | A simultaneous bound on imbalances inside any history | proved | CH21.LEM004, CH23.LEM010 | partial |
| [CH23.PROP012](Chapters/CH23.md) | Choosing a common next prime from all histories at once | proved | CH23.LEM012, CH23.PROP011, CH10.LEM001 | partial |
| [CH23.THM015](Chapters/CH23.md) | Public prime clocks recover the leading entropy of an interval | proved | CH05.PROP001, CH10.LEM001, CH23.PROP012 | partial |
| [CH23.COR013](Chapters/CH23.md) | Why the clocks must change scale | proved | CH23.THM015, CH23.PROP012, CH05.PROP003, CH10.LEM001 | partial |
| [CH23.THM016](Chapters/CH23.md) | One announcement before the Legendre cutoff is known | proved | CH23.PROP012, CH23.THM015, CH10.LEM001 | partial |
| [CH23.COR014](Chapters/CH23.md) | The price of knowing which question to ask next | proved | CH23.PROP010, CH23.PROP011, CH23.COR011, CH23.THM015, CH23.THM016 | partial |
| [CH23.THM017](Chapters/CH23.md) | Learning almost all the bits while learning almost nothing about location | proved | CH23.THM016, CH23.COR014, CH23.PROP010, CH10.LEM001 | partial |
| [CH23.LEM013](Chapters/CH23.md) | The price of moving within a divisor class | proved | CH01.PROP001, CH13.LEM001, CH13.COR001 | partial |
| [CH23.PROP013](Chapters/CH23.md) | The divisor shadows and the broken symmetries balance exactly | proved | CH23.LEM013, CH01.THM001, CH13.LEM002, CH13.COR002 | partial |
| [CH23.THM018](Chapters/CH23.md) | A factorial obstruction to concentration on low-order spectra | proved | CH23.PROP013, CH02.LEM004, CH13.COR002 | partial |
| [CH23.THM019](Chapters/CH23.md) | What de Finetti charges once and what he charges repeatedly | proved | CH23.LEM013, CH01.THM001, CH10.LEM001, CH10.THM002, CH23.COR014 | partial |
| [CH23.COR015](Chapters/CH23.md) | No parking for families of public answers in the short window | proved | CH23.THM016, CH23.THM017, CH23.PROP010, CH10.LEM001 | partial |
| [CH23.THM020](Chapters/CH23.md) | A vertical price on the Pascal–Muhammad family of births | proved | CH01.PROP003, CH07.COR001, CH09.LEM001, CH09.THM015, CH23.LEM013, CH23.THM019, CH01.LEM005 | partial |
| [CH23.LEM014](Chapters/CH23.md) | The cost of a table and the length of a recipe | proved | CH01.PROP003, CH03.PROP001, CH23.LEM013 | partial |
| [CH23.THM021](Chapters/CH23.md) | The same integer as output address and future input | proved | CH01.THM004, CH01.PROP003, CH03.LEM001, CH23.LEM014 | partial |
| [CH23.THM022](Chapters/CH23.md) | When the parking and diagonal restrictions reinforce one another | proved | CH23.LEM014, CH23.THM021, CH23.THM019, CH23.THM020 | partial |
| [CH23.PROP014](Chapters/CH23.md) | What a larger code must inherit | proved | CH23.THM021, CH23.THM019, CH03.THM001, CH01.PROP003 | partial |
| [CH23.THM023](Chapters/CH23.md) | The encoded family tested on its own prime spectrum | proved | CH05.PROP001, CH05.THM002, CH23.LEM014, CH10.LEM001, CH23.COR014 | partial |
| [CH23.COR016](Chapters/CH23.md) | When the loss of location compounds across scales | proved | CH23.THM023, CH23.THM019, CH23.PROP014 | partial |
| [CH23.THM024](Chapters/CH23.md) | Exact transport of the exponent clocks | proved | CH01.LEM001, CH02.LEM001, CH03.LEM003, CH05.THM002, CH10.LEM001, CH23.THM023 | partial |
| [CH23.THM025](Chapters/CH23.md) | Vertical transport and the overlap of prime powers | proved | CH23.THM024, CH01.THM004, CH03.COR001, CH23.PROP014 | partial |
| [CH23.PROP015](Chapters/CH23.md) | What every strong divisibility sequence transports | proved | CH23.THM024, CH23.THM025, CH01.LEM001, CH03.THM001 | partial |
| [CH23.THM026](Chapters/CH23.md) | Chinese overshoot for a factor and its cofactor | proved | CH05.PROP001, CH05.PROP003, CH23.THM024, CH23.PROP014 | partial |
| [CH23.COR017](Chapters/CH23.md) | The same two clocks separate 11 and 13 | proved | CH23.THM024, CH23.THM026 | partial |
| [CH23.THM027](Chapters/CH23.md) | Three mirror trees and the number of early representatives | proved | CH02.LEM002, CH02.THM001, CH23.PROP013, CH23.THM024, CH23.THM026 | partial |
| [CH23.THM028](Chapters/CH23.md) | The resolution at which the two windows diverge | proved | CH01.PROP001, CH20.LEM001, CH20.THM001, CH05.PROP003, CH23.THM024, CH23.THM026 | partial |
| [CH23.THM029](Chapters/CH23.md) | The angular spectrum of almost every trial after sieving | proved | CH05.LEM002, CH05.THM002, CH05.PROP003, CH20.THM002, CH23.THM024, CH23.THM028 | partial |
| [CH23.PROP016](Chapters/CH23.md) | What de Finetti can price at the scale of one visit | proved | CH23.THM019, CH23.THM026, CH23.THM027, CH23.THM029 | partial |
| [CH23.THM030](Chapters/CH23.md) | A genuine factor pair can share very few transported axes | proved | CH05.PROP001, CH05.PROP003, CH23.THM024, CH23.THM026, CH23.THM027, CH23.THM028, CH23.PROP016 | partial |
| [CH23.THM031](Chapters/CH23.md) | An exact mixing test on every arithmetic volume | proved | CH10.LEM001, CH10.THM002, CH13.THM001, CH13.LEM002, CH23.COR008, CH23.LEM009, CH23.THM010, CH23.THM019 | partial |
| [CH23.THM032](Chapters/CH23.md) | Sharp conversion of boundary loss into predictive error | proved | CH13.LEM001, CH13.COR001, CH14.LEM005, CH23.THM031, CH23.LEM001 | partial |
| [CH23.THM033](Chapters/CH23.md) | From physical boundary to mixing on a lattice or a diagonal | proved | CH13.THM001, CH14.LEM005, CH14.THM005, CH16.LEM002, CH23.THM032, CH23.THM028 | partial |
| [CH23.PROP017](Chapters/CH23.md) | When different directions really compound | proved | CH13.LEM002, CH13.THM002, CH13.COR002, CH14.LEM005, CH14.LEM006, CH23.THM018, CH23.THM033 | partial |
| [CH23.THM034](Chapters/CH23.md) | Joint phase mixing on mixed-radix polytopes | proved | CH01.LEM005, CH07.LEM002, CH07.THM002, CH08.LEM004, CH08.THM006, CH14.LEM005, CH23.THM020 | partial |
| [CH23.THM035](Chapters/CH23.md) | The exact conservation law on a diagonal with unequal precisions | proved | CH01.LEM005, CH07.LEM002, CH13.THM001, CH23.PROP014, CH23.THM031, CH23.THM034 | partial |
| [CH23.COR018](Chapters/CH23.md) | A Gödel reading after a polytope cut | proved | CH01.THM004, CH03.COR001, CH05.THM002, CH18.THM002, CH23.THM010, CH23.THM023, CH23.THM024, CH23.THM031, CH23.THM034, CH23.THM035 | partial |
| [CH23.THM036](Chapters/CH23.md) | The exact cost of concentrating on surviving lifts | proved | CH10.LEM001, CH10.THM002, CH23.THM019, CH23.PROP014, CH23.THM026, CH23.THM031, CH23.THM032, CH23.THM035, CH23.COR018 | partial |
| [CH23.COR019](Chapters/CH23.md) | Almost every cofactor mirror is active on every early row | proved | CH05.PROP001, CH05.PROP003, CH23.THM026, CH23.THM027, CH23.THM028, CH23.THM030, CH23.THM036 | partial |
| [CH23.THM037](Chapters/CH23.md) | The first lift past a cut | proved | CH01.LEM001, CH05.PROP001, CH05.COR001, CH23.PROP014, CH23.THM026 | partial |
| [CH23.THM038](Chapters/CH23.md) | The relative spectrum as a Peano integral | proved | CH05.LEM001, CH05.PROP001, CH05.THM002, CH05.PROP003, CH14.COR002, CH18.LEM003, CH18.THM003, CH23.THM037 | partial |
| [CH23.PROP018](Chapters/CH23.md) | Transporting the modulus and sorting the image | proved | CH23.THM024, CH23.PROP015, CH23.THM027, CH23.THM037 | partial |
| [CH23.THM039](Chapters/CH23.md) | A last tick becomes a midpoint and a face toggle reverses the side | proved | CH23.THM024, CH23.THM027, CH23.PROP018 | partial |
| [CH23.THM040](Chapters/CH23.md) | Which Mersenne spectrum has centre one half? | proved | CH05.PROP001, CH05.THM002, CH05.PROP003, CH23.PROP018, CH23.THM024, CH23.THM029, CH23.THM038 | partial |
| [CH23.THM041](Chapters/CH23.md) | The half-law one Peano integral later | proved | CH05.PROP001, CH05.THM002, CH18.THM003, CH23.THM038, CH23.THM040 | partial |
| [CH23.PROP019](Chapters/CH23.md) | The concentration required to defeat a centre or a sector | proved | CH05.LEM001, CH05.LEM002, CH05.THM002, CH23.THM021, CH23.THM023, CH23.COR018, CH23.THM036, CH23.THM040, CH23.THM041 | partial |
| [CH23.THM042](Chapters/CH23.md) | The assembled Mersenne angle fills the circle | proved | CH01.LEM001, CH01.LEM003, CH05.LEM002, CH23.THM024, CH23.PROP018, CH23.THM040 | partial |
| [CH23.THM043](Chapters/CH23.md) | Covariance of two physical cuts and a recurrence criterion | proved | CH01.LEM003, CH01.PROP001, CH05.LEM002, CH05.PROP001, CH05.PROP003, CH23.PROP015, CH23.THM042 | partial |
| [CH23.THM044](Chapters/CH23.md) | Vertical lifts and the exact resonance of two clocks | proved | CH01.LEM005, CH05.PROP001, CH07.LEM002, CH23.THM025, CH23.THM034, CH23.THM043 | partial |
| [CH23.THM045](Chapters/CH23.md) | How much negentropy can cross a change of order? | proved | CH01.THM003, CH23.PROP018, CH23.THM019, CH23.THM036, CH23.PROP019, CH23.THM042, CH23.THM043, CH23.THM044 | partial |
| [CH25.LEM001](Chapters/CH25.md) | The price of a whole window | proved | CH22.LEM001, CH22.THM001, CH23.THM019, CH23.THM036 | partial |
| [CH25.PROP001](Chapters/CH25.md) | Three sizes of the same deficit | proved | CH25.LEM001, CH22.COR003 | partial |
| [CH25.THM001](Chapters/CH25.md) | A second-moment bound at every length | proved | CH01.LEM003, CH22.LEM003, CH25.LEM001 | partial |
| [CH25.LEM002](Chapters/CH25.md) | One prime can strike only a few of the early survivors | proved | CH22.LEM004, CH25.LEM001 | partial |
| [CH25.LEM003](Chapters/CH25.md) | A weighted square gives a longer initial sieve | proved | CH01.LEM001, CH21.LEM005, CH25.LEM001 | partial |
| [CH25.THM002](Chapters/CH25.md) | Exponential scarcity of nearly empty translates | proved | CH25.LEM001, CH25.LEM002, CH25.LEM003, CH25.THM001 | partial |
| [CH25.PROP002](Chapters/CH25.md) | The arithmetic volume of a twin pair | proved | CH22.LEM001, CH25.LEM001, CH25.PROP001 | partial |
| [CH25.COR001](Chapters/CH25.md) | The deficit forced by a last twin prime pair | proved | CH25.LEM001, CH25.PROP001, CH25.THM001, CH25.THM002, CH25.PROP002, CH23.THM019 | partial |
| [CH25.LEM004](Chapters/CH25.md) | The Goldbach core and its edges | proved | CH25.LEM001, CH25.PROP002 | partial |
| [CH25.PROP003](Chapters/CH25.md) | Which barycentres receive more Haar mass? | proved | CH22.LEM001, CH25.LEM001, CH25.LEM004, CH25.PROP002 | partial |
| [CH25.COR002](Chapters/CH25.md) | One failed barycentre or infinitely many? | proved | CH25.LEM001, CH25.PROP001, CH25.THM002, CH25.LEM004, CH25.PROP003 | partial |
| [CH25.THM003](Chapters/CH25.md) | The square of the Legendre ratio | proved | CH22.COR003, CH25.LEM004, CH25.PROP003 | partial |
| [CH25.PROP004](Chapters/CH25.md) | A prime and twice that prime plus one | proved | CH25.LEM001, CH25.PROP001, CH25.THM002, CH25.PROP002 | partial |
| [CH25.LEM005](Chapters/CH25.md) | Equal density, different prices | proved | CH01.LEM001, CH22.LEM001, CH22.THM001, CH25.LEM001, CH25.PROP002, CH25.PROP004 | partial |
| [CH25.LEM006](Chapters/CH25.md) | A progression reserved for consecutive gaps | proved | CH01.LEM001, CH01.PROP001, CH25.LEM001, CH25.THM002, CH25.PROP002 | partial |
| [CH25.PROP005](Chapters/CH25.md) | How much does consecutiveness cost? | proved | CH22.LEM001, CH25.LEM001, CH25.PROP002, CH25.LEM006 | partial |
| [CH25.THM004](Chapters/CH25.md) | A price for the full Polignac window | proved | CH25.LEM001, CH25.PROP001, CH25.THM002, CH25.LEM006, CH25.PROP005 | partial |
| [CH25.THM005](Chapters/CH25.md) | A dense exceptional set of Haar measure zero | proved | CH01.LEM001, CH25.LEM002, CH25.THM002, CH25.LEM004, CH25.PROP003, CH25.COR002, CH25.THM003, CH25.PROP004, CH25.THM004 | partial |
| [CH25.LEM007](Chapters/CH25.md) | The two Legendre windows | proved | CH22.COR003, CH25.LEM001, CH25.PROP001 | partial |
| [CH25.PROP006](Chapters/CH25.md) | The accumulated rows remember the origin | proved | CH22.COR003, CH25.THM005, CH25.LEM007 | partial |
| [CH25.LEM008](Chapters/CH25.md) | A block down the first column | proved | CH25.LEM001, CH25.PROP001, CH25.LEM007 | partial |
| [CH25.PROP007](Chapters/CH25.md) | Where the missing roots go | proved | CH25.LEM008 | partial |
| [CH25.LEM009](Chapters/CH25.md) | Testing for a fixed divisor | proved | CH25.LEM008, CH25.PROP007 | partial |
| [CH25.PROP008](Chapters/CH25.md) | The polynomial window and a first price | proved | CH25.LEM001, CH25.PROP001, CH25.THM002, CH25.LEM009 | partial |
| [CH25.PROP009](Chapters/CH25.md) | The number field input for higher degrees | proved | CH25.PROP007, CH25.PROP008 | partial |
| [CH25.LEM010](Chapters/CH25.md) | From a smoothed count to the actual cutoff | proved | CH25.PROP007, CH25.PROP008, CH25.PROP009 | partial |
| [CH25.LEM011](Chapters/CH25.md) | Small divisors under the sieve weights | proved | CH25.LEM003, CH25.LEM010 | partial |
| [CH25.THM006](Chapters/CH25.md) | The clipped loss and a stronger price | proved | CH25.LEM002, CH25.LEM003, CH25.THM002, CH25.LEM010, CH25.LEM011 | partial |
| [CH25.PROP010](Chapters/CH25.md) | A void that squares cannot reach | proved | CH25.LEM001, CH25.LEM007, CH25.PROP007 | partial |
| [CH25.LEM012](Chapters/CH25.md) | Averaging the unequal chances at the late primes | proved | CH25.THM001, CH25.LEM007, CH25.PROP010 | partial |
| [CH25.THM007](Chapters/CH25.md) | The price at a square start | proved | CH25.LEM002, CH25.THM005, CH25.THM006, CH25.LEM012 | partial |
| [CH25.COR003](Chapters/CH25.md) | Two directions through the same arithmetic volume | proved | CH25.THM005, CH25.PROP006, CH25.LEM008, CH25.LEM010, CH25.THM006, CH25.THM007 | partial |
| [CH25.LEM013](Chapters/CH25.md) | Six primes cover a complete exponent period | proved | CH25.LEM001, CH25.PROP001 | partial |
| [CH25.PROP011](Chapters/CH25.md) | A progression of prime Sierpiński coefficients | proved | CH25.LEM013 | partial |
| [CH25.THM008](Chapters/CH25.md) | The full Proth row | proved | CH25.LEM001, CH25.PROP001, CH25.THM005, CH25.THM006, CH25.LEM013 | partial |
| [CH25.LEM014](Chapters/CH25.md) | The area between two logarithmic lines | proved | CH25.LEM007, CH25.THM008 | partial |
| [CH25.PROP012](Chapters/CH25.md) | Two translations of one Pierpont shell | proved | CH25.LEM001, CH25.LEM013, CH25.LEM014 | partial |
| [CH25.LEM015](Chapters/CH25.md) | The cost of two sites sharing a strike | proved | CH25.THM001, CH25.PROP012 | partial |
| [CH25.LEM016](Chapters/CH25.md) | The sum over multiplicative orders | proved | CH25.LEM013, CH25.LEM015 | partial |
| [CH25.PROP013](Chapters/CH25.md) | The surviving proportion on the exponent periods | proved | CH25.LEM001, CH25.PROP012, CH25.LEM015, CH25.LEM016 | partial |
| [CH25.THM009](Chapters/CH25.md) | A limit for the actual Pierpont shells | proved | CH25.LEM014, CH25.LEM015, CH25.LEM016, CH25.PROP013 | partial |
| [CH25.THM010](Chapters/CH25.md) | How much the late primes must pay | proved | CH25.LEM001, CH25.LEM014, CH25.LEM015, CH25.THM009 | partial |
| [CH25.THM011](Chapters/CH25.md) | The power law for moving constellations | proved | CH22.COR003, CH25.THM001, CH25.THM003, CH25.THM005 | partial |
| [CH25.LEM017](Chapters/CH25.md) | The order of a fixed taboo menu | proved | CH25.LEM001, CH25.PROP002, CH25.THM011 | partial |
| [CH25.PROP014](Chapters/CH25.md) | Why consecutiveness adds no power | proved | CH25.LEM002, CH25.PROP005, CH25.LEM017 | partial |
| [CH25.COR004](Chapters/CH25.md) | The precise fixed-constellation conjecture | proved | CH25.PROP001, CH25.THM002, CH25.THM004, CH25.THM011, CH25.LEM017, CH25.PROP014 | partial |
| [CH25.THM012](Chapters/CH25.md) | What order alone can determine | proved | CH25.LEM001, CH25.THM002, CH25.THM005, CH25.THM011, CH25.LEM017, CH25.COR004 | partial |
| [CH25.LEM018](Chapters/CH25.md) | Reading the last two denominators in a mirror | proved | CH02.LEM003, CH25.LEM001 | partial |
| [CH25.PROP015](Chapters/CH25.md) | Counting witnesses and counting solutions | proved | CH25.LEM018, CH10.LEM001 | partial |
| [CH25.THM013](Chapters/CH25.md) | One bit is the exact threshold | proved | CH02.LEM003, CH10.LEM001, CH23.THM036, CH25.LEM018, CH25.PROP015 | partial |
| [CH25.COR005](Chapters/CH25.md) | A finite decision for each input | proved | CH25.LEM018, CH25.THM013, CH10.LEM001 | partial |
| [CH25.THM014](Chapters/CH25.md) | Which mirror bits can be added? | proved | CH02.LEM003, CH10.LEM001, CH23.COR019, CH23.THM045, CH25.THM013 | partial |
| [CH25.LEM019](Chapters/CH25.md) | The first row restricts the prime input | proved | CH25.LEM018, CH25.COR005 | partial |
| [CH25.PROP016](Chapters/CH25.md) | An explicit family of independent rows | proved | CH25.THM014, CH25.LEM019 | partial |
| [CH25.LEM020](Chapters/CH25.md) | A weighted prime estimate with an explicit modulus error | proved | CH25.PROP007, CH25.LEM010 | partial |
| [CH25.THM015](Chapters/CH25.md) | The sharp order of the number of independent signs | proved | CH25.THM014, CH25.LEM019, CH25.PROP016, CH25.LEM020 | partial |
| [CH25.THM016](Chapters/CH25.md) | Taboos on the input prime | proved | CH22.LEM001, CH23.THM045, CH25.LEM018, CH25.LEM019, CH25.LEM020 | partial |
| [CH25.LEM021](Chapters/CH25.md) | The obstruction modulo nine | proved | CH25.LEM001, CH25.LEM018 | partial |
| [CH25.PROP017](Chapters/CH25.md) | One new prime for each height | proved | CH25.LEM001, CH25.PROP001, CH25.LEM021 | partial |
| [CH25.LEM022](Chapters/CH25.md) | The size of a cubic surface | proved | CH25.THM001, CH25.PROP017 | partial |
| [CH25.COR006](Chapters/CH25.md) | Exactly which targets pass every congruence test? | proved | CH25.LEM021, CH25.LEM022 | partial |
| [CH25.LEM023](Chapters/CH25.md) | Two distinct translates meet in at most six times the prime | proved | CH25.LEM015, CH25.LEM022 | partial |
| [CH25.THM017](Chapters/CH25.md) | The price of missing a shell of cubes | proved | CH25.LEM001, CH25.PROP001, CH25.THM001, CH25.PROP017, CH25.LEM022, CH25.LEM023 | partial |
| [CH25.THM018](Chapters/CH25.md) | What changes with the resolution? | proved | CH25.LEM001, CH25.THM005, CH25.PROP017, CH25.THM017 | partial |
| [CH25.THM019](Chapters/CH25.md) | An ordinary address can be rarer than a void | proved | CH25.THM005, CH25.PROP017, CH25.LEM022, CH25.THM017, CH25.THM018 | partial |
| [CH25.LEM024](Chapters/CH25.md) | Which indices have to be tested? | proved | CH23.THM024, CH23.PROP015 | partial |
| [CH25.PROP018](Chapters/CH25.md) | Four volumes in the Mersenne calculation | proved | CH23.THM024, CH23.THM026, CH23.COR017, CH23.THM028, CH23.PROP016, CH25.LEM024 | partial |
| [CH25.LEM025](Chapters/CH25.md) | Both Fibonacci progressions | proved | CH23.PROP015, CH25.LEM024, CH25.PROP018 | partial |
| [CH25.LEM026](Chapters/CH25.md) | Extra congruences that preserve every physical hit | proved | CH25.PROP018, CH25.LEM025, CH23.PROP015 | partial |
| [CH25.PROP019](Chapters/CH25.md) | The count, the frequency and the price of one hit | proved | CH25.LEM001, CH25.PROP001, CH25.PROP018, CH25.LEM025, CH25.LEM026, CH23.PROP016 | partial |
| [CH25.LEM027](Chapters/CH25.md) | How little weight the early primes carry | proved | CH25.LEM002, CH25.LEM025, CH25.PROP019 | partial |
| [CH25.THM020](Chapters/CH25.md) | The leading weight of each list | proved | CH21.PROP007, CH25.LEM026, CH25.LEM027, CH25.PROP019 | partial |
| [CH25.THM021](Chapters/CH25.md) | The price of a matching | proved | CH25.LEM001, CH25.LEM024, CH25.PROP019, CH25.LEM027 | partial |
| [CH25.PROP020](Chapters/CH25.md) | When one prime can pretend to be many | proved | CH25.THM021, CH23.PROP015 | partial |
| [CH25.LEM028](Chapters/CH25.md) | Almost all the weight can be assigned to separate rows | proved | CH25.THM020, CH25.THM021, CH25.LEM026 | partial |
| [CH25.THM022](Chapters/CH25.md) | The sharp price of a compulsory hit on every row | proved | CH25.LEM001, CH25.THM020, CH25.THM021, CH25.LEM028 | partial |
| [CH25.COR007](Chapters/CH25.md) | Accumulation over every late index | proved | CH25.THM020, CH25.THM021, CH25.LEM028, CH25.THM022 | partial |
| [CH25.PROP021](Chapters/CH25.md) | A general sequence and two opposite outcomes | proved | CH23.PROP015, CH25.LEM024, CH25.THM021, CH25.PROP020 | partial |
| [CH25.THM023](Chapters/CH25.md) | A Poisson law and the price of an empty block | proved | CH25.THM020, CH25.LEM028, CH25.THM022 | partial |
| [CH25.THM024](Chapters/CH25.md) | A single address across all heights | proved | CH25.THM020, CH25.LEM027, CH25.LEM028, CH25.THM023 | partial |
| [CH25.THM025](Chapters/CH25.md) | Arbitrary prime patterns at Mersenne growth | proved | CH21.PROP007, CH23.PROP015, CH25.PROP021, CH25.THM020, CH25.COR007, CH25.THM024 | partial |
| [CH25.COR008](Chapters/CH25.md) | One failure, many failures and the price of a tail | proved | CH25.LEM001, CH25.THM002, CH25.COR001, CH25.COR002, CH25.PROP004, CH25.THM004, CH25.THM006, CH25.THM007, CH25.THM008, CH25.PROP014, CH25.COR004, CH25.THM021, CH25.COR007 | partial |
| [CH26.LEM001](Chapters/CH26.md) | Three logarithms and two size variables | proved | CH01.LEM001 | partial |
| [CH26.LEM002](Chapters/CH26.md) | The two largest ratios below 10080 | proved | CH26.LEM001 | partial |
| [CH26.THM001](Chapters/CH26.md) | The first failure would set a record | proved | CH26.LEM001, CH26.LEM002 | partial |
| [CH26.LEM003](Chapters/CH26.md) | The gain from the next digit | proved | CH26.LEM001, CH26.LEM002 | partial |
| [CH26.PROP001](Chapters/CH26.md) | What one exchange forces | proved | CH26.LEM003 | partial |
| [CH26.THM002](Chapters/CH26.md) | The unique primorial layers and a finite search | proved | CH26.PROP001, CH26.LEM003, CH26.LEM001 | partial |
| [CH26.PROP002](Chapters/CH26.md) | Breaking seven at the budget 210 | proved | CH26.LEM003, CH26.PROP001, CH26.THM002 | partial |
| [CH26.COR001](Chapters/CH26.md) | When can the layers be collected into factorials? | proved | CH26.THM002 | partial |
| [CH26.LEM004](Chapters/CH26.md) | The first nonzero coordinate | proved | CH26.LEM003 | partial |
| [CH26.THM003](Chapters/CH26.md) | An exact divisor law on a product of projective spaces | proved | CH01.LEM001, CH26.LEM003, CH26.LEM004 | partial |
| [CH26.PROP003](Chapters/CH26.md) | One integer period produces the entire invariant law | proved | CH01.LEM001, CH26.LEM004, CH26.THM003 | partial |
| [CH26.PROP004](Chapters/CH26.md) | The same volume counts planar lattices | proved | CH26.THM003, CH01.LEM001 | partial |
| [CH26.THM004](Chapters/CH26.md) | What survives when we erase digits? | proved | CH01.LEM001, CH01.THM001, CH26.LEM003, CH26.THM003, CH26.PROP003 | partial |
| [CH26.COR002](Chapters/CH26.md) | Charging a shared layer only once | proved | CH26.THM004, CH26.LEM003, CH23.THM019, CH25.LEM001 | partial |
| [CH26.THM005](Chapters/CH26.md) | Robin as the negentropy of an arithmetic volume | proved | CH26.LEM001, CH26.THM001, CH26.THM003, CH26.THM004, CH25.LEM001 | partial |
| [CH26.THM006](Chapters/CH26.md) | An exact test for approaching the upper limit | proved | CH26.LEM001, CH26.LEM003, CH26.PROP003, CH26.THM005 | partial |
| [CH26.COR003](Chapters/CH26.md) | Two families with arbitrarily long trains | proved | CH26.LEM003, CH26.THM005, CH26.THM006 | partial |
| [CH26.LEM005](Chapters/CH26.md) | A constant density on the occupied cells | proved | CH26.THM003, CH26.LEM001 | partial |
| [CH26.PROP005](Chapters/CH26.md) | The exact cost of a missing cell | proved | CH26.LEM005 | partial |
| [CH26.LEM006](Chapters/CH26.md) | Trading the largest prime for a smaller one | proved | CH26.LEM003, CH26.PROP001, CH26.THM002 | partial |
| [CH26.LEM007](Chapters/CH26.md) | Trading a stack of digits for the next prime | proved | CH26.LEM003, CH26.PROP001, CH26.LEM006 | partial |
| [CH26.THM007](Chapters/CH26.md) | Robin’s test on a fixed half-window | proved | CH26.THM001, CH26.LEM005, CH26.PROP005, CH26.LEM006, CH26.LEM007 | partial |
| [CH26.COR004](Chapters/CH26.md) | How far does the straight line extend? | proved | CH26.PROP005, CH26.LEM006, CH26.LEM007 | partial |
| [CH26.PROP006](Chapters/CH26.md) | Coupling the two prime products | proved | CH26.LEM004, CH26.THM003, CH22.LEM003 | partial |
| [CH26.LEM008](Chapters/CH26.md) | From logarithms to harmonic length | proved | CH26.LEM005, CH26.COR004, CH26.PROP006, CH20.COR002, CH22.LEM003, CH22.THM003 | partial |
| [CH26.THM008](Chapters/CH26.md) | A uniform comparison by switching one prime at a time | proved | CH26.PROP006, CH26.LEM008, CH26.COR004, CH22.THM003, CH26.THM007 | partial |
| [CH26.COR005](Chapters/CH26.md) | A complementary observation in the primorial block | proved | CH26.THM008, CH26.THM007, CH22.LEM003, CH22.THM003 | partial |
| [CH26.THM009](Chapters/CH26.md) | A positive limiting distance at the scale of cells | proved | CH26.LEM005, CH26.LEM008, CH26.THM008, CH22.THM003 | partial |
| [CH26.LEM009](Chapters/CH26.md) | Removing the upper limits on the exponents | proved | CH26.LEM003, CH26.LEM006, CH26.LEM007, CH26.THM007, CH26.LEM008 | partial |
| [CH26.LEM010](Chapters/CH26.md) | The centered cut and the primes above the support | proved | CH26.LEM005, CH26.LEM009, CH22.THM003, CH26.THM009 | partial |
| [CH26.THM010](Chapters/CH26.md) | The largest discrepancy and its location | proved | CH26.LEM008, CH26.THM009, CH26.LEM009, CH26.LEM010 | partial |
| [CH26.COR006](Chapters/CH26.md) | Three different signs from the same distribution | proved | CH26.PROP005, CH26.THM007, CH26.THM009, CH26.LEM009, CH26.LEM010, CH26.THM010 | partial |
| [CH26.PROP007](Chapters/CH26.md) | Limits on either side of the half-window | proved | CH26.LEM008, CH26.THM010, CH26.COR006 | partial |
| [CH26.COR007](Chapters/CH26.md) | The sign that would decide Robin’s criterion | proved | CH26.THM001, CH26.THM005, CH26.PROP005, CH26.THM007, CH26.COR004, CH26.COR006, CH26.PROP007 | partial |
| [CH26.LEM011](Chapters/CH26.md) | Two charges against the same primorial | proved | CH26.LEM001, CH26.LEM003, CH26.THM003, CH26.LEM009 | partial |
| [CH26.PROP008](Chapters/CH26.md) | A finite upper bound on the search | proved | CH26.LEM011, CH26.PROP001, CH26.THM002 | partial |
| [CH26.THM011](Chapters/CH26.md) | The strict tangent test | proved | CH26.LEM003, CH26.LEM011, CH26.PROP008 | partial |
| [CH26.LEM012](Chapters/CH26.md) | From exponent vectors to prefixes | proved | CH26.PROP008, CH26.THM011, CH26.LEM003 | partial |
| [CH26.LEM013](Chapters/CH26.md) | Certifying a minimum without assuming that all scores differ | proved | CH26.PROP008, CH26.LEM012 | partial |
| [CH26.PROP009](Chapters/CH26.md) | Two tangent prices can survive | proved | CH26.PROP008, CH26.THM011, CH26.LEM012, CH26.LEM013 | partial |
| [CH26.THM012](Chapters/CH26.md) | All optimizing integers form a divisibility chain | proved | CH26.COR002, CH26.PROP008, CH26.THM011 | partial |
| [CH26.COR008](Chapters/CH26.md) | Which record does an optimum set? | proved | CH26.LEM003, CH26.THM001, CH26.THM011, CH26.PROP009 | partial |
| [CH26.LEM014](Chapters/CH26.md) | The price of the omitted prime tail | proved | CH26.LEM011 | partial |
| [CH26.LEM015](Chapters/CH26.md) | The size charge and its inverse | proved | CH26.LEM001, CH26.LEM011, CH26.THM011 | partial |
| [CH26.PROP010](Chapters/CH26.md) | A profile with two equal leading costs | proved | CH26.THM002, CH26.LEM011, CH26.PROP008, CH26.LEM014, CH26.LEM015 | partial |
| [CH26.LEM016](Chapters/CH26.md) | Why the second layer cannot disappear | proved | CH26.LEM011, CH26.LEM014, CH26.LEM015, CH26.PROP010 | partial |
| [CH26.THM013](Chapters/CH26.md) | The optimal cost of breaking the primorial | proved | CH26.PROP008, CH26.LEM014, CH26.LEM015, CH26.PROP010, CH26.LEM016 | partial |
| [CH26.COR009](Chapters/CH26.md) | How much can a nearly optimal profile move? | proved | CH26.LEM016, CH26.THM013 | partial |
| [CH26.THM014](Chapters/CH26.md) | A cutoff for every fixed height | proved | CH26.LEM003, CH26.THM011, CH26.THM013, CH26.LEM014 | partial |
| [CH26.PROP011](Chapters/CH26.md) | The continuous radius and the two smooth costs | proved | CH26.LEM009, CH26.LEM014, CH26.LEM015, CH26.THM013, CH26.THM014 | partial |
| [CH26.COR010](Chapters/CH26.md) | The first two corrections to the price | proved | CH26.PROP011 | partial |
| [CH26.THM015](Chapters/CH26.md) | The sum of the digit prices and the correction for curvature | proved | CH26.LEM003, CH26.LEM011, CH26.THM011, CH26.LEM014, CH26.THM013, CH26.THM014 | partial |
| [CH26.COR011](Chapters/CH26.md) | At most one undecided prime in each layer | proved | CH26.LEM012, CH26.THM013, CH26.THM014, CH26.THM015, CH26.PROP011, CH26.COR010 | partial |
| [CH26.LEM017](Chapters/CH26.md) | The five small supports | proved | CH26.THM001, CH26.PROP001, CH26.THM002, CH26.LEM013 | partial |
| [CH26.THM016](Chapters/CH26.md) | The exact margin on a primorial | proved | CH26.THM001, CH26.THM002, CH26.LEM011, CH26.PROP008, CH26.LEM017 | partial |
| [CH26.THM017](Chapters/CH26.md) | Every optimizer sees the harmonic half-window | proved | CH26.LEM005, CH26.PROP005, CH26.THM007, CH26.PROP008, CH26.THM011, CH26.THM013, CH26.THM014, CH26.THM016 | partial |
| [CH26.LEM018](Chapters/CH26.md) | The correct length to subtract | proved | CH26.LEM001, CH26.LEM014 | partial |
| [CH26.PROP012](Chapters/CH26.md) | The endpoint term and the prime tail | proved | CH26.LEM011, CH26.LEM014, CH26.LEM018 | partial |
| [CH26.THM018](Chapters/CH26.md) | Recovering the prime product by moving the lower endpoint | proved | CH26.PROP012, CH26.LEM018 | partial |
| [CH26.COR012](Chapters/CH26.md) | No loss in the upper limit | proved | CH26.THM018, CH26.LEM018, CH26.PROP012 | partial |
| [CH26.PROP013](Chapters/CH26.md) | Consecutive squares suffice | proved | CH26.LEM018, CH26.COR012 | partial |
| [CH26.PROP014](Chapters/CH26.md) | Removing the prime locations | proved | CH05.LEM002, CH05.LEM003, CH05.LEM004, CH05.PROP002, CH26.LEM014, CH26.PROP013 | partial |
| [CH26.LEM019](Chapters/CH26.md) | What the Nicolas estimates give at the primes | proved | CH26.LEM001, CH26.LEM011, CH26.THM016 | partial |
| [CH26.THM019](Chapters/CH26.md) | The sharp Robin margin | proved | CH26.THM013, CH26.THM016, CH26.THM017, CH26.LEM019 | partial |
| [CH26.COR013](Chapters/CH26.md) | A finite test at each scale | proved | CH26.COR012, CH26.PROP013, CH26.PROP014, CH26.LEM019, CH26.THM019 | partial |
| [CH26.THM020](Chapters/CH26.md) | A local test using only counts in one band | proved | CH26.PROP013, CH26.PROP014, CH26.COR013 | partial |
| [CH26.PROP015](Chapters/CH26.md) | If RH fails, every finite margin recurs arbitrarily closely | proved | CH26.THM013, CH26.LEM019, CH26.THM019 | partial |
| [CH26.LEM020](Chapters/CH26.md) | The common oscillation under RH | proved | CH26.THM013, CH26.COR012, CH26.PROP014, CH26.LEM019, CH26.COR013, CH26.THM020 | partial |
| [CH26.THM021](Chapters/CH26.md) | The spectrum from local counts alone | proved | CH26.THM017, CH26.THM019, CH26.LEM020 | partial |
| [CH26.COR014](Chapters/CH26.md) | Recurring low margins and the local threshold | proved | CH26.THM019, CH26.THM020, CH26.LEM020, CH26.THM021 | partial |
| [CH27.LEM001](Chapters/CH27.md) | The two costs of a predicate | proved | CH01.LEM001, CH23.THM019 | partial |
| [CH27.THM001](Chapters/CH27.md) | The least change of law that forces an answer | proved | CH27.LEM001, CH10.THM002, CH23.THM036 | partial |
| [CH27.COR001](Chapters/CH27.md) | Counting, negentropy and successive demands | proved | CH27.LEM001, CH27.THM001, CH23.THM019 | partial |
| [CH27.PROP001](Chapters/CH27.md) | What a refinement preserves | proved | CH01.LEM001, CH01.THM001, CH27.LEM001 | partial |
| [CH27.THM002](Chapters/CH27.md) | Why the price is logarithmic | proved | — | partial |
| [CH27.THM003](Chapters/CH27.md) | Two translated twin tests on one address | proved | CH01.LEM001, CH22.LEM001, CH25.LEM001, CH27.PROP001, CH27.COR001 | partial |
| [CH27.PROP002](Chapters/CH27.md) | Six gives the smallest positive overlap | proved | CH27.THM003, CH27.COR001 | partial |
| [CH27.COR002](Chapters/CH27.md) | All 210 shifts and their prices | proved | CH27.THM003, CH27.PROP002 | partial |
| [CH27.LEM002](Chapters/CH27.md) | Continuity on a common address | proved | CH27.LEM001, CH24.LEM001 | partial |
| [CH27.THM004](Chapters/CH27.md) | The sharp change in cost under disagreement | proved | CH27.LEM001, CH27.LEM002 | partial |
| [CH27.COR003](Chapters/CH27.md) | What two marginal prices leave undetermined | proved | CH27.LEM001, CH27.LEM002, CH27.COR002 | partial |
| [CH27.LEM003](Chapters/CH27.md) | The two stopping laws | proved | CH01.LEM001, CH01.THM001, CH27.PROP001 | partial |
| [CH27.PROP003](Chapters/CH27.md) | The exact joint law on one address | proved | CH27.LEM003, CH27.COR003, CH23.THM045 | partial |
| [CH27.THM005](Chapters/CH27.md) | Every value is a first-zero mass | proved | CH27.LEM003 | partial |
| [CH27.COR004](Chapters/CH27.md) | Effective choices without testing equality | proved | CH27.LEM003, CH27.THM005 | partial |
| [CH27.THM006](Chapters/CH27.md) | Separating and decoding the first different bit | proved | CH27.LEM003 | partial |
| [CH27.COR005](Chapters/CH27.md) | The first exception fixes a narrow price interval | proved | CH27.LEM001, CH27.LEM003, CH27.THM006 | partial |
| [CH27.PROP004](Chapters/CH27.md) | Boolean operations on the code | proved | CH27.LEM002, CH27.LEM003, CH27.THM006 | partial |
| [CH27.LEM004](Chapters/CH27.md) | The intervals that contain all codes | proved | CH27.LEM003, CH27.THM005, CH27.THM006 | partial |
| [CH27.THM007](Chapters/CH27.md) | The unresolved variation equals the proportion of units | proved | CH27.LEM003, CH27.THM006, CH27.LEM004 | partial |
| [CH27.PROP005](Chapters/CH27.md) | An exact formula at every radius | proved | CH27.LEM003, CH27.THM006, CH27.THM007 | partial |
| [CH27.COR006](Chapters/CH27.md) | The rate of logical continuity | proved | CH27.LEM001, CH27.LEM003, CH27.THM007, CH20.THM002, CH20.COR002 | partial |
| [CH27.THM008](Chapters/CH27.md) | The divisor sum from the modulus | proved | CH27.THM007, CH26.LEM003, CH26.LEM001, CH26.THM016 | partial |
| [CH27.COR007](Chapters/CH27.md) | Independence of the endpoint and the case 10080 | proved | CH27.THM007, CH27.THM008, CH26.LEM002 | partial |
| [CH27.LEM005](Chapters/CH27.md) | A witness and a counterexample | proved | CH27.LEM001, CH27.COR001, CH27.LEM003 | partial |
| [CH27.PROP006](Chapters/CH27.md) | One integer supplies all the lists | proved | CH01.LEM001, CH01.THM001, CH27.PROP001, CH27.LEM003 | partial |
| [CH27.LEM006](Chapters/CH27.md) | The exact probability error from truncating the lists | proved | CH27.LEM002, CH27.LEM003, CH27.PROP006 | partial |
| [CH27.THM009](Chapters/CH27.md) | Countable truth from ordered limits | proved | CH27.LEM005, CH27.PROP006, CH27.LEM006 | partial |
| [CH27.COR008](Chapters/CH27.md) | Several names for one object | proved | CH27.LEM003, CH27.PROP006, CH27.THM009 | partial |
| [CH27.THM010](Chapters/CH27.md) | One table gives two opposite answers | proved | CH27.LEM003, CH27.LEM005, CH27.THM009 | partial |
| [CH27.THM011](Chapters/CH27.md) | What the diagonal remembers about the primes | proved | CH27.LEM003, CH27.THM010, CH27.COR006 | partial |
| [CH27.COR009](Chapters/CH27.md) | The cost of missing every later twin pair | proved | CH27.LEM003, CH27.LEM005, CH27.THM009 | partial |
| [CH27.LEM007](Chapters/CH27.md) | The exact test for a change of presentation | proved | CH27.LEM001, CH27.PROP001, CH27.COR003 | partial |
| [CH27.THM012](Chapters/CH27.md) | The sharp price of independent repetition | proved | CH27.LEM001, CH27.COR001, CH27.LEM007 | partial |
| [CH27.PROP007](Chapters/CH27.md) | Which permutations can change the names cheaply? | proved | CH27.LEM003, CH27.COR008, CH27.LEM007 | partial |
| [CH27.COR010](Chapters/CH27.md) | Joint observations and the two prime readings | proved | CH27.COR003, CH27.LEM003, CH27.COR006, CH27.LEM007, CH27.THM012 | partial |
| [CH27.CONJ001](Chapters/CH27.md) | The strong Primorial Conjecture | open | CH27.PROP001, CH27.THM009, CH27.COR008, CH27.LEM007, CH27.THM012, CH27.COR010, CH25.LEM001, CH27.LEM003 | partial |
| [CH27.LEM008](Chapters/CH27.md) | The score forced by a cell | proved | CH01.LEM001, CH01.THM001, CH27.LEM001, CH27.THM001, CH23.THM036 | partial |
| [CH27.PROP008](Chapters/CH27.md) | Exactly how much disagreement a projection hides | proved | CH27.LEM002, CH27.LEM008 | partial |
| [CH27.THM013](Chapters/CH27.md) | The parent score is the average of its children | proved | CH01.THM001, CH10.THM002, CH27.PROP001, CH27.LEM008 | partial |
| [CH27.COR011](Chapters/CH27.md) | The exact decrease in disagreement | proved | CH27.THM013, CH23.COR011 | partial |
| [CH27.THM014](Chapters/CH27.md) | Convergence of the scores | proved | CH27.PROP008, CH27.THM013, CH27.COR011, CH23.COR011 | partial |
| [CH27.LEM009](Chapters/CH27.md) | When every continuation agrees | proved | CH01.LEM001, CH27.LEM008, CH27.THM013 | partial |
| [CH27.PROP009](Chapters/CH27.md) | A score of one with no finite certificate anywhere | proved | CH01.LEM001, CH27.LEM003, CH27.LEM008, CH27.COR011, CH27.THM014, CH27.LEM009 | partial |
| [CH27.THM015](Chapters/CH27.md) | Identical scores and different waiting times | proved | CH27.LEM003, CH27.LEM008, CH27.LEM009, CH27.PROP009 | partial |
| [CH27.PROP010](Chapters/CH27.md) | Which prime should we inspect next? | proved | CH01.THM001, CH27.LEM003, CH27.THM015 | partial |
| [CH27.THM016](Chapters/CH27.md) | The cheapest exact residue certificate | proved | CH27.LEM001, CH27.LEM003, CH27.LEM009, CH27.THM015, CH27.PROP010, CH20.THM002, CH20.COR002, CH27.COR006 | partial |
| [CH27.COR012](Chapters/CH27.md) | The best search with a fixed budget in bits | proved | CH27.PROP010, CH27.THM016, CH20.THM002, CH20.COR002, CH27.COR006 | partial |
| [CH27.THM017](Chapters/CH27.md) | Every possible waiting law at constant score one | proved | CH01.LEM001, CH27.LEM008, CH27.LEM009, CH27.PROP009 | partial |
| [CH27.COR013](Chapters/CH27.md) | The proportion of units measures continuity and the wait for certainty | proved | CH27.THM007, CH27.THM008, CH27.COR007, CH27.THM015, CH27.THM016, CH27.COR012, CH26.LEM001, CH26.LEM011, CH25.PROP002 | partial |
| [CH09.THM025](Chapters/CH09.md) | A complete lap from adjacent exits near a shorter A run | proved | CH01.LEM005, CH04.PROP004, CH04.COR005, CH09.THM016 | partial |
| [CH09.THM026](Chapters/CH09.md) | Disjoint complete laps from complementary X words | proved | CH01.LEM005, CH02.PROP002, CH02.PROP003, CH03.THM002, CH04.PROP001, CH09.THM016, CH09.THM025 | partial |

## Approved objectives

The proposed reading order below is editorial. A chapter link carries no proof status. CH24 is a synthesis. CH01–CH23 each have a named prospective result.

| Chapter | Objective | Planned inputs | Registered claims |
|---|---|---|---:|
| [CH01](Chapters/CH01.md) | hereditary Primorial fractal theorem | — | 13 |
| [CH02](Chapters/CH02.md) | Primorial symmetry algebra | CH01 | 16 |
| [CH03](Chapters/CH03.md) | relative arithmetic dimensionality and complexity-inversion theorem | CH01, CH02 | 16 |
| [CH04](Chapters/CH04.md) | recursive spirality and spectral redistribution theorem | CH01, CH02 | 28 |
| [CH05](Chapters/CH05.md) | pointwise relative spectral Haarness and spin confinement | CH01, CH04 | 16 |
| [CH06](Chapters/CH06.md) | compounded arithmetic cancellation through independent symmetries | CH01, CH02, CH04, CH05 | 20 |
| [CH07](Chapters/CH07.md) | hereditary coprime Baker theorem | CH01, CH03, CH04 | 27 |
| [CH08](Chapters/CH08.md) | multidimensional Pascal–Muhammad equation | CH03, CH06, CH07 | 35 |
| [CH09](Chapters/CH09.md) | exponential reproduction of arithmetic mixing opportunities | CH07, CH08 | 48 |
| [CH10](Chapters/CH10.md) | fundamental laws of arithmodynamics | CH01, CH04 | 31 |
| [CH11](Chapters/CH11.md) | arithmodynamic equations of state | CH08, CH10 | 35 |
| [CH12](Chapters/CH12.md) | Pascal–CCT path-integral theorem | CH05, CH08, CH10, CH11 | 32 |
| [CH13](Chapters/CH13.md) | discrete arithmetic conservation theorem | CH01, CH02, CH04, CH07, CH10 | 32 |
| [CH14](Chapters/CH14.md) | arithmetic Gauss–Green theorem | CH05, CH13 | 32 |
| [CH15](Chapters/CH15.md) | protected arithmetic mixing theorem | CH07, CH09, CH10, CH13 | 33 |
| [CH16](Chapters/CH16.md) | multidimensional arithmetic volume theorem | CH01, CH02, CH04, CH06, CH07 | 32 |
| [CH17](Chapters/CH17.md) | compounded boundary-energy theorem | CH01, CH04, CH13, CH14, CH16 | 32 |
| [CH18](Chapters/CH18.md) | bidirectional arithmetic volume rigidity theorem | CH05, CH14, CH16, CH17 | 32 |
| [CH19](Chapters/CH19.md) | grand cooperation theorem of Primorial Theory | CH06, CH07, CH08, CH09, CH12, CH13, CH14, CH15, CH16, CH17, CH18 | 32 |
| [CH20](Chapters/CH20.md) | Legendre window mixing theorem | CH16, CH17, CH18, CH19 | 32 |
| [CH21](Chapters/CH21.md) | uniform short-window Primorial theorem | CH16, CH17, CH18, CH19, CH20 | 32 |
| [CH22](Chapters/CH22.md) | collective spectral rigidity theorem | CH16, CH17, CH20, CH21 | 32 |
| [CH23](Chapters/CH23.md) | general Primorial Haarness theorem | CH13, CH15, CH17, CH18, CH19, CH20, CH21, CH22 | 97 |
| [CH24](Chapters/CH24.md) | applications, exact limits and classified inventory | CH03, CH07, CH09, CH15, CH19, CH20, CH21, CH22, CH23 | 34 |

## Book IX · Continuation

The [edition index](Ledger/edition.json) records the source of each brief. Session plans establish scope. The claim register gives proof status.

| Chapter | Preparation | Planned inputs | Registered claims |
|---|---|---|---:|
| [CH25](Chapters/CH25.md) | [026](Sessions/026.md) · [026.1](Sessions/026.1.md) | CH02, CH10, CH20, CH22, CH23, CH24 | 82 |
| [CH26](Chapters/CH26.md) | [027](Sessions/027.md) | CH01, CH20, CH21, CH22, CH23, CH25 | 70 |
| [CH27](Chapters/CH27.md) | [028](Sessions/028.md) · [028.1](Sessions/028.1.md) | CH01, CH10, CH20, CH22, CH23, CH24, CH25, CH26 | 50 |

## Conditional uses of the CCT rate

**Chapter 5 review.** [The two angular estimates](Chapters/CH05.md) establish the proposed rate in CH05.THM001 and improve it in CH05.THM002. CH05.COR002 supplies uniform spin confinement with the complete odd-prime denominator. The labels below record intake status. The imported applications retain their separate proof obligations.

These links identify the exact steps affected by the [CCT audit](PROOF_AUDIT.md). They are separate from the imported compendium graph.

| Discussion | Proposed input | Scope of dependence |
|---|---|---|
| [ARC.S07.03](Archive/S07.md) | [ARC.S07.04](Archive/S07.md) | The proposed pointwise angular rate needs the full analytic estimate. Overshoot alone does not give the rate. |
| [ARC.S08.01](Archive/S08.md) | [ARC.S07.04](Archive/S07.md) | The proposed spin-prefix rate needs uniform truncated sums and a common full-row denominator. Full-row centrality alone does not give it. |
| [ARC.S08.05](Archive/S08.md) | [ARC.S08.01](Archive/S08.md) | The horizontal spin bound uses differences of prefixes. The vertical complete-cycle bound is independent. |
| [ARC.S08.05](Archive/S08.md) | [ARC.S07.04](Archive/S07.md) | The angular version also needs sector-uniform discrepancy on arbitrary prime bands. The signed-spin estimate alone is insufficient. |
| [ARC.S08.06](Archive/S08.md) | [ARC.S08.01](Archive/S08.md) | The size bound for the horizontal primitive uses prefix control. The finite discrete curl identity is independent. |
| [ARC.S08.07](Archive/S08.md) | [ARC.S07.03](Archive/S07.md) | The divisor-cube rate uses the pointwise angular bound at each divisor with an explicit convention for empty spectra. |
| [ARC.S08.08](Archive/S08.md) | [ARC.S08.01](Archive/S08.md) | The summary invokes prefix confinement. |
| [ARC.S08.08](Archive/S08.md) | [ARC.S08.07](Archive/S08.md) | The summary invokes the conditional cube estimate. |
| [ARC.S09.06](Archive/S09.md) | [ARC.S07.03](Archive/S07.md) | Pointwise angular balance would yield a full-row spin estimate. The separate complete-block expectation needs no CCT input. |

## Source results

The [source inventory](Ledger/source-results.json) preserves all 160 indexed entries and byte locations. The [dependency table](Ledger/source-edges.tsv) records 270 edges declared by DIA and ISO, 44 explicit links in other proofs and 52 inferred reading links. An empty cell indicates no link recorded. The source graph is acyclic. Its edges still need mathematical review.

All entries below have intake status **imported**. Original labels describe the source’s own scope. PFM and DIA both use L-numbers. ISO’s references to the previous harvest refer to PFM. VX is counted once, including its eleven lemmas, one corollary and two theorems. VX code and figures link at section level.

### DIA

| Result | Title | Source label | Inputs | Section assets |
|---|---|---|---|---|
| [DIA.L01](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l01) | Unique parent, cycle-free addresses and depth | L01 | — | [DIA-001](Figures/Source/DIA-001.svg) · [DIA-B002](Lean/Source/DIA-B002.lean.txt) |
| [DIA.L02](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l02) | Affine word grammar and universal legality | L02 | DIA.L01 | [DIA-002](Figures/Source/DIA-002.svg) · [DIA-B003](Lean/Source/DIA-B003.lean.txt) |
| [DIA.L03](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l03) | The V-gear and exact valuations | L03 | — | [DIA-003](Figures/Source/DIA-003.svg) · [DIA-B004](Lean/Source/DIA-B004.lean.txt) |
| [DIA.L04](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l04) | AC-to-SG and exact binary suffix cylinders | L04 | DIA.L02, DIA.L01 | [DIA-004](Figures/Source/DIA-004.svg) · [DIA-B005](Lean/Source/DIA-B005.lean.txt) |
| [DIA.L05](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l05) | Exact diagonal recursion and multiplicities | L05 | DIA.L02, DIA.L03 | [DIA-005](Figures/Source/DIA-005.svg) · [DIA-006](Figures/Source/DIA-006.svg) · [DIA-007](Figures/Source/DIA-007.svg) · [DIA-B006](Lean/Source/DIA-B006.lean.txt) |
| [DIA.L06](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l06) | Nested phase lifts and balanced orientations | L06 | DIA.L02, DIA.L03, DIA.L04, DIA.L05 | [DIA-008](Figures/Source/DIA-008.svg) · [DIA-B007](Lean/Source/DIA-B007.lean.txt) |
| [DIA.L07](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l07) | Column difference-isometry and the hypercube | L07 | DIA.L05, DIA.L06 | [DIA-009](Figures/Source/DIA-009.svg) · [DIA-010](Figures/Source/DIA-010.svg) · [DIA-B008](Lean/Source/DIA-B008.lean.txt) |
| [DIA.L08](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l08) | Exact global autocorrelation | L08 | DIA.L06 | [DIA-011](Figures/Source/DIA-011.svg) · [DIA-B009](Lean/Source/DIA-B009.lean.txt) |
| [DIA.L09](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l09) | Physical S/G identities and the polar pincer | L09 | DIA.L02 | [DIA-012](Figures/Source/DIA-012.svg) · [DIA-B010](Lean/Source/DIA-B010.lean.txt) |
| [DIA.L10](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l10) | The persistent alternating palindrome in every diagonal | L10 | DIA.L03, DIA.L06, DIA.L09 | [DIA-013](Figures/Source/DIA-013.svg) · [DIA-B011](Lean/Source/DIA-B011.lean.txt) |
| [DIA.L11](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l11) | Recursive subcube embedding and prefix-conditioned balance | L11 | DIA.L02, DIA.L03, DIA.L04, DIA.L05, DIA.L06, DIA.L07 | [DIA-014](Figures/Source/DIA-014.svg) · [DIA-B012](Lean/Source/DIA-B012.lean.txt) |
| [DIA.L12](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l12) | Mirror squared as a phase-cost involution | L12 | DIA.L02, DIA.L03 | [DIA-015](Figures/Source/DIA-015.svg) · [DIA-B013](Lean/Source/DIA-B013.lean.txt) |
| [DIA.L13](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l13) | Whole-word horizontal isometry at equal height | L13 | DIA.L02, DIA.L03 | [DIA-016](Figures/Source/DIA-016.svg) · [DIA-B014](Lean/Source/DIA-B014.lean.txt) |
| [DIA.L14](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l14) | Inherited precision under arbitrary legal suffixes | L14 | DIA.L02, DIA.L13 | [DIA-017](Figures/Source/DIA-017.svg) · [DIA-B015](Lean/Source/DIA-B015.lean.txt) |
| [DIA.L15](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l15) | Compounded exchange coordinates and independent switches | L15 | DIA.L01, DIA.L02, DIA.L03, DIA.L08, DIA.L13 | [DIA-018](Figures/Source/DIA-018.svg) · [DIA-B016](Lean/Source/DIA-B016.lean.txt) |
| [DIA.L16](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l16) | Fixed-budget phase repair and Pascal embedding | L16 | DIA.L01, DIA.L02, DIA.L03, DIA.L13 | [DIA-019](Figures/Source/DIA-019.svg) · [DIA-B017](Lean/Source/DIA-B017.lean.txt) |
| [DIA.L17](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l17) | Haar–Pascal embedding with fixed extra cost | L17 | DIA.L13, DIA.L16 | [DIA-020](Figures/Source/DIA-020.svg) · [DIA-B018](Lean/Source/DIA-B018.lean.txt) |
| [DIA.L18](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l18) | Reproduction with inherited precision | L18 | DIA.L01, DIA.L02, DIA.L16 | [DIA-021](Figures/Source/DIA-021.svg) · [DIA-B019](Lean/Source/DIA-B019.lean.txt) |
| [DIA.L19](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l19) | Net ternary precision amplification | L19 | DIA.L13, DIA.L18 | [DIA-022](Figures/Source/DIA-022.svg) · [DIA-B020](Lean/Source/DIA-B020.lean.txt) |
| [DIA.L20](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l20) | Fixed-depth horizontal Haar in expanding numerical prefixes | L20 | DIA.L01, DIA.L02, DIA.L03, DIA.L13 | [DIA-023](Figures/Source/DIA-023.svg) · [DIA-B021](Lean/Source/DIA-B021.lean.txt) |
| [DIA.L21](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l21) | Pure parent cylinders and above–below headroom | L21 | DIA.L02, DIA.L04 | [DIA-024](Figures/Source/DIA-024.svg) · [DIA-B022](Lean/Source/DIA-B022.lean.txt) |
| [DIA.L22](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l22) | Horizontal target cylinders and compensated descent | L22 | DIA.L09, DIA.L13, DIA.L21 | [DIA-025](Figures/Source/DIA-025.svg) · [DIA-B023](Lean/Source/DIA-B023.lean.txt) |
| [DIA.L23](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l23) | Exact global mirror partition of positive odds | L23 | DIA.L01, DIA.L09 | [DIA-026](Figures/Source/DIA-026.svg) · [DIA-B024](Lean/Source/DIA-B024.lean.txt) |
| [DIA.L24](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l24) | Exact mirror-history cylinders and binomial multiplicities | L24 | DIA.L04, DIA.L23 | [DIA-027](Figures/Source/DIA-027.svg) · [DIA-B025](Lean/Source/DIA-B025.lean.txt) |
| [DIA.L25](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l25) | Physical Hurwitz weights and affine corrections | L25 | DIA.L02 | [DIA-028](Figures/Source/DIA-028.svg) · [DIA-B026](Lean/Source/DIA-B026.lean.txt) |
| [DIA.L26](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l26) | Nested reference-weighted Pascal compounding | L26 | DIA.L11, DIA.L25 | [DIA-029](Figures/Source/DIA-029.svg) · [DIA-B027](Lean/Source/DIA-B027.lean.txt) |
| [DIA.L27](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l27) | V-integrated compounding and the normalized gear martingale | L27 | DIA.L02, DIA.L03, DIA.L25, DIA.L26 | [DIA-030](Figures/Source/DIA-030.svg) · [DIA-B028](Lean/Source/DIA-B028.lean.txt) |
| [DIA.L28](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l28) | Equal-height physical weight comparability | L28 | DIA.L13, DIA.L25 | [DIA-031](Figures/Source/DIA-031.svg) · [DIA-B029](Lean/Source/DIA-B029.lean.txt) |
| [DIA.L29](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l29) | Weighted signed packet errors and incidence bounds | L29 | DIA.L13, DIA.L25 | [DIA-032](Figures/Source/DIA-032.svg) · [DIA-B030](Lean/Source/DIA-B030.lean.txt) |
| [DIA.L30](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l30) | Balanced reference submass and the 35% threshold | L30 | DIA.L25, DIA.L26, DIA.L27, DIA.L28, DIA.L29 | [DIA-HTML-03](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html) · [DIA-B031](Lean/Source/DIA-B031.lean.txt) |
| [DIA.L31](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l31) | Exact physical color weights of a mirror family | L31 | DIA.L23, DIA.L25 | [DIA-033](Figures/Source/DIA-033.svg) · [DIA-B032](Lean/Source/DIA-B032.lean.txt) |
| [DIA.L32](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l32) | Raw pure-X diagonal mass is not a Haar measure | L32 | DIA.L01, DIA.L25 | [DIA-034](Figures/Source/DIA-034.svg) · [DIA-B033](Lean/Source/DIA-B033.lean.txt) |
| [DIA.L33](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l33) | Exact weighted X-renewal of a population with common ancestry | L33 | DIA.L01, DIA.L25, DIA.L30 | [DIA-035](Figures/Source/DIA-035.svg) · [DIA-B034](Lean/Source/DIA-B034.lean.txt) |
| [DIA.L34](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l34) | The six piano-key phases and Fourier contraction | L34 | DIA.L04, DIA.L06, DIA.L25 | [DIA-036](Figures/Source/DIA-036.svg) · [DIA-B035](Lean/Source/DIA-B035.lean.txt) |
| [DIA.L35](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l35) | Exact signed boundary charge in a permutation shell | L35 | DIA.L02, DIA.L34 | [DIA-037](Figures/Source/DIA-037.svg) · [DIA-B036](Lean/Source/DIA-B036.lean.txt) |
| [DIA.L36](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l36) | Representative dominance and phase-preserving descent | L36 | DIA.L02, DIA.L15 | [DIA-038](Figures/Source/DIA-038.svg) · [DIA-B037](Lean/Source/DIA-B037.lean.txt) |
| [DIA.L37](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l37) | Exact ambient above–below balance | L37 | DIA.L01, DIA.L21 | [DIA-039](Figures/Source/DIA-039.svg) · [DIA-B038](Lean/Source/DIA-B038.lean.txt) |
| [DIA.L38](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l38) | Exact signed defect recurrence in numerical windows | L38 | DIA.L01, DIA.L37 | [DIA-040](Figures/Source/DIA-040.svg) · [DIA-B039](Lean/Source/DIA-B039.lean.txt) |
| [DIA.L39](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l39) | The AC powerset and exponentially balanced reference orientations | L39 | DIA.L06, DIA.L07, DIA.L11, DIA.L25, DIA.L26, DIA.L27 | [DIA-041](Figures/Source/DIA-041.svg) · [DIA-042](Figures/Source/DIA-042.svg) · [DIA-B040](Lean/Source/DIA-B040.lean.txt) |
| [DIA.L40](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l40) | The equal-height exchange powerset: additive physical coordinates | L40 | DIA.L01, DIA.L02, DIA.L03, DIA.L13, DIA.L15 | [DIA-043](Figures/Source/DIA-043.svg) · [DIA-044](Figures/Source/DIA-044.svg) · [DIA-B041](Lean/Source/DIA-B041.lean.txt) |
| [DIA.L41](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l41) | Physical-weight comparison by common submass | L41 | DIA.L29, DIA.L30, DIA.L40 | [DIA-045](Figures/Source/DIA-045.svg) · [DIA-B042](Lean/Source/DIA-B042.lean.txt) |
| [DIA.L42](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l42) | Physical Hurwitz cancellation on an additive hypercube | L42 | DIA.L25, DIA.L40 | [DIA-046](Figures/Source/DIA-046.svg) · [DIA-047](Figures/Source/DIA-047.svg) · [DIA-B043](Lean/Source/DIA-B043.lean.txt) |
| [DIA.L43](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l43) | The improved 35% tolerance and logarithmic affine distortion | L43 | DIA.L01, DIA.L25, DIA.L40, DIA.L41, DIA.L42 | [DIA-048](Figures/Source/DIA-048.svg) · [DIA-049](Figures/Source/DIA-049.svg) · [DIA-B044](Lean/Source/DIA-B044.lean.txt) |
| [DIA.L44](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l44) | Double-powerset embedding with a fixed vertical budget | L44 | DIA.L01, DIA.L02, DIA.L03, DIA.L15, DIA.L16, DIA.L39, DIA.L40, DIA.L41, DIA.L42, DIA.L43 | [DIA-050](Figures/Source/DIA-050.svg) · [DIA-051](Figures/Source/DIA-051.svg) · [DIA-B045](Lean/Source/DIA-B045.lean.txt) |
| [DIA.L45](Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l45) | Weighted vertical-to-horizontal Haar transfer at growing dimension | L45 | DIA.L39, DIA.L40, DIA.L41, DIA.L42, DIA.L43, DIA.L44 | [DIA-052](Figures/Source/DIA-052.svg) · [DIA-053](Figures/Source/DIA-053.svg) · [DIA-B046](Lean/Source/DIA-B046.lean.txt) |

### PFM

| Result | Title | Source label | Inputs | Section assets |
|---|---|---|---|---|
| [PFM.L01](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L01) | The exact phase-resolved Pascal–Muhammad equation | Theorem 01 · Central recurrence | VX.L01 | [PFM-001](Figures/Source/PFM-001.svg) · [PFM-B001](Lean/Source/PFM-B001.lean.txt) |
| [PFM.L02](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L02) | Horizontal regrouping: the Muhammad equation | Theorem 02 · Dual regrouping | PFM.L01 | [PFM-002](Figures/Source/PFM-002.svg) · [PFM-B002](Lean/Source/PFM-B002.lean.txt) |
| [PFM.L03](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L03) | Muhammad–Mountain: deterministic phase availability at fixed X-depth | Theorem 03 · Deterministic lower bound | VX.L01, VX.L05 | [PFM-003](Figures/Source/PFM-003.svg) · [PFM-B003](Lean/Source/PFM-B003.lean.txt) |
| [PFM.L04](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L04) | Fibonacci–Muhammad law at fixed V-budget | Theorem 04 · Universal growth law | PFM.L03 | [PFM-004](Figures/Source/PFM-004.svg) · [PFM-B004](Lean/Source/PFM-B004.lean.txt) |
| [PFM.L05](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L05) | Phase-sedimentation and finite numerical reconstruction | Theorem 05 · Hard numerical constraint | PFM.L01 | [PFM-005](Figures/Source/PFM-005.svg) · [PFM-B005](Lean/Source/PFM-B005.lean.txt) |
| [PFM.L06](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L06) | The unique eight-V extremum: 31, 41 and 27 | Theorem 06 · Main finite theorem | PFM.L01, PFM.L05 | [PFM-006](Figures/Source/PFM-006.svg) · [PFM-007](Figures/Source/PFM-007.svg) · [PFM-B006](Lean/Source/PFM-B006.lean.txt) |
| [PFM.L07](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L07) | The two budget sections and the binary-height census | Theorem 07 · Exact height section | PFM.L01, PFM.L05, PFM.L06 | [PFM-008](Figures/Source/PFM-008.svg) · [PFM-B007](Lean/Source/PFM-B007.lean.txt) |
| [PFM.L08](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L08) | Dual Pascal census: legal phase averages and the hockey stick | Theorem 08 · Exact phase-average dual | — | [PFM-009](Figures/Source/PFM-009.svg) · [PFM-B008](Lean/Source/PFM-B008.lean.txt) |
| [PFM.L09](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L09) | Entropy threshold for proportional V-force | Theorem 09 · Asymptotic phase census | PFM.L08 | [PFM-010](Figures/Source/PFM-010.svg) · [PFM-B009](Lean/Source/PFM-B009.lean.txt) |
| [PFM.L10](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L10) | Downforce-weighted dual Pascal integral | Theorem 10 · Height-weighted average | PFM.L08 | [PFM-011](Figures/Source/PFM-011.svg) · [PFM-B010](Lean/Source/PFM-B010.lean.txt) |
| [PFM.L11](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L11) | The horizontal phase clock | Theorem 11 · Exact phase mechanics | — | [PFM-012](Figures/Source/PFM-012.svg) · [PFM-B011](Lean/Source/PFM-B011.lean.txt) |
| [PFM.L12](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L12) | Mirror pincer, downforce and nested phase transfer | Theorem 12 · Hard link between the two budgets | VX.L04 | [PFM-013](Figures/Source/PFM-013.svg) · [PFM-B012](Lean/Source/PFM-B012.lean.txt) |
| [PFM.L13](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L13) | The exact backward phase decoder | Theorem 13 · Exact ancestry | — | [PFM-014](Figures/Source/PFM-014.svg) · [PFM-B013](Lean/Source/PFM-B013.lean.txt) |
| [PFM.L14](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L14) | The power-of-three launcher and the certificate for 81 | Theorem 14 · Actual phase construction | PFM.L01, PFM.L05 | [PFM-015](Figures/Source/PFM-015.svg) · [PFM-016](Figures/Source/PFM-016.svg) · [PFM-B014](Lean/Source/PFM-B014.lean.txt) |
| [PFM.L15](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L15) | The pincer staircase to the central phase 121 and 27 | Theorem 15 · Structural certificate | PFM.L05, PFM.L06, PFM.L12, PFM.L14 | [PFM-017](Figures/Source/PFM-017.svg) · [PFM-018](Figures/Source/PFM-018.svg) · [PFM-B015](Lean/Source/PFM-B015.lean.txt) |
| [PFM.L16](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L16) | Affine remainder spectrum and its exact composition | Theorem 16 · Exact spectral calculus | PFM.L08 | [PFM-019](Figures/Source/PFM-019.svg) · [PFM-B016](Lean/Source/PFM-B016.lean.txt) |
| [PFM.L17](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L17) | The ternary Fourier projection | Theorem 17 · Finite Fourier identity | PFM.L08, PFM.L16 | [PFM-020](Figures/Source/PFM-020.svg) · [PFM-B017](Lean/Source/PFM-B017.lean.txt) |
| [PFM.L18](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L18) | Generalized VAVA exchange and exact adjacent tilings | Theorem 18 · Horizontal additive geometry | PFM.L16, VX.L04 | [PFM-021](Figures/Source/PFM-021.svg) · [PFM-B018](Lean/Source/PFM-B018.lean.txt) |
| [PFM.L19](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L19) | Synchronized phase transport and infinite updates | Theorem 19 · Exact occupation correlation | VX.L01, PFM.L06, PFM.L14, PFM.L18 | [PFM-022](Figures/Source/PFM-022.svg) · [PFM-B019](Lean/Source/PFM-B019.lean.txt) |
| [PFM.L20](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L20) | Nested diagonal dovetailing on the initial V-ray | Theorem 20 · Exact diagonal law | VX.L01, VX.L04, PFM.L08 | [PFM-023](Figures/Source/PFM-023.svg) · [PFM-B020](Lean/Source/PFM-B020.lean.txt) |
| [PFM.L21](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L21) | The S-pair dovetail rule | Theorem 21 · Local horizontal dovetail | — | [PFM-024](Figures/Source/PFM-024.svg) · [PFM-B021](Lean/Source/PFM-B021.lean.txt) |
| [PFM.L22](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L22) | Irrational binary index and exact diagonal height sum | Theorem 22 · Binary dovetail integral | PFM.L20 | [PFM-025](Figures/Source/PFM-025.svg) · [PFM-B022](Lean/Source/PFM-B022.lean.txt) |
| [PFM.L23](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L23) | Ambient binary cylinders and the exact refinement sum | Theorem 23 · Ambient geometry | PFM.L19 | [PFM-026](Figures/Source/PFM-026.svg) · [PFM-B023](Lean/Source/PFM-B023.lean.txt) |
| [PFM.L24](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L24) | Intrinsic reference-histogram contraction at s=9/8 | Theorem 24 · Positive-tolerance mass criterion | VX.T02, PFM.L23 | [PFM-027](Figures/Source/PFM-027.svg) · [PFM-B024](Lean/Source/PFM-B024.lean.txt) |
| [PFM.L25](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L25) | Positive-subseries bounds on the limiting discrepancies | Theorem 25 · Certified infinite-limit bound | PFM.L24 | [PFM-028](Figures/Source/PFM-028.svg) · [PFM-B025](Lean/Source/PFM-B025.lean.txt) |
| [PFM.L26](Sources/ACV_Pascal_Fibonacci_Muhammad_Lemmatic_Harvest_2026-12-11.html#L26) | Compounded fertility kernel and certified six-renewal contraction | Theorem 26 · Certified actual phase block | PFM.L24, PFM.L25 | [PFM-029](Figures/Source/PFM-029.svg) · [PFM-B026](Lean/Source/PFM-B026.lean.txt) |

### ISO

| Result | Title | Source label | Inputs | Section assets |
|---|---|---|---|---|
| [ISO.R01](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r01) | The universal legality cylinder and the complete V-clock | Theorem 01 | — | [ISO-001](Figures/Source/ISO-001.svg) · [ISO-B001](Lean/Source/ISO-B001.lean.txt) |
| [ISO.R02](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r02) | The 27 three-trit topologies: exact census | Exact finite census 02 | ISO.R01 | [ISO-002](Figures/Source/ISO-002.svg) · [ISO-B002](Lean/Source/ISO-B002.lean.txt) |
| [ISO.R03](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r03) | Exact phase polynomial: Pascal and Muhammad in one rational function | Theorem 03 | ISO.R01, ISO.R02, PFM.L01, PFM.L02 | [ISO-003](Figures/Source/ISO-003.svg) · [ISO-B003](Lean/Source/ISO-B003.lean.txt) |
| [ISO.R04](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r04) | The height-weighted census and superfertile phases | Exact weighted enumeration 04 | ISO.R01, ISO.R02, ISO.R03 | [ISO-004](Figures/Source/ISO-004.svg) · [ISO-B004](Lean/Source/ISO-B004.lean.txt) |
| [ISO.R05](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r05) | Inherited headroom beyond the known trits | Theorem 05 | ISO.R01, ISO.R04 | [ISO-005](Figures/Source/ISO-005.svg) · [ISO-B005](Lean/Source/ISO-B005.lean.txt) |
| [ISO.R06](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r06) | Cantor dust for every fixed V-schedule | Theorem 06 | ISO.R01 | [ISO-006](Figures/Source/ISO-006.svg) · [ISO-B006](Lean/Source/ISO-B006.lean.txt) |
| [ISO.R07](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r07) | Superposition of dusts at fixed V-budget | Theorem 07 | ISO.R03, ISO.R06, PFM.L08 | [ISO-007](Figures/Source/ISO-007.svg) · [ISO-B007](Lean/Source/ISO-B007.lean.txt) |
| [ISO.R08](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r08) | Universal phase clock, polar reflection and orientation | Theorem 08 | ISO.R01, PFM.L11, PFM.L12 | [ISO-008](Figures/Source/ISO-008.svg) · [ISO-B008](Lean/Source/ISO-B008.lean.txt) |
| [ISO.R09](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r09) | Mirror pincers, affine composition and additive exchange | Theorem 09 | ISO.R01, ISO.R08, PFM.L12, PFM.L16, PFM.L18, PFM.L22 | [ISO-009](Figures/Source/ISO-009.svg) · [ISO-B009](Lean/Source/ISO-B009.lean.txt) |
| [ISO.R10](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r10) | Horizontal interval transport and phase redistribution | Theorem 10 | ISO.R01, ISO.R09 | [ISO-010](Figures/Source/ISO-010.svg) · [ISO-B010](Lean/Source/ISO-B010.lean.txt) |
| [ISO.R11](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r11) | Formal spectra, Fourier projection and compatible prefix refinement | Theorem 11 | ISO.R01, ISO.R09, PFM.L16, PFM.L17 | [ISO-011](Figures/Source/ISO-011.svg) · [ISO-B011](Lean/Source/ISO-B011.lean.txt) |
| [ISO.R12](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r12) | Hurwitz transport, weighted conservation and higher-order cancellation | Theorem 12 | ISO.R09, ISO.R10, PFM.L10, PFM.L18, PFM.L19, PFM.L24, PFM.L25, PFM.L26 | [ISO-012](Figures/Source/ISO-012.svg) · [ISO-B012](Lean/Source/ISO-B012.lean.txt) |
| [ISO.R13](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r13) | Pure-word witnesses, sedimentation and the asymmetric root | Theorem 13 | ISO.R01, ISO.R04, ISO.R09, PFM.L05, PFM.L06 | [ISO-013](Figures/Source/ISO-013.svg) · [ISO-B013](Lean/Source/ISO-B013.lean.txt) |
| [ISO.R14](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r14) | The ACV Cantor correspondence space | Theorem 14 | ISO.R01, ISO.R13 | [ISO-014](Figures/Source/ISO-014.svg) · [ISO-B014](Lean/Source/ISO-B014.lean.txt) |
| [ISO.R15](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r15) | Every word is a Cantor strip; height is its Haar Jacobian | Theorem 15 | ISO.R09, ISO.R14 | [ISO-015](Figures/Source/ISO-015.svg) · [ISO-B015](Lean/Source/ISO-B015.lean.txt) |
| [ISO.R16](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r16) | The pointed rooted dust and its Cantor boundary | Theorem 16 | ISO.R13, ISO.R14, ISO.R15 | [ISO-016](Figures/Source/ISO-016.svg) · [ISO-B016](Lean/Source/ISO-B016.lean.txt) |
| [ISO.R17](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r17) | One formal operator, two exact exploration expansions | Theorem 17 | ISO.R03, ISO.R04, ISO.R07, ISO.R14 | [ISO-017](Figures/Source/ISO-017.svg) · [ISO-B017](Lean/Source/ISO-B017.lean.txt) |
| [ISO.R18](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r18) | Simultaneous phase steering from every root | Theorem 18 | ISO.R01, ISO.R14, ISO.R15 | [ISO-018](Figures/Source/ISO-018.svg) · [ISO-B018](Lean/Source/ISO-B018.lean.txt) |
| [ISO.R19](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r19) | Optimal finite-cycle discrepancy and forward Haar sampling | Theorem 19 | ISO.R10, ISO.R18 | [ISO-019](Figures/Source/ISO-019.svg) · [ISO-B019](Lean/Source/ISO-B019.lean.txt) |
| [ISO.R20](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r20) | The inverse baker map: invariant distribution and exponential forgetting | Theorem 20 | ISO.R14, ISO.R15 | [ISO-020](Figures/Source/ISO-020.svg) · [ISO-B020](Lean/Source/ISO-B020.lean.txt) |
| [ISO.R21](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r21) | Irreversible precision and accumulated mixed capacity | Theorem 21 | ISO.R13, ISO.R20 | [ISO-021](Figures/Source/ISO-021.svg) · [ISO-B021](Lean/Source/ISO-B021.lean.txt) |
| [ISO.R22](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r22) | Inheritance of relative phase contrast under legal transport | Theorem 22 | ISO.R01, ISO.R10, ISO.R19 | [ISO-022](Figures/Source/ISO-022.svg) · [ISO-B022](Lean/Source/ISO-B022.lean.txt) |
| [ISO.R23](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r23) | Free Pascal lattice and the universal displacement sandwich | Theorem 23 | ISO.R01, ISO.R03 | [ISO-023](Figures/Source/ISO-023.svg) · [ISO-B023](Lean/Source/ISO-B023.lean.txt) |
| [ISO.R24](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r24) | Physical height comparison and terminal-rail cancellation | Theorem 24 | ISO.R19, ISO.R23 | [ISO-024](Figures/Source/ISO-024.svg) · [ISO-B024](Lean/Source/ISO-B024.lean.txt) |
| [ISO.R25](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r25) | A polynomial sufficient mixing radius for the complete fixed-X polytope | Theorem 25 | ISO.R23, ISO.R24 | [ISO-025](Figures/Source/ISO-025.svg) · [ISO-B025](Lean/Source/ISO-B025.lean.txt) |
| [ISO.R26](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r26) | Joint Haar regeneration from prepared ternary precision | Theorem 26 | ISO.R15, ISO.R18, ISO.R22, ISO.R25 | [ISO-026](Figures/Source/ISO-026.svg) · [ISO-B026](Lean/Source/ISO-B026.lean.txt) |
| [ISO.R27](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r27) | Sedimentation protects normalized mixing inside finite capacity | Theorem 27 | ISO.R13, ISO.R21 | [ISO-027](Figures/Source/ISO-027.svg) · [ISO-B027](Lean/Source/ISO-B027.lean.txt) |
| [ISO.R28](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r28) | Vertical-to-horizontal Haar transfer and surplus precision | Theorem 28 | ISO.R10, ISO.R19, ISO.R22, ISO.R24, ISO.R25, ISO.R26, ISO.R27 | [ISO-028](Figures/Source/ISO-028.svg) · [ISO-B028](Lean/Source/ISO-B028.lean.txt) |
| [ISO.R29](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r29) | Coprime directional Haar and actual numerical slices | Theorem 29 | ISO.R10, ISO.R19, ISO.R28 | [ISO-029](Figures/Source/ISO-029.svg) · [ISO-B029](Lean/Source/ISO-B029.lean.txt) |
| [ISO.R30](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r30) | Scalar-product packets and Fourier isotropy | Theorem 30 | ISO.R10, ISO.R12, ISO.R29 | [ISO-030](Figures/Source/ISO-030.svg) · [ISO-B030](Lean/Source/ISO-B030.lean.txt) |
| [ISO.R31](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r31) | Every radix tree covers the same odd integers | Theorem 31 | ISO.R13, ISO.R14 | [ISO-031](Figures/Source/ISO-031.svg) · [ISO-B031](Lean/Source/ISO-B031.lean.txt) |
| [ISO.R32](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r32) | The multi-radix Cantor correspondence and its height scalar product | Theorem 32 | ISO.R14, ISO.R15, ISO.R31 | [ISO-032](Figures/Source/ISO-032.svg) · [ISO-B032](Lean/Source/ISO-B032.lean.txt) |
| [ISO.R33](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r33) | Universal simultaneous V-clock for coprime radices | Theorem 33 | ISO.R01, ISO.R32 | [ISO-033](Figures/Source/ISO-033.svg) · [ISO-B033](Lean/Source/ISO-B033.lean.txt) |
| [ISO.R34](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r34) | Multi-radix Vertical-to-Horizontal Haar isometry | Theorem 34 | ISO.R19, ISO.R29, ISO.R32, ISO.R33 | [ISO-034](Figures/Source/ISO-034.svg) · [ISO-B034](Lean/Source/ISO-B034.lean.txt) |
| [ISO.R35](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r35) | An explicit universally covering ACV-type system for any coprime selection | Theorem 35 | ISO.R31, ISO.R32, ISO.R33, ISO.R34 | [ISO-035](Figures/Source/ISO-035.svg) · [ISO-B035](Lean/Source/ISO-B035.lean.txt) |
| [ISO.R36](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r36) | Joint Haar regeneration for any finite coprime radix family | Theorem 36 | ISO.R26, ISO.R32, ISO.R33, ISO.R34, ISO.R35 | [ISO-036](Figures/Source/ISO-036.svg) · [ISO-B036](Lean/Source/ISO-B036.lean.txt) |
| [ISO.R37](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r37) | The Primorial equilibrium space and its infinite limit | Theorem 37 | ISO.R30, ISO.R32, ISO.R33, ISO.R34, ISO.R35, ISO.R36 | [ISO-037](Figures/Source/ISO-037.svg) · [ISO-B037](Lean/Source/ISO-B037.lean.txt) |
| [ISO.R38](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r38) | Scale-free Primorial boundary law: optimum in every coprime direction | Theorem 38 | ISO.R19, ISO.R34, ISO.R37 | [ISO-038](Figures/Source/ISO-038.svg) · [ISO-B038](Lean/Source/ISO-B038.lean.txt) |
| [ISO.R39](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r39) | Admissible projections, slices and conditional discrepancy | Theorem 39 | ISO.R30, ISO.R37, ISO.R38 | [ISO-039](Figures/Source/ISO-039.svg) · [ISO-B039](Lean/Source/ISO-B039.lean.txt) |
| [ISO.R40](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r40) | Taboo menus: exact Primorial density and the spectral correlation formula | Theorem 40 | ISO.R37, ISO.R38, ISO.R39 | [ISO-040](Figures/Source/ISO-040.svg) · [ISO-B040](Lean/Source/ISO-B040.lean.txt) |
| [ISO.R41](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r41) | Exact Primorial experiment: p=13, all 30,030 translated windows | Executed exact census 41 | ISO.R40 | [ISO-041](Figures/Source/ISO-041.svg) · [ISO-B041](Lean/Source/ISO-B041.lean.txt) |
| [ISO.R42](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r42) | The polynomial-window obstruction: local Haar does not force all taboo counts | Asymptotic corollary (classical inputs) 42 | ISO.R38, ISO.R40, ISO.R41 | [ISO-042](Figures/Source/ISO-042.svg) · [ISO-B042](Lean/Source/ISO-B042.lean.txt) |
| [ISO.R43](Sources/ACV_Primorial_Isotropic_Haar_Lemmatic_Harvest_2026-12-11.html#r43) | The Primorial isotropy theorem: precise multiscale interpretation | Theorem 43 | ISO.R19, ISO.R26, ISO.R30, ISO.R33, ISO.R34, ISO.R35, ISO.R36, ISO.R37, ISO.R38, ISO.R39, ISO.R40, ISO.R41, ISO.R42 | [ISO-043](Figures/Source/ISO-043.svg) · [ISO-B043](Lean/Source/ISO-B043.lean.txt) |

### GEN

| Result | Title | Source label | Inputs | Section assets |
|---|---|---|---|---|
| [GEN.P01](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P01) | The scale-free Primorial boundary law | Theorem P01 | — | [GEN-001](Figures/Source/GEN-001.svg) · [GEN-B001](Lean/Source/GEN-B001.lean.txt) |
| [GEN.P02](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P02) | Multiscale isotropy and the resolution hierarchy | Theorem P02 | GEN.P01 | [GEN-002](Figures/Source/GEN-002.svg) · [GEN-B002](Lean/Source/GEN-B002.lean.txt) |
| [GEN.P03](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P03) | The coprime radix trees and the Primorial space | Theorem P03 | — | [GEN-003](Figures/Source/GEN-003.svg) · [GEN-B003](Lean/Source/GEN-B003.lean.txt) |
| [GEN.P04](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P04) | Scalar-product projections and additive directional Haar | Theorem P04 | — | [GEN-004](Figures/Source/GEN-004.svg) · [GEN-B004](Lean/Source/GEN-B004.lean.txt) |
| [GEN.P05](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P05) | Arithmetic slicing and conditioning stability | Theorem P05 | — | [GEN-005](Figures/Source/GEN-005.svg) · [GEN-B005](Lean/Source/GEN-B005.lean.txt) |
| [GEN.P06](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P06) | Fourier isotropy and the infinite profinite limit | Theorem P06 | GEN.P03 | [GEN-006](Figures/Source/GEN-006.svg) · [GEN-B006](Lean/Source/GEN-B006.lean.txt) |
| [GEN.P07](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P07) | Taboo spectra: exact equilibrium and uniform finite error | Theorem P07 | GEN.P01 | [GEN-007](Figures/Source/GEN-007.svg) · [GEN-B007](Lean/Source/GEN-B007.lean.txt) |
| [GEN.P08](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P08) | Exact taboo autocorrelation and translated-window variance | Theorem P08 | GEN.P07 | [GEN-008](Figures/Source/GEN-008.svg) · [GEN-B008](Lean/Source/GEN-B008.lean.txt) |
| [GEN.P09](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P09) | The p=13 spectral laboratory | Finite certificate P09 | — | [GEN-009](Figures/Source/GEN-009.svg) · [GEN-B009](Lean/Source/GEN-B009.lean.txt) |
| [GEN.P10](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P10) | The polynomial-window obstruction and the p-to-p² law | Asymptotic corollary (classical prerequisites) P10 | GEN.P07 | [GEN-010](Figures/Source/GEN-010.svg) · [GEN-B010](Lean/Source/GEN-B010.lean.txt) |
| [GEN.P11](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P11) | The multidimensional affine Baker correspondence | Theorem P11 | — | [GEN-011](Figures/Source/GEN-011.svg) · [GEN-B011](Lean/Source/GEN-B011.lean.txt) |
| [GEN.P12](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P12) | Universal multidimensional V-clock | Theorem P12 | — | [GEN-012](Figures/Source/GEN-012.svg) · [GEN-B012](Lean/Source/GEN-B012.lean.txt) |
| [GEN.P13](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P13) | Multi-radix Vertical-to-Horizontal Haar transfer | Theorem P13 | GEN.P01, GEN.P11, GEN.P12 | [GEN-013](Figures/Source/GEN-013.svg) · [GEN-B013](Lean/Source/GEN-B013.lean.txt) |
| [GEN.P14](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P14) | Generalized ACV construction with universal root-1 coverage | Theorem P14 | — | [GEN-014](Figures/Source/GEN-014.svg) · [GEN-B014](Lean/Source/GEN-B014.lean.txt) |
| [GEN.P15](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P15) | Baker regeneration and joint product Haar | Theorem P15 | GEN.P11 | [GEN-015](Figures/Source/GEN-015.svg) · [GEN-B015](Lean/Source/GEN-B015.lean.txt) |
| [GEN.P16](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P16) | The ACV pointed Cantor correspondence space | Theorem P16 | — | [GEN-016](Figures/Source/GEN-016.svg) · [GEN-B016](Lean/Source/GEN-B016.lean.txt) |
| [GEN.P17](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P17) | Asymmetric universality of root 1 | Conditional theorem P17 | GEN.P14, GEN.P16 | [GEN-017](Figures/Source/GEN-017.svg) · [GEN-B017](Lean/Source/GEN-B017.lean.txt) |
| [GEN.P18](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P18) | The master affine composition and precision law | Theorem P18 | — | [GEN-018](Figures/Source/GEN-018.svg) · [GEN-B018](Lean/Source/GEN-B018.lean.txt) |
| [GEN.P19](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P19) | Universal simultaneous binary–ternary phase steering | Theorem P19 | GEN.P12, GEN.P16, GEN.P18 | [GEN-019](Figures/Source/GEN-019.svg) · [GEN-B019](Lean/Source/GEN-B019.lean.txt) |
| [GEN.P20](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P20) | Exact forward sampling and exponential surplus-precision protection | Theorem P20 | GEN.P13, GEN.P15 | [GEN-020](Figures/Source/GEN-020.svg) · [GEN-B020](Lean/Source/GEN-B020.lean.txt) |
| [GEN.P21](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P21) | The inverse Baker dynamics: stationary law and ergodicity | Theorem P21 | GEN.P16 | [GEN-021](Figures/Source/GEN-021.svg) · [GEN-B021](Lean/Source/GEN-B021.lean.txt) |
| [GEN.P22](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P22) | Irreversible erasure of initial ternary differences | Theorem P22 | GEN.P21 | [GEN-022](Figures/Source/GEN-022.svg) · [GEN-B022](Lean/Source/GEN-B022.lean.txt) |
| [GEN.P23](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P23) | Hereditary Haar contrast and accumulated balanced capacity | Theorem P23 | GEN.P18 | [GEN-023](Figures/Source/GEN-023.svg) · [GEN-B023](Lean/Source/GEN-B023.lean.txt) |
| [GEN.P24](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P24) | Sedimentation protects normalized mixing: sharp bound | Theorem P24 | — | [GEN-024](Figures/Source/GEN-024.svg) · [GEN-B024](Lean/Source/GEN-B024.lean.txt) |
| [GEN.P25](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P25) | The Pascal lattice deformation and exact sandwich | Theorem P25 | GEN.P12 | [GEN-025](Figures/Source/GEN-025.svg) · [GEN-B025](Lean/Source/GEN-B025.lean.txt) |
| [GEN.P26](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P26) | Terminal-rail cancellation and exact physical height | Theorem P26 | GEN.P01, GEN.P12 | [GEN-026](Figures/Source/GEN-026.svg) · [GEN-B026](Lean/Source/GEN-B026.lean.txt) |
| [GEN.P27](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P27) | The universal polynomial mixing radius for Pascal polytopes | Theorem P27 | GEN.P25, GEN.P26 | [GEN-027](Figures/Source/GEN-027.svg) · [GEN-B027](Lean/Source/GEN-B027.lean.txt) |
| [GEN.P28](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P28) | Coprime numerical slices of ACV fibres | Theorem P28 | GEN.P13 | [GEN-028](Figures/Source/GEN-028.svg) · [GEN-B028](Lean/Source/GEN-B028.lean.txt) |
| [GEN.P29](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P29) | Additive packets and the cooperation of symmetries | Theorem P29 | GEN.P11, PFM.L18, PFM.L19 | [GEN-029](Figures/Source/GEN-029.svg) · [GEN-B029](Lean/Source/GEN-B029.lean.txt) |
| [GEN.P30](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P30) | Inherited fertility and the budget generating operator | Theorem P30 | GEN.P12, GEN.P26 | [GEN-030](Figures/Source/GEN-030.svg) · [GEN-B030](Lean/Source/GEN-B030.lean.txt) |
| [GEN.P31](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P31) | Higher-order cancellation and its weighted boundary | Theorem P31 | GEN.P01 | [GEN-031](Figures/Source/GEN-031.svg) · [GEN-B031](Lean/Source/GEN-B031.lean.txt) |
| [GEN.P32](Sources/ACV_General_Primorial_Theory_2026-12-11.html#P32) | A precise obstruction to unrestricted no-demixing | Theorem P32 | GEN.P23, GEN.P25, GEN.P27 | [GEN-032](Figures/Source/GEN-032.svg) · [GEN-B032](Lean/Source/GEN-B032.lean.txt) |

### VX

| Result | Title | Source label | Inputs | Section assets |
|---|---|---|---|---|
| [VX.L01](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#iteration) | Uniqueness of reduced addresses | Lemma 1 | — | [VX-001](Figures/Source/VX-001.svg) |
| [VX.L02](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#root) | The pure-word depth law | Lemma 2 | — | [VX-002](Figures/Source/VX-002.svg) · [VX-003](Figures/Source/VX-003.svg) |
| [VX.L03](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#root) | Exact cardinality equanimity of the pure comb | Lemma 3 | VX.L01, VX.L02, VX.L05, VX.L07 | [VX-002](Figures/Source/VX-002.svg) · [VX-003](Figures/Source/VX-003.svg) |
| [VX.L04](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#permutations) | V is a complete ternary clock | Lemma 4 | VX.L02 | [VX-004](Figures/Source/VX-004.svg) |
| [VX.L05](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#permutations) | The daughter permutation and its orientation | Lemma 5 | VX.L04 | [VX-004](Figures/Source/VX-004.svg) |
| [VX.L06](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#permutations) | All other roots are rotated copies | Lemma 6 | VX.L02, VX.L04, VX.L05 | [VX-004](Figures/Source/VX-004.svg) |
| [VX.C01](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#permutations) | Pulling an extremal word | Corollary | VX.L02, VX.L05 | [VX-004](Figures/Source/VX-004.svg) |
| [VX.L07](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#first) | Exact mass of any pure-word layer | Lemma 7 | VX.L02 | — |
| [VX.L08](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#kernel) | Affine composition | Lemma 8 | VX.L07 | — |
| [VX.L09](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#kernel) | Finite phase cells for any fixed run pattern | Lemma 9 | VX.L02, VX.L04 | — |
| [VX.T01](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#kernel) | Exact n-dimensional Hurwitz kernel | Theorem | VX.L08, VX.L09 | — |
| [VX.L10](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#discrepancy) | The V-renewal operator | Lemma 10 | — | — |
| [VX.T02](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#discrepancy) | The exact VX(k) histogram | Theorem | VX.L01, VX.T01, VX.L10 | — |
| [VX.L11](Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html#precision) | Convergence at every finite renewal order | Lemma 11 | VX.L01, VX.T01, VX.T02 | — |

## Conversation developments

[Full conversation index](Archive/README.md) · [Heading inventory](Ledger/discussion.json)

These locators preserve the unnumbered arguments in §§01–11, including earlier roadmaps. Each label is a heading in the supplied conversation. A heading may contain several mathematical claims.

| ID | Original heading | Intake |
|---|---|---|
| [ARC.S01.00](Archive/S01.md) | Opening assessment of the compendium | reconstruction |
| [ARC.S01.01](Archive/S01.md) | Assessment of the theory of coprime mixingness | reconstruction |
| [ARC.S02.00](Archive/S02.md) | General Primorial addendum | reconstruction |
| [ARC.S03.00](Archive/S03.md) | Primorial tensor and multiscale stirring | discussion |
| [ARC.S03.01](Archive/S03.md) | A theory of multiscale stirring on the Primorial tensor | discussion |
| [ARC.S03.02](Archive/S03.md) | I. The Primorial tensor as an arithmetic object | discussion |
| [ARC.S03.03](Archive/S03.md) | II. The Boolean lattice of subprimorials and its local mirrors | discussion |
| [ARC.S03.04](Archive/S03.md) | The independent prime reflections | discussion |
| [ARC.S03.05](Archive/S03.md) | A first theorem about imperfect mirror symmetry | discussion |
| [ARC.S03.06](Archive/S03.md) | III. Peano as a multidimensional vector field | discussion |
| [ARC.S03.07](Archive/S03.md) | IV. The fundamental boundary equation | discussion |
| [ARC.S03.08](Archive/S03.md) | V. A first multiscale stirring theorem | discussion |
| [ARC.S03.09](Archive/S03.md) | Application to the interval from $p$ to $p^2$ | discussion |
| [ARC.S03.10](Archive/S03.md) | VI. A new result: simultaneous mixingness across all spectral orders | discussion |
| [ARC.S03.11](Archive/S03.md) | Exact spectral energy theorem | discussion |
| [ARC.S03.12](Archive/S03.md) | The Boolean-lattice refinement | discussion |
| [ARC.S03.13](Archive/S03.md) | VII. How to import the actual Hypercube machinery | discussion |
| [ARC.S03.14](Archive/S03.md) | VIII. How the multidimensional Baker theorem enters quantitatively | discussion |
| [ARC.S03.15](Archive/S03.md) | Finite-window Baker regeneration | discussion |
| [ARC.S03.16](Archive/S03.md) | IX. Research roadmap — prompt by prompt (initial version) | historical outline |
| [ARC.S03.17](Archive/S03.md) | X. Overall mathematical appraisal | discussion |
| [ARC.S04.00](Archive/S04.md) | Recursive spirality and its conservation | discussion |
| [ARC.S04.01](Archive/S04.md) | 1. The recursive spirality spectrum | discussion |
| [ARC.S04.02](Archive/S04.md) | 2. There is an orientation conservation law: quadratic reciprocity | discussion |
| [ARC.S04.03](Archive/S04.md) | 3. Adding a prime redistributes mixingness — an exact new theorem | discussion |
| [ARC.S04.04](Archive/S04.md) | 4. Even the incomplete stirring is exactly controlled | discussion |
| [ARC.S04.05](Archive/S04.md) | 5. The recursive Primorial Baker geometry | discussion |
| [ARC.S05.00](Archive/S05.md) | Hereditary arithmetic self-similarity and Gödel numbering | discussion |
| [ARC.S05.01](Archive/S05.md) | 1. From the Boolean hypercube to the infinite divisor lattice | discussion |
| [ARC.S05.02](Archive/S05.md) | 2. The fundamental self-similarity theorem of word legality | discussion |
| [ARC.S05.03](Archive/S05.md) | 3. ACV generates an exact ternary Cantor fractal | discussion |
| [ARC.S05.04](Archive/S05.md) | 4. Vertical mixing makes every embedded word accessible | discussion |
| [ARC.S05.05](Archive/S05.md) | 5. Arithmetic Gödel numbering | discussion |
| [ARC.S05.06](Archive/S05.md) | 6. The generalized Primorial fractal | discussion |
| [ARC.S05.07](Archive/S05.md) | 7. A conservation law for embedded arithmetic information | discussion |
| [ARC.S05.08](Archive/S05.md) | The emerging structure of the theory | discussion |
| [ARC.S06.00](Archive/S06.md) | Revised 14-prompt roadmap and the hereditary embedding theorem | historical outline |
| [ARC.S06.01](Archive/S06.md) | Revised research roadmap | historical outline |
| [ARC.S06.02](Archive/S06.md) | Phase I — Establish the recursive geometry | historical outline |
| [ARC.S06.03](Archive/S06.md) | Phase II — Establish the dynamics | historical outline |
| [ARC.S06.04](Archive/S06.md) | Phase III — Establish the conservation of mixingness | historical outline |
| [ARC.S06.05](Archive/S06.md) | Phase IV — Apply the entire theory to continuous intervals | historical outline |
| [ARC.S06.06](Archive/S06.md) | What's next: the hereditary arithmetic embedding theorem | discussion |
| [ARC.S06.07](Archive/S06.md) | The next prompt | discussion |
| [ARC.S07.00](Archive/S07.md) | Chinese Central Theorem: the atom of Haarness | discussion |
| [ARC.S07.01](Archive/S07.md) | The Chinese Central Theorem | discussion |
| [ARC.S07.02](Archive/S07.md) | 1. The CRT overshoot principle | discussion |
| [ARC.S07.03](Archive/S07.md) | 2. The stronger Chinese Central Theorem is true | CCT audit required |
| [ARC.S07.04](Archive/S07.md) | 3. Proof of the quantitative theorem | CCT audit required |
| [ARC.S07.05](Archive/S07.md) | 4. Why this is an atom of Haarness | discussion |
| [ARC.S07.06](Archive/S07.md) | 5. Its place in the theory | discussion |
| [ARC.S08.00](Archive/S08.md) | CCT–Pascal–Gauss–Green correspondence | discussion |
| [ARC.S08.01](Archive/S08.md) | 1. The CCT as a confined Pascal trajectory | CCT audit required |
| [ARC.S08.02](Archive/S08.md) | 2. Pascal's triangle is the exact path integral of spin | discussion |
| [ARC.S08.03](Archive/S08.md) | The principle of least action | discussion |
| [ARC.S08.04](Archive/S08.md) | 3. Integrating the CCT in both directions | check conditional steps |
| [ARC.S08.05](Archive/S08.md) | 4. The double-boundary theorem | check conditional steps |
| [ARC.S08.06](Archive/S08.md) | 5. Gauss–Green: the CCT as a genuine discrete vorticity | check conditional steps |
| [ARC.S08.07](Archive/S08.md) | 6. The CCT compounds across the divisor hypercube | check conditional steps |
| [ARC.S08.08](Archive/S08.md) | 7. The emerging conservation principle | discussion |
| [ARC.S09.00](Archive/S09.md) | Noetherian arithmetic calculus | discussion |
| [ARC.S09.01](Archive/S09.md) | 1. The dictionary of arithmetic conservation laws | discussion |
| [ARC.S09.02](Archive/S09.md) | 2. A fundamental discrete Noether identity | discussion |
| [ARC.S09.03](Archive/S09.md) | 3. The Noether–Hypercube decomposition | discussion |
| [ARC.S09.04](Archive/S09.md) | 4. Baker geometry as a conservation of arithmetic volume | discussion |
| [ARC.S09.05](Archive/S09.md) | 5. The gauge symmetry of arithmetic path integrals | discussion |
| [ARC.S09.06](Archive/S09.md) | 6. The CCT as a spin-neutrality law | discussion |
| [ARC.S09.07](Archive/S09.md) | 7. A Noetherian theory of Haarness | discussion |
| [ARC.S09.08](Archive/S09.md) | The intellectual identity of the theory | discussion |
| [ARC.S10.00](Archive/S10.md) | Primorial Theory, μ-arithmetic and arithmodynamics | discussion |
| [ARC.S10.01](Archive/S10.md) | 1. μ-arithmetic: the generalization of Peano arithmetic | discussion |
| [ARC.S10.02](Archive/S10.md) | 2. The first principle of arithmodynamics — CRT equilibrium | discussion |
| [ARC.S10.03](Archive/S10.md) | 3. The second principle — entropy growth through refinement | discussion |
| [ARC.S10.04](Archive/S10.md) | 4. An exact law of irreversible arithmetic mixing | discussion |
| [ARC.S10.05](Archive/S10.md) | 5. Pascal and Muhammad as arithmodynamic transformations | discussion |
| [ARC.S10.06](Archive/S10.md) | 6. The arithmodynamic partition function | discussion |
| [ARC.S10.07](Archive/S10.md) | 7. The unified architecture of Primorial Theory | discussion |
| [ARC.S11.00](Archive/S11.md) | Diophantine potential and relative arithmetic complexity | discussion |
| [ARC.S11.01](Archive/S11.md) | 1. The inversion of complexity between SG and ACV | discussion |
| [ARC.S11.02](Archive/S11.md) | 2. Muhammad reveals the complementary rigidity | discussion |
| [ARC.S11.03](Archive/S11.md) | 3. The Diophantine atlas of an integer | discussion |
| [ARC.S11.04](Archive/S11.md) | 4. A new notion: relative arithmetic dimensionality | discussion |
| [ARC.S11.05](Archive/S11.md) | 5. Arithmetic transformations as changes of description | discussion |
| [ARC.S11.06](Archive/S11.md) | 6. The deepest ambition of Primorial Theory | discussion |
