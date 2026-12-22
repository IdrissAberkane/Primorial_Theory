# Can we force a strict variance excess at zero?

Suppose a demon has moved every eligible centre out of our window. After every possible list of prime strikes the variance still comes out exactly as it must for an empty window. **How many coincidences has the demon arranged?**

For the variance in question, just one. We can make that answer exact. We can also make the demon pay elsewhere. A large population of covered sites has to carry information in the **joint** choice of its factors. In the case of three factors, a pair chosen from them cannot even be extended to four exchangeable draws. The distinction between exchanging observers and exchanging the factors they see is decisive here.

We finish with [a finite proof of strict excess](#ZERO.THM005) on whole physical windows. Then [draw actual prime factors](#factors) to measure the cost of a fourth exchangeable position and [recover the conserved sum](#FACT.THM003). The [unbounded question](#chart-zero-open) remains open.

## The physical population {#zero-setting}

On a full primorial block a uniform centre has product Haar law in its CRT coordinates. Conditioning on passage gives uniform mass on the allowed cells. In the Legendre window we use the actual integers, with every forbidden residue fixed at its arithmetic value.

Use $X=p^2$ for a prime $p$, the centres $W=[p+2,X-1]\cap\mathbb Z$, $H=X-p-2$, $L=\log H$ and $M=H/L^2$. The twin count $T$ counts centres with both $y-1$ and $m=y+1$ prime. The following [filter](#REUSE.THM005) keeps every one of them.

* Require $y-1$ prime and $m$ squarefree. Test both endpoints through $z=X^{1/4-\epsilon}$ and at a specified set $R$ of further primes through $p$.
* Discard $m$ with two distinct prime factors in $[z,X^{1/4+3\epsilon}]$. Also discard a product of two primes both at most $p$.
* Call the remaining population $B$. Its labels at $y$ are the primes $q\le p$ dividing $m$. A history $P$ is a list of primes through $p$. It removes every site hit by any of its primes. Denote the residual population by $B_P$.

For the size estimates take $p$ sufficiently large, $\epsilon>0$ sufficiently small and fixed, $R\subset(H^{1/4.27},p]$ of reciprocal sum at most $68/L$. The empty set is allowed. Then $|B|\asymp_\epsilon M$ by the filter and [upper sieve](#CH25.LEM002). Individual histories can leave much less. The degree argument needs only $0<\epsilon<1/20$ and the stated exclusions.

## ZERO.THM001 · One conserved sum for the entire tree

Write $N=|B_P|$, $D_y$ for the number of labels at $y$, $A_1=\sum D_y$ and $A_2=\sum\binom{D_y}2$ on the residual population. If $N>0$, take a uniform site there and write $\mu=\mathbb E D$. Then

$$
 \boxed{N\Delta_P=3T,\qquad
 \Delta_P=\operatorname{Var}(D)-(\mu-1)(3-\mu).}
$$

**Proof.** The filter allows only degrees $0,1,3$. Indeed five factors exceed $X$, four would all be in the band, and two labels with an additional factor above $p$ would both be in the band. With exactly two factors through $p$ and no further factor the second exclusion applies. Every composite $m$ has a prime divisor through $p$. A surviving site keeps all its labels. Thus

$$
 N\Delta_P=\sum_{y\in B_P}(D_y-1)(D_y-3)
 =3N-3A_1+2A_2=3T.
$$

Every removed row contributes zero. The sum still makes sense on the empty population, where the variance is undefined. The identity also holds on each fixed subvolume with its own twin count. $\square$

The demon's equality on the initial population already implies equality on every nonempty descendant. On the other hand, one surviving twin gives $\Delta_P\ge3/N$ on **every** history. The effect of one further strike deleting $b<N$ sites is to multiply the excess by $N/(N-b)$. This changes the denominator alone.

## ZERO.THM002 · Two rounds suffice even before filtering

How much work is being done by the arithmetic restriction? Start afresh with **any** finite family of sites carrying sets of distinct labels. Keep whole surviving rows as before. Set $e(P)=N-A_1+2A_2/3$, using the counts after $P$. Then

$$
 e(P)=0\ \text{for all } |P|\le2
 \quad\Longleftrightarrow\quad
 \text{every initial degree is one or three}.
$$

In particular the test is exact at depth two even when high degrees are allowed.

**Proof.** Keep each label independently with probability $t$ and delete the sites with any unkept label. A site with $d$ labels contributes $f(d)t^d$ in expectation, with $f(d)=(d-1)(d-3)/3$. Write $E(t)$ for the sum. A first difference $e(\varnothing)-e(\{q\})$ selects exactly the sites containing $q$. The corresponding second difference selects those containing both labels. Thus

$$
\begin{aligned}
 E'(1)&=\sum_q(e(\varnothing)-e(\{q\})),\\
 E''(1)&=\sum_{q\ne r}
 [e(\varnothing)-e(\{q\})-e(\{r\})+e(\{q,r\})].
\end{aligned}
$$

The second sum is ordered. If $h_d$ counts initial degrees, the following combination cancels the sole negative coefficient, at two.

$$
 E''(1)-3E'(1)+4E(1)
 =4h_0+\sum_{d\ge4}h_d(d-2)^2 f(d).
$$

All terms on the right are nonnegative. Vanishing through depth two kills degrees zero and at least four. Now $E(1)=-h_2/3$ kills degree two. The converse follows row by row. $\square$

**Why one round can fail.** Take one empty row, each of the six pairs of four names once, and the full four-name row once. Initially $e=1-6/3+1=0$. After striking any one name, $e=1-3/3=0$. After two distinct names only one pair and the empty row remain, giving $2/3$.

There is an arithmetic realization on a subvolume **before** the two exclusions. Take $p=11717$, $\epsilon=0.009$, $R=\varnothing$, and labels $97,101,103,113$. Use right endpoints $11779$, the product of all four labels, and each pair in lexicographic order times the corresponding prime in

$$
 11783,\ 11779,\ 11813,\ 11801,\ 11887,\ 11777.
$$

All eight $m-2$ are prime by trial division, $91<z<92$, and the six cofactors exceed $p$. These rows occur in the actual interval. The band exclusion removes all seven nonempty rows. This example tests the depth claim on a chosen subvolume.

## ZERO.EX001 · One step across a physical boundary

Use the [small filter at twenty-three](#REUSE.EX001). On $349\le y\le419$ the retained centres are $354,384,402$, with label sets $\{5\},\{5,7,11\},\{13\}$. Here $N=3$, $A_1=5$ and the variance is $8/9$, exactly $(5/3-1)(3-5/3)$. Every nonempty residual has equality.

Extend the interval to $420$. The new endpoints are $419$ and $421$. Every positive-order intersection of strike sets is unchanged, even after any history. The population has grown by one. The excess is now $3/4$ before deletion and $3/2$ after striking five.

![The three struck centres contribute a total of zero to the conserved sum. Including the next centre adds three after every possible history.](../Figures/zero.svg)

## ZERO.THM003 · Two complementary histories at the cube root

We can eliminate the pair counts from the physical test. For a fixed $P$, let $F(U)$ count the sites left after striking every remaining label outside $U$. A site passes exactly when its set of labels is contained in $U$. Write $s_q$ for the number of sites with sole label $q$ and $e_{qrs}$ for the number with precisely those three labels.

A triple has $m=qrs$. A further factor through $p$ would give degree four, and a larger one is impossible since $pz^3>X$. Consequently $e_{qrs}$ is zero or one. A single label gives $m=qr$ with $r>p$ prime. The full history function is

$$
 F(U)=T+\sum_{q\in U}s_q+
 \sum_{\{q,r,s\}\subseteq U} e_{qrs}.
$$

Now divide the sites into strips $j^3\le m<(j+1)^3$. In each strip use **two** histories, keeping respectively only labels $\le j$ and only labels $>j$. Let $S$ be the sum of all these survivor counts, each taken within its own strip. Then

$$
 \boxed{T=2S-3N+A_1.}
$$

**Proof.** In any strip a triple cannot have all three labels at most $j$ since they are distinct. Nor can all three be at least $j+1$. It survives neither history. A singleton survives one and a twin survives both. Their respective contributions to $2S-3N+A_1$ are $0-3+3$, $2-3+1$ and $4-3+0$. $\square$

The cut may be held fixed between consecutive prime cubes since the sets of labels do not change there. A **single** cut already has a useful error bound. More generally take $0<\delta<1/3$, $1\le K\le X^{1/3-\delta}$ integral and $b=X^{1/3}/K$. Group $m^{1/3}$ into the $K$ consecutive intervals of width $b$ starting at zero, using left-closed intervals and including the last endpoint. In interval $i$ starting at $ib$, cut at $ib$ for $i\ge1$ and at $b$ for $i=0$. Define $S_K$ by the same two counts per interval. Uniformly in the history,

$$
 0\le 2S_K-3N+A_1-T
 \ll_{\delta,\epsilon} \frac{M}{K^2L^2}.
$$

**Proof of the error.** Each triple entirely on one side of the cut adds two. In the first interval all such triples have their factors at most $b$. For $i\ge1$ only all-high triples can contribute. Each of their factors is in

$$
 (ib,(i+1)^3 b/i^2]\ \subseteq\ (ib,ib+7b].
$$

Indeed the two others exceed $ib$. Every factor exceeds $z$. On an interval of length at most $7b$, enlarged to that length, the [short sieve](#CH25.LEM002) through a sufficiently small fixed power of $X$ bounds each of the first two prime counts by $O_{\delta,\epsilon}(b/L)$. For these two primes $q,r$, sieve the last factor $s$ for primality of both $s$ and $qrs-2$. The forbidden classes are $0,2/(qr)$, distinct at each odd tested prime. The bound is $O_{\delta,\epsilon}(b/L^2)$. All tests are below $z$ and the length condition follows from $b\ge X^\delta$. Summing gives $O(Kb^3/L^4)$ as claimed. $\square$

Thus the demon must meet a one-sided tolerance of order $M/L^2$ even with just two global histories. It is an absolute counting error. It may exceed one by a wide margin.

## ZERO.PROP001 · What pairs can reconstruct

Let $b_q$ count the residual sites with label $q$, and $b_{qr}$ those with both labels. The following two reductions use different information from the physical line.

**Residues.** Write $A_{--},A_{-+},A_{++}$ for unordered pair counts classified by the signs of their labels modulo three. For large $p$ every retained centre is a multiple of six, so $m\equiv1\bmod 6$. A triple has either no negative labels or two. In the first case it makes three positive pairs. In the second it makes one negative pair and two mixed pairs. Consequently

$$
 A_{-+}=2A_{--},\quad 3\mid A_{++},\qquad
 T=N-A_1+2A_{--}+\tfrac23 A_{++}.
$$

**Addresses.** The single counts and the initial $N$, together with only the pair counts for $qr\ge j^2$ in each cubic strip $j\ge2$, recover the entire history function above. Indeed the largest two factors in a triple have product at least $m^{2/3}\ge j^2$. A positive pair count places $m$ at $0\bmod qr$ and $1\bmod6$. These positions are $6qr$ apart, while the strip length is $3j^2+3j+1<6j^2$. The unique address supplies the missing factor $m/(qr)$. Count each address once. Subtract the recovered triple incidences from each $b_q$ to obtain $s_q$, then subtract the counts of singletons and triples from $N$ to obtain $T$. For large $p$ every strip used has $j\ge2$. $\square$

The first calculation checks compatibility without recovering the sites. The second uses spatial information that is lost on adding the strips together.

## ZERO.LEM001 · How much mass can one factor carry?

Use the size hypotheses from [the physical population](#zero-setting). Consider any subfamily of the singletons or any subfamily of the triples in $B_P$, of size $n\ge cM$ for a fixed $c>0$. Choose a uniform member. For triples put its factors in uniform random order. For singletons keep the smaller factor first, including its large cofactor in the observation.

For any specified proper nonempty sublist of the factors, with values of product $a$, the probability of that list is $O_{c,\epsilon}(1/a)$. Moreover

$$
 \mathbb E(\log X-\log m)^2\ll_{c,\epsilon}1,\qquad
 \operatorname{Var}(\log Q)\asymp_{c,\epsilon}L^2
$$

for each factor position $Q$.

**Proof.** Every factor lies in $(z,X/z]$. For a feasible sublist the remaining variable $u=m/a$ ranges up to $X/a\ge z$. Sieve $u$ and $au-2$ through a fixed small power of $X$ below $z$. The same two classes as before give at most $O_\epsilon(M/a)$ sites, even when $u$ is composite. Divide by $n$. Similarly $m\le Xe^{-t}$ contributes at most $O_\epsilon(Me^{-t})$ by testing $m,m-2$ on the whole initial segment whenever it can contain a site. Here $m>z^2$ ensures sufficient length. Integrating the probability bound against $2t\,dt$ gives the second moment.

The range of $\log Q$ gives the upper variance bound. For the lower bound a strip of width $\eta\log X$ in $\log Q$ has probability $O_{c,\epsilon}(\eta)+o(1)$ by the single-factor cap and the reciprocal prime sum on $[X^a,X^{a+\eta}]$, equal to $\log(1+\eta/a)+o(1)$ uniformly for $a\ge1/4-\epsilon$ in the permitted range. Clip the strip to that range. Take $\eta>0$ small enough that the strip about the mean has at most half the mass. $\square$

## ZERO.THM004 · The information the demon must keep

Use entropy in nats. Under the void, after any history with $N\ge2cM$, at least one of the following laws holds on a family of at least $cM$ sites.

* On the singletons the two factors $Q,R'$ satisfy $I(Q;R')=2\log L+O_{c,\epsilon}(1)$.
* On the triples, randomly ordered as $Q_1,Q_2,Q_3$, one has
$$
 I(Q_1;Q_2)=O_{c,\epsilon}(1),\qquad
 I(Q_1;Q_2\mid Q_3)=2\log L+O_{c,\epsilon}(1).
$$

In fact each statement holds whenever its family is that large, even with twins present. The void guarantees a large family at the root for some fixed $c>0$.

**Proof.** For a proper nonempty sublist $J$ with product $a_J$, the [mass bound](#ZERO.LEM001) gives the lower half of

$$
 \mathcal H(J)=\mathbb E\log a_J+O_{c,\epsilon}(1)
$$

by averaging the negative logarithm of its probability. For the upper half, compare with the probability proportional to $1/a_J$ on all possible lists. Its normalizing sum is bounded by a fixed power of $\sum_{z<q\le X/z}1/q=O_\epsilon(1)$ over primes. Jensen's inequality gives $\mathbb E\log(1/(a_J\Pr(J)))\le\log\sum 1/a_J$.

The full list determines $m$, and unique factorization gives one ordering in the first case and six in the second. Its entropy is $\log n$ or $\log(6n)$, hence $\log X-2\log L+O_{c,\epsilon}(1)$. Meanwhile $\mathbb E\log m=\log X+O_{c,\epsilon}(1)$. Subtracting the full entropy from the sum of the two marginal entropies proves the singleton assertion. For triples, the ordinary pair calculation involves only proper lists. The conditional calculation is

$$
 \mathcal H(1,3)+\mathcal H(2,3)-\mathcal H(3)-\mathcal H(1,2,3).
$$

The first three terms together give $\mathbb E\log m+O_{c,\epsilon}(1)$. Finally $N=n_1+n_3$ under the void, where $n_i$ counts rows of degree $i$. $\square$

## ZERO.COR001 · Where exchangeability breaks

On a triple population of the indicated size put $Z_i=\log Q_i$ and $v=\operatorname{Var}(Z_1)$. Exchangeability gives

$$
 \operatorname{Corr}(Z_1,Z_2)
 =-\tfrac12+\frac{\operatorname{Var}(\log m)}{6v}
 =-\tfrac12+O_{c,\epsilon}(L^{-2}).
$$

Indeed the sum of the three variables is $\log m$ and the [factor bounds](#ZERO.LEM001) control both variances. For large $p$ this correlation is below $-1/3$. Four exchangeable observations with this same pair law would have sum variance $4v(1+3\operatorname{Corr}(Z_1,Z_2))<0$. Such an extension is impossible.

In contrast, [querying a hidden site](#REUSE.THM005) with independently chosen prime names gives an exchangeable sequence of arbitrary length. In that experiment one may draw the same name twice. The prime factors of a single squarefree integer are constrained by their product. A de Finetti argument that interchanges these laws would rule out a perfectly legitimate arithmetic population.

## ZERO.PROP002 · An exact parity test on long progressions

Under the large-window hypotheses, fix any history. It is enough to test the odd moduli $p/3<a\le p$. For each residue of $y/6$ modulo each such $a$, compare the number of residual sites with the number of single incidences $A_1$ in that class. Then

$$
 T>0\quad\Longleftrightarrow\quad
 \text{at least one comparison has unequal parities}.
$$

Each class contains order $p$ **possible positions** in the window. Its filtered size may be zero.

**Proof.** Write $j=(y-y_0)/6$ with $y_0$ the first multiple of six in $W$. In the polynomial ring over the two-element field put

$$
 C(t)=\sum_{y\in B_P}(1+D_y)t^j.
$$

All struck rows cancel, since their degrees are odd. Each twin leaves its own coefficient one. This polynomial is conserved under every history. Reducing modulo $t^a-1$ gives exactly the class comparisons up to the fixed shift of origin.

Suppose they all vanish. Each odd $a$ contributes $\varphi(a)$ distinct roots of exact order $a$ in an algebraic closure. Indeed $t^a-1$ has no repeated roots and its $a$ roots form a cyclic group. To see cyclicity, combine elements realizing the largest prime powers in the group exponent by taking powers and multiplying elements of coprime orders. The exponent is thus attained and must be at least $a$ by the polynomial root bound. Roots of different exact orders are disjoint.

To count them, count pairs $1\le b\le a$ with odd $a$ in the stated interval. There are $2p^2/9+O(p)$ pairs. Noncoprime pairs have a common odd divisor $d\ge3$. Dividing both entries by $d$ gives at most $2p^2/(9d^2)+O(p/d+1)$ pairs for that $d$. Hence

$$
 \sum_{\substack{p/3<a\le p\\ a\ \mathrm{odd}}}\varphi(a)
 \ \ge\ \frac{2p^2}{9}
 \left(1-\sum_{d\ge3,\ d\ \mathrm{odd}}d^{-2}\right)-O(p\log p)
 >p^2/6
$$

eventually, since the inner sum is at most $1/9+1/25+1/49+1/14<1/4$ by integral comparison. A nonzero $C$ has degree at most $H/6$. The root count forces $C=0$. The reverse implication follows immediately from the coefficients. $\square$

**Shuttle to a coded address.** For the [execution and ACV stopping restrictions](#REUSE.PROP001), take a specified common index, with compatible step $d_*=\operatorname{lcm}(A^iB^j,3^{v_3(b)})$ at lag $b$. On a progression of possible indices $u_0+d_*k$ use consecutive $k$ as exponents. The same proof works whenever the exponent span is at most $H/6$ and each retained centre has its own exponent. For a clock $a$ on the original indices, its step in $k$ is $a/\gcd(a,d_*)$ on compatible residues. One must check the root count afresh if using those shortened clocks. A mismatch requires the unresolved ACV class. Membership alone does not ensure a mismatch. A parity test restricted to this progression detects only the twins represented there.

The unrestricted parity criterion recovers all coefficients using order $p^2$ comparisons. It supplies paths to a certificate, with no assertion that one of those paths must succeed.

## ZERO.COR002 · A fixed shell survives a long sequence of replacements

Assume a void. Use an [actual maximizing list](#ALIGN.LEM001) $R$ in the filter. Every aligned anchor $x\in S(R)$ has a strike from $R$, while every member of $B$ passes $R$. These two populations are disjoint.

There are constants $c,\rho,\tau>0$ depending only on the fixed $\epsilon$ with the following property. For **each** such $x$, one may fix a side, a dyadic $J\asymp_\epsilon H$ and one degree $d\in\{1,3\}$ **before** choosing the history. In the [one-sided shell](#reuse-setting) $J<|y-x|\le2J$ on that side, clipped to $W$, at least $cM$ sites of that degree in $B_P$ survive every choice of $P$ satisfying

$$
 \sum_{\substack{q\in P\\ q>z}}1/q\le\rho
$$

with distinct names counted once. This includes every history of at most $X^{1/4-\epsilon+\tau}$ distinct names. The same alternative in [the information theorem](#ZERO.THM004) therefore applies throughout this range on the chosen shell. The survivors may change with $P$.

**Proof.** Write $|B|\ge aM$ with $a>0$. By the [early upper sieve](#CH25.LEM002) on both endpoints, the interval $|y-x|\le\lambda H$ contains at most $C_\epsilon\lambda M$ members of $B$ for any small fixed $\lambda>0$ and all sufficiently large $p$. Indeed a fixed power of $X$ below $z$ is admissible eventually for every such $\lambda$, with the same sieve constant. Fix $\lambda$ so this costs at most $aM/2$. The remaining distances meet only a bounded number of dyadic shells, all with $J\ge\lambda H/2$. The two sides and two degrees partition their sites. Some one choice therefore contains at least $2cM$ members of $B$ for a fixed $c>0$.

These are genuine replacement candidates since $J^{1/4.27}\le H^{1/4.27}<z$. Every possible strike on them is outside $R$ and uses the root $y\equiv-1\bmod q$. By the counting argument of [the factor bound](#ZERO.LEM001), a prescribed $q>z$ removes at most $C'_\epsilon M/q$ members of the chosen family. Take $\rho=c/C'_\epsilon$ and sum over the history.

Finally write $\beta=1/4-\epsilon$. Among at most $X^{\beta+\tau}$ names, the reciprocal sum above $X^{\beta+2\tau}$ is at most $X^{-\tau}$. Between $z$ and this threshold the sum over all primes tends to $\log(1+2\tau/\beta)$. Choose $\tau$ small enough to make this less than $\rho$. The same shell and degree now work for every such history. $\square$

The result fixes a part of the actual replacement demand for each anchor. Different anchors can use the same sites. Summing the demands over anchors as though they were distinct would overstate the cost.

## ZERO.LEM002 · Certifying both endpoints by repeated squaring

For $y=k2^n$ with integers $k>0$ and $n\ge2$, suppose $(2^n-1)^2>y+1$. Define $S_0(t)=2$, $S_1(t)=t$, $S_{j+1}(t)=tS_j(t)-S_{j-1}(t)$. If integers $a,t$ satisfy

$$
 a^{y/2}\equiv-1\pmod{y+1},\qquad
 S_{y/4}(t)\equiv0\pmod{y-1},
$$

then $y-1$ and $y+1$ are prime.

**Proof.** For each prime divisor $\ell$ of $y+1$, the order of $a$ modulo $\ell$ divides $y$ but does not divide $y/2$. Consequently $2^n\mid\ell-1$.

For a prime divisor $\ell$ of $y-1$, choose a root $u$ of $x^2-tx+1$ over the field of $\ell$ elements or its quadratic extension. The other root is $u^{-1}$. The recurrence gives $S_j(t)=u^j+u^{-j}$. Thus $u^{y/2}=-1$ and again the order is divisible by $2^n$. The map $u\mapsto u^\ell$ permutes the roots, so the order divides $\ell-1$ or $\ell+1$. All prime divisors on either side are therefore at least $2^n-1>\sqrt{y+1}$. Both endpoints exceed one and each must be prime. $\square$

For the computation, $S_{2j}=S_j^2-2$ and $S_{2j+1}=S_j S_{j+1}-t$ follow from the same recurrence or the root expression. Starting with $(2,t)$, one binary digit of the index updates the adjacent pair $(S_j,S_{j+1})$ in a constant number of modular operations.

## ZERO.THM005 · Sixteen witnesses cover the range

For **every prime** $3\le p\le10^{1000}$ there is a twin in $[p+2,p^2-1]$ in the centre convention. For any of the stated filters with $0<\epsilon<1/20$ and any history, the population is nonempty and

$$
 \operatorname{Var}(D)\ge(\mu-1)(3-\mu)+3/N.
$$

**Proof by finite certificates.** A twin centre $y$ works throughout the following closed integer interval of parameters.

$$
 \lceil\sqrt{y+1}\rceil\le p\le y-2.
$$

Start with $y=6,12,30$, whose endpoints are prime by inspection. These cover every integer from 3 through 28. Continue with $y=k2^n$ in the following list. Each row gives $k,n,a,t$ for the [two order tests](#ZERO.LEM002).

~~~text
        3      6     5     5
        9      7     5    11
       30      9     7     5
       12     16     5     5
      243     24     7     3
       72     40     5     9
      315     72    11     9
     6129    135     5    11
     5610    258    13     5
    22260    505    23     9
   282285   1001     7     5
   128112   1950     7     3
  1556667   3330    13     3
~~~

For example the first row gives $192$, with neighbours $191$ and $193$. Modulo $191$ the trace at index $48$ is zero, and $5^{96}$ is $-1$ modulo $193$. This extends the range through $190$.

For reproducibility the [integer check](#zero-certificate) verifies both congruences, the square inequality and every overlap. Starting with $e=28$, check $y+1\le(e+1)^2$ and $y-2>e$ before setting $e=y-2$ on each row. This gives uninterrupted coverage through $1556667\cdot2^{3330}-2>10^{1000}$. The filter retains each witness and no history can strike it. Apply [the conserved sum](#ZERO.THM001). $\square$

This proof uses the actual locations of sixteen centres. A successful search for a finite list gives no guarantee that another row will be available when needed.

## The twelve layers after all histories {#zero-census}

| Layer | What it transfers to this calculation |
|---|---|
| Noether | Permuting the strikes leaves the residual set unchanged. Extending the history changes its size and preserves the [unnormalized excess](#ZERO.THM001). This is a finite conservation law. |
| de Finetti | Exchangeable prime queries see the degree moments. [Exchanging actual factors](#ZERO.COR001) has a different law, already obstructed at four positions for a large triple family. The [exact cost with marks](#FACT.THM002) distinguishes extension to four from extension to infinity. |
| Euclidian | The [cubic strips](#ZERO.PROP001) are shorter than one turn of the relevant pair progression. The quotient recovers the third factor. |
| Galois | The two roots of the [trace polynomial](#ZERO.LEM002) are permuted by the field automorphism. Either permutation forces a large divisor order. |
| Ramsey | [Colouring labels](#ZERO.THM003) at the geometric mean splits every triple. Coarser colours leave a counted exceptional set. |
| Peano | One [fixed shell](#ZERO.COR002) survives every history of bounded reciprocal mass. The conserved sum persists by induction. [Overlapping intervals](#ZERO.THM005) extend a finite initial segment by the same principle. |
| Kolmogorov | The [entropy calculation](#ZERO.THM004) prices the average information in factor lists. It gives no lower bound for the shortest description of a particular integer. |
| Gödel | A prescribed execution selects a congruence class. Use an injective [index for each centre](#ZERO.PROP002) before making a parity inference. |
| Divisor hypercube | [First and second differences](#ZERO.THM002) select incidences of one and two labels. The resulting nonnegative sum rules out hidden cancellation at degree two. |
| Chinese chains | [Class comparisons](#ZERO.PROP002) on odd clocks share roots. Charge each exact order once. |
| μ-arithmetics | The [unresolved ACV class](#REUSE.PROP001) and execution share powers of three. Combine them before reindexing any restricted polynomial. |
| Gauss–Green | On a partition tree weight each child by its number of rows. The [sum of local excesses times their populations](#ZERO.THM001) equals the parent charge. Internal contributions telescope and empty cells carry zero. |

**The remaining step at zero.** For unbounded $p$, the demon must pass all the parity comparisons, meet the two complementary counts in every strip and sustain the joint factor information on every large residual population. The entropy and correlation estimates apply to the struck part even in windows full of twins. To force a strict excess it would suffice to find one progression where the two parities differ, or prove $2S>3N-A_1$ on a common population. Neither sign follows here from complete-block Haar or from repeating a conserved equality.
