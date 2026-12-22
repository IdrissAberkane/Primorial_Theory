# Contributing to Primorial Theory

**What does perfect Haar on a full CRT block force on a small arithmetic volume?** Suppose Maxwell’s demon has parked all the eligible spectra outside it. Follow the resulting deficit through the observations that can detect it. Use [the layer census and versioning guide](NextVersion/Versioning.md) to decide which constraints can be combined.

**Every future version must include a discrepancy blowout chart for every problem and conjecture mentioned.** This applies to every contributor and every part of the book, including examples, appendices, applications and open questions.

A chart should tell the reader what it would cost to force the discrepancy that the problem requires. For an empty window, for example, what budget would it take to remove all eligible points, and how large a discrepancy would that imply?

## Write one coherent book

Follow the [next edition plan](NextVersion/README.md) to review, correct, merge and reorganise the five manuscripts with the existing book. Present each definition and result where the reader needs it. Use consistent notation and retain mathematical attributions, proof qualifications and counterexamples.

**Keep revision history in Git.** Write the correct statement and argument directly. Omit comparisons with earlier drafts, LaTeX files or PDFs and accounts of what changed. This applies throughout the published book, including notes, captions, appendices and chart annotations. Keep the evidence for editorial decisions in the repository's audit and session records.

## Primorial matrix, primorial tensor and Euclidian layer

Use **primorial matrix** when the cell for an integer $n$ and a prime $p$ contains the residue $n\bmod p$. Use **primorial tensor** when the cell contains the entire base-$p$ representation of $n$. Specify the precision when showing only a finite number of digits. Apply these names consistently in text, artwork, captions, alt text and indexes.

Include the [Euclidian layer](NextVersion/Euclidian_layer.md) alongside the Galois, Peano, Kolmogorov, Noether, Ramsey and other perspectives. Start with quotient and remainder. Explain how division gives the angle, successive digits, carries and the incomplete turn in a window count.

## Give each problem its own chart

Name the problem and link to its statement. Specify the obstruction being tested, the allowed choices and the quantifiers. In particular, distinguish emptying one prescribed window from emptying every window of a given length. Give each distinct problem a separately identifiable chart, even when several share a proof. Repeated mentions can link to the same chart.

Use these six columns from the [safe-window example](NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L1382-L1522).

| Problem or family | Safe window $L$ | Density $d$ | Log term | Budget $R_{\min}$ | Implied $K_{\min}$ scale |
| --- | --- | --- | --- | --- | --- |
| Name and statement link | Domain, endpoints and length | Order and assumptions | Term in the discrepancy bound | Deterministic lower bound and its source | Resulting discrepancy penalty |

- For arithmetic progressions, specify the accessible classes, effective period, density and budget. Define any problem-specific counterpart of a column and explain how it enters the argument.
- Distinguish bounds derived from discrepancy estimates from those derived by direct coverage. Keep residue negentropy separate. State the hypotheses, cite the proof or claim ID and label each bound as proved, conditional, conjectural or open.
- If a bound is unknown, keep the chart, show what is established and state the precise missing estimate. Explain any inapplicable field. A budget estimate alone does not settle the underlying conjecture.

## Before each release

- [ ] Follow the [opening experiment](Edition/Chapters/Census.md) through the [chapter routes](Edition/Routes.md) to the strong Primorial Conjecture. Check the named observation and the extra deduction at each transfer. Keep the distinction between the physical origin and a uniform translate visible.
- [ ] For each adapter verify the new eligibility test, reference and quantifier. In the prime-index examples check the reversal from missing pairs to compulsory divisors. In the Mersenne Forest keep one candidate through the entire filtration.
- [ ] Inventory every problem and conjecture in the full text, including inherited material and new contributions. Cross-check the [open questions](Foundations/OPEN_QUESTIONS.md) and [claim ledger](Ledger/claims.json). Include problems mentioned only in prose.
- [ ] Match each item to its chart and verify the links in the assembled edition. Check the assumptions, units, orders of growth and proof status for each row.
- [ ] Resolve every gap in chart coverage before release. List outstanding mathematical estimates explicitly in their charts.

## Reference chart

The author supplied this example from §12 of *Primorial Mixing and Discrepancy Tariffs*. Its layout illustrates the required comparison. The families shown are examples. The estimates await [manuscript review](NextVersion/README.md).

![Safe-window chart comparing the window length, density, logarithmic term, minimum budget and discrepancy penalty for thirteen example families.](NextVersion/Discrepancy_blowout_example.png)
