# Can the true factors be represented by signed exchangeable laws?

**Proposal for independent review.** This note accompanies [the extension test](PhysicalAudit.md#candidate-for-a-second-reading--how-far-are-actual-factors-from-exchangeability-at-greater-length) in Session 095. It is outside the book registers. Take the actual three-prime law $\mu$ from a squarefree triple family of size at least $cM$ after any fixed history under the assumptions of [ZERO.LEM001](../Chapters/Zero.md#ZERO.LEM001). Randomize the order of its three factors. All constants in the asymptotic errors may depend on $c,\epsilon$. No information about the number of twins is added by this experiment.

For $n\ge3$ let $\mathcal E_n$ consist of the three-coordinate marginals of probability laws on exchangeable lists of length $n$ on the factor alphabet, with repetitions allowed. Include $\mathcal E_\infty$ in the same way. Define $\tau_n$ as the infimum of $\sum_i|\lambda_i|$ over all identities $\mu=\sum_i\lambda_i\nu_i$ with $\nu_i\in\mathcal E_n$. The negative mass is $(\tau_n-1)/2$. For the infinite experiment we may alternatively insist on product cubes in place of arbitrary exchangeable sources. The same bounds below apply to this more restrictive version. This is the three-observation counterpart of [the binary signed law](../Chapters/Transport.md#FTR.LEM001).

The proposed conclusions, writing $\delta=O(\log L/L)$ for the failure probability in the good-triple test, are
$$
 \tau_\infty=9+O(\delta),\qquad \tau_4=3+O(\delta),\qquad
 \tau_n=1+\frac{2(n-1)(n-3)}{\lfloor n^2/4\rfloor}+O(\delta)
 \quad(3\mid n).
$$
The errors here are uniform. Every formula is exact on a family for which every observed triple is good, including the five selected triples at $p=97$ with the narrower strip in the preceding review. Thus in the infinite experiment four units of negative mass are needed in the limit. Merely charging the maximum possible probability of the good event would have given only $7/2$. For a randomly ordered **singleton pair** the corresponding infinite norm is exactly three. Charge the event that the two factors straddle $p$, of probability at most one half under any infinite exchangeable pair law. For the upper bound mix twice the product of the uniform empirical law on the two letters and subtract the diagonal law. Average over actual pairs.

## The payoff detecting all four units

Call two entries close if their logarithms differ by at most $h$. For a triple let $G$ be the indicator that it is good. Its log product lies in the prescribed interval of width $h$ and all pairs are far. Let $B$ be the indicator that the three close-pair indicators are **mixed**, meaning that exactly one or two of the three pairs are close. In particular $G B=0$. Consider the payoff
$$
 f=1-\frac83 B+8G.
$$
It equals nine on every good triple, and its absolute expected value under any product cube is at most one.

To prove this, draw independent entries from a law $\pi$. Write $s_y$ for the mass close to $y$. Then
$$
 \Pr(B)=3\sum_y\pi(y)s_y(1-s_y)\le 3/4 .
$$
Indeed, on a mixed triple two vertices see one close and one far neighbour. For each vertex the probability of this is $2\mathbb E_\pi[s_y(1-s_y)]$. This gives the lower expectation bound for $f$.

Fix the first letter $x$ and link $y,z$ if $(x,y,z)$ is good. Write $d_y$ for the $\pi$-mass of its neighbours in this graph. All neighbours of a given vertex have logarithms within $h$ of one another, by the width of the product strip. Thus on every edge $yz$ with positive endpoint masses, $s_y\ge d_z$ and $s_z\ge d_y$. By the arithmetic-geometric mean inequality
$$
 1\le \frac12\left(\frac{s_y}{d_y}+\frac{s_z}{d_z}\right).
$$
Sum over ordered edges with weights $\pi(y)\pi(z)$. The right side sums to $\sum_{y:d_y>0}\pi(y)s_y$, which is at most the sum on $y$ far from $x$. Average in $x$. This gives
$$
 \Pr(G)\le\sum_y\pi(y)s_y(1-s_y)=\Pr(B)/3 .
$$
Hence $\mathbb E f\le1$. This argument needs no transitivity of closeness. The lower bound $\tau_\infty\ge9-O(\delta)$ follows by applying $f$ to the signed identity. For an infinite exchangeable sequence first take the empirical law of its first $N$ entries. Its product cube samples indices with replacement. Repeats occur with probability at most $3/N$, and conditional on no repeat the unconditional letter law is the required marginal. Let $N$ increase.

For the other direction write $p_J$ for the uniform distribution on a nonempty subset of three distinct observed letters. The symmetrized word equals
$$
 \frac16\left(27 p_{\{1,2,3\}}^{\otimes3}
   -8\sum_{|J|=2}p_J^{\otimes3}
   +\sum_{|J|=1}p_J^{\otimes3}\right)
$$
by inclusion and exclusion. The total absolute weight is $(27+24+3)/6=9$. Average over the actual triples.

## Finite lengths

For a fixed list of $n$ letters draw three indices without replacement, in random order. Let $D$ be the fraction of the three pairs that are far. Write $s_i$ for the **number** of entries close to position $i$, including itself, and $T=\sum_i s_i(n-s_i)$. Put $C=\lfloor n^2/4\rfloor$. Direct counting gives
$$
 \frac{T}{n(n-1)(n-2)}
 =\mathbb E\left(\frac B3+\frac D{n-2}\right).
$$
The $(s_i-1)(n-s_i)$ terms count the mixed triples at a specified vertex and the remaining $n-s_i$ terms count the far pairs. The product-cube proof on the uniform law of the list gives at most $T$ ordered good triples, all on distinct indices. Also $T\le n C$. Consequently the following payoff has expected value in $[-1,1]$ under every exchangeable list of length $n$,
$$
 1+\frac{2(n-1)(n-2)}C
     \left(G-\frac B3-\frac D{n-2}\right).
$$
On good triples it equals $1+2(n-1)(n-3)/C$. This proves the claimed lower bound at multiples of three. At length four use instead $4G-1$, since at most two of the four triples can be good.

For the upper construction start with an observed triple. Repeat each letter as equally often as possible on $n$ places, randomizing which letters receive any extras. Shuffle. Write $g$ for the probability of three distinct letters and $r$ for exactly two. Separately pick two letters uniformly as an unordered pair, repeat them in balanced numbers with random assignment and shuffle. The probability of exactly two letters in the first three is $\theta=3C/(n(n-1))$. Finally choose one letter uniformly and repeat it everywhere. These three list laws are exchangeable. Within each multiplicity type their conditional three-letter laws agree when defined, by letter and position symmetry. Use respective weights
$$
 1/g,\quad -r/(g\theta),\quad 1-1/g+r/(g\theta).
$$
Only the distinct-letter law remains. For $n=3m$ we have $g=m^3/\binom{n}{3}$ and $r/g=3(n-3)/n$. The last weight equals $1-(n-1)(n-2)9/(2n^2)+(n-1)(n-3)/C$. It is nonnegative since $C\le n^2/4$ makes it at least $(n-2)(n-3)/(2n^2)$. Check this inequality directly by expanding the preceding expression. The total norm is therefore the stated value. For $n=4$ we have $g=r=1/2$, $\theta=1$ and weights $2,-1,0$. Other finite lengths have the same constructions and the general lower bound, but equality has not been justified here.

## A distinct information cost

For the forward relative entropy from $\mu$ to the closest member of $\mathcal E_n$ the proposed answer is
$$
 \inf_{\nu\in\mathcal E_n}D_{\rm KL}(\mu\Vert\nu)
   =\log(1/g_n)+O(\delta\log(e/\delta)),
 \quad g_n=M_3(n)/\binom n3,\quad g_\infty=2/9 .
$$
Use the good-event probability bound from the extension test and the binary log-sum inequality for the lower bound. On every word the balanced construction gives mass at least $g_n$ times the observed mass, which proves the upper bound. The constants are uniform since $g_n\ge2/9$. This prices the whole three-coordinate law, while four units of negative mass price exact signed representation by infinite laws.

A pilot at ../Build/finoga-095/factor_costs.py enumerated 48,565 integer log multisets on values zero through eight at lengths three through nine with $h=1$ and log products in $[11,12]$. The maximum good counts were $1,2,4,8,12,18,27$. It checked the payoff inequalities, the product polarization and the balanced construction at four and all fifty positive multiples of three through 150. It is separate from the book's finite checks. The analytic input, arithmetic examples and arguments above require independent review.
