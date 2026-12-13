# Primorial Theory · Where the manuscript stands

**13 December 2026 · [Session 023](Sessions/023.md) · [Book VIII reminder](Sessions/016.1.md)**

**22 of 24 chapters have manuscript text.** [Taboo spectra and collective arithmetic observables](Chapters/CH22.md) closes Book VII. The fraction $22/24$ measures chapters drafted. It gives no estimate of the difficulty of future results.

[Approved roadmap](ROADMAP.md) · [Current state](STATE.md) · [Theorem ledger](THEOREM_LEDGER.md) · [Proof audit](PROOF_AUDIT.md)

## Two chapters to write

| Book | Chapter | What the chapter must settle | Results already available |
|---|---|---|---|
| VIII | [23 · Master theorem](Chapters/CH23.md) | Combine the quantitative bounds by population, observation, resolution, boundary, symmetry, precision and expenditure. Identify sharp cases and propagation of errors. | [CH15.THM001](Chapters/CH15.md) gives an exact survival test when additions and transport choices vary independently. [CH16.THM003–004](Chapters/CH16.md) distinguish uniform tiling from coverage. [CH17.THM008](Chapters/CH17.md) gives joint estimates under free placement. [CH18.PROP008](Chapters/CH18.md) gives an inverse test for a proposed score under expected sector constraints. [CH19.COR008](Chapters/CH19.md) combines inherited labels and spin estimates with explicit mass denominators. [CH20.COR008](Chapters/CH20.md) distinguishes exact angles from arcs. [CH21.COR008](Chapters/CH21.md#short-window) gives the observation thresholds and a bound for signed sums of boxes. [CH22.COR008](Chapters/CH22.md#collective-rigidity) gives the exact and rounded tests for translated sieve counts and separates the relative error for a random start from the maximum over starts. |
| VIII | **After 23, before 24** | **Remind the author** to introduce the **de Finetti Angle** and the **Mersenne Transform**, and to develop a **complete theory of Chinese overshoots**. | [Session 016.1](Sessions/016.1.md) · Pending reminder. |
| VIII | [24 · Applications and exact limits](Chapters/CH24.md) | Inventory prime, sieve, Diophantine and mixed-radix applications. Separate unconditional results, conditional implications and conjectures. Revisit numerical reach and the Hurwitz criterion. | [CH13.COR007](Chapters/CH13.md), [CH14.THM008](Chapters/CH14.md) and [CH15.COR007–008](Chapters/CH15.md) give explicit tests and bounds on the ACV side. |

## The five principal objectives

The [approved sequence](Archive/S12.md) names five principal objectives. The two central research questions in Book VI are **volume rigidity** and **cooperation of symmetries**.

| Objective | Current mathematical standing |
|---|---|
| Hereditary Primorial fractal | [CH01.THM001](Chapters/CH01.md) proves the refinement law. The first three chapters develop its symmetry and legal coding. |
| Chinese Central Theorem (CCT) | [CH05.THM001–002](Chapters/CH05.md) prove the proposed pointwise rate and improve it to a power saving of $1/24$ without a logarithmic factor, for the stated relative prime rows. Chapters 4–6 also address run, mirror and cube effects. |
| Multidimensional Baker–Pascal–Muhammad | [Chapters 7](Chapters/CH07.md), [8](Chapters/CH08.md) and [9](Chapters/CH09.md) give transport, phase occupation and growth under explicit legality, budget and population assumptions. [Session 015.1](Sessions/015.1.md) adds the conic sections. The weighting and precision hypotheses matter. |
| Grand cooperation theorem | [CH19.THM003 and COR003](Chapters/CH19.md) cover whole legal sections with a controlled corner after cuts. [CH19.THM008 and COR008](Chapters/CH19.md) bound the joint residue deficit at fixed ancestry and multiply the row error by the fibre imbalance, with a separate spin variation term. The relative estimate for selected descendants uses the supply in (47). |
| Arithmetic volume rigidity | [CH18.THM002–004](Chapters/CH18.md) give the signed bound for a prescribed mask, the profile from newly admitted columns and the exact discrepancy for sufficiently long moving windows. [CH18.THM008](Chapters/CH18.md) gives the optimum under expected sector constraints. Fixed and moving horizons have different boundaries. |

## Two limits on interpretation

**Short windows.** For $P=\prod_{q\le p}q$ and an interval of $L\le P$ consecutive integers, the complete CRT vector has $L$ distinct values among $P$. The uniform law on this support is at total variation distance $1-L/P$ from joint Haar, by summing the excess on the support. Thus a window can be very close to uniform on every prime separately and very far from uniform on all primes jointly. Every prospective bound must specify its observation.

**ACV.** At exponent $9/8$, [Chapter 15, equation (63)](Chapters/CH15.md) puts the cumulative colour law within $0.0086$ of the full weighted odd law from X ceiling 395 onward. This is a fixed positive tolerance against a nonuniform reference. Equation (56) gives a separate sufficient route to full reach if a conditional trit test succeeds infinitely often. That recurrence and full reach are open.

## Verification and delivery

The [ledger](THEOREM_LEDGER.md) separates 160 imported results from 610 manuscript results. The [formal reports](Lean/README.md) identify precisely which components Lean checks. The proofs also use written arguments and reproducible computations. The [assembly specification](Foundations/ASSEMBLY.md) is reserved for the requested single self-contained offline HTML. Assembly awaits explicit instruction.
