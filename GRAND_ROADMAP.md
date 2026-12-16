# Primorial Theory · Grand roadmap for the single-file edition

14 December 2026 · Session 029 · Baseline `472a0ad` · [Current state](STATE.md) · [Assembly specification](Foundations/ASSEMBLY.md)

**16 December 2026 · Current position.** Prompts 01–38 are complete. [Session 064.2](Sessions/064.2.md) inserted the [foreword and frontispiece](Foundations/FOREWORD.md) as 35a. [Session 065](Sessions/065.md) tested the mathematics. [Session 066](Sessions/066.md) tested complete proofs, shared figures and scoped Lean evidence. [Session 066.1](Sessions/066.1.md) made the connection between Euclid, rotations, parking tariffs and description length explicit. [Session 067](Sessions/067.md) assembled all nine books into one offline HTML file. [Session 068](Sessions/068.md) records the reader tests and v0.1 release for steps 39 and 40, including the limits of the print checks. Sections 01–04 record the original audit as of 14 December.

## 01 · The decision

**The original manuscript runs through Chapter 24. Three chapters still need to be written.** The recent work on de Finetti, Maxwell’s demon, Gödel, the Mersenne transform and Chinese overshoot already belongs to Chapter 23. The arithmetic costs of counterexamples, Robin’s criterion and Primorial Logic survive as preparations for Chapters 25–27. An export today would lose all three.

**Plan for 40 more prompts.** This estimate starts after this audit. Allow up to eight additional prompts for proof repairs, dense instalments or rendering problems. Each prompt has a defined deliverable. A repair can take a second turn under the same number. No estimate includes solving an open conjecture or formalizing the entire manuscript in Lean.

| Prompts | Work | Condition for advancing |
|---|---|---|
| 01–14 | Write the continuation | Three complete chapters, including proofs, illustrations and checked examples. |
| 15–16 | Restore source coverage | Each source entry has a destination, correction or specific review task. |
| 17–32 | Recheck Books I–VIII | Each result has a written review of its scope, proof and dependencies. |
| 33–34 | Reconcile all nine books | The claims, examples, illustrations and formal evidence agree across books. |
| 35–40 | Build and test the edition | One offline file passes content, rendering and navigation tests. |

### The shape of the book

Keep the approved eight books and their 24 chapters intact. I propose **Book IX · Arithmetic volumes, counterexamples and truth** for the three continuations. Chapter 24 will close the original synthesis. A short bridge will introduce the change from bounding an observation to measuring the arithmetic cost of an answer.

**`next` starts prompt 01.** It opens Chapter 25 with one translated interval and two forbidden residues. The later stages use the chapter files and their evidence directly. They never require pasting the whole book back into the conversation.

> This is a structural audit with selected mathematical checks. A written proof, a finite calculation and a Lean theorem each carry their own scope. The audit found gaps and does not certify every mathematical argument.

## 02 · What is already on the page

The eight books contain **760 records**. There are 246 theorems, 173 lemmas, 172 propositions, 165 corollaries, two examples and two open conjectures. All 758 entries marked proved have proof text. Both conjectures have an evidence and limits section. All 760 have a worked example and a plain-English explanation.

| Book | Chapters | Records | Subject |
|---|---|---|---|
| I | 1–3 | 40 | Universal geometry, the divisor hypercube and arithmetic potential |
| II | 4–6 | 64 | Orientation, the Chinese Central Theorem and the Double Hypercube |
| III | 7–9 | 107 | Baker correspondence, Pascal–Muhammad and Fibonacci–Muhammad |
| IV | 10–12 | 98 | Arithmodynamics, transformations and path integrals |
| V | 13–15 | 96 | Noether, Gauss–Green, irreversibility and mixing |
| VI | 16–19 | 128 | Arithmetic volumes, boundary, integrated CCT and cooperation |
| VII | 20–22 | 96 | The Legendre window, short windows and taboo spectra |
| VIII | 23–24 | 131 | The master theorem, applications and limits |

### Where the recent extensions landed

[Chapter 23](Chapters/CH23.md) has **97 records in sixteen parts**. A–H build the master theorem. I treats de Finetti. J–K develop entropy and optimal stirring. L treats Maxwell’s demon. M gives the Gödel diagonal. N introduces the Mersenne transport. O combines the mechanisms. P develops Chinese overshoot, Peano summation and logarithmic normalization through (194). Expand the chapter navigation through P.

The original Noether, Gauss–Green and cooperation arguments are in Chapters 13, 14 and 19. The pointwise CCT is in Chapter 5 and the integrated version is in Chapter 18. The general ACV and mixed-radix arguments also run through Books III–V. Retain these proofs and use precise links when the synthesis invokes them.

> The five records [026](Sessions/026.md), [026.1](Sessions/026.1.md), [027](Sessions/027.md), [028](Sessions/028.md) and [028.1](Sessions/028.1.md) are the writing inputs for Book IX. None of their proposed claims has a chapter ID yet.

## 03 · Which arguments need recovery?

The six original inputs have 160 numbered results and 84 discussion headings. The briefs route all 160. The new claims directly cite 156 and 68 respectively. Of 622 assignments of a source result to a chapter, 549 have a citation in that chapter. The other 73 may include consolidation elsewhere. A citation by itself cannot show that the full original statement survived.

| Source | Finding | Check before publication |
|---|---|---|
| DIA.L09 | No direct citation | Match the physical S and G identities and the polar pincer against Chapters 7 and 9. Check uses by L10 and L22. |
| DIA.L12 | No direct citation | Recover the mirror involution and the cost of the phase change with its legal domain. |
| DIA.L23 | No direct citation | Verify the partition of the positive odds into mirror families and isolate the root exception. |
| DIA.L24 | No direct citation | Recover the binary cylinders for mirror histories and prove their binomial multiplicities. |
| DIA.L10 | Cited in CH02.PROP002 | Locate or supply simultaneous survival for the two paths at every depth, including the alternating digit strings. A single pair is insufficient. |
| DIA.L31 | Cited in CH24.PROP007 | Recover the physical two-rail example at exponent $3/2$. Check the partition before applying CH15.COR001. |

For L10 the resolution to match is $t=(3^d-3)/2+j\,3^d$ for the paired paths $CA^{d-1}$ and $A^d$. For L31 the single-ray fraction at $\rho=1/8$ is $(1-\rho)/(1-\rho^3)=448/511$. Extending it to the paired population depends on the initial phases and disjointness. These are concrete tests of equivalence.

### How to close a source entry

Record the source locator, exact domain, conclusion, proof destination, differences and verdict. Permit a full proof, a proved equivalent, an explicit correction or an explained historical entry. Account for unnumbered arguments and all 16 discussion headings without a direct citation. Preserve both locators when VX and PFM Appendix B overlap. Keep the 366 source dependencies separate from the manuscript’s 2,466 declared uses.

> Do not add a bare citation to turn an unresolved entry into a completed one. If the old assertion is false, print the correction and its effect on later results.

## 04 · What the proofs actually settle

### Three distinctions to keep visible

**Local and joint Haar.** Take $L$ consecutive integers, $1\le L\le P$, and observe their complete CRT vectors modulo a primorial $P$. They occupy $L$ different addresses. Their uniform law has total variation distance $1-L/P$ from joint Haar. The excess on those addresses is $L(1/L-1/P)$. Even perfect balance on many individual observations cannot erase this joint obstruction.

**A translated experiment and a prescribed integer.** A bound on the share of starts producing a void is a result about starts. Excluding the special start zero requires an arithmetic argument. An observer must specify its coordinates, volume, reference law and event before a claim about mixing or negentropy can be tested.

**A transported target and a factor search.** The pointwise CCT rate $O(n^{-1/24})$ in Chapter 5 applies to specified relative rows. CH23.THM041 gives a Mersenne half-law after the stated centering, further Peano sum and terminal normalization. Part P leaves accumulated transfer to conditioned factor-search or survivor laws open. A strong divisibility identity alone does not give the Mersenne residue transport.

### Keep the original open inventory intact

[Chapter 24](Chapters/CH24.md#inventory) names CH24.CONJ001 on polynomial stability below the first invisible size and CH24.CONJ002 on exponential decay of late Hurwitz mass. Four conditional applications overlap this frontier.

| Equation | Extra premise | Consequence at the stated scope |
|---|---|---|
| (52) | Infinitely many successful tests while mass is outstanding | Geometric loss on a subsequence and full reach |
| (56) | Limiting A share at $9/8$ at least the ambient share | Equivalent to full reach |
| (60) | Vanishing root reading at one fixed $s>1$ | Full reach and embedding by prefix |
| (64) | Uniform logarithmic first-hit bound on reached odds | Exponential convergence to the reached law |

> The last row allows missing odds. A small colour discrepancy cannot decide the sign in (56). Keep this distinction in the abstract, chapter conclusions, formal checks and final index of open questions.

## 05 · Prompts 01–06 · Arithmetic volumes

**Chapter 25 · Arithmetic volumes and the cost of a counterexample.** Use [026](Sessions/026.md) with the corrections in [026.1](Sessions/026.1.md). Each application must name its quantifier, arithmetic volume, actual observation, reference law, failure event, proven bound and dependencies.

**01 · One window and twin primes.** Extend the chapter registry without changing the historical briefs. Give the two taboo residues, treating the coincidence at 2. Compare one site with a full translated interval. Derive the signed deficit and the bit cost of a void. Prove the second-moment route first. Test the stronger exponential estimate with explicit tolerances in CH22.LEM004 and a separate treatment of small lengths.

**02 · Goldbach, Sophie Germain and Polignac.** Restore the small-prime edges of the Goldbach core and allow the midpoint pair. Distinguish a single failure, infinitely many failures and a final success. Count collisions of the two Sophie Germain forms. For a prescribed consecutive even gap, force all interior composites by CRT and check endpoint admissibility. Work $73+2310t$ for gap six.

**03 · Landau and polynomial primes.** Link twins and Goldbach, then distinguish $(p,p^2]$ from $(m^2,(m+1)^2)$. Give the integer counts and their different scales. Treat $m^2+1$ and general polynomial values with positive leading coefficient, irreducibility and no fixed prime divisor. Account for small prime values and justify each root-density input.

**04 · Prime Sierpiński coefficients, Proth and Pierpont.** Use prime $271129$ and its period-24 cover. Retire the composite example as the answer to this question. Check that the selected divisors are proper. Compare exponent periods, triangular rows and logarithmic regions. Prove or qualify the correlation estimate for the Pierpont experiment.

**05 · Egyptian fractions and three cubes.** First prove the divisor-mirror criterion in both directions for $4/n$ and $5/n$. Include $4/73$ and $5/61$. Separate one row from joint failures. Then treat signed cubes, the exclusions $\pm4$ modulo 9, and $N=3b$ for a barycentre. Prove the exponential sum and translated intersection bounds for one prescribed resolution per height shell.

**06 · Mersenne, Fibonacci and other strong divisibility sequences.** Separate the exponent, trial, cofactor and target volumes. Count the $2pk+1$ trials through the square root with the exact floor, then the two Fibonacci signs. Compare indices 11 and 13. Prove the joint bound for distinct witnesses under one common shift. Test the general claim against $U_n=n$ and $U_n=n^2$.

> Close with a table showing exactly which prices can accumulate. Use conditional costs or a proved joint bound whenever observations share data.

## 06 · Prompts 07–14 · From Robin to logic

### Chapter 26 · Riemann, Robin and the layers of a primorial

**07 · Sections I–III.** Start from Robin’s threshold $n>5040$. Normalize the score as $F(n)=\log(\sigma(n)/n)-\log\log\log n$. Use $\log(p\#)=\theta(p)\sim p$. Prove the exchange inequalities, the nested primorial form and the projective Haar law of the digit trains. Separate the precise factorial examples from the general structure.

**08 · Sections IV–V.** Prove the fixed half-window identity, including its endpoint and hypotheses. Supply the coupling to the Dickman limit. Exhibit the distinction between convergence to $e^{-\gamma}/2$ and the strict side required by Robin.

**09 · Sections VI–VII.** Prove finite optimization at fixed largest prime and both bounds for the optimum. Exclude bounded second-layer cutoffs and then cutoffs $o(\sqrt p)$ before using a uniform error. Distinguish a finite candidate list from a certified comparison of close real numbers.

**10 · Sections VIII–IX.** Reassemble the signed gap $C_p-E_p$, check the exceptional initial range and the Nicolas inputs in [027](Sessions/027.md). Flag any implication assuming RH. The target is a precise reformulation with a visible open sign.

### Chapter 27 · The Primorial Conjecture and Primorial Logic

**11 · Sections I–II.** Define the two costs $-\log_2 U(A)$ and $-\log_2 U(A^c)$ including impossible answers. Prove the conditional relative entropy identity. Specify the trial law before the answer is known.

**12 · Sections III–VI.** Construct both prime readings on the same integer. Prove the support and continuity claims, test the exact modulus, and derive the Robin specialization with its original hypotheses.

**13 · Sections VII–IX.** Check quantifier order, countable coding and recoding costs in [028](Sessions/028.md). If a $c$-bit bound is required uniformly over $r$ independent repetitions, then $r\lvert\log_2(u'/u)\rvert\le c$ forces equal positive masses. Decide explicitly between that invariance and a bound per trial.

**14 · Sections X–XIII.** Finish [Primorial Logic](Sessions/028.1.md) with the filtration $7/15\to1/5\to1$. Prove conditional averaging. Separate mass one from every continuation and compare certificate costs at equal support. State the comparison with Woodin as a research analogy about stability under extension.

> The construction for countable tests has a defined scope. An intrinsic measure for every logical question remains the Primorial Conjecture. Continuous support alone supplies no general decision procedure.

## 07 · Prompts 15–24 · Source recovery and Books I–V

**15 · Physical mirror arguments.** Reconstruct the DIA.L09, L10, L12, L23, L24 and L31 chain in section 03. Check legality, normalization and exceptions in that order. Place each missing proof at its first natural use. Trace L22 and the colour-mass consequences after the repair.

**16 · Full source register.** Give every numbered record and discussion section a provisional disposition. Review the 73 assignment differences and unnumbered derivations. Index source-only figures, computational material and diagrams whose content is carried by prose. Queue precise proof obligations for the book passes. Resolve every such obligation before signing off its book.

### The standard for a proof pass

Read the statement against the proof, line by line. Check base cases, endpoint conventions, exceptional primes, multiplicity, uniformity of constants, limiting order and the actual dependencies. Recompute examples. Preserve stable IDs. Record corrections and trace downstream uses. If a necessary estimate fails, weaken the statement transparently or mark the precise premise open.

| Prompt | Coverage | Particular test |
|---|---|---|
| 17 | I · Chapters 1–3 | Reconstruct the CRT inverse and refinement laws. Check fibre sizes, mirror parameters and the distinct energy normalizations. Supply the 15 missing Lean excerpts. |
| 18 | II · Chapters 4–6 | Separate the pointwise CCT, angular estimates and integrated bounds. Audit cutoffs at prime squares and resolve the Chapter 6 forward use. |
| 19 | III · Chapters 7–8 | Verify Baker decoding, legal addresses, multiplicities and mixed-radix transport. Recheck the lower summation condition of Chapter 8 (25). |
| 20 | III · Chapter 9 | Check generating functions, roots, oscillation, finite certificates and rate hypotheses. Reconcile all four forward uses from Chapter 8. |
| 21 | IV · Chapters 10–11 | Recheck normalization, conserved quantities, entropy and the observations held fixed during each transformation. |
| 22 | IV · Chapter 12 | Derive the path sums and extremal comparisons. Separate identities, inequalities and physical interpretations. |
| 23 | V · Chapters 13–14 | Identify the symmetry, invariant and boundary data. Check orientations, flux signs and the finite Gauss–Green identities. |
| 24 | V · Chapter 15 | Check the Hurwitz exponent, normalization, tail and root terms. Reproduce the colour bound and connect it to the physical mirror calculation. |

> Drafting the continuation first lets the reviewer see each new use of an earlier result. Where the application needs a stronger hypothesis, trace the effect in both directions.

## 08 · Prompts 25–34 · The synthesis and its limits

| Prompt | Coverage | Particular test |
|---|---|---|
| 25 | VI · Chapter 16 | Check each volume, its counting law, image measure, conditioning and support. Validate degenerate dimensions. |
| 26 | VI · Chapter 17 | Recount boundary terms and corners at several scales. Check which estimates are uniform as resolution grows. |
| 27 | VI · Chapters 18–19 | Verify CCT integration and the cooperation of symmetries. Check intersections and conditional information before adding costs. |
| 28 | VII · Chapters 20–21 | Check window lengths, support bounds and uniformity for short intervals and progressions. Index the analytic inputs. |
| 29 | VII · Chapter 22 | Recheck taboo collisions, variance, the Dickman limit and sieve tolerances used by Chapters 25 and 26. |
| 30 | VIII · Chapter 23 A–H | Trace every hypothesis of the master theorem back to a proved estimate. Test what happens outside its resolution range. |
| 31 | VIII · Chapter 23 I–P | Check exchangeability and the de Finetti reading, coding costs, divisor overlap, Mersenne covariance, overshoot and all normalizations. |
| 32 | VIII · Chapter 24 | Reproduce the exact limits and counterexamples. Review the two conjectures and four conditional applications with their precise logical direction. |
| 33 | IX · Chapters 25–27 | Independently rederive the most delicate new bounds and examples. Trace the sign of Robin’s gap and the logical limits back to the original equations. |
| 34 | All books | Reconcile every source disposition, theorem, figure, excerpt and computation. Standardize notation, glossary, front matter and the index of open questions. |

### Checks that span books

There are five declared forward dependencies. CH06.PROP003 uses CH06.THM003. CH08.THM015 uses CH09.THM011. CH08.THM016 uses CH09.THM008, CH09.PROP002 and CH09.THM012. Move the needed lemma forward or provide an explicit link and return path. Check implicit uses as well, including CH09.LEM007 inside CH15.THM005.

**Prior results.** Index classical inputs with exact formulations and citations. Examples include the prime number theorem in CH05.PROP003, the Lévy and Mertens inputs in Chapter 20, and the progression theorem in CH20.THM008. Give full proofs of the manuscript’s own deductions. State precisely which classical results are invoked and where their hypotheses enter.

> At 34 each result must have a definite status and a complete argument at that scope. An open problem can appear in the edition. An unstated premise in a proof cannot.

## 09 · Prompts 35–40 · One offline HTML

**35 · Structure and navigation.** Build from an ordered edition manifest and the Manuscript sections only. Retain the introductions and bridge to Book IX. Exclude briefs, session logs, private working notes and raw source scripts. Give books, chapters, results, figures, equations and formal checks stable anchors. Generate contents, definitions, theorem and dependency indexes with return links.

**35a · Before Euclid added one.** [The grand foreword](Foundations/FOREWORD.md) introduces noematics through Euclid’s neighbouring integers. Read the full tensor before its units projection. Use the same strip of 30,030 integers to show thirteen old periods and one new period, conservation and entropy growth. Carry this example through the four perspectives, the costs of arithmetic obstructions and the question of finite certainty. Close on integral tightness and the responsibility to revise a living edition. Keep the existing abstract, opening wheel problem and nine books intact. [Reading copy and checks](Sessions/064.2.md).

| Stage | Foreword integration |
|---|---|
| 36 | Test the digit expansion, units projection, two mirrors, entropy increment and Robin inequality alongside the chapter pilot. |
| 37 | Check both plates against the numbers and link the foreword to its chapter arguments. Keep two front figures separate from chapter counts. |
| 38 | On the author’s assembly instruction, put the foreword between title and abstract. Include the small wheel problem and contents. Embed the two figures and optional controls in the same file. |
| 39 | Test static and interactive readings, the narrow layout, keyboard access, block boundary, colour contrast and print view. |
| 40 | Compare the release with the source, record its digest and [edition history](CHANGELOG.md), then tag the verified v.0.1. |

**36 · Mathematics pilot.** Test selected passages from Chapters 1, 8, 11, 19, 23 and 27. Preserve original TeX in native MathML annotations. Keep equation labels outside converted formulas and namespace them by chapter. Validate the special tags 66a and 67a in Chapter 11 and the two silent display errors described below.

**37 · Proofs, colour and Lean.** Build one complete reader-facing result with its exact hypotheses, proof, example, plain-English account, linked plate and scoped Lean evidence. Test a shared figure, a conditional result and an open conjecture. Apply the same rules to every recorded entry. Embed fonts where needed or use system fonts.

**38 · Full assembly.** Generate a release candidate outside the working manuscript tree. Reconcile text, displays, figures, tables, code, theorem counts and all links against the final source inventory. Check for duplicate IDs, broken return paths, stray file references and omitted proofs. Fail the build on any mismatch.

**39 · Reader tests.** Disconnect the network and open the file from disk. Test desktop, narrow mobile and print layouts, keyboard navigation, contrast, long formulas, figure labels and page breaks. Disable JavaScript and read proofs and mathematics again. Inspect front, middle, transitions between books and final pages.

**40 · Correct, rebuild and deliver.** Fix the defects, repeat the complete verification, and recompare the release with the source inventory. Record the version, digest, checks and any stated limitations. Deliver **one file named `Primorial_Theory.html`** with no external runtime dependencies.

### A rendering test that matters mathematically

The baseline contains 31,001 inline formulas and 2,144 displays. An isolated conversion produced 212 raw TeX fallbacks. Five format adaptations removed them. In Chapter 8 (25), a bracketed inner sum was parsed as line spacing. A separate fix restored both summation signs. The Chapter 19 ratio at line 880 needs a delimiter fix before Markdown parsing. All 1,499 tags need visible labels.

> The probe passed all 33,145 adapted expressions for XML, annotation and selected operator checks. This test does not establish mathematical fidelity. Compare the rendered result with the original, including subscripts, cases, fractions and limits.

## 10 · Evidence to carry into the edition

### Formal checks

The full project check passed on the 24-chapter baseline, including **229 checked Lean files** under Lean 4.36.0. All 760 records classify formal coverage as partial. There are 746 verbatim excerpts in 745 entries. CH03.THM005 has two. Both conjectures have auxiliary checks only. The 150 imported Lean texts are separate historical material.

**Fifteen excerpts to supply.** In Chapter 1 cover LEM001–004, PROP001–002, COR001 and THM004. In Chapter 2 cover LEM001–003, COR001, THM003–004 and PROP001. Each already points to a file. For each excerpt name the checked declaration, assumptions, exact conclusion, version and dependency report.

**Five dependency reports to inspect.** CH08.THM006, CH08.PROP004, CH09.THM002, CH09.COR001 and CH09.COR004 lack a direct axiom print for the displayed declaration in the matching file. For example, the rational bracket at CH09.THM002 checks a particular instance. Its scope must be visible beside the real-root argument.

### Figures and calculations

There are 423 assigned plates, 320 shared between results, and 424 image placements including the fork in Chapter 7. A further CRT orientation image belongs to the introduction. Keep captions, text alternatives and an explicit path from every result to its own illustration. Inspect CH07.COR001, CH11.PROP006 and CH13.PROP003 where proximity can misidentify the assigned plate.

The ledger links 208 distinct calculation files. The separate Chapter 9 C11 census reproduced the depth-19 triple $211{,}553{,}190$, $211{,}539{,}628$, $211{,}546{,}112$. Five preparation checks and both draft Lean blocks also passed separately. Two Chapter 27 session SVGs and the recovered working drawings for Chapters 25–27 are starting material. Each new claim needs an appropriate illustration and an explicit account of its formal coverage.

### How to resume

Run [publication_audit.py](Tools/publication_audit.py) from the project with `--claims` or `--sources` for the two review tables. Run [math_probe.py](Tools/math_probe.py) with `--tsv`, then with `--tsv --adapt`, to locate conversion defects. These tools read the current files. Only the probe requires Pandoc, tested at version 3.5. Recount after each addition and compare the final output to the updated records.

> Preserve the original eight-book registry. Use a separate edition list for the continuation because current checks require exactly 24 chapter files and prohibit generated HTML in the working tree. Record the last completed prompt, evidence and next action after each session.
