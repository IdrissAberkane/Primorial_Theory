# Primorial Theory · Working agreement

This is the persistent manuscript for the Polytopes project. Work directly in this directory for every Primorial Theory research prompt. Keep the local originals outside the project untouched.

## Core objective for every contribution

Obtain discrepancy blowout charts. Every version after v0.1 must include a chart for **every problem and conjecture mentioned**, including those carried forward and those introduced in passing. Follow the [chart requirements](CONTRIBUTING.md). Link each problem to its chart, state the assumptions and mark any unknown bound explicitly. Check coverage across the whole edition before release.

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

Author chapter content, claim records, audit notes, foundations, new figures, code, tests, sessions and state directly. Sources are frozen. The extracted Archive, Figures/Source, Lean/Source, Certificates/Source, Sources/assets.tsv, the orientation plate, ROADMAP.md, THEOREM_LEDGER.md and the derived files in Ledger are generated views. Their inputs are the six sources, Tools, Ledger/routes.tsv, Ledger/reading-links.tsv, Ledger/rate-inputs.tsv and Ledger/claims.json. Keep corrections to imported material in the audit and chapter files. Refresh writes derived files only.

Any future assembly follows [the assembly specification](Foundations/ASSEMBLY.md). Do not use archive assertions, historical proof labels or a compiled example as a substitute for checking the exact manuscript theorem.
