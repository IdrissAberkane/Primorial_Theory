# Next version TODO · Review and merge three manuscripts

**First priority for this and every future version** — Obtain a [discrepancy blowout chart](../CONTRIBUTING.md) for **every problem and conjecture mentioned**. The [example chart](Discrepancy_blowout_example.png) shows the format. Coverage extends to the entire book.

All three LaTeX files are unreviewed sources. Compare them with [v0.1](../Sessions/068.md) and with one another before incorporating material. The [source record](../Sessions/069.md) gives their checksums.

## Review each manuscript

- [ ] **[Primorial Theory — CRT Haarness, Primorial Tensors, and the Arithmetic Geometry of Finite Prime Masks](Primorial_Theory_CRT_Haarness.tex)** · Use Appendix C to map the full text to the [claim ledger](../Ledger/claims.json). Start with [tensors](../Chapters/CH01.md), [CCT](../Chapters/CH05.md), [conservation](../Chapters/CH13.md), [CRT overshoot](../Chapters/CH23.md) and [Legendre certification](../Chapters/CH25.md). Distinguish mask permission, certification and conjectures about actual primes. Preserve the three failed claims and their counterexamples.
- [ ] **[Primorial Theory — Negentropy Tariffs on Primorial Windows for Prime Patterns and Prime-Index Transforms](Negentropy_Tariffs.tex)** · Review Chinese chains, sibling cancellation and the Legendre example. Trace the [§12 charts](Negentropy_Tariffs.tex#L2412-L2624) back to the proofs. Separate discrepancy bounds from residue negentropy.
- [ ] **[Primorial Mixing and Discrepancy Tariffs — Quantifying the Cost of Adversarial Agglutination](Primorial_Mixing_and_Discrepancy_Tariffs.tex)** · Check the [§12 safe-window chart](Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1382-L1522) against the coverage, progression and discrepancy arguments. Review weighted windows, prime-power menus and the proposed applications to Beal, ABC and P versus NP. Include these applications in the chart inventory.

## Reconcile and incorporate

- [ ] **Inventory the problems first.** Read all three drafts and the existing edition, including the [open questions](../Foundations/OPEN_QUESTIONS.md). Link each problem and conjecture to a chart. Identify missing estimates and record their status.
- [ ] **Identify what is new.** For each result, record the source section, existing claim ID if any, matching hypotheses and proposed destination chapter. Classify it as a duplicate, extension, correction, conflict or new result.
- [ ] **Review the proofs together.** Compare mixing constants, restrictions on effective moduli, window quantifiers and definitions of the taboo budget in both tariff drafts. Check dependencies, boundary cases and computations before accepting any bound.
- [ ] **Resolve source issues in working copies.** Locate `chinese-matrix-30030.pdf` and `chinese_matrix_0_30030_up_to_11_prime_like.pdf`. Check the author placeholders, missing bibliography entries `MV` and `IK`, repeated labels `thm:MDT-Z` and `thm:MDT-AP`, and LaTeX builds.
- [ ] **Merge by subject.** Integrate reviewed additions and corrections into the appropriate chapters. Preserve existing IDs, source references, alternative proofs and counterexamples. Record the reasons for deferring any material.
- [ ] **Verify the edition.** Update the ledger, [proof audit](../PROOF_AUDIT.md) and affected Lean checks. Run the [project checks](../README.md#local-checks) and complete the [chart coverage check](../CONTRIBUTING.md#before-each-release) in the assembled book.
