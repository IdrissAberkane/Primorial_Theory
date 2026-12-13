# Primorial Theory · Where the manuscript stands

**13 December 2026 · [Session 016](Sessions/016.md) · [Book VIII reminder](Sessions/016.1.md)**

**15 of 24 chapters have manuscript text.** Book V now closes with the [protected arithmetic mixing theorem](Chapters/CH15.md). Nine chapters in Books VI–VIII still contain their approved briefs only. The fraction $15/24=62.5\%$ measures chapters drafted. It assigns no estimate of time or difficulty to the unsolved problems.

[Approved roadmap](ROADMAP.md) · [Current state](STATE.md) · [Theorem ledger](THEOREM_LEDGER.md) · [Proof audit](PROOF_AUDIT.md)

## Nine chapters to write

| Book | Chapter | What the chapter must settle | Results already available |
|---|---|---|---|
| VI | [16 · Geometry of arithmetic volumes](Chapters/CH16.md) | Count parameters, distinct outputs and multiplicities for progressions, boxes, slices and legal images. Determine when incomplete directions together cover a quotient. | [CH01.COR001](Chapters/CH01.md) gives character cancellation in boxes. [CH02.PROP001](Chapters/CH02.md) treats changed weights. [CH13.THM005](Chapters/CH13.md) accounts for overlapping images. |
| VI | [17 · Multiscale boundary tensor](Chapters/CH17.md) | At each subproduct of primes, separate defects carried in, newly created and transported. Quantify cancellation among several progressions. | [CH13.THM002](Chapters/CH13.md) recovers sector energies. [CH14.THM007](Chapters/CH14.md) converts a boundary imbalance to a variation bound. |
| VI | [18 · Integrated CCT and volume rigidity](Chapters/CH18.md) | Specify which shapes turn pointwise angular confinement into a bound for an entire region. Extend the two-direction argument to sectors, moments and structured observables. | [CH05.THM002](Chapters/CH05.md) bounds complete relative rows. [CH14.THM002–003](Chapters/CH14.md) combine both directions for spin and optimize over the available interval bounds. |
| VI | [19 · Grand cooperation of symmetries](Chapters/CH19.md) | Construct balanced packets inside the given population. Prove a bound on their uncovered mass, overlaps and residual bias. Quantify the gain from using the mechanisms together. | [CH13.THM006](Chapters/CH13.md) preserves numerical gaps. [CH15.THM006–COR006](Chapters/CH15.md) construct and propagate selected legal packets. Coverage of the entire target population needs its own estimate. |
| VII | [20 · Legendre window](Chapters/CH20.md) | Treat $(p,p^2]$ simultaneously at the fixed prime cutoff $p$ and each integer’s moving cutoff $\sqrt n$. Compare angular, mirror, spectral and joint errors. | [CH02.COR002](Chapters/CH02.md) treats partial mirrors. [CH14.COR002](Chapters/CH14.md) gives a moving-boundary law. The single-prime bound is at most $1/(4(p-1))$. |
| VII | [21 · General short windows](Chapters/CH21.md) | Give bounds uniform in the starting point for intervals and suitable progressions with $p\ll L\ll P$. State which observables and resolutions they cover. | [CH01.THM002](Chapters/CH01.md) and [CH14.THM005–006](Chapters/CH14.md) give energy and packet estimates. A mean over translations needs further argument to become a uniform bound. |
| VII | [22 · Taboo spectra](Chapters/CH22.md) | Treat forbidden residues, simultaneous divisibility and higher correlations. Explain how small marginal errors coexist with the relative coprimality ratio tending to $e^\gamma/2$ in the Legendre window. | The [approved benchmark](Chapters/CH22.md) specifies the comparison. The support and interaction calculations in [Chapter 1](Chapters/CH01.md) distinguish individual from joint observations. |
| VIII | [23 · Master theorem](Chapters/CH23.md) | Combine the quantitative bounds by population, observation, resolution, boundary, symmetry, precision and expenditure. Identify sharp cases and propagation of errors. | [CH15.THM001](Chapters/CH15.md) gives an exact survival test when additions and transport choices vary independently. Chapters 16–22 must supply volume estimates to feed into the synthesis. |
| VIII | **After 23, before 24** | **Remind the author** to introduce the **de Finetti Angle** and the **Mersenne Transform**, and to develop a **complete theory of Chinese overshoots**. | [Session 016.1](Sessions/016.1.md) · Pending reminder. |
| VIII | [24 · Applications and exact limits](Chapters/CH24.md) | Inventory prime, sieve, Diophantine and mixed-radix applications. Separate unconditional results, conditional implications and conjectures. Revisit numerical reach and the Hurwitz criterion. | [CH13.COR007](Chapters/CH13.md), [CH14.THM008](Chapters/CH14.md) and [CH15.COR007–008](Chapters/CH15.md) give explicit tests and bounds on the ACV side. |

## The five principal objectives

The [approved sequence](Archive/S12.md) names five principal objectives. The two central research questions in Book VI are **volume rigidity** and **cooperation of symmetries**.

| Objective | Current mathematical standing |
|---|---|
| Hereditary Primorial fractal | [CH01.THM001](Chapters/CH01.md) proves the refinement law. The first three chapters develop its symmetry and legal coding. |
| Chinese Central Theorem (CCT) | [CH05.THM001–002](Chapters/CH05.md) prove the proposed pointwise rate and improve it to a power saving of $1/24$ without a logarithmic factor, for the stated relative prime rows. Chapters 4–6 also address run, mirror and cube effects. |
| Multidimensional Baker–Pascal–Muhammad | [Chapters 7](Chapters/CH07.md), [8](Chapters/CH08.md) and [9](Chapters/CH09.md) give transport, phase occupation and growth under explicit legality, budget and population assumptions. [Session 015.1](Sessions/015.1.md) adds the conic sections. The weighting and precision hypotheses matter. |
| Grand cooperation theorem | [Chapters 10–12](Chapters/CH10.md) develop arithmodynamics. [Chapters 13](Chapters/CH13.md), [14](Chapters/CH14.md) and [15](Chapters/CH15.md) supply conservation, joint boundary bounds and protection. A useful general theorem must control the uncovered fraction of a specified numerical volume. |
| Arithmetic volume rigidity | Chapter 14 gives a sharp joint estimate for spin given the interval constraints. The broader observable and volume questions are assigned to Chapters 18, 20, 21 and 23. |

## Two limits on interpretation

**Short windows.** For $P=\prod_{q\le p}q$ and an interval of $L\le P$ consecutive integers, the complete CRT vector has $L$ distinct values among $P$. The uniform law on this support is at total variation distance $1-L/P$ from joint Haar, by summing the excess on the support. Thus a window can be very close to uniform on every prime separately and very far from uniform on all primes jointly. Every prospective bound must specify its observation.

**ACV.** At exponent $9/8$, [Chapter 15, equation (63)](Chapters/CH15.md) puts the cumulative colour law within $0.0086$ of the full weighted odd law from X ceiling 395 onward. This is a fixed positive tolerance against a nonuniform reference. Equation (56) gives a separate sufficient route to full reach if a conditional trit test succeeds infinitely often. That recurrence and full reach are open.

## Verification and delivery

The [ledger](THEOREM_LEDGER.md) separates 160 imported results from 374 manuscript results. The [formal reports](Lean/README.md) identify precisely which components Lean checks. The proofs also use written arguments and reproducible computations. The [assembly specification](Foundations/ASSEMBLY.md) is reserved for the requested single self-contained offline HTML. Assembly awaits explicit instruction.
