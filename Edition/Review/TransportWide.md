# Arbitrary priors on the whole Legendre interval

The [chapter on chosen weights](../Chapters/Wide.md) gives the common derivative test and the exponent $7/50$ for the complete fixed Legendre list. This audit records its inputs, a second construction that uses only ordered prefixes and the exact boundary of the extension claim. The [uniform law](TransportBottom.md) has the stronger exponent $\log2$. All these claims concern half-turn votes. They give no automatic transfer to named divisibility.

## Why the analytic test works

* **WIDE.EX001.** The actual integers 30, 31 and 32 lie in the window at 19. Their first-half readings on the common menu have counts five, four and three. Elevating the degree-six Chebyshev polynomial to degree eight gives payments $0,-429/35,0$ on these counts. The degree-eight test has prices $-143,1287/7,-143$. The original mixture cancels because the weight ratio is $9:14:9$. The combined polynomial has norm exactly 31 at the endpoint $t=1$. The prices divided by 31 exceed one for every prior on these rows.
* **WIDE.LEM001.** The real part is taken after evaluating the derivatives at zero. This removes every odd power of the imaginary unit. Each even term receives its multiplier at the centred count. For $u=v+iw$ the cross term in the squared modulus is $+\sqrt{1-s^2}\sin w$. The exponential estimate holds on the whole complex circle and the coefficient bound on the second circle holds for each term of $Q$. The finite estimate $j!(e/j)^j\le ej$ suffices without an implicit constant. The interpolating value at any one occupied node forces $M\ge1$ by the maximum modulus principle.
* **WIDE.THM001.** Only the number of occupied counts enters the loss. When $d=o(k)$ the loss has sublinear logarithm even for widely spaced nodes. In applying this to FTR.THM003 the largest atom of its central support has probability at least $1/(k+1)$.
* **WIDE.LEM002.** The fixed row uses [CH20.LEM004](../../Chapters/CH20.md#L752) when $n/p$ stays bounded along a convergent subsequence. The half-turn endpoints have zero mass under its continuous limit. [CH20.COR004](../../Chapters/CH20.md#L912) applies on divergent subsequences. The odd-prime convention changes a vote fraction by at most $1/k$. For the limit at a half-integer the partial intervals start at $i+1/2$ and the successful half is the second half of each translated interval. This gives the increasing ratio $(i+1/2)/(2i+2)$. The limiting extrema are realized by actual sequences of rows.
* **WIDE.THM002.** Interpolation uses every integer in the enlarged band and can therefore be fixed before the prior. One common direction on the circle controls the sum of all linear terms, even after omission of one node. The linear and quadratic contributions to the normalized loss sum to $0.00818025+O(1/k)$. The entropy lower bound is above $0.665$. Rounding down the final $0.142k-O(\log k)$ gives the stated $0.14k$ eventually. The result has no explicit first prime. For all mass at $p+1$ the single-row formula gives a strictly smaller exponent than $\log2$, so uniformity in the weights has a real cost.

[Python](../Checks/wide.py) checks 1,012 nonempty count supports at lengths one through eight and 4,096 occupied-node prices, including an independent product rule computation of the derivative test. It checks 1,380 refined numerator bounds below. [Lean](../Checks/wide.lean) checks the finite example, coefficient and conditional expectation identities and cleared arithmetic for the bounded-rate calculation. Both analytic estimates have written proofs.

## A second proof by ordered sampling

Let $P$ be an exchangeable law of $k\ge1$ bits. Let $H$ count the ones, with support $h_0<\cdots<h_d$. Thus $d$ is one less than the **number** of distinct possible counts. Write $a=h_0$, $b=h_d$. Use the definitions of FTR.LEM001 and FTR.THM001,

$$
 \tau_k(P)=\sup_{\deg f\le k,\ \|f\|_\infty\le1}|\mathbb E L_{k,H}(f)|,\qquad
 C_{k,h}=\binom{2k}{2h}\Big/\binom kh,
$$

where $L_{k,h}$ extracts the coefficient of $\binom kh t^h(1-t)^{k-h}$ in the degree-$k$ Bernstein basis on $[0,1]$. Set $D=\max(2b,2k-2a)$. Then

$$
 \boxed{\quad
 \frac{d!}{(\sqrt2 D)^d}\,\mathbb E C_{k,H}
 \le \tau_k(P)\le\mathbb E C_{k,H}.
 \quad} \tag{1}
$$

When $d\le\min(2a,2k-2b)$ the factor $\sqrt2 D$ in the denominator can be replaced by the smaller or equal number

$$
 R=\max_{z\in\{2a,2b\}}\sqrt{z^2+(2k-z)^2}. \tag{2}
$$

For $d=0$ the lower and upper bounds coincide. These estimates tolerate arbitrary weights, including irrational ones.

**Proof.** The upper bound follows from the triangle inequality and the complete row formula. For the lower bound we construct a test that cancels the alternating signs of the Chebyshev coefficients exactly on the support. The signed law attached to the original experiment has $k$ trials. A separate sampling experiment on $2k$ labels is used only to construct the polynomial.

For a word $w=(w_1,\ldots,w_d)$ of $d$ bits with $j$ ones put

$$
 f_w(t)=\operatorname{Re}\left[
    (\sqrt t)^j (i\sqrt{1-t})^{d-j}
    (\sqrt t+i\sqrt{1-t})^{2k-d}\right].
$$

The real part selects even powers of $i\sqrt{1-t}$ and hence even powers of $\sqrt t$. The result is a real polynomial of degree at most $k$. Its Bernstein coefficient at $h$ is

$$
 L_{k,h}(f_w)=(-1)^{k-h}\frac{\binom{2k-d}{2h-j}}{\binom kh}
            =(-1)^{k-h}C_{k,h}\Pr_{2h}(w). \tag{3}
$$

Use zero for an inadmissible binomial coefficient. Here $\Pr_x(w)$ is the chance of this particular ordered prefix in a uniform arrangement of $x$ ones and $2k-x$ zeros. Precisely $\binom{2k-d}{x-j}$ of the $\binom{2k}x$ arrangements have that prefix. No additional binomial factor for the number of prefixes appears in (3).

Let $Q$ have degree at most $d$ and interpolate $Q(2h_\ell)=(-1)^{k-h_\ell}$ at the listed nodes. We construct a payoff $c(w)$ whose expectation under $\Pr_x$ is $Q(x)$ for every integer $0\le x\le2k$. For one Lagrange term enumerate the $d$ nodes other than $2h_\ell$ as $z_1,\ldots,z_d$ in any fixed order. With $S_{r-1}=\sum_{s<r}w_s$, replace its numerator $\prod_{r=1}^d(x-z_r)$ by

$$
 A_\ell(w)=\prod_{r=1}^d
     \bigl((2k-r+1)w_r+S_{r-1}-z_r\bigr).
$$

Given the preceding bits of a possible prefix, the chance of a one at the next step is $(x-S_{r-1})/(2k-r+1)$. The conditional expectation of the current factor is $x-z_r$. Conditioning first on the last bit's past and then successively on the shorter prefixes gives $\mathbb E_x A_\ell=\prod_r(x-z_r)$. Independence is unnecessary.

Restore the denominators and the target values by setting

$$
 c(w)=\sum_{\ell=0}^d
    \frac{(-1)^{k-h_\ell}A_\ell(w)}
    {\prod_{s\ne\ell}(2h_\ell-2h_s)}.
$$

This has the required expectation. By (3), the polynomial $f=\sum_w c(w)f_w$ then satisfies $L_{k,h}(f)=C_{k,h}$ for every count in the support.

To bound its supremum, note that $(2k-r+1)w_r+S_{r-1}$ lies in $[0,2k]$, even for prefixes impossible at some particular $x$. Every factor in $A_\ell$ has modulus at most $D$. The absolute Lagrange denominator is at least $2^d\ell!(d-\ell)!$, since successive nodes are at least two apart. Thus $|c(w)|\le D^d/d!$. Finally,

$$
 \sum_w |f_w(t)|\le
       (\sqrt t+\sqrt{1-t})^d\le 2^{d/2}.
$$

Dividing $f$ by the resulting bound on its norm proves (1).

For the improvement assume $d\le\min(2a,2k-2b)$. If $w_r=0$ then $S_{r-1}\le d\le z_r$, so the absolute factor is at most $z_r$. If $w_r=1$ the bit expression before subtracting $z_r$ lies between $2k-d$ and $2k$, hence is at least $z_r$. The absolute factor is at most $2k-z_r$. For each numerator,

$$
 \begin{aligned}
 \sum_w |A_\ell(w) f_w(t)|
 &\le\prod_{r=1}^d
      \bigl(z_r\sqrt{1-t}+(2k-z_r)\sqrt t\bigr)\\
 &\le\prod_{r=1}^d\sqrt{z_r^2+(2k-z_r)^2}
 \le R^d .
 \end{aligned}
$$

Here we used Cauchy–Schwarz and convexity of the squared bound in $z_r$. Restoring the denominators gives $\|f\|_\infty\le R^d/d!$ as claimed. $\square$

## Sparse outliers and the central rate

If $d=o(k)$ and some $h=k/2+o(k)$ has probability at least $\exp(-o(k))$, then

$$
 \log\tau_k(P)=k\log2-o(k).
$$

Indeed $C_{k,h}=\exp(k\log2-o(k))$ at that index by Stirling's formula and $\max_h C_{k,h}=O(2^k)$ by the central maximum in FTR.THM001. For $d>0$ the log loss in (1) is at most $d\log(2\sqrt2 e k/d)=o(k)$ by $d!\ge(d/e)^d$. For $d=0$ it vanishes. The condition on one atom also follows from total probability at least $\exp(-o(k))$ in a uniformly central band by taking the largest of at most $k+1$ probabilities. In particular this recovers FTR.THM003 when the entire support lies in a uniformly central band. It also permits a sublinear number of distant count values.

The alternative interpolation already gives an exponential lower bound on the full fixed menu. In the range of WIDE.LEM002 one has $d\le0.195k$ and $R<1.46k$ in (2). The loss has logarithm at most $0.195k(1+\log(1.46/0.195))<0.589k$. The entropy lower bound of $0.665k-O(1)$ yields at least $3k/40$ eventually. The stronger estimate in the reader uses the common circle.

For proof provenance this alternate calculation was independently checked with ordered binary prefixes. It is an alternative derivation of the same sparse asymptotic. The registered full-window estimate has one reader proof.
