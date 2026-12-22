# What the CRT appendix certifies

[Appendix C](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12549-L12860) names 55 of the 118 theorems. Its six chains explain how to use them. The steps that need the most care are **choosing the sample**, **changing the observed quotient** and **turning permission into primality**. Three different experiments with 210 expose all three issues.

## Three failed claims, with the populations restored

**[CRT.FAILEDCLAIM001 · Anti-Legendre primality symmetry](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L5438-L5460).** Reflect the integers in $[2,49]$ through $x\mapsto210-x$ to $[161,208]$. Each cut has eleven units modulo 210. All eleven low units are primes, whereas only nine high units are. The two exceptions are $23\mapsto187=11\cdot17$ and $41\mapsto169=13^2$. Both composites are coprime to 210. The low cut lies below $11^2$ and the high cut lies above it. At the previous stage $P=30$ the high cut $[5,28]$ is still below $7^2$, an exception to the [caption](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12197-L12206). It contains seven primes, six of which pass the mask. See [PARK.PROP001](../Chapters/Parking.md#L147) and charts **anti** and **scope-mirrors**.

**[CRT.FAILEDCLAIM002 · Raw pointwise CCT](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L6376-L6425).** For $n\ge5$ average $[n]_r/r$ over the primes $r^2<n$. The six primes at 210 give residues $(0,0,0,0,1,2)$, hence $A(210)=(1/11+2/13)/6=35/858\approx0.040793$. The unconditioned block mean of this menu is $0.387998$ to six places. The nineteen primes through 67 at $4549$ give $A(4549)=0.696378$ against $0.454506$. These are failures of **exact centring at every input**, one on either side of $1/2$. The source’s approximation sign has no tolerance. The first example defeats any uniform tolerance below $197/429$. Neither observation contradicts the asymptotic pointwise estimate of [CH05.THM002](../../Chapters/CH05.md#L584). The fixed wheel through seven sees only four zero residues at 210. See [TENSOR.THM004](../Chapters/Tensor.md#L249) and **raw**.

**[CRT.FAILEDCLAIM003 · Exact certified mirror fertility](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L10088-L10126).** Hold the cut $[2,121)$ fixed. The sign convention is class 1 minus class 5 modulo six. This experiment compares two labels on the same interval. The first failed claim reflected the interval itself.

| Population | Class 1 | Class 5 | Difference |
| --- | ---: | ---: | ---: |
| All integers in the cut | 19 | 20 | −1 |
| All primes as written in the two displayed set builders | 13 | 15 | −2 |
| Certified survivors with the full 210 mask | 12 | 14 | −2 |

The displayed counts require the extra condition $\ell>7$ or equivalently, among primes, $\gcd(\ell,210)=1$. This removes 7 from the first class and 5 from the second. The survivors in the first class are $13,19,31,37,43,61,67,73,79,97,103,109$. In the second they are $11,17,23,29,41,47,53,59,71,83,89,101,107,113$. Each class has 24 permitted lifts on the full wheel. The 119 visits occupy a single incomplete turn modulo **210**, so its edge accounts for the entire gap of two. The one-vote bound modulo six applies to the first row only. See [PARK.PROP001](../Chapters/Parking.md#L147), **parking-9** and the [mirror readings](TensorReadings.md).

## How to reproduce the crosswalk

1. Split every grouped reference in [C.1](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12558-L12614) and [C.2](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12615-L12755). Match each label to a unique declaration in the [source inventory](../../NextVersion/manuscripts.tsv) and check the label inside the indicated span. The fourteen themes give 54 distinct references. The chains have 26 mentions, including two of theorem 009. Only 076 is new. Thus the 80 mentions give **55 different theorems**. The decisions for those 55 are 40 merges, eight strengthenings, three retentions, three restrictions and one correction.
2. Take **every** CRT key in that inventory, including the other 63 theorems and the one lemma. Check each opening and closing environment, then join by key to [Tensor.tsv](Tensor.tsv) and by source ID to the [source concordance](../../NextVersion/ranking-sources.tsv). The 321 declarations comprise 118 theorems, one lemma, seven propositions, 41 corollaries, 113 definitions, 14 warnings, nine examples, 12 conjecture occurrences, three principles and three failed claims. The [section register](../../NextVersion/sections.tsv) places them in S02–16. The [section review](Tensor.md) also covers S01 and S17–21, including the conventions, notation and scope.
3. For each of the 20 destinations below, check its ID at the chapter and line in [new results](../../NextVersion/new-results.tsv), read the [declared direct inputs](../../NextVersion/supplement-dependencies.tsv), then find the ID in the [chart references](../../NextVersion/chart-index.tsv). Each destination has a proof location and chart coverage. A destination can supply a calculation, a restriction or a counterexample. Shared destinations do not turn several source statements into independent proofs.
4. Keep these supplementary addresses distinct from the [numbered claim ledger](../../Ledger/claims.json). For the numbered comparisons below, check status there and the statement at the line in the [numbered location register](../../Ledger/edition-claims.tsv). All 21 numbered comparisons have status **proved** for their stated implications or equivalences. A comparison is not necessarily a direct dependency. For example TENSOR.THM004 uses TENSOR.THM001, TENSOR.THM003 and CH05.THM002. Its elementary waiting formula also appears in CH23.THM037.

### Find a theme in C.1

The three-digit numbers abbreviate CRT.THEOREM, with inclusive ranges. Read down the left half, then down the right.

| Theme | References | Theme | References |
| --- | --- | --- | --- |
| CRT and Haar | 001–003 | Legendre certification | 042–044 |
| Divisor hypercube | 004–007 | Certification decay | 047–050 |
| Interval edges | 008–011 | Overshoot and CCT | 051–052, 056, 062 |
| Transport | 014–018 | Arithmodynamics | 064–065, 067, 070 |
| Digit depth | 021–024 | Maxwell demons | 077–080 |
| Units and refinement | 027–028, 032, 036 | Compressive geometry | 083–084, 088–089 |
| Gaps and constellations | 039–041 | Representative geometry | 103–104, 107, 117 |

### All theorem addresses by proof

The count column includes **all declaration kinds**. The two lists partition the 118 theorem keys. A dash means no theorem in that column. CRT.LEMMA001 goes to TENSOR.THM002.

| Proof and retained content | Count | Named by C | Other theorems |
| --- | ---: | --- | --- |
| [TENSOR.LEM001](../Chapters/Tensor.md#L15) · Division and digits | 6 | 021 | — |
| [TENSOR.THM001](../Chapters/Tensor.md#L47) · Addresses and refinements | 27 | 001–007, 023–024 | 019, 109 |
| [TENSOR.LEM002](../Chapters/Tensor.md#L73) · Carries and wrap | 20 | 014–018 | 020 |
| [TENSOR.PROP001](../Chapters/Tensor.md#L99) · Distance and commutation | 11 | — | 091–095, 097 |
| [TENSOR.THM002](../Chapters/Tensor.md#L129) · Exact residual counts | 50 | 008–010, 022, 076–077, 103, 107, 117 | 013, 073–075, 108, 110–111, 113–114, 118 |
| [TENSOR.COR001](../Chapters/Tensor.md#L149) · Accessible cosets | 1 | — | 106 |
| [TENSOR.THM003](../Chapters/Tensor.md#L161) · Variation and entropy | 42 | 064–065, 067, 104 | 066, 068–069, 071–072, 105, 112, 116 |
| [TENSOR.PROP002](../Chapters/Tensor.md#L209) · Map costs and alignment | 32 | 078–080, 083–084, 088–089 | 081, 085–087, 090 |
| [TENSOR.THM004](../Chapters/Tensor.md#L249) · Fixed and moving prime lists | 36 | 051–052, 056, 062 | 053–055, 057–061, 063 |
| [PARK.LEM001](../Chapters/Parking.md#L19) · Unit lifts and permitted constellations | 38 | 011, 027–028, 032, 036, 041 | 025–026, 029–031, 033–035 |
| [PARK.THM001](../Chapters/Parking.md#L38) · Unit gaps | 10 | 039–040 | 037–038 |
| [PARK.THM002](../Chapters/Parking.md#L65) · Certification and composite layers | 16 | 042–044, 047–050 | — |
| [PARK.PROP001](../Chapters/Parking.md#L147) · Three mirror tests | 20 | — | 045–046, 098–102 |
| [PARK.THM007](../Chapters/Parking.md#L162) · Boundary returns | 2 | — | 115 |
| [PARK.PROP002](../Chapters/Parking.md#L278) · Physical twin interval | 3 | — | 012 |
| [LAYER.THM001](../Chapters/Layers.md#L46) · Uniform error across layers | 1 | — | — |
| [LAW.PROP002](../Chapters/Law.md#L32) · Independent boxes | 1 | — | — |
| [LAW.THM004](../Chapters/Law.md#L227) · Selection and changed weights | 1 | 070 | — |
| [CODE.PROP001](../Chapters/Encoding.md#L24) · Missing decoder inputs | 3 | — | 082, 096 |
| [CODE.THM001](../Chapters/Encoding.md#L40) · Simultaneous alignment test | 1 | — | — |

The spine misses all five theorems of S14 and the physical conversion 012. Keep the two mirror experiments and the certified twin interval visible even when teaching only the spine.

## Six chains and their missing hypotheses

Let $D$ be the observed modulus, $A$ the test, $m=\#A$, $d=m/D$, $L=hD+s>0$ with $0\le s<D$. For visits $a+ut$ with $0\le t<L$ and $\gcd(u,D)=1$, let $E$ be the first $s$ visited residues. For the success count $C$,

$$
 C=hm+\#(A\cap E),\qquad \Delta=C-Ld=\#(A\cap E)-sd.
$$

| C.2 chain and source numbers | What makes the inference valid |
| --- | --- |
| [Haar and interval](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12621-L12642) · 001, 002, 008, 009 | [CH01.LEM001](../../Chapters/CH01.md#L67) gives addresses. [CH01.THM001](../../Chapters/CH01.md#L185) supplies the hierarchy. [CH01.PROP001](../../Chapters/CH01.md#L382) uses the order of visits. Complete turns alone determine $hm$. The residual arc determines the local answer. |
| [Divisor hypercube](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12644-L12661) · 004, 005, 076 | [CH02.LEM001](../../Chapters/CH02.md#L49) distinguishes complementary digits. Equal fibres imply uniformity conditional on the old label under full Haar. For the same sample and reference the signed errors add over each fibre under any projection. Adding absolute losses at several resolutions can charge one deficit repeatedly. |
| [Transport](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12663-L12680) · 014–017 | Subtract the global wrap $wP$ before division at depth $p_j^k$. For a base-axis step of size $b$ with old residue $r$, the quotient displacement at each other prime is $-bp_j^{-1}+\lfloor(r+b)/p_j\rfloor$. The last term corrects [018](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L2657-L2684). Modulo six, adding the idempotent 3 to 1 changes the quotient upon division by two from 0 to 2. Omitting the carry predicts 1 modulo three. |
| [Permission and certification](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12682-L12705) · 027, 032, 042, 044, 049 | Take the **initial** prime segment $P=p\#$ with next prime $q$. Every prime factor of a permitted integer $n\ge2$ is at least $q$. The first accepted composite is $q^2$. Up to but excluding $q^3$ each accepted composite is a product of two such primes, allowing equality. Reflection alone supplies no least-factor bound. [CH22.LEM001](../../Chapters/CH22.md#L77) counts permission for offsets. |
| [Demon](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12707-L12728) · 009, 077, 070, 078, 080 | At $0<d<1$ a void needs $L<D$ and $m\le D-L$. These suffice for freely placed cells only. Signed conservation also uses 074–076. Conditioning Haar on success costs $-\log d$ nats, exclusion costs $-\log(1-d)$, a description has a separate length in bits. [CH23.LEM014](../../Chapters/CH23.md#L3616) separates a table from a recipe. |
| [Compressive to representative](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12730-L12753) · 088, 103, 104, 107, 117 | Check that the **observed** law follows the declared orbit. With the unit step above, total variation is $s(D-s)/(DL)$. With $g=\gcd(u,D)>1$ restrict to the accessible coset of size $D/g$, then restore its reference shift. [CH16.LEM002](../../Chapters/CH16.md#L208) tracks the effective quotient. |

## Eleven shuttles in C.3

The [shuttle list](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12756-L12816) has no individual declaration labels. These are the tests for transferring each assertion.

| Transfer | Check at the receiving end |
| --- | --- |
| 1 · Motion to conservation | If $\Phi U=\sigma\Phi$ with bijections $U,\sigma$, the measured masses are relabelled after pushing the sample forward. [CH13.LEM003](../../Chapters/CH13.md#L400) supplies compatibility. [CH13.LEM001](../../Chapters/CH13.md#L81) transports signed defects before adding them. Opposite signs can cancel. |
| 2 · Division to congruence | TENSOR.LEM001 reads the **least significant** $a$ digits at modulus $q^a$. One matrix residue records only the last digit. |
| 3 · Overshoot to Haar | TENSOR.THM001 gives one canonical address $x$ for a prescribed spectrum. [CH23.THM037](../../Chapters/CH23.md#L5052) gives the waiting time $[x-a]_D$ from a cut $a$. A hit requires this to be below $L$. |
| 4 · CCT to overshoot | Recompute $R(n)=\{r\text{ prime}:r^2<n\}$ at the actual representative or lift. At 49 it omits seven. At 50 it includes seven. |
| 5 · CCT to cost | For prescribed primes $M$, take $C_0=M\cap R(n)$, $\lambda=\#C_0/\#R(n)$ and nonempty $U=R(n)\setminus C_0$. TENSOR.THM004 gives $\lvert A(n)-A_U(n)\rvert\le\lambda$. Equality holds for empty $C_0$, correcting [COROLLARY028](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L6538-L6546). An asymptotic half-law follows for $n\to\infty$ and $\lambda\to0$ using CH05.THM002. |
| 6 · Haar to entropy | On $D$ cells, divergence from Haar equals $\log D-H$, zero exactly at uniformity. See [CH10.THM001](../../Chapters/CH10.md#L107) and [CH10.LEM002](../../Chapters/CH10.md#L286). |
| 7 · Entropy to parking | Under pooling, compare with the **pooled reference**. In 068 the divergence inequality survives. Shannon entropy itself falls from $\log6$ to $\log2$ when six uniform cells are pooled by parity. Selection followed by reweighting adds the conditional divergence in LAW.THM004. |
| 8 · Edge to floor and ceiling | TENSOR.THM002 gives maximum absolute count error $s(D-s)/D$. For $s>0$ the choice $A=E$ attains it and costs $\log(D/s)$ to select. More generally, if $A$ captures fraction $\alpha$ of $E$, [111](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L11063-L11095) gives $s(\alpha-d)$. Keep this evidence separate from 110 on nested projections. |
| 9 · Reversible map to information cost | TENSOR.PROP002 and CODE.PROP001 require common decoder inputs. In 082 charge for the missing input space given the output space. In 096 a list of primes need not identify the queried axis. |
| 10 · Geometry to motion | TENSOR.PROP001 takes a shortest arc on each axis and adds lengths for the specified unit moves. Coordinate translations commute. This finite argument concerns endpoints and displacements. |
| 11 · Flat motion to representative sample | Check the ordered quotient and multiplicities before invoking the interval estimate. [CH16.PROP001](../../Chapters/CH16.md#L139) handles concatenation. [CH16.COR001](../../Chapters/CH16.md#L173) handles a union counting repeated sites once. Independent Cartesian lists instead use [LAW.COR002](../Chapters/Law.md#L50). |

## Nine boundaries to retain from C.4

The [warnings](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12819-L12858) are useful editing tests. The second and fourth in particular need precise quantifiers.

1. State the tested primes and the certification interval. Adding a factor already tested allows every lift of a unit. A fresh $q$ permits $q-1$ of its $q$ lifts. An endpoint passing the mask can still be 1.
2. Replace any necessary length rule expressed only in terms of $L/D$ by the actual variation formula above. For unit steps, exact joint Haar is equivalent to $D\mid L$. As $D$ grows, $L=D-1$ yields variation $1/D$ while $L=3D/2$ for even $D$ yields $1/6$. Many complete turns suffice for small variation. Good separate marginals need not control a joint test.
3. At depth two in base two the block $[0,30)$ gives counts $(8,8,7,7)$ modulo four. Divisibility by two alone cannot give four equal counts.
4. Distinguish finite centring, sparse deletion and the asymptotic angular theorem. The strict moving menu is empty at $n=2,3,4$.
5. For a certified imbalance count lifts at the full certifying modulus. Keep **parking-9** distinct from **parking-10**, which needs actual-prime error estimates.
6. A short program can select the first half of a block and miss the entire second half. Require an alignment estimate or an explicit cost for the distinguished phase. See [the encoder review](Encoding.md).
7. To invert a projection retain the missing fibre label. [CH01.LEM002](../../Chapters/CH01.md#L133) gives independent coordinate symmetries. Unit multiplication fixes zero, so a permutation alone gives no orbit mixing.
8. Carry histories can depend on the route while commuting coordinate steps have the same endpoint. Keep the route and base as decoder inputs when reporting the history.
9. Respect the [definition of an honest progression](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L10375-L10415). The cycle $0,2,4,1,3,5$ on six sites has parity counts $(2,0)$ in its first two visits, at variation $1/2$. This refutes the broader inference in **tensor-cycle**. The unit-step theorem survives. The [compatibility condition of 114](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L11265-L11289) and [qualification in 118](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L11594-L11602) already protect the stated transports.

## Twelve conjecture occurrences, eight questions

Numbers here abbreviate CRT.CONJECTURE. Keep the individual keys and chart links in the [formal register](../../NextVersion/formal-questions.tsv).

| Keys | Status and decisive hypothesis |
| --- | --- |
| 001, 005 | **Strict unit-gap growth proved** for $D>2$ and a fresh odd prime $q$. At least $q-2$ copies of any old gap survive. Deleting a left endpoint of a largest gap makes a longer one. At $D=3$, adjoining two changes the support from $\{1,2\}$ to $\{2,4\}$ with no growth in size. |
| 002, 007 | **Sparse deletion proved** with error at most $\lambda+O(n^{-1/24})$ for $n\to\infty$ and a nonempty remaining list. |
| 003, 009 | **Deferred** beyond the affine normal form. Specify the recursive map class, cost and meaning of each level before testing smoothness. |
| 004, 010 | **Conditional** for actual primes in fixed mirror classes. A common main term $M$ and endpoint errors $e$ yield a ratio tending to one on $(a,b]$ when $M(b)-M(a)>0$ and $e(a)+e(b)=o(M(b)-M(a))$. |
| 006 | **Layer estimates proved** at fixed powers in [PARK.THM006](../Chapters/Parking.md#L103) and with absolute error summed over layers in LAYER.THM001. Relative errors at each layer’s first appearance need separate control. |
| 008 | **Specified tests proved** for Fourier alignment and for a conditional program with the start’s description deficit. A general estimate at physical zero remains open. |
| 011 | **Independent boxes resolved.** For consecutive sides with multiplicity, write $s_i=[L_i]_{D_i}$. Joint variation vanishes exactly when $\sum_i s_i(D_i-s_i)/L_i^2\to0$. Correlated indices require separate analysis. |
| 012 | **Two readings resolved.** Every fixed finite intersection recurs one step from the boundary infinitely often. At any fixed radius the fraction of old axes returning tends to zero. See [the boundary review](TensorReadings.md). |

## Numerical controls from Appendix A

Independent enumeration recovered the numerical entries in **52 rows across eight tables**. Use trial division through the integer square root for primality, retain multiplicities for products and round averages only after summing exact fractions.

| Tables | Rows | Independent check |
| --- | ---: | --- |
| [Circular gaps](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12075-L12105) | 6 | Sort the units and append the first plus the period. At 30030 the support skips 20 and reaches 22. At 510510 all even lengths from 2 through 26 occur among 92,160 gaps. |
| [First layer, counts and precision](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12106-L12170) | 5 + 5 | Compare the permitted composites in $[q^2,q^3)$ with the sorted products of primes $q\le r\le t$ with $rt<q^3$. For cutoffs $5,7,11,13,17$ the false counts are $25,90,131,292,361$. |
| [Reflected cuts](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12171-L12207) | 5 | Reflect the filtered low list, then test primality again. The high precisions are $6/6,9/11,15/25,14/33,21/54$. |
| [Angular data and lifts](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12208-L12292) | 8 + 10 | Use primes through $\lfloor\sqrt{n-1}\rfloor$ at each input. At $P=510510$ both lists have 127 primes. The averages at $P-1,P$ are respectively $0.503329,0.465138$. |
| [Classes modulo six and thirty](../../NextVersion/Primorial_Theory_CRT_Haarness.tex#L12293-L12344) | 5 + 8 | Pool survivors in $[2,q^2)$ by residue. The five signed differences modulo six are $0,-2,0,-3,-3$. The four pairs modulo thirty account for all 26 and 65 survivors at the indicated cutoffs. |

## Return to FINOGA and the prescribed window

For prime $p\ge5$, the strict twin-centre mask has $\prod_{5\le r\le p}(r-2)$ addresses, over primes $r$. The address zero passes but gives $(-1,1)$. The physical centres $p+2,\ldots,p^2-1$ correspond to starts $p+1,\ldots,p^2-2$ in [CH25.PROP002](../../Chapters/CH25.md#L460). Both endpoints now exceed $p$ and are at most $p^2$. The full mask therefore counts actual twins exactly on this cut. For patterns requiring an empty interior, [CH25.LEM006](../../Chapters/CH25.md#L814) adds separate interior conditions.

At $p=7$ the 40 physical centres have Haar prediction $20/7$. Four pairs survive. The [eighteen-start experiment](TensorFinoga.md) elsewhere on the same wheel has no survivors despite a prediction of $9/7$. At its last strike the two remaining centres have equal weight on $\{-1,1\}\bmod7$. One perfect mirror coexists with extinction. [FINOGA.THM001](../Chapters/Finoga.md#L33) computes mean exchange defect $5/7$ there. [FINOGA.THM002](../Chapters/Finoga.md#L67) transports the successive signed excesses with the remaining survival factors. Both orders give the same missing count. Adding their costs would charge the same loss twice.

[CH22.THM001](../../Chapters/CH22.md#L128) studies translated windows. The uniform accuracy regime in [CH24.THM003](../../Chapters/CH24.md#L456) requires an exponent tending to infinity, whereas the physical length has exponent tending to two. [CH25.COR004](../../Chapters/CH25.md#L2605) proves equivalence to the fixed prime-tuple prediction for the stated limiting ratio. Neither the appendix nor the crosswalk supplies a bound forcing survival at every sufficiently large physical origin. The next estimate must control the actual filtered populations or their joint error at that origin.
