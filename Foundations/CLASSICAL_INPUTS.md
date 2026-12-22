# Classical inputs and their scope

Which estimate justifies passing from a finite count to a limit? A band of primes of fixed relative width, a shrinking band and a band confined to one residue class present three different questions. The entries below give the hypotheses at the point of use. They also locate arguments proved within the book that share a name with a classical method.

Throughout this index $q$ runs over primes, $\pi(x)$ counts those at most $x$, $\theta(x)=\sum_{q\le x}\log q$, and $\gamma$ is Euler’s constant. Logarithms are natural unless a base is shown. References to formulas give the chapter first.

## What the finite arguments already give

### Congruences and cylinders

By Bézout’s identity, $ax=b\bmod m$ has a solution exactly when $\gcd(a,m)$ divides $b$. The solutions then form one class modulo $m/\gcd(a,m)$. For pairwise coprime moduli the simultaneous class is unique modulo their product. Unique factorization separates the prime powers in CH02.LEM001. CH03.THM001 first checks compatibility on shared factors. CH09.COR001 combines ternary and quinary precision, while CH21.LEM001 counts positions on the coset a step actually reaches.

A finite cylinder specifies finitely many residues. Two probability laws agreeing on all cylinders coincide on their generated Borel sets by uniqueness on an intersection-stable generating family. Under the uniform law modulo $D$, a union of $k$ distinct cells has probability $k/D$. In the compact group extension CH16.THM005 assumes normalized regular Borel Haar measures on compact Hausdorff groups. A continuous surjective homomorphism sends one such law to the other because translations lift. The proof gives the uniqueness argument by integrating a continuous function of a product in both orders. Certainty about every continuation requires a separate argument, as CH27.THM017 illustrates.

The construction and the measure convention are given in CH01.LEM001.

### Finite orthogonality and the prime cyclotomic polynomial

On $\mathbb Z/D\mathbb Z$ the average of $\exp(2\pi i h x/D)$ is one for $D\mid h$ and zero otherwise by a geometric sum. Consequently, with Fourier coefficients defined by averages, the mean square equals the sum of squared coefficient moduli. CH10.PROP004, CH13.LEM002, CH15.LEM004, CH16.THM002 and CH17.THM001 use this finite identity. In CH06.PROP002 inversion first gives the mass of the legal event. A conditional probability requires positive mass.

For prime $q$ a rational polynomial of degree at most $q-1$ vanishing at a primitive $q$th root is a multiple of $1+X+\cdots+X^{q-1}$. Indeed the shift by one is monic with all lower coefficients divisible by $q$ and constant term $q$. A nontrivial monic factorization over the integers would reduce to two positive powers of $X$ modulo $q$, forcing $q^2$ to divide the constant. Gauss’s lemma transfers this to rational factors. CH22.LEM002, CH22.THM002 and CH22.PROP002 apply the resulting equal-coefficient test to a single prime coordinate.

For the normalization see CH01.LEM003. For the irreducibility argument see the review of Book VII, Finite and limiting inputs in the taboo sieve.

### Powers in a finite field

For $q$ prime and $u$ nonzero modulo $q$, multiplication by $u$ permutes the nonzero residues. Cancelling their product gives $u^{q-1}=1$. The order of $u$ therefore divides $q-1$. See CH23.THM025, CH23.THM026 and CH25.PROP018. In a finite field of characteristic $q$, the map $z\mapsto z^q$ preserves sums by the binomial theorem and products by multiplication. Injectivity makes it a permutation. Its fixed points are exactly the prime field since $X^q-X$ has at most $q$ roots. In a quadratic extension this determines whether the two distinct roots of a quadratic are fixed separately or interchanged. Repeated roots and exceptional characteristics require the separate cases in the recurrence argument.

See CH04.LEM002 for the sign convention and CH25.LEM025 and CH25.LEM026 for the recurrence calculations.

### Elementary estimates for the number of primes

For sufficiently large $y$ one has $\theta(y)\asymp y$ and $\pi(y)\asymp y/\log y$ with absolute positive comparison constants. These bounds suffice to discard short initial segments in CH05.THM002 and to control the crude prime sums in CH22.THM003, CH22.THM004 and CH22.COR007. A leading constant in a prime count requires a sharper result.

The binomial proof is in CH05.PROP001, formula 5.(5).

### Bertrand’s postulate

Every integer $n\ge2$ admits a prime $n<q<2n$. Take integer parts before applying the assertion when a cutoff is real.

For completeness let $P(x)$ denote the product of primes at most $x$. Induction gives $P(x)\le4^x$. An even integer above two adds no prime, and the primes $m+1<q\le2m+1$ divide $\binom{2m+1}{m}\le 2^{2m}$ by the two equal central terms. Multiplication by $P(m+1)$ proves the odd step. The initial cases are immediate.

Suppose $n\ge512$ and there is no such prime. In $\binom{2n}{n}$ each power of a prime contributes at most one to its exponent by the factorial floor formula. The total factor for each $q\le\sqrt{2n}$ is therefore at most $2n$. Larger primes occur at most once and those in $(2n/3,n]$ cancel. Hence

$$
 \frac{4^n}{2n+1}\le\binom{2n}{n}\le(2n)^{\sqrt{2n}}4^{2n/3}.
$$

This would give $\log(4)/3\le\log(2n+1)/n+\sqrt{2/n}\log(2n)$. Both terms decrease from $512$ onwards, and at $512$ the inequality fails since $1025\cdot1024^{32}<2^{331}<4^{512/3}$. For smaller $n$ take the first prime above $n$ in the list $2,3,5,7,13,23,43,83,163,317,631$. Trial division verifies the list and each term after the first is less than twice its predecessor.

The finite interval applications are CH22.COR008, CH23.LEM007, CH25.PROP017, CH25.THM018 and CH26.LEM007.

### The pointwise Chinese Central Theorem

Let $n$ be a positive integer tending to infinity and $X=\sqrt n$. In either prime list $q<X$ or $q\le X$, let $B$ be any consecutive band and $I$ any half-open angular interval. The bound proved in the book is

$$
 \left|\#\{q\in B:\{n/q\}\in I\}-|B||I|\right|
 \ll \pi(X)X^{-7/82}\log^{175/82}(2X).
$$

The scale is the full prime count. Dividing by a small band’s own size may lose all precision. CH05.LEM001 gives the extra zero at a prime square. CH05.LEM002 proves the finite discrepancy estimate of Erdős–Turán type. CH05.LEM003 supplies the derivative tests, CH05.LEM004 derives the convolution identity of Vaughan type, and CH05.LEM005 and CH05.LEM006 control the resulting sums. This proves a bound for each input integer without sampling the integer.

For the path, spin, window and predictive versions see CH12.THM006, CH18.COR003, CH21.COR003, CH21.THM004 and CH23.THM010. CH20.PROP004 treats a different cutoff explicitly.

The proof is CH05.THM002, formula 5.(19). CH05.PROP002 compares the earlier calculation.

## Prime counts, products and residue classes

### The prime number theorem

As $x\to\infty$ one has $\pi(x)\sim x/\log x$ and equivalently $\theta(x)\sim x$. Thus $\log(p\#)\sim p$. For fixed $0<a<b$, subtraction and partial summation respectively give

$$
 \pi(bx)-\pi(ax)\sim (b-a)x/\log x,\qquad
 \sum_{x^a<q\le x^b}\frac1q\longrightarrow\log(b/a).
$$

At the critical cutoff $Q=n^{1/d}$ for a fixed positive integer $d$, the empirical law of $q/Q$ for $q\le Q$ tends to uniform measure on $(0,1]$. On $[\varepsilon,1]$ the map $u\mapsto\{u^{-d}\}$ has only finitely many jumps. The discarded mass tends to $\varepsilon$. Letting $\varepsilon$ decrease to zero gives the mass of $[s,t)$ in CH05.PROP003 as

$$
 \sum_{j\ge1}\left((j+s)^{-1/d}-(j+t)^{-1/d}\right).
$$

CH05.PROP001 uses the stronger estimate only for the leading asymptotic. For the changing prime mesh see CH20.THM001, CH20.COR002, CH20.LEM007, CH20.THM007 and CH21.THM007. Where logarithmic coordinates approach zero the omitted part is bounded separately. Where primes are chosen in successive fixed bands the limit in the prime cutoff precedes refinement of the partition.

Further uses include the survivor profile in CH22.THM005, repeated readings in CH23.THM007, CH23.COR007 and CH23.COR008, the limits in CH24.PROP002 and CH24.THM003, and the changes of scale in CH25.THM017, CH25.THM024, CH26.LEM001, CH26.THM019, CH27.THM016 and CH27.COR012. A restriction to an arbitrary active subset of primes needs its own density or mesh condition.

Harold Davenport, Multiplicative Number Theory, third edition, revised by Hugh L. Montgomery, Springer, 2000. Hugh L. Montgomery and Robert C. Vaughan, Multiplicative Number Theory I. Classical Theory, Cambridge University Press, 2007.

### A logarithmic remainder from the zero-free region

Write $\operatorname{Li}(x)=\int_2^x dt/\log t$. For every fixed $B>0$,

$$
 \pi(x)=\operatorname{Li}(x)+O_B\left(x/(\log x)^B\right).
$$

CH20.THM004 uses this when $1<n/p\le(\log(2p))^A$ with $A$ fixed. CH20.COR004 joins that estimate to the larger range. In the short extension of CH20.LEM006 the length is $H=\lfloor x\rfloor-p\ge p/(\log p)^A$. At comparable endpoints the combined error divided by $H/\log p$ is $O_B((\log p)^{A+1-B})$. Choose $B>A+1$. The fixed-exponent limits there already follow from the ordinary prime number theorem and Mertens’ product. For weighted sums obtained by partial summation see CH26.LEM009, formula 26.(94).

Harold Davenport, Multiplicative Number Theory, third edition, revised by Hugh L. Montgomery, Springer, 2000. The form used here follows from the classical zero-free region of de la Vallée Poussin.

### Mertens’ product and reciprocal sums

For a real constant $B_1$ one has

$$
 \prod_{q\le x}(1-1/q)\sim\frac{e^{-\gamma}}{\log x},
 \qquad
 \sum_{q\le x}\frac1q=\log\log x+B_1+o(1).
$$

Taking logarithms of the product gives the second assertion because $\sum_q\sum_{k\ge2}1/(kq^k)$ converges. Taking a quotient gives $\prod_{y<q\le x}(1-1/q)\sim\log y/\log x$ when $y\to\infty$ and $x\ge y$. With a bounded lower endpoint retain its exact factors. For a selected subset one must also account for the omitted primes.

CH20.THM002, CH20.COR002, CH20.THM003 and CH20.COR003 use these estimates for supports and missing primes. For survival, moving products and reciprocal mass see CH20.LEM006, CH20.THM006, CH20.LEM007, CH21.THM002, CH21.LEM004, CH21.PROP005 and CH21.PROP007. CH22.THM003 obtains its quantitative error by comparing normalized laws before taking the product limit. The equivalence alone supplies no such rate.

For translated intervals see CH22.THM006, CH22.PROP006 and CH22.COR006. For uses beyond the sieve chapter see CH23.THM029, CH24.THM003, CH25.THM001, CH25.LEM010, CH25.THM011, CH26.THM006, CH26.COR003, CH26.THM009, CH27.COR006 and CH27.THM011.

Hugh L. Montgomery and Robert C. Vaughan, Multiplicative Number Theory I. Classical Theory, Cambridge University Press, 2007.

### Fixed progressions and Dirichlet’s theorem

For each fixed integer $b\ge1$ and residue $v$ with $\gcd(b,v)=1$, the number of primes $q\le x$ with $q\equiv v\bmod b$ satisfies

$$
 \pi(x;b,v)\sim\frac{x}{\varphi(b)\log x}.
$$

CH20.THM008 takes subsequences with fixed rational denominator. CH20.PROP008 lets the cutoff tend to infinity before increasing that denominator. The growing-denominator bound in CH20.LEM008 comes from a squared divisor sum proved there. Dirichlet’s infinitude conclusion alone suffices in CH25.PROP011 since $271129$ is coprime to $11184810$. The finite cover for each individual coefficient is checked separately.

Harold Davenport, Multiplicative Number Theory, third edition, revised by Hugh L. Montgomery, Springer, 2000.

### Siegel–Walfisz for moduli bounded by powers of the logarithm

Fix $B,C>0$. Uniformly for $1\le b\le(\log x)^B$ and $\gcd(b,v)=1$,

$$
 \pi(x;b,v)=\frac{\operatorname{Li}(x)}{\varphi(b)}
 +O_{B,C}\left(\frac{x}{(\log x)^C}\right).
$$

The implied constant can be ineffective. CH21.PROP007 takes $B=61$ and $C=140$ on $(X,2X]$ for $b\le(\log X)^{60}$ in 21.(54). Larger denominators require the factor estimates there. CH21.COR007 inherits this limitation on the numerical onset.

In CH25.THM020 fix $0<\delta<1$. For $\exp(X^\delta)\le u<v$ and $b\le100X^2$, put $B=3/\delta$ and $C=1+6/\delta$. Partial summation gives

$$
 \sum_{\substack{u<q\le v\\q\equiv a\bmod b}}\frac1q
 =\frac{\log\log v-\log\log u}{\varphi(b)}+O_\delta(X^{-5})
 \qquad(\gcd(a,b)=1).
$$

The integral of the remainder is bounded by a constant times $(\log u)^{1-C}$, uniformly in the upper endpoint. This is the use in 25.(206).

CH25.THM025 takes $x_j=2^{(\varphi(j)+1)/e_j}$ with $e_j$ equal to one or two. Since $\varphi(j)\ge\sqrt{j/2}$, eventually $8j\le(\log x_j)^3$. On $(x_j,x_j(1+1/j)]$ the error with $C=10$ is $O(x_j/j^5)$ against a main term at least a constant times $x_j/j^3$. Thus a fresh prime in the class $1\bmod 8j$ is available at each sufficiently large index.

Harold Davenport, Multiplicative Number Theory, third edition, revised by Hugh L. Montgomery, Springer, 2000. See the Siegel–Walfisz theorem.

### The Dedekind zeta input for a polynomial

Let $f$ be an integral polynomial irreducible over $\mathbb Q$, of degree $d$ and leading coefficient $a$. For a root $\alpha$, put $\beta=a\alpha$ and $K=\mathbb Q(\beta)$. CH25.PROP009 uses that $\mathcal O_K$ is a full integral lattice, that at most $d$ prime ideals lie over each $q$ with norms $q^j$ for $j\ge1$, and that

$$
 \zeta_K(1+s)=\prod_{\mathfrak p}
 (1-(N\mathfrak p)^{-1-s})^{-1}\sim c_K/s
 \quad(s\downarrow0),\qquad c_K>0.
$$

Here $\mathfrak p$ runs over nonzero prime ideals. Away from the primes dividing $a[\mathcal O_K:\mathbb Z[\beta]]$, ideals of norm $q$ correspond to distinct roots modulo $q$. The terms of total degree at least two in the logarithm have a convergent majorant. Thus for the number $\nu_q$ of distinct roots the stated input gives $\sum_q\nu_q q^{-1-s}=\log(1/s)+B_f+o(1)$. CH25.LEM010 passes to a sharp cutoff for uniformly bounded integers $0\le\nu_q<q$ satisfying that asymptotic. The single taboo and $n^2+1$ have separate proofs in CH25.PROP007.

CH25.PROP009 states the number field hypotheses immediately before (64), which is the deduction from them. For background on integral bases, prime ideals and the pole of the Dedekind zeta function, see Jürgen Neukirch, Algebraic Number Theory, Chapters I and VII.

## Probability and passage to the limit

### Moment estimates and exceptional events

For $Y\ge0$ and $t>0$, integrating $Y\ge t\mathbf1_{\{Y\ge t\}}$ gives $\Pr(Y\ge t)\le\mathbb E Y/t$. Applying this to a squared centred variable gives Chebyshev’s inequality for finite variance. See CH07.THM006, CH11.COR003, CH14.PROP008, CH15.COR003, CH20.COR001, CH24.COR004, CH25.THM002 and CH26.LEM009.

For events $A_j$ on one probability space the probability of any occurrence from index $m$ onwards is at most $\sum_{j\ge m}\Pr(A_j)$. Summability therefore excludes infinitely many occurrences almost surely without any independence assumption. The distinction between one address and separate experiments at successive heights matters in CH25.THM018 and CH25.THM024.

Patrick Billingsley, Probability and Measure, third edition, Wiley, 1995.

### Stirling’s formula and the binomial transition

As $n\to\infty$ through integers,

$$
 \log(n!)=(n+1/2)\log n-n+\tfrac12\log(2\pi)+O(1/n).
$$

The constant enters 22.(20a) in CH22.THM003. For CH08.PROP002 an $O(1)$ remainder after the first two terms suffices and follows there by integration on successive unit intervals.

For $J_h$ binomial with parameters $h,1/2$, the maximum atom is $O((h+1)^{-1/2})$. The standardized variable $(2J_h-h)/\sqrt h$ converges in law to a standard normal as $h\to\infty$. CH21.LEM006 uses the atom bound uniformly in $h$, handles zero separately and takes the Gaussian limit for thresholds with a finite standardized limit. See also the direct transition argument in CH07.PROP003.

William Feller, An Introduction to Probability Theory and Its Applications, volume I, third edition, Wiley, 1968. See the de Moivre–Laplace limit.

### Lévy’s continuity theorem

In each fixed finite dimension, if characteristic functions converge pointwise to a function continuous at the origin and equal to one there, that function is a characteristic function and the probability laws converge weakly to its law.

CH20.COR002 controls the small-prime tail before applying the result in dimension two. CH21.THM008 fixes finitely many evaluation times and samples a uniform translate over a complete period. CH22.COR002 sums the Taylor remainders for normalized independent scores before taking the limit. The smoothing arguments in CH23.THM011 and CH23.THM014 supply their own estimates for the experiments considered there.

Patrick Billingsley, Probability and Measure, third edition, Wiley, 1995.

### Weak compactness and continuous processes

Probability laws on a compact metric space are sequentially compact for weak convergence. CH21.THM007 uses this on $[0,1]$. For random elements $X_n$ of $C[0,1]$ in the uniform norm, tightness follows from tightness at zero and, for every $\varepsilon>0$,

$$
 \lim_{\delta\downarrow0}\limsup_{n\to\infty}
 \Pr\left(\sup_{|s-t|\le\delta}|X_n(s)-X_n(t)|>\varepsilon\right)=0.
$$

With tightness, convergence of every finite collection of values to those of a continuous process gives weak convergence of the processes. CH21.THM008 proves the increment bounds. Taking maximum minus minimum changes the answer by at most twice the uniform distance, so this functional converges in law. Convergence of its mean uses the separate tail estimate for uniform integrability.

Patrick Billingsley, Convergence of Probability Measures, second edition, Wiley, 1999.

### Uniqueness of transforms and approximation

For finite measures on $[0,\infty)$ equality of Laplace transforms at all nonnegative integers implies equality of the measures. Under $x\mapsto e^{-x}$ it gives equality of polynomial integrals on $[0,1]$. For a continuous $g$ the Bernstein polynomial is the expectation of $g(J/n)$ for $J$ binomial with parameters $n,t$. Outside $|J/n-t|<\delta$ the probability is at most $1/(4n\delta^2)$. Uniform continuity now proves uniform approximation, hence equality of continuous integrals and of measures. See CH22.THM003 and CH22.COR008. In CH23.LEM009 the finite mixing law follows by conditioning on the hidden row under the specified independent column permutations.

For continuous periodic functions CH20.LEM008 uses uniform trigonometric approximation. The Fejér kernel $m^{-1}|\sum_{j=0}^{m-1}e^{2\pi ijt}|^2$ has integral one and is bounded by $1/(m\sin^2(\pi\delta))$ at distances at least $\delta$ from the integers, for $0<\delta<1/2$. Convolution therefore converges uniformly by the same separation into near and far parts.

For the transform and approximation proofs see the review of Book VII, Trigonometric approximation and Finite and limiting inputs in the taboo sieve. See also CH23.LEM009.

### Interchanging limits, sums and integrals

Nonnegative sums may be integrated termwise by monotone convergence. For signed quantities absolute integrability suffices for Fubini’s theorem. Pointwise convergence almost everywhere with one integrable bound permits passage of the limit under the integral. For nonnegative functions Fatou’s lemma only bounds the integral of the lower limit by the lower limit of the integrals. See CH11.PROP007, CH12.LEM003, CH16.THM005, CH17.LEM004, CH20.PROP001 and CH20.THM008 for distinctions between these operations. The lower bound on mean mass in CH19.THM004 uses Jensen’s inequality for the convex function $z\mapsto z^{-s}$ on $z>0$ with $s>0$.

In CH22.PROP005 factorial decay ensures that the centred integral converges locally uniformly in the complex parameter. The apparent singularity at zero is removable. The identity theorem extends the equality on the positive real axis since the two holomorphic functions agree on a set with an accumulation point inside their common connected domain. CH22.COR005 interchanges the absolutely integrable centred term and two bounded frequency integrals.

Patrick Billingsley, Probability and Measure, third edition, Wiley, 1995. For the complex continuation see the argument in CH22.PROP005.

## Records, the signed prime product and conditional statements

### Robin’s criterion

The Riemann hypothesis is equivalent to the strict inequality

$$
 \frac{\sigma(n)}n<e^\gamma\log\log n\quad\text{for every integer }n>5040.
$$

We use the Riemann hypothesis as an external theorem. Levent Alpöge describes the proof he and Claude developed and formalized in Lean in his announcement of 20 November 2026. In their joint statement “Lean verification of the Riemann Hypothesis” on 21 November 2026, the Lean FRO and the Mathlib Initiative confirmed compilation, an exact match to Mathlib’s statement and independent verification of the proof. Robin’s implication from RH therefore gives the strict inequality above. The converse remains useful when assessing independent arguments.

Here $\sigma(n)$ is the sum of positive divisors. CH26.LEM001 writes the natural logarithm of the right side divided by the left side as $\gamma-F(n)$. Zero fails the test. CH26.THM001 proves the reduction to records with the exceptional boundary included. CH26.THM016 carries the sign to a minimum on a fixed support, using CH26.LEM017 for the small supports. CH27.THM008 and CH27.COR013 express the same ratio in terms of an odd-prime waiting probability, restoring the factor for two.

G. Robin, Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann, Journal de Mathématiques Pures et Appliquées 63 (1984), 187–213. See also A. Akbary and Z. Friggstad, Superabundant Numbers and the Riemann Hypothesis, Theorems 2–3.

### Ordering the exponents of a superabundant integer

A strict record for $\sigma(n)/n$ has weakly decreasing exponents in increasing prime order, including zeros after the last prime. Indeed, if $q<r$ have exponents $a<b$, swapping them decreases the integer and increases the quotient. The ratio $(1+x+\cdots+x^b)/(1+x+\cdots+x^a)$ increases for $x>0$ since in the derivative numerator the surviving terms have coefficients $i-j>0$ with $a<i\le b$ and $0\le j\le a$. Evaluate at $1/q>1/r$. See CH26.PROP001.

L. Alaoglu and P. Erdős, On highly composite and similar numbers, Transactions of the American Mathematical Society 56 (1944), 448–469, Theorem 1.

### Nicolas’ estimates on opposite hypotheses

Write $\beta=2+\gamma-\log(4\pi)$ and set

$$
 c_{\rm N}(n)=\left(\frac n{\varphi(n)}-e^\gamma\log\log n\right)\sqrt{\log n},
 \qquad
 f_{\rm N}(x)=e^\gamma\log\theta(x)\prod_{q\le x}(1-1/q).
$$

Under the Riemann hypothesis $\limsup_n c_{\rm N}(n)=e^\gamma(2+\beta)$. The positivity $c_{\rm N}(p\#)>0$ under the same hypothesis is used in CH26.COR013. If the hypothesis fails, some $0<b<1/2$ gives $\log f_{\rm N}(x)=\Omega_\pm(x^{-b})$. This means that on two sequences tending to infinity the logarithm is respectively above a positive constant times $x^{-b}$ and below its negative.

CH26.LEM019 restricts the upper limit to primorials by comparing the available distinct prime factors. For the oscillation the expression is constant between consecutive primes. Formula 26.(240) gives $E_p=-\log f_{\rm N}(p)$, so the two signs are reversed. CH26.THM019 uses the resulting alternatives.

J.-L. Nicolas, Small values of the Euler function and the Riemann hypothesis, Acta Arithmetica 155 (2012), 311–321, Theorem 1.1, (1.4) and (1.7), the oscillation result (1.10), and Lemma 3.1.

### The zero sum under the Riemann hypothesis

Assume the Riemann hypothesis. For the distinct positive ordinates $\eta$ of nontrivial zeta zeros with multiplicities $m_\eta$ write

$$
 b_\eta=\frac{2m_\eta}{1/4+\eta^2},\qquad
 \sum_{\eta>0} b_\eta=\beta,\qquad
 W(u)=\sum_{\eta>0}b_\eta\cos(\eta u).
$$

Summability of the positive coefficients gives absolute uniform convergence. In the notation of CH26.LEM020 the estimate for $x\ge10^9$ is

$$
 \frac{0.055}{\log x}\le
 2+W(\log x)+\sqrt{x}\log x\,\log f_{\rm N}(x)
 \le\frac{2.062}{\log x}.
$$

The argument of $W$ is the logarithm of the prime scale. The expansion in 26.(259) and its use in CH26.THM021 retain the hypothesis. For the converse in CH26.COR014 one needs the failure alternative in CH26.LEM019.

J.-L. Nicolas, Small values of the Euler function and the Riemann hypothesis, Acta Arithmetica 155 (2012), 311–321, (1.3), (1.18)–(1.19) and Proposition 2.1, (2.16).

### The fixed prime-tuple prediction

For a fixed admissible pattern $\mathcal H$ of $k$ distinct offsets the Hardy–Littlewood prediction is $N_{\mathcal H}(x)\sim\mathfrak S_{\mathcal H}x/(\log x)^k$. Admissibility means that the offsets miss a residue modulo every prime. The count concerns positive starts up to $x$ for which all specified entries are prime. Interior positions are unrestricted. CH25.COR004 proves equivalence with two normalized counts at the specified origin. The prediction remains conjectural in general. Averaging over translations cannot establish the value at that origin.

The precise equivalence and its status are stated in CH25.COR004, formula 25.(130).
