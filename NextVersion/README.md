# Next edition TODO · Review, correct, merge and reorganise

**Deliver one self-contained book.** Study the existing [nine books and 27 chapters](../Sessions/068.md) together with all five manuscripts below. Check the mathematics, correct errors and reorganise the material around the questions it answers and the dependencies of its proofs. Write in one voice with consistent definitions, notation and examples.

**The core objective is to obtain a [discrepancy blowout chart](../CONTRIBUTING.md) for every problem and conjecture mentioned.** The [sample chart](Discrepancy_blowout_example.png) gives the format. Coverage extends to the entire book, including questions introduced only in prose.

**Keep revision history in Git.** Present each result directly with its hypotheses, proof, limits and citations. Leave comparisons with earlier LaTeX drafts, PDFs and editions out of the book. Keep source mappings, reasons for corrections and review decisions in the repository’s working records. Preserve the originals unchanged. The [first three checksums](../Sessions/069.md) and [two additional checksums](../Sessions/070.md) identify the inputs.

## Terminology and layers

- [ ] **Use the author’s terminology throughout.** A **primorial matrix** cell gives the residue of an integer modulo a prime. A **primorial tensor** cell gives the entire representation of that integer in the prime base. Describe truncated views by their digit depth. Reconcile the [foreword](../Foundations/FOREWORD.md), [Chapter 1](../Chapters/CH01.md), [glossary](../Foundations/Edition/glossary.tsv), notation, figures and index. Check which axis lists integers in each illustration.
- [ ] **Integrate the [Euclidian layer](Euclidian_layer.md).** Use the draft example to connect quotient and remainder to angles, digit extraction, Peano carries and window discrepancy. Introduce it with the Galois, Peano, Kolmogorov, Noether, Ramsey and other perspectives. Carry the same definitions into the angular arguments of [Chapter 5](../Chapters/CH05.md) and the glossary.

## Start here or resume

The five sources are archived. The full mathematical review and integration are pending. The author expects at least a full night of sustained study and merging. Continue across sessions as needed.

1. Read the latest [state](../STATE.md) and session record. Start with the inventory below if none has been created. Otherwise resume at the next recorded task.
2. Keep the inventory in `NextVersion/`. For each item record its source location, existing claim ID where available, review status, intended chapter, chart link where applicable and unresolved questions.
3. At each stopping point, commit a coherent unit of work. Update the inventory, session log and state with the last result checked, remaining uncertainties and the exact next task.

## Map the material

- [ ] **Inventory every problem and conjecture.** Read all five manuscripts and the existing edition, including the [open questions](../Foundations/OPEN_QUESTIONS.md). Link each problem to a chart. Identify missing estimates and record their status.
- [ ] **Identify what is new.** Match claims by their statements, hypotheses and dependencies. Classify duplicates, extensions, corrections, conflicts and new results. Include unnumbered arguments, examples and counterexamples.
- [ ] **Plan the book.** Draft a unified chapter order and notation table. Give each definition and result a primary location, and link applications to their prerequisites.

## Review each manuscript

- [ ] **[Primorial Theory — CRT Haarness, Primorial Tensors, and the Arithmetic Geometry of Finite Prime Masks](Primorial_Theory_CRT_Haarness.tex)** · Use Appendix C to map the full text to the [claim ledger](../Ledger/claims.json). Start with [tensors](../Chapters/CH01.md), [CCT](../Chapters/CH05.md), [conservation](../Chapters/CH13.md), [CRT overshoot](../Chapters/CH23.md) and [Legendre certification](../Chapters/CH25.md). Distinguish mask permission, certification and conjectures about actual primes. Preserve the three failed claims and their counterexamples.
- [ ] **[Primorial Theory — Negentropy Tariffs on Primorial Windows for Prime Patterns and Prime-Index Transforms](Negentropy_Tariffs.tex)** · Review Chinese chains, sibling cancellation and the Legendre example. Trace the [§12 charts](Negentropy_Tariffs.tex#L2412-L2624) back to the proofs. Separate discrepancy bounds from residue negentropy.
- [ ] **[Primorial Mixing and Discrepancy Tariffs — Quantifying the Cost of Adversarial Agglutination](Primorial_Mixing_and_Discrepancy_Tariffs.tex)** · Check the [§12 safe-window chart](Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1382-L1522) against the coverage, progression and discrepancy arguments. Review weighted windows, prime-power menus and the proposed applications to Beal, ABC and P versus NP. Include these applications in the chart inventory.
- [ ] **[Robin’s Inequality on the Superabundant Sequence through Primorial Block Decomposition and Recursion](Robin_Superabundant_Sequence.tex)** · Compare the record reduction, geometric tail and primorial recursion with [Chapter 26](../Chapters/CH26.md). Check the claimed strict sign of the error and eventual monotonicity independently of the asymptotic estimate. Reproduce the plot from the stated data and document the range checked.
- [ ] **[Primorial Theory — The Geometry, Dynamics, Haarness, and Compressibility of Nested Primorial Tensors](Nested_Primorial_Tensors.tex)** · Reconcile the tensor definitions, mixed-radix coordinates, Haar rigidity and compression with the first manuscript and [Chapter 1](../Chapters/CH01.md). Check the portable compendium against the main proofs. Distinguish the Haar benchmark, the number of strict twin centres in a given window and what each such centre certifies.

## Supplied illustrations

- The [Robin plot](robin.png) accompanies the superabundant sequence manuscript.
- The [primorial matrix](chinese_matrix_0_30030_up_to_11_prime_like.pdf) accompanies *Primorial Mixing*. The [same PDF](figures/chinese-matrix-30030.pdf) also occupies the path expected by *CRT Haarness*. Both paths preserve the submitted artwork.

## Correct, merge and verify

- [ ] **Review the proofs together.** Compare mixing constants, restrictions on effective moduli, window quantifiers and definitions of the taboo budget in both tariff drafts. Check hypotheses, dependencies, boundary cases and computations in all five drafts and the corresponding chapters.
- [ ] **Correct and recheck.** Repair gaps where possible. If a proof supports only a weaker statement, state the strongest justified conclusion and identify what remains open. Check every downstream use, including chart entries, examples and formal verifications.
- [ ] **Resolve source issues in working copies.** Check author credits and resolve the [citation and reference warnings](../Sessions/070.md#source-checks). Update the title inside the primorial matrix artwork for publication. Check the highlighted columns against the displayed primes through 11 and the caption’s coprimality claim for 30,030, which also has prime factor 13. Make the labels legible at page width.
- [ ] **Merge by subject.** Rewrite the chapters in dependency order. Consolidate duplicate treatments, retain distinct arguments and counterexamples, and preserve existing claim IDs. Record deferred material and its disposition in the inventory.
- [ ] **Check the mathematics and charts.** Update the [ledger](../Ledger/claims.json), [proof audit](../PROOF_AUDIT.md) and affected Lean checks. Run the [project checks](../README.md#local-checks) and complete the [chart coverage check](../CONTRIBUTING.md#before-each-release) across the entire book.
- [ ] **Read the assembled book from beginning to end.** Check transitions, notation, references, figures and accessibility. Apply the [assembly checks](../Foundations/ASSEMBLY.md). Remove any remaining narrative about draft comparisons or revisions, including in captions and notes.
