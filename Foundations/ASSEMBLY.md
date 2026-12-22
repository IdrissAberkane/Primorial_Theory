# Single-file assembly specification

The author authorized the full build in [session 067](../Sessions/067.md). Generate the single reading file outside the working tree. The editable manuscript and its evidence remain the source of the book.

1. Order the **Manuscript** sections by the [edition index](../Ledger/edition.json). Its first 24 chapters follow the [approved sequence](../Ledger/roadmap.json). Include Book IX, Chapters 25–27, from the [grand roadmap](../GRAND_ROADMAP.md). Check the index against all nine books before release. Exclude working briefs, navigation for editors, unfinished placeholders and session logs. Retain explanatory introductions, shared definitions and an indexed glossary.
2. Reconcile all [source entries](../Ledger/source-results.json) and [discussion sections](../Ledger/discussion.json) against the new claims. For each source entry identify its full treatment or an exact equivalent with a cross-reference. Preserve distinct hypotheses, earlier versions, corrections and source attributions. Check unnumbered intermediate arguments as well as named theorems. VX and PFM Appendix B share material. Keep both locators when consolidating.
3. Resolve stable IDs to anchors, automatic numbering, reverse references and book and theorem indexes. Every result needs exact quantifiers and hypotheses, a complete proof at its stated level of generality, a plain-English explanation, an exact example, an accessible coloured mathematical figure and a Lean verification block with precise status. Preserve conditional deductions, conjectures and counterexamples as such. Explain unresolved claims and identify the assumptions used.
4. Include all needed mathematical notation as native MathML with the TeX source preserved, or a wholly embedded offline equivalent. Embed every SVG with a unique ID prefix and remap internal references. Keep text alternatives and captions. Escape all code. Include the Lean context, toolchain and exact scope of each formal check. Avoid copying source scripts into the output.
5. Produce one file named **Primorial_Theory.html**. Embed all styles, artwork, necessary scripts and fonts or rely on system fonts. Use no runtime imports, CDNs, external fetches, external data files or linked local dependencies. Keep mathematics and proofs readable without JavaScript.
6. Verify all IDs, links and equation references. Test with networking disabled, inspect desktop and small-screen layouts and print output, and reconcile every entry and asset against the delivery inventory. Keep the editable sources and version history intact.

## Editorial review of the complete book

For all future editions, assemble a self-contained mathematical work with a consistent voice, notation and order of exposition. Apply the [integration plan](../NextVersion/README.md). Preserve earlier versions in Git and keep the source comparison and correction records in the repository. Publish the reconciled statements and proofs directly, with scholarly citations and explicit mathematical qualifications.

Use [the versioning guide](../NextVersion/Versioning.md) throughout. The opening must make the passage from perfect Haar to micro-Haar explicit. State what the demon would have to achieve on the physical volume, then show how the layer census and shuttle lemmas narrow its possibilities. Check the [chapter routes](../Edition/Routes.md) for a concrete connection to this argument and an accurately scoped chart in every numbered chapter.

Before release, read the assembled text, including front matter, tables, figure captions, footnotes, indexes and appendices. Remove explanations of version changes, comparisons with earlier LaTeX or PDF drafts, editorial annotations and links to working copies. Check that the argument is understandable without access to any draft.

## Discrepancy blowout charts in every version after v0.1

Include a discrepancy blowout chart for every problem and conjecture mentioned in the edition. Apply the [contributor checklist](../CONTRIBUTING.md) to the complete text. Verify that every problem links to its chart in the offline book, every chart identifies its supporting argument or open step, and every row is readable on screen and in print. Record any missing chart as a release blocker.

## Title, foreword and living edition

Show the title and existing subtitle once. Use a release number only for the corresponding release. In the [working edition](../Edition/README.md), open with [Maxwell’s demon and the twin wheel](../Edition/Chapters/Census.md), [The Giants](../Edition/Chapters/Giants.md) and the [first chart](../Edition/Chapters/Blowout.md). Follow with [Before Euclid added one](FOREWORD.md), then the [abstract, wheel problem and reading guide](FRONT_MATTER.md), the contents and the nine books. Keep the complete chart atlas at the back with direct links from the title and the arguments. The closing words of the foreword lead into the first worked problem. Preserve the essay’s first person. Keep noematics and integral tightness in the author’s voice, outside the numbered proofs.

Use [fragment()](../Tools/foreword_reader.py) once in the edition. Reserve the identifiers foreword, fig-F.1, fig-F.2 and fw- for this material. Inline the article styles from [the stylesheet](../Tools/foreword.css) and the [optional inspector](../Tools/primorial_tensor.js) once. Omit the preview wrapper and mastheads. Keep the two front figures in the assembly inventory, with the three SVG panels, their accessible tables and mathematical captions. The static page must already contain the midpoint data. Use the [arithmetic checks](../Tools/test_foreword.py) and [control tests](../Tools/test_foreword.cjs) on its isolated build. Carry their invariants into the complete reader tests.

The contents should point to the foreword. Give the reader paths back to the opening plates from Chapters 1 and 10 and to the final example from Chapter 27. Bind the section links below to existing result anchors, with return routes. These are reading links only.

| Section | Destination in the manuscript |
|---|---|
| fw-tensor | CH01.LEM001, CH01.THM001 |
| fw-principles | CH10.THM001, CH10.THM002 |
| fw-perspectives | CH02.THM001, CH23.LEM013, CH23.THM019, CH23.COR015, CH23.LEM014, CH13.THM001, CH23.LEM009 |
| fw-volumes | CH08.THM001, CH25.LEM001, CH25.COR001, CH25.COR002, CH25.THM004, CH26.THM005 |
| fw-logic | CH27.PROP009, CH27.THM017 |

Preserve the [edition history](../CHANGELOG.md) with the sources. The edition file displays the release number. Git history, internal checks and private working records stay out of the reader.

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

## Mathematics after prompt 36

Apply [edition_math.prepare](../Tools/edition_math.py) to the manuscript before processing prose markup. Protect the complete tokens, including those inside emphasis, tables and captions. Keep fenced code opaque. Display annotations retain the edition’s original TeX and tag, trimming only outer layout whitespace. Inline annotations retain the exact content between the delimiters, including the initial space in Chapter 19. The [numbered display pass](../Tools/navigation_equations.py) supplies the external labels. Render one visible label next to the display using its chapter-qualified anchor. Preserve alphabetical suffixes exactly.

Use [reviewed line breaks](../Tools/math_breaks.py) for the pilot cases. The check compares visible math trees while ignoring the spacing and row wrappers introduced for layout. Test a new break rule on its intended formula and check the scope of each delimiter, index, fraction and limit. Keep punctuation with adjacent inline math. Use a local scroll area for any formula too wide for the available measure. The [selection renderer](../Tools/math_reader.py) only parses its chosen passages. Full assembly needs the complete prose, proof, image, table and code inventory. The selection’s title, extra reading notes and residue strip belong to the reading copy.

[The saved-page checks](../Tools/test_math_reader.py) cover historical expressions from session-029, current visible forms, matching source annotations, link destinations and offline operation. [The optional Mac test](../Tools/verify_math_view.swift) renders this particular pilot in an in-memory WebKit view. Its formula and link counts are specific to this selection. Use the complete release inventory for the final file and repeat visual and keyboard checks at reader stage.

## Proofs, colour and Lean after prompt 37

The [record reader](../Tools/proof_records.py) checks the source span, status, dependency links, locations and excerpt bytes before rendering. Keep the uncut chapter introduction and every bridge paragraph. Resolve each named section at its marked source line. A shared proof or example line can carry more than one anchor. Show the status in words as well as colour. Use the premise rows in [the question register](Edition/questions.tsv) to explain implications whose hypotheses are open. Give an open claim a separate link to the proved scope.

Use each registered chapter drawing once, with its caption, alternative text and return links to all the results using it. Preserve the supplementary Chapter 7 plate. Keep the two foreword figures separate. The [reader](../Tools/proof_reader.py) reads the nineteen routes above and adds four direct links from the figures, each with a return. Its extra cover experiment, selected introductions, cut points, short accounts of outside references and reduced set of destinations are specific to the selection. The full edition must use its own complete route register, source attributions and text, including references outside the pilot.

The ordinal of a Lean excerpt belongs to its result. Retain every occurrence, even when two excerpts have the same digest or one excerpt contains several declarations. Provide the checked context, file and line interval. The [39 scope descriptions](Edition/pilot-scope.tsv) apply only to their named checks. Use the actual declaration, local Lean account and its hypotheses for other excerpts. Retain the two additional checked contexts that have no quoted block. Keep proof status independent of compilation status.

[Session 066](../Sessions/066.md) describes the structural and visual checks. Scope text wrapping to the reading sections. Applying aggressive word breaks to the vertically labelled foreword band widened the page at 320 pixels. The corrected layout keeps overflow local to long equations, code, tables and enlarged illustrations.

[Session 066.1](../Sessions/066.1.md) adds the worked table under **What can Maxwell’s demon move?** Preserve the table at fw-parking, with the six selected sites in each of the rotations beginning at 0, 7 and 28. It uses native radio buttons and remains usable without scripts. Keep its three views as one worked example, separate from the numbered plates. The [nineteen connections](../Tools/proof_reader.py) include the tariff for lost symmetry, the lift price and the public-answer restriction. In the complete edition keep the introductions to Chapter 23 L and M and the Kolmogorov argument following (124a).

## Complete candidate after prompt 38

[The builder](../Tools/edition_reader.py) stages a file beside its destination and replaces it only after the [structure and evidence](../Tools/test_edition.py), [text and mathematics](../Tools/test_edition_content.py) and [opening plates](../Tools/test_foreword.py) pass. The draft option is for inspection and repeatability checks. See [the build record](../Sessions/067.md) for the commands. Source markers identify full reading spans, including all material between numbered results. The only changes to prose in these spans are listed in [the editorial adapter](../Tools/edition_prose.py). The chapter text, digest and source line numbers are unchanged.

The two embedded scripts are the tensor inspector and the local title and formula lookup. Keep all proof text, index entries and code in the static page. The full book records the origin of each registered link and checks it against the surrounding element. Keep section aliases, chapter-local equation tags, foreword return routes, duplicate source locators and their reciprocal result links. Test distant jumps with the entire document present. Deferring layout of articles interfered with WebKit captures of distant proofs during assembly.
