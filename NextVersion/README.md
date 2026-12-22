# Primorial Theory v0.2 · FINOGA editorial guide

**22 December 2026 · [Session 106](../Sessions/106.md).** The author [approved the v0.2 release](Approval.md). Start with [the nine books by question](Contents.md), [the four rankings](Rankings.md) or [the integration record](Integration.md). The checked entries below document specific reviews. The closing section gives a method for future revisions.

The complete book is `Primorial_Theory.html`. The reader bundle `Primorial_Theory-v0.2.zip` contains that book, `FINOGA.html`, `Ranking.html` and `SHA256SUMS`. Keep the extracted files together so the guides can open the book at the cited proof. [The Giants](../Edition/Chapters/Giants.md) includes five portraits, with [source credits](../Edition/Review/Giants.md#sources-and-portraits) for each.

## Principles for each edition

**Organise every version around [the same question](Versioning.md).** How much of perfect CRT Haar balance survives on a small arithmetic volume? Start with [the demon and the twin wheel](../Edition/Chapters/Census.md). In the [chapter routes](../Edition/Routes.md), show how each measurement constrains the same proposed failure or transfers the experiment to another problem.

**Deliver one self-contained book.** Study the existing [nine books and 27 chapters](../Sessions/068.md) together with all five manuscripts below. Check the mathematics, correct errors and reorganise the material around the questions it answers and the dependencies of its proofs. Write in one voice with consistent definitions, notation and examples.

**Record the quantitative consequences in a [discrepancy blowout chart](../CONTRIBUTING.md) for every problem and conjecture mentioned.** The [sample chart](Discrepancy_blowout_example.png) gives the format. Coverage extends to the entire book, including questions introduced only in prose.

**Keep revision history in Git.** Present each result directly with its hypotheses, proof, limits and citations. Leave comparisons with earlier LaTeX drafts, PDFs and editions out of the book. Keep source mappings, reasons for corrections and review decisions in the repository’s working records. Preserve the originals unchanged. The [first three checksums](../Sessions/069.md) and [two additional checksums](../Sessions/070.md) identify the inputs.

## Terminology and layers

- [x] **Use the author’s terminology throughout.** A **primorial matrix** cell gives the residue of an integer modulo a prime. A **primorial tensor** cell gives the entire representation of that integer in the prime base. Describe truncated views by their digit depth. Reconcile the [foreword](../Foundations/FOREWORD.md), [Chapter 1](../Chapters/CH01.md), [glossary](../Foundations/Edition/glossary.tsv), notation, figures and index. Check which axis lists integers in each illustration.
- [x] **Integrate the [Euclidian layer](Euclidian_layer.md).** Use the draft example to connect quotient and remainder to angles, digit extraction, Peano carries and window discrepancy. Introduce it with the Galois, Peano, Kolmogorov, Noether, Ramsey and other perspectives. Carry the same definitions into the angular arguments of [Chapter 5](../Chapters/CH05.md) and the glossary. See [the division and address checks](../Edition/Review/Addresses.md) and [the angular review](../Edition/Review/Turns.md).

## Start here or resume

The [assembled edition](../Edition/README.md) combines the chapters and all five sources. The [overnight plan](FINOGA-night.md) of 21 December 2026 and the [Session 104 record](../Sessions/104.md) explain the editorial choices. [Session 105](../Sessions/105.md) records the correction to the Riemann hypothesis and its consequences. It also documents the Book IX [Mersenne Forest primorial adapter](../Edition/Chapters/Forest.md#L1464), which decides whether a $k$-multiperfect number exists up to a chosen bound. The unbounded odd question needs an argument covering all candidates.

For further work, read the [latest state](../STATE.md) and use the records below. A mapped item has an editorial destination and evidence. It may still require an independent argument, a qualification or a chart.

| Record | Purpose |
| --- | --- |
| [Section index](sections.tsv) and [declarations](manuscripts.tsv) | All 104 sections and 746 declarations, with source line ranges. The comparison chapter is a starting point. The individual review controls the final destination. |
| [Tensor and parking](../Edition/Review/Tensor.md), [tariffs](../Edition/Review/Tariffs.md), [Robin](../Edition/Review/Robin.md) | Detailed merger decisions, restrictions and counterexamples. The TSV beside each review uses the declaration keys. |
| [Coverage](coverage.tsv) and [next claims](review-queue.tsv) | Existing claims with and without individual decisions. Prioritise high-impact dependencies and unsound hypotheses. |
| [Dependency register](dependency-priority.tsv) | Ledger status, direct inputs, downstream reach and routes to questions. |
| [New results](new-results.tsv) and [chart index](chart-index.tsv) | Locations in the unified text and exact searchable chart keys. Check unnumbered arguments separately. |
| [Direct evidence review](chart-review.tsv) | Original and supplementary results not directly named by a chart. Read their statements, examples and listed dependents. Add a dedicated chart when the result poses its own question. |
| [Formal questions](formal-questions.tsv) | A route for each of the 30 book questions and each explicit conjecture occurrence in the supplied sources, including repetitions. |
| [Additional readings](../Edition/readings.py) and [decisions](../Edition/Review/readings.tsv) | Run `python3 -B Edition/readings.py` to rebuild `../Build/reading-candidates.tsv`. Review each named family and implicit question in context. A name match may be a citation, a declaration or a proof step. |
| [Prose passages](prose-questions.tsv) and [manual decisions](../Edition/Review/passages.tsv) | Read the entire passage at its source line. A nearby link is a suggestion. The final column records a human or agent review. Add the right chart before resolving a problem. |

1. Read the latest [state](../STATE.md) and session record. Resume at the next recorded task. Never treat a completed source mapping as completion of the proof review.
2. Keep the inventory in `NextVersion/`. For each item record its source location, existing claim ID where available, review status, intended chapter, chart link where applicable and unresolved questions.
3. At each stopping point, commit a coherent unit of work. Update the inventory, session log and state with the last result checked, remaining uncertainties and the exact next task.

## Map the material

- [x] Inventory numbered declarations in the five originals and validate the locations of all 969 numbered book claims.
- [x] Give each of the 30 questions in the formal open-question register a linked chart in the reading copy.
- [x] Trace the 12 explicit conjecture occurrences in the submitted manuscripts to the mathematical charts.
- [x] Link all five sets of source declarations to decisions in the working records. Keep rejected overstatements out of the mathematical conclusions.
- [x] Record an individual disposition for each of the 969 original claims and retain the 3,393 declared dependency references. See [coverage](coverage.tsv) and the [last chapter review](../Edition/Review/CH27.md).
- [x] Read and classify the 784 prose candidates through [Session 105](../Sessions/105.md), including the [Foundations](../Edition/Review/Foundations.md). Repeat the scan after changing the text.
- [x] Resolve the [direct chart review](chart-review.tsv) for all 969 numbered claims and 801 supplementary results through Session 103.
- [x] Review all 1,031 [additional candidates](../Edition/Review/readings.tsv) in context. The five manuscripts account for 298, the chapters for 405, the supplements and routes for 309 and the Foundations for 19. Repeat after substantive edits.
- [x] Record [direct inputs for all 801 supplements](supplement-dependencies.tsv) and verify the combined graph with the numbered claims. Keep [proof links and reused formula numbers](../Edition/README.md#proof-inputs-and-numbered-formulas) current as arguments move.
- [x] Read the [512 equation destinations](../Edition/Review/chapter-citations.tsv) including every indirect, contextual and outside reference, and five direct repairs. Recheck them after rebuilding the reader.
- [x] Separate the [67 paired tariff readings](../Edition/Review/crosswalk.tsv) by quantifier, mask, length and unit. See [the audit](../Edition/Review/TariffCharts.md) and [the new class bounds](../Edition/Review/Moments.md).
- [x] Review [NEG §12](Negentropy_Tariffs.tex#L2412-L2624) and [MIX §12](Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1382-L1522) by experiment. See [18 volume rows](../Edition/Review/TariffVolumes.md), [25 family rows](../Edition/Review/TariffFamilies.md), [24 transformed rows](../Edition/Review/TariffTransforms.md) and [several windows on one address](../Edition/Chapters/Scans.md).
- [x] Check [the coefficient signs](../Edition/Chapters/Signs.md) and the [joint output law](../Edition/Chapters/Thinning.md) separately, with the extra endpoint, activation and the full Proth shape. See the [certified minimum](../Edition/Checks/proth_enclosure.py).
- [x] Verify the [partial sign labels](../Edition/Review/ConditionalSlice.md), [signed expansion](../Edition/Review/SparseSigns.md) and the [individual permutation costs](../Edition/Chapters/Labels.md). Keep full hiding and fixed-zero limitations visible.
- [x] Reread [the opening through Book III](../Edition/Review/FirstThree.md), separate the order of the sites from the order of the questions and trace the independent timing law to the physical weights. Check the visibility of the bit length at growing precision.
- [x] Search all five sources and nine books for unflagged problems. Follow the [additional prose review](Approval.md#what-was-checked) back to the charts and preserve each volume, reference, budget, discrepancy and scope. The broader completeness review remains separate.
- [x] **Plan the book.** Use the [chapter order and notation table](Contents.md), [result locations](ranking.tsv) and [direct dependencies](supplement-dependencies.tsv). Check the routes when changing a proof.

## Euclidian divisions and sampling

- [x] Reconcile a complete numeral, an ordered prefix, a last digit and a conditional row. See the [reconstruction review](../Edition/Review/Digits.md) and the [progression tests](../Edition/Review/Stride.md). The repeated-word histogram belongs to the outputs of the observations.
- [x] Recheck the entropy and representativity claims, including repeated turns in growing dimension. See the [sampling review](../Edition/Review/Law.md) and the [encoder audit](../Edition/Review/Encoding.md). Trace the separate readings of CRT.CONJECTURE008 and CRT.CONJECTURE011 in [the question register](formal-questions.tsv).
- [x] Review NEG.S07–09 and MIX.S09–10 with the [actual step and origin](../Edition/Review/Progressions.md), the [two quadratic readings](../Edition/Review/Fluctuations.md) and the [required divisor hits](../Edition/Review/Witness.md). Check each of the four classical sequences and the specified elliptic example separately.
- [x] Recheck MIX.S13–18 for [weighted windows and prime additions](../Edition/Review/Weights.md), [prime powers, Beal and ABC](../Edition/Review/Powers.md). Distinguish union from multiplicity and a moving target from a prescribed target.
- [x] Resolve the [thirteen computational declarations](../Edition/Review/ComputationFinoga.md) and [Chinese chains](../Edition/Review/ChainsFinoga.md) of MIX.S19–20. [Two consecutive counts](../Edition/Chapters/Profiles.md) preserve the launch label and PROBE.THM002 fixes the window before selecting masks. A sharp leading constant for the largest individual error on the original transformed list remains open. P versus NP also remains open.

## The physical twin window

- [x] Review the six [static candidates](StaticReview.md) and integrate them by subject in the Chapter 25 reading sequence. See the [terminal audit](../Edition/Review/Terminal.md), [products and calibrated sums](../Edition/Review/Static.md), [common readings](../Edition/Review/Shifts.md) and [order of tests](../Edition/Review/Orders.md). For contributor material, the public source includes [ranked references](StaticRanking.md) and [numerical replay checks](../Edition/Checks/static_scan.py). The original archive remains local.
- [x] Recheck the [marked-prime sieve and dimension-one support](../Edition/Review/SupportFinoga.md), [conditional priors](../Edition/Review/PriorFinoga.md) and [physical cutoffs](../Edition/Review/PhysicalPrefix.md). The [cell estimates](../Edition/Chapters/Cells.md) give simultaneous bounds on new answers. The [physical prefix](../Edition/Chapters/Choices.md#CHOICE.COR003) uses a fixed power below one quarter. The strict physical quarter remains open.
- [x] Check [alignment](../Edition/Chapters/Alignment.md) and [reuse](../Edition/Chapters/Reuse.md) on the same long sides. Compare [the exact signed cost](../Edition/Chapters/Factors.md) with [variance](../Edition/Chapters/Zero.md) after every possible history. See [the second derivation](../Edition/Review/SignedFactors.md).
- [x] Check the [two-prime refinement](../Edition/Review/TerminalWeights.md) and [exceptional directions](../Edition/Review/TerminalDirections.md). Read [the two draws](../Edition/Chapters/Partners.md) after the [terminal calculation](../Edition/Chapters/Terminal.md). The seven terminal grids and four products retain the original split.
- The [seven-root proposal](../Edition/Review/SquareProspects.md) remains outside v0.2. Further independent verification is needed before considering it for a later edition.
- [x] Independently check the two-sign Fibonacci calculation. Use [matching](../Edition/Review/FibonacciMatching.md) for the probabilistic cost and [the common prime estimates](../Edition/Review/FibonacciWeight.md) for the arithmetic. The unfiltered one-bit limit remains open.
- [x] Compare the [fixed twin window](../Edition/Review/PhysicalAudit.md) with the [tariff charts](../Edition/Review/TariffCharts.md). Read the [67 comparisons](../Edition/Review/crosswalk.tsv) before changing the step, the index set or the number of windows.

## Robin and the final two chapters

- [x] Keep the [shifted gain](../Edition/Chapters/Recursion.md#BLOCK.LEM001) in every tail. Test [one width on either side](../Edition/Chapters/Optima.md#OPT.THM002), including uncovered endpoints, strict size tests and ties. The [finite support result](../Edition/Review/RecordIntervals.md) leaves the unrestricted record implication open.
- [x] Distinguish the [sum of changes among old columns](../Edition/Review/ExponentFinoga.md) from the [two reports at one integer](../Edition/Review/BandFinoga.md). Include the [four-position criterion](../Edition/Chapters/Harmonics.md#HARM.THM009) and [random starting points](../Edition/Chapters/Bands.md#BAND.THM004). The [proof of RH](https://alpo.ge/remark.pdf) supplies the strict sign through Robin’s criterion.

## Review each manuscript

- [x] **[Primorial Theory — CRT Haarness, Primorial Tensors, and the Arithmetic Geometry of Finite Prime Masks](Primorial_Theory_CRT_Haarness.tex)** · The [Appendix C review](../Edition/Review/TensorAppendix.md) checks the 55 named theorems and the 63 missing from its cross-references, all 321 declarations, the eight numerical tables and three failed claims. Keep permission, certification and counts of actual primes separate.
- [x] **[Primorial Theory — Negentropy Tariffs on Primorial Windows for Prime Patterns and Prime-Index Transforms](Negentropy_Tariffs.tex)** · The [volume audit](../Edition/Review/TariffVolumes.md) separates the failed sibling estimate, the count at the physical start and the measured split. The [support audit](../Edition/Review/SupportFinoga.md) checks the marked ranges and individual sieve inputs. See the [physical audit](../Edition/Review/PhysicalAudit.md) and [transformed indices](../Edition/Review/TariffTransforms.md) for the remaining restrictions.
- [x] **[Primorial Mixing and Discrepancy Tariffs — Quantifying the Cost of Adversarial Agglutination](Primorial_Mixing_and_Discrepancy_Tariffs.tex)** · The [crosswalk](../Edition/Review/crosswalk.tsv) separates coverage, progression and discrepancy. See the application checks above. The single-exponent and sparse output reviews are complete. The [prior audit](../Edition/Review/PriorFinoga.md) checks conditional prices after earlier choices. The [family](../Edition/Review/TariffFamilies.md), [transformed-index](../Edition/Review/TariffTransforms.md) and [fixed-origin](../Edition/Review/PhysicalAudit.md) comparisons distinguish the physical laws.
- [x] **[Robin’s Inequality on the Superabundant Sequence through Primorial Block Decomposition and Recursion](Robin_Superabundant_Sequence.tex)** · Completed the [source review](../Edition/Review/Robin.md), the [record and exponent tests](../Edition/Review/Exponents.md), the [harmonic and Chapter 27 transfers](../Edition/Review/Harmonics.md) and the [moving band proof](../Edition/Review/Bands.md). The [two enumerations](../Edition/Review/Recursion.md) recover every plotted integer. The separate interval search reaches $10^{10000}$. The eventual monotonicity claim fails. Robin’s strict inequality for every integer above 5040 follows independently from RH.
- [x] **[Primorial Theory — The Geometry, Dynamics, Haarness, and Compressibility of Nested Primorial Tensors](Nested_Primorial_Tensors.tex)** · The [compendium audit](../Edition/Review/TensorCompendium.md) reconciles all nineteen parts with [the two tensor manuscripts](../Edition/Review/TensorFinoga.md) and Chapter 1. Preserve the capacity, coding and sampling qualifications. Distinguish the nominal cut, the translated means and the actual certified pairs.

## Supplied illustrations

- The [Robin plot](robin.png) accompanies the superabundant sequence manuscript.
- The [primorial matrix](chinese_matrix_0_30030_up_to_11_prime_like.pdf) accompanies *Primorial Mixing*. The [same PDF](figures/chinese-matrix-30030.pdf) also occupies the path expected by *CRT Haarness*. Both paths preserve the submitted artwork.

- [x] **Resolve source issues in working copies.** See the [credits and reference review](../Edition/Review/SourceReferences.md) for the author credit, missing and repeated labels, citations and the generated primorial matrix in the foreword. The plate distinguishes the 6,240 positions passing through eleven from the 5,760 coprime to 30,030. Keep the submitted originals intact.

## Procedure for future revisions

1. **Inventory every problem and conjecture.** Read the source manuscripts and the existing edition, including the [open questions](../Foundations/OPEN_QUESTIONS.md). Link each problem to a chart. Identify missing estimates and record their status.
2. **Identify what is new.** Match claims by their statements, hypotheses and dependencies. Classify duplicates, extensions, corrections, conflicts and new results. Include unnumbered arguments, examples and counterexamples.
3. **Review the proofs together.** Compare mixing constants, restrictions on effective moduli, window quantifiers and definitions of the taboo budget in both tariff drafts. Check hypotheses, dependencies, boundary cases and computations in all five drafts and the corresponding chapters.
4. **Match the strongest applicable chart to its hypotheses.** Check fixed arithmetic menus, restrictions on the prime lists and joint losses on physical windows. Use the tensor and computation reviews to check the law and the prime menu before carrying over an angular estimate.
5. **Correct and recheck.** Repair gaps where possible. If a proof supports only a weaker statement, state the strongest justified conclusion and identify what remains open. Check every downstream use, including chart entries, examples and formal verifications.
6. **Merge by subject.** Rewrite the chapters in dependency order. Consolidate duplicate treatments, retain distinct arguments and counterexamples, and preserve existing claim IDs. Record deferred material and its disposition in the inventory.
7. **Check the mathematics and charts.** Update the [ledger](../Ledger/claims.json), [proof audit](../PROOF_AUDIT.md) and affected Lean checks. Run the [project checks](../README.md#local-checks) and complete the [chart coverage check](../CONTRIBUTING.md#before-each-release) across the entire book.
8. **Read the assembled book from beginning to end.** Check transitions, notation, references, figures and accessibility. Apply the [assembly checks](../Foundations/ASSEMBLY.md). Keep draft comparisons and revision notes in the editorial records.
