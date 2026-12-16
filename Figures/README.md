# Coloured mathematical figures

[The asset register](../Sources/assets.tsv) locates every imported SVG by source, anchor, ordinal and byte range. To find the original caption, follow the corresponding source section. The 39 archive SVGs reproduce the handoff illustrations. Some depict plans or workflow.

[The progression plate](Original/CRT-progression.svg) is a new editorial example for GEN.P01, generated from integer counts by [plate.py](../Tools/plate.py). A teal point marks a first visit. A second point marks a repeat. These are visit counts, separate from ACV residue colours.

![One progression at three resolutions](Original/CRT-progression.svg)

DIA Figure 3 is an HTML and CSS bar in [L30](../Sources/ACV_Diagonal_Hypercubes_and_Hurwitz_Compounding_V2_Illustrated.html#l30). Its data and original markup are preserved. The 53 DIA SVGs account for the other illustrations. Standalone copies add an SVG namespace where needed and restore the case of viewBox on PFM’s five appendix images. Source bytes are unchanged.

For new plates use a permanent chapter and figure ID, a viewBox, a unique title and description, a caption, text or shape cues in addition to colour and sufficient contrast. Put each plate under Original. Include the data or a reproducible generator for quantitative diagrams. Use the [notation palette](../Foundations/NOTATION.md) for ACV colours and specify the statistic, population, quotient and weight.

## Chapter 1 · Refinement and transport

All nine [chapter figures](../Chapters/CH01.md) have a 1000 by 560 viewBox. [The generator](../Tools/ch01_figures.py) computes the arithmetic locally. Run `python3 -B Tools/ch01_figures.py` to compare each saved file with a new rendering. For an intentional revision to these plates, the same command with `--write` updates the nine SVGs.

| Plate | Mathematical content |
|---|---|
| [1.1](Original/CH01-01.svg) | The Legendre window for 5 at four resolutions. Each bar is a residue count. |
| [1.2](Original/CH01-02.svg) | The same three parents split at 6 and 9. Dots count visits. |
| [1.3](Original/CH01-03.svg) | Squared coefficients for an interval of length five. |
| [1.4](Original/CH01-04.svg) | Two additive boxes, with a collision in the first. |
| [1.5](Original/CH01-05.svg) | Three squared corner differences in one parent. |
| [1.6](Original/CH01-06.svg) | Scaled energy and information for lengths 1 through 60. The rings mark exact zeroes. |
| [1.7](Original/CH01-07.svg) | Three input and output subcells of the AC word. Colours trace the residual parameter. |
| [1.8](Original/CH01-08.svg) | The first nine ticks and the first three legal AC launches from 1. Colours distinguish launches. |
| [1.9](Original/CH01-09.svg) | Two ternary digits and the binary code 13. Blue and green indicate the first actions A and C, red indicates a blocked start, and navy highlights AC. |

Figures 1.1–1.6 use uniform visits. Figures 1.7–1.9 use the coordinate $u=(x+1)/2$ on the indicated cells. No physical endpoint weights enter these diagrams.

## Chapter 2 · Local and ambient mirrors

The [Chapter 2 generator](../Tools/ch02_figures.py) checks the finite counts and rebuilds the SVG text in memory. Run `python3 -B Tools/ch02_figures.py` to compare the nine plates. Append `--write` to save a deliberate revision. The plots and diagrams are self-contained.

| Plate | Mathematical content |
|---|---|
| [2.1](Original/CH02-01.svg) | Common residues and six lost visits for the midpoint mirror on the 3-coordinate of the window 6 through 25. |
| [2.2](Original/CH02-02.svg) | A face of the divisor cube of 30 and two nested squares in the divisors of 12. |
| [2.3](Original/CH02-03.svg) | The Peano walk and its conjugate by a single mirror. |
| [2.4](Original/CH02-04.svg) | Ordered matching pairs for lengths 20 and 10. |
| [2.5](Original/CH02-05.svg) | All 30 integer losses for each complementary factor pair. The bars at length 20 are navy. |
| [2.6](Original/CH02-06.svg) | The fraction of disjoint complementary pairs, by exact odd-divisor enumeration. |
| [2.7](Original/CH02-07.svg) | Three nonempty mirror parity components for the Legendre window at 5. |
| [2.8](Original/CH02-08.svg) | Period sums in the counting norm, grouped by exact conductor and parity. |
| [2.9](Original/CH02-09.svg) | The length-two word cube and the V orbit modulo nine. The first actions A and C are blue and green. |

The window diagrams count each observation once. The ACV diagram uses formal launches, including the root loop, without a numerical height cutoff.

## Chapter 3 · μ-arithmetic and Diophantine potential

[The plate generator](../Tools/ch03_figures.py) reconstructs the eleven SVGs for [Chapter 3](../Chapters/CH03.md). Run `python3 -B Tools/ch03_figures.py` to compare them with the current data. Add `--write` to regenerate these plates. Their mathematical data are integers. The height plot and the comparison of slopes use real coordinates only for drawing.

| Plate | Mathematical content |
|---|---|
| [3.1](Original/CH03-01.svg) | SG and ACV dimensions for all eight positive odd five-bit targets. Each row has its own scale. |
| [3.2](Original/CH03-02.svg) | Common image progressions for S and VA, followed by the rooted comparison with SS. |
| [3.3](Original/CH03-03.svg) | The first seven rows by number of SG runs and the two words at the extremes of row four. |
| [3.4](Original/CH03-04.svg) | The deleted C loop in the two full reverse blocks of VA. |
| [3.5](Original/CH03-05.svg) | All 48 actions reaching 27 via 31, with the peak at 3077. Blue marks A, green C and violet V. |
| [3.6](Original/CH03-06.svg) | Maximum depth, maximizing endpoint and row cardinality for exact V costs through eight. |
| [3.7](Original/CH03-07.svg) | The two A steps from 341 through 227 to 151, with binary runs grouped. |
| [3.8](Original/CH03-08.svg) | Least exponent frequencies over the 162 unit classes modulo 243 and the AV block at 41. |
| [3.9](Original/CH03-09.svg) | Exact dimensions on the initial V ray and dimension versus binary length bound on the path through 31. |
| [3.10](Original/CH03-10.svg) | Two exponent periods meet at 37. The same exponent 74 forces both digit patterns. |
| [3.11](Original/CH03-11.svg) | Minimum total exponents for groups of nine moves. Dots mark bars shorter than two pixels. |

## Chapter 4 · Recursive spirality and orientation conservation

The [geometry generator](../Tools/ch04_geometry.py) reproduces Figures 4.1–4.5 and 4.12–4.16 from integer data. The [spectral generator](../Tools/ch04_spectra.py) evaluates the finite formulas of [Chapter 4](../Chapters/CH04.md) for Figures 4.6–4.11. The percentages and finite amplitudes shown on the plates are rounded. Run each script with Python 3 to compare, or add `--write` to rebuild its own plates.

| Figure | Reading the figure |
|---|---|
| [4.1](Original/CH04-01.svg) | Centred steps of 13 at two precisions on each of four prime axes. |
| [4.2](Original/CH04-02.svg) | Unit orbit lengths of multiplication by 3 at powers of 11 and 2. |
| [4.3](Original/CH04-03.svg) | Opposite-pair flips and the two complementary counts for 3 and 7. |
| [4.4](Original/CH04-04.svg) | The three six-cycles of the dual CRT relabelling modulo 21. |
| [4.5](Original/CH04-05.svg) | Ternary phases modulo 27 in the occupied slices at modulus 109 on the initial ray and the A and AA columns. |
| [4.6](Original/CH04-06.svg) | Five old directions and three extensions each, before and after the length-six boundary. |
| [4.7](Original/CH04-07.svg) | The normalized branch weights and the four moments on the chord at three sevenths of a turn. |
| [4.8](Original/CH04-08.svg) | One more integer extinguishes the +3 branch. The strongest surviving branch is −4. |
| [4.9](Original/CH04-09.svg) | All three signed moments and their scaled product at lengths six, seven and eight. |
| [4.10](Original/CH04-10.svg) | The restriction stays at 3 modulo 7 as each of three branches divides into two. |
| [4.11](Original/CH04-11.svg) | Seventeen integer masses on a logarithmic scale. The folded totals include the complete tails. |
| [4.12](Original/CH04-12.svg) | A single backward tick at 11, a forward tick at 13 and all nine pairs of inputs modulo 27. |
| [4.13](Original/CH04-13.svg) | All three turns on 27 ticks and the first four offsets from the middle on 2,187 ticks. |
| [4.14](Original/CH04-14.svg) | Tick numbers and integer residues for the first two failures of semicircle containment. |
| [4.15](Original/CH04-15.svg) | Width of the two runs at depth 90, using all 91 positions. |
| [4.16](Original/CH04-16.svg) | All five A moves starting at the literal integer 485. |
| [4.17](Original/CH04-17.svg) | All 26 pure outputs from launches 1 through 27, regenerated by the [phase certificate](../Certificates/ch04_phasecomb.py). |
| [4.18](Original/CH04-18.svg) | Relative rotations between the 27 labelled rays, from the [matrix certificate](../Certificates/ch04_matrix.py). |
| [4.19](Original/CH04-19.svg) | The first 27 signed launches, their output phases and the all-depth dyadic bounds, from the [two-root certificate](../Certificates/ch04_roots.py). |

## Chapter 5 · The Chinese Central Theorem

The [row generator](../Tools/ch05_rows.py) covers Figures 5.1–5.6, the [Fourier generator](../Tools/ch05_analysis.py) covers 5.7–5.9 and the [dual and digit generator](../Tools/ch05_dual.py) covers 5.10–5.12. The [half-turn calculation](../Tools/ch05_half_turn.py) gives Figure 5.13. Run the scripts without arguments to compare the saved plates, or with `--write` to rebuild them. [Chapter 5](../Chapters/CH05.md) gives the underlying calculations.

| Figure | Reading the figure |
|---|---|
| [5.1](Original/CH05-01.svg) | At 209 the square-root cutoff includes two primes beyond the four prescribed last ticks. |
| [5.2](Original/CH05-02.svg) | The two means at 49 differ by the effect of one neutral observation. |
| [5.3](Original/CH05-03.svg) | At 1000 the upper and lower extrema together measure the largest interval error. |
| [5.4](Original/CH05-04.svg) | The complete odd-prime spin path at 100,000,001. |
| [5.5](Original/CH05-05.svg) | Individual layers and the pooled prime powers under a single modulus ceiling. |
| [5.6](Original/CH05-06.svg) | Three limiting regimes for the first digit as the prime cutoff changes. |
| [5.7](Original/CH05-07.svg) | The shifts that control the extrema of the counting error despite jumps. |
| [5.8](Original/CH05-08.svg) | Intersecting two clipped product intervals after a shift. |
| [5.9](Original/CH05-09.svg) | Equal and unequal fractions in the same frequency cell. |
| [5.10](Original/CH05-10.svg) | Two integer slopes contribute stationary points for the wave with numerator 512. |
| [5.11](Original/CH05-11.svg) | Comparison of derivative orders in the leading dual estimate. |
| [5.12](Original/CH05-12.svg) | All 24 boxes for normalized digit triples and angles at the same 1,229 primes. |
| [5.13](Original/CH05-13.svg) | A semicircle of excess prime mass at four finite ratios, with a telescoping tail bound. |

## Chapter 6 · The recursive Double Hypercube

[Chapter 6](../Chapters/CH06.md) uses four generators. [Geometry](../Tools/ch06_geometry.py) covers Figures 6.1–6.3, [transport](../Tools/ch06_transport.py) covers 6.4, 6.6 and 6.7, [physical weights](../Tools/ch06_physical.py) covers 6.5, 6.9 and 6.10 and [boundaries](../Tools/ch06_boundary.py) covers 6.8, 6.11 and 6.12. Run without arguments to verify the plates. Use the `--write` option to regenerate them.

| Figure | Reading the figure |
|---|---|
| [6.1](Original/CH06-01.svg) | Four decision patterns with nine timings each. Every line gives all three colours at 28 V actions. |
| [6.2](Original/CH06-02.svg) | Three independent coordinates give the 30 cells of the product. |
| [6.3](Original/CH06-03.svg) | Nine reached pairs cover all 18 odd residues modulo 36. |
| [6.4](Original/CH06-04.svg) | The legal suffix maps the selected indices to another full cycle modulo 15. |
| [6.5](Original/CH06-05.svg) | The 75-tick choice changes only the residue modulo three and the 15-tick choice changes only the residue modulo five. |
| [6.6](Original/CH06-06.svg) | One extra trit makes both vertices legal under C and keeps the final change visible. |
| [6.7](Original/CH06-07.svg) | Three parent colours and 27 labelled outputs supply three copies of every class modulo nine. |
| [6.8](Original/CH06-08.svg) | A step weight separates two equally balanced periods. |
| [6.9](Original/CH06-09.svg) | Bounds for the maximum colour share at three through seven primitive binary switches. |
| [6.10](Original/CH06-10.svg) | Relative errors on two lines and the full AA timing square at the same cost. |
| [6.11](Original/CH06-11.svg) | Measured discrepancies above five with 2, 3 and 7 free. |
| [6.12](Original/CH06-12.svg) | All 729 coordinate faces of the divisor cube of 30,030, grouped by dimension. |

## Chapter 7 · The universal hereditary Baker correspondence

[Chapter 7](../Chapters/CH07.md) uses [shared plate settings](../Tools/ch07_plate.py). Each generator listed below verifies its saved figures when run without arguments. Use the option `--write` to reproduce them.

| Figure | Generator | Reading the figure |
|---|---|---|
| [7.1](Original/CH07-01.svg) | [Seams](../Tools/ch07_seams.py) | Every third odd input survives the two actual divisions. |
| [7.2](Original/CH07-02.svg) | [Seams](../Tools/ch07_seams.py) | Two arithmetic systems join at a common stride of six. |
| [7.3](Original/CH07-03.svg) | [Windows](../Tools/ch07_windows.py) | Moving a fixed budget across a letter preserves either 15 or three output classes. |
| [7.4](Original/CH07-04.svg) | [Grid](../Tools/ch07_grid.py) | Wait pairs before A and C give all 27 intermediate and final phase pairs. |
| [7.5](Original/CH07-05.svg) | [Steering](../Tools/ch07_steering.py) | First waits for the 24 joint targets from root 1. |
| [7.6](Original/CH07-06.svg) | [Steering](../Tools/ch07_steering.py) | Times for all 27 root phases when only three binary digits are requested. |
| [7.7](Original/CH07-07.svg) | [Descent](../Tools/ch07_descent.py) | One denominator changes position and separates a second dense tree. |
| [7.8](Original/CH07-08.svg) | [Windows](../Tools/ch07_windows.py) | Labelled and projected masses for the same five inputs. |
| [7.9](Original/CH07-09.svg) | [Windows](../Tools/ch07_windows.py) | Exact binomial tails for 16, 64 and 256 decisions. |
| [7.10](Original/CH07-10.svg) | [Inverse](../Tools/ch07_inverse.py) | After three inverse steps modulo three each column has 63 common units out of 64. |
| [7.11](Original/CH07-11.svg) | [Inverse](../Tools/ch07_inverse.py) | Scaled total variation repeats after nine steps. The shared-itinerary failure follows a different law. |

## Chapter 8 · The multidimensional Pascal–Muhammad vector field

[Chapter 8](../Chapters/CH08.md) uses [shared plate settings](../Tools/ch08_plate.py). Each generator verifies the saved figures without arguments. Use `--write` to reproduce them.

| Figure | Generator | Reading |
|---|---|---|
| [8.1](Original/CH08-01.svg) | [Directions](../Tools/ch08_directions.py) | Cutting at X or at V reconstructs the same two legal paths. |
| [8.2](Original/CH08-02.svg) | [Directions](../Tools/ch08_directions.py) | Only two of twenty placements survive from the reduced root. |
| [8.3](Original/CH08-03.svg) | [Phase census](../Tools/ch08_phasecensus.py) | The 27 input phases account for 125 legal prefixes of length three. |
| [8.4](Original/CH08-04.svg) | [Phase census](../Tools/ch08_phasecensus.py) | Counting exactly five Vs gives five births at depth three. A ceiling gives ten. |
| [8.5](Original/CH08-05.svg) | [Dual counts](../Tools/ch08_dual.py) | At depth three one V produces 24 incidences across twenty phases. |
| [8.6](Original/CH08-06.svg) | [Dual counts](../Tools/ch08_dual.py) | The reference weights balance at exponents one and two. |
| [8.7](Original/CH08-07.svg) | [Height](../Tools/ch08_heights.py) | The ordered heights of launches bound the physical loss on the way to 51. |
| [8.8](Original/CH08-08.svg) | [Height](../Tools/ch08_heights.py) | The path to 51 passes through 77. A second example tracks the last A in a 52-bit band. |
| [8.9](Original/CH08-09.svg) | [Mixed budgets](../Tools/ch08_mixed.py) | The two orders reach zero modulo 15 for the first time at different budgets. |
| [8.10](Original/CH08-10.svg) | [Mixed budgets](../Tools/ch08_mixed.py) | One overlap in each phase reduces 225 addresses to 224 integers. |
| [8.11](Original/CH08-11.svg) | [Atlas](../Tools/ch08_atlas.py) | Two orders lead from 30 to 67. Domino placements count the longer addresses. |
| [8.12](Original/CH08-12.svg) | [Atlas](../Tools/ch08_atlas.py) | The SG and ACV charts give two descriptions of 31 and 27. |
| [8.13](Original/CH08-13.svg) | [Binary bands](../Tools/ch08_banderror.py) | The depth-two A minus C count repeats after 54 bits. The scaled weight difference approaches a periodic profile. |
| [8.14](Original/CH08-14.svg) | [Renewal](../Tools/ch08_renewal.py) | At exponent 9/8 the 34 and 35 percent hypotheses lie on opposite sides of the limiting cutoff in (48). |

## Chapter 9 · Generalized Fibonacci–Muhammad

[Chapter 9](../Chapters/CH09.md) uses [shared plate settings](../Tools/ch09_plate.py). Each generator verifies the saved figures without arguments. Use `--write` to reproduce them.

| Figure | Generator | Reading |
|---|---|---|
| [9.1](Original/CH09-01.svg) | [Mountain](../Tools/ch09_mountain.py) | Eight lists each supply all three final phases. |
| [9.2](Original/CH09-02.svg) | [Mountain](../Tools/ch09_mountain.py) | The original six depth contributions add to 222 at excess budget ten. |
| [9.3](Original/CH09-03.svg) | [Waiting costs](../Tools/ch09_costs.py) | A common period of fifteen produces a recurrence with nine lags counted with multiplicity. |
| [9.3a](Original/CH09-03a.svg) | [Charge windows](../Tools/ch09_windows.py) | The same count at two adjacent budgets gives different limits after normalization. |
| [9.4](Original/CH09-04.svg) | [Waiting costs](../Tools/ch09_costs.py) | Two final directions yield 48,011 births per phase modulo 15. |
| [9.5](Original/CH09-05.svg) | [Ranked waits](../Tools/ch09_rank.py) | Saving one tick on the earlier legal move changes the growth rate. |
| [9.6](Original/CH09-06.svg) | [Ranked waits](../Tools/ch09_rank.py) | The distance between the two launches controls the worst wait. |
| [9.7](Original/CH09-07.svg) | [Phase lift](../Tools/ch09_lift.py) | Each of nine parents can be assigned a different output at a total cost of eighteen Vs. |
| [9.8](Original/CH09-08.svg) | [Phase lift](../Tools/ch09_lift.py) | Three successive blocks supply 3, 9 and 27 possible phases. |
| [9.9](Original/CH09-09.svg) | [Extremum](../Tools/ch09_extremum.py) | The deepest birth is unique through twelve Vs. Two maximize depth at thirteen. |
| [9.10](Original/CH09-10.svg) | [Extremum](../Tools/ch09_extremum.py) | Two mirror rails and the path through 121 to 27. |
| [9.11](Original/CH09-11.svg) | [Birth potential](../Tools/ch09_potential.py) | Nine local inequalities generate an all-depth lower bound. |
| [9.12](Original/CH09-12.svg) | [Mixing radius](../Tools/ch09_radius.py) | Two sufficient height estimates for counting discrepancy at fixed accuracy. |
| [9.13](Original/CH09-13.svg) | [Vertical cuts](../Tools/ch09_cuts.py) | Two prefix labels each supply the same complete table of ordered trit readings. |
| [9.14](Original/CH09-14.svg) | [Vertical cuts](../Tools/ch09_cuts.py) | The least V budgets covering all targets when eight X actions are available. |
| [9.15](Original/CH09-15.svg) | [Geometry](../Tools/ch09_geometry.py) | The two-V ceiling has nine endpoints in six horizontal run coordinates. |
| [9.16](Original/CH09-16.svg) | [Geometry](../Tools/ch09_geometry.py) | The triangular prism contains eighteen legal sites and six forbidden ones. |
| [9.17](Original/CH09-17.svg) | [Conics](../Tools/ch09_conics.py) | The two parabolas meet orthogonally at the cell of VAVC. |
| [9.18](Original/CH09-18.svg) | [Conics](../Tools/ch09_conics.py) | Occupied and empty intersections through five of each action. |
| [9.19](Original/CH09-19.svg) | [Launches](../Tools/ch09_orthogonal.py) | Changing horizontal spacing along the nine-V diagonals. |
| [9.20](Original/CH09-20.svg) | [Launches](../Tools/ch09_orthogonal.py) | Perpendicular launches and the first missing sites. |
| [9.21](Original/CH09-21.svg) | [Launches](../Tools/ch09_orthogonal.py) | Nine successive budgets in three groups. |
| [9.22](Original/CH09-22.svg) | [Row phases](../Tools/ch09_rowphases.py) | The two endpoints with one V give four births per phase modulo three. |
| [9.23](Original/CH09-23.svg) | [Phase fold](../Tools/ch09_fold.py) | Two daughter arcs from 1 visit the 27 ticks once each. |
| [9.24](Original/CH09-24.svg) | [Steering](../Tools/ch09_steering.py) | Two chosen waits chain the 6,561 ticks. |
| [9.25](Original/CH09-25.svg) | [Steering](../Tools/ch09_steering.py) | Sharp universal ceilings and the last horizontal action. |
| [9.26](Original/CH09-26.svg) | [Phase fold](../Tools/ch09_fold.py) | The sharp 13-V split on the 27-wheel from 1. |
| [9.27](Original/CH09-27.svg) | [Iterated folds](../Tools/ch09_roll.py) | The three seventh trits on one path. |
| [9.28](Original/CH09-28.svg) | [Iterated folds](../Tools/ch09_roll.py) | Phase coverage under increasing X and V ceilings. |
| [9.29](Original/CH09-29.svg) | [Iterated folds](../Tools/ch09_roll.py) | Repeated reversal in a signed base-four count. |
| [9.30](Original/CH09-30.svg) | [Iterated folds](../Tools/ch09_roll.py) | Three groups fill fifteen trits at a fixed V count. |
| [9.31](Original/CH09-31.svg) | [Horizontal flights](../Tools/ch09_flight.py) | Three early representatives force one branch through 121. |
| [9.32](Original/CH09-32.svg) | [Horizontal flights](../Tools/ch09_flight.py) | How the layer index travels from a ternary class to a binary class. |
| [9.33](Original/CH09-33.svg) | [Horizontal flights](../Tools/ch09_flight.py) | Multiplicity at a prescribed depth through 31 and 27. |
| [9.34](Original/CH09-34.svg) | [Horizontal flights](../Tools/ch09_flight.py) | All output phases remain after a prescribed ending. |
| [9.35](Original/CH09-35.svg) | [Horizontal flights](../Tools/ch09_flight.py) | The short tail, the long family and the worst starting point. |

## Chapter 10 · The first and second principles

[Chapter 10](../Chapters/CH10.md) uses [shared plate settings](../Tools/ch10_plate.py). Run each generator without arguments to verify the plates. Use `--write` to reproduce them.

| Figure | Generator | Reading |
|---|---|---|
| [10.1](Original/CH10-01.svg) | [First](../Tools/ch10_first.py) | Address, value and spectrum carry different information. |
| [10.2](Original/CH10-02.svg) | [First](../Tools/ch10_first.py) | Equal marginals allow a sharp joint defect modulo six. |
| [10.3](Original/CH10-03.svg) | [Refine](../Tools/ch10_refine.py) | Two populations can move in opposite directions under one refinement. |
| [10.4](Original/CH10-04.svg) | [Refine](../Tools/ch10_refine.py) | One hundred integers observed through six Primorials. |
| [10.5](Original/CH10-05.svg) | [Mix](../Tools/ch10_mix.py) | Conditional ternary averaging restores product Haar. |
| [10.6](Original/CH10-06.svg) | [Mix](../Tools/ch10_mix.py) | Partial flips test the exact production identity. |
| [10.7](Original/CH10-07.svg) | [Schedule](../Tools/ch10_schedule.py) | Two orders distribute the same total production differently. |
| [10.8](Original/CH10-08.svg) | [Schedule](../Tools/ch10_schedule.py) | Recording and pooling the direction choices give different decay rates. |
| [10.9](Original/CH10-09.svg) | [Capacity](../Tools/ch10_capacity.py) | The two-V population keeps the balanced core while entropy falls. |
| [10.10](Original/CH10-10.svg) | [Capacity](../Tools/ch10_capacity.py) | Fixed occupancy floors bound both relative entropies. |
| [10.11](Original/CH10-11.svg) | [Baker](../Tools/ch10_baker.py) | The joint experiment reweights its input rows. |
| [10.12](Original/CH10-12.svg) | [Baker](../Tools/ch10_baker.py) | The AA branch amplifies a last-trit imbalance by 9/4 in relative entropy. |
| [10.13](Original/CH10-13.svg) | [Census](../Tools/ch10_census.py) | Input bias persists above the phase-mean threshold. |
| [10.14](Original/CH10-14.svg) | [Occupancy](../Tools/ch10_occupancy.py) | Pure launches from the signed roots on the 27-tick wheel. |
| [10.15](Original/CH10-15.svg) | [Occupancy](../Tools/ch10_occupancy.py) | The two 59,049-cell histograms and their limiting distribution. |
| [10.16](Original/CH10-16.svg) | [Occupancy](../Tools/ch10_occupancy.py) | Vertical means and the fixed-window variance limit. |

### Chapter 8 · Launch heights

| Figure | Reproduce | Content |
|---|---|---|
| [8.15](Original/CH08-15.svg) | [Launch counts](../Certificates/ch08_launches.py) | All pure lengths in eighteen high bands and exact two-action counts at intervals of 54 bits. |
| [8.16](Original/CH08-16.svg) | [Launch counts](../Certificates/ch08_launches.py) | The VC and VCA choices transfer the class 3 modulo nine to births exactly two bits higher. |

## Chapter 11 · Pascal and Muhammad as thermodynamic transformations

The [sixteen plates](../Chapters/CH11.md) share [type and colour settings](../Tools/ch11_plate.py). Run each generator without options to compare with the stored plates or use `--write` to reproduce them.

| Figure | Generator | Content |
|---|---|---|
| [11.1](Original/CH11-01.svg) | [Gibbs](../Tools/ch11_gibbs.py) | The reduced box with two X and two V steps. |
| [11.2](Original/CH11-02.svg) | [Gibbs](../Tools/ch11_gibbs.py) | The smallest budgets that identify all four prices. |
| [11.3](Original/CH11-03.svg) | [Exchange](../Tools/ch11_exchange.py) | Compensated heights and a complete phase permutation. |
| [11.4](Original/CH11-04.svg) | [Exchange](../Tools/ch11_exchange.py) | Concentration near the first available wait. |
| [11.5](Original/CH11-05.svg) | [Mean](../Tools/ch11_mean.py) | The two directions in the phase-averaged law. |
| [11.6](Original/CH11-06.svg) | [Mean](../Tools/ch11_mean.py) | Entropy of the digits selecting the starting phase. |
| [11.7](Original/CH11-07.svg) | [Pascal](../Tools/ch11_pascal.py) | How each independent waiting slot suppresses phase error. |
| [11.8](Original/CH11-08.svg) | [Pascal](../Tools/ch11_pascal.py) | A cubic response for AC and quartic cancellation for AA. |
| [11.9](Original/CH11-09.svg) | [Physical](../Tools/ch11_physical.py) | The strict physical rectangle comparison. |
| [11.10](Original/CH11-10.svg) | [Physical](../Tools/ch11_physical.py) | Successive boundary orders and a residual covariance. |
| [11.11](Original/CH11-11.svg) | [Muhammad](../Tools/ch11_muhammad.py) | Exact fixed-V rows and horizontal tails. |
| [11.12](Original/CH11-12.svg) | [Muhammad](../Tools/ch11_muhammad.py) | Two sign changes in the six-to-seven V response. |
| [11.13](Original/CH11-13.svg) | [Flux](../Tools/ch11_flux.py) | Outgoing mass at three reached integers. |
| [11.14](Original/CH11-14.svg) | [Flux](../Tools/ch11_flux.py) | The two budget cuts and local parent entropy. |
| [11.15](Original/CH11-15.svg) | [Pressure](../Tools/ch11_pressure.py) | The complete first-crossing cut at 128. |
| [11.16](Original/CH11-16.svg) | [Pressure](../Tools/ch11_pressure.py) | Selecting all three phases in one height window. |

## Chapter 12 · Arithmetic path integrals and the principle of least action

The [sixteen plates](../Chapters/CH12.md) use [common settings](../Tools/ch12_plate.py). Each generator verifies the existing pair by default. Pass `--write` to reproduce it.

| Figure | Generator | Content |
|---|---|---|
| [12.1](Original/CH12-01.svg) | [Spin](../Tools/ch12_spin.py) | Twenty returning sign paths on six active axes. |
| [12.2](Original/CH12-02.svg) | [Spin](../Tools/ch12_spin.py) | Modes at three and four prime axes including the neutral steps. |
| [12.3](Original/CH12-03.svg) | [Action](../Tools/ch12_action.py) | The exact bridge count through intermediate points. |
| [12.3a](Original/CH12-03a.svg) | [Rankings](../Tools/ch12_rankings.py) | At the first cut after two steps, the largest class and the least action occur at distinct heights. |
| [12.4](Original/CH12-04.svg) | [Action](../Tools/ch12_action.py) | First contact, reflection and the minimizing tent. |
| [12.5](Original/CH12-05.svg) | [Words](../Tools/ch12_words.py) | Stopping coverage and short-wait inventories. |
| [12.6](Original/CH12-06.svg) | [Words](../Tools/ch12_words.py) | Twenty greedy waits and the final two letters reserved for steering. |
| [12.7](Original/CH12-07.svg) | [Gauge](../Tools/ch12_gauge.py) | Endpoint factors on a weighted diamond. |
| [12.8](Original/CH12-08.svg) | [Gauge](../Tools/ch12_gauge.py) | How the complete block controls visits by a simple path. |
| [12.9](Original/CH12-09.svg) | [Cylinder](../Tools/ch12_cylinder.py) | Joint histories along AV at primes five and seven. |
| [12.10](Original/CH12-10.svg) | [Cylinder](../Tools/ch12_cylinder.py) | A continuous binary code and its finite prime grid. |
| [12.11](Original/CH12-11.svg) | [Row](../Tools/ch12_row.py) | Four readings of a row with 1,228 odd primes. |
| [12.12](Original/CH12-12.svg) | [Row](../Tools/ch12_row.py) | Adaptive cuts and distance from every integer in the window. |
| [12.13](Original/CH12-13.svg) | [Time](../Tools/ch12_time.py) | The 32 sign histories along VAVA from one integer. |
| [12.14](Original/CH12-14.svg) | [Time](../Tools/ch12_time.py) | The temporal Pascal row as the prime varies. |
| [12.15](Original/CH12-15.svg) | [Branch](../Tools/ch12_branch.py) | Six sectors for the C and V branches. |
| [12.16](Original/CH12-16.svg) | [Branch](../Tools/ch12_branch.py) | Eight comparisons on two rays and the Markov prediction. |

### Chapter 11 · Branch reproduction

| Figure | Source | Mathematics |
|---|---|---|
| [11.17](Original/CH11-17.svg) | [Reproduction](../Certificates/ch11_reproduce.py) | Three lifts from each active parent give one A copy and one C copy modulo 27. |
| [11.18](Original/CH11-18.svg) | [Reproduction](../Certificates/ch11_reproduce.py) | Limiting branch shares in an actual band under the all-precision Haar hypothesis. |
| [11.19](Original/CH11-19.svg) | [Reproduction](../Certificates/ch11_reproduce.py) | Three successive powers on the wheel modulo 27. The third has identical rows. |
| [11.20](Original/CH11-20.svg) | [Suffix entropy](../Tools/ch11_suffix_entropy.py) | The first three splits of a terminal X block recover $7/4$ bits under the Haar hypothesis of CH11.THM010. |

## Chapter 13 · The Noetherian calculus of Primorial Theory

The [sixteen plates](../Chapters/CH13.md) use [common settings](../Tools/ch13_plate.py). Each generator verifies the existing pair by default. Pass `--write` to reproduce it.

| Figure | Generator | Content |
|---|---|---|
| [13.1](Original/CH13-01.svg) | [Flow](../Tools/ch13_flow.py) | Signed defects under reflection and translation. |
| [13.2](Original/CH13-02.svg) | [Flow](../Tools/ch13_flow.py) | The 126 proper nonempty cuts modulo seven. |
| [13.3](Original/CH13-03.svg) | [Cube](../Tools/ch13_cube.py) | An interaction invisible in every proper marginal. |
| [13.4](Original/CH13-04.svg) | [Cube](../Tools/ch13_cube.py) | A mixed sector resolved by prime-power level. |
| [13.5](Original/CH13-05.svg) | [Change](../Tools/ch13_change.py) | The pair code and the cost of repairing swapped cells. |
| [13.5a](Original/CH13-5a.svg) | [Digit exchange](../Tools/book5_turns.py) | The identity keeps one entry in each ternary class. Both repair estimates are attained. |
| [13.6](Original/CH13-06.svg) | [Change](../Tools/ch13_change.py) | The two SG frequency orbits and their exchange under A. |
| [13.7](Original/CH13-07.svg) | [Mirror](../Tools/ch13_mirror.py) | Two distinct densities with identical mirror losses. |
| [13.8](Original/CH13-08.svg) | [Mirror](../Tools/ch13_mirror.py) | Correlations between shifted ACV columns. |
| [13.9](Original/CH13-09.svg) | [Strip](../Tools/ch13_strip.py) | Resolving mass on legal input and output strips. |
| [13.10](Original/CH13-10.svg) | [Strip](../Tools/ch13_strip.py) | Sharp energy amplification and the third selected update. |
| [13.11](Original/CH13-11.svg) | [Exchange](../Tools/ch13_exchange.py) | Two simultaneous switches preserve adjacency. |
| [13.12](Original/CH13-12.svg) | [Exchange](../Tools/ch13_exchange.py) | The exact maximum widths and a nine-point packet. |
| [13.13](Original/CH13-13.svg) | [Charge](../Tools/ch13_charge.py) | Shell corrections and growth at successive trits. |
| [13.14](Original/CH13-14.svg) | [Charge](../Tools/ch13_charge.py) | Signed errors and the physical comparison above one percent. |
| [13.15](Original/CH13-15.svg) | [Rigid](../Tools/ch13_rigid.py) | A pair of legal paths and a route modulo 72. |
| [13.16](Original/CH13-16.svg) | [Rigid](../Tools/ch13_rigid.py) | Fourier tent coefficients and the C difference. |

## Chapter 14 · Gauss–Green and arithmetic fluid mechanics

The sixteen plates in [Chapter 14](../Chapters/CH14.md) share the [layout](../Tools/ch14_plate.py). Each generator verifies the stored SVG by default. Pass `--write` to regenerate a pair.

| Plate | Generator | Subject |
|---|---|---|
| [14.1](Original/CH14-01.svg) | [Curl](../Tools/ch14_curl.py) | Circulation around a missing cell |
| [14.1a](Original/CH14-1a.svg) | [Boundary turns](../Tools/book5_turns.py) | A change of primitive at the upper right corner of the hole changes its circulation by one unit. |
| [14.2](Original/CH14-02.svg) | [Curl](../Tools/ch14_curl.py) | The energy saved by a second direction |
| [14.3](Original/CH14-03.svg) | [Bands](../Tools/ch14_bands.py) | Two sums through a prime square |
| [14.4](Original/CH14-04.svg) | [Bands](../Tools/ch14_bands.py) | Where can both clocks attain their bounds? |
| [14.5](Original/CH14-05.svg) | [Hybrid](../Tools/ch14_hybrid.py) | Two directions, one correction |
| [14.6](Original/CH14-06.svg) | [Hybrid](../Tools/ch14_hybrid.py) | Counting around a corner |
| [14.7](Original/CH14-07.svg) | [Tide](../Tools/ch14_tide.py) | Four spins through a full period |
| [14.8](Original/CH14-08.svg) | [Tide](../Tools/ch14_tide.py) | Adding primes one spin at a time |
| [14.9](Original/CH14-09.svg) | [Volume](../Tools/ch14_volume.py) | A cavity and a diagonal cut |
| [14.10](Original/CH14-10.svg) | [Volume](../Tools/ch14_volume.py) | Ordering residues to control the boundary |
| [14.11](Original/CH14-11.svg) | [Mixed](../Tools/ch14_mixed.py) | Eleven cells leave six signed corners |
| [14.12](Original/CH14-12.svg) | [Mixed](../Tools/ch14_mixed.py) | Spin attains the largest variation ratio |
| [14.13](Original/CH14-13.svg) | [Rails](../Tools/ch14_rails.py) | The same clock can cancel or reinforce |
| [14.14](Original/CH14-14.svg) | [Rails](../Tools/ch14_rails.py) | Tail damping varies with the lifted root |
| [14.15](Original/CH14-15.svg) | [Window](../Tools/ch14_window.py) | Two cuts of the same eight odd integers |
| [14.16](Original/CH14-16.svg) | [Window](../Tools/ch14_window.py) | How high do three parent steps go? |

## Chapter 15 · Irreversibility and hereditary mixingness

The [chapter](../Chapters/CH15.md) uses sixteen plates drawn with a [shared SVG module](../Tools/ch15_plate.py). Each generator checks the stored pair against its mathematical construction.

| Figure | Generator | Title |
|---|---|---|
| [15.1](Original/CH15-01.svg) | [Safety](../Tools/ch15_safety.py) | Can the top output exceed the limit? |
| [15.2](Original/CH15-02.svg) | [Safety](../Tools/ch15_safety.py) | How much imbalance can still appear? |
| [15.3](Original/CH15-03.svg) | [Inverse](../Tools/ch15_inverse.py) | What survives three inverse X moves? |
| [15.4](Original/CH15-04.svg) | [Inverse](../Tools/ch15_inverse.py) | Erasing the start leaves a biased equilibrium |
| [15.5](Original/CH15-05.svg) | [Forward](../Tools/ch15_forward.py) | Nine timings supply both coordinates |
| [15.6](Original/CH15-06.svg) | [Forward](../Tools/ch15_forward.py) | How accurately must the word price fit? |
| [15.7](Original/CH15-07.svg) | [Spectrum](../Tools/ch15_spectrum.py) | Nine histories, two prime projections |
| [15.8](Original/CH15-08.svg) | [Spectrum](../Tools/ch15_spectrum.py) | The effect of overlap and digit bias |
| [15.9](Original/CH15-09.svg) | [Binary](../Tools/ch15_binary.py) | How long is the final run of V moves? |
| [15.10](Original/CH15-10.svg) | [Binary](../Tools/ch15_binary.py) | Reading four bits and one trit together |
| [15.11](Original/CH15-11.svg) | [Packets](../Tools/ch15_packets.py) | Three triples, nine distinct phases |
| [15.12](Original/CH15-12.svg) | [Packets](../Tools/ch15_packets.py) | A complete packet after one A step |
| [15.13](Original/CH15-13.svg) | [Renewal](../Tools/ch15_renewal.py) | How the terminal wait changes a trit |
| [15.14](Original/CH15-14.svg) | [Renewal](../Tools/ch15_renewal.py) | Ten renewals bring the bound below one |
| [15.15](Original/CH15-15.svg) | [Shield](../Tools/ch15_shield.py) | The strongest barrier occurs at step 22 |
| [15.16](Original/CH15-16.svg) | [Shield](../Tools/ch15_shield.py) | All six colour bounds clear the threshold |
| [15.16a](Original/CH15-16a.svg) | [Paired tests](../Tools/ch15_pair_figure.py) | The six signed upper costs after whole-pair deletion and the improvement from nesting on two of them. |

## Chapter 16 · 13 December 2026

The [sixteen figures](../Chapters/CH16.md) share a [layout and geometry check](../Tools/ch16_plate.py). Each listed generator compares two SVGs with their computed values. Use the optional flag `--write` to regenerate them.

| Plate | Generator | Subject |
|---|---|---|
| [16.1](Original/CH16-01.svg) | [Part A](../Tools/ch16_counts.py) | Nine addresses, seven integers, five residues |
| [16.2](Original/CH16-02.svg) | [Part A](../Tools/ch16_counts.py) | One step opens a hole |
| [16.3](Original/CH16-03.svg) | [Part B](../Tools/ch16_energy.py) | Which frequencies survive? |
| [16.4](Original/CH16-04.svg) | [Part B](../Tools/ch16_energy.py) | One vote decides the shape of the histogram |
| [16.5](Original/CH16-05.svg) | [Part C](../Tools/ch16_tiling.py) | Two incomplete directions tile a clock of twelve |
| [16.6](Original/CH16-06.svg) | [Part C](../Tools/ch16_tiling.py) | The shortest repeat and the cheapest cover |
| [16.7](Original/CH16-07.svg) | [Part D](../Tools/ch16_gaps.py) | How many visits can a phase afford to lose? |
| [16.8](Original/CH16-08.svg) | [Part D](../Tools/ch16_gaps.py) | One missing phase, full coverage, triple coverage |
| [16.9](Original/CH16-09.svg) | [Part E](../Tools/ch16_slices.py) | Uniform margins, restricted slices |
| [16.9a](Original/CH16-09a.svg) | [Conditional variation](../Tools/ch16_slice_figure.py) | The same nine units give conditional errors of one ninth or two ninths according to the placement of the last unit. |
| [16.10](Original/CH16-10.svg) | [Part E](../Tools/ch16_slices.py) | The exact cost of a missing cell |
| [16.11](Original/CH16-11.svg) | [Part F](../Tools/ch16_divisors.py) | Three binary choices cover all eight units |
| [16.12](Original/CH16-12.svg) | [Part F](../Tools/ch16_divisors.py) | Every cell is hit, yet the best TV tends to one |
| [16.13](Original/CH16-13.svg) | [Part G](../Tools/ch16_baker.py) | Six parents are forced by six exposed cells |
| [16.14](Original/CH16-14.svg) | [Part G](../Tools/ch16_baker.py) | One ordering balances every ternary quotient |
| [16.15](Original/CH16-15.svg) | [Part H](../Tools/ch16_recursive.py) | How many hits can a prefix deletion erase? |
| [16.16](Original/CH16-16.svg) | [Part H](../Tools/ch16_recursive.py) | One more digit protects all five phases |

## Chapter 17 · The multiscale boundary tensor

The [shared layout](../Tools/ch17_plate.py) checks numerical coordinates. Each generator compares the computed SVGs with the saved pair, or regenerates them with `--write`.

| Plate | Generator | Subject |
|---|---|---|
| [17.1](Original/CH17-01.svg) | [Part A](../Tools/ch17_tensor.py) | Move the starts, keep the prime counts |
| [17.2](Original/CH17-02.svg) | [Part A](../Tools/ch17_tensor.py) | Six votes on five cells |
| [17.3](Original/CH17-03.svg) | [Part B](../Tools/ch17_transport.py) | A hidden digit cancels two visible charges |
| [17.4](Original/CH17-04.svg) | [Part B](../Tools/ch17_transport.py) | The first new surplus on the nine-cell clock |
| [17.5](Original/CH17-05.svg) | [Part C](../Tools/ch17_gram.py) | What a common cell costs |
| [17.6](Original/CH17-06.svg) | [Part C](../Tools/ch17_gram.py) | A start cancels an exit at the same tick |
| [17.6a](Original/CH17-06a.svg) | [Clipped boxes](../Tools/ch17_corner_figure.py) | Three cuts of a ternary square leave charge magnitudes zero, one and three. |
| [17.7](Original/CH17-07.svg) | [Part D](../Tools/ch17_cube.py) | Four copies of the same two-point rail |
| [17.8](Original/CH17-08.svg) | [Part D](../Tools/ch17_cube.py) | A packet that resists every pair of switches |
| [17.9](Original/CH17-09.svg) | [Part E](../Tools/ch17_mirror.py) | One mirror, three resolutions |
| [17.10](Original/CH17-10.svg) | [Part E](../Tools/ch17_mirror.py) | Two positions balance every quotient |
| [17.11](Original/CH17-11.svg) | [Part F](../Tools/ch17_spiral.py) | The slowest wave around a six-cycle |
| [17.12](Original/CH17-12.svg) | [Part F](../Tools/ch17_spiral.py) | One stride serves two levels |
| [17.13](Original/CH17-13.svg) | [Part G](../Tools/ch17_pascal.py) | Three launches cancel one trit |
| [17.14](Original/CH17-14.svg) | [Part G](../Tools/ch17_pascal.py) | Four exact layers share a uniform histogram |
| [17.14a](Original/CH17-14a.svg) | [Six layers](../Tools/ch17_six_layers.py) | After the compulsory V, all eight depth-three patterns balance at free budgets 76 through 81. |
| [17.15](Original/CH17-15.svg) | [Part H](../Tools/ch17_placement.py) | Two nested choices, one conflict |
| [17.16](Original/CH17-16.svg) | [Part H](../Tools/ch17_placement.py) | Sixteen rails can fill both halves evenly |

## Chapter 18 · Integrated CCT and arithmetic volume rigidity

Each [chapter figure](../Chapters/CH18.md) is a self-contained SVG. Run its generator with Python 3 and the option `-B` to reproduce the saved bytes. Use `--write` only when deliberately revising the plate. The [shared layout](../Tools/ch18_plate.py) uses the same dimensions as Chapter 17.

| Plate | Generator | Mathematical content |
|---|---|---|
| [18.1](Original/CH18-01.svg) | [Part A](../Tools/ch18_masks.py) | Two incomplete runs fill one clock |
| [18.2](Original/CH18-02.svg) | [Part A](../Tools/ch18_masks.py) | One missing cell costs less than a new run |
| [18.3](Original/CH18-03.svg) | [Part B](../Tools/ch18_endpoints.py) | Seven prime columns, two cuts |
| [18.4](Original/CH18-04.svg) | [Part B](../Tools/ch18_endpoints.py) | Three slabs meet at two interior cuts |
| [18.5](Original/CH18-05.svg) | [Part C](../Tools/ch18_birth.py) | Two primes enter the window |
| [18.6](Original/CH18-06.svg) | [Part C](../Tools/ch18_birth.py) | Total spin compared with its leading term |
| [18.7](Original/CH18-07.svg) | [Part D](../Tools/ch18_zero.py) | When the jump at zero spans the full range |
| [18.8](Original/CH18-08.svg) | [Part D](../Tools/ch18_zero.py) | The two small clocks force a gap |
| [18.9](Original/CH18-09.svg) | [Part E](../Tools/ch18_tuples.py) | One full turn of the two prime clocks |
| [18.10](Original/CH18-10.svg) | [Part E](../Tools/ch18_tuples.py) | The same marginal law in both tables |
| [18.11](Original/CH18-11.svg) | [Part F](../Tools/ch18_waves.py) | Three stretches between full turns |
| [18.12](Original/CH18-12.svg) | [Part F](../Tools/ch18_waves.py) | What repeated averaging removes |
| [18.13](Original/CH18-13.svg) | [Part G](../Tools/ch18_digits.py) | The clocks share their zero faces |
| [18.14](Original/CH18-14.svg) | [Part G](../Tools/ch18_digits.py) | A higher digit can double the longest chord |
| [18.15](Original/CH18-15.svg) | [Part H](../Tools/ch18_phase.py) | Five starts for one pair of visits |
| [18.15a](Original/CH18-15a.svg) | [Common last row](../Tools/book6_figure.py) | Four complete turns guarantee four zeros. At 100 the column for five adds one more. |
| [18.16](Original/CH18-16.svg) | [Part H](../Tools/ch18_phase.py) | The row that never enters the score |

## Chapter 19 · The grand cooperation of symmetries

Each [chapter figure](../Chapters/CH19.md) is a self-contained SVG. Run its generator with Python 3 and the option `-B` to reproduce the saved bytes. Use `--write` only when deliberately revising the plate. The [shared layout](../Tools/ch19_plate.py) uses the same dimensions as Chapter 18.

| Plate | Generator | Mathematical content |
|---|---|---|
| [19.1](Original/CH19-01.svg) | [Part A](../Tools/ch19_cover.py) | Two triples share the middle votes |
| [19.1a](Original/CH19-01a.svg) | [Cut pairs](../Tools/book6_figure.py) | Removing 307 leaves 305 unmatched and ternary counts of two, one and two. |
| [19.2](Original/CH19-02.svg) | [Part A](../Tools/ch19_cover.py) | Keep drawing from the surviving labels |
| [19.3](Original/CH19-03.svg) | [Part B](../Tools/ch19_siblings.py) | Three odd integers meet at 47 |
| [19.4](Original/CH19-04.svg) | [Part B](../Tools/ch19_siblings.py) | Where to stop the expenditure count |
| [19.5](Original/CH19-05.svg) | [Part C](../Tools/ch19_exchange.py) | What survives a cut through the box? |
| [19.6](Original/CH19-06.svg) | [Part C](../Tools/ch19_exchange.py) | A second exchange reduces the leftover share |
| [19.7](Original/CH19-07.svg) | [Part D](../Tools/ch19_physical.py) | Fifty-six visits reduce to two |
| [19.8](Original/CH19-08.svg) | [Part D](../Tools/ch19_physical.py) | The cost of one missing vertex |
| [19.9](Original/CH19-09.svg) | [Part E](../Tools/ch19_cuts.py) | Where the repeated holes go |
| [19.10](Original/CH19-10.svg) | [Part E](../Tools/ch19_cuts.py) | Ancestry and ternary phase in one window |
| [19.11](Original/CH19-11.svg) | [Part F](../Tools/ch19_fertile.py) | Five layers cross all eight binary cells |
| [19.12](Original/CH19-12.svg) | [Part F](../Tools/ch19_fertile.py) | What a common C count can supply |
| [19.13](Original/CH19-13.svg) | [Part G](../Tools/ch19_entropy.py) | Three separate tests of the same bias |
| [19.14](Original/CH19-14.svg) | [Part G](../Tools/ch19_entropy.py) | One complete triple and one unused sibling |
| [19.15](Original/CH19-15.svg) | [Part H](../Tools/ch19_cooperation.py) | Three swaps at the same expenditure |
| [19.16](Original/CH19-16.svg) | [Part H](../Tools/ch19_cooperation.py) | How much spin cancels inside sibling triples? |

## Chapter 20 · The Legendre window

Each [chapter figure](../Chapters/CH20.md) is a self-contained SVG. Run its generator with Python 3 and the option `-B` to reproduce the saved bytes. Use `--write` only when deliberately revising the plate. The [shared layout](../Tools/ch20_plate.py) uses the same dimensions as Chapter 19.

| Plate | Generator | Mathematical content |
|---|---|---|
| [20.1](Original/CH20-01.svg) | [Part A](../Tools/ch20_pairs.py) | Two prime coordinates, two costs |
| [20.2](Original/CH20-02.svg) | [Part A](../Tools/ch20_pairs.py) | How many coordinates identify the integer? |
| [20.3](Original/CH20-03.svg) | [Part B](../Tools/ch20_conductors.py) | One support wins per character, another in total |
| [20.4](Original/CH20-04.svg) | [Part B](../Tools/ch20_conductors.py) | How many prime coordinates are absent? |
| [20.5](Original/CH20-05.svg) | [Part C](../Tools/ch20_mirrors.py) | How many partners survive? |
| [20.6](Original/CH20-06.svg) | [Part C](../Tools/ch20_mirrors.py) | Which reflections change the sign? |
| [20.7](Original/CH20-07.svg) | [Part D](../Tools/ch20_rows.py) | How far down the prime list to go |
| [20.8](Original/CH20-08.svg) | [Part D](../Tools/ch20_rows.py) | Two cutoffs on the same integers |
| [20.9](Original/CH20-09.svg) | [Part E](../Tools/ch20_angles.py) | The same clocks in two different windows |
| [20.10](Original/CH20-10.svg) | [Part E](../Tools/ch20_angles.py) | Four primes with two equal sums |
| [20.10a](Original/CH20-10a.svg) | [Two cutoffs](../Tools/book7_figure.py) | At thirteen the maximum fixed score and minimum moving score both equal 33. Just one translation attains both. |
| [20.11](Original/CH20-11.svg) | [Part F](../Tools/ch20_sieve.py) | Twenty-seven zeros disappear |
| [20.12](Original/CH20-12.svg) | [Part F](../Tools/ch20_sieve.py) | Which prime labels occur together? |
| [20.13](Original/CH20-13.svg) | [Part G](../Tools/ch20_circulation.py) | How the moving cutoff changes total spin |
| [20.14](Original/CH20-14.svg) | [Part G](../Tools/ch20_circulation.py) | The two large spin terms almost cancel |
| [20.15](Original/CH20-15.svg) | [Part H](../Tools/ch20_sectors.py) | Where the wedge loses the least |
| [20.16](Original/CH20-16.svg) | [Part H](../Tools/ch20_sectors.py) | How much of the cutoff change is visible? |

## Chapter 7 · Grafting · 13 December 2026

The [generator](../Tools/ch07_graft.py) reproduces the [two histories](Original/CH07-12.svg), [residue rule](Original/CH07-13.svg), [two exits](Original/CH07-14.svg), [forced continuation](Original/CH07-15.svg), [stopping colours](Original/CH07-16.svg), [sharp spectrum](Original/CH07-17.svg) and [local types](Original/CH07-18.svg). Run it without arguments to verify all seven plates.

## Chapter 21 · The general short-window theorem

Each [chapter figure](../Chapters/CH21.md) is a self-contained SVG. Run its generator with Python 3 and the option `-B` to reproduce the saved bytes. Use `--write` only when deliberately revising the plate. The [shared layout](../Tools/ch21_plate.py) uses the same dimensions as Chapter 20.

| Plate | Generator | Mathematical content |
|---|---|---|
| [21.1](Original/CH21-01.svg) | [Part A](../Tools/ch21_projection.py) | When the largest product misses the peak |
| [21.2](Original/CH21-02.svg) | [Part A](../Tools/ch21_projection.py) | One extra prime breaks the agreement |
| [21.3](Original/CH21-03.svg) | [Part B](../Tools/ch21_spectrum.py) | Two frequencies carry most of the winning energy |
| [21.4](Original/CH21-04.svg) | [Part B](../Tools/ch21_spectrum.py) | Three families agree at one sixth of a cycle |
| [21.5](Original/CH21-05.svg) | [Part C](../Tools/ch21_sectors.py) | One opening angle, two clocks |
| [21.6](Original/CH21-06.svg) | [Part C](../Tools/ch21_sectors.py) | Which width best fits the unfinished turns? |
| [21.7](Original/CH21-07.svg) | [Part D](../Tools/ch21_rows.py) | How many rows cross the halfway mark? |
| [21.8](Original/CH21-08.svg) | [Part D](../Tools/ch21_rows.py) | One change of stride creates two tight groups |
| [21.9](Original/CH21-09.svg) | [Part E](../Tools/ch21_interactions.py) | Charge each pair of first hits once |
| [21.10](Original/CH21-10.svg) | [Part E](../Tools/ch21_interactions.py) | The first impossible pair |
| [21.11](Original/CH21-11.svg) | [Part F](../Tools/ch21_directions.py) | Two readings from one path |
| [21.11a](Original/CH21-11a.svg) | [Numerical slices](../Tools/book7_figure.py) | At 109 the first three supports have three, nine and 27 cells. An added stride restores a nine-cell support. |
| [21.12](Original/CH21-12.svg) | [Part F](../Tools/ch21_directions.py) | Sixteen votes at twelve bits |
| [21.13](Original/CH21-13.svg) | [Part G](../Tools/ch21_transition.py) | Three lengths on the same prime grids |
| [21.14](Original/CH21-14.svg) | [Part G](../Tools/ch21_transition.py) | Only three lengths beat the zero angle here |
| [21.15](Original/CH21-15.svg) | [Part H](../Tools/ch21_placement.py) | Five starts on the same clocks |
| [21.16](Original/CH21-16.svg) | [Part H](../Tools/ch21_placement.py) | Spreading the last seventeen visits |

## Chapter 22 · Taboo spectra and collective arithmetic observables

Each [chapter figure](../Chapters/CH22.md) is a self-contained SVG. Run its generator with Python 3 and the option `-B` to reproduce the saved bytes. Use `--write` only when deliberately revising the plate. The [shared layout](../Tools/ch22_plate.py) uses the same dimensions as Chapter 21.

| Plate | Generator | Mathematical content |
|---|---|---|
| [22.1](Original/CH22-01.svg) | [Part A](../Tools/ch22_moments.py) | Can three positions survive together? |
| [22.2](Original/CH22-02.svg) | [Part A](../Tools/ch22_moments.py) | Which lengths give exactly 26 through 33? |
| [22.2a](Original/CH22-02a.svg) | [Prime lifts](../Tools/ch22_threshold.py) | Contributions to the variance in increasing prime order, at the four archived lengths |
| [22.3](Original/CH22-03.svg) | [Part B](../Tools/ch22_phases.py) | Translation cancels in a second difference |
| [22.4](Original/CH22-04.svg) | [Part B](../Tools/ch22_phases.py) | Identical pair counts, two different triple profiles |
| [22.5](Original/CH22-05.svg) | [Part C](../Tools/ch22_variance.py) | Variance divided by the expected count |
| [22.6](Original/CH22-06.svg) | [Part C](../Tools/ch22_variance.py) | All 30,030 placements of the Legendre window |
| [22.7](Original/CH22-07.svg) | [Part D](../Tools/ch22_blocks.py) | How the relative error is spent |
| [22.8](Original/CH22-08.svg) | [Part D](../Tools/ch22_blocks.py) | Two tests on thirteen survivors |
| [22.9](Original/CH22-09.svg) | [Part E](../Tools/ch22_rough.py) | Which products fit above thirteen? |
| [22.10](Original/CH22-10.svg) | [Part E](../Tools/ch22_rough.py) | The alternating error in zero-taboo survival |
| [22.11](Original/CH22-11.svg) | [Part F](../Tools/ch22_poisson.py) | What changes when the clock is split? |
| [22.12](Original/CH22-12.svg) | [Part F](../Tools/ch22_poisson.py) | Counting gaps by empty windows |
| [22.13](Original/CH22-13.svg) | [Part G](../Tools/ch22_extremes.py) | A missing double hit changes the curvature |
| [22.14](Original/CH22-14.svg) | [Part G](../Tools/ch22_extremes.py) | The same count error in two complementary runs |
| [22.14a](Original/CH22-14a.svg) | [Thresholds](../Tools/ch22_threshold.py) | Final violations of four relative tolerances over all 30,030 starts |
| [22.15](Original/CH22-15.svg) | [Part H](../Tools/ch22_rigidity.py) | A missing cell seen through thirty translations |
| [22.16](Original/CH22-16.svg) | [Part H](../Tools/ch22_rigidity.py) | How two directions share 209 visits |

## Chapter 23 · The master theorem of arithmetic Haarness

Each [chapter figure](../Chapters/CH23.md) is a self-contained SVG. Run its generator with Python 3 and the option `-B` to reproduce the saved bytes. Use `--write` only when deliberately revising the plate. The [shared layout](../Tools/ch23_plate.py) uses the same dimensions as Chapter 22.

| Plate | Generator | Mathematical content |
|---|---|---|
| [23.1](Original/CH23-01.svg) | [Part A](../Tools/ch23_precision.py) | Two equal parity splits yield different final shares |
| [23.2](Original/CH23-02.svg) | [Part A](../Tools/ch23_precision.py) | How much can the hidden copies change the answer? |
| [23.3](Original/CH23-03.svg) | [Part B](../Tools/ch23_windows.py) | A complete turn can hide two unfinished turns |
| [23.4](Original/CH23-04.svg) | [Part B](../Tools/ch23_windows.py) | Which eight votes should survive the cut? |
| [23.5](Original/CH23-05.svg) | [Part C](../Tools/ch23_boxes.py) | How many sides must change to reveal a wave? |
| [23.6](Original/CH23-06.svg) | [Part C](../Tools/ch23_boxes.py) | Two cancellations at every order |
| [23.6a](Original/CH23-06a.svg) | [Conditional TV](../Tools/ch23_resolution.py) | The same row at four and eight accessible children |
| [23.7](Original/CH23-07.svg) | [Part D](../Tools/ch23_fibres.py) | How many votes must cross the uniform quota? |
| [23.8](Original/CH23-08.svg) | [Part D](../Tools/ch23_fibres.py) | Which digits still carry a divisibility bias? |
| [23.9](Original/CH23-09.svg) | [Part E](../Tools/ch23_weights.py) | Which moment exposes the imbalance? |
| [23.10](Original/CH23-10.svg) | [Part E](../Tools/ch23_weights.py) | A complete line protects one power of height |
| [23.11](Original/CH23-11.svg) | [Part F](../Tools/ch23_legal.py) | How many trits do two observations cost? |
| [23.12](Original/CH23-12.svg) | [Part F](../Tools/ch23_legal.py) | Which cells can six launches reach? |
| [23.13](Original/CH23-13.svg) | [Part G](../Tools/ch23_observers.py) | What the largest of two primes reveals |
| [23.14](Original/CH23-14.svg) | [Part G](../Tools/ch23_observers.py) | One reading at seven levels of precision |
| [23.15](Original/CH23-15.svg) | [Part H](../Tools/ch23_envelopes.py) | How much can a mean budget change the even share? |
| [23.16](Original/CH23-16.svg) | [Part H](../Tools/ch23_envelopes.py) | Two averages that erase all memory together |
| [23.16a](Original/CH23-16a.svg) | [Exact descendants](../Tools/ch23_resolution.py) | The future discrepancy from one omitted vote |
| [23.16b](Original/CH23-16b.svg) | [Physical mass](../Tools/ch23_resolution.py) | One complete turn at resolution one above the baseline |
| [23.17](Original/CH23-17.svg) | [Prices](../Tools/ch23_prices.py) | A four-state clock at two spacings |
| [23.17a](Original/CH23-17a.svg) | [Two mixtures](../Tools/ch23_readings.py) | Equal pair laws and maximal separation of the three-draw laws |
| [23.18](Original/CH23-18.svg) | [Prices](../Tools/ch23_prices.py) | Agreement of majorities on one hidden row |
| [23.19](Original/CH23-19.svg) | [Ordered readings](../Tools/ch23_ordered.py) | Gains from switching sides along rows and columns |
| [23.20](Original/CH23-20.svg) | [Distinct primes](../Tools/ch23_finite.py) | Four questions and eight primes at 529 |
| [23.21](Original/CH23-21.svg) | [Prices](../Tools/ch23_prices.py) | The Legendre window and the entire wheel at 13 |
| [23.22](Original/CH23-22.svg) | [Prices](../Tools/ch23_prices.py) | The limiting normal comparison for fixed orientations satisfying (79) |
| [23.23](Original/CH23-23.svg) | [Posterior variance](../Tools/ch23_budget.py) | How much can the forecast change? |
| [23.24](Original/CH23-24.svg) | [Stirring](../Tools/ch23_stirring.py) | Optimal two-clock entropy loss with and without adaptation |
| [23.25](Original/CH23-25.svg) | [Stirring](../Tools/ch23_stirring.py) | Ordinary clock energies and log gains on six Legendre windows |
| [23.26](Original/CH23-26.svg) | [Stirring](../Tools/ch23_stirring.py) | The minimum visible loss and its complementary row information |
| [23.27](Original/CH23-27.svg) | [Public clocks](../Tools/ch23_public.py) | Choosing a common prime for the two classes at 13 |
| [23.28](Original/CH23-28.svg) | [Public clocks](../Tools/ch23_public.py) | Multiplicities of the 4,096 words read on twelve clocks at 257 |
| [23.29](Original/CH23-29.svg) | [Public clocks](../Tools/ch23_public.py) | One list of primes on 32 different Legendre windows |
| [23.30](Original/CH23-30.svg) | [Public clocks](../Tools/ch23_public.py) | The exact remaining rows and the largest change of interval price after five answers |
| [23.31](Original/CH23-31.svg) | [Concentration](../Tools/ch23_parking.py) | Visible variance and escape on all divisors of 30 |
| [23.32](Original/CH23-32.svg) | [Concentration](../Tools/ch23_parking.py) | Factorial and vertical bounds on interval bias |
| [23.33](Original/CH23-33.svg) | [Concentration](../Tools/ch23_parking.py) | Information cost of avoiding half a window |
| [23.34](Original/CH23-34.svg) | [Concentration](../Tools/ch23_parking.py) | Thirty-six distinct births and their ternary phases |
| [23.35](Original/CH23-35.svg) | [Diagonal](../Tools/ch23_diagonal.py) | Twenty-four empty sites force forty-eight low binary places |
| [23.35a](Original/CH23-35a.svg) | [Moving window](../Tools/ch23_readings.py) | Cyclic coverage of six selected rows among thirty |
| [23.36](Original/CH23-36.svg) | [Diagonal](../Tools/ch23_diagonal.py) | A marked word executed twice on its own integer |
| [23.37](Original/CH23-37.svg) | [Diagonal](../Tools/ch23_diagonal.py) | Joint costs under the two assignment conventions |
| [23.38](Original/CH23-38.svg) | [Diagonal](../Tools/ch23_diagonal.py) | The same six sites on all 73,218,622 primes of the marked integer |
| [23.39](Original/CH23-39.svg) | [Mersenne](../Tools/ch23_mersenne.py) | Reversible transport of the four exponent readings of 11 |
| [23.40](Original/CH23-40.svg) | [Mersenne](../Tools/ch23_mersenne.py) | A two-axis cofactor test for exponents 11 and 13 |
| [23.41](Original/CH23-41.svg) | [Mersenne](../Tools/ch23_mersenne.py) | All eight branches of the cofactor orbit of 23 |
| [23.42](Original/CH23-42.svg) | [Mersenne](../Tools/ch23_mersenne.py) | The two windows at each prime index below 257 |
| [23.43](Original/CH23-43.svg) | [Mersenne](../Tools/ch23_mersenne.py) | Rigidity of joint transported ticks at exponent 29 |
| [23.44](Original/CH23-44.svg) | [Synergies](../Tools/ch23_synergies.py) | Fair marginal bits and a detectable conditional bias |
| [23.45](Original/CH23-45.svg) | [Synergies](../Tools/ch23_synergies.py) | A sloping edge carrying a joint residue error |
| [23.46](Original/CH23-46.svg) | [Synergies](../Tools/ch23_synergies.py) | Complete and cut tiles in an exact ACV budget |
| [23.47](Original/CH23-47.svg) | [Synergies](../Tools/ch23_synergies.py) | The price of a single early orientation and a common tilt |
| [23.48](Original/CH23-48.svg) | [Overshoot](../Tools/ch23_overshoot.py) | Extreme pegs and the moving square-root horizon |
| [23.49](Original/CH23-49.svg) | [Overshoot](../Tools/ch23_overshoot.py) | Thirty exponent ticks sorted on the transported master block |
| [23.50](Original/CH23-50.svg) | [Overshoot](../Tools/ch23_overshoot.py) | Exact balance on four divisor faces at offset two |
| [23.51](Original/CH23-51.svg) | [Overshoot](../Tools/ch23_overshoot.py) | Raw and decoded angles on the same list of 1,229 primes |
| [23.52](Original/CH23-52.svg) | [Overshoot](../Tools/ch23_overshoot.py) | Joint physical cuts of the exponent and assembled image |

[The de Finetti Angle](../Chapters/CH23.md#de-finetti-angle) uses the seven additions in [Session 025.2](../Sessions/025.2.md). Figure 23.21 is an exact count for the unflipped cut. Figure 23.22 uses the analytic limit in (81) and its numerical values.

## Session 024.1

[8.12a](Original/CH08-12a.svg) shows the minimum X count for each low four-bit class and ten successive gaps of two at exact depth seven. The [calculation](../Tools/ch08_digits.py) reconstructs the plate and checks the first selected launches through depth thirteen. Use the same script with the option --write to reproduce the SVG.

[8.17](Original/CH08-17.svg) lists the second waits for all nine phase pairs. [8.18](Original/CH08-18.svg) shows the multiplicities and common heights of successive observation blocks.

## Chapter 24 · Applications, exact limits and research frontier

Each [chapter figure](../Chapters/CH24.md) is a self-contained SVG. Run its generator with Python 3 and the option `-B` to reproduce the saved bytes. Use `--write` only when deliberately revising the plate. The [shared layout](../Tools/ch24_plate.py) uses the same dimensions as Chapter 23.

| Plate | Generator | Mathematical content |
|---|---|---|
| [24.1](Original/CH24-01.svg) | [Part A](../Tools/ch24_recovery.py) | Eight sites hidden from all two-clock readings |
| [24.2](Original/CH24-02.svg) | [Part A](../Tools/ch24_recovery.py) | Saving 22 positions by using more sites |
| [24.3](Original/CH24-03.svg) | [Part B](../Tools/ch24_primes.py) | When two primes mark the same integer |
| [24.4](Original/CH24-04.svg) | [Part B](../Tools/ch24_primes.py) | What four sectors lose |
| [24.5](Original/CH24-05.svg) | [Part C](../Tools/ch24_sieve.py) | How much error can one boundary carry? |
| [24.6](Original/CH24-06.svg) | [Part C](../Tools/ch24_sieve.py) | Which votes can be removed? |
| [24.7](Original/CH24-07.svg) | [Part D](../Tools/ch24_rigidity.py) | Where the vertical letters enter the binary word |
| [24.8](Original/CH24-08.svg) | [Part D](../Tools/ch24_rigidity.py) | The cost of a long wait in SG runs |
| [24.9](Original/CH24-09.svg) | [Part E](../Tools/ch24_dynamics.py) | One choice changes the parent of two |
| [24.10](Original/CH24-10.svg) | [Part E](../Tools/ch24_dynamics.py) | Two trees or one, the same curves |
| [24.11](Original/CH24-11.svg) | [Part F](../Tools/ch24_phases.py) | The last nine bits can miss all eight Vs |
| [24.12](Original/CH24-12.svg) | [Part F](../Tools/ch24_phases.py) | Twelve cells with the same number of votes |
| [24.13](Original/CH24-13.svg) | [Part G](../Tools/ch24_hurwitz.py) | Which population carries the error? |
| [24.14](Original/CH24-14.svg) | [Part G](../Tools/ch24_hurwitz.py) | The missing seeds must reproduce their own mass |
| [24.15](Original/CH24-15.svg) | [Part H](../Tools/ch24_detection.py) | How the root can hide an omission |
| [24.16](Original/CH24-16.svg) | [Part H](../Tools/ch24_detection.py) | What it costs to miss a seed |
| [24.17](Original/CH24-17.svg) | [Binary stability](../Tools/ch24_frontier.py) | Sharp loss on the cube with one missing corner |
| [24.18](Original/CH24-18.svg) | [Late weight](../Tools/ch24_frontier.py) | Lower bounds from tests with one through eleven trits |

## Book IX · Proof comparisons

The original plates are indexed with the [arithmetic volumes](../Chapters/CH25.md), [Robin layers](../Chapters/CH26.md) and [Primorial Logic](../Chapters/CH27.md) that use them. The [Book IX reader](../Tools/book9_reader.py) lists the 148 chapter figures in reading order. Three additional calculations have been drawn for the review.

| Figure | Generator | Calculation |
|---|---|---|
| [25.4a](Original/CH25-04a.svg) | [Variance](../Tools/book9_plates.py) | The same clipping threshold retains 28 or 55 parts in 64 |
| [26.51a](Original/CH26-51a.svg) | [Logarithmic scales](../Tools/book9_plates.py) | Weights 8, 20 and 8 cancel both immediate neighbours |
| [27.31a](Original/CH27-31a.svg) | [Orbit weights](../Tools/book9_plates.py) | The first bit through seven lies between three sevenths and four sevenths |

## Reconciliation across the nine books

[Figure 25.1a](Original/CH25-01a.svg) shows the two last empty windows extended by one site and the distribution over all 210 starts. [The count](../Certificates/wheel30.py) and [renderer](../Tools/wheel30.py) test the three possible frequencies. [Figure 8.18](Original/CH08-18.svg) shows height increments of 26 bits, consistent with thirteen V moves. The [file inventory](../Ledger/edition-evidence.tsv) records the exact chapter position, caption, alternative text and digest of each illustration. The [runner map](../Foundations/Edition/figure-runners.tsv) gives 601 file checks. [The evidence checker](../Tools/edition_evidence.py) verifies the two manually drawn Chapter 8 examples and the Chapter 7 Graft illustration directly. The cover wheel in the [companion](../Tools/companion.py) is generated from the divisibility test at build time.
