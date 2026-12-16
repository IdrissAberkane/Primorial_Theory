# Single-file assembly specification

Full assembly is deferred until the user requests it. A chapter reading copy can be rendered separately outside the working tree. The editable manuscript and its evidence remain the source of the book.

1. Order the **Manuscript** sections by the [edition index](../Ledger/edition.json). Its first 24 chapters follow the [approved sequence](../Ledger/roadmap.json). Include Book IX, Chapters 25–27, from the [grand roadmap](../GRAND_ROADMAP.md). Check the index against all nine books before release. Exclude working briefs, navigation for editors, unfinished placeholders and session logs. Retain explanatory introductions, shared definitions and an indexed glossary.
2. Reconcile all [source entries](../Ledger/source-results.json) and [discussion sections](../Ledger/discussion.json) against the new claims. For each source entry identify its full treatment or an exact equivalent with a cross-reference. Preserve distinct hypotheses, earlier versions, corrections and source attributions. Check unnumbered intermediate arguments as well as named theorems. VX and PFM Appendix B share material. Keep both locators when consolidating.
3. Resolve stable IDs to anchors, automatic numbering, reverse references and book and theorem indexes. Every result needs exact quantifiers and hypotheses, a complete proof at its stated level of generality, a plain-English explanation, an exact example, an accessible coloured mathematical figure and a Lean verification block with precise status. Preserve conditional deductions, conjectures and counterexamples as such. Explain unresolved claims and identify the assumptions used.
4. Include all needed mathematical notation as native MathML with the TeX source preserved, or a wholly embedded offline equivalent. Embed every SVG with a unique ID prefix and remap internal references. Keep text alternatives and captions. Escape all code. Include the Lean context, toolchain and exact scope of each formal check. Avoid copying source scripts into the output.
5. Produce one file named **Primorial_Theory.html**. Embed all styles, artwork, necessary scripts and fonts or rely on system fonts. Use no runtime imports, CDNs, external fetches, external data files or linked local dependencies. Keep mathematics and proofs readable without JavaScript.
6. Verify all IDs, links and equation references. Test with networking disabled, inspect desktop and small-screen layouts and print output, and reconcile every entry and asset against the delivery inventory. Keep the editable sources and version history intact.

## Edition inputs after prompt 34

The [manifest](../Ledger/edition-manifest.json) hashes the UTF-8 text after each Manuscript heading, including the first newline following the heading line. Preserve that text in reading order. Its counts include the introductions, displayed mathematics and intervening prose. Numbered formula labels are local to the chapter. The [claim table](../Ledger/edition-claims.tsv) records one-based chapter and proof-review positions. Its digest covers each span up to the next numbered heading or end of file. Retain any bridge or conclusion in such a span even when displaying a result separately.

For links, use [direct and reverse inputs](../Ledger/edition-claims.tsv), [forward routes](Edition/forward.tsv), [source findings](../Ledger/source-resolution.tsv) and [assignments](../Ledger/assignment-resolution.tsv). For attachments, use the [file inventory](../Ledger/edition-evidence.tsv) and [verbatim Lean concordance](../Ledger/edition-excerpts.tsv). The excerpt line is the first code line and the unit end is inclusive. A file can serve several results. Count the picture once and link every use. The Graft illustration belongs in the chapter flow. The orientation plate is outside that count.

The [reader’s companion](../Tools/companion.py) is an index and front matter preview. The full edition will take statements, proofs, worked examples and plain-English readings from the chapters. The companion’s short register descriptions cannot replace the mathematical statements.

## Structure and navigation after prompt 35

Use [navigation.tsv](../Ledger/navigation.tsv) as the public fragment register. Preserve its IDs when inserting prose. A stored line identifies a checked source occurrence, never an address. [navigation-links.tsv](../Ledger/navigation-links.tsv) specifies one source and one target per relation. The direction of a proof input is from user to input. Render a reverse link beside the input as well. A return link expresses a reading route. It carries no reverse logical implication.

| Object | Example fragment | Scope |
|---|---|---|
| Book, chapter, opening | book-IX, CH25, intro-CH25 | Edition order and selected opening |
| Transition | bridge-CH24, bridge-CH25 | Connect the closing observation to the counterexample question |
| Result and indexes | CH25.LEM001, item-CH25.LEM001, dep-CH25.LEM001 | One manuscript ID and two routes back to the index entries |
| Display | CH25-eq-4c | Local tag, visible label outside MathML, original source retained |
| Illustration | fig-25.1a | One drawing, every associated result |
| Formal check | lean-CH25.LEM001-3, unit-ThirtyPlaces | Stable excerpt number within the result and supporting unit |
| Definitions and notation | def-haarness, sym-hurwitz | Term with related results, or a named group of symbols |

Maintain existing within-result excerpt numbers when adding material. Keep the 51 earlier section names as aliases. The [selector](../Tools/navigation_openings.py) takes only representative passages for this preview. In the full edition include the entire opening and all explanatory bridges in their original places. The preview also links short headings between results. Those links cannot replace any intervening prose. Strip editorial citations without dropping nearby mathematics, especially the criterion before the planning link in Chapter 26.

The [atlas](../Tools/navigation_reader.py) embeds each drawing as a separately scoped local SVG image with a unique prefix and rewritten accessibility references. The [plate check](../Tools/navigation_plates.py) compares each decoded drawing to its original. The [equation adapter](../Tools/navigation_equations.py) handles numbered displays. The [independent reader test](../Tools/test_navigation.py) checks routes, annotated displays, drawings and displayed Lean lines from the saved copy. Search is optional. [The lookup test](../Tools/test_lookup.cjs) uses a local event model. Actual browser, mobile, keyboard, offline and print testing of the release belong to the reader pass.
