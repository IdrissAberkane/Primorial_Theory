# Primorial Theory

**Coprime arithmetics, hereditary symmetries and the quantitative Haarness of arithmetic volumes**

By **Idriss J. Aberkane, Ph.D** · v0.2 · 22 December 2026

**[Download the book (HTML)](https://github.com/IdrissAberkane/Primorial_Theory/releases/download/v0.2/Primorial_Theory.html)** · **[Download all three readers (ZIP)](https://github.com/IdrissAberkane/Primorial_Theory/releases/download/v0.2/Primorial_Theory-v0.2.zip)** · [Release notes and source](https://github.com/IdrissAberkane/Primorial_Theory/releases/tag/v0.2)

Open `Primorial_Theory.html` in a current browser to read all nine books offline. For a shorter introduction or a guide to the proofs, extract the ZIP and open `FINOGA.html` or `Ranking.html`. Keep the three HTML files together so their links work. The ZIP includes [checksums for all three files](#delivery).

**How much of a whole period can you see in a small piece of it?** Write down the remainders of an integer on division by 2, 3, 5 and 7. These four numbers form its address, or *spectrum*. In any 210 consecutive integers every possible address occurs exactly once. Choose an integer uniformly from that block and every address has probability $1/210$. This perfect balance is **Haar measure** on the finite product.

Now fix a shorter interval, an arithmetic progression or a region with a boundary. Which addresses count as eligible depends on the question. Suppose Maxwell’s demon has parked every eligible address outside the region. Primorial Theory asks what that loss would force us to observe, and whether the arithmetic permits it.

## FINOGA · de Finetti, Noether and Galois

**Try it with twins.** A start $n$ passes a prime test if neither $n$ nor $n+2$ is divisible by that prime. Of the eighteen starts from 72 through 89, just 77 and 89 pass the tests at 2, 3 and 5. Their pair centres are 78 and 90. Modulo 7 those centres are $1$ and $-1$. The mirror about zero is perfect. Seven strikes both pairs, one at 77 and the other at 91.

![Two centres on a seven-place clock before and after the pivot moves](Edition/Figures/finoga.svg)

* **De Finetti** asks about **exchangeability**. Pick one of the two surviving centres with equal probability and report its residue and its reflection, in that order. At pivot zero, reversing the report leaves its law unchanged. Move the pivot one step and the two orders can be told apart.
* **Noether** asks what stays constant. The number of old survivors equals the number struck plus the number retained.
* **Galois** asks which permutations the arithmetic allows. Two different reflections generate every translation on an odd prime clock.

[Try the argument on the wheel of 210](Edition/Chapters/Finoga.md) · [Follow the eighteen centres through division](Edition/Chapters/Pivots.md) · [Meet the Giants](Edition/Chapters/Giants.md) · [Follow the prime tests to the Legendre window](Edition/Chapters/Zero.md)

**A case where this reaches every start.** Give the demon one forbidden residue per prime. On a wheel of 30,030 positions, exchange a window chosen uniformly with a window picked by a surviving unit. The [largest change of one pair probability](Edition/Chapters/Sieve.md#SIEVE.PROP001) measures the entire range of the counts. Applied to divisor intersections, those widths show that [every sufficiently long interval of length $x$ retains sites](Edition/Chapters/Sieve.md#SIEVE.THM004) even through $6\sqrt x$. For twins each odd prime can strike two classes. That case stays open.

**What can two prime tests tell us?** At seven, consider the forty possible pair starts from 8 through 47. For each of the four primes record how many starts pass. Then record the six pair counts. Those ten numbers guarantee [at least three surviving pairs on any matching interval](Edition/Chapters/Finoga.md#FINOGA.EX002). Forty arbitrary sites can reproduce all ten numbers with no survivors. The [groups of indistinguishable windows](Edition/Chapters/Finoga.md#FINOGA.THM003) describe exactly what the observer has learned.

**Can exchanges force actual twins?** Take pair starts from 24 through 527. At each new prime we can average the changes under all reflections, or inspect [the two mirrors just outside the forbidden pair](Edition/Inserts/CH14.THM001.md). The first method guarantees six pairs and the second seven. [Choosing the better estimate at each step](Edition/Inserts/CH20.LEM001.md#FOLD.EX001) guarantees nine in just one of the 5,040 orders. Direct counting finds 21 in every order. We still need estimates that work as the cutoff grows.

**Can we find where the demon put the empty windows?** Suppose we know that 24 of the 210 launches give no eligible start in eighteen places. Keep every other digit fixed and vary the digit at two. Record whether the answer ever changes. Do the same at five. [Those two lists locate all 24 failures](Edition/Inserts/CH27.COR011.md#ANSWER.EX002), even though neither list tells us which member of a mixed group failed. Back on the [actual Legendre window at 41](Edition/Inserts/CH23.THM031.md#FOLD.EX003), allowing different parts of the same population to use different mirror estimates raises the guarantee from 23 pairs to 24.

The arithmetic determines which moves are available. The sampling rule determines which exchanges preserve the law. FINOGA studies the difference at each new prime **on the population that actually survived the preceding tests**. For an arithmetic progression, first identify the classes the step can reach. For a Gauss–Green calculation on a lattice region, track which edges cross its boundary.

**Micro-Haar** asks how closely a small volume reproduces the full-period frequencies for a chosen observation. The eighteen starts show why the observation and the scale both matter. The two surviving centres have perfect reflection symmetry and both fail the test at seven.

[The nine books by question](NextVersion/Contents.md) · [Guide to the proofs](NextVersion/Ranking.md) · [All four rankings](NextVersion/Rankings.md)

**[Start with the twin wheel](Edition/Chapters/Census.md)** · [Reading order and build instructions](Edition/README.md) · [Chapter routes](Edition/Routes.md) · [Chart index](NextVersion/chart-index.tsv) · [Review coverage](NextVersion/coverage.tsv)

[Read the foreword](Foundations/FOREWORD.md) · [Try the opening problem](Foundations/FRONT_MATTER.md) · [Start Chapter 1](Chapters/CH01.md#manuscript) · [Build the offline book](#delivery)

[Current state](STATE.md) · [Roadmap status](ROADMAP_STATUS.md) · [Master roadmap](ROADMAP.md) · [Recovery report](RECOVERY.md) · [Theorem ledger](THEOREM_LEDGER.md) · [Proof audit](PROOF_AUDIT.md)

## From perfect Haar to micro-Haar

Choose a volume and an eligibility test. Assume the demon has crowded every eligible spectrum elsewhere. A deficit here forces a surplus somewhere else. A **shuttle lemma** carries that constraint to a different measurement on the same population. The challenge is to decide whether all the required measurements can coexist at the prescribed origin.

For twins in the Legendre window $(p,p^2]$, both endpoints must pass the prime tests through $p$. In the [Mersenne and Fibonacci cases](Chapters/CH25.md) an eventual absence of primes forces a divisor hit at every late prime index.

**Book IX, between Chapters 25 and 26.** The [Mersenne Forest](Edition/Chapters/Forest.md) is a **primorial adapter for $k$-multiperfect numbers**. [One list of prime tests](Edition/Chapters/Forest.md#L1464) decides existence up to any given bound. For the unbounded odd question, a single candidate must pass every test. Start at [117](Edition/Chapters/Forest.md#MF.EX004). Keep two answers together, then [hide the names of the primes](Edition/Chapters/Forest.md#MF.THM020). The answers can be exchangeable in time even when changing the prime labels changes their law.

[Primorial Logic](Chapters/CH27.md) asks whether every mathematical question admits an intrinsic negentropic formulation on some arithmetic volume or filtration. That question is open.

The [versioning guide](NextVersion/Versioning.md) connects these experiments to the layer census. Every future version must give [a discrepancy blowout chart](CONTRIBUTING.md) for every problem and conjecture mentioned. The [source review](NextVersion/README.md) traces the integration of five manuscripts into this edition.

## What changes under an exchange?

| What changes? | What we can learn |
|---|---|
| [Keep a launch label](Edition/Chapters/Profiles.md) | Two consecutive counts can be exchanged freely when we hide the start. Among the 35 multiples of six on the 210 wheel their defect is $15/35$. In the eighteen-centre window it falls to zero on the three possible centres. |
| [Add a third observation](Edition/Chapters/Scans.md) | Slide the same window six places at a time and record a 1 for an empty window. The first two bits admit an infinite exchangeable continuation. The actual third bit breaks the symmetry. |
| [Shift an index](Edition/Chapters/Signs.md) or [shift the outputs](Edition/Chapters/Thinning.md) | At five, exchanging the two coefficient counts changes their joint law. In the output experiment the counts exchange freely. Keep each name and the difference returns. [Try all 24 permutations](Edition/Chapters/Labels.md) and follow the one pair that passes twice as often as any other. |
| [Ask the next prime](Edition/Chapters/Cells.md) | Draw one surviving site. Read five if it is even and seven if it is odd. The diagram shows which branches have too many sites and which have too few. |
| [Give the demon a choice](Edition/Chapters/Choices.md) | On 210, choose two and three before seeing five and seven. The best chance of emptying both windows is $2/35$. Choosing last raises it to $7/35$. |
| [Combine two bounds](Edition/Chapters/Transport.md#L275) | On six centres, each bound alone allows a void. Taking the stronger one at each prime forces survival. |
| [Change the sampling weights](Edition/Chapters/Wide.md) | Choose any probability weights on the Legendre window. For large prime cutoffs the signed representation of the shuffled half-turn votes still has an exponential cost. |
| [Keep one prime flag](Edition/Chapters/Harmonics.md#HARM.EX001) | At 10080, balance a test for odd factors against a divisor test. The two answers are exchangeable until we keep a bit from three. Then the displacement is $128/311$. |
| [Shuffle the two reports](Edition/Chapters/Harmonics.md#HARM.THM009) | At the Robin rate a signed extension to four positions retains the strict comparison at every integer above 5040. Asking if it always comes out on the same side is equivalent to RH. |

![One progression at three resolutions](Figures/Original/CRT-progression.svg)

The same 18 observations give exact balance modulo 3 and a visible defect modulo 15. The [plate generator](Tools/plate.py) computes every entry from the progression. The [Lean record](Lean/README.md) states which parts of the underlying boundary calculation have been formalized.

## Working manuscript

[The first edition, v0.1](https://github.com/IdrissAberkane/Primorial_Theory/releases/tag/v0.1), brought together the foreword, introduction and 27 chapters with [969 numbered entries](Sessions/068.md). The [v0.2 edition](Edition/README.md) adds 801 supplementary results and 3,704 chart rows. Open a result to follow links to its proof, examples, diagrams, cited results and partial Lean checks.

[Peano rigidity and the two parking problems](Sessions/066.1.md) connects the revised foreword to the proofs in Chapters 2 and 23. The [offline reader](Tools/proof_reader.py) accepts the flag `--foreword-first` to open with Euclid’s argument. Choose any of the three starts in the table to follow six consecutive marks around the wheel of thirty.

[Two lists, the same answers](Sessions/066.md) explores a pair of disjoint lists with identical residue histograms. Its [offline reader](Tools/proof_reader.py) includes 23 results from ten chapters, the full foreword, three shared chapter figures and the complete source files behind 34 partial Lean checks. The [evidence pass](Tools/proof_records.py) applies the rendering rules to every manuscript entry individually.

[Six readings in arithmetic](Sessions/065.md) joins the foreword and selections from Chapters 1, 8, 11, 19, 23 and 27 in one offline HTML file. The [typesetting pass](Tools/edition_math.py) checks the source of every mathematical expression. The [reader](Tools/math_reader.py) brings the worked examples and diagrams together.

The foreword [Before Euclid added one](Foundations/FOREWORD.md) first appeared in v0.1. [Session 064.2](Sessions/064.2.md) gives the build and tests for the standalone foreword, its tensor and matrix, and the block of 30,030 integers. The [edition history](CHANGELOG.md) records changes across releases.

[Session 064](Sessions/064.md) adds a standalone [navigation atlas](Tools/navigation_reader.py) with a worked route through Books VII–IX, introductions, result summaries, definitions, dependencies, equations, figures and formal checks. The [anchor register](Ledger/navigation.tsv) and [round trips](Ledger/navigation-links.tsv) are generated from the edition. The full chapter proofs remain in their editable files.

[Session 063](Sessions/063.md) reconciles all nine books. The [reader’s companion](Tools/companion.py) brings the [front matter](Foundations/FRONT_MATTER.md), [glossary](Foundations/Edition/glossary.tsv), [notation](Foundations/Edition/notation.tsv), [classical inputs](Foundations/CLASSICAL_INPUTS.md) and [questions](Foundations/OPEN_QUESTIONS.md) together with the linked result and source indexes. The [ordered manifest](Ledger/edition-manifest.json) describes the chapter bodies for the eventual single-file edition.

[Complete Book IX, Chapters 25–27](Sessions/062.md) brings arithmetic counterexamples, Robin’s inequality and Primorial Logic together in an [offline HTML reading copy](Tools/book9_reader.py). In [the closing example](Chapters/CH27.md#stable-answers) the fifteen twin starts of Chapter 25 recover the same waiting probability and signed margin as the divisor calculation in Chapter 26. The [guide to the proofs](Foundations/Review/Book_IX_Inputs.md) identifies the conditions in each comparison.

[Complete Book VIII, Chapters 23–24](Sessions/061.md) brings 129 proved results and two open conjectures together in the [offline HTML reading copy](Tools/book8_reader.py). [Chapter 24](Chapters/CH24.md) includes the sharp [binary cube example](Figures/Original/CH24-17.svg), a [bound on late arrivals](Figures/Original/CH24-18.svg) and [four conditional applications](Chapters/CH24.md#conditional-applications).

[Book VIII, complete Chapter 23](Sessions/060.md) extends the [offline HTML reading copy](Tools/book8_reader.py) through [Chinese overshoot](Chapters/CH23.md#chinese-overshoot). The 97 results include [two indistinguishable pairs of readings](Figures/Original/CH23-17a.svg) and [the exact count for a moving window](Figures/Original/CH23-35a.svg). The [hypothesis guide](Foundations/Review/Book_VIII_Inputs.md) explains how the arithmetic reference changes with the question.

[Book VIII, Chapter 23 A–H](Sessions/059.md) opens the [HTML reading copy](Tools/book8_reader.py) with the [master theorem of arithmetic Haarness](Chapters/CH23.md#general-primorial-haarness). The [hypothesis guide](Foundations/Review/Book_VIII_Inputs.md) and linked dependency index distinguish the sharp finite tests from their limiting versions.

[Complete Book VII, Chapters 20–22](Sessions/058.md) adds [taboo spectra](Chapters/CH22.md) to the [offline HTML reader](Tools/book7_reader.py). The review covers 96 results. The [prime contributions](Figures/Original/CH22-02a.svg) explain the variance and the [last failures](Figures/Original/CH22-14a.svg) locate permanent accuracy thresholds.

[Book VII, Chapters 20–21](Sessions/057.md) opens the [offline HTML reading copy](Tools/book7_reader.py) with 64 reviewed results and an [analytic index](Foundations/Review/Book_VII_Analytic.md). [Chapter 20](Chapters/CH20.md) counts the translations preserving the same survivor total at two cutoffs. [Chapter 21](Chapters/CH21.md) finds when two clocks are independent on an interval and how restrictions change the reachable residues.

[Book VI, Chapters 16–19](Sessions/056.md) brings all 128 reviewed results together in the [offline HTML reader](Tools/book6_reader.py). [Chapter 18](Chapters/CH18.md) finds the exact number of deletions that preserve the zero-sector formula. [Chapter 19](Chapters/CH19.md) measures the cost of selecting a rare ancestral label after combining symmetries.

[Book VI, Chapters 16–17](Sessions/055.md) includes the reviewed [multiscale boundary tensor](Chapters/CH17.md). [The offline HTML reader](Tools/book6_reader.py) now covers 64 results. It shows which cancellations survive a cut, how six Pascal–Muhammad layers balance, and how to select one packet placement across resolutions.

[Book VI, Chapter 16](Sessions/054.md) reviews the counting law and support of each arithmetic volume. With a fixed row mass and an allowed set of addresses, equation (36a) in [the chapter](Chapters/CH16.md) gives the sharp interval of conditional errors for freely chosen weights. [The offline HTML reader](Tools/book6_reader.py) includes the proofs, figures and checks.

[Book V, Chapters 13–15](Sessions/053.md) has all 97 reviews in one [offline HTML reading copy](Tools/book5_reader.py). [Chapter 15](Chapters/CH15.md) combines the physical weights of two mirror rails with the nesting of the missing seeds. For each reduced cumulative X budget from 395 onward, all three shares are within 0.39 percentage points of the full odd law at exponent $9/8$. The [audit](PROOF_AUDIT.md#session-053--15-december-2026--book-v-proof-pass-for-chapter-15) gives the scope and corrections.

[Book V, Chapters 13–14](Sessions/052.md) has 64 reviewed results in an [offline HTML reading copy](Tools/book5_reader.py). [Chapter 13](Chapters/CH13.md) proves sharp repair bounds for a permutation and tracks the missing population through signed flux. [Chapter 14](Chapters/CH14.md) computes the circulation around a hole and the exact cost of switching primitives. The [review](Foundations/Review/Book_V_13_14.tsv) compares 14 original passages.

[Book IV, Chapters 10–12](Sessions/051.md) has all 98 reviews in one [offline HTML reading copy](Tools/book4_reader.py). [Chapter 12](Chapters/CH12.md) derives the Pascal–CCT path integral, compares [finite multiplicity and action](Figures/Original/CH12-03a.svg) and bounds the loss along every simple positive ACV path.

[Book IV, Chapters 10–11](Sessions/050.md) has 66 reviewed results in an [offline HTML reading copy](Tools/book4_reader.py). [Chapter 10](Chapters/CH10.md) distinguishes a refinement from a change of weights. [Chapter 11](Chapters/CH11.md) derives the physical growth bound and, under its fixed-precision Haar hypothesis, the [two-bit limit for an X and its V wait](Figures/Original/CH11-20.svg).

[Book III, Chapters 7–9](Sessions/049.md) has 108 reviewed results in one [offline HTML reading copy](Tools/book3_reader.py). [Chapter 9](Chapters/CH09.md) derives the periodic limits of the charged counts and proves $195520/67409<\chi\le3$ for the universal cut rate. The [new figure](Figures/Original/CH09-03a.svg) illustrates distinct limits at adjacent budgets.

[Book III, Chapters 7–8](Sessions/048.md) has individual reviews of 62 results, [62 source findings](Foundations/Review/Book_III_7_8.tsv) and an [offline HTML reader](Tools/book3_reader.py). [Figure 8.12a](Figures/Original/CH08-12a.svg) compares a count of low binary classes with eleven consecutive odd endpoints. The construction in CH08.THM008 repeats at every exact X depth from seven onwards.

[Book II](Sessions/047.md) has individual reviews of all 64 results, [51 source findings](Foundations/Review/Book_II.tsv) and an [offline HTML reader](Tools/book2_reader.py). [Figure 5.13](Figures/Original/CH05-13.svg) shows the excess mass of a semicircle on the fixed prime list. The [proof audit](PROOF_AUDIT.md#session-047--15-december-2026--book-ii-proof-pass) separates that list from the relative prime spectrum and its integrated bounds.

[Book I](Sessions/046.md) has a [written review](PROOF_AUDIT.md#session-046--15-december-2026--book-i-proof-pass) for each of its 45 results and [104 source findings](Foundations/Review/Book_I.tsv). The [offline HTML reader](Tools/book1_reader.py) brings Chapters 1–3 together with the figures, Lean excerpts and verification files.

[The source register](Foundations/SOURCE_REGISTER.md) compares 276 arguments and passages with their destinations and locates 433 pieces of evidence. [Session 045](Sessions/045.md) records the provisional judgments, computations and offline HTML reader. The [proof checks](Ledger/proof-queue.tsv) are ordered by book pass.

[Physical mirrors](Foundations/PHYSICAL_MIRRORS.md) follows the two paths from 121 to 31 and 63, proves which adjacent launches survive at every depth, and partitions the positive odd integers into disjoint pairs of V rays. [Session 044](Sessions/044.md) records the seven new proofs and their downstream uses. The [offline reader](Tools/physical_mirror_reader.py) draws these passages from Chapters 2, 3, 7 and 15.

[Chapter 1 · The hereditary Primorial fractal and its conservation laws](Chapters/CH01.md) opens with the twenty integers from 6 to 25. It derives the exact cost of a refinement, isolates interactions between several directions and follows the same observations through legal affine words. There are 13 results with proofs, nine [coloured diagrams](Figures/README.md) and five [new Lean units](Lean/README.md).

[Chapter 2 · The divisor hypercube and its embedded symmetries](Chapters/CH02.md) shows how a mirror can preserve every selected residue count yet move every full residue out of a window. It gives the exact loss at each length, the total over a period, and the division of energy among reflection parities. The [second session](Sessions/002.md) records 13 more results and their checks.

[Chapter 3 · μ-arithmetic and Diophantine potential](Chapters/CH03.md) compares legal constructions of the same integer. It proves opposite dimension gaps on actual SG and ACV paths and gives the full eight-V section containing 31 and 27. The [third session](Sessions/003.md) records 14 results, eleven coloured figures and seven new Lean units.

[Chapter 4 · Recursive spirality and orientation conservation](Chapters/CH04.md) opens Book II. It connects the signed action on prime-power digits to the strongest Fourier branches. A worked interval shows exactly how an incomplete fibre reverses the observed direction. The [fourth session](Sessions/004.md) records 17 results, eleven coloured figures and seven new Lean units. [Session 006](Sessions/006.md) adds the exact pairing of opposite A and C turns on each ternary wheel. [Session 006.1](Sessions/006.1.md) gives the initial geometric law for the midpoint launch.

[Chapter 5 · The Chinese Central Theorem](Chapters/CH05.md) proves angular equidistribution for a single integer across its prime spectrum. The loss is $O(n^{-1/24})$ uniformly in consecutive prime bands with the full-row denominator. The chapter derives spin confinement, a joint law for normalized digits and the change of law at a critical cutoff. The [fifth session](Sessions/005.md) records 16 results, twelve figures and seven new Lean units.

[Chapter 6 · The recursive Double Hypercube](Chapters/CH06.md) closes Book II. It constructs independent timing choices on coprime clocks and proves a sharp five-switch threshold for complete binary ACV cubes. A second construction separates an exactly uniform part of the physical mass from a positive remainder. The final sections give the CCT bound and the face variance on divisor cubes. [Session 007](Sessions/007.md) records 20 results, twelve figures and eight new Lean units.

[Chapter 7 · The universal hereditary Baker correspondence](Chapters/CH07.md) opens Book III. A running minimum at each prime records every earlier division. The chapter gives the exact initial wait for ACV phase targets, an integer coverage test for fixed-width codes, the transition for finite ACV windows and an exact period law for inverse distributions. [Session 008](Sessions/008.md) records 19 results, eleven figures and seven new Lean units.

[Chapter 8 · The multidimensional Pascal–Muhammad vector field](Chapters/CH08.md) counts the same legal paths by different choices of direction. At fixed horizontal depth the differences between ACV phase counts repeat in actual binary bands. The chapter gives a uniform discrepancy bound for physical Hurwitz weights, including $s=9/8$. [Session 009](Sessions/009.md) records 24 results, fourteen figures and nine new Lean units.

[Chapter 9 · Generalized Fibonacci–Muhammad](Chapters/CH09.md) completes Book III. The chapter converts local waiting costs into exponential growth rates and gives sharp budgets for reaching every phase on three ternary wheels. With at most 29 Vs, the bound from 1 is at least 746,704,214 distinct births per phase modulo 27. [Session 010](Sessions/010.md) records 26 results, fourteen figures and nine Lean units.

[Session 014.1](Sessions/014.1.md) gives the geometry of the Muhammad polytope. [Figure 9.16](Figures/Original/CH09-16.svg) shows the first six gaps in the triangular prism.

[Session 015.1](Sessions/015.1.md) identifies the two families of confocal parabolas and proves a lower bound at every budget intersection with at least as many Vs as Xs.

[Chapter 10 · The first and second principles](Chapters/CH10.md) opens Book IV. It gives the capacity of a CRT product, the cost of refining an observation and a converse characterizing exact entropy production. The signed launch matrices admit an explicit limiting count distribution. Equations (56) and (59) identify when horizontal sampling and vertical averaging give Haar convergence on a growing wheel. [Session 011](Sessions/011.md) records 31 proofs, sixteen figures and eight Lean units.

[Chapter 11 · Pascal and Muhammad as thermodynamic transformations](Chapters/CH11.md) derives the equations of state and the physical occupation law. From 1, every sufficiently high binary band contains at least a constant times its lower endpoint to the power $0.900720987\ldots$ in each fixed ternary residue class, even with final letter A. The proof uses a finite inequality on seventeen trits. [Session 012](Sessions/012.md) records 32 proofs, sixteen figures and eight Lean units.

[Chapter 12 · Arithmetic path integrals and the principle of least action](Chapters/CH12.md) completes Book IV. The Pascal–CCT theorem measures the multiplicity of every observed prime-spin trajectory at a specified resolution. In the other direction, a single large integer supplies Pascal counts along a legal ACV word when the observed prime varies. The gauge calculation bounds the total affine loss along every simple positive path. [Session 013](Sessions/013.md) records 32 proofs, sixteen figures and eight Lean units.

[Chapter 13 · The Noetherian calculus of Primorial Theory](Chapters/CH13.md) opens Book V. The signed defect recovers the complete test for conservation along legal edges. On finite arithmetic quotients, the chapter identifies the quadratic quantities shared by SG and ACV. On the full profinite space every continuous quantity preserved by every legal ACV edge is constant. On odd moduli the cost of approximate conservation grows logarithmically. [Session 014](Sessions/014.md) records 32 proofs, sixteen figures and eight Lean units.

[Chapter 14 · Gauss–Green and arithmetic fluid mechanics](Chapters/CH14.md) identifies total prime spin with oriented circulation for any finite region, including holes. A minimum cut gives the sharp joint consequence of integer and prime interval bounds. The chapter computes the least energy on a full primorial period, proves an exact Gaussian criterion for translated intervals and follows boundary currents through legal ACV words and physical windows. [Session 015](Sessions/015.md) records 32 proofs, sixteen figures and eight Lean units.

[Chapter 15 · Irreversibility and hereditary mixingness](Chapters/CH15.md) gives an exact test for protection under independent transport choices. From root 1, every cumulative X ceiling of at least 395 carries over 96.1% of the full odd Hurwitz mass at exponent $9/8$. The A, B and C shares are within 0.86 percentage points of their full weighted references. [Session 016](Sessions/016.md) closes Book V. The [roadmap status](ROADMAP_STATUS.md) tracks the briefs in Books VI–VIII and the mathematical scope of the five principal objectives.

[Chapter 16 · The geometry of arithmetic volumes](Chapters/CH16.md) opens Book VI. Equal residue counts are equivalent to a partition of the parameter box into rectangular bijections. Cyclic gaps give the exact cost of covering every cell at least $k$ times. [Session 017](Sessions/017.md) also treats affine slices, divisor intervals, legal Baker pairs and pruned radix trees.

[Chapter 17 · The multiscale boundary tensor](Chapters/CH17.md) computes the discrepancy of superposed rails from their signed boundaries. For $M$ freely placed progressions of invertible steps and $N$ total votes, one placement gives $E_Q\le Q\sqrt M/(4N)$ along any chain of quotients. [Session 018](Sessions/018.md) also records exact Pascal–Muhammad layers and the cost of incompatible observations.

[Chapter 18 · The integrated CCT and arithmetic volume rigidity](Chapters/CH18.md) applies the CCT at the two ends of a volume. In doubling windows the mean spin is eventually positive and has order $N^{-1/2}$. The largest angular sector discrepancy equals the fraction of cells at zero for sufficiently long windows. [Session 019](Sessions/019.md) also records the tensor tests, their geometric hypotheses and the inverse bound for prescribed row constraints.

[Chapter 19 · The grand cooperation of symmetries](Chapters/CH19.md) closes Book VI. It partitions whole legal sections into balanced packets, bounds the uncovered mass after a numerical cut and combines residue cancellation with the variation of prime spin. [Session 020](Sessions/020.md) distinguishes the estimate for arbitrary ancestral labels on an interval from the relative estimate on selected descendants of 1.

[Chapter 20 · The Legendre window](Chapters/CH20.md) opens Book VII. A single angular sector loses the ability to distinguish the fixed and moving cutoffs as $p$ grows. Exact angular readings retain a total variation distance tending to $1/(3\sqrt3)$. [Session 021](Sessions/021.md) also records the sharp Fourier estimate, the mirror and tuple laws, the zero-taboo comparison and the signed spin of the removed cells.

[Chapter 21 · The general short-window theorem](Chapters/CH21.md) gives the resolution thresholds for translated intervals and arithmetic progressions. A window that balances every prime separately can still omit entire patterns of divisibility. The chapter gives a sharp rate for the full marked record and a stride minimizing the worst sector count at every width. [Session 022](Sessions/022.md) records the estimates, their hypotheses and the independent checks.

[Chapter 22 · Taboo spectra and collective arithmetic observables](Chapters/CH22.md) closes Book VII. At thirteen, the interval $(13,169]$ attains the largest survivor count of any translate. As the cutoff grows, the same choice of endpoints gives a persistent relative deficit. The [collective spectral rigidity theorem](Chapters/CH22.md#collective-rigidity) explains which features of the population can be recovered by translating a single sieve. From cutoff seven onward, simultaneous rounding for a singleton taboo at every prime is possible only within two votes of a multiple of the primorial. [Session 023](Sessions/023.md) records the estimates and their checks.

[Chapter 23 · The master theorem of arithmetic Haarness](Chapters/CH23.md) opens Book VIII. The [general Primorial Haarness theorem](Chapters/CH23.md#general-primorial-haarness) traces a final discrepancy back to the exact votes, boundaries and choices that can affect it. For additive boxes it gives the joint order of loss when digit distributions and physical weights change together. [Session 024](Sessions/024.md) records its scope and checks.

[The de Finetti Angle](Chapters/CH23.md#de-finetti-angle) asks how two observers who disagree on the integer can agree on the next reading. It treats the pointwise CCT, switches in prime order, sampling without replacement and a repeated test on the Legendre window. Equation (83) gives an exact conservation law for changes of prediction. [Session 025.2](Sessions/025.2.md) records the new proofs and checks.

[Entropy and arithmetic stirring](Chapters/CH23.md#entropy-and-stirring) compares exact prime readings with anonymous answers. The ordinary half-turn cut gives the sharp entropy range in (93). Equation (95) characterizes the least possible limiting deficit. [Session 025.4](Sessions/025.4.md) records the proofs and finite checks.

[Public prime clocks](Chapters/CH23.md#public-prime-clocks) recover a fraction tending to one of the entropy of an interval from ordinary half-turn answers. The list is fixed before the integer is concealed. One list serves every Legendre cutoff between $u$ and $2u$. Although each answer word rules out almost all rows, the expected largest change in the price of an interval vanishes. [Session 025.5](Sessions/025.5.md) records the construction, prediction bounds and finite examples.

[Maxwell's demon and the cost of concentrating spectra](Chapters/CH23.md#maxwells-demon) counts visible divisor shadows and lost translation symmetries separately. A factorial bound controls interval bias when each active frequency omits many primes. [Session 025.6](Sessions/025.6.md) records the log prices, short-window families and ternary phase counts.

[The Gödel diagonal](Chapters/CH23.md#goedel-diagonal) tests what the integer encoding a spectrum family remembers, when it can execute its own word and how the family appears on its own moving prime spectrum. [Session 025.7](Sessions/025.7.md) includes the complete count on the code of six sites out of thirty.

[The Mersenne transform and Chinese overshoot](Chapters/CH23.md#mersenne-transform) follows exponent readings through prime powers, tests two factor searches modulo 21 and compares the angular spectra of trials and targets. [Session 025.8](Sessions/025.8.md) records the scope and checks.

[Mixing in arithmetic volumes](Chapters/CH23.md#mixing-audit) audits 28 pairs of mechanisms and gives the exact conservation law on fixed-budget mixed-radix paths. [Session 025.9](Sessions/025.9.md) records the scope and checks.

[Chinese overshoot under transport](Chapters/CH23.md#chinese-overshoot) develops the Peano formulation of the CCT, the change of order on Mersenne and Fibonacci clocks and the information cost of two physical cuts. [Session 025.10](Sessions/025.10.md) records the scope and checks.

[Chapter 24 · Applications, exact limits and research frontier](Chapters/CH24.md) closes Book VIII. It opens with two disjoint lists having identical pairwise CRT histograms and ends with a one-colour criterion for numerical reach. The [closing inventory](Chapters/CH24.md#inventory) separates proved estimates, computations, conditional applications and two open conjectures. [Session 025](Sessions/025.md) records the checks.

Each of the original 24 chapter files contains the assignment approved in the [conversation](Archive/S12.md), its source links and an editorial audit question. The editable manuscript begins under **Manuscript**. CH01 also contains the six paragraphs of the expanded first assignment. All 24 chapters have manuscript text.

[Chapter 25 · Arithmetic volumes and the cost of a counterexample](Chapters/CH25.md) opens Book IX. Part I measures the deficit from a last twin prime pair. It bounds the share of empty translates and gives a condition for adding the information costs at different scales. [Part II](Chapters/CH25.md#paired-windows) covers Goldbach, Sophie Germain and consecutive gaps. In the Goldbach experiment, almost every profinite translation has row ratios tending to one. At each integer shift the ratio of sums tends to $e^{2\gamma}/4$. [Part III](Chapters/CH25.md#landau-windows) compares open square gaps with their first column $m^2+1$, derives the density for polynomial root menus with the stated inputs and treats the price of an empty row under a shift of the square root. [Part IV](Chapters/CH25.md#exponential-windows) gives a prime Sierpiński progression, contrasts full Proth rows with the Pierpont exponent lattice and proves the ratio $(e^\gamma/2)^k$ for full-dimensional averages of order $k$. The corresponding fixed-gap asymptotics remain open in general. [Part V](Chapters/CH25.md#mirrors-cubes) proves the one-bit test for Egyptian fractions, counts independent divisor reflections and compares the costs of absence and excess for three signed cubes. [Part VI](Chapters/CH25.md#prime-witnesses) closes Chapter 25 with Mersenne and Fibonacci trials. Requiring a distinct factor on every prime row in a dyadic block costs asymptotically $X/\log 2$ bits under a common shift. A construction with Mersenne growth shows that strong divisibility still permits arbitrary prime-index patterns. [Session 035](Sessions/035.md) records the checks and the closing comparison of prices.

[Chapter 26 · Riemann, Robin and the layers of a primorial](Chapters/CH26.md) reduces Robin’s test to strict abundancy records starting at 10080. [Section II](Chapters/CH26.md#primorial-layers) gives the unique nested primorial form of these records and the first exception to a factorial description. [Section III](Chapters/CH26.md#projective-haar) counts a complete CRT period inside a product of projective spaces. Its share is exactly $n/\sigma(n)$. This gives a test for convergence to Euler’s constant and a separate strict inequality equivalent to the Riemann hypothesis (RH). [Levent Alpöge and Claude proved RH](https://alpo.ge/remark.pdf). The [Lean community describes the formal verification](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/). By Robin’s criterion, $\sigma(n)<e^\gamma n\log\log n$ for every integer $n>5040$. [Session 036](Sessions/036.md) records the checks.

[Section IV](Chapters/CH26.md#harmonic-window) gives the fixed harmonic half-window. At every required record, Robin’s inequality holds precisely when the mass in that window exceeds $e^{-\gamma}/2$. [Section V](Chapters/CH26.md#dickman-window) gives the Dickman limit and locates the largest discrepancy near $1+\gamma/\log p$. Robin’s criterion gives the strict excess at one half for every such record. [Session 037](Sessions/037.md) records the estimates and their checks.

[Section VI](Chapters/CH26.md#fixed-support) gives a finite search at each largest prime $p\ge13$. Every optimum divides every optimum at a larger prime. [Section VII](Chapters/CH26.md#optimal-layers) gives the sharp cost $C_p\sim 2\sqrt2/(\sqrt p\log p)$ and locates the last prime receiving a $j$th copy at $(jp)^{1/j}$ to leading order for each fixed $j\ge2$. [Session 038](Sessions/038.md) records the calculations.

[Section VIII](Chapters/CH26.md#signed-margin) extends the half-window identity to every optimizing integer and computes the gap $C_p-E_p$. The same question can be asked using only the $3m$ prime counts between successive squares from $m^2$ to $16m^2$. [Section IX](Chapters/CH26.md#margin-spectrum) proves that RH is equivalent to the weighted sum $L_m$ in (248) being less than one for all sufficiently large $m$. The proof of RH therefore gives this eventual bound. The limiting Fourier coefficients of these counts recover the ordinates and multiplicities of the zeros. [Session 039](Sessions/039.md) records the inputs and checks.

[Chapter 27 · The Primorial Conjecture and Primorial Logic](Chapters/CH27.md) opens with the least relative entropy required to force either answer. [Section II](Chapters/CH27.md#common-address) gives the exact prices for a second twin sieve on the same address. At every primorial starting at six, shift six gives the smallest positive overlap. Equations (34)–(38) bound the change in cost and recover the joint table from the masses and their disagreement. [Session 040](Sessions/040.md) records the checks.

[Section III](Chapters/CH27.md#two-readings) reads the first zero and the first nonzero on the same odd prime coordinates. [Section IV](Chapters/CH27.md#interval-code) gives an interval of values in one reading and exact recovery of every membership bit in the other. [Section V](Chapters/CH27.md#code-modulus) computes the modulus of continuity of the conversion. At radius $1/M_k$ the modulus equals $\varphi(M_k)/M_k$. [Section VI](Chapters/CH27.md#robin-continuity) transfers Robin’s inequality to the strict bound (83) for every integer $n>5040$. [Session 041](Sessions/041.md) records the checks and the offline HTML reading copy.

[Section VII](Chapters/CH27.md#ordered-trials) recovers countable quantifiers from ordered limits on one integer modulo $M_k^L$. [Section VIII](Chapters/CH27.md#order-of-limits) shows how the same finite comparison yields opposite truths. With equal list lengths the first nonzero probabilities have every subsequential limit from zero to one quarter, while the first zero probabilities tend to one half. [Section IX](Chapters/CH27.md#recoding) gives the sharp cost of independent repetition and states the open Primorial Conjecture. [Session 042](Sessions/042.md) records the checks and the expanded HTML reading copy.

[Section X](Chapters/CH27.md#primorial-logic) follows the address of five from $7/15$ to $1/5$ to certainty. [Section XI](Chapters/CH27.md#symmetry-and-certainty) proves conditional averaging and identifies the boundary as the set of addresses never certified. [Section XII](Chapters/CH27.md#certificate-cost) compares the cost of retaining a witness with the cost of finding one. [Section XIII](Chapters/CH27.md#stable-answers) constructs every feasible waiting law at constant score one and connects the wait for a zero to the proportion of units and Robin’s criterion. [Session 043](Sessions/043.md) closes the draft of Book IX and records the standalone HTML reading copy for Chapter 27.

| Book | Subject | Chapter files |
|---|---|---|
| I | Universal geometry | [01](Chapters/CH01.md) · [02](Chapters/CH02.md) · [03](Chapters/CH03.md) |
| II | Elementary forces of Haarness | [04](Chapters/CH04.md) · [05](Chapters/CH05.md) · [06](Chapters/CH06.md) |
| III | Coprime exploration | [07](Chapters/CH07.md) · [08](Chapters/CH08.md) · [09](Chapters/CH09.md) |
| IV | Arithmodynamics | [10](Chapters/CH10.md) · [11](Chapters/CH11.md) · [12](Chapters/CH12.md) |
| V | Conservation, vorticity and irreversibility | [13](Chapters/CH13.md) · [14](Chapters/CH14.md) · [15](Chapters/CH15.md) |
| VI | Quantitative Haarness of arithmetic volumes | [16](Chapters/CH16.md) · [17](Chapters/CH17.md) · [18](Chapters/CH18.md) · [19](Chapters/CH19.md) |
| VII | Legendre and general short windows | [20](Chapters/CH20.md) · [21](Chapters/CH21.md) · [22](Chapters/CH22.md) |
| VIII | Synthesis and limits | [23](Chapters/CH23.md) · [24](Chapters/CH24.md) |
| IX | Arithmetic volumes, counterexamples and truth | [25](Chapters/CH25.md) · [26](Chapters/CH26.md) · [27](Chapters/CH27.md) (I–XIII) |

## Research record

- [Shared notation](Foundations/NOTATION.md) records the conventions, variable changes, physical weights and observable choices.
- [Conversation](Archive/README.md) indexes the recovered exchanges with their original TeX annotations and regenerated diagrams.
- [Source inventory](Sources/manifest.json) identifies the six immutable inputs. [Asset register](Sources/assets.tsv) maps every extracted figure and code block to the original bytes. [Figure notes](Figures/README.md) explain the illustrations.
- [Claim format](Templates/README.md) defines permanent identifiers and the difference between mathematical, numerical and compiler evidence.
- [Continuation rules](AGENTS.md) describe how to extend the project. [Session 000](Sessions/000.md) records the initialization and [Session 001](Sessions/001.md) records Chapter 1.

## Local checks

The [live chapter index](Ledger/edition.json) combines the 24 frozen [archived briefs](Ledger/roadmap.json) with [continuation chapters](Tools/continuation.json). Register new continuation chapters in this last file when writing begins. The full check accepts an optional choice of parallelism, for example four workers with --jobs 4. The default runs one check at a time.

Run these commands from this directory. The standard checks need Python 3.10 or later and its standard library. The full check also uses the installed Lean 4.36.0 toolchain. The Chapter 11 pressure certificate uses about 1.3 GB of memory. It runs faster with NumPy and falls back to standard Python integer arrays when NumPy is absent.

```sh
python3 -B Tools/project.py check
python3 -B Tools/project.py trace CH21.COR008
python3 -B Tools/project.py trace CH21.COR005
python3 -B Tools/project.py trace CH16.THM003
python3 -B Tools/project.py trace CH16.COR006
python3 -B Tools/project.py trace CH14.THM001
python3 -B Tools/project.py trace CH14.THM003
python3 -B Tools/project.py trace CH13.THM001
python3 -B Tools/project.py trace CH13.COR008
python3 -B Tools/project.py trace CH12.THM006
python3 -B Tools/project.py trace CH12.THM007
python3 -B Tools/project.py trace CH11.THM001
python3 -B Tools/project.py trace CH11.THM008
python3 -B Tools/project.py trace CH10.THM003
python3 -B Tools/project.py trace CH10.THM008
python3 -B Tools/project.py trace CH09.THM008
python3 -B Tools/project.py trace CH09.THM011
python3 -B Tools/project.py trace CH08.THM005
python3 -B Tools/project.py trace CH08.THM009
python3 -B Tools/project.py trace CH06.THM004
python3 -B Tools/project.py trace CH06.THM007
python3 -B Tools/project.py trace CH07.THM001
python3 -B Tools/project.py trace CH07.THM006
python3 -B Tools/project.py trace CH05.THM002
python3 -B Tools/project.py trace CH05.THM003
python3 -B Tools/project.py trace CH04.THM004
python3 -B Tools/project.py trace CH04.THM006
python3 -B Tools/project.py trace CH03.THM004
python3 -B Tools/project.py trace CH02.THM002
python3 -B Tools/project.py trace CH01.THM002
python3 -B Tools/project.py trace GEN.P01
python3 -B Tools/project.py trace ARC.S07.04
python3 -B Tools/test_continuity.py
python3 -B Tools/project.py check --full
```

The check compares each derived file against a fresh reconstruction in memory. It does not rewrite the manuscript. The trace lists inputs, transitive dependents and chapter reading assignments. The continuity test runs two sample updates in a disposable copy and checks that old text survives, cycles and unsupported promotions fail, and changed sources or briefs are detected.

## Delivery

The [standalone book](https://github.com/IdrissAberkane/Primorial_Theory/releases/download/v0.2/Primorial_Theory.html) contains the figures, interactive experiments, searchable index and proof links. A browser with native MathML is enough. Following a link to an external paper requires an internet connection.

The [v0.2 reader bundle](https://github.com/IdrissAberkane/Primorial_Theory/releases/download/v0.2/Primorial_Theory-v0.2.zip) adds a seven-chapter FINOGA introduction and a searchable guide that ranks lemmas and theorems by use and power. To check the extracted files, run `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux in the directory containing `SHA256SUMS`. Expect one `OK` for each of the three HTML files.

To rebuild from [the tagged source](https://github.com/IdrissAberkane/Primorial_Theory/tree/v0.2), install the [build dependencies](Edition/README.md#reproduce-the-book-locally) and run these commands from the repository root with a fresh `../Build/finoga-v02/readers` destination.

```sh
python3 -B Tools/project.py check --full --jobs 4
python3 -B Edition/check.py
python3 -B Edition/snapshot.py finoga-v02
python3 -B Edition/snapshot.py finoga-v02 --check
```

The [snapshot utility](Edition/snapshot.py) copies the integrated book, builds its two companion readers and verifies the links between them. To check an existing snapshot, use only the last command. See the [edition guide](Edition/README.md#finoga-and-the-proof-guide) for the ranking and browser checks.
