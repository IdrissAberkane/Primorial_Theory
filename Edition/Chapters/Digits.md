# How three correct digits can lose ten addresses

Write the numbers from 0 to 29 in a row. At each number $n$ take one reading with two possible answers, one with three and one with five. Try the following three experiments.

* **Primorial matrix.** Read the units digit of $n$ in each base.
* **One branch.** Read the units digit in base 2, divide by 2, read the next answer in base 3, divide that quotient by 3 and read the last answer in base 5.
* **A cycle.** For the binary answer first divide $n$ by 5. For the ternary answer first divide $n$ by 2. For the last answer first divide $n$ by 3. Begin each division at the original number and discard its remainder.

The first two experiments give thirty different addresses by [the two bijections](#TENSOR.THM001). In the third experiment every pair of readings is still perfectly balanced. For instance each possible binary and ternary pair occurs five times. But 0 and 1 both give $(0,0,0)$ and no number gives $(0,0,1)$. Ten addresses are missing, ten occur once and ten occur twice. The discrepancy on the missing set is ten visits in a single turn. Repeating the turn $h$ times increases that discrepancy to $10h$.

<!-- digits-lab -->

The example separates two questions about the Euclidian layer. What information survives a division? When can we multiply the frequencies of observations from different paths?

## Keeping the low digits

### DIGIT.LEM001 · The resolution of several paths {#DIGIT.LEM001}

A **complete prefix** of a path retains all the digits from the units place through a specified number of divisions. Keep the bases known. For a path of product $B$, the [division identity](#TENSOR.LEM001) identifies its prefix with $[n]_B$. It leaves the quotient $\lfloor n/B\rfloor$ unspecified. If the quotient is supplied, even if its value is zero, the data determine $n$. In particular the entire base-$p$ numeral in one cell of the primorial tensor suffices. A string of $j$ low digits with an unknown continuation has resolution $p^j$.

Read complete prefixes of products $B_1,\ldots,B_k$. Put $M=\operatorname{lcm}_i B_i$ and $F=\prod_i B_i$. Then the $F$ formal words have only $M$ possible values. A word with remainders $r_i$ occurs if and only if

$$
 r_i\equiv r_j\pmod{\gcd(B_i,B_j)}\qquad (i,j=1,\ldots,k).
$$

**Proof.** Necessity follows by subtraction. For each prime dividing $M$ select a path giving its largest exponent. The congruences make that choice consistent with every lower exponent. The [CRT construction](#CH01.LEM001) at these relatively prime powers gives one residue $r$ modulo $M$. Conversely distinct such residues have distinct words. In $[a,a+L)$ with $L=hM+s$ and $0\le s<M$ the exact count of this word is

$$
 h+\mathbf 1_{\{[r-a]_M<s\}} .
$$

Indeed $h$ turns contribute one each and the last $s$ sites give the indicated extra visit, as in [the edge bound](#TENSOR.THM002). Thus $F-\min(M,L)$ words are missing and the readings identify each site of the known interval precisely when $L\le M$. On a complete turn the uniform law on the formal product assigns mass $1-M/F$ to impossible words. This is the total variation distance, since each possible word has probability $1/M\ge 1/F$. Its relative entropy against that product is $\log(F/M)$. ∎

For 17 the paths $(2,3)$ and $(3,5)$ give $5\bmod 6$ and $2\bmod 15$. They agree modulo 3 and select $17\bmod 30$. Changing the second answer to $3\bmod 15$ makes the word impossible. Of ninety written possibilities only thirty can ever occur. Moving the origin can change which of the thirty are seen in a short row. The columns $0,1$ and $1,2$ give different missing ternary digits.

### DIGIT.THM001 · Choosing the next division from the answers so far {#DIGIT.THM001}

Suppose a finite tree reads one complete prefix at a time. At each node the next choice is determined by the answers so far. The empty path has resolution $M=1$. At a node of resolution $M$ a reading of product $B$ has exactly $t=B/\gcd(B,M)$ compatible answers. Each gives resolution $Mt$, with no gain when $t=1$. Remove incompatible answers. For a leaf $\lambda$ write $r_\lambda,M_\lambda$ for its residue and resolution.

On a common full turn the probability of the leaf is $1/M_\lambda$. These probabilities sum to one. In a row of $L>0$ sites beginning at $a$, set $s_\lambda=[L]_{M_\lambda}$. Total variation from the full-turn law is exactly
$$
 \frac{1}{2L}\sum_\lambda
 \left|\mathbf 1_{\{[r_\lambda-a]_{M_\lambda}<s_\lambda\}}
             -\frac{s_\lambda}{M_\lambda}\right|.
$$
It is zero precisely when every $M_\lambda$ divides $L$. A fixed tree distinguishes all the sites **in every interval of length $L$** precisely when $\min_\lambda M_\lambda\ge L$.

**Proof.** At a node with residue $r$ one must answer $r\bmod\gcd(B,M)$ on the common part. By [the compatibility test](#DIGIT.LEM001) the $t$ choices partition its class into $t$ classes of equal size in any common period. Induction gives the leaf law and the count formula gives the distance. A nonintegral predicted count cannot equal an integer count. At a leaf the spacing is exactly $M_\lambda$. If this is less than $L$, an interval beginning at a representative of that leaf contains two sites with the same transcript. Otherwise every leaf has at most one site in any such interval. ∎

### DIGIT.PROP001 · Paying only for the readings one needs {#DIGIT.PROP001}

Give each prefix in a finite menu a nonnegative reading cost $c_i$. For a single tree that works at every origin, the least worst-case charge is the cheapest sum over a fixed sublist with least common multiple at least $L$. Every leaf must pay at least this much by [the spacing test](#DIGIT.THM001), and that fixed list works.

For a **known interval** and a uniform input on it, the optimal mean cost can be smaller. Let $C(M,m)$ be the minimum further expected cost when $m$ sites remain in one class modulo $M$. Put $C(M,0)=C(M,1)=0$. For $m\ge2$,
$$
 C(M,m)=\min_{i:\,t_i>1}
 \left(c_i+\frac{s_i(h_i+1)C(Mt_i,h_i+1)
                  +(t_i-s_i)h_iC(Mt_i,h_i)}{m}\right),
$$
where $t_i=B_i/\gcd(B_i,M)$ and $m=h_it_i+s_i$ with $0\le s_i<t_i$. Omit terms of zero weight and take an empty minimum to be infinite.

**Proof.** The $m$ live points have the form $r+Mj$ for consecutive indices $j$. Two indices give the same answer to reading $i$ exactly when they agree modulo $t_i$. Thus $s_i$ classes receive $h_i+1$ points and the rest receive $h_i$. All the new lists are again consecutive within their classes. An answer with $t_i=1$ conveys no information. For $t_i>1$ every positive child population is smaller than $m$. Induction now justifies minimisation, including the asserted independence of the cost from $r$ and the origin. ∎

For five sites and unit prices at 2 and 3, reading modulo 3 first gives populations $2,2,1$. Only four sites need the binary reading, at a mean total price of $9/5$. Reading modulo 2 first gives populations $3,2$ and always costs two.

| Problem | Window | Reference | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [One numeral](#chart-digit-terminal) | $L$ sites | Low digits | $\log B$ | Terminal quotient | At most $\lceil L/B\rceil$ sites per prefix |
| [Overlapping paths](#chart-digit-paths) | $M$ sites | $1/F$ | $\log(F/M)$ | $M$ compatible | Missing mass $1-M/F$ |
| [Short row](#chart-digit-edge) | $[a,a+L)$ | $1/M$ | $\log M$ | $s$ extra hits | $F-\min(L,M)$ words absent |
| [Adaptive resolution](#chart-digit-tree) | $L$ sites | $1/M_\lambda$ | $\log M_\lambda$ | Leaf spacings | Exact total variation |
| [Worst charge](#chart-digit-worst) | Every origin | Distinct sites | $\log L$ | Cheapest sufficient list | Zero collisions |
| [Mean charge](#chart-digit-mean) | Known row | Uniform site | None | $C(1,L)$ | Save $1/5$ at five sites |

## Discarding the low digits

Now keep only one answer at the end of each division path. For integers $A_i\ge1$, $D_i\ge2$ and offsets $s_i$, observe
$$
 Y_i(n)=\left[\left\lfloor\frac{n+s_i}{A_i}\right\rfloor\right]_{D_i},
 \qquad T_i=A_iD_i.
$$
This throws away the low remainder modulo $A_i$. Take $n$ uniformly on one common turn, of length $\operatorname{lcm}_i T_i$. Each answer alone is uniform by [the quotient count](#TENSOR.COR001). A common change of origin merely rotates the turn. Changing **relative** offsets is a different experiment.

### DIGIT.THM002 · Two last digits {#DIGIT.THM002}

Put $g=\gcd(T_1,T_2)$, $a_i=[A_i]_g$. For the requested answer $y_i$ let $U_i$ be the cyclic interval of $a_i$ residues beginning at $A_i y_i-s_i$ modulo $g$. In a joint turn the number of hits on $(y_1,y_2)$ is
$$
 \boxed{\quad \frac{A_1A_2}{g}
   +|U_1\cap U_2|-\frac{a_1a_2}{g}.\quad}
$$
The first term is the product prediction. At zero offsets the pair is independent exactly when $g$ divides at least one $A_i$. This is also the criterion for independence at **all** offsets.

**Proof.** Each answer selects a block of $A_i$ residues modulo $T_i$. Above residue $x$ modulo $g$ exactly $\lfloor A_i/g\rfloor+\mathbf 1_{U_i}(x)$ points of that block are available. Multiply the two counts and sum over $x$. Each compatible pair gives one joint hit by [the path lemma](#DIGIT.LEM001). Expanding gives the formula. When one arc is empty the correction vanishes. Otherwise the two zero answers at zero offsets align their arcs, giving $\min(a_1,a_2)>a_1a_2/g$.

The overlap ranges from $\max(0,a_1+a_2-g)$ to $\min(a_1,a_2)$. Put the second arc immediately after the first or align their beginnings. Both extremes occur even at zero offsets by varying the labels. Indeed the relative beginnings range over multiples of $\gcd(A_1,A_2,g)$, since $D_i A_i$ is zero modulo $g$. These include $a_1$ and zero. A completely missing pair requires both $A_i<g$ and disjoint arcs, which also suffices. ∎

With $A_1=A_2=D_1=D_2=2$, the two outputs agree at zero offsets. At offsets $(0,1)$ they run through $00,01,11,10$. Thus a particular choice of offsets can remove all discrepancy.

### DIGIT.THM003 · An exact test for independence under arbitrary offsets {#DIGIT.THM003}

Give each reading a vertex. Draw an arrow $i\to j$ for $i\ne j$ exactly when
$$
 \gcd(T_i,T_j)\nmid A_i.
$$
In words, the second period shares a prime power with the first period that the first discarded part does not absorb. For a single prime output $D_i=p_i$ the arrow means that $p_i^{v_{p_i}(T_i)}$ divides $T_j$.

**The answers are independent for every choice of relative offsets if and only if there is no directed cycle.** The criterion allows composite output sizes, equal bases and repeated division by the same prime. It makes no assumption that the paths belong to one branch.

**Proof of sufficiency.** In a nonempty finite graph without a directed cycle there is a vertex $i$ with no outgoing arrow. Otherwise following arrows eventually repeats a vertex. Set $M=\operatorname{lcm}_{j\ne i}T_j$ with empty value one. Then
$$
 g=\gcd(T_i,M)=\operatorname{lcm}_{j\ne i}\gcd(T_i,T_j)\mid A_i,
$$
as seen prime by prime. Conditional on $n\bmod M$, the other answers are fixed. The $T_i/g$ possible residues of $n$ modulo $T_i$ are equally likely by CRT. Every block of $A_i$ consecutive residues contains $A_i/g$ of them. Thus this answer is uniform even under that conditioning. Remove the vertex and repeat.

**Proof of necessity and size of the loss.** Select a shortest directed cycle in cyclic order. Work with this sublist alone. Write $H$ for its common period, $C(s)$ for the count of its all-zero answer and $\mu=H/\prod_iD_i$ for the prediction. Every proper sublist is independent by the first half of the proof. We construct nonintegral frequencies $f_i$ with
$$
 \sum_i f_i=0,\qquad T_i f_i\in\mathbb Z,\qquad A_i f_i\notin\mathbb Z .
$$

For each arrow to the next vertex choose a prime power $q_i$ dividing both periods but failing to divide $A_i$. If the cycle has at least three vertices, the primes chosen are distinct. Indeed, if $q_i\mid q_j$ for distinct vertices then $q_i$ divides both $T_j$ and the period after $j$. At least one of these two vertices is different from $i$ and its successor. An arrow there would shorten the cycle. This excludes repeated primes by ordering their powers. For distinct primes use
$$
 f_i=1/q_i-1/q_{i-1}.
$$
The denominator in lowest terms is $q_iq_{i-1}$, proving all three requirements. For a cycle of length two with the same prime, $q=\max(q_1,q_2)$ divides both periods and neither discarded part. Use $1/q,-1/q$.

Average over independent uniform offsets $s_i\bmod T_i$. The mean count is $\mu$. With $e(t)=\exp(2\pi\mathrm i t)$ one coefficient of its variation is
$$
 \mathbb E_s C(s)e\left(-\sum_i f_i s_i\right)
   = H\prod_i\left(\frac1{T_i}\sum_{h=0}^{A_i-1}e(-f_i h)\right).
$$
Indeed at each $n$ put $h=[n+s_i]_{T_i}$ in each zero block. The phases in $n$ cancel. By summing the geometric series the absolute value is
$$
 B=H\prod_i\frac{|\sin(\pi A_i f_i)|}{T_i|\sin(\pi f_i)|}>0 .
$$
A constant has zero coefficient at these frequencies. Subtract $\min_s C(s)$ and bound the coefficient by the mean of the nonnegative difference. Applying the same argument to $\max_s C(s)-C(s)$ gives
$$
 \boxed{\quad \min_s C(s)\le \mu-B,\qquad
                  \max_s C(s)\ge \mu+B .\quad}
$$
This proves necessity. The inequalities concern extrema over offsets. On repeating the same turn the count discrepancy grows linearly. ∎

### DIGIT.COR001 · Which offsets can be absorbed? {#DIGIT.COR001}

When the $A_i$ are pairwise coprime, the same graph test decides independence even for **one fixed** set of offsets. More generally, two sets of offsets $s,s'$ differ only by a rotation of the input and separate cyclic relabellings of the answers whenever
$$
 s_i-s'_i\equiv s_j-s'_j\pmod{\gcd(A_i,A_j)}
 \quad\text{for all }i,j .
$$
Indeed [compatibility](#DIGIT.LEM001) gives $s_i-s'_i=t+A_i b_i$ for one $t$. Replacing $n$ by $n+t$ and adding $b_i$ to each answer does the job. In the coprime case this holds for all choices. Thus for the shortest cycle the two deviations in [the graph test](#DIGIT.THM003) are attained or exceeded by varying the requested answers at fixed offsets. The [four-site example](#DIGIT.THM002) explains the role of coprimality.

Removing readings leaves the induced graph on what remains. Consequently the least number of deletions guaranteeing independence at all offsets equals the least size of a vertex set meeting every directed cycle. Vertex-disjoint cycles each cost at least one deletion. ∎

| Problem | Window | Reference | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Two last digits](#chart-digit-pair) | Joint turn | $1/(D_1D_2)$ | $\log g$ | Two arcs | $\#(U_1\cap U_2)-a_1a_2/g$ |
| [Missing pair](#chart-digit-void) | Joint turn | Same | None | Both $A_i<g$ | Disjoint arcs |
| [Moving one origin](#chart-digit-offset) | Four sites | $1/4$ | None | One shift | Two holes become none |
| [All relative offsets](#chart-digit-graph) | Common turn | Product law | $\sum_i\log D_i$ | Directed arrows | Exact criterion |
| [Hidden joint loss](#chart-digit-loss) | Shortest cycle | $\mu$ hits | None | One frequency per vertex | Deficit at least $B$ somewhere |
| [Fixed offsets](#chart-digit-absorb) | Same | Product law | None | Coprime $A_i$ | Same extrema over labels |
| [Restoring independence](#chart-digit-delete) | All offsets | Retained product | None | Delete readings | Meet every directed cycle |

## Counting what a cycle hides

### DIGIT.THM004 · Recovering multiplicities from the differences {#DIGIT.THM004}

Arrange $k\ge3$ distinct primes $p_1,\ldots,p_k$ in a cycle and put $p_0=p_k$. Use $D_i=p_i$, $A_i=p_{i-1}$, with zero offsets. Write $N=\prod p_i$, $r=\min_i p_i$, $c_y$ for the number of times address $y$ occurs on one turn and $V$ for the number of missing addresses. Every arrow goes from a prime to its successor, giving exactly the indicated cycle. By [the independence test](#DIGIT.THM003) all proper projections are uniform. Each full address has at most $r$ preimages. The following bounds use Euler's totient $\varphi$ and the number $Q$ of **ordered distinct pairs** with equal readings.
$$
 \begin{aligned}
 \varphi(N)&\le V\le N-N/r, & Q/r&\le V\le Q/2,\\
 \operatorname{TV}(P,U)&=V/N,&
 \sum_y P(y)\log\frac{P(y)}{U(y)}&\ge\frac{2V}{N}\log2 ,
 \end{aligned}
$$
where $P(y)=c_y/N$ and $U(y)=1/N$. When $r=2$ both bounds involving $Q$ coincide and the entropy bound is exact. There is a direct count
$$
 Q=\sum_{\substack{d\ne0,\ |d_i|<p_i\\
                   d_i\equiv d_{i-1}\pmod{p_i}\ \text{for all }i}}
                      \prod_i(p_i-|d_i|),\qquad d_0=d_k.
$$

**Proof.** Write $x_i=[n]_{p_i}$. The division equation is
$$
 x_i=[x_{i-1}+p_{i-1}y_i]_{p_i}.
$$
Given $y$, start with any of the $r$ possible labels on the smallest axis, propagate once around the cycle and check closure. Each successful choice gives exactly one integer by CRT. The zero answer attains $r$ preimages, namely $0,\ldots,r-1$.

There must therefore be at least $N/r$ occupied addresses. Also $n-1,n$ give identical readings whenever $\gcd(n,N)=1$, since none of the divisions crosses an integer boundary. In the nonconstant cyclic list of answers the number of different addresses is at most the number of changes, hence at most $N-\varphi(N)$.

For an ordered pair of inputs take the actual integer differences $d_i=x_i-x'_i$. Subtract the division equations and use invertibility of $p_{i-1}$ modulo $p_i$. The answers coincide exactly for the displayed congruences. There are $p_i-|d_i|$ ordered choices on axis $i$ and CRT combines them freely. The zero vector alone gives equal inputs. Thus the sum equals $\sum_y c_y(c_y-1)$. Now $\sum_{c_y>0}(c_y-1)=V$ and $2\le c_y\le r$ on every term contributing to this sum. The entire negative discrepancy lies on the missing addresses, proving the variation formula. Finally $c\log c\ge 2(c-1)\log 2$ for positive integers $c$, by convexity beyond the chord from one to two. ∎

### DIGIT.THM005 · Increasing primes hide the largest possible loss {#DIGIT.THM005}

Take $2=p_1<p_2=q<\cdots<p_k$. Of all probability laws on this product agreeing with uniform sampling on every proper projection, the cycle attains simultaneously the largest number of absent cells, the largest total variation and the largest relative entropy. Its counts satisfy
$$
 \boxed{\quad V=\frac{N(q-1)}{2q},\qquad
 \operatorname{TV}(P,U)=\frac{q-1}{2q},\qquad
 \Xi(P)=\frac{q-1}{q}\log 2 .\quad}
$$
Here $\Xi$ denotes relative entropy against the uniform product. For an initial segment of the primes the missing fraction is always one third, however many primes the wheel has.

**Proof of the count.** In [the difference sum](#DIGIT.THM004), $d_1=0$ forces every difference to vanish. Negation exchanges the two remaining cases, so $V=Q/2$ is the sum with $d_1=1$. At each odd prime $p$, for incoming difference $d$ put $h=[d]_p$. The two choices of outgoing difference and their weights, normalised by $p$, are
$$
 h\ \text{with probability }(p-h)/p,\qquad
 h-p\ \text{with probability }h/p .
$$
A zero weight is discarded. Closure at 2 requires the last difference to be odd. Thus $V$ is $N/2$ times the final probability of an odd difference. This calculation works in any order starting at 2.

After the step at $q$ the probability of an odd difference is $(q-1)/q$. Every step at an odd prime also leaves
$$
 \mathbb E\big[(-1)^d |d|\big]=0 ,
$$
since the two outputs have opposite parity and equal probability times magnitude. At the next larger prime $p$ we have $|d|<p$. The probability of staying at $d$ is $1-|d|/p$ and the remaining probability changes parity. The change in the odd probability is exactly $\mathbb E[(-1)^d |d|]/p=0$. Induction proves the formula for $V$. The other two values follow from [the multiplicity identities](#DIGIT.THM004).

**Proof of optimality.** For any law with these proper projections fix all the odd labels except the one at $q$. Vary that label along a line of $q$ positions. At each position the two densities relative to uniform, indexed by parity, sum to two and can be written $1+b_j,1-b_j$. Since dropping the $q$-label gives a uniform marginal, $\sum_j b_j=0$. Each $|b_j|\le1$. The sum of the positive entries equals the sum of the negative magnitudes, and the less numerous sign has at most $(q-1)/2$ entries. Thus $\sum |b_j|\le q-1$. The line contributes at most $(q-1)/(2q)$ in conditional variation. Missing mass cannot exceed variation. The two-cell mean of density times log density is convex in $|b_j|$, vanishes at zero and equals $\log2$ at one. Hence it is bounded by $|b_j|\log2$. Average the line bounds. The cycle attains all three. ∎

At $2,3,5$ the branch of the difference sum starting at $+1$ has weights 2 and 1 on $1,-2$ after the step at 3. At 5 the odd continuations have weights 4 and 2, respectively. This gives $2\cdot4+1\cdot2=10$ absent addresses. At $2,3,5,7$ the count is 70. In the order $2,3,7,5$ it falls to 66. The graph still detects the loss, but its size depends on the order.

The missing addresses are combinations of final digits. Every integer site was present. A [uniform projection test](#LAW.THM002) can therefore miss the largest possible joint defect even when the sampling of sites is perfect. For the other direction, fixing which pattern has to disappear leads to [the cost of an invisible void](#FACE.THM001).

| Problem | Window | Reference | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Preimages](#chart-digit-preimages) | $N$ sites | One per word | $\log r$ | $r$ trials | At most $r$ hits |
| [Adjacent coincidences](#chart-digit-neighbours) | One cycle | Distinct words | None | $\varphi(N)$ unchanged steps | $V\ge\varphi(N)$ |
| [Difference sum](#chart-digit-collision) | All ordered pairs | No collisions | None | $Q$ | $Q/r\le V\le Q/2$ |
| [Information](#chart-digit-bits) | One cycle | $1/N$ | $\log 2$ | $V$ absent | At least $2V\log2/N$ nats |
| [Increasing primes](#chart-digit-max) | $2,q,\ldots,p_k$ | Uniform proper projections | $\log 2$ | Exact counts | Maximum $V/N=(q-1)/(2q)$ |
| [The thirty sites](#chart-digit-thirty) | $0\le n<30$ | One per word | $\log 2$ | $Q=20$ | Ten absent |
| [Change of order](#chart-digit-order) | $0\le n<210$ | Same pairs | None | Swap 5 and 7 | $70$ absent falls to $66$ |

## Cutting the cycle into windows

A full turn measures what is permanently lost. A short row also records **where** the repeats occur. In the thirty-site example some identical answers are neighbours, while two pairs are separated by thirteen steps. These distances can be recovered from a curve of discrepancies without seeing the answers.

### DIGIT.LEM002 · The allowed spacings of a repeated word {#DIGIT.LEM002}

Keep the distinct-prime cycle of [DIGIT.THM004](#DIGIT.THM004) with any ordering. Denote the least absolute distance to a multiple of $m$ by $\|j\|_m=\min([j]_m,[-j]_m)$. Let $R_j$ count the sites $n\bmod N$ with equal answers at $n$ and $n+j$. Then
$$
 \boxed{R_j=\prod_{i=1}^k
     \left(p_i-\|j\|_{p_i p_{i+1}}\right)_+,\qquad p_{k+1}=p_1 .}
$$
In particular $R_1=\varphi(N)$. Every nonzero spacing modulo $N$ with $R_j>0$ is a unit.

**Proof.** The answer on axis $i+1$ is constant on successive blocks of length $p_i$ in the circle of length $p_i p_{i+1}$. Each label has one block. Returning to the very same block after moving by $j$ requires the initial position in it to lie in an overlap of size $(p_i-\|j\|_{p_i p_{i+1}})_+$. The block occupies at most half the circle. The initial position is just $[n]_{p_i}$, independently uniform over these positions as $i$ varies by CRT. This proves the product. If $p_i\mid j$ and the overlap is positive then the distance is a multiple of $p_i$ smaller than $p_i$. It is zero. Hence $p_{i+1}\mid j$, and continuing around the cycle gives $N\mid j$. ∎

With $2=p_1<\cdots<p_k$ there are exactly $2^{k-2}$ nonzero spacings up to sign. Indeed in [the difference sum](#DIGIT.THM004), keeping $d_1=1$ fixes the sign. Every step through the next $k-2$ primes offers two nonzero choices because $0<|d|<p$ at each step. Exactly one choice at the last odd prime gives odd closure. Each vector determines a spacing $j$ by CRT. Conversely $d_i$ is congruent to $j$ modulo **both** $p_i$ and $p_{i+1}$ and $|d_i|<p_i$. This determines it uniquely. No nonzero spacing here is its own negative, since it is a unit and $N>2$.

![Equal digit words at two orientations of the thirty-site cycle. The two long chords have length thirteen in the first order and eleven in the second.](../Figures/digits.svg)

*Join two inputs when their digit words agree. Rotating either circle keeps the gaps of the pairs unchanged. Reversing the order of the divisions changes the two long gaps.*

### DIGIT.THM006 · Recovering the repeat counts from the mean loss {#DIGIT.THM006}

For a periodic list with $N$ positions and $N$ possible words suppose no word appears more than twice in a turn. In the window $[a,a+L)$ write $c_y(a,L)$ for the count of word $y$. Its largest deficit over all sets of words is
$$
 K(a,L)=\sum_y(L/N-c_y(a,L))_+ .
$$
For $L>0$ this is $L$ times total variation. Write $M_s$ for the **mean number of missing words** in a row of $s$ sites over the $N$ possible origins. For $0\le s\le N$,
$$
 M_s=N-s+\frac1N\sum_{j=1}^{s-1}(s-j)R_j,\qquad
 \mathbb E_a K(a,s)=\frac{s}{N}M_s .
$$
Consequently the inverse is
$$
 R_j=N(M_{j+1}-2M_j+M_{j-1}),\qquad 1\le j<N.
$$

**Proof.** When $s\le N$ only absent words have negative count error. A repeat within the row adds exactly one missing word beyond $N-s$, because no third visit is possible. There are $s-j$ potential pairs at distance $j$, each equal for $R_j$ choices of origin. Summing and differencing proves the identities, including the boundary value $M_0=N$. ∎

For $N=30$ the [spacing product](#DIGIT.LEM002) gives $R_1=R_{29}=8$ and $R_{13}=R_{17}=2$, with no other positive entries except $R_0$. Thus $M_8=22+56/30$. The term from distance thirteen first appears at length fourteen. At length thirty the formula gives ten missing addresses. Reverse the cycle to $2,5,3$ and the two pairs at distance thirteen move to distance eleven. The first distinct means occur at $s=12$, when the reversed cycle has $2/30$ more missing words on average. Each order still loses ten addresses over a full turn. This reconstruction uses a mean over rotations. It does not specify which particular short windows are empty of a chosen word.

### DIGIT.THM007 · Sharp window budgets under perfect proper projections {#DIGIT.THM007}

Suppose $N$ is a product of at least three distinct primes including 2, with smallest odd prime $q$. Consider **all** lists of $N$ observations with uniform projections on every proper sublist of prime axes, in arbitrary order, then repeat periodically. Write $V$ for the number of missing words in a turn and $V_*=N(q-1)/(2q)$. For $L=hN+s$, $0\le s<N$, the sharp bounds over these lists are
$$
 \boxed{\quad \frac{s(N-s)}N\le K(a,L)\le
 \begin{cases}
  \dfrac{s}{N}\big(N-s+\min(V_*,\lfloor s/2\rfloor)\big),& h=0,\\[4pt]
  \dfrac{L}{N}V_*+\dfrac{s}{N}\min(N-2V_*,N-s),& h\ge1 .
 \end{cases}\quad}
$$
For any one such list, at $h\ge1$ the mean count deficit has the exact value
$$
 \mathbb E_a K(a,L)=\frac{L}{N}V+
           \frac{s(N-s)}{N^2}(N-2V).
$$
Beyond one turn the mean depends only on the multiplicities. Before one turn even the mean detects spacing.

**Proof.** Forgetting the binary label gives exactly two hits per remaining address. Every full word thus has multiplicity at most two. There are $V$ double words and $N-2V$ singletons. By [the extremal cycle theorem](#DIGIT.THM005), $V\le V_*$. In a short row the number of repeated pairs is at most $\min(V,\lfloor s/2\rfloor)$. This proves both inequalities there by the missing-word calculation.

With at least one full turn a double word can never be in deficit. Let $u$ count the singletons outside the final $s$ sites, viewed modulo $N$. The precise bill is
$$
 K(a,L)=\frac{L}{N}V+\frac{s}{N}u,\qquad
 (N-2V-s)_+\le u\le\min(N-2V,N-s).
$$
A singleton lies outside that arc with probability $(N-s)/N$, giving the mean. Both bounds after substitution are nondecreasing in $V$, since even on the pieces with decreasing $u$ their slope is $h-s/N>0$. Use $V=0$ and $V=V_*$.

List every word once for the lower bound. For the upper bound take the increasing cycle and put all double words first, in adjacent equal pairs, followed by all singletons. This preserves the proper projections over a full turn. Starting at the first pair attains the upper bound simultaneously for all $L$. This rearrangement is allowed for the extremum over lists. The original succession of the integers imposes the separate spacing rule of [DIGIT.LEM002](#DIGIT.LEM002). ∎

<!-- digit-windows -->

| Problem | Window | Reference | Log term | Budget | Discrepancy |
|---|---|---|---|---|---|
| [Repeat spacings](#chart-digit-spacing) | Shift $j$ | Distinct words | None | One overlap per prime | Exact $R_j$ |
| [Number of spacings](#chart-digit-spectrum) | Increasing cycle | Up to sign | $(k-2)\log2$ | Two choices per interior step | $2^{k-2}$ nonzero directions |
| [Inverse from means](#chart-digit-inverse) | $0\le s\le N$ | Uniform origin | None | $M_s$ missing | Second differences recover every $R_j$ |
| [Reversed cycle](#chart-digit-reverse) | Twelve of thirty | Uniform origin | None | Reverse 3 and 5 | $2/30$ more words absent on average |
| [Unfinished turn](#chart-digit-first) | $s<N$ | $s/N$ per word | None | $\lfloor s/2\rfloor$ pairs | At most $N-s+\min(V_*,\lfloor s/2\rfloor)$ holes |
| [Long window](#chart-digit-long) | $L=hN+s$ | $L/N$ per word | None | $u$ singletons outside edge | $K=(LV+su)/N$ |
| [Mean after one turn](#chart-digit-mean-long) | $h\ge1$ | Uniform origin | None | $V$ absent | Extra $s(N-s)(N-2V)/N^2$ |
