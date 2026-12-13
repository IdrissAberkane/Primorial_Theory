# Primorial Theory · Where the manuscript stands

**13 December 2026 · [Session 024](Sessions/024.md) · [Book VIII reminder](Sessions/016.1.md)**

**23 of 24 chapters have manuscript text.** [The master theorem of arithmetic Haarness](Chapters/CH23.md) opens Book VIII. The fraction $23/24$ measures chapters drafted. It gives no estimate of the difficulty of future results.

[Approved roadmap](ROADMAP.md) · [Current state](STATE.md) · [Theorem ledger](THEOREM_LEDGER.md) · [Proof audit](PROOF_AUDIT.md)

## One chapter to write

| Book | Chapter | What the chapter must settle | Results already available |
|---|---|---|---|
| VIII | [24 · Applications and exact limits](Chapters/CH24.md) | Inventory prime, sieve, Diophantine and mixed-radix applications. Separate unconditional results, conditional implications and conjectures. Revisit numerical reach and the Hurwitz criterion. | [CH13.COR007](Chapters/CH13.md), [CH14.THM008](Chapters/CH14.md) and [CH15.COR007–008](Chapters/CH15.md) give explicit tests and bounds on the ACV side. [CH23.COR008](Chapters/CH23.md#general-primorial-haarness) supplies the signed propagation and joint volume estimates. |

**Between Chapters 23 and 24.** The [author’s reminder](Sessions/016.1.md) was delivered once with [Session 024](Sessions/024.md). The three additions are separate from the approved chapter briefs.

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

The [ledger](THEOREM_LEDGER.md) separates 160 imported results from 643 manuscript results. The [formal reports](Lean/README.md) identify precisely which components Lean checks. The proofs also use written arguments and reproducible computations. The [assembly specification](Foundations/ASSEMBLY.md) is reserved for the requested single self-contained offline HTML. Assembly awaits explicit instruction.
