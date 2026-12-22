# One direction through the twin-prime window

A peak on one prime clock may occur at a different residue from a peak on the next. How far along the integer line must one go to see **all** the peaks at once? What can a short search see instead? We keep the original sieving history throughout. A direction changes the histogram entries we read. Only direction zero records the actual departures. After the finite examples, [interchange two observed endpoints](#readings) to see exactly what a signed reading measures.

### SHIFT.LEM001 · Three prices and one address {#SHIFT.LEM001}

Use the [fixed grid and the inclusive stop](#static). Start after the initial primes through $w$ with positive paired population, keeping the partners of broken pairs in the individual count while alive. In the notation of [the physical charge](#STOP.THM001), the price of reading $a$ just before $q$ is
$$
 f_q(a)=\frac{F_q(a)}{R_q}-\frac{2E_q(a)}{N_q},\qquad
 \chi_q=\max_a f_q(a).
$$
Include the first charged prime $Q$ after which $R_Q-F_Q(0)<H\log Q/Q$, and stop there. If there is no crossing, use the whole list. In either case write $q_1<\cdots<q_m$ for the charged tests. An empty list has all sums zero.

Define the signed and clipped readings of **one integer** $t$ by
$$
 \Psi(t)=\sum_i f_{q_i}(t),\qquad
 \Phi(t)=\sum_i [f_{q_i}(t)]_+,\qquad
 \Xi_z=\sum_i\chi_{q_i}.
$$
Each $f_q$ sums to zero over the clock because $\sum_a F_q(a)=2R_q$ and $\sum_a E_q(a)=N_q$. Thus $\chi_q\ge0$. At zero the two counts change to $R_q-F_q(0)$ and $N_q-E_q(0)$ since the two endpoints differ by two. With $\Lambda_z=\Psi(0)$, the exact accounting is
$$
 \Xi_z-\Lambda_z
 =\sum_i\big(\chi_{q_i}-[f_{q_i}(0)]_+\big)
   +\sum_i[-f_{q_i}(0)]_+ .
$$
The first sum pays for leaving the actual direction and choosing separate peaks. The second restores the negative readings omitted by clipping.

For an integer step $g\ge1$ prime to all $q_i$ and an integer range $Y\ge0$, let
$$
 \mathcal D=\{t\in g\mathbb Z: |t|\le Y\},\qquad n=\lfloor Y/g\rfloor .
$$
Then
$$
 \Lambda_z\le\max_{\mathcal D}\Psi\le\max_{\mathcal D}\Phi\le\Xi_z .
$$
Both maxima on $\mathcal D$ equal $\Xi_z$ exactly when the following height is at most $Y$. Put $M=\prod_i q_i$. Choose one maximizing residue $a_i$ on **each** clock, and solve
$$
 r\equiv0\bmod g,\quad r\equiv a_i\bmod q_i,\quad 0\le r<gM .
$$
Take the minimum of $\min(r,gM-r)$ over the possible choices.

**Proof.** Each summand is bounded by its own maximum. Equality requires every test to attain that maximum. If $\chi_q=0$, the zero-sum property makes $f_q$ identically zero, so clipping creates no extra maximizing residues. The [finite address law](#CH01.LEM001) gives one congruence class modulo $gM$ for each choice, and its nearest representative has the stated absolute value. This proves the equivalence and allows any ties.

More generally, on any subset $I$ with $\prod_{i\in I}q_i\le 2n+1$, every prescription can be met by some $t\in\mathcal D$. Indeed, dividing by $g$ leaves a full period in $[-n,n]$. In particular
$$
 \max_{\mathcal D}\Phi\ \ge\
 \max_{\prod_{i\in I}q_i\le2n+1}\ \sum_{i\in I}\chi_{q_i}
$$
by nonnegativity on the unused tests. For $g=1$, $Y=z^2$, even the product of any two test primes fits. No single prime or pair can reveal a conflict on this range. ∎

Requiring $6\mid t$ retains the stride of the centres. It does not update the earlier divisibility decisions. A translation of the original integers would in general change both populations before a later test.

### SHIFT.THM001 · The strongest price from consecutive blocks {#SHIFT.THM001}

Write $G=\Phi$ or $G=\Psi$, with corresponding summands $G_i$. On a nonempty finite set $B$ of directions put
$$
 \ell_i(t)=\chi_{q_i}-G_i(t)\ge0,\qquad
 L_{ab}(B)=\min_{t\in B}\sum_{a\le i\le b}\ell_i(t).
$$
Choose any family of consecutive index blocks $[a,b]$. Put $V_0(B)=0$ and, suppressing $B$ in the recursion, take
$$
 V_b=\max\left(\{V_{b-1}\}\cup
 \{V_{a-1}+L_{ab}:[a,b]\text{ available}\}\right).
$$
Then
$$
 \max_{t\in B}G(t)\le\Xi_z-V_m(B).
$$
The subtraction $V_m(B)$ is the largest obtainable by weighting the available block prices nonnegatively, subject to total weight at most one at each prime.

**Proof.** A disjoint family in the first $b$ positions either avoids $b$ or has a last block $[a,b]$. This proves by induction that the recursion finds the maximum disjoint sum. Every such sum is a lower bound for the loss at every $t\in B$. For the reverse comparison with fractional weights let $v_i=V_i-V_{i-1}\ge0$. Then $\sum_{i=a}^b v_i\ge L_{ab}$. Multiply each of these inequalities by its block weight and sum. Each $v_i$ is charged at most once in total, so the weighted price is at most $\sum_i v_i=V_m$. The disjoint solution attains this value. ∎

**Keeping a common residue.** Partition $\mathcal D$ into nonempty cells $B$ and run the same recursion inside every cell. The price
$$
 V(\mathcal P)=\min_{B\in\mathcal P}V_m(B)
$$
is valid on the entire direction set. It can only increase under subdivision since every block minimum can only increase. In particular one may reveal $t$ modulo one or more test primes before optimizing. Each cell has its own disjoint family. They are alternatives, so their prices cannot be added. If singleton index blocks are available and each cell fixes all the residues, the resulting bound is exact. In this case every loss is constant within its cell and the singletons already sum to the full loss.

**Integer certificates.** For $S>0$ replace each $\ell_i$ by $\lfloor S\ell_i\rfloor$. Write $V^{(S)}$ for the resulting integer price, with or without a partition. For $m\ge1$,
$$
 0\le V-V^{(S)}/S<m/S .
$$
Indeed, the sum on a block of length $k$ changes by less than $k/S$ after rescaling, also after minimization on a finite set. Every disjoint family has total length at most $m$. Taking maxima and then minima preserves the bound. For a growing number of tests the rounding error must be kept or the scale increased.

### SHIFT.PROP001 · A second direction must miss some unique peaks {#SHIFT.PROP001}

Keep either reading $G$. On the tests $i$ with a unique maximizer put
$$
 \Delta_i=\chi_{q_i}-\max_{a\ne a_i} G_i(a),\qquad
 W=\sum_i\Delta_i,\qquad
 K(N)=\max_{\prod_{i\in I}q_i\le N}\sum_{i\in I}\Delta_i ,
$$
where both sums and the subsets here use only those tests. If $n\ge1$, two distinct directions $s,t$ in $\mathcal D$ satisfy
$$
 (\Xi_z-G(s))+(\Xi_z-G(t))\ge W-K(2n).
$$
In particular at most one direction has loss strictly less than $(W-K(2n))/2$. A direction found below that cutoff is the unique maximizer.

**Proof.** The product of primes on which the two readings use the same residue divides the nonzero integer $(s-t)/g$ and is therefore at most $2n$. On any remaining unique-peak prime at most one direction can be at the peak. The other pays at least $\Delta_i$. Summing gives the result. A tied peak cannot be assigned a positive gap by arbitrarily retaining one of its residues. ∎

### SHIFT.THM002 · Reading the physical price to vanishing additive error {#SHIFT.THM002}

Let $Q$ denote the last charged prime, whether or not a crossing occurs. Write $U,N_*$ for the two counts immediately **after** it, $u=2\log z/\log Q$, and
$$
 C_2=\prod_{p>2,\ p\ \mathrm{prime}}\left(1-\frac1{(p-1)^2}\right).
$$
Use natural logarithms and Buchstab's function $\omega$ from [CH22.THM005](#CH22.THM005). On the original history, as $z\to\infty$,
$$
 \boxed{\displaystyle
 \Lambda_z=\log\frac{12 C_2\,\omega(u)^2 H}{U(\log Q)^2}+o(1).
 }
$$
Here $Q>H^{100/427}$ eventually and $U$ is positive. There are two different readings.

- At a crossing $U\sim H\log Q/Q$, so the signed price is
  $$
   \Lambda_z=\log Q-3\log\log Q+
       \log\!\big(12 C_2\,\omega(u)^2\big)+o(1).
  $$
- Without a crossing $U$ counts actual twin centres and
  $$
   \Lambda_z=\log\frac{3 C_2 H}{U(\log z)^2}+o(1).
  $$

**Proof.** By the [initial estimates](#STOP.LEM001) the first part of the list passes, and at any crossing $U\sim H\log Q/Q$. By the [signed product](#STOP.THM001) we already have
$$
 \Lambda_z=\log\frac{C_2N_*^2}{3HU}+o(1).
$$
It remains to evaluate the individual population uniformly, even at an early stop.

For the individual count, the endpoints contain every integer coprime to six in $(z,z^2]$ except possibly one at each edge. Indeed a missing partner there must lie across one of the endpoints of the interval. Thus $N_*$ differs by $O(z)$ from the number of positive integers through $z^2$ with no prime divisor at most $Q$. Uniformly $2\le u\le5$ eventually, and $u\omega(u)\ge1$ by the nonnegative sum in [CH22.THM005](#CH22.THM005). Its uniform estimate and Mertens' product give
$$
 N_*=(1+o(1))\frac{6H\,\omega(u)}{\log Q}.
$$
Substitution gives the formula. When the list ends without crossing, $Q\sim z$ by the prime number theorem, so $\omega(u)\to1/2$. All endpoints that still pass are prime by the least-factor test. ∎

### SHIFT.COR001 · The penalty for incompatible directions adds to the bill {#SHIFT.COR001}

Take any nonempty finite direction set containing zero, either reading in [SHIFT.THM001](#SHIFT.THM001), and any valid subtraction $V_z$ there, including a partition price or its downward-rounded certificate. If there is a last twin pair, then
$$
 \Xi_z\ \ge\ V_z+\log Q-3\log\log Q+
      \log\!\big(12 C_2\,\omega(u)^2\big)+o(1)
$$
on the entire tail. In particular
$$
 \liminf_{z\to\infty}\frac{\Xi_z-V_z}{\log z}\ge\frac12.
$$
Thus an upper estimate **strictly below** $1/2$ for this adjusted lower limit would suffice for infinitely many twins.

**Proof.** A last pair would force a crossing in every sufficiently large window. Otherwise the final paired population would be positive and would consist of true twins. Since zero is included, $\Xi_z-V_z\ge G(0)\ge\Lambda_z$. Apply [SHIFT.THM002](#SHIFT.THM002) and the [one-prime endpoint bound](#STOP.THM006). Using only the initial two-class estimate gives $200/427$ in place of $1/2$. ∎

This deduction bounds the price that a last pair would require. The block calculation alone supplies no upper bound for $\Xi_z$. In particular the proposed unadjusted estimate $\liminf\Xi_z/\log z<1/4$ remains open. Even on the actual histories, a fixed rounding scale eventually conceals small losses. Indeed the [paired estimates](#STOP.LEM001) apply to every residue, so $\max_{q,a}F_q(a)/R_q=o(1)$ over the charged tests. For the clipped reading every local loss is at most $\chi_q\le\max_a F_q(a)/R_q$. Hence at any fixed $S$ **all** its floored losses eventually vanish.

### SHIFT.THM003 · An absolute error even after stopping {#SHIFT.THM003}

The zero reading also gives a comparison with the **completed** twin count on every window. Let $T_z$ count the twin centres remaining after all primes through $z$, whether or not the price account stopped earlier. Set
$$
 \Pi_z=\pi(z^2)-\pi(z),\quad L=\log z,\quad
 A=\sqrt{L/\log L},\quad
 h=A\left(\log L+\tfrac12\log\log L\right).
$$
Then, uniformly as $z\to\infty$,
$$
 \boxed{\displaystyle
 e^{-\Lambda_z}=\frac{3H T_z}{C_2 \Pi_z^2}
                      +O\!\left(\exp(-h+O(A))\right).
 }
$$
This is an absolute error. In particular $T_z\sim3C_2H/(\log z)^2$ is equivalent to $\Lambda_z\to0$. On a window where the account stopped early, the error can exceed the entire count in these units.

**Proof.** Put $y=e^h$, so $w<y<z$ eventually by Chebyshev’s bounds on the primorial. For every charged prime $q\le y$, consider the paired and individual populations just before $q$, and each of the two progressions on which an endpoint equals zero modulo $q$. On these progressions the earlier tests retain their original numbers of forbidden classes, since the step $q$ is a unit at every earlier prime. The lengths of all the lists in the index variable are at least $H/y-1$. Apply [CH22.THM004](#CH22.THM004) at cutoff $y$ with cap two, assigning empty menus to unused primes. The full primorial exceeds $H$ eventually. The smallest sieve exponent needed is at least
$$
 u_0=\frac{2L}{h}-1-O(1/h).
$$
For any fixed $C$, the function $u(\log(u/2)+\log\log(u/2)-C)$ is eventually increasing, and its value at $u_0$ is $h+O_C(A)$. Indeed, writing $B=\log L$, the factor in parentheses is $(B+\log B)/2+O_C(1)$ and $2L/h=2A/(1+(\log B)/(2B))$. Thus all relative errors are bounded by $\epsilon=\exp(-h+O(A))$. We may enlarge the absolute constant in this notation to absorb any fixed power of $L$, since $\log L=o(A)$.

Write $\rho_y,\sigma_y$ for the products of the paired and individual passing fractions through $y$. The same estimates after each test show there is no crossing through $y$, since $\rho_q\gg1/(\log q)^2$ by Mertens' product and $w\to\infty$. Each of the two progressions has length $H/q+O(1)$. Dividing their counts by the corresponding total counts gives, with $b_q=F_q(0)/R_q$ and $p_q=E_q(0)/N_q$,
$$
 b_q=\frac2q(1+O(\epsilon)),\qquad p_q=\frac1q(1+O(\epsilon)).
$$
The rounding cost $O(y/H)$ fits in $\epsilon$. The signed price up to $y$ is therefore $O(\epsilon)$, since $\sum_{q\le y}1/q\le1+\log y$ and polynomial factors are absorbed as above. Write $R_y^+,N_y^+$ for the counts through $y$. Since $\sum_{j>y}j^{-2}=O(1/y)$, the product tail gives
$$
 \frac{R_y^+}{(N_y^+)^2}=
 \frac{\rho_y}{4H\sigma_y^2}(1+O(\epsilon))
 =\frac{C_2}{3H}(1+O(\epsilon)).
$$

For the remaining charged tests each departure count is at most $D=2\lceil H/y\rceil$. The pre-test paired count is at least $H\log q/q$ by the stopping rule. Using the sharper local numerator $2\lceil H/q\rceil$ gives $b_q\ll1/h$, so the paired count $U$ at the stop stays positive. The final individual count $N_*$ includes at least $\Pi_z-2\gg H/L$ endpoints by the [prime count bounds in the proof of CH05.PROP001](#CH05.PROP001), hence $p_q\ll L/y$. For $v=b,p$ denote the corresponding logarithmic remainder on this part by
$$
 C_v=\sum_{y<q\le Q}\big(-\log(1-v_q)-v_q\big).
$$
For each of these sums the summands are nonnegative and the total is bounded by a constant times $\sum v_q^2$. Two bounds will be used together. First, $C_b\ll h^{-1}\log(H/U)=O(A)$ by telescoping the losses. Second, if $d$ sites leave a population of size $r>d$, then
$$
 (d/r)^2\le D\left(\frac1{r-d}-\frac1r\right)\quad(0\le d\le D).
$$
Consequently $C_b\ll D/U$ and $C_p\ll D/N_*$.

The paired product of passing fractions is $U/R_y^+$, and the individual product is $N_*/N_y^+$. Taking logarithms of both products gives
$$
 \sum_{y<q\le Q}(b_q-2p_q)=
 \log\frac{R_y^+}{U}-2\log\frac{N_y^+}{N_*}-C_b+2C_p.
$$
Exponentiating the negative of the signed sum, including the early price, now gives
$$
 e^{-\Lambda_z}=\frac{3HU}{C_2N_*^2}
                  \exp\big(C_b-2C_p+O(\epsilon)\big).
$$
By the mean value theorem the error in replacing the exponential by one, **after multiplication by the prefactor**, is at most
$$
 O\!\left(\frac{L^2 U}{H}\,e^{O(A)}
             \left(\frac DU+\frac D{N_*}+\epsilon\right)\right)
 =O\!\left(\exp(-h+O(A))\right).
$$
Here $U\le N_*$, and the factor $U$ cancels the potential singularity of the paired remainder.

If the list finishes without crossing, $U=T_z$ and $N_*=\Pi_z+O(1)$ by the endpoint convention. Replacing $N_*$ by $\Pi_z$ costs $O(L^3/H)$. At a crossing $T_z\le U<H\log Q/Q\ll HL/y$, so both normalized counts are at most $O(L^3/y)$. This proves the absolute estimate in both cases. Finally $\Pi_z\sim3H/L$ by the prime number theorem, giving the equivalence. ∎

| Problem | Window | Passing population | Log term | Price | Required loss or comparison |
|---|---|---|---|---|---|
| [Completed twin count](#chart-shift-complete) | All physical windows | $T_z$ after all tests | $h$ as above | Stopped $\Lambda_z$ | Absolute error $e^{-h+O(A)}$ for $3HT_z/(C_2\Pi_z^2)$ |
| [Twin asymptotic](#chart-shift-asymptotic) | $z\to\infty$ | $\Pi_z\sim3H/L$ | $L=\log z$ | $\Lambda_z\to0$ sought | Equivalent to $T_z\sim3C_2H/L^2$, open |

### SHIFT.EX001 · How much the range costs in five windows {#SHIFT.EX001}

At $z=43$ the $301$ centres leave $127$ pairs and $412$ individual endpoints after the tests at five and seven. The next ten primes, from $11$ to $43$, have maximizing residues in order
$$
 10,\quad\{8,10\},\quad6,\quad1,\quad9,\quad20,\quad8,\quad8,\quad27,\quad10 .
$$
Each choice at $13$ gives one complete address. Taking the nearer of the two nearest representatives gives height $4\,701\,791\,651\,710$. Requiring $6\mid t$ raises it to $110\,130\,637\,547\,952$.

The signed reading at zero is approximately $0.044568$, the clipped reading there $0.073795$. Over $|t|\le1849$ both peak at $1451$ with value approximately $0.215304$, below the separate price $0.334472$. On multiples of six the clipped maximum is approximately $0.182430$, while the signed maximum is approximately $0.154296$. Both occur at $-474$. For a lower check, the two clocks $23,31$ have product $713\le3699$, so their peak sum $0.090347\ldots$ is attainable as part of a clipped reading with unrestricted step. For a check on competition, the unique-peak gap sum $W$ is $0.095658\ldots$ and $K(3698)=0.044414\ldots$, attained by $17,23$. This last inequality concerns two distinct directions together.

With consecutive blocks of three and four tests, [SHIFT.THM001](#SHIFT.THM001) bounds the unrestricted clipped maximum from above by $0.279573$. First revealing $t\bmod11$ and using exact block prices on each cell brings the upper bound down to $0.248990$. Thus a common residue can improve the calculation even without increasing the block lengths.

**Five complete direction ranges.** Here $Y=z^2$. The column $V^{(S)}$ uses the clipped reading, $g=1$, all consecutive blocks of three and four tests, no partition, and $S=10^{14}$. The final two columns give the numbers of binary digits of the least absolute peak representatives for the indicated steps. The separate price is rounded to eight places.

| $z$ | Tests | $\Xi_z$ | $V^{(S)}$ | Height bits, $g=1$ | Height bits, $g=6$ |
|---|---|---|---|---|---|
| 43 | 10 | 0.33447172 | 5489914816788 | 43 | 47 |
| 250 | 49 | 0.31032769 | 5602040374665 | 316 | 321 |
| 1000 | 163 | 0.22714244 | 4363429505116 | 1364 | 1369 |
| 5000 | 664 | 0.15414215 | 2408426983992 | 7074 | 7077 |
| 8192 | 1022 | 0.13951802 | 1896835535672 | 11616 | 11616 |

Each entry below is a maximizing direction followed by an **upper** bound on the maximum. The corresponding lower bound is the printed number minus $10^{-8}$.

| $z$ | $\Phi$, step 1 | $\Psi$, step 1 | $\Phi$, step 6 | $\Psi$, step 6 |
|---|---|---|---|---|
| 43 | $1451,\ 0.21530438$ | $1451,\ 0.21530438$ | $-474,\ 0.18242959$ | $-474,\ 0.15429604$ |
| 250 | $-35330,\ 0.10501551$ | $-58290,\ 0.07895863$ | $-58290,\ 0.09606751$ | $-58290,\ 0.07895863$ |
| 1000 | $2,\ 0.07323283$ | $2,\ 0.03876327$ | $108840,\ 0.04757932$ | $218010,\ 0.02809039$ |
| 5000 | $-2,\ 0.07696967$ | $-2,\ 0.04799895$ | $10812690,\ 0.02086441$ | $-18289830,\ 0.00802958$ |
| 8192 | $-2,\ 0.08118677$ | $-2,\ 0.05383607$ | $-4938468,\ 0.01623127$ | $23636742,\ 0.00532250$ |

At $1000$ the disjoint blocks alone subtract over $19.21$ percent of the separate price. Direct maximization leaves less than $32.25$ percent of that price on a single direction. These are two levels of precision for the same finite experiment.

**Verification.** Start with the two lists of centres and individual endpoints. Before each deletion accumulate the integer array $N_qF_q(a)-2R_qE_q(a)$ with common denominator $R_qN_q$. Its largest entries give the possible CRT digits. Test every tied combination. The five lists have respectively $2,2,4,1,16$ combinations. None of these windows crosses the stopping threshold. This can be checked using $\log q<0.7\,\mathrm{bitlength}(q)$, since $e^{0.7}>2$ by its cubic Taylor sum.

For each reading form the integer losses by floor division and sum their periodic arrays on the indicated range. A minimum $d$ gives an upper bound $\Xi_z-d/S$ and a strict lower bound $\Xi_z-(d+m)/S$. To verify a maximizing argument it suffices to check all arguments with integer loss below $d+m$ by exact rational arithmetic. In these full-range tests only the reported argument remains in each case.

For a faster check of each block minimum take a witness of integer loss $d$. Consider pairs of residues on the last two clocks with combined loss strictly below $d$. Each pair determines one progression modulo the product of those two primes. Check all terms of this progression in the range against the remaining one or two clocks. Nonnegativity excludes every omitted pair. This proves minimality before the disjoint recursion is applied.

## Discrepancy blowout charts for common directions

| Problem | Window | Passing population | Log term | Price | Required loss or comparison |
|---|---|---|---|---|---|
| [Physical direction](#chart-shift-zero) | After $w$ to the stop | Pairs and individual endpoints | None | $\Lambda_z$ | $\Xi_z-\Lambda_z=\Xi_z-\Phi(0)+\sum[-f_q(0)]_+$ |
| [All peaks](#chart-shift-height) | $t\in g\mathbb Z$, $\lvert t\rvert\le Y$ | Frozen columns | $\log(gM)$ | Least CRT height | Zero loss iff height $\le Y$ |
| [Two tests](#chart-shift-free) | $g=1$, $Y=z^2$ | Any pair of columns | $\log(q_iq_j)$ | Every prescription fits | Zero compulsory loss on the pair |
| [Disjoint blocks](#chart-shift-dual) | Finite directions | Either reading | None | $V_m$ | $\max G\le\Xi_z-V_m$ |
| [Shared digit](#chart-shift-cells) | Cells $B$ of directions | Either reading | None | $\min_B V_m(B)$ | At least the unpartitioned loss |
| [Fixed scale](#chart-shift-round) | $m>0$ tests | Clipped scores | None | $S$ fixed | Error $<m/S$, integer prices eventually zero |
| [Two directions](#chart-shift-gap) | $n\ge1$ | Unique peaks | $\log(2n)$ | Agreement cost $K(2n)$ | Combined loss $\ge W-K(2n)$ |
| [Signed reading](#chart-shift-physical) | Through $Q$ | $U$ pairs after stop | $\log Q$ | $\Lambda_z$ | Exponential equivalent $12C_2\omega(u)^2H/(U\log^2 Q)$ |
| [Crossing](#chart-shift-cross) | First crossing included | $U\sim H\log Q/Q$ | $\log Q$ | Zero address | $\Lambda_z=\log Q-3\log\log Q+O(1)$ |
| [No crossing](#chart-shift-finish) | Complete list | $U$ twin centres | $\log z$ | Zero address | $\Lambda_z=\log(3C_2H/(U\log^2 z))+o(1)$ |
| [Last pair](#chart-shift-last) | Entire tail | Actual history | $\log z$ | $\Xi_z$ | At least $V_z+(1/2-o(1))\log z$ |
| [Quarter target](#chart-shift-quarter) | Unbounded sequence | Actual history | $\log z$ | $\Xi_z$ | Strict lower limit below $1/4$ after normalization remains open |
| [Five finite cases](#chart-shift-grid) | $Y=z^2$ | Steps one and six | None | $10^{14}$ integer scale | At $1000$ one direction captures less than $32.25\%$ of $\Xi_z$ |
