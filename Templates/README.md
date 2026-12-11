# Manuscript records

Use permanent IDs of the form CH01.LEM001. The first pair identifies the chapter. Kinds are DEF, LEM, THM, COR, PROP, CONJ, EX and OBS. Number within each kind and never recycle IDs. Preserve the prior statement and audit trail if a claim changes.

## Chapter entry

Append a third-level heading beginning with the exact ID under **Manuscript**. Copy this outline as needed.

```markdown
### CH01.LEM001 · Short descriptive title

**Statement and hypotheses.** Include domains, population, multiplicities,
weights, cutoff conventions, uniformity and any limiting regime.

**Dependencies.** Give exact manuscript IDs, source locators and external inputs.

**Proof.** Give the complete argument or label the precise conditional step.
Include endpoints, degenerate cases and the scope of computations.

**In plain English.** Explain what the result controls.

**Worked example.** Show an exact calculation and its interpretation.

**Figure.** Link the local SVG with alt text, then add a mathematical caption.

**Lean.** Link the local snippet and record what it checks and its verification status.
```

## Claim register

[claims.json](../Ledger/claims.json) is a JSON array. Add one object for each independently reviewable result. This example only illustrates the format.

```json
{
  "id": "CH01.LEM001",
  "title": "Short descriptive title",
  "hypotheses": "Exact assumptions or a locator in the chapter",
  "status": "draft",
  "sources": ["GEN.P01", "ARC.S03.07"],
  "uses": [],
  "figures": [],
  "lean": [],
  "lean_status": "none",
  "certificates": [],
  "review": "Dated entry in PROOF_AUDIT.md",
  "supersedes": null
}
```

- **sources** identifies imported statements or discussion headings. **uses** lists direct manuscript dependencies. Always write out any assumptions accepted as inputs, including classical theorems. A source label alone cannot discharge a hypothesis.
- Mathematical status is one of definition, draft, proved, conditional, open, finite, corrected or withdrawn. The proof audit records the reasoning behind each decision.
- Lean status is none, proposed, partial or checked. Keep imported text unchanged. Use project-relative paths for all assets. Put current formal units under Lean/Checked and work in progress under Lean/Drafts. Compiling a sublemma supports partial status for the larger statement.
- Enter the ID in the [audit](../PROOF_AUDIT.md). Record reviewer, date, exact scope, exclusions, evidence, toolchain and downstream effects. A revised result gets a new ID pointing back via supersedes. Mark the prior item corrected or withdrawn, preserve its original text, and review its dependents.
- Each session entry records the research question, contributions to each chapter, changes to earlier results, commands and outcomes. Update [the current state](../STATE.md) and refresh the derived ledger.
