# Primorial Theory · Working agreement

This is the persistent manuscript for the Polytopes project. Work directly in this directory for every Primorial Theory research prompt. Keep the local originals outside the project untouched.

## The unifying question for every version

**From perfect Haar on a complete CRT block, how much micro-Haar does arithmetic force on a specified small volume?** Start with [Maxwell’s demon](Edition/Chapters/Census.md). Assume it has parked all eligible spectra outside the volume. Trace where the missing mass must appear, which layers constrain that same placement and what stronger conclusion their shuttle lemmas justify. Fix the physical origin whenever the problem does.

Use the [versioning guide and layer census](NextVersion/Versioning.md) for all future contributions. Keep the [chapter routes](Edition/Routes.md) current. Lead with twins in the Legendre window. For each adapter define the new volume, eligibility, weights and direction of failure. Keep the universal negentropic formulation an open question. Carry hypotheses through every transfer and account for overlap before combining costs.

Use [FINOGA](Edition/Chapters/Finoga.md) at the opening and across applications. Give the exchangeable law, conserved mass, arithmetic action and measurable defect when a prime is added. Distinguish full-block Haar, the accessible orbit of a progression and a restricted observation on a physical volume. Keep [The Giants](Edition/Chapters/Giants.md) with the opening. In every symmetry argument identify the action, its conserved quantity, what breaks under restriction and what remains invariant. For de Finetti specify which observations are exchangeable under which joint law, and justify passage to infinity separately. Preserve the author’s philosophical comparison with Galois and distinguish it from historical claims of influence.

Discrepancy blowout charts record the quantitative answer. Every version after v0.1 must include a chart for **every problem and conjecture mentioned**, including those carried forward and those introduced in passing. Follow the [chart requirements](CONTRIBUTING.md). Link each problem to its chart, state the assumptions and mark any unknown bound explicitly. Check coverage across the whole edition before release.

## Next edition handoff

For the next edition, start with the [five-manuscript review and integration plan](NextVersion/README.md) and the latest entry in [STATE.md](STATE.md). Review the entire book and all five sources together, correct errors, check affected proofs and reorganise the material by subject and dependency. Plan for at least a full night of sustained study and integration, with further sessions as needed. Leave a precise checkpoint and the next unresolved task for whoever resumes.

Write one self-contained book in a consistent voice. State the best justified result directly, with its hypotheses, proof, limits and scholarly citations. Keep draft comparisons, filenames, descriptions of corrections and revision history out of the reader, including captions, footnotes and appendices. Git records the changes. Keep source mappings and verification notes in the repository's working records.

Use **primorial matrix** for residue cells and **primorial tensor** for cells containing full base-$p$ representations. Integrate the [Euclidian layer](NextVersion/Euclidian_layer.md) with the other named perspectives. Follow the [terminology guide](CONTRIBUTING.md) in figures as well as prose.

## On resuming

When the user says “next”, continue the manuscript with the next approved chapter from STATE.md. Record the work in the same way as an explicit chapter request.

1. Read [STATE.md](STATE.md), the last session entry, the relevant chapter and its approved brief. Inspect the worktree and preserve uncommitted user work.
2. Consult [notation](Foundations/NOTATION.md), the [ledger](THEOREM_LEDGER.md), the [audit](PROOF_AUDIT.md) and the exact source anchors required for the question. Use the mathematical corpus and local reasoning unless the user requests external research. Keep arguments elementary where possible.
3. ARC §12, approved in §13, governs the eight books and 24 prompts. Earlier outlines are historical. The user controls the sequence and scope. Do not generate the final HTML until requested.

## Every research prompt

- Write the mathematics into the appropriate chapter under **Manuscript** before reporting it. Preserve its brief. Handle new questions within that chapter or link them across chapters. Preserve partial results, hypotheses, counterexamples and failed claims with their exact scope.
- Give stable IDs, exact definitions and hypotheses, full proofs when justified, a plain-English explanation, a worked example, a coloured mathematical SVG and a Lean snippet. Record the status of each separately. For an open question, state precisely the argument obtained and the missing hypothesis. Do not promote a flagship target on the strength of the roadmap.
- Update [claims.json](Ledger/claims.json) and [PROOF_AUDIT.md](PROOF_AUDIT.md) using [the record format](Templates/README.md). Extend notation, figures and checks as needed. Keep the initial source IDs distinct from new theorem IDs. Retain the old ID when correcting an error, append a linked revision and check downstream claims.
- Add a numbered entry under Sessions with the prompt, contributions, locators, evidence and any corrections. Update STATE. Preserve all earlier entries, source material and previous verification records.
- Run `python3 -B Tools/project.py refresh` to rebuild derived indexes. Review the diff, then run `python3 -B Tools/project.py check --full`. Record the exact scope of any checks that could not run. Use `python3 -B Tools/project.py trace ID` to inspect dependents.
- Save a local Git checkpoint of project changes only. Stage explicit paths, preserve independent edits and never rewrite earlier history. Do not push. Record the latest checkpoint in the session log by its stable session number.

## File ownership

Author chapter content, claim records, audit notes, foundations, new figures, code, tests, sessions and state directly. Sources are frozen. The extracted Archive, Figures/Source, Lean/Source, Certificates/Source, Sources/assets.tsv, the orientation plate, ROADMAP.md, THEOREM_LEDGER.md and the derived files in Ledger are generated views. Their inputs are the six sources, Tools, Ledger/routes.tsv, Ledger/reading-links.tsv, Ledger/rate-inputs.tsv and Ledger/claims.json. Apply corrections directly in the chapters and document their rationale in the audit. Refresh writes derived files only.

Any future assembly follows [the assembly specification](Foundations/ASSEMBLY.md). Do not use archive assertions, historical proof labels or a compiled example as a substitute for checking the exact manuscript theorem.
