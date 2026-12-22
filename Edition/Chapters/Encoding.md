# How many bits does it take to find a bad window?

A test can be easy to describe even when finding a window where it fails takes many bits. On a wheel with $M$ starts, suppose exactly $v>0$ starts give a void. If I can see the start and you cannot, how many bits must I send so that you can name a rotation taking my start to a void? You need to name only the rotation. I can apply it at my end.

We use the prefix programs of [TENSOR.PROP002](#TENSOR.PROP002). In each experiment the same public data $B$ are given to every decoder. Write $K_B(u)=K(u\mid B)$ in bits. Constants in program lengths depend only on the fixed machine and the encoding conventions. No bound on computing time is assumed.

### CODE.LEM001 · What one depth or two faces cost {#CODE.LEM001}

Fix a public nonempty root list and a nonempty menu. Denote by $T_h$ the fully expanded quotient tree through depth $h$, repeating all branches even at quotient zero. Write $j(h)=1+\lfloor\log_2(h+1)\rfloor$. For $j\ge1$,
$$
 K_B(T_h)=K_B(h)+O(1),\qquad
 \max_{j(h)=j}K_B(T_h)=j-1+K_B(j)+O(1).
$$
The raw binary width of the depth parameter does not in general pay for a self-delimiting program. In particular $j+O(1)$ does not bound the latter uniformly in $h$ with this fixed background.

**Proof.** Read the depth from the tree or generate it by [repeated Euclidean division](#TENSOR.PROP002). There are $2^{j-1}$ choices of $h$ in the displayed class. Append an index of $j-1$ bits to a prefix description of $j$.

For the converse, run all prefix programs in parallel with data $B$. As programs printing a nonnegative integer $h$ halt, register their weights $2^{-\text{length}}$ under $j(h)$. The limiting totals $m_j$ sum to at most one because no program extends another. We claim $K_B(j)\le-\log_2 m_j+O(1)$. Whenever the running total for $j$ first exceeds $2^{-n}$ for a positive integer $n$, request one code for $j$ of length $n+1$. Process these requests by dovetailing over indices, thresholds and running times. The requested weight for $j$ sums to at most $m_j$ by geometric summation.

Here is an effective way to meet requests in arrival order. Initially the empty string is the only free node. For length $l$ take the longest free node of length at most $l$. Split it until length $l$, keeping the unused siblings free. This leaves at most one free node at each length, by the longest-node choice. If none were available, the finitely many free nodes, all longer than $l$, would have total weight strictly less than $2^{-l}$, contradicting the budget. The assignments therefore define a prefix decoder. Some request for $j$ has length at most $-\log_2 m_j+2$, proving the claim by universality. If $b$ is the largest shortest program length for the integers of class $j$, then $m_j\ge2^{j-1-b}$. Rearrangement proves the formula. Finally $K_B(j)$ is unbounded by counting. ∎

**Disjoint faces.** For two public disjoint prime menus the description of a nonempty product $E\times F$ costs $K_B(E,F)+O(1)$, since both factors can be recovered by projection. Their Haar densities multiply by [TENSOR.THM001](#TENSOR.THM001). Their separate program lengths need not add. On two distinct primes at least $r$, put the same nonzero $r$-bit membership word on the first $r$ labels of each, excluding all later labels. Supply $r\ge2$ publicly. Some such word costs at least $r$ bits since at most $2^{r-1}$ prefix programs have length below $r$. Each face then costs $r+O(1)$ bits, and so does their product.

### CODE.PROP001 · The price of a missing label {#CODE.PROP001}

If two finite enumerated spaces $X,Y$ are public, a bijection $f:X\to Y$ and its inverse have the same description length up to $O(1)$. Enumerate the graph and reverse the pairs. If only the destination space is supplied, the general transfer rule for a subset $A$ is
$$
 K(f(A)\mid Y)\le K(X\mid Y)+K(A\mid X)+K(f\mid X,Y)+O(1).
$$
Decode the three inputs in this order. The first cost can be necessary even for dropping a common label, as in [the binary word example](#TENSOR.PROP002). Inversion by enumeration says nothing about the time to find the preimage.

Even a two-step closed path can report an entire hidden prime label. Take $P$ to be a product of $m$ distinct primes. Give the decoder $P$ and its prime list. Follow $0\to P-1\to0$, and on one base $q\mid P$ record the changes of the quotient $\lfloor x/q\rfloor$. By [the carry rule](#TENSOR.LEM002) the log is
$$
 (P/q-1,\,1-P/q).
$$
From its first entry $a$ recover $q=P/(a+1)$. The cost of this one log is therefore $K_B(q)+O(1)$, with maximum $\log_2 m+O(1)$ by indexing and counting. All $m$ logs together in list order cost $O(1)$ bits. Each has sum zero.

**Which symmetries preserve every projected entropy?** A permutation of the $P$ sites preserves the entropy on every prime axis for every input law exactly when it permutes each axis separately. To see necessity, test the law giving half its mass to each of two sites. A prime reading has entropy zero when their labels agree and $\log 2$ otherwise. Thus the permutation must preserve the partition into fibres on every prime, which gives one permutation of each alphabet. Conversely these actions just relabel each projected law, even on a joint set of axes. They are exactly the arrangements with zero full tile bill in [PARK.THM003](#PARK.THM003). Only translations also commute with successor. The uniform input alone cannot distinguish any of the site permutations. ∎

### CODE.THM001 · A simultaneous test for alignment {#CODE.THM001}

Let $B$ specify an enumerated set of $M$ possible starts. Define the description deficit of a start $x$ by
$$
 D_B(x)=\log_2 M-K_B(x).
$$
A test is a nonnegative rational table $Z$ on the starts with uniform mean at most one. For every $x$,
$$
 \boxed{\quad
 \sup_{Z:\, Z(x)>0}\{\log_2 Z(x)-K_B(Z)\}=D_B(x)+O(1).
 \quad}
$$
Under a uniform draw of $x$ the probability that the supremum reaches $t$ is at most $2^{-t}$. This includes tests chosen **after** seeing the start, with their full conditional cost.

**Proof.** For a given table assign each positive entry a word of length $\lceil\log_2(M/Z(x))\rceil$. The lengths are computable by rational comparisons and the sum of their binary weights is at most one. In order of increasing length assign the first available word having no earlier word as prefix. Each previously used word excludes exactly its own weight at this resolution, so a word is always available. Run a shortest prefix program for $Z$ and use this code to recover $x$. This gives the upper bound. The table with its whole mass $M$ at $x$ can be printed given $x$, proving the reverse.

For the probability statement, take one shortest program for each table. Their prefix cylinders are disjoint, so $\sum_Z 2^{-K_B(Z)}\le1$. The mean of $\sup_Z 2^{-K_B(Z)}Z(x)$ is bounded by the mean of the sum, at most one. Markov's inequality gives the assertion without a machine constant. ∎

For a nonempty exceptional set $V$ of size $v$, take $Z=(M/v)\mathbf1_V$. An exceptional start satisfies
$$
 \log_2(M/v)\le K_B(V)+D_B(x)+O(1).
$$
For an arbitrary indicator $f$ on the cyclic wheel and a length $L$ supplied in $B$, let $\Delta(x)$ be the count on $[x,x+L)$ minus $L$ times the density. Put $\sigma^2=M^{-1}\sum_x\Delta(x)^2$. If this is positive, $\Delta^2/\sigma^2$ is a test. It gives the threshold-free bound
$$
 |\Delta(x)|\le \sigma\,2^{(K_B(f)+D_B(x)+O(1))/2}.
$$
If the variance vanishes, all discrepancies vanish. A start computable from $B$ has deficit $\log_2 M+O(1)$, so such a start receives little protection.

### CODE.THM002 · Mean and worst prices of a successful motion {#CODE.THM002}

Let a finite group $G$ act transitively on the $M$ starts. The group, its action and the target $V$ are computable from $B$ by fixed algorithms, and $x$ is withheld. Put $p=v/M>0$ and
$$
 k(x)=\min_{gx\in V} K_B(g),\qquad
 \tau=\min\{\#F:F\subseteq G,\ \bigcup_{g\in F}g^{-1}V
                      \text{ covers all starts}\}.
$$
For uniform $x$,
$$
 \boxed{
 \mathbb E k(x)=\log_2(1/p)+O(1),\qquad
 \max_x k(x)=\log_2\tau+O(1).
 }
$$
A fixed-width message with a shared decoder needs exactly $\lceil\log_2\tau\rceil$ bits in the worst case. The decoder outputs a group element without receiving $x$. By comparison, [CH23.LEM014](#CH23.LEM014) asks for recovery of an arbitrary original table.

**Proof.** At most $2^b$ group elements have [prefix descriptions](#TENSOR.PROP002) of length at most $b$ by disjointness of their prefix cylinders. A list serving every start must cover, and a least cover can be found by finite search with fixed tie breaking. Indexing it proves both worst-case claims. Also
$$
 \mathbb E 2^{-k(x)}
 \le\mathbb E\sum_{g:\,gx\in V}2^{-K_B(g)}
 =p\sum_g 2^{-K_B(g)}\le p.
$$
This gives the lower mean bound by convexity, and $\Pr(k(x)\le b)\le 2^b p$.

For the upper bound repeatedly choose the motion serving the most as yet unserved starts, with ties decided in public order. A uniformly chosen group element serves fraction $p$ in expectation on any remaining set, because every point has uniform image by transitivity. After $j$ choices at most $M(1-p)^j$ remain. Group the list into blocks of $2^a$ choices, $a=\lceil\log_2(1/p)\rceil$. Encode the first successful choice by $i$ ones and a zero for its zero-based block number $i$, followed by $a$ bits for its place in the block. The mean length is at most
$$
 a+\sum_{i\ge0}(1-p)^{i2^a}
 \le a+(1-e^{-1})^{-1}.
$$
The first term of the sum is one and each successive term is at most $e^{-1}$ times its predecessor since $p2^a\ge1$. The decoder regenerates the list from $B$. The same bound on the remainder after $\lceil p^{-1}\log v\rceil$ choices leaves at most $1/p$ points. Serving them individually gives
$$
 1/p\le\tau\le\lceil p^{-1}\log v\rceil+\lfloor 1/p\rfloor.
$$
Here $\log$ without a subscript is natural. ∎

For translations on a wheel take $V$ to be the set of starts of empty windows. A motion with zero tile bill can require a long instruction on average. On a prime wheel of size $M$, let only zero fail and take single-site windows. The sole empty start is zero, so the mean price is $\log_2 M+O(1)$. Yet from the physical origin zero, a fixed program can search a public wheel for the first empty start and print the translation to it whenever one exists. If $v=0$, success is impossible at any cost.

### CODE.EX001 · Six motions suffice and five fail {#CODE.EX001}

Take $35$ possible starts $x$ for a pair of successive indices $k=x,x+1$. The centre $6k$ passes if $6k-1,6k+1$ both avoid divisibility by $5$ and $7$. This is a permission test. There are $3\cdot5=15$ passing indices in one turn, so an empty pair loses $6/7$ of a hit. Testing the indices modulo 35 gives
$$
 V=\{8,13,14,15,19,20,21,26\}.
$$
A translation $t$ serves $V-t$. Volume alone asks for five translations, yet six are needed. Indeed, modulo seven the list $V$ has either two or zero entries on each fibre. Full coverage requires five distinct points per fibre, hence at least six visits counting multiplicity. Five translations have $40$ visits and the seven fibres need $42$. A complete list is
$$
 t=0,1,4,16,19,20.
$$
Indeed subtracting these values from $V$ gives all residues. With the smallest nonnegative tie breaker, the [greedy construction](#CODE.THM002) instead takes $0,3,19,16,4,15,1$, serving $8,8,8,6,2,2,1$ fresh starts. The optimal fixed width is three bits.

The best five motions serve exactly 33 starts, attained at $0,14,18,22,32$. Here is a finite enumeration for the upper bound. Subtract the first motion from the whole list, which translates the covered set without changing its size. Compute the largest count as follows.

```python
from itertools import combinations
V = (8, 13, 14, 15, 19, 20, 21, 26)
cover = [sum(1 << ((v - t) % 35) for v in V) for t in range(35)]
assert max((cover[0] | a | b | c | d).bit_count()
           for a, b, c, d in combinations(cover[1:], 4)) == 33
```

Independent permutations of the two prime alphabets allow a different experiment. They generate every product mask omitting two residues on each axis. A uniform choice of these permutations gives $\binom52\binom72=210$ equiprobable masks. At a fixed start each of the two sites passes with probability $3/7$. Both pass with probability
$$
 \frac{3\cdot2}{5\cdot4}\frac{5\cdot4}{7\cdot6}=\frac17.
$$
The chance of an empty window is $2/7$, compared with $8/35$ under uniform translation. Both motions preserve all projected entropies in [CODE.PROP001](#CODE.PROP001).

How many of these more general motions suffice for all starts? **Four**, reducing the fixed width to two bits. Record just the two omitted labels on each axis. For example $02/46$ means omitting $\{0,2\}$ modulo five and $\{4,6\}$ modulo seven. Direct substitution gives
$$
 \begin{array}{c|c}
 \text{Available masks}&\text{Starts served}\\ \hline
 01/01,\ 04/12,\ 23/45&31\\
 01/01,\ 02/46,\ 12/23,\ 34/46&35 .
 \end{array}
$$
In fact three masks always miss at least four starts. Group starts into five rows by $x\bmod5$, each with seven possible residues modulo seven. A mask fills a row automatically if both $x,x+1$ are omitted on the first axis. Otherwise it serves at most two points there, or at most one if neither is omitted. Call the latter a blank on the first axis.

Suppose $k$ distinct rows fill automatically under the three masks. Each consecutive omitted pair on the first axis gives two blanks and each other pair gives one. Thus there are at least $3+k$ blanks counted with multiplicity, at most $2k$ of them on filled rows. On each other row at least one point is missed, plus one per blank. This gives at least $8-2k$ misses, sufficient for $k\le2$. For $k=3$ the three first-axis pairs are distinct consecutive pairs. Each of the two remaining consecutive pairs meets at most two of those three, so each remaining row has a blank. Again at least four starts are missed. This wider menu of motions preserves all prime entropies but need not commute with the successor.

### CODE.COR001 · A choice between tile errors and description length {#CODE.COR001}

Take $H$ consecutive sites on the wheel of period $P=\prod_{q\le z}q$ over primes, with $1\le H\le P$, integral $2\le z\le H^A$ and $A>0$ fixed. The product test $E=\prod_q E_q$ excludes at most two classes on each axis and leaves positive density $d=\prod_q(\#E_q/q)$. Put $w=H^{\delta_c}$ with $\delta_c=400/1707+2^{-25}$. Prescribe any start residues through $\min(w,z)$. The remaining $M=\prod_{w<q\le z}q$ possible starts modulo $P$ have equal weight. The public data $B$ include the prescription, window length, cutoff and test. They are fixed before the choice among the remaining starts.

Allow a permutation $s$ of all site labels. On $[x,x+H)$ let $C_s(x)$ count the sites whose new labels pass $E$. Use the singleton membership bills from [PARK.THM004](#PARK.THM004) and put
$$
 J(s)=\sum_{q\le z}\lceil H/q\rceil b_q,\qquad
 b_q=\sum_{a\bmod P}
 \left|\sum_{j=0}^{q-1}\mathbf1_{E_q}\big(s(a+j)\bmod q\big)-\#E_q\right|.
$$
There is a constant $c_A>0$ such that, for $I_H=c_A H^{\delta_c}\log_2 H$ and all sufficiently large $H$,
$$
 \boxed{\quad C_s(x)+J(s)\le Hd/1000
 \quad\Longrightarrow\quad
 K_B(s)+D_B(x)\ge I_H-O(1).\quad}
$$
The fraction of starts at which **some** such $s$ of cost at most $b$ works is at most $\min(1,2^{b-I_H})$. In particular, to erase the window one must pay more than $Hd/1000$ in weighted tile errors or face the displayed description constraint.

**Proof.** Fix $s$. For each prime the membership bit on each class modulo $q$ is either constant or changes around the $q$-step cycle. As in [PARK.THM004](#PARK.THM004), summing absolute changes gives at most $2b_q$, hence at most $b_q$ classes are nonconstant. Keep every constant class. Fill the others in numerical order to give exactly $\#E_q$ passing classes, which is possible by the global count. This gives **one** product mask independent of $x$. Its count differs from $C_s(x)$ by at most $J(s)$ simultaneously on all windows. The local sizes and $d$ are unchanged.

Apply [the extra band](#SCAN.THM003) to this mask at $\delta_c$ with threshold $1/1000<.0010002$. The slightly longer prefix for a void only guarantees a fraction $.000006$, too small for this argument. The fraction of starts on this prescribed fibre at or below $Hd/1000$ is at most $2^{-I_H}$ for a suitable constant. If the prescription reaches the cutoff, the early lower bound already excludes the event. The set where $C_s(x)+J(s)\le Hd/1000$ is computable from $s$ and $B$. For a member of this set apply [CODE.THM001](#CODE.THM001). For the simultaneous bound sum the individual fractions over at most $2^b$ possible programs.

In fact the two statements remain valid with the cost of the repaired product in place of $K_B(s)$. Given only that product, enumerate **all** starts where its count is at most $Hd/1000$. This larger exceptional set still has the required small fraction. Apply the same coding argument to it and sum over product programs. Even many different permutations sharing a single repair need only one such event. ∎

For twins use the $H=z^2-z-2$ potential lower endpoints $z<n\le z^2-2$, excluding residues $0,-2$ modulo each prime through $z$. Denote the resulting density by $d_2$. The description price on the right is of order $z^{2\delta_c}\log z$. Permuting the residue labels separately on each prime axis gives $J=0$. The start $z+1$ itself is computable from the cutoff. The theorem leaves open whether the original test misses at that start for all sufficiently large $z$. No uniformity of the physical address is assumed.

Now let a single infinite list of independent uniform prime residues supply the starting address at **every** integral cutoff $z$. Even if the early residues are disclosed, the chance that some permutation costing at most $I_H/2$ gives the displayed small count and bill is at most $2^{-I_H/2}$ at each sufficiently large cutoff. Average over those disclosures. Since these bounds sum to a finite number, the probability of any such success beyond cutoff $Z$ tends to zero as $Z$ grows. Thus almost surely there are only finitely many successes. This conclusion requires no independence between cutoffs.

### Discrepancy blowout chart for encoded motions {#code-motion-chart}

| Problem | Window | Density or law | Log term | Required budget | Loss or comparison |
|---|---|---|---|---|---|
| [Depth](#chart-code-depth) | All trees of width $j$ | $2^{j-1}$ depths | Prefix bits | Worst $j-1+K_B(j)+O(1)$ | Unbounded width overhead |
| [Two faces](#chart-code-faces) | Disjoint axes | Product density | $r$ bits | One common word | Separate lengths can count it twice |
| [Encoding](#chart-code-encoder) | Bijection $X\to Y$ | Any subset | Prefix bits | Include $K(X\mid Y)$ if needed | Can cost a full table |
| [Hidden base](#chart-code-carry) | Closed two-step loop | $m$ choices | $\log_2 m$ | One log identifies the base | Sum zero |
| [Prime symmetry](#chart-code-axis) | All two-site laws | Equal weights | $\log 2$ | Preserve every axis entropy | Zero full tile bill |
| [Adaptive test](#chart-code-test) | $M$ uniform starts | Mean at most one | Net bits $t$ | Test description charged | Exceptional share at most $2^{-t}$ |
| [Alignment](#chart-code-alignment) | $L$ consecutive | Mean $Ld$ | $D_B(x)$ | $K_B(f)$ | At most $2^{(K_B(f)+D_B(x)+O(1))/2}$ standard deviations |
| [Mean motion](#chart-code-mean) | Uniform start | Target share $p>0$ | $\log_2(1/p)$ | Supply a successful motion | Constant mean overhead |
| [Worst motion](#chart-code-worst) | All starts | Same target | $\log_2\tau$ | $\tau$ inverse images | Exact width $\lceil\log_2\tau\rceil$ |
| [Translations](#chart-code-six) | Two sites on 35 | $8/35$ voids | 3 bits | Six motions | $6/7$ |
| [Prime permutations](#chart-code-four) | Same | $2/7$ voids | 2 bits | Four motions | $6/7$ |
| [Low tile damage](#chart-code-bill) | $H$ sites, cap two | Any early address | $I_H$ | $K_B(s)+D_B(x)\ge I_H-O(1)$ | $C_s+J(s)\le Hd/1000$ |
| [Uniform address](#chart-code-random) | All large twin windows | Haar | $I_H/2$ bits | $J(s)\le Hd/1000$ | Finitely many such voids almost surely |
| [Physical address](#chart-code-physical) | Start $z+1$ | Marked | Deficit near $\log_2 M$ | Identity | Eventual absence remains open |
