# Static concentration in the twin-prime window

**Contributor intake · 18 December 2026 · [Editorial decisions](#provenance)**

[Verification data and provenance](#provenance) · [Chapter 25](../Chapters/CH25.md) · [Chapter 25 readings](../Edition/Review/CH25Readings.md) · [Edition plan](README.md)

Please assess the following six candidates for the next edition. The packet makes no change to the manuscript, theorem ledger or proof status. Extract it and open **Static_2026-12-18/Reader.html** at “Contributor review” or read **Review.md** in that directory. The working papers, proofs, numerical data and code share the same relative paths.

## Main point for the editors

For the long interval $z<6k-1<6k+1\le z^2$, hold the origin, the integers and their partners fixed. A last pair would require the original stopped price to have lower limit at least $200/427$ after division by $\log z$, using the stated prefix estimate. **The desired upper limit inferior below $1/4$ remains open.** No combination of finite examples or separate representations of one site resolves that gap.

## Proposed reading order

| Key | Files inside the packet | Question for the reviewers |
|---|---|---|
| SR1 | Options.md, TerminalCases.md, proofs/Options.lean | Does one maximizing cut give a clear, reusable lemma for restricting a family of alternative observations? |
| SR2 | Terminal.md, Height.md | Does the charge to terminal sites separate first losses, local shortages and actual competition for the same address? |
| SR3 | Product.md, Prefix.md | Are both directions of the proposed equivalences justified with the original stop and the correct volume? |
| SR4 | Kernel.md, data/kernel_range.csv | Check the telescoping identity and the sign of the individual correction before considering the conditional quarter estimate. |
| SR5 | Shifts.md, data/shift_dual.csv | Does the bound on common short shifts help explain the gap between a physical direction and separate maxima? |
| SR6 | Rotation.md, Singletons.md, Shuffle.md | Audit the external inputs and ordering hypotheses before any use in the main text. |

**Suggested first case.** At $z=131040$, two tied phases at the same prime would claim 1,586 places among 1,162 actual terminal centres if taken together. Either choice alone has nine spare places. The apparent shortfall of 424 disappears for every selection. At $z=5000$ a genuine conflict between two different primes remains. The figure in Options.md illustrates why the two situations call for different accounting.

**Verification limits.** The paired alternatives cover seven completed windows through 131,040. The common shifts and calibrated integrals cover five through 8,192. The final replay of every large scan and the larger extensions stopped before completion. Only completed tables are included. Run.md describes the short checks and the longer reconstruction. The Lean files cover specified finite statements. The limiting argument needs a separate review.

For each candidate, record **include, revise, defer or decline**, the intended location, overlap with existing results, the precise hypotheses and remaining checks. Keep the distinction between a test on a finite grid and a theorem on an unbounded sequence visible in any chart.

Archive SHA-256 is `0f4a1799991876bd6c1cf9201f4c079a15701535c22a2855a478b4fb8d7cfc2f`.

## Provenance

The intake above describes the deposit of 18 December. The working papers and original programs stay in the local archive. See the decisions on [alternatives and terminal sites](../Edition/Review/Terminal.md), [products and kernels](../Edition/Review/Static.md), [common shifts](../Edition/Review/Shifts.md) and the [ranked declarations](StaticRanking.md).

The public [reference tables](../Edition/Checks/Reference/) contain the 61 integer bands, four exact product certificates and seven pairs of SHA-256 digests. For each window the [independent scan](../Edition/Checks/static_scan.py) reconstructs the peaks and tied phases. It hashes sorted integer rows in ASCII with comma separators and a final newline per row. The columns are `q,w,H,R,d,M,phase,ties,terminal` and `q,phase,terminal` respectively. The original deposit is optional for a direct row comparison with `--archive` and required for the separate historical shift replay. The ordinary edition check runs from the public tree alone.
