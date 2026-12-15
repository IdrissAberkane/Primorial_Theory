# Primorial Theory · Master roadmap

The approved programme asks how closely a finite arithmetic population can approach Haar equilibrium at a specified resolution. Its main tests are arithmetic volumes, the Legendre window $(p,p^2]$, progressions and cancellation by cooperating symmetries.

[Section 12 in full](Archive/S12.md) · [Approval in §13](Archive/S13.md) · [Original with MathML](Sources/Primorial_Theory_Conversation_and_Approved_Roadmap.html#s12) · [Audit](PROOF_AUDIT.md)

The first 24 chapters open with their approved briefs. CH01 also carries the expanded first assignment. Book IX follows the later session plans. The [ledger](THEOREM_LEDGER.md) records evidence separately. The earlier outlines in §§03 and 06 are preserved in the archive.

| Book | Chapters | Subject |
|---|---|---|
| I | [CH01](Chapters/CH01.md) · [CH02](Chapters/CH02.md) · [CH03](Chapters/CH03.md) | The universal geometry of Primorial Theory |
| II | [CH04](Chapters/CH04.md) · [CH05](Chapters/CH05.md) · [CH06](Chapters/CH06.md) | The elementary forces of Haarness |
| III | [CH07](Chapters/CH07.md) · [CH08](Chapters/CH08.md) · [CH09](Chapters/CH09.md) | The dynamics of coprime arithmetic exploration |
| IV | [CH10](Chapters/CH10.md) · [CH11](Chapters/CH11.md) · [CH12](Chapters/CH12.md) | Arithmodynamics |
| V | [CH13](Chapters/CH13.md) · [CH14](Chapters/CH14.md) · [CH15](Chapters/CH15.md) | Conservation, vorticity and irreversibility |
| VI | [CH16](Chapters/CH16.md) · [CH17](Chapters/CH17.md) · [CH18](Chapters/CH18.md) · [CH19](Chapters/CH19.md) | Quantitative Haarness of arithmetic volumes |
| VII | [CH20](Chapters/CH20.md) · [CH21](Chapters/CH21.md) · [CH22](Chapters/CH22.md) | The Legendre window and general short-window arithmetic |
| VIII | [CH23](Chapters/CH23.md) · [CH24](Chapters/CH24.md) | Synthesis and the master theorem |
| IX | [CH25](Chapters/CH25.md) · [CH26](Chapters/CH26.md) · [CH27](Chapters/CH27.md) | Arithmetic volumes, counterexamples and truth |

<a id="planned-continuation"></a>

## Planned continuation · Chapters 25–27

The [grand roadmap](GRAND_ROADMAP.md) gives the audit and numbered plan for the single-file edition. The original eight books end with Chapter 24. The [edition index](Ledger/edition.json) includes a continuation chapter when its manuscript begins. The [status page](ROADMAP_STATUS.md) records progress within each chapter.

### CH25 · Arithmetic volumes and the cost of a counterexample

For each conjecture, identify the candidate volume, the Haar reference, the deviation a failure would force and the information cost of that event. State when the costs can accumulate. Follow the [six-part plan](Sessions/026.md) with the [Sierpiński and Egyptian-fraction addendum](Sessions/026.1.md).

| Instalment | Question |
|---|---|
| I | What would a last twin prime pair force on the entire translated window? |
| II | How do Goldbach barycentres, Sophie Germain pairs and consecutive gaps in Polignac’s conjecture change the sieve? |
| III | How do the four Landau problems fit together, from gaps between squares to prime values of polynomials? |
| IV | How does the period-24 cover for the prime Sierpiński coefficient $k=271129$ compare with Proth rows and the Pierpont exponent plane? |
| V | How do opposite divisor residues test the Erdős–Straus and Sierpiński unit fractions? How does the signed three-cube test depend on height? |
| VI | What does a compulsory factor hit cost for Mersenne and Fibonacci numbers? Which bounds extend to other strong divisibility sequences? |

### CH26 · Riemann, Robin and the layers of a primorial

The [chapter plan](Sessions/027.md) starts with Robin’s criterion for $n>5040$. Express each Euler factor of $\sigma(n)/n$ as a finite train of ones in its prime base. Organize superabundant records into nested primorial layers and compare the gain from each extra digit with its cost in $\log n$.

Specify the arithmetic volume and its Haar measure. Recover the exact divisor sum, then compare the error in the prime product with the loss from truncating the digit trains and the change in the size threshold. The prime number theorem gives $\log(p\#)\sim p$. The Riemann hypothesis requires the strict sign of the full comparison at every required input.

### CH27 · The Primorial Conjecture and Primorial Logic

The [preparation](Sessions/028.md) asks whether every logical question admits an arithmetic volume whose Haar measure gives the negentropy required by each answer. Begin with a pair of complementary costs. Derive a continuous degree of truth from counting and preserve the joint events needed by the logical connectives.

Use two readings of the same prime coordinates to compare continuous range with exact recovery of the witness set. Recover first-order quantifiers by ordered limits and test which costs survive changes of presentation. Separate the countable construction from the conjecture that a question can determine its own arithmetic experiment.

Close with [Primorial Logic](Sessions/028.1.md). Read successive arithmetic refinements as a filtration, track how the symmetry of the unresolved addresses shrinks and distinguish a conditional measure of truth from an answer stable under every continuation. Compare this proposal with Woodin’s work on invariance under forcing.

## Complete approved text

The following transcription includes the question, all eight book introductions and chapter briefs, the sequence table, the five prospective results and the detailed first assignment. It preserves the wording of the archive.

**User**

alright incorporate that but the focus of this session is really to use primorial theory to achieve deep results on Haarness especially for arithmetic volumes (eg the p;p^2 Legendre dinwod typically, but also arithmetic progressions etc

let's now rewrite the entire roadmap for a grand html manuscript (we won't output it just yet)

**Assistant**

## Primorial Theory — roadmap for the grand manuscript

**Coprime arithmetics, hereditary symmetries and the quantitative Haarness of arithmetic volumes**

I would now restructure the entire programme around a single principal objective:

Establish quantitative laws governing how much an arithmetic population can deviate from Haar equilibrium, even when its numerical volume is exponentially smaller than the ambient Primorial space.

The manuscript should not primarily be a treatise on Collatz, nor a collection of analogies with physics. It should be a constructive theory of arithmetic mixing in which Collatz supplied the original laboratory, μ-arithmetics supply the general machinery, and the Primorial tensor supplies the universal space.

The central application of this session will be the **Legendre window** $(p,p^2]$, generalized to arbitrary continuous intervals, arithmetic progressions, multidimensional arithmetic volumes and legally transported numerical populations.

The Noetherian, thermodynamic, fluid-mechanical and Diophantine perspectives should all serve that objective.

### I. The architecture of the manuscript

![Archive figure 36](Figures/Source/ARC-036.svg)

Figure 36. All fundamental mechanisms converge toward the quantitative control of actual arithmetic populations. The grand cooperation theorem is a research target.

I would divide the manuscript into eight books and twenty-four research prompts. Each prompt should produce a self-contained mathematical chapter, with definitions, lemmas, full proofs, exact formulas, illustrations, plain-English explanations and Lean formalization snippets.

The first books establish the language and mechanisms. The last three are the principal research contribution of this session.

## Book I — The universal geometry of Primorial Theory

*Establish the arithmetic space, its dimensionality and its recursive structure.*

#### 01 The Primorial matrix, tensor and fractal

Unify the three levels of arithmetic observation:

$$
\begin{aligned}\text{Matrix:}\quad&\Sigma_p(n)=(n\bmod q)_{q\leq p},\\\text{Tensor:}\quad&\Sigma_{p,\mathbf k}(n)=(n\bmod q^{k_q})_{q\leq p},\\\text{Fractal:}\quad&\widehat{\mathbb Z}=\prod_q\mathbb Z_q.\end{aligned}
$$

Establish compression and decompression by CRT, the exact self-similarity of cylinders, and the equivalence between dimensional extension and prime-power refinement at the level of their fibre decomposition.

Derive the recursive discrepancy-energy conservation law already identified in our discussion.

**Flagship result:** the hereditary Primorial fractal theorem.

#### 02 The divisor hypercube and its embedded symmetries

Develop the complete Boolean lattice of subprimorials, its extension to the prime-exponent lattice, independent CRT reflections, complementary divisors and nested subcubes.

Quantify how factors omitted from a subprimorial break its local mirror symmetry when embedded inside a larger arithmetic population.

Establish the Peano successor as a compound of independent prime-coordinate translations.

**Flagship result:** the Primorial symmetry algebra.

#### 03 μ-arithmetic and Diophantine potential

Introduce multi-unary arithmetics as alternative generative geometries of the integers.

Develop the Diophantine atlas of an integer through its admissible arithmetic constructions, word legality, ancestry cylinders, Gödel codes and relative polytope dimensionality.

Use the exact complexity inversions already discovered:

| Numerical family | SG | ACV |
|---|---|---|
| $2^m-1$ | One pure S-run | Potentially deep horizontal exploration |
| $V^t(1)$ | Maximally alternating address | 1-tope |
| 31 | 4 elementary actions | 38 X and 8 V |
| 27 | 4 elementary actions | 40 X and 8 V |

The objective is to understand how multiple descriptions of the same integer impose simultaneous Diophantine constraints.

**Flagship result:** the relative arithmetic dimensionality and complexity-inversion theorem.

## Book II — The elementary forces of Haarness

*Establish the microscopic mixing mechanisms.*

#### 04 Recursive spirality and orientation conservation

Develop the full relative spirality spectrum of each prime with respect to the others, at arbitrary prime-power precision.

Distinguish and connect additive rotation, multiplicative orientation, valuation isometry and reciprocal orientation characters.

Derive the exact spectral energy redistribution formulas when a new prime dimension is introduced, including incomplete fibres.

**Flagship result:** the recursive spirality and spectral redistribution theorem.

#### 05 The Chinese Central Theorem

Develop the CCT rigorously as a foundational theorem of Primorial Theory:

$$
\frac1{\pi(\sqrt n)}\sum_{q\leq\sqrt n}\left\{\frac nq\right\}\longrightarrow\frac12.
$$

Establish the stronger angular equidistribution statement, audit the exponential-sum proof and its proposed $O(n^{-1/48})$ rate, and seek improved bounds.

Generalize it to truncated prime spectra, consecutive prime bands, prime-power refinements and alternative cutoff functions.

Quantify CRT overshoot as a mechanism excluding persistent extremal pegging.

**Flagship result:** pointwise relative spectral Haarness and spin confinement.

This deserves its own chapter because it introduces a mixing law in the direction complementary to the ordinary CRT.

#### 06 The recursive Double Hypercube

Generalize the ACV decision and exchange hypercubes to arbitrary coprime dimensions.

Establish independent character cancellation, mixed-radix box factorizations, weighted cancellation through Laplace transforms and the inherited precision of legal suffixes.

Investigate the CCT contraction across complete divisor cubes and all their embedded subcubes:

$$
\overline{\mathscr D}\leq C d_0^{-\alpha}\prod_{q\in F}\frac{1+q^{-\alpha}}2.
$$

Seek stronger joint cancellation bounds than those obtained by applying each mechanism separately.

**Flagship result:** compounded arithmetic cancellation through independent symmetries.

## Book III — The dynamics of coprime arithmetic exploration

*Transform the elementary symmetries into constructive numerical populations.*

#### 07 The universal hereditary Baker correspondence

Develop the general affine Baker map

$$
w(x)=\frac{b^ex-d}{D},\qquad D=\prod_q q^{k_q}.
$$

Establish exact legality cylinders, ancestry cylinders, multidimensional valuation isometry and the Jacobian law

$$
J_w=\frac D{b^e}.
$$

Derive root-dependent phase-steering radii, finite-window regeneration and the transport of residual precision between different μ-arithmetics.

**Flagship result:** the hereditary coprime Baker theorem.

#### 08 The multidimensional Pascal–Muhammad vector field

Generalize the complementary ACV explorations to an arbitrary number of arithmetic directions.

Develop the multivariate operator

$$
\mathcal R=\left(I-\sum_i\xi_i\mathcal X_i-\nu\mathcal V\right)^{-1}
$$

and all its constrained expansions.

Establish the combinatorics of fixed-direction budgets, directional height expenditure, simplex multiplicities and mixed-dimensional exploration.

Connect the legal arithmetic paths to the Diophantine atlas of their endpoints.

**Flagship result:** the multidimensional Pascal–Muhammad equation.

#### 09 Generalized Fibonacci–Muhammad

Investigate the deterministic proliferation of opportunities for legal transport when the vertical or horizontal budget increases.

Generalize the ACV bound

$$
N_{v,r}(b)\geq4F_{v-3^{r+1}}+2(-1)^{v-3^{r+1}}
$$

to other μ-arithmetics, using their legal waiting costs.

Derive characteristic polynomials, growth constants, worst-case phase-access bounds and the cost of producing sufficiently many independent mixing witnesses.

**Flagship result:** exponential reproduction of arithmetic mixing opportunities.

## Book IV — Arithmodynamics

*Develop the entropy and statistical-mechanical interpretation.*

#### 10 The first and second principles

Define arithmetic entropy, spectral entropy, normalized Haarness, relative entropy and entropy capacity.

The first principle is CRT equilibrium:

$$
\mathcal S_{\max}(P)=\log P=\sum_{q\mid P}\log q.
$$

The second principle consists of exact entropy-production laws under mixing transformations:

$$
\mathcal S(\mathcal A_q\rho)-\mathcal S(\rho)=D_{\rm KL}(\rho\Vert\mathcal A_q\rho)\geq0.
$$

Distinguish entropy production from entropy conservation under permutations, and absolute entropy growth from normalized Haarness under dimensional refinement.

**Flagship result:** the fundamental laws of arithmodynamics.

#### 11 Pascal and Muhammad as thermodynamic transformations

Develop the arithmetic state space and its constrained transformations.

| Transformation | Constraint |
|---|---|
| Iso-X | Pascal |
| Iso-V | Muhammad |
| Iso-height | Compensated exchanges |
| Iso-precision | Phase permutations |
| Isoentropy | Measure-preserving transformations |

Construct partition functions, entropy derivatives, covariance matrices and exact relations between horizontal exploration, vertical expenditure and numerical occupation.

**Flagship result:** the arithmodynamic equations of state.

#### 12 Arithmetic path integrals and the principle of least action

Develop path sums over legal arithmetic words and prime-coordinate spin trajectories.

Establish the exact Pascal multiplicities, generalized spin partition functions, entropy actions, large-deviation estimates and gauge invariance under additive boundary corrections.

Investigate how the CCT constrains the actual numerical realization of the overwhelmingly fertile central pathways.

**Flagship result:** the Pascal–CCT path-integral theorem.

![Archive figure 37](Figures/Source/ARC-037.svg)

Figure 37. Schematic entropy profile: the center emerges as the most fertile macrostate of the arithmetic path ensemble.

## Book V — Conservation, vorticity and irreversibility

*Establish a common language for the cooperation of symmetries.*

#### 13 The Noetherian calculus of Primorial Theory

Build the complete dictionary of arithmetic symmetries, invariants, quasi-invariants and symmetry defects.

Develop the defect composition law

$$
\mathcal B_{gh}=g_*\mathcal B_h+\mathcal B_g
$$

and the orthogonal Noether–Hypercube decomposition

$$
\|f-1\|_2^2=\sum_{S\ne\varnothing}\|f_S\|_2^2.
$$

Determine exactly which quantities are conserved under refinement, legal transport, mirrors and changes of μ-arithmetic.

**Flagship result:** the discrete arithmetic conservation theorem.

#### 14 Gauss–Green and arithmetic fluid mechanics

Develop the discrete spin field, its vector potentials, higher-order finite differences, boundary currents, circulation and vorticity.

Use the CCT as an elementary spin-neutrality law and establish its integration along both integer and prime directions.

Extend the double-boundary theorem

$$
\Gamma(R)=\oint_{\partial R}\mathbf A\cdot d\ell
$$

to higher-dimensional arithmetic regions and legally transported packets.

Investigate where independent boundary currents cancel and where boundary defects accumulate.

**Flagship result:** the arithmetic Gauss–Green theorem.

#### 15 Irreversibility and hereditary mixingness

Combine Baker ergodicity, inverse initial-condition erasure, entropy production, hereditary phase contrast, spectral redistribution and sedimentation.

Develop quantitative laws governing the survival of acquired mixingness under subsequent arithmetic transformations.

The objective is to establish conditions under which a population cannot substantially demix, including the distinction between absolute balanced capacity and normalized discrepancy.

**Flagship result:** the protected arithmetic mixing theorem.

## Book VI — Quantitative Haarness of arithmetic volumes

**This is where the principal objective of the present session begins to dominate the manuscript.**

The previous five books are the machinery. This book establishes what that machinery can accomplish on actual numerical populations.

#### 16 The geometry of arithmetic volumes

Define an arithmetic volume more broadly than a continuous interval.

Include finite unions of intervals, arithmetic progressions, additive hypercubes, mixed-radix boxes, divisor subcubes, affine slices, legal Baker images and recursively generated μ-arithmetic populations.

For example, consider

$$
\mathcal V=\left\{a+\sum_{i=1}^{d}t_i h_i:0\leq t_i<L_i\right\}.
$$

Establish exact Fourier products, conditions for distinctness, occupancy multiplicities, effective directions and coprime surjectivity.

Investigate when several individually incomplete directions cooperate to fill an entire quotient.

**Flagship result:** the multidimensional arithmetic volume theorem.

#### 17 The multiscale boundary tensor

Develop the complete discrepancy tensor

$$
\mathscr E_p(\mathcal V)=\big(E_{Q_S}(\mathcal V)\big)_S
$$

and its decomposition into inherited, generated and transported boundary defects.

Use the existing exact boundary law as the elementary kernel:

$$
E_Q(L)=\frac{j(Q-j)}{LQ},\qquad j=L\bmod Q.
$$

For unions of disjoint coprime arithmetic progressions, for example, the elementary rail bound is

$$
E_Q(\mathcal V)\leq\frac{QM}{4|\mathcal V|},
$$

where $M$ is the number of progression rails.

The real objective is to improve the naive addition of their boundary errors by exploiting the Hypercube, mirror, spirality and Pascal–Muhammad structures of those rails.

**Flagship result:** the compounded boundary-energy theorem.

#### 18 The integrated CCT and arithmetic volume rigidity

Combine horizontal CCT confinement with vertical Primorial mixing and the Gauss–Green circulation theorem.

For a finite region $R$ of the relative Primorial matrix, investigate the sharpest version of

$$
\frac{|\Gamma(R)|}{|R|}\leq\min\{\text{horizontal defect},\text{vertical defect}\}.
$$

Generalize from spin to all angular sectors, moments, Fourier observables and suitably structured tensor observables.

Establish precisely which excessive volume discrepancies would contradict the pointwise CCT, and quantify the geometrical conditions under which this contradiction becomes effective.

**Flagship result:** the bidirectional arithmetic volume rigidity theorem.

#### 19 The grand cooperation of symmetries

This should be one of the most ambitious chapters.

Combine the mechanisms rather than merely compare their separate estimates:

- The Hypercube supplies independent cancellation.

- Pascal–Muhammad supplies enough legal pathways to realize the cancellation.

- Fibonacci–Muhammad supplies their deterministic proliferation.

- Baker geometry transports the acquired Haarness.

- The CCT constrains local spin accumulation.

- Gauss–Green accounts for the residual boundary.

- Noetherian identities track all conserved quantities.

Seek a constructive decomposition of arithmetic volumes into balanced packets whose uncovered or uncompensated boundary has explicitly controlled mass.

The key question is how much additional cancellation can be obtained when all the mechanisms cooperate.

**Flagship result:** the grand cooperation theorem of Primorial Theory.

## Book VII — The Legendre window and general short-window arithmetic

*The central application and mathematical test of the theory.*

#### 20 The Legendre window $(p,p^2]$

Let $P=\prod_{q\leq p}q,\quad I_p=(p,p^2]$. Then

$$
L=p^2-p,\qquad\log P\sim p,\qquad\frac LP\longrightarrow0.
$$

We already know that all individual prime marginals satisfy

$$
\max_{q\leq p}E_q(I_p)\leq\frac1{4(p-1)}.
$$

The task is to exploit the **entire theory**, not merely this elementary bound, to characterize the deepest achievable forms of Haarness inside the Legendre window.

Study angular Haarness, CCT centrality, all-order Fourier energy, local mirror defects, subprimorial projections, entropy, vorticity and joint correlations.

In particular, quantify the difference between the fixed prime cutoff $p$ of the window and the moving relative cutoff $\sqrt n$ of its constituent integers.

**Flagship result:** the Legendre window mixing theorem.

![Archive figure 38](Figures/Source/ARC-038.svg)

Figure 38. The Legendre window is large relative to every single prime direction but exponentially small relative to the complete Primorial tensor.

#### 21 The general short-window theorem

Generalize from the Legendre window to every translated interval

$$
I=[a,a+L),\qquad p\ll L\ll P,
$$

and to arithmetic progressions with specified coprimality properties.

Seek uniform bounds independent of the starting integer, with explicit dependence on the effective resolution, boundary geometry, number of active directions and arithmodynamic expenditure.

Develop the entire hierarchy of observable-dependent mixingness.

| Observation | Existing baseline |
|---|---|
| Single prime | $O(p/L)$ |
| Subprimorial $Q$ | $O(Q/L)$ |
| All-order Fourier RMS | $O(\sqrt{\log p/L})$ |
| Relative CCT angular discrepancy | $O(n^{-\alpha})$, subject to proof audit |
| Structured collective observables | Bounds from their interaction coefficients |

The objective is to strengthen these baselines through actual cooperation theorems.

**Flagship result:** the uniform short-window Primorial theorem.

#### 22 Taboo spectra and collective arithmetic observables

Apply the established mixing geometry to forbidden-residue menus, coprimality, simultaneous divisibility conditions and sieve-like populations.

Use the exact correlation formula

$$
C(h)=\prod_{q\leq p}\left(1-\frac{2\nu_q-c_q(h)}q\right)
$$

and develop its higher-order analogues.

Determine which collective observables inherit the strong local Haarness, which require deeper joint resolution, and how the cooperation of symmetries controls their errors.

The zero-taboo Legendre window supplies an indispensable exact benchmark:

$$
\frac{\pi(p^2)-\pi(p)}{(p^2-p)\prod_{q\leq p}(1-1/q)}\longrightarrow\frac{e^\gamma}{2}.
$$

The theory must explain this surviving relative sieve bias while simultaneously explaining vanishing marginal discrepancy. Both phenomena belong to the same arithmetic geometry.

**Flagship result:** the collective spectral rigidity theorem.

## Book VIII — Synthesis and the master theorem

#### 23 The master theorem of arithmetic Haarness

Synthesize the preceding chapters into a general theorem expressing arithmetic discrepancy as a function of:

$$
\boxed{\mathscr E=\mathscr E(\text{volume},\text{resolution},\text{boundary},\text{symmetry},\text{precision},\text{expenditure}).}
$$

The aim is to obtain a family of sharp quantitative envelopes for arithmetic populations, rather than one scalar bound that conceals the underlying geometry.

The theorem should cover continuous intervals, progressions, additive volumes, nested subspaces, divisor hypercubes and legally transported μ-arithmetic populations.

It should also specify how the individual mechanisms compound and how their defects propagate under subsequent transformations.

**Flagship result:** the general Primorial Haarness theorem.

#### 24 Applications, exact limits and research frontier

Collect the strongest applications to prime distributions, sieve theory, Diophantine rigidity, mixed-radix dynamics and the original Collatz framework.

Return to the distinction between numerical occupation and phase occupation, and compare the general theory with the exact ACV Hurwitz equilibrium criterion.

Present a final inventory separating proved general laws, quantitative bounds, conditional applications and new conjectures.

## The twenty-four-prompt research sequence

| Book | Prompts | Subjects |
|---|---|---|
| I · Universal arithmetic geometry | 1–3 | Primorial fractal; divisor hypercube; μ-arithmetic and Diophantine potential |
| II · Elementary forces | 4–6 | Recursive spirality; Chinese Central Theorem; recursive Double Hypercube |
| III · Coprime dynamics | 7–9 | Hereditary Baker correspondence; Pascal–Muhammad vector field; Fibonacci–Muhammad proliferation |
| IV · Arithmodynamics | 10–12 | First and second principles; iso-X and iso-V transformations; arithmetic path integrals |
| V · Conservation laws | 13–15 | Noetherian calculus; Gauss–Green vorticity; irreversible mixingness |
| VI · Arithmetic volumes | 16–19 | Geometry of arithmetic volumes; multiscale boundary tensor; integrated CCT; grand cooperation theorem |
| VII · Short-window applications | 20–22 | Legendre window; general short-window theorem; taboo spectra |
| VIII · Synthesis | 23–24 | Master Haarness theorem; applications and exact limits |

### The five prospective crown jewels

If the programme succeeds, I would expect the grand manuscript's most important contributions to be these five results.

| Theorem | Contribution |
|---|---|
| Hereditary Primorial fractal | A universal recursive arithmetic geometry |
| Chinese Central Theorem | Pointwise atoms of angular Haarness |
| Multidimensional Baker–Pascal–Muhammad | Constructive transport and proliferation of mixing |
| Grand cooperation theorem | Quantitative cancellation through cooperating symmetries |
| Arithmetic volume rigidity theorem | Uniform multiscale discrepancy control |

The last two are the main research targets of this session. They should not simply restate CRT or existing finite-cycle boundary estimates.

The manuscript must preserve a precise definition of what it means for a volume to be Haar: full joint total variation cannot vanish for an interval with $L/P\to0$, whereas marginal, angular, spectral-average and suitably structured observable discrepancies can be extremely small. The objective is to characterize and tighten those achievable forms of Haarness using the entire constructive machinery.

## What we should do next

I would begin with the hereditary fractal theorem, but **integrate the boundary and conservation calculus from the very first prompt**. That prevents us from spending several chapters developing abstract structures without connecting them to arithmetic volumes.

### Prompt 1 — The hereditary Primorial fractal and its conservation laws

Develop a unified, context-free elementary foundation of Primorial Theory.

Establish the Primorial matrix, prime-power tensor, infinite divisor lattice, CRT compression, independent coordinate symmetries and hereditary cylinder embeddings.

Show that the same refinement operation introduces new prime dimensions or deepens existing ones. Connect this geometry to universal word legality, Gödel numbering and the affine Baker correspondence of μ-arithmetics.

Derive exact recursive laws for population counts, Fourier energy, Shannon entropy, symmetry defects and boundary charges. In particular, determine what is conserved, what is redistributed and what new defect is introduced at every refinement.

From the beginning, formulate these results for actual finite arithmetic populations, including continuous intervals, arithmetic progressions and multidimensional additive volumes.

Use the existing compendium and all developments of this session, without external research. Give definitions, numbered lemmas, complete elementary proofs, coloured figures, exact examples, plain-English explanations and Lean verification snippets. Do not output an HTML manuscript yet.

This roadmap incorporates all five supplied documents and our subsequent conceptual developments. It is a research architecture, not yet a claim that every prospective theorem has been established. In particular, the quantitative CCT proof needs a dedicated audit, and the grand cooperation theorem requires explicit numerical packet constructions rather than abstract symmetry alone.

The guiding ambition throughout should remain:

**How much of the arithmetic equilibrium of the infinite Primorial fractal is already forced to manifest itself inside a finite arithmetic volume?**
