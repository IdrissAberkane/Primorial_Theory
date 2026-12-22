# The signed cost of a complete Legendre window

A [demon choosing the weights](#WIDE.THM002) can lower the exponential rate by using only the bottom row. Now give every integer exactly the same weight.

Draw one integer uniformly from $p<n\le p^2$. Read all $k=\pi(p)$ primes through $p$ in random order. For each prime $q$ report a yes if the least residue of $n$ modulo $q$ is in the first half of the circle, meaning $2[n]_q<q$. The resulting word is exchangeable. A count of $h$ yeses now occurs with probability equal to a whole number of rows divided by $p^2-p$.

The [upper part of the window](#FTR.THM003) gives a narrow band of counts. The lower rows could have cancelled its contribution to a signed test. Their probabilities come in discrete steps, however. This forces another conclusion. If the signed cost were exponentially below its largest scale, a short linear recurrence would hold **exactly** across the centre of the histogram. Such a recurrence leaves too little room for a high peak.

![How a short recurrence limits the height of the central count, with the full window at 37.](../Figures/precision.svg)

## PREC.THM001 · Integer multiplicities prevent cancellation

Write $P_h=n_h/N$ for the count probabilities of a length-$k$ exchangeable binary law. Suppose $n_h$ are nonnegative integers, $N=\sum n_h>0$, and $N\le k^A$ for a fixed $A>0$. Let $L$ be its Bernstein coefficient functional and $\tau=\|L\|_k$ as in the [signed representation formula](#FTR.LEM001). Suppose that for some $d_k=o(k/\log k)$,

$$
 \liminf_{k\to\infty}
 \sum_{|h-k/2|\le d_k} P_h > 0.
$$

Then $\log\tau=k\log 2-o(k)$.

In fact for every $0<\epsilon<\log 2$ there is $\gamma>0$ depending only on $\epsilon$ such that

$$
 \tau\le e^{(\log 2-\epsilon)k}
 \quad\Longrightarrow\quad
 \max_{|h-k/2|\le\gamma k} P_h
 \ll_{\epsilon,A}\frac{\log k}{k}.
$$

This stronger local assertion implies the criterion by summing over the narrow band and using the upper bound $\tau\le\max_h C_{k,h}=O(2^k)$ from the [one-row formula](#FTR.THM001), where $C_{k,h}=\binom{2k}{2h}/\binom{k}{h}$. We prove it in four steps.

### Step 1. Find an integer polynomial that is small away from one arc

For any fixed $0<\delta<\pi$ there is a nonzero polynomial $R$ with integer coefficients, nonzero constant term and some $\beta>0$ such that

$$
 |R(-v e^{-i\theta})|\le 3/4
 \quad(\delta\le|\theta|\le\pi,\quad |v-1|\le\beta,\quad v>0).
$$

**Proof.** On the unit circle the indicated arc has $z+z^{-1}\in[a,b]=[-2\cos\delta,2]$. Put $c=(b-a)/4<1$ and $u=(a+b)/2$. The monic degree-$j$ polynomials

$$
 p_0=1,\qquad p_j(x)=2c^j T_j\big((x-u)/(2c)\big)\quad(j\ge1)
$$

have sup norm at most $2c^j$ on this interval. In the coefficient space of degree at most $s$, take the box of sums $\sum_{j=0}^s y_j p_j$ with $|y_j|\le 1/(8(s+1)c^j)$. Its sup norm is at most $1/4$. The monomial coefficient volume is

$$
 [4(s+1)]^{-(s+1)}c^{-s(s+1)/2},
$$

since the change of basis is triangular with diagonal one. For sufficiently large fixed $s$ this volume exceeds one. Cutting the box into its parts in integer translates of the unit cube and translating them back to that cube gives overlap of positive volume. Two distinct points therefore differ by an integer vector. Their difference is a nonzero integer polynomial $Q$ of sup norm at most $1/2$ on the interval. With $r=\deg Q$, take $R(z)=z^r Q(z+z^{-1})$. The constant and leading coefficients equal the leading coefficient of $Q$. By compactness the bound extends to the indicated radial neighbourhood with $3/4$ in place of $1/2$. $\square$

### Step 2. A small signed norm removes an arc of high frequencies

Fix $0<\epsilon<\log 2$ and assume $\tau\le e^{(\log 2-\epsilon)k}$. For an integer $h$ in a small fixed band $|h-k/2|\le 2\gamma k$, put

$$
 x=h/k,\qquad \rho=x/(1-x),\qquad
 v_\ell=C_{k,\ell}\rho^\ell,\qquad
 G_h(\theta)=\sum_{\ell=0}^k n_\ell(-1)^\ell v_\ell e^{i\ell\theta}.
$$

The weights peak at $\ell=h$ since

$$
 \frac{v_{\ell+1}}{v_\ell}=\rho\,\frac{2k-2\ell-1}{2\ell+1}
$$

is decreasing, above one at $\ell=h-1$ and below one at $\ell=h$. In particular $|G_h|\le Nv_h$ everywhere. We claim the stronger estimate

$$
 |G_h(\theta)|\le Nv_h e^{-c_0 k}
 \qquad(|\theta|\le\delta)
$$

for fixed small $\gamma,\delta,c_0>0$ depending only on $\epsilon$ and all sufficiently large $k$.

To see this take $z=\rho e^{i\theta}$, $\sqrt z=\sqrt\rho\, e^{i\theta/2}$ and use the even part of the expansion

$$
 F_z(t)=\frac{(\sqrt{1-t}+i\sqrt z\sqrt t)^{2k}
                  +(\sqrt{1-t}-i\sqrt z\sqrt t)^{2k}}{2}.
$$

It is a polynomial of degree at most $k$. Its Bernstein coefficients are $(-1)^\ell C_{k,\ell}z^\ell$, hence $G_h=N L(F_z)$. A real functional of norm $\tau$ also satisfies $|L(F_z)|\le\tau\sup_{[0,1]}|F_z|$ by rotating the output to the real axis and taking real parts. Each square of a modulus inside the powers is at most

$$
 1-t+\rho t+2\sqrt{\rho t(1-t)}\,|\sin(\theta/2)|
 \le\max(1,\rho)+\sqrt\rho\,|\sin(\theta/2)|.
$$

Stirling's inequalities applied to the ratio of binomial coefficients give $v_h\asymp (1-x)^{-k}$ uniformly on $1/3\le x\le2/3$. Thus the ratio $|G_h|/(N v_h)$ is bounded by an absolute constant times the $k$th power of

$$
 e^{\log 2-\epsilon}
 \big[\max(x,1-x)+\sqrt{x(1-x)}\,|\sin(\theta/2)|\big].
$$

At $x=1/2,\theta=0$ the expression equals $e^{-\epsilon}<1$. Continuity gives the claimed estimate uniformly for a sufficiently small fixed band and arc. Choose $\gamma<1/24$ as well.

### Step 3. Integer precision forces a linear recurrence on the central band

Use Step 1 at the $\delta$ from Step 2. With a fixed $B>0$ chosen below let

$$
 m=\lceil B\log k\rceil,\qquad
 R(z)^m=\sum_{j=0}^{D} a_j z^j.
$$

The degree $D=m\deg R$ is $O_{\epsilon,A}(\log k)$, both end coefficients are nonzero, and $\sum_j|a_j|\le\|R\|_1^m=k^{O_{\epsilon,A}(1)}$, where $\|R\|_1$ is the sum of absolute coefficients. We will prove the exact relation

$$
 \boxed{\quad\sum_{j=0}^{D} a_j n_{h+j}=0
 \quad\text{for all } |h-k/2|\le2\gamma k.\quad}
$$

For all large $k$ these indices lie between zero and $k$. Extract the coefficients from $G_h$ and use the multiplier

$$
 Q_h(\theta)=\sum_{j=0}^{D}a_j(-e^{-i\theta})^j \frac{v_h}{v_{h+j}} .
$$

Then

$$
 \sum_{j=0}^{D} a_j n_{h+j}
 =\frac{(-1)^h}{2\pi v_h}
 \int_{-\pi}^{\pi} G_h(\theta)e^{-ih\theta}Q_h(\theta)\,d\theta.
$$

The quotients $v_h/v_{h+j}$ are $O(1)$ uniformly. Taking logs of the adjacent ratio in Step 2 gives $O((j+1)^2/k)$ for the log of this quotient. This gives a polynomial bound on $Q_h$ that suffices on $|\theta|\le\delta$.

On the rest of the circle one needs to preserve the cancellation of $R^m$ despite those quotients. The beta integral does so exactly. For $0\le i\le k$ put

$$
 B_i=\int_0^1 t^{i-1/2}(1-t)^{k-i-1/2}\,dt .
$$

Then $B_{i+1}/B_i=(2i+1)/(2k-2i-1)$ by integrating the derivative of $t^{i+1/2}(1-t)^{k-i-1/2}$ for $i<k$. For $T$ of density $t^{h-1/2}(1-t)^{k-h-1/2}/B_h$, let $V=T/(\rho(1-T))$. Thus

$$
 \mathbb E V^j=\rho^{-j} B_{h+j}/B_h=v_h/v_{h+j},
 \qquad
 Q_h(\theta)=\mathbb E R(-V e^{-i\theta})^m.
$$

For all $0\le j\le D$,

$$
 \mathbb E[V^j\mathbf1_{\{|V-1|>\beta\}}]\ll e^{-c_1 k}
$$

with $c_1>0$ independent of $h,j,k$. Indeed weighting by $V^j$ multiplies the mass by $v_h/v_{h+j}=O(1)$ and replaces the beta index by $h+j$. The event $|V-1|>\beta$ requires $T$ a fixed positive distance from $x=h/k$ by continuity on the compact central band. Since $j/k=o(1)$, it also requires a fixed distance from $y=(h+j)/k$. In the beta integral with that index write the integrand as

$$
 \frac{\exp(k[y\log t+(1-y)\log(1-t)])}{\sqrt{t(1-t)}} .
$$

The bracketed function has its maximum at $y$, with second derivative at most $-1$. The excluded region is therefore down by a fixed exponential factor. The remaining factor $1/\sqrt{t(1-t)}$ has finite integral, and integrating on $|t-y|\le1/k$ gives a lower bound for $B_{h+j}$ of order at least $1/k$ times the maximum exponential, since $y$ stays in $[1/3,2/3]$. This proves the tail estimate with a reduced constant in the exponent.

On $|V-1|\le\beta$ the arc estimate of Step 1 gives $(3/4)^m$. On its complement expand the polynomial and apply the weighted tail estimate term by term. Consequently

$$
 |Q_h(\theta)|\le (3/4)^m+O\left(e^{-c_1 k}\sum_j|a_j|\right)
 \quad\text{for }\delta\le|\theta|\le\pi.
$$

Insert the two bounds in the coefficient integral. For $B>(A+1)/\log(4/3)$ its absolute value is at most

$$
 N\left[(3/4)^m+
 O\left((e^{-c_0 k}+e^{-c_1 k})\sum_j|a_j|\right)\right]=o(1).
$$

The left side of the recurrence is an integer. It vanishes identically for large $k$. This is where bounded denominator size matters. $\square$

### Step 4. A recurrence of short order forbids a high central atom

Take $|h-k/2|\le\gamma k$ and $s=\lfloor\gamma k\rfloor$. Form the $s$ by $s$ matrix $U_{ij}=n_{h+i-j}$ for $0\le i,j<s$. For each $0\le i<s-D$ the linear combination of rows $i,\ldots,i+D$ with coefficients $a_0,\ldots,a_D$ vanishes by Step 3. Indeed $|h+i-j-k/2|\le2\gamma k$ for every column $j$. Since $a_D\ne0$, its first $D$ rows span all its rows. Each row has nonnegative entries summing to at most $N$, so every eigenvalue has modulus at most $N$ by using a maximal coordinate of an eigenvector. The number of nonzero eigenvalues with algebraic multiplicity is at most the rank. Taking the trace yields

$$
 s n_h=\operatorname{tr} U\le DN,\qquad
 P_h\le D/s\ll_{\epsilon,A}\log k/k .
$$

This proves the local assertion and hence the criterion. $\square$

## PREC.COR001 · The uniform Legendre law

Take a uniformly chosen integer $p<n\le p^2$ and all $k=\pi(p)$ prime axes through $p$, with $X_q(n)=\mathbf1_{\{2[n]_q<q\}}$. Shuffle the names uniformly. The histogram denominator $p^2-p$ is at most $k^3$ eventually by the [prime count estimate](#CH05.PROP001). Applying [the fixed-list estimate](#CH20.PROP004), equation (29), with $T=n/p$, the angular error on the upper half $p^2/2\le n\le p^2$ is

$$
 O\big(p^{-7/82}\log^{175/82}(2p)+p^{-1/2}\log^{7/2}(2p)\big)
 =o(1/\log k).
$$

Adding the prime two changes the frequency by at most $1/k$. For instance, take the band of half-width $k/(\log k)^2$, which eventually contains all these upper rows. Thus at least a fixed positive fraction of the probability lies in a count band of width $o(k/\log k)$ about $k/2$. The argument leaves all the remaining rows unrestricted. The complete uniform pooled law therefore has $\log\tau_k=k\log 2-o(k)$.

**Why keep the denominator?** An iid fair word has a binomial count of variance $k/4$. Chebyshev’s inequality puts probability tending to one within $k^{3/4}$ of $k/2$. Yet the single parameter $1/2$ gives $\tau_k=1$. Its exact count probabilities require denominator $2^k$. For [arbitrary weights](#WIDE.THM002) in the arithmetic experiment the angular range of all rows gives a different lower bound.

## PREC.EX001 · All 1,332 rows at thirty-seven

For $p=37$ the twelve primes give counts from zero through twelve. Counting the rows from 38 through 1369 gives

$$
 (n_0,\ldots,n_{12})=(0,0,7,40,106,205,311,270,228,104,49,10,2).
$$

For a concrete version of Step 1 on the right semicircle take

$$
 R(z)=(1-z)^2(1+z^2)(1-z+z^2)
      =1-3z+5z^2-6z^3+5z^4-3z^5+z^6.
$$

On this arc $u=z+z^{-1}-1$ lies in $[-1,1]$ and $z^{-3}R(z)=u(u^2-1)$. Differentiation gives $|R(z)|\le 2/\sqrt{27}<2/5$. For radial displacement at most $1/256$ the derivative is bounded by $72(257/256)^5<80$ by the coefficients. Hence $|R|<3/4$ there as well.

Applying the seven coefficients once, starting at $h=3$, gives

$$
 40-3(106)+5(205)-6(311)+5(270)-3(228)+104=-349.
$$

That recurrence fails. This illustrates the integer test. The proof chooses its own arc and power according to the proposed saving. Independently, the bounded test $T_{12}(2t-1)$ gives a numerical lower bound by the [alternating coefficients](#FTR.THM001),

$$
 \tau_{12}\ge \left|\frac{1}{1332}\sum_{h=0}^{12}(-1)^h n_h C_{12,h}\right|
 =\frac{414845}{3663}>113.
$$

The [reproducible calculation](#precision-certificate) includes every row. The conclusion concerns exchangeable half-turn votes. To price survival at the physical origin one must return to [the named twin tests](#FTR.PROP002).
