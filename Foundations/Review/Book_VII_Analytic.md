# Analytic inputs for the Legendre and short-window theorems

The closed finite counts in these chapters can be checked at a specified length. The limiting statements use the results below. Each entry gives the range over which its error is used. The bibliography identifies standard references for the named results.

## The prime number theorem

As $x\to\infty$, $\pi(x)\sim x/\log x$. Equivalently $\sum_{q\le x}\log q\sim x$ over primes. For fixed $0<a<b$ this gives $\pi(bx)-\pi(ax)\sim (b-a)x/\log x$. Partial summation gives $\sum_{x^a<q\le x^b}1/q\to\log(b/a)$. See Davenport and Montgomery–Vaughan.

In Chapter 20 these limits supply the product scale, the prime mesh and the limiting integrals in CH20.THM001, CH20.PROP001, CH20.COR001, CH20.THM002, CH20.PROP002, CH20.COR002, CH20.LEM004, CH20.THM005, CH20.PROP005 and CH20.COR005. They enter the sieve comparison in CH20.LEM006 and CH20.THM006, the area and boundary laws in CH20.LEM007 and CH20.THM007, and the final comparisons in CH20.PROP008 and CH20.COR008. In the triple calculation the logarithmic coordinates are first restricted away from zero. The excluded portion is bounded before the restriction is relaxed.

In Chapter 21 see CH21.PROP001, CH21.COR001, CH21.PROP002, CH21.COR004, CH21.COR005, CH21.LEM007, CH21.THM007, CH21.COR007, CH21.THM008, CH21.PROP008 and CH21.COR008. Arguments that locate primes by dividing a fixed interval first keep the mesh fixed as the cutoff grows. The assertions for sparse active primes specify their own density or mesh condition.

## A logarithmic remainder

For every fixed $B>0$, $\pi(x)=\operatorname{Li}(x)+O_B(x/(\log x)^B)$, with $\operatorname{Li}(x)=\int_2^x dt/\log t$ here. The classical zero-free region of de la Vallée Poussin gives this form. See Davenport.

CH20.THM004 uses the estimate for the row at $1<n/p\le(\log(2p))^A$ with $A$ fixed. CH20.COR004 matches it to the larger range. In CH20.LEM006 the uniform extension uses $H=\lfloor x\rfloor-p\ge p/(\log p)^A$ with $B>A+1$. The sum of both endpoint errors is then small relative to $H/\log p$. The fixed-exponent limits there already follow from the ordinary prime number theorem and Mertens' product.

## Mertens' product and reciprocal sums

For Euler's constant $\gamma$ there is a constant $B_1$ such that $\prod_{q\le x}(1-1/q)\sim e^{-\gamma}/\log x$ and $\sum_{q\le x}1/q=\log\log x+B_1+o(1)$. The second form follows by taking logarithms and using convergence of the contributions of powers of degree at least two. See Montgomery–Vaughan.

CH20.THM002, CH20.COR002, CH20.THM003 and CH20.COR003 use these estimates for supports, missing primes and mirrors. CH20.LEM006, CH20.THM006 and CH20.LEM007 use them for survival and reciprocal mass. The moving product is used only with a lower endpoint tending to infinity. In Chapter 21 see CH21.THM002, CH21.PROP002, CH21.LEM004, CH21.COR004, CH21.PROP005, CH21.COR005, CH21.LEM007 and CH21.PROP007. Bounds on a product over a sparse set of small primes must respect the actual factors.

## Prime number theorem in fixed progressions

For every fixed positive modulus $b$ and reduced class $v$, $\pi(x;b,v)\sim x/(\varphi(b)\log x)$. Here $\pi(x;b,v)$ counts primes up to $x$ congruent to $v$ modulo $b$. See Davenport.

CH20.THM008 invokes this form on subsequences with fixed rational denominator. CH20.PROP008 takes a limit at a fixed denominator before increasing it. The growing-denominator estimate in CH20.LEM008 is proved separately by a squared divisor sum. The fixed-modulus formula does not supply a uniform error for growing moduli.

## Siegel–Walfisz

For fixed $B,C>0$, uniformly for $1\le b\le(\log x)^B$ and $\gcd(b,v)=1$, $\pi(x;b,v)=\operatorname{Li}(x)/\varphi(b)+O_{B,C}(x/(\log x)^C)$. The implied constant may be ineffective. See Davenport, the Siegel–Walfisz theorem.

CH21.PROP007 uses $B=61$ and $C=140$ on blocks $(X,2X]$ for denominators at most $(\log X)^{60}$. Larger denominators use the short and long factor estimates proved there. CH21.COR007 inherits this qualification. The estimate alone supplies no numerical onset for the transition.

## Characteristic functions

Lévy's continuity theorem in fixed finite dimension states that pointwise convergence of characteristic functions to a function continuous at the origin and equal to one there implies convergence in distribution to the law with that characteristic function. See Billingsley, Probability and Measure.

CH20.COR002 applies the theorem in dimension two after controlling the small-prime tail. CH21.THM008 applies it to finite sets of evaluation times. The random placement in that theorem is a uniform translate over a complete period. A prescribed translation is a different experiment.

## The binomial transition

For $J_h$ binomial with parameters $h,1/2$, $\max_j\Pr(J_h=j)=O((h+1)^{-1/2})$ by Stirling's formula and $(2J_h-h)/\sqrt h$ converges in law to a standard normal random variable. See Feller, volume I, the de Moivre–Laplace limit.

CH21.LEM006 uses the first bound uniformly in the chosen expenditure depth. The continuous normal limit is used only when $h$ tends to infinity and the standardized threshold converges to a fixed real number. The finite two-sided estimate covers $h=0$ separately.

## Weak convergence of probability laws

Probability measures on a compact metric space are sequentially compact for weak convergence. For laws on the space of continuous functions on $[0,1]$ with the uniform norm, tightness follows from tightness at zero and a modulus of continuity tending to zero in probability uniformly along the sequence. Tightness together with convergence of all finite-dimensional laws to those of a continuous process implies weak convergence. A continuous real functional then converges in law, and uniform integrability of its values gives convergence of means. See Billingsley, Convergence of Probability Measures.

CH21.THM007 uses compactness for distributions on $[0,1]$. CH21.THM008 proves the requisite control of increments and tails for its random functions. The oscillation functional has Lipschitz constant two in the uniform norm. Its expectation requires the tail bound as well as convergence in distribution.

## Trigonometric approximation

The upper bound in CH20.LEM008 uses uniform approximation of a continuous periodic function $f$ by trigonometric polynomials. Here is the full argument. The Fejér kernel $K_m(t)=m^{-1}|\sum_{j=0}^{m-1}\exp(2\pi ijt)|^2$ is nonnegative, has integral one by orthogonality and is at most $1/(m\sin^2(\pi\delta))$ at distances at least $\delta$ from the integers, for $0<\delta<1/2$, by geometric summation. The convolution $f*K_m$ is a trigonometric polynomial. Its uniform error is at most the modulus of continuity of $f$ at $\delta$ plus $2\|f\|_\infty/(m\sin^2(\pi\delta))$. First choose $\delta$ small and then $m$ large. Adding this error to the polynomial gives the required majorant.

## Internally proved estimates

CH20.PROP004 develops the fixed-cutoff exponential sum bound using the earlier convolution and reciprocal phase estimates. CH21.COR003 and CH21.THM004 apply the pointwise Chinese Central Theorem to the relative list with its own normalization. CH21.LEM004 and CH21.PROP004 use the divisor estimates from CH20.LEM008. The translation-uniform conclusions in CH21.COR008 specify whether the reference is the whole product, the accessible coset or the moving row. The length and the reference law enter separately.

## Finite and limiting inputs in the taboo sieve

CH22.LEM001 through CH22.COR001 count translated intersections exactly. CH22.LEM002, CH22.THM002 and CH22.PROP002 use finite Fourier inversion and the prime cyclotomic polynomial. The latter is irreducible since shifting its variable by one gives Eisenstein's criterion at that prime. For CH22.COR002 the second moment tests are finite. Its Gaussian transition uses Lévy's continuity theorem above after bounding the sum of the Taylor remainders for the normalized independent scores. The family of candidates consists only of the specified dilates.

CH22.LEM003, CH22.PROP003 and the inverse formula in CH22.THM003 are finite identities. For the limiting profile CH22.THM003 uses the logarithmic product of CH20.COR002, the Chebyshev bound of CH05.PROP001, Mertens' product asymptotic and uniqueness of Laplace transforms of finite measures. For uniqueness, push the measures to $[0,1]$ by $x\mapsto e^{-x}$. Agreement at the nonnegative integers gives equal polynomial integrals. Uniform polynomial approximation gives equality on continuous functions, hence equality of measures. The proof compares with a multiple of the limiting distribution before fixing its normalization. This yields the uniform $O(1/\log p)$ error without assuming that rate for the product. The constant in (20a) uses Stirling's formula $\log(n!)=(n+1/2)\log n-n+\tfrac12\log(2\pi)+O(1/n)$.

CH22.LEM004 and CH22.THM004 separate the finite truncation cost from its limiting estimates. For the latter, Chebyshev's bound and Mertens' estimates control the products and tilted sums. The condition $\kappa=o(u)$ in the growing-cap result uses $u=\log L/\log p$. For a fixed tolerance below one, the factorial tail in (26) gives a separate choice of depth. Frozen coordinates must pass first. Conditioning in CH22.PROP004 and CH22.COR004 uses the density and length on the new progression.

## Two different experiments with survivors

CH22.LEM005 and CH22.THM005 apply the prime number theorem by partial summation for a bounded logarithmic range, then use Mertens' product for normalization. The identity theorem for holomorphic functions in CH22.PROP005 extends a transform first computed at positive real arguments. The factorial decay gives convergence on every compact set. In CH22.COR005 the averaging kernel is integrated against an absolutely integrable function. Fubini's theorem applies to the two finite frequency integrals and that function. The large-exponent estimate concerns the limiting function after the prime cutoff has gone to infinity.

CH22.THM006, CH22.PROP006 and CH22.COR006 concern a uniformly translated interval or conditioning on a surviving origin. Mertens' product gives its mean spacing. The finite deletion law in CH22.LEM006, the short sieve for potential origins and the variance in CH22.LEM003 control the approximation. The natural starting integer in CH22.THM005 is a specified point. A law under translations alone gives no error bound at that point.

## Worst errors and recovery

CH22.THM007 uses the prime number theorem, including partial summation in a band of large primes. CH22.COR007 uses the labelled estimate of CH21.PROP005 on shorter periods, Chebyshev's bound and the reciprocal sum of Mertens for its upper bound. Its last-failure formula at finite cutoff uses only differences of integer prefix sums. The inverse asymptotic for tolerance $e^{-t}$ uses $t/\log t=o(\log P/\log p)$ to keep the tested lengths below a full turn.

The spectral estimates of CH22.LEM008, CH22.THM008 and CH22.PROP008 use finite character sums. CH22.COR008 uses Bertrand's postulate for two finite prime intervals, the prime number theorem for a marginal estimate and uniqueness of transforms for its limiting law. Bertrand's postulate states that each integer $n\ge2$ has a prime strictly between $n$ and $2n$. The integer parts are taken before applying it.

## References

Harold Davenport, Multiplicative Number Theory, third edition, revised by Hugh L. Montgomery, Springer, 2000.

Hugh L. Montgomery and Robert C. Vaughan, Multiplicative Number Theory I. Classical Theory, Cambridge University Press, 2007.

Patrick Billingsley, Probability and Measure, third edition, Wiley, 1995.

Patrick Billingsley, Convergence of Probability Measures, second edition, Wiley, 1999.

William Feller, An Introduction to Probability Theory and Its Applications, volume I, third edition, Wiley, 1968.
