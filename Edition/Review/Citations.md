# Which equation does this proof use?

The [chapter citation check](../citations.py) reads the source blocks of the **assembled** book, including examples, statements and explanatory text. A formula number repeats in many chapters. The check compares the actual destination of a link with the displayed formulas in the [claim ledger](../../Ledger/edition-claims.tsv). The [supplemental routes](equations.tsv) have a separate numbering scheme and check.

## Two chapter boundaries

Both failures had working links and existing targets. Merely checking that every anchor exists misses this class of error.

- [CH23.THM044](../../Chapters/CH23.md#CH23.THM044) uses the **moving** launch of [CH07.LEM002](../../Chapters/CH07.md#CH07.LEM002). At successive indices $j,j+1$, (9) gives valuation zero because the index difference is one. Hence the first difference $\kappa$ is a unit at each supported prime. A fixed terminal budget would give (10) with the extra valuation of $c$. The unrelated (9) in Chapter 23 describes $W/D$.
- Both uses of (26) in [CH25.LEM002](../../Chapters/CH25.md#CH25.LEM002) refer to [CH22.LEM004](../../Chapters/CH22.md#CH22.LEM004). The first error is bounded by $T e^T$ because the sum of the local remainders is $T$ and each product of the other factors is at most $e^T$. The second counts the nonempty truncated selections. The original same-chapter target concerned a different experiment.

The [assembly](../build.py) resolves just these three occurrences within their source blocks. Rendering verifies the old count. The check then verifies the destination, formula owner and direct input.

## The eleven remaining proof citations outside the recorded ancestry

“Proof” means the source interval marked by a proof anchor. Some include a transition or another calculation after the proof. A forward comparison need not be a prerequisite.

| Location | Formula | Reading |
|---|---|---|
| CH05.LEM006 and CH05.THM003 | (14) twice | Shared normalization and Cauchy in the long variable. The two arguments perform their own expansions with different pair restrictions. Neither substitutes the bound in (14). |
| CH09.THM020 | (94) and (97) | The two endpoints point to a separate verification of the numerical example. The general construction does not use a numerical assertion about that one representative. |
| CH16.PROP006 | (47) | A later interpretation of the construction. The same choice will attain the discrepancy minimum. |
| CH21.PROP005 | (39) | The argument for growing menus ends before this pointer to the fixed-cap result. |
| CH21.PROP008 | (55) | Use the same convention of taking right limits. The proof bounds the score directly by $LU-LJ_p(t)+K$ and handles both ranges of $t$. |
| CH26.LEM006 | (60) | The stronger divisibility interval has just been proved. The next lemma uses the shorter interval. |
| CH26.THM015 | (174) | The omitted digit only satisfies a weak comparison for the linear profile. The strict upper bound in (169) still gives $q^{-a_q-1}<2\log q/D_0$ directly. There is no need to assume the strict optimum condition at $D_*$. |
| CH27.LEM009 | (145) | A calculation after the proof compares disagreement and noncertification. The cell identity is $2t(1-t)=1/2-2(t-1/2)^2$. |
| CH27.COR013 | (133b) | An interpretation of the already proved finite product. The example under the conjecture proves the product for the two-orbit model by a single-step projection. It uses no uniqueness claim for arbitrary trials. |

## Other citations and proof inputs

The position of a formula is only a starting point. The sieve hypothesis (S1) appears after an example, the progression estimate (13t) opens a section of its own and the forest chart follows MF.THM016. These placements do not turn an example, a preceding result or the last theorem into an input to every subsequent row. In contrast, the lifting formula (3) at a small common receiver is a direct input to MF.THM009. The restrictions at the end of MF.THM011 use (13u) in its range. The invariant-field assertion of MF.THM015 applies (26) with a single colour, up to null events. The sample mean is tail measurable and any tail event is invariant under finite permutations.

Run the chapter check after building. In ../Build/chapter-citations.tsv the columns give the reading location, its part, the equation, the target location and its part, and a short excerpt. “Local” uses the same source block. “Context” includes section openings. “Indirect” reaches an ancestor by more than one edge. “Outside” includes comparisons, hypotheses stated separately and potential errors. Recheck these before changing a proof. In particular, classical prime estimates in the Chapter 26 inputs are cited at modulus one. The ledger need not include a proof of an external theorem merely because another chapter also states it.

## What is checked for each occurrence

The [decision table](chapter-citations.tsv) records the source block, the part within it, the destination equation and the occurrence number among citations of that equation in the same part of that block. For instance, [CH25.COR008](../../Chapters/CH25.md#CH25.COR008) uses (15a) twice in its final section. The first occurrence explains the cap-$k$ range. The second applies $\delta<1/6$ at cap two to obtain $\alpha=2\delta<1/3$ for the three scans of quadratic length. These are separate decisions. Earlier insertions elsewhere leave both keys unchanged.

The [check](../chapter_review.py) compares the route, target block and target part for every such occurrence. It covers all 361 context links, 105 indirect links and 41 outside links, including the eleven in proof blocks. Five links now in the direct category retain explicit decisions. These are the two uses of Chapter 12 (49) for the interval cost of a single code and the three cross-chapter repairs above. Together these make 512 decisions. The other direct links and links to the same block remain in the full generated list. The checker rejects missing, extra and duplicate decisions, changes of target owner and changes of route. It does not check whether the prose still expresses the same mathematical use after a rewrite.

## Formula destinations in Chapters 1–15

The [citation check](../citations.py) supplied 90 occurrences for this reading, including introductions and section transitions. The initial classification comprised 68 contextual, 12 indirect and 10 outside the proof ancestry. The four outside citations in proof blocks from Chapters 5 and 9 are discussed above. Each occurrence considered here points to the intended formula.

### What the proof actually needs

- [CH02.PROP001](../../Chapters/CH02.md#CH02.PROP001) and [CH02.THM005](../../Chapters/CH02.md#CH02.THM005) use (2) to verify the two congruences defining the mirror. Both arguments are in the coprime case. They need no new application of the shared-digit compatibility theorem.
- Chapter 3 (1) describes the reduced word. Restoring one root loop puts the initial vertical run in the same form as each later block. In Chapter 4 (9) is a section convention, even though its position follows THM003. The shift $\ell\mapsto b+\ell$ permutes the row for Parseval, and $n=0$ identifies the centred extension. Neither calculation uses a conclusion of THM003.
- In Chapter 5 the proof of (19) implies the opening estimate (1). The converse would lose the improved logarithmic exponent. The separate comparison of derivative orders uses the first term of (9) only for that method.
- In [CH12.PROP007](../../Chapters/CH12.md#CH12.PROP007), the relative-error argument prices each interval of a **single** code by (49). This step applies [CH12.LEM007](../../Chapters/CH12.md#CH12.LEM007) directly. The total event estimate (51) alone would charge all grid intervals and lose the relative saving. CH12.LEM007 now appears among the direct inputs immediately before CH12.THM007. The formula destination itself is correct.
- In [CH15.COR006](../../Chapters/CH15.md#CH15.COR006) the packet assertion of PROP006 expressly includes (43)–(44). For a fixed template and $q=o(\log H)$ we have $T=3Qq-1=o(\log H)$, giving $\Delta=H^{o(1)}$ from (44). The indirect reference recovers a promised property of the same packets.

### Cases in which equal numbers could mislead

[CH09.THM012](../../Chapters/CH09.md#CH09.THM012) sends both endpoints of the range (41)–(44) to **Chapter 11**. There the weights $t^k$ keep an infinite horizontal segment summable at $0<t<1$. The consequences of a first infinite row are conditional. This is a forward comparison. The coordinate model makes no assumption that all such segments terminate.

Three other links call for keeping the populations distinct.

- The refined count following Chapter 9 (52) is $746\,704\,214$ at $v=29$. The displayed lower bound alone gives $743\,794\,287$.
- To make the final example of [CH09.COR007](../../Chapters/CH09.md#CH09.COR007) precise, the example now ends with “For comparison, (116) gives $M_8(81)=453$ under a ceiling of eight Vs with no prescribed X count.” The asymptotic result prescribes both counts exactly.
- The example of [CH11.THM005](../../Chapters/CH11.md#CH11.THM005) applies the later (40) to three moments, then uses opposite interval endpoints for subtraction. The [rational calculation](../../Certificates/ch11_physical.py) gives covariance $0.0071054723$ to ten decimal places at equal ratios $1/2$. The later enclosure is independent of the general positive-association argument.

The Chapter 13 dictionary uses ranges as guides. In (33)–(36), the residual-conductor calculation begins at (33), the scaled change of variables is (35), and the loss on pooling overlapping images is (36). In (47)–(48), the first display sets the clock budget and the second gives the ternary isometry. The [formal report](../../Lean/MirrorBalance.md) identifies precisely the parts of (25)–(32) covered by the finite checks.

## Formula destinations in Chapters 16–27

The [citation check](../citations.py) gives a structural route. This pass records the mathematical role of each occurrence. The audit covered **406 links** in the 5,519-occurrence assembly, numbered from one after the header. There were 291 context, 95 indirect and 20 outside links. The seven outside proof links in these chapters are discussed above. The full list includes the introductions and each end of a linked equation range separately.

An input can be logically used even when the ledger reaches it through an intermediate result. For instance, [CH18.PROP002](../../Chapters/CH18.md#CH18.PROP002) applies two different terms of (4), first to the signed grid correction, then to the interior rows. Conversely (9) in [CH16.PROP002](../../Chapters/CH16.md#CH16.PROP002) fixes a Fourier convention. A section table filed after CH23.THM030 or CH25.COR008 does not give the preceding result hundreds of prerequisites.

### Boundary checks

All five interchapter destinations agree with the intended formulas. Chapter 23 distinguishes the cell-weighted comparison [CH20.COR008](../../Chapters/CH20.md#CH20.COR008) from equal row votes, and cites the elementary prime estimates in [CH05.PROP001](../../Chapters/CH05.md#CH05.PROP001) for the public list. Both citations of [Chapter 21, (54)](../../Chapters/CH21.md#CH21.PROP007) use the prime estimate only at modulus one. [CH27.COR013](../../Chapters/CH27.md#CH27.COR013) uses **Chapter 26, (1)** for the strict inequality at $n>5040$. Its sign is $\gamma-F_{26}(n)>0$. Chapter 27’s own (1) gives a binary information cost.

The six destinations under conjecture labels require no open premise.

- [Chapter 24, (65)](../../Chapters/CH24.md#CH24.CONJ001) proves a restricted binary-cube estimate. Its sharp example gives TV divided by maximum reading error equal to $m2^{m-2}$ for $m=t+1$. The unrestricted stability bound stays open.
- [Chapter 24, (68)](../../Chapters/CH24.md#CH24.CONJ002) sums $z^j-1=(z-1)\sum_{k<j}z^k$ for arrival masses. The finite identity needs no exponential moment. Existence of such a moment for some $z>1$ is the open assertion.
- Chapter 27, (134) and (135), belong to a section following [CH27.CONJ001](../../Chapters/CH27.md#CH27.CONJ001). Three references reuse the worked disjunction with scores $7/15,1/5,1$. [CH27.LEM008](../../Chapters/CH27.md#CH27.LEM008) divides by the positive cylinder probability $1/m(S)$ from (135). No universal assignment of arithmetic volumes is assumed.

### More precise wording

The occurrence numbers below identify the initial rendering. The table records the clarified readings. Inserting (141a) in the cofactor row and (15a) in the pair row shifts subsequent ordinal numbers in the assembly.

| Occurrences | Location | Reading |
|---|---|---|
| 2199 | [CH18.COR002](../../Chapters/CH18.md#CH18.COR002) | The bound by $B$ follows from the second inequality of (4) since $V(f)\le1$. |
| 2413 | [CH19.LEM004](../../Chapters/CH19.md#CH19.LEM004) | The two words CVC and VAVA introduced just before (2a) have positive orientation at expenditure six. |
| 2909 | [Chapter 21, part G](../../Chapters/CH21.md#CH21.COR006) | In the definition just before (22), $U$ denoted the sum of the primes themselves. |
| 3795–3796 | [Chapter 23, part O](../../Chapters/CH23.md#mixing-audit), Noether and overshoot | Labels on a face of product at least $N^{3/2}$ identify an early row. On the full wheel the only exception is $p=5$ by (171)–(171a). |
| 3798 | Same table, Gödel and mixed radix | A legal word fixes an output cylinder and a marked address by (41) and the definition following (167). |
| 3816–3817 | Same table, Gauss–Green and overshoot | The final partial run decides whether a cofactor survives (141)–(141a). Its surviving fraction enters the concentration bound (169). |
| 4140 | [Chapter 24, closing inventory](../../Chapters/CH24.md#CH24.COR008) | Applying (54) to the three tests of CH24.COR007 gives $W_\infty/H>0.9653$ and $\Delta_\infty<0.00389$. |
| 4703 | [Chapter 25, closing inventory](../../Chapters/CH25.md#CH25.COR008) | Per scan by (21), the bound after (34) and (45), with the extensions from (15a). |
| 5077 | [CH26.COR010](../../Chapters/CH26.md#CH26.COR010) | The identity in (125) compares this optimized cost with a separate quantity $E_p$, whose fluctuations do not enter the calculation. |

Two distinctions matter in part O. At $p=5$, $N=31$, the early units 2 and 5 agree modulo 3 and their product is $31\bmod7$. They share an orbit. For an admissible cofactor, (141) gives its least permitted index and (141a) counts all the lifts through the upper cutoff. The entropy optimization in (169) takes the surviving fraction as data.

In Chapter 25 the root law (64) is an explicit hypothesis where required. The conditional price in (117) needs the two-sided prefix count and does not determine $U(W=0)$. The proof of (111) includes almost-sure convergence of the void indicators, so the assertion about eventual voids has the necessary strength. The reference to (228) in the Lean note concerns the determinant used for each pair. The summability proof remains mathematical prose.
