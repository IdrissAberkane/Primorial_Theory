# Signed representations of the physical factor law

Independent review for Session 096 of [the proposed signed costs](FactorCosts.md) and [the extension argument](PhysicalAudit.md). All the proposed singleton, triple and entropy conclusions hold under their stated hypotheses. The triple norm has a matching formula at **every** finite length. Below is a derivation including the two integer remainders that the proposal left undecided.

## Scope of the test

Take a uniformly sampled triple from the family in [ZERO.LEM001](../Chapters/Zero.md#ZERO.LEM001), and put its factors in random order. Its law $\mu$ on words of length three is exchangeable. Define $\mathcal E_n$ to be the laws of the first three entries of exchangeable lists of length $n\ge3$, allowing equal letters. The number $\tau_n$ is the least total absolute coefficient in an exact signed representation by such laws. The negative mass is $(\tau_n-1)/2$ since the signed sum of the coefficients must be one. This is the norm tested by [the binary duality argument](../Chapters/Transport.md#FTR.LEM001), here on the full factor alphabet. At infinity both product cubes and arbitrary infinite exchangeable sources give the same bounds below. It suffices to use finite sums for the upper constructions. Every dual estimate holds also for signed integrals.

Write $X=p^2$, $L=\log(X-p-2)$, $M=(X-p-2)/L^2$. Fix $\epsilon,c$ as in ZERO.LEM001. Histories are unrestricted provided the selected triple family still contains at least $cM$ sites. The proof uses the following three properties.

1. The filter keeps $m=y+1$ squarefree. At degree three its factors are three distinct primes through $p$ and above $X^{1/4-\epsilon}$. An additional large prime would give $m>pX^{3/4-3\epsilon}>X$. The filter excludes degree four.
2. With $h=\log L$, call a triple **good** if the sum of its logarithms belongs to $[\log X-h,\log X]$ and every two logarithms differ by more than $h$. The tail bound in the proof of ZERO.LEM001 gives $O_{c,\epsilon}(1/L)$ below this strip. Its two-factor atom bound gives $O_{c,\epsilon}(1/(qr))$ for each ordered pair. For fixed $q$ the possible $r$ within log distance $h$ occupy $O(1+h)$ unit log intervals. The prime count in each gives reciprocal mass $O_\epsilon(1/L)$. Summing first over $r$ and then over $q$ gives $O_{c,\epsilon}((1+h)/L)$ since the full reciprocal sum over feasible $q$ is bounded. Thus $\delta=1-\mu(\text{good})=O_{c,\epsilon}(\log L/L)$.
3. For the finite example at $p=97$ take $h=\log(5/4)$ and the five selected triples of [the physical review](PhysicalAudit.md). Each is good, giving $\delta=0$ on this particular family. This observation does not require the asymptotic size hypothesis. It can be checked directly by factoring the two physical endpoints.

For fixed history the uniformity of the constants follows by applying the same mass bounds to **any** selected subfamily of the required size. There is no estimate on how much population an arbitrary history must leave. The law of repeated independent queries to a hidden row can extend indefinitely. It is a different law from the factor list. No implication of strict physical variance excess follows.

## Positive extensions and the price in information

Use the positive integer triple $a,b,c'$ as equally balanced as possible with $a+b+c'=n$. Write
$$
 H_n=\binom n3,\qquad C_n=\lfloor n^2/4\rfloor,\qquad
 g_n=abc'/H_n,\qquad
 r_n=\frac{\sum_{j\in(a,b,c')}\binom j2(n-j)}{H_n},\qquad
 \theta_n=\frac{3C_n}{n(n-1)} .
$$
Here and below sums over the three sizes include repetitions.

The product strip permits a short proof of the positive extension bound. In a list of $n$ positions the count $E$ of unordered good triples is at most $abc'$. Maximize $E$ over integer multiplicities on the given alphabet with the fewest positive multiplicities among maximizers. If the maximum is zero the bound is immediate. Otherwise any two positive letters must belong to a good triple on that support, since otherwise transferring weight between them changes the count linearly, and a suitable endpoint preserves or increases the maximum. All supported letters are therefore mutually far in log distance. For sorted supported logarithms $t_1<\cdots<t_k$ at $k\ge4$, complete the smallest pair and the largest pair. The first sum is at most $t_1+t_2+t_k$ and the second at least $t_1+t_{k-1}+t_k$. They differ by more than $h$, contrary to the strip. At $k=3$ balance the multiplicities. This also establishes the claim for lists with repeated values.

It follows that any $\nu\in\mathcal E_n$ has good mass at most $g_n$ by averaging over triples of positions. The infinite bound is $g_\infty=2/9$ by taking a limit. For the opposite construction, draw an actual ordered triple, assign the balanced multiplicities by a uniform permutation and shuffle the list. Conditional on three distinct draws from the first positions the observed law is exactly $\mu$, with probability $g_n$. At infinity use independent samples of the empirical three-letter law. Hence these comparison laws dominate $g_n\mu$ pointwise. Also $g_n\ge2/9$ by considering independent draws from any one good triple. If no good triple exists the same numerical inequality follows by using the alphabet of three fixed letters with logs $0,2,4$ in a strip $[5,6]$ of width one.

The following bounds hold also at infinity. With natural logs and $H_{\mathrm{bin}}$ the binary entropy,
$$
 1-g_n-\delta\le\inf_{\nu\in\mathcal E_n}\operatorname{TV}(\mu,\nu)\le1-g_n,
$$
$$
 (1-\delta)\log(1/g_n)-H_{\mathrm{bin}}(\delta)
 \le\inf_{\nu\in\mathcal E_n}D_{\mathrm{KL}}(\mu\Vert\nu)
 \le\log(1/g_n).
$$
For the lower entropy bound use the log-sum inequality on the good event and its complement and discard $-\delta\log(1-\nu(\text{good}))\ge0$. At $n=3$ take the actual exchangeable law itself for zero distance and zero information cost. In particular the error in the information cost is $O(\delta\log(e/\delta))$ with the continuous convention at zero.

## The integer correction in the signed test

For the fixed strip, call two logarithms close at distance at most $h$. Let $G$ indicate a good triple, $B$ a triple with exactly one or two close pairs, and $D$ the fraction of its three pairs that are far. In a list of length $n$ write $s_i$ for the number of entries close to entry $i$, including itself. Put $T=\sum_i s_i(n-s_i)$ and
$$
 x=\frac1a+\frac1b+\frac1{c'},\qquad
 \lambda=nx-3=
 \begin{cases}
 6&3\mid n,\\
 6+2/(m(m+1))& n=3m+1\text{ or }3m+2 .
 \end{cases}
$$
The strengthened bound is
$$
 \lambda E\ \le\ T\ \le\ nC_n .
$$
The upper bound follows from each integer product. For the lower bound minimize $T-\lambda E$ over integer weights $w_i$ on distinct letters of a fixed alphabet, of sum $n$. Choose a minimizer of smallest support. In this notation $T=\sum_i w_i s_i(n-s_i)$ where $s_i$ is the sum of the weights close to letter $i$. If two positive letters are close, transfer weight between them while keeping their sum fixed. Both of their $s_i$ stay fixed. All other $s_i$ depend affinely on the transfer. Hence $T$ is concave in the transfer and $E$ is linear since a good triple cannot use both. One endpoint must attain a value at most the initial one. Its support is smaller. Therefore distinct supported letters are mutually far.

For such a support $s_i=w_i$, and
$$
 T=\sum_{i<j} w_i w_j(w_i+w_j).
$$
Each pair of letters occurs in at most one good edge because the third logarithm must lie in an interval of width $h$. At support size three with a good edge the ratio $T/E$ is $n\sum_i1/w_i-3$, minimized by balanced positive integers. If $E=0$ the lower bound is automatic.

Suppose the support has $k\ge4$ letters. On an edge of weights $u,v,w$ the three pair charges total
$$
 6uvw+u(v-w)^2+v(w-u)^2+w(u-v)^2 .
$$
This gives $T\ge6E$. For the rounding gain at the other lengths we use the unused pairs.

**At most one letter can have every pair covered.** Suppose two did. Delete both and their unique common third. On the nonempty list left, each deleted letter of the original two defines a perfect matching by completing pairs in good triples. In either matching, pair sums lie in an interval of width $h$. Each matching must pair the smallest log value with the largest. Otherwise the pair of the largest has both entries larger than the corresponding entries in the pair of the smallest, each by more than $h$. Repeating on the remaining list gives the same matching for the two letters. The shared pairs would have two possible thirds, a contradiction.

Let $Y$ be the sum of squares of the weights of the letters missing at least one pair. The total uncovered charge is at least $Y$ by writing each pair payment as $w_i^2w_j+w_j^2w_i$. Every good edge has at least two such letters. Select two of them $i,j$ and denote the third by $k'$. Then
$$
 2E\le\sum_{\mathrm{edges}}(w_i^2+w_j^2)w_{k'}\le(n-2)Y .
$$
Indeed, for each selected letter the third letters are distinct by uniqueness of the completion. They exclude that letter and at least one missing neighbour. If $n=3m+1$ or $3m+2$ with $m\ge2$ then $n-2\le m(m+1)$. The uncovered charge therefore supplies at least $2E/(m(m+1))$ as required.

At $n=4$ and $k\ge4$ there is at most one good edge on the support. At $n=5$ and $k=4$ there is at most one edge of weight at most two. At $n=k=5$ there are at most two edges, since two triples must share a vertex and no third triple can meet both in at most one vertex. In all three cases $Y\ge3$ covers the required $E$.

## Payoff and matching representation

On three draws without replacement from a fixed list,
$$
 \mathbb E G=E/H_n,\qquad
 \mathbb E\left(2B+\frac{6D}{n-2}\right)=T/H_n .
$$
Indeed $\sum_i(s_i-1)(n-s_i)$ counts each mixed triple twice and $\sum_i(n-s_i)$ counts every far pair twice. Every far pair appears in $n-2$ triples. Thus
$$
 f_n=1+\frac{2H_n}{nC_n}\left(\lambda G-2B-\frac{6D}{n-2}\right)
$$
has mean $1+2(\lambda E-T)/(nC_n)$ in $[-1,1]$. Averaging over lists proves the same statement for every law in $\mathcal E_n$.

On good triples $f_n=1+2r_n/(g_n\theta_n)$ by $2r_n/g_n=(n-2)x-3$. The least pointwise value is at least $1-2/\theta_n\ge-5/3$. For a mixed triple $D\le2/3$, and when $B=0$ use $D\le1$. Therefore taking expectations against any signed representation proves the lower estimate. In particular for all finite lengths
$$
 1+\frac{2r_n}{g_n\theta_n}-\frac{32}3\delta
 \le \tau_n\le 1+\frac{2r_n}{g_n\theta_n}.
$$

To see the upper bound use the shuffled balanced triple law from the positive construction, then the balanced two-letter law on a uniformly selected pair of its three letters, and finally the constant law on one uniformly selected letter. Use coefficients
$$
 \frac1{g_n},\qquad -\frac{r_n}{g_n\theta_n},\qquad
 1-\frac1{g_n}+\frac{r_n}{g_n\theta_n}.
$$
The probabilities of exactly two different letters among the first three entries are $r_n,\theta_n,0$. The probabilities of three distinct entries are $g_n,0,0$. Within each multiplicity type the conditional laws coincide by uniform letter assignment and position symmetry, prior to averaging over triples. The signed combination thus recovers the original law exactly.

The third coefficient is nonnegative. At $n=3$ it is zero. Otherwise $1-g_n-r_n=\sum_{j\in(a,b,c')}\binom j3/H_n$. For each $j\ge2$ in these three sizes,
$$
 \frac{\binom j3}{\binom j2(n-j)}
 =\frac{j-2}{3(n-j)}\le\frac{n-4}{3n}\le\frac{1-\theta_n}{\theta_n}.
$$
Use $j\le n/2$ and $4C_n\le n^2$. This gives the claimed sign after summation. The value of the payoff on good triples cannot exceed nine, by using the product polarization below on the randomized order of a single good triple. This numerical conclusion depends only on the list length, so one may again use logarithms zero, two and four if the alphabet has no good triple. This justifies the uniform error $32\delta/3$.

When $3\mid n$ the formula reduces to $1+2(n-1)(n-3)/C_n$. At $n=4$ the answer is $3$ on good families. At $n=5$ it is $13/3$, larger than the value $11/3$ supplied by the uncorrected payoff. Replacing $\lambda$ by six is therefore insufficient in general.

## Infinite lists and the two-factor comparison

At infinity the payoffs converge pointwise to $1+8G-(8/3)B$. A marginal extendible to every length still has expected payoff in $[-1,1]$. On good triples the value is nine. Conversely the symmetrized law on one distinct triple is
$$
 \frac{27}6 p_{\{1,2,3\}}^{\otimes3}
 -\frac86\sum_{|J|=2}p_J^{\otimes3}
 +\frac16\sum_{|J|=1}p_J^{\otimes3}
$$
with $p_J$ uniform on the indicated letters. Inclusion and exclusion leaves only the six permutations, each with probability $1/6$. The total absolute weight is nine. Averaging gives $9-32\delta/3\le\tau_\infty\le9$. The least negative mass is between $4-16\delta/3$ and $4$.

The original product proof is also correct. For a fixed first letter $x$ and independent remaining letters of law $\pi$, let $d_y$ be the mass of possible third letters after $x,y$ and $s_y$ the mass close to $y$. For each linked pair $y,z$ of positive mass, the whole neighbourhood of $z$ is close to $y$ and conversely. This gives $s_y s_z\ge d_y d_z$. The arithmetic-geometric mean inequality for the ratios $s_y/d_y,s_z/d_z$ then bounds the sum of ordered link masses by $\sum_{y:d_y>0}\pi(y)s_y$. Such $y$ must be far from $x$. Average over $x$ to get $\Pr(G)\le\sum_y\pi(y)s_y(1-s_y)=\Pr(B)/3$. This proof does not require closeness to be transitive either.

For **one label and its cofactor**, randomize the two positions before measuring exchange. The actual pair always straddles the cut at $p$. With $g^{(2)}_n=C_n/\binom n2$ at $n\ge2$, and $g^{(2)}_\infty=1/2$, the three prices are exactly
$$
 1-g^{(2)}_n,\qquad \log(1/g^{(2)}_n),\qquad 2/g^{(2)}_n-1
$$
for total variation, forward relative entropy and absolute signed mass respectively. A balanced duplication of the two letters attains the largest straddling probability. Its residual law on diagonal pairs is the uniform diagonal on the two letters after random assignment. Subtract that residual and divide by $g^{(2)}_n$. The payoff $2\mathbf{1}_{\mathrm{straddle}}/g^{(2)}_n-1$ gives the opposite inequality. At infinity draw repeatedly from the uniform two-letter distribution.

## Reproduction

[The Python test](../Checks/factor_payoff.py) uses 48,565 integer log multisets and 92,312 multisets of the ten prime labels at $p=97$. For all seven lengths three through nine in each alphabet it checks the positive and signed bounds, the independent count of $T$, and attainment of both signed extrema. It checks the three coefficients through length 1,000 and all 27 ordered word probabilities through length 50. [The Lean calculation](../Checks/factor_payoff.lean) checks the three pair charges, integer rounding identities, dual bounds under their input inequalities, the algebra of the signed coefficients and five strip memberships. It does not formalize the support argument or the asymptotic estimates.
