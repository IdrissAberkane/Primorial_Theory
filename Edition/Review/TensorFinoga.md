# The same eighteen starts through division and exchangeability

This review supports the two tensor items in [the integration plan](../../NextVersion/Integration.md). The window in [the opening](../Chapters/Census.md) has **starts** $72\le n<90$ and **centres** $73\le x=n+1<91$. All counts below use each site once. At the prime $q$ the centre fails on $F_q=\{-1,1\}\bmod q$. The two labels coincide at two. The master modulus is 210 and the full test has 15 passing addresses. The Haar count on eighteen starts is $9/7$.

## From the matrix to the tensor

The tests at two and three require $x\equiv0\bmod6$. The surviving centres are $x=6z$ for **three consecutive quotients** $z=13,14,15$. For the surviving row $6\equiv1\bmod5$ and $6\equiv-1\bmod7$. Thus both strike sets still read $\{-1,1\}$ in quotient coordinates. Five removes exactly the middle quotient. Seven removes exactly the ends.

| Start $n$ | Centre $x$ | Matrix residues at $2,3,5,7$ | Full numerals of $x$ in the same bases | $z$ | New strike |
| ---: | ---: | --- | --- | ---: | --- |
| 77 | 78 | $(0,0,3,1)$ | $1001110_2,\ 2220_3,\ 303_5,\ 141_7$ | 13 | $77=7\cdot11$ |
| 83 | 84 | $(0,0,4,0)$ | $1010100_2,\ 10010_3,\ 314_5,\ 150_7$ | 14 | $85=5\cdot17$ |
| 89 | 90 | $(0,0,0,6)$ | $1011010_2,\ 10100_3,\ 330_5,\ 156_7$ | 15 | $91=7\cdot13$ |

* **Successor and angle.** The carry $83=146_7\to84=150_7$ changes the angle from $6/7$ to zero. A zero on the centre row passes the test at seven. The neighbouring endpoint 85 fails at five. This complements the existing $17\to18$ illustration in [the Euclidian layer](../../NextVersion/Euclidian_layer.md).
* **One branch.** Successive divisions of 78 by $2,3,5,7$ give remainders $(0,0,3,2)$ in reading order. Indeed $78=0+2\cdot0+6\cdot3+30\cdot2$. Its matrix has last entry **one**. At 17 the mixed digits happen to agree with the residues on the ordered primes $2,3,5$.
* **Forward sampling.** In [STEP.LEM001](../Chapters/Stride.md#STEP.LEM001) take $Q=210$, $B=6$, $D=35$, $X=73$, $d=1$, $L=18$. Output row zero selects exactly the indices $5,11,17$ and has mass $1/6$. On a complete block each of the 35 quotients occurs once in this row. Here three occur. The conditional TV against the uniform quotient is $32/35$.

**Why keep the low label?** Recut the same surviving centres after five at $B=30$. Now $78=18+30\cdot2$ and $90=0+30\cdot3$. Pooling the bare quotients $\{2,3\}$ modulo seven puts the perfect mirror at six. Testing these quotient labels directly against $\{\pm1\}$ would register zero strikes. Restoring each low label gives $\{1,6\}$, the perfect mirror at zero and **two** strikes. Both pooled laws have the same TV from Haar and mean mirror defect $5/7$. Separately each occupied row has quotient TV $6/7$. The distinction is the row-dependent change of coordinates. For $x=b+Bz$ with $q\nmid B$, the pivot $t$ pulls back to $(t-b)B^{-1}$ and $F_q$ pulls back to $(F_q-b)B^{-1}$ modulo $q$.

## A phase calculation for the progression

[FINOGA.COR001](../Chapters/Finoga.md) and [TENSOR.THM003](../Chapters/Tensor.md#TENSOR.THM003) give the same number for a progression on an odd prime clock. One can recover the individual pivots too. For $x=x_0+jd$, $0\le j<L$, $\gcd(d,q)=1$, write $L=hq+r$, $0\le r<q$, and $\|a\|_q=\min([a]_q,[-a]_q)$. Then

$$
 a_t=2(t-x_0)d^{-1}-(r-1)\pmod q,\qquad
 \eta_t=\frac{\min(\|a_t\|_q,r,q-r)}L,\qquad
 \bar\eta=\operatorname{TV}(P,U_q)=\frac{r(q-r)}{qL}.
$$

In stride order the extra visits occupy $0,\ldots,r-1$. Reflection at $t$ sends this arc to its translate by $a_t$. For $r\le q/2$ the one-sided loss is the smaller of the displacement and the arc length. For $r>q/2$ take complements. Each unmatched position contributes $1/L$ to TV. For the mean, the $r(q-r)$ unequal pairs of weights differ by $1/L$. If $r>0$ the unique perfect pivot is $x_0+(r-1)d/2$ modulo $q$, where division by two is modular. For a full number of turns every pivot works. The argument for this formula uses oddness and an invertible step. The assertion in FINOGA.THM001 that two perfect mirrors force uniformity for any law uses a generator, guaranteed for distinct pivots at an odd prime.

| Population before testing seven | Counts in order $0,\ldots,6$ | Perfect pivot | $\eta_0$ | $\bar\eta$ | Mass on $\{\pm1\}$ | Excess over $2/7$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| All 18 centres | $2,2,2,3,3,3,3$ | 1 | $1/9$ | $2/21$ | $5/18$ | $-1/126$ |
| Pass two and three | $1,1,0,0,0,0,1$ | 0 | 0 | $4/7$ | $2/3$ | $8/21$ |
| Also pass five | $0,1,0,0,0,0,1$ | 0 | 0 | $5/7$ | $1$ | $5/7$ |

Here the fresh clock stays fixed and the population changes. The increase in the last two defect means is specific to these data. In general, set $H=\{i:p_i>1/q\}$. By the crossing sum in FINOGA.THM001,

$$
 \bar\eta-\operatorname{TV}(P,U_q)
 =\frac1q\left(\sum_{i<j,\ i,j\in H}|p_i-p_j|
            +\sum_{i<j,\ i,j\notin H}|p_i-p_j|\right).
$$

Indeed every difference across this cut has the same sign when oriented from $H$ to its complement. Equality of the two statistics holds precisely when the weights take at most two values. An arbitrary filtered law can have more levels.

## What the smaller tests miss

In the row $x=6z$, the pair of visible labels $([x]_5,[x]_7)$ is uniform on $(3,1),(4,0),(0,6)$. Each label determines the other. The selection in [LAW.PROP001](../Chapters/Law.md#LAW.PROP001) therefore has

$$
 \log(35/3)=\log(5/3)+\log(7/3)+\log3 .
$$

The last term is mutual information in nats. The pass flags are complements. Multiplying their observed marginal probabilities would predict $3(2/3)(1/3)=2/3$ hits. The full Haar prediction is $3(3/5)(5/7)=9/7$. The joint observation gives zero.

In [FACE.THM002](../Chapters/Faces.md#FACE.THM002), $B=\{2,3\}$ gives $S_B=3$, $S_{B5}=2$, $S_{B7}=1$ with no double failure. The three signed errors $0,1/5,-8/7$ give $D_B-D_{B5}-D_{B7}=33/35$. This is the required combination of proper-test errors. The deficit on the complete test is $9/7$. In [FINOGA.THM002](../Chapters/Finoga.md#FINOGA.THM002) the lost count in order five then seven is $3(-1/15)(5/7)+2(5/7)=9/7$. The two computations use the same sites. Adding the two prices would count the same failure twice.

**Return to the physical window.** At cutoff seven the Legendre experiment uses starts $8,\ldots,47$ and centres $9,\ldots,48$. The row $x=6z$ now has $z=2,\ldots,8$. Five leaves $z=2,3,5,7,8$. Their centres $12,18,30,42,48$ read $5,4,2,0,6$ modulo seven. Here $\eta_0=2/5$ and $\bar\eta=2/7$. Seven strikes centre 48 since its right endpoint is 49. Four pairs survive against the full Haar prediction $20/7$. The earlier eighteen-start experiment lies outside this Legendre window.

## Crosswalk and wording checks

The following readings use [CRT Haarness](../../NextVersion/Primorial_Theory_CRT_Haarness.tex), [Nested Primorial Tensors](../../NextVersion/Nested_Primorial_Tensors.tex) and the existing [declaration decisions](Tensor.tsv). The editor can retain one primary proof at each named address.

| Source passage | Primary home and precision |
| --- | --- |
| CRT lines 724–797 and NPT lines 241–334 | TENSOR.LEM001 and TENSOR.THM001. Each prime cell stores a full numeral, equivalent to its first quotient and remainder. The collection over all primes at one integer is the record indexed by a spectrum on the canonical block. A spectrum can recur on a longer list while its numerals change. The two manuscript column origins give translated windows. |
| CRT lines 2657–2723, 2865–2950 and NPT lines 2653–2787 | TENSOR.LEM002. Keep the low carry on the moving base axis and the global wrap for higher powers. In the phrase about changing just one quotient reading, specify the complementary axes $\ell\ne j$. The deeper reading at the base prime itself need not stay fixed. |
| CRT lines 2740–2820, 3167–3365 and NPT lines 2810–3017 | At TENSOR.THM001 write the lifted representative as $[a]_D+jD$ when calling $j$ the appended mixed digit. DIGIT.LEM001 covers joint low prefixes. A single terminal digit after other divisions requires the separate tests of DIGIT.THM002–003. |
| CRT lines 10452–10699 and NPT lines 3046–3357 | TENSOR.THM002–003 and TENSOR.COR001 supply the arithmetic edge. STEP.LEM001 supplies the actual conditioning weights. Retain the origin and use the accessible coset for a nonunit step. |
| CRT lines 6385–6422, 12236–12244 and NPT lines 7597–7627 | TENSOR.THM004 compares angular averages with a declared prime menu. The integer 210 has four zero angles on the wheel through seven. The strict moving menu at 210 also has 11 and 13, giving $35/858$. NPT’s nominal cut of length $p^2$ and the physical centre cut of length $p^2-p-2$ differ. |
| CRT lines 7007–7078 and NPT lines 3787–3873 | LAW.PROP001 and FACE.THM001–003. Separate disjoint-coordinate independence on a complete uniform block from the possible dependence in a selected row. The cyclic readings in DIGIT.THM005 may omit 70 output words over 210 inputs even though every input was read. A twin void is a failure of a specified event. |

**Verification scope.** Independent integer and rational enumeration checked the pivot formula and mean against direct reflection for 44,700 progressions. The ranges were odd moduli $3,\ldots,21$, every initial residue, every invertible stride and $1\le L\le2q$. Enumeration of all 210 origins at length eighteen gave 24 voids, with minimum largest proper-test error $8/7$ at 72 and 119 alone. Direct substitution in the two FACE.THM003 witness tables gave $11/35$ and $4/5$. The cyclic readings in orders $(2,3,5,7)$ and $(2,3,7,5)$ omitted 70 and 66 addresses respectively and passed every one-axis deletion check. The moving angular averages at 210 and 4549 reproduce $35/858$ and $0.696378$ to the precision quoted. These checks cover finite examples. The phase formula is justified by the arc argument above.

## Closing the progression audit

The [reader calculation](../Chapters/Pivots.md) includes PIVOT.EX001, LEM001, THM001–002 and EX002. The low label is part of the address. In the actual Legendre window the last admissible **start** is 47, with **centre** 48, so the endpoint 49 must be tested. The last row is $z=8$ before seven. Deleting it one step early leaves the same terminal total but gives incorrect pivot and mean defects at that step.

PIVOT.LEM001 uses invertibility of two on an odd clock for the mean over pivots. The sharp upper bound follows by the triangle inequality at uniform mass. The lower bound is attained exactly at uniformity or on two weight levels. In PIVOT.THM001 a nonunit progression has support in one coset and its reflected image is disjoint unless the pivot is in the same coset. The reduced clock has odd length and the reduced stride is a unit. The one-point clock requires no inverse. When $g>1$, every visited site has at least its full-clock uniform mass. A complete turn can thus be perfect for the accessible reference while its discrepancy from full Haar is positive.

PIVOT.THM002 compares arcs in the same stride order on the same fresh clock. At each unordered pair of cells, the difference between the sum of the individual absolute differences and the pooled absolute difference is twice the smaller directed count. Vanishing savings are equivalent to nested arcs, including ties and empty arcs. The start and exclusive-stop multisets coincide precisely when the step derivative of the arc multiplicity vanishes. The unit stride makes this equivalent to constancy on the whole clock. This is a count-level sharpening of the sum of separate boundary costs. It gives no strict bound for all physical windows.

The [Python check](../Checks/pivots.py) covers 44,316 prime progressions, 69,918 weighted laws and 40,696 multisets of labelled arcs. Additional composite and single-point cases overlap the prime tests and are reported separately. The [Lean check](../Checks/pivots.lean) covers the four filters, the two complete physical lists before and after seven, a weighted law, the carry example and all 210 mixed-digit reconstructions. The general identities have written proofs. The same check now includes the nominal and certified lists at thirteen. In the Lean predicate add a full period before subtracting one, since natural subtraction at the formal zero would otherwise truncate and give a false rejection.
