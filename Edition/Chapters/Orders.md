# Which prime gets the loss?

The integers and the origin stay fixed. Only the order of the later tests changes. A site with several possible causes of failure leaves once. It may also occur in many competing residue classes before leaving. How much does that second count cost?

We now change the initial cutoff $x$ of the [increasing experiment](#static). Here $\ell$ denotes the natural logarithm of $z$. For a large integer $z$ put $X=z^2$, $\ell=\log z$, $L=\log X$ and
$$
 I=\{v=6k:z<v-1<v+1\le X\},\qquad H=\#I,\qquad
 x=z^{13/50},\qquad Y=z^{3/10}.
$$
At a prime $q$ from 5 through $z$, an endpoint fails if it is zero modulo $q$. A pair fails if either endpoint fails. In the individual experiment its partner may continue alone. Test through $x$ in increasing order and call the surviving paired set $S$, of size $R$. Give $v\in S$ the labels
$$
 D(v)=\{q:x<q\le z,\ q\text{ prime},\ q\mid(v-1)(v+1)\}.
$$
Unspecified prime sums over the late list run from just above $x$ through $z$. Exactly $T$ sites have no label. Their endpoints are prime by the least-factor test. Each other site has fewer than $4/(13/50)$ labels, by the size of the product of its endpoints.

A permutation $\pi$ reads the late primes $x<q\le z$. The **actual rule** removes a site at its first label in that order. In a larger experiment an assignment $\sigma$ specifies one label per nonpermanent site and removes the site only there, even if an earlier test would have hit it. At each step let $r_q$ be the population just before the test, $d_q$ the number leaving, and $M_q$ the largest count in any one endpoint class modulo $q$ on this population. The two endpoints occupy different classes. Thus $M_q\ge d_q$, and under the actual rule $d_q$ is the count in class zero.

### ROTATE.LEM001 · Entry counts and the signed reading {#ROTATE.LEM001}

On $S$ write $U_q(a)$ for the set with an endpoint in class $a$ at $q$. Uniformly for late primes $p\ne q$ and all residues,
$$
 R\asymp X/\ell^2,\qquad
 \#U_q(a)\ll R/q,\qquad
 \#(U_q(a)\cap U_p(b))\ll
 \frac{X}{qp(1+\log(z/q)+\log(z/p))^2}.
$$
In particular the intersection is $O(R/(qp))$ if either prime is at most $z^{1-\delta}$ for fixed $\delta>0$. For $p>Y$ it is always $O(R/(qY))$. Indeed for $p\le\sqrt{Yz}$ use the first consequence, and above this cutoff $p/Y\gg\ell^2$.

For the actual rule define $F_q(a)$ and $E_q(a)$ to count endpoints in class $a$ on the current paired and individual populations, of sizes $r_q$ pairs and $N_q$ endpoints. Write
$$
 \chi_q=\max_a\left(\frac{F_q(a)}{r_q}-2\frac{E_q(a)}{N_q}\right),
 \qquad g(q)=H\log q/q .
$$
Begin charging just after the largest prime $w$ with $\prod_{5\le p\le w}p\le z$. Stop immediately **after** the first charged test leaving fewer than $g(q)$ pairs, including that test. Use the complete list if there is no such test. Write $\Xi_z$ for the sum of $\chi_q$ in increasing order and $Q$ for its last charged prime. There is no stop through $Y$ in increasing order. The cost through $x$ is $O(1)$. In any late order the difference between the stopped sum and the sum of $M_q/r_q$ over its charged late tests is $O(1)$.

**Proof.** The interval in $k$ has length $H\sim X/6$. By the prime number theorem $w\sim\log z$, so $w<x$ eventually. The [two-class prefix estimate](#PAIR.THM001) applies through $Y<H^{1/5}$, with empty menus at 2 and 3. Mertens' product gives a count comparable to $H/(\log u)^2$ through each $w\le u\le Y$. This exceeds $g(u)$ for large $z$ uniformly, since $w\to\infty$.

A specified endpoint gives one progression of step $q$ for each sign, two specified endpoints at most four progressions of step $pq$. On a progression of length $n$ keep just the early tests through $n^\epsilon$ with a fixed sufficiently small $\epsilon>0$. Every step is a unit at those primes and $n^\epsilon\le x$. The [short initial sieve](#CH25.LEM002) then gives $O(n/(1+\log n)^2)$ survivors, or $O(n/(1+\log n))$ for a single endpoint. Bounded lengths cost $O(1)$ and $X/(pq)\ge1$. This proves the claimed counts. All prime endpoints survive every individual test, so $N_q\gg X/\ell$ by the prime number theorem, with at most two endpoints lost at the boundary. Hence $0\le M_q/r_q-\chi_q\ll1/q$ on the actual late path. Late reciprocal prime mass is bounded.

For $w<q\le x$ use the same letters for the populations and phase counts before the test at $q$, and take $s=\log H/\log q$. At large $s$ the [relative sieve estimate](#CH22.THM004) gives relative error $O(s^{-2})$ for each whole mask through primes below $q$ and each restriction to a class at $q$, for pairs or either single endpoint. Indeed the restricted length is $H/q+O(1)$, with exponent $s-1+o(1)$, and the complete primorial through $q$ may include the empty axes $2,3,q$ in the progression parameter. If an interval exceeds that period, count complete periods exactly. For a remaining piece shorter than the square root of the interval length the trivial error is negligible even relative to the sieve density. Otherwise its exponent is still $\gg s$. These estimates are uniform by the sequence formulation of the relative bound. Rounding $H/q$ also costs $o(s^{-2})$ relatively. Consequently the two fractions in $\chi_q$, including the factor two, both equal $(2/q)(1+O(s^{-2}))$. Summing $O((\log q)^2/(q\log^2 H))$ costs $O(1)$ by partial summation. On the bounded-$s$ range through $x$ the paired count is $\gg H/\ell^2$. Keeping a small fixed power of $H$ among the earlier tests gives $M_q/r_q\ll1/q$ there, whose sum is bounded. $\square$

### ROTATE.PROP001 · A loss charged exactly once {#ROTATE.PROP001}

For a floor $B=R/b$ with $1\le b\le 2x$ set $t=\max(T,B)/R$. Continue the late list to its end, even after a population becomes empty. Define
$$
 \Psi_{\pi,\sigma}=\sum_q\frac{M_q}{\max(r_q,B)},\qquad
 G_{\pi,\sigma}=\sum_q\frac{M_q-d_q}{\max(r_q,B)},\qquad
 \mathcal L=\int_T^R\frac{du}{\max(u,B)}
       =\log(1/t)+(1-T/B)_+ .
$$
Here $u_+=\max(u,0)$. For every order and assignment,
$$
 0\le \mathcal L+G_{\pi,\sigma}-\Psi_{\pi,\sigma}\ll (xt)^{-1}.
$$
Let $\uparrow$ denote increasing order under the actual rule, suppressing the assignment. Then
$$
 \min(\Xi_z,\log b)=\min(\Psi_\uparrow,\log b)+O(1).
$$

**Proof.** The departure intervals $[r_q-d_q,r_q]$ partition $[T,R]$ up to endpoints and empty steps. The right-endpoint rectangles underestimate the integral by at most $\max_q d_q$ times the variation $1/(Rt)-1/R$ of its integrand. Apply [the entry bound](#ROTATE.LEM001).

In increasing order there is no crossing through $Y$, and afterwards $g(q)\le g(Y)=o(R/x)$. If $T\ge B$ neither convention intervenes. If $T<B$ both sums include the first test leaving fewer than $B$ pairs, and all denominators up to that test are unchanged. The rectangle bound there gives at least $\log b-O(1)$ in departures. The signed reading differs by a bounded amount through that point and all its further terms are nonnegative by averaging over the classes. This proves the comparison. $\square$

### ROTATE.LEM002 · A progression estimate for the factored arm {#ROTATE.LEM002}

We need a distribution estimate for products only on rectangles. Let $\alpha$ indicate primes in an interval in $[U/2,U]$ and let $|\beta_m|\le1$ be supported on $[V/2,V]$. Suppose $UV\asymp X$ and $\min(U,V)\ge X^\epsilon$ for fixed $\epsilon>0$. For fixed $\delta>0$ and every $A>0$,
$$
 \sum_{d\le X^{1/2-\delta}}
 \max_{\gcd(a,d)=1}
 \left|\sum_{qm\equiv a\bmod d}\alpha_q\beta_m
 -\frac1{\varphi(d)}\sum_{\gcd(qm,d)=1}\alpha_q\beta_m\right|
 \ll_{\epsilon,\delta,A} X L^{-A}.
$$
Here and below the implicit constants may depend on fixed support comparisons.

**Proof.** Character orthogonality leaves only nonprincipal characters. Group by primitive conductor $r>1$ and write $d=rk$. Their two sums use primitive characters modulo $r$, with both sequences restricted to integers coprime to $k$. The factor $1/\varphi(rk)$ is at most $1/(\varphi(r)\varphi(k))$. Also $\sum_{k\le X}1/\varphi(k)\ll L$ by expanding $k/\varphi(k)=\sum_{j\mid k}\mu(j)^2/\varphi(j)$ and summing the resulting convergent Euler product after harmonic summation.

For $r\le L^C$ the prime character sum is $\ll_D U L^{-D}$ for any fixed $D$ by [Siegel–Walfisz in Chapter 21](#CH21.PROP007), applied at the two endpoints and summed over the reduced classes with increased saving. Coprimality with $k$ removes $O_\epsilon(1)$ primes. Bounding the other factor trivially gives $O_D(X L^{C+1-D})$ for this range.

For the remaining conductors use
$$
 \sum_{J<r\le2J}\frac r{\varphi(r)}
 \sum_{\chi\bmod r}^{*}\left|\sum_{n\le N}a_n\chi(n)\right|^2
 \ll (N+J^2)\sum_{n\le N}|a_n|^2 ,
$$
where the star denotes primitive characters. Indeed, expand a primitive character into additive waves at the reduced fractions of denominator $r$ using its Gauss sum. The Fourier sum on units vanishes at nonunit frequencies by primitivity, since multiplication by a unit fixing that frequency can change the character. Such a unit exists because otherwise the character would factor through the smaller denominator. On unit frequencies the magnitudes agree by substitution and equal $\sqrt r$ by Parseval. Orthogonality after extending the nonnegative square sum to all characters therefore bounds the left side by the sum of the additive squares at these fractions. They are separated by at least $1/(4J^2)$. Averaging a trigonometric square over disjoint intervals of this length and adding its integrated absolute derivative bounds this sum by $(4J^2+4\pi N)\sum |a_n|^2$, by Cauchy–Schwarz and Parseval.

For fixed $k$ apply this inequality to both restricted sequences and use Cauchy–Schwarz. The contribution for $J<r\le2J$, apart from $1/\varphi(k)$, is
$$
 \ll \frac{\sqrt{UV(U+J^2)(V+J^2)}}J
 \ll X/J+\sqrt{XU}+\sqrt{XV}+J\sqrt X .
$$
The last three terms save a fixed power. Sum over $O(L)$ conductor bands and over $k$, taking $C>A+3$ and then $D>A+C+2$. $\square$

### ROTATE.THM001 · A supply of sites with only one possible late prime {#ROTATE.THM001}

Write $C_2=\prod_{p>2}(1-1/(p-1)^2)$, $W=C_2X/L^2$. For $1/8\le a\le3/20$ let $S_{\le1}(a)$ count centres passing through $X^a$ with at most one distinct label above $X^a$ through $z$. Choose
$$
 (1-a)/3\le u\le1/3,\qquad
 f_u(t)=\frac{\log((1-u-t)/u)}{t(1-t)} .
$$
Then
$$
 \liminf_{z\to\infty}\frac{S_{\le1}(a)}{W}
 \ \ge\
 2\log\frac{(1/2-a)(1/2-u)}{au}
 -2\int_a^u f_u(t)\,dt
 -\frac43\int_u^{1-2u} f_u(t)\,dt .
$$
The right side exceeds $0.15$ at $(a,u)=(0.13,0.30)$ and $0.018$ at $(0.15,0.285)$. In particular, if $h_p$ counts sites of $S$ with $D(v)=\{p\}$, then
$$
 T+\sum_{p>Y} h_p\ge R/20000
$$
for all sufficiently large $z$. The assertion permits $T=0$.

**Classical inputs.** We use the Bombieri–Vinogradov theorem for primes with any fixed power margin below level $1/2$. In the fixed interval for $p$ below, the sum over $d\le X^{1/2-\delta}$ of the maximum reduced-class error from the prime count divided by $\varphi(d)$ is $O_{A,\delta}(X L^{-A})$ for every $A>0$. We also use the dimension-one linear sieve in the following form. For a nonnegative sequence of mass $M$ with odd squarefree divisibility densities $1/\varphi(d)$, sieve through $X^b$ at level $X^\lambda$. With $s=\lambda/b$, the upper main bound for $1<s\le3$ is
$$
 (1+o(1))M\prod_{3\le p\le X^b}\left(1-\frac1{p-1}\right)
 \frac{2e^\gamma}{s}.
$$
The lower bound for $2<s\le4$ has the additional factor $\log(s-1)$. Products are over primes. By Mertens' theorem this product is asymptotic to $2C_2 e^{-\gamma}/(bL)$. The constants $\lambda,b$ stay fixed while $X$ tends to infinity.

**Justification of the inputs in this range.** The [one-endpoint proof](#STOP.THM006) supplies the required estimates with the following adjustments.

1. For the prime interval use a smooth cutoff equal to one except in strips of width $L^{-B}$ in $p/X$ at the endpoints, zero off the interval, and divide by $\log p$ on its support. In the proof with weight $\log p$, this leaves weight one on the interior. Take $B>A+4$. At modulus $d$ the difference in a fixed class is $O(XL^{-B}/d+1)$ by counting integers. Its mean over reduced classes is bounded by the same quantity. For the smooth part compare each class with the common main term, then with the mean, costing at most a factor two. All primes in the interval exceed the moduli. The smoothing proof works unchanged on a fixed compact subinterval of $(0,\infty)$ instead of $(1,2)$. The suprema of the cutoff and its first two derivatives are $O(L^{2B+2})$ in the scaled variable. Both partial summation and the integral of the absolute Fourier transform in the logarithmic variable thus cost at most an extra $O(L^{2B+2})$. Use the proof with error exponent $A+2B+5$ before paying this cost. The simple divisor-weight splitting there also gives any fixed divisor power.
2. The same polynomial construction with budget $X^\lambda$ works for both signs throughout $1\le s\le4$. Indeed the proof controls both errors on a larger compact interval. Its upper profile equals two up to three, so the delay identity gives lower profile $2\log(s-1)$ through four. For each fixed approximation tolerance, the absolute error is bounded by a fixed power of $L$ times the sum of absolute residue errors weighted by $\tau(d)^2$. Apply the progression estimates with increased savings before sending the tolerance to zero. On the marked sequence below, $\tau(d)\le\tau(qd)$, and the extra harmonic sum with this weight costs only a fixed power of $L$.
3. For the products on rectangles the estimate in [ROTATE.LEM002](#ROTATE.LEM002) also allows this weight. The error on a modulus $d$ is at most $O(XL/d)$, since each integer product in this application has at most three representations and $1/\varphi(d)\ll L/d$. The same divisor split applies. Replacing the coprime mass by the full mass still saves a power after weighting, using $\sum_{j\mid d,\,d\le X}\tau(d)^2/\varphi(d)\ll L^{O(1)}/(j-1)$ for prime $j$. This follows by writing $d=jm$ and using $\tau(jm)\le2\tau(m)$.

**Proof.** Count $p$ prime in $(X/2+2,X-2]$ with $n=p+2$ free of primes through $X^a$. Dropping nonsquarefree $n$ costs $O(X\sum_{j>X^a}j^{-2})=o(W)$. For squarefree $n$, start with weight one and subtract one half for every prime factor $\le X^u$. If $n$ has four or more factors then at least two are in this band, since $a+3u\ge1$. A product of three factors with just one in the band still needs a subtraction of one half. A product of three with none in the band needs a subtraction of one. After these corrections the weight is bounded above by the indicator of at most two factors.

The starting lower bound, in units of $W$, is $4\log((1/2-a)/a)$ by the lower linear sieve at level exponent tending up to $1/2$, using $M\sim X/(2L)$ and the progression $p\equiv-2\bmod d$. For the first subtraction split $a<\log_X q\le u$ into fixed fine intervals $(v,w']$. For the band, sieve the sequence of $p+2$ with a marked divisor $q$ at level exponent $1/2-w'-\delta$, testing through $X^a$. The divisor $qd$ uniquely identifies $q$ as its only prime above $X^a$. Hence the remainders cost at most the prime distribution error over the full level $X^{1/2-\delta}$, plus the same error times $O(L)$ for replacing the expected mass of the band by its actual count. The latter follows from $\sum_{d\le X}1/\varphi(d)\ll L$. The upper linear sieve applies since $1<(1/2-w'-\delta)/a\le3$ for small enough $\delta$. Using reciprocal prime summation for $1/(q-1)$, then shrinking the mesh and the margin, gives an upper bound **including** the half weight of
$$
 \int_a^u\frac{dt}{t(1/2-t)}
 =2\log\frac{u(1/2-a)}{a(1/2-u)} .
$$

**Switching the prime condition.** Write $n=qrs$ with primes $r\le s$ both above $X^u$. For $X^a<q\le X^u$ each desired triple has one representation, charged one half. For $X^u<q\le X^{1-2u}$ each all-large squarefree triple has three representations, charged one third each. This second charge allows the initial band to end before $X^{1/3}$.

For either band $t_0<\log_X q\le t_1$ count the products with $n-2$ prime. For fixed $0<\epsilon<1/10$ enlarge $X/2<n\le X$ by covering it with disjoint rectangles in $q$ and $m=rs$ of consecutive endpoint ratio $1+\epsilon$, retaining just those meeting the product range. Intersect the axes with their specified prime and two-factor sets. There are $O_\epsilon(L^2)$ rectangles. Each retained product lies between $c_-X$ and $c_+X$, where $c_-=1/(2(1+\epsilon)^2)$ and $c_+=(1+\epsilon)^2$. Both axis scales are bounded below by a fixed power of $X$. The $m$ indicator is at most one by unique factorization.

Apply [the rectangle estimate](#ROTATE.LEM002) at residue 2 for odd moduli. Replacing the coprime mass in the principal term by the full mass costs $O(X^{1-a}L)$ in total, since each prime factor $j>X^a$ contributes $\sum_{j\mid d,\,d\le X}1/\varphi(d)\ll L/(j-1)$ and each product has at most three representations. Take the saving in the rectangle estimate larger than needed for the sum over rectangles. Sieve $n-2$ through $X^{1/5}$ at level exponent tending up to $1/2$. After letting the level exponent increase to $1/2$, the upper multiplier including the product has leading term $8C_2/L$.

The enlarged population is at most
$$
 (c_+-c_-)\frac{X}{L}
 \left(\int_{t_0}^{t_1}\frac{dt}{t}
 \int_u^{(1-t)/2}\frac{dv}{v(1-t-v)}+o(1)\right).
$$
Indeed $r\le\sqrt{c_+X/q}$. For given $q,r$, count prime $s$ between $c_- X/(qr)$ and $c_+ X/(qr)$, dropping $s\ge r$ for this upper estimate. The prime number theorem applies uniformly since the endpoint scales grow at least as a fixed power of $X$. Reciprocal prime summation on the other axes gives the integral. The moving boundary differs by $O_\epsilon(1/L)$ in logarithmic coordinates and can be enclosed in arbitrarily thin fixed strips. The inner integral is $\log((1-u-t)/u)/(1-t)$. Let $\epsilon$ decrease to zero. In units of $W$ the switched count before weighting is therefore at most $4\int_{t_0}^{t_1} f_u(t)\,dt$ in the limit. The two weights give the stated coefficients. The case $u=1/3$ has no all-large triples.

For $n=rs>X/2$ with both primes at most $z$, both exceed $z/2$. Given $r$, the primes $s$ and $rs-2$ require avoidance of two distinct classes at each prime from 5 through a sufficiently small fixed power of $z$. The [upper interval estimate](#CH25.LEM002) gives $O(z/\ell^2)$ choices per $r$, hence $O(z^2/\ell^3)=o(W)$ altogether. Every other retained $n$ has at most one late prime. The endpoints $p,p+2$ avoid 2 and 3, so $v=p+1$ is a valid centre. This is an injection for one orientation alone.

For the numerical bounds, $f_u$ decreases on its integration ranges since the numerator decreases to zero while $t(1-t)$ increases. Upper sums with 4096 equal intervals on each range suffice. Bound $\log r$ for $r\ge1$ by summing $2\sum_{j=0}^{19}v^{2j+1}/(2j+1)$ with $v=(r-1)/(r+1)$ and adding at most $2v^{41}/(41(1-v^2))$ for the upper endpoint. Finally the [prefix bound](#PAIR.THM001) and Mertens give
$$
 R\le (1.393+o(1))H\frac{12C_2e^{-2\gamma}}{(\log x)^2}<180W .
$$
The count $S_{\le1}(3/20)$ is exactly $T+\sum_{p>Y}h_p$. This proves the assertion. $\square$

### ROTATE.THM002 · Most orders and the endpoint floor {#ROTATE.THM002}

Take the floor and notation of [ROTATE.PROP001](#ROTATE.PROP001). For the uniform distribution on the finite set of late orders there are absolute positive constants $K,\kappa$ such that
$$
 \Pr_\pi\{\sup_\sigma G_{\pi,\sigma}>K\}
 \le \exp\big(-\kappa\min(x\sqrt t,Yt)\big).
$$
The assignment may depend on the entire permutation. In fact the estimate holds even for the **sum of the separate stepwise suprema** of the terms of $G$. Furthermore
$$
 \begin{aligned}
 \mathbb E_\pi\sup_\sigma(\mathcal L+G_{\pi,\sigma}-\Psi_{\pi,\sigma})
     &\ll \frac1{xt\ell},\\
 \mathbb E_\pi\Psi_\pi&=\mathcal L+O(1),\qquad
 \mathbb E_\pi\sup_\sigma\Psi_{\pi,\sigma}=\mathcal L+O(1).
 \end{aligned}
$$
In particular at $b=x$ the expected rectangle error still tends to zero, and the exceptional fraction is at most $\exp(-\kappa' z^{1/25})$. The probability space randomizes neither an integer nor a residue.

**Which assignments may vary?** Both this proof and the cyclic construction below work for any nonempty family of assignments with numbers $h_p$ of sites guaranteed to leave at $p>Y$ in every member, provided
$$
 T+\sum_{p>Y}h_p\ge\eta R
$$
for fixed $\eta>0$. The numbers $h_p$ must be fixed **before** the order is chosen. The assignment itself may still be selected afterwards. Constants may then depend on $\eta$. For all assignments use [ROTATE.THM001](#ROTATE.THM001). For a **single assignment fixed in advance** use its own departure counts. All sites passing through $Y$ must be permanent or assigned above $Y$, and their number is $\gg R$ by [PAIR.THM001](#PAIR.THM001). This version requires no switched estimate. The first-hit rule as a function of the permutation is generally not a single fixed assignment.

**Proof.** Give the primes independent uniform priorities $s_p$ in $(0,1)$, reading largest first. For independent variables in $[0,m]$ with sum $Z$ of mean $\mu$, we shall use
$$
 \Pr(Z\ge2\mu+h)\le e^{-h/m},\qquad
 \Pr(Z\le\mu/4)\le e^{-\mu/(4m)}\quad(h>0).
$$
These follow by exponential Markov bounds and the linear estimates $e^v\le1+2v$, $e^{-v}\le1-v/2$ on $[0,1]$.

**A denominator for every assignment.** If $T\ge\eta R/2$ the floor or permanent population gives $\max(r_q,B)\gg R(t+s_q)$ deterministically. Otherwise, conditional on $s_q=s\ge t$, the unread forced exits at $p>Y$, $p\ne q$, give a sum of independent variables $h_p\mathbf1_{s_p<s}$ of total mean $\gg sR$. Each term is $O(R/Y)$ by [the entry counts](#ROTATE.LEM001), so omitting $q$ is harmless. Below $t$ the floor or permanent population suffices. Thus, except on a set of probability $O(z\exp(-cYt))$,
$$
 \max(r_q,B)\gg R(t+s_q)
$$
at every step for every assignment.

**Later exits.** Fix a phase at $q$. At most $d_q$ of its sites leave now. A nonpermanent site staying longer has some label still unread. For $p\ne q$ let $H_{pqa}$ count sites of $U_q(a)$ with label $p$. For $p>Y$ the summands in $\sum_{p>Y,\,p\ne q}H_{pqa}\mathbf1_{s_p<s_q}$ are $O(R/(qY))$. Their conditional mean in total is $O(s_q R/q)$ because the number of labels per site is bounded. The upper tail estimate with $h=Rt/q$ bounds this sum by $O(R(t+s_q)/q)$ simultaneously over all primes and phases outside probability $O(z^2\exp(-cYt))$. Its normalized contributions sum to $O(1)$.

For $p\le Y$ the stronger bound $H_{pqa}\ll R/(pq)$ holds. Introduce
$$
 Z_*=\sum_{x<q\le z}\frac1{q\sqrt{t+s_q}} .
$$
Its mean is bounded by $2\sum 1/q=O(1)$, and each summand is at most $1/(x\sqrt t)$. Thus $Z_*=O(1)$ except with probability $\exp(-c x\sqrt t)$. On this event the total normalized cost of smaller later labels is bounded by a constant times
$$
 \sum_{q}\sum_{\substack{x<p\le Y\\s_p<s_q}}\frac1{qp(t+s_q)}
 \ \le\ \frac{Z_*^2}{2}.
$$
Indeed $t+s_q$ is the larger of the two priority denominators. Each unordered pair occurs at most once. This estimate avoids requiring every small prime to have a well-populated suffix at the floor scale.

**Permanent sites.** Write $V_q$ for their largest class and $\alpha=T/R$. For any group of primes with reciprocal sum $m$ whose two-prime intersections are $O(R/(pq))$, the sum $V$ of the $V_q$ satisfies
$$
 V^2\le T(V+CRm^2),\qquad V\le T+C'\sqrt{TR}\,m .
$$
Choose one maximizing phase per prime and apply Cauchy–Schwarz to the degrees on the permanent set, counting the diagonal separately.

For $q\le Y$ group by $2^jt\le t+s_q<2^{j+1}t$, $j\ge0$. Each group has $m\le Z_*\sqrt{2^{j+1}t}$. The normalized contribution is $O(2^{-j}+2^{-j/2})$ since $\alpha\le t$. This accounts for all the smaller primes.

For larger primes we first show, when $\alpha>0$,
$$
 \sum_{q>Y}V_q\ll R\sqrt\alpha\,(1+\log(1/\alpha)).
$$
Group by $U\le 1+\log(z/q)<2U$ with $U=1,2,4,\ldots$. Reciprocal prime mass in the group is $O(U/\ell)$ by the upper prime count on unit logarithmic intervals. Thus $V\ll RU/\ell$ by the entry bound. The ordered off-diagonal intersection sum is $O(X(U/\ell)^2/U^2)=O(R)$ by the full two-prime estimate. Squaring degrees now gives $V^2\le T(V+O(R))$, so $V\ll R\sqrt\alpha$ as well. Sum the smaller bound, splitting at $U=\ell\sqrt\alpha$. If this is below one, the number of groups is already $O(1+\log(1/\alpha))$.

Consequently $\sum_{q>Y}V_q/(R(t+s_q))$ has mean $O(\sqrt\alpha(1+\log(1/\alpha))^2)=O(1)$ by integrating each denominator. It vanishes when $T=0$. Each summand is an independent function of its priority bounded by $C/(Yt)$. Apply the upper tail bound with $h=1$. The preceding estimates are simultaneous and pointwise in the assignment at each step. The polynomial factors in the failure bounds are absorbed because $t\ge1/(2x)$. This proves the claimed probability.

**The error in the loss.** On the denominator event the contribution of the interval of width $d_q$ to the rectangle error is at most
$$
 \frac{d_q^2}{\max(r_q,B)\max(r_q-d_q,B)}
 \ll \frac1{q^2(t+s_q)^2}.
$$
Indeed $d_q\ll R/q\ll B$, so the two denominators are comparable. The bound is uniform before taking the supremum. Integrating $(t+s_q)^{-2}$ gives at most $1/t$, and $\sum_{q>x}q^{-2}\ll1/(x\log x)$ by partial summation over primes. On the exceptional set use the deterministic rectangle bound. Finally $\Psi_{\pi,\sigma}\le\sum_q\max_a\#U_q(a)/B=O(b)$ controls the exceptional contribution to either mean. $\square$

### ROTATE.THM003 · An integer cut without a denominator floor {#ROTATE.THM003}

Keep the prefix through $x$ in increasing order. Choose one prime $y>Y$ and read the late list in two increasing runs, first $(y,z]$, then $(x,y]$. There is an explicit choice with
$$
 z^{3/10+\delta}\le y\le z^{1-\delta}
$$
for some fixed $\delta>0$ such that, simultaneously for every assignment,
$$
 \sum_q\frac{M_q-d_q}{r_q}=O(1),\qquad
 \sum_q\frac{M_q}{r_q}=\log\frac{R}{T+R/y}+O(1).
$$
Both sums here continue to the end of the list. Every denominator before a test is positive. The estimates hold for a set of cuts with reciprocal prime mass bounded below away from zero. For the actual rule, let $\Xi_z^{\mathrm{cyc}}(y)$ use the signed reading with the original threshold at each prime in the new order. For these cuts,
$$
 \Xi_z^{\mathrm{cyc}}(y)=\log\frac R{T+g(y)}+O(1).
$$

**Selecting the cut.** Use the forced counts of [ROTATE.THM002](#ROTATE.THM002) above $Y$. Put $h=\sum_{p>Y}h_p$, $a_p=\lceil R/p\rceil$ and $A=\sum_{p>Y}a_p$, always summing only through $z$. Then $a_p\asymp R/p$, $A\asymp R$, $\max a_p=o(A)$ and $h_p\ll a_p$. For the full family take $\eta=1/20000$.

If $h<\eta R/2$, then $T\ge\eta R/2$. Choose the first prime where the cumulative $a_p$ reaches half $A$, or any prime with cumulative value between $A/4$ and $3A/4$. The reciprocal masses on both sides are bounded below. All the sums are bounded directly by [ROTATE.LEM001](#ROTATE.LEM001), and the signed experiment never stops early.

Otherwise set
$$
 C(u)=2A\sum_{Y<p\le u} h_p-h\sum_{Y<p\le u}a_p .
$$
Choose the **first** $y$ with $2C(y)\ge Ah$. This is an upper record because $C(Y)=0$ and $C(z)=Ah$. Its overshoot is $o(Ah)$. More generally take any strict upper record with $Ah/4\le C(y)\le3Ah/4$. There are $\gg R$ forced exits on each side, since both $C(y)$ and $C(z)-C(y)$ are at least $Ah/4$. For every $Y<q\le y$,
$$
 \sum_{q\le p\le y}h_p\ge\frac{h}{2A}\sum_{q\le p\le y}a_p .
$$
This compares the record with the value just before $q$. The running maximum gains $\gg Ah$ in the indicated band, losing at most $o(Ah)$ at its boundaries, and each increase is at most $2A h_p$. Thus the record primes in the band themselves have reciprocal mass $\gg1$. The lower bounds on both sides of each cut give the asserted separation of exponents by Mertens' estimate. All comparisons in the selection rule can be made with integers for rational $\eta$.

**Bounding the excess.** In the first run and then through $Y$ the remaining population is $\gg R$, since the forced sites with primes in $(Y,y]$ remain. This portion costs $O(\sum 1/q)=O(1)$. Later, write $\tau=T/R$ and $s_q=\sum_{q\le p\le y}1/p$. The record inequality gives $r_q\gg R(\tau+s_q)$. A site contributing to the maximizing phase either leaves now, is permanent, or has a later label $p\in(q,y]$. By the separated exponent of $y$ the intersection estimate gives
$$
 M_q-d_q\le V_q+C R s_q/q .
$$
The last terms have bounded normalized sum. If $\tau>0$, group by $2^j\tau\le\tau+s_q<2^{j+1}\tau$, $j\ge0$. The reciprocal mass of each group is at most $2^{j+1}\tau$ by nesting. The permanent degree bound in [ROTATE.THM002](#ROTATE.THM002) gives a normalized contribution $O(2^{-j}+\sqrt\tau)$ per group, bounded in total over $O(1+\log(1/\tau))$ groups. If $\tau=0$ this term is absent.

**Removing the floor.** Let $a=R/y$. The suffix inequality with $q=y$ gives $h_y\gg a$, so all pre-test populations are $\gg a$. For second-run primes up to $y/2$ the suffix includes $(y/2,y]$, giving population $\gg R/\ell$ by the prime number theorem and the record inequality. Above $y/2$ the $j$th prime from the end has population $\gg ja$ and $d_q\ll a$. Consequently
$$
 \sum_q(d_q/r_q)^2\ll \ell^2\sum_{q>x}q^{-2}+\sum_{j\ge1}j^{-2}=O(1).
$$
The ratios $d_q/(r_q+a)$ are uniformly bounded away from one. Before the final interval $(y/2,y]$ use $d_q/r_q=o(1)$. Within it use $d_q\le r_q$ and $d_q\ll a$. The logarithmic decrements of $r_q+a$ therefore sum to $\sum d_q/(r_q+a)+O(1)$. Replacing these fractions by $d_q/r_q$ costs at most a constant times
$$
 \sum_q\frac{a d_q}{(r_q+a)^2}
 \le\sum_q\left(\frac a{r_q-d_q+a}-\frac a{r_q+a}\right)\le1 .
$$
The shifted logarithms sum to $\log((R+a)/(T+a))$, which differs from $\log(R/(T+a))$ by $\log(1+1/y)$. This proves the complete-list formulas. They also hold for the fixed-assignment version with its forced counts.

**Restoring the actual stop.** Use the actual rule and the full-family forced counts. All late populations **after** tests through the end of the first run and through $y/2$ in the second are $\gg R/\ell$, larger than $g(x)$. This covers the jump when returning to the smaller primes. A crossing later leaves a population comparable to $g(y)$, since $g(q)\asymp g(y)$ in this range, the preceding test did not cross, and $d_q\ll R/q=o(g(q))$. Then $T=O(g(y))$. Without a crossing the final population $T$ is at least $g(y)$. Thus the last charged population after deletion is comparable to $T+g(y)$. On the charged path all $d_q/r_q=o(1)$, and the square sum is bounded as above. Sum the logarithmic decrements, add the bounded excess and apply [the signed comparison](#ROTATE.LEM001). $\square$

### ROTATE.COR001 · The cost left in increasing order {#ROTATE.COR001}

On the actual increasing path put
$$
 G^{\mathrm{inc}}=\sum_{x<q\le Q}\frac{M_q-d_q}{r_q}.
$$
For the cuts of [ROTATE.THM003](#ROTATE.THM003) using the full family,
$$
 \Xi_z=\Xi_z^{\mathrm{cyc}}(y)
       +\log\frac{T+g(y)}{T+g(Q)}
       +G^{\mathrm{inc}}+O(1).
$$
Both corrections are nonnegative. Under a last twin pair the first two displayed terms become $\log y-3\log\ell+O(1)$ and $\log(Q/y)+O(1)$ respectively.

**Proof.** The increasing path cannot cross through $y$. Either $T\gg R$ or the forced sites above $y$ give the same lower bound up to this point. At a crossing $d_q\ll R/q=o(g(q))$, so the population after the last charged test is comparable to $T+g(Q)$ as before. On the charged late path $r_q\ge g(q)$, whence $d_q/r_q\ll\ell^{-3}$. Their sum is bounded by the total log decrement $O(\ell)$, so their square sum is $o(1)$. Apply [ROTATE.LEM001](#ROTATE.LEM001) to get $\Xi_z=\log(R/(T+g(Q)))+G^{\mathrm{inc}}+O(1)$ and subtract. Since $Q\ge y$ the threshold correction is nonnegative. Under extinction $T=0$ eventually. Use $R\asymp H/\ell^2$ and $\log Q\asymp\log y\asymp\ell$. $\square$

For the quarter question take $b=\lceil z^{1/4}\rceil$. If there is a last pair, **every** complete floored comparison $\Psi_{\pi,\sigma}$ eventually costs at least $\log b+1-o(1)$ by [ROTATE.PROP001](#ROTATE.PROP001). The floor sets this scale. On the increasing path, let $\Delta_z=\Psi_\uparrow-\mathbb E_\pi\Psi_\pi$ with the actual rule in both terms. The capped comparison and [ROTATE.THM002](#ROTATE.THM002) give
$$
 \liminf\frac{\Xi_z}{\log z}<\frac14
 \quad\Longleftrightarrow\quad
 \liminf\frac{\mathcal L+\Delta_z}{\log z}<\frac14.
$$
Indeed $\mathcal L+\Delta_z=\Psi_\uparrow+O(1)$, and clipping at $\log b$ preserves a strict lower-limit inequality below $1/4$. Replacing the increasing order by the mean alone would ask exactly for $T\ge Rz^{-1/4+\epsilon}$ on an unbounded sequence for some fixed $\epsilon>0$, by the formula for $\mathcal L$. A small fraction of exceptional orders can include the increasing order at every size. The strict physical estimate stays open.

### ROTATE.EX001 · Separate maxima need incompatible departures {#ROTATE.EX001}

Fix a step $q$ in a permutation, with $P$ the earlier primes and $A$ the later ones. Put
$$
 L_q=\{v\in S:D(v)\cap P=\varnothing\},\qquad
 O_q=\{v\in S:D(v)\cap P\ne\varnothing,\ D(v)\cap A\ne\varnothing\}.
$$
At phase $a$ let $f_a,j_a$ count the hits on $L_q,O_q$ respectively. For the full family of assignments the exact stepwise maximum of the excess term with floor $B>0$ is
$$
 \max_a\frac{f_a+j_a-h_q}{\max(B,\#L_q+j_a)},
 \qquad h_q=\#\{v:D(v)=\{q\}\}.
$$
Indeed $L_q$ must be present. All of it except the $h_q$ forced departures may stay past this step. Other sites without a later option can only stay until $q$ by leaving there. Omit them at a maximum of nonnegative value, which exists by phase zero. For $O_q$ keep precisely its hits by assigning them later and assigning its nonhits earlier. Adding a hit raises the numerator by one and the denominator by at most one, so it cannot decrease a ratio at most one. These choices attain the displayed bound at this step.

At $z=29$ take only the 24 centres strictly between 660 and 810, test 5 first and use floor $14/3$. Fourteen sites remain and none is permanent. Only 780 and 792 have two late labels, respectively $\{11,19\}$ and $\{7,13\}$. In increasing order the assignments $(11,7),(11,13),(19,7),(19,13)$ give total excesses
$$
 0,\qquad 1/14,\qquad 1/8,\qquad 23/126 .
$$
To check the counts, the five forced departures at 7 leave nine sites if 792 stays and eight otherwise. The maximal class at 7 has size six. At 11 the forced departures and 780 fill the maximal class, so postponing 780 earns either $1/9$ or $1/8$. From 13 onward every maximizing count equals the number leaving. Thus the sum of stepwise maxima is $1/14+1/8=11/56$, exceeding the best joint score by $1/72$. This is a finite subinterval with a specified early test, independent of any asymptotic assumption about twin primes.

**The threshold can jump.** Take the full grid $z=1000$, with tests through 11 fixed at the start. The $58\,382$ sites left include $18\,429$ with exactly one later label. The record rule on the full list above 11 picks $y=43$. Increasing order has no crossing. The cyclic path crosses on returning to 13, with $16\,464$ sites left after that test. If both lists are continued they end at the same $8\,134$ twin centres. This small grid does not have the asymptotic protection across the return. In the 29 example, exact enumeration of all $5\,040$ late orders gives a strict gap between the separate and joint maxima in $4\,504$ of them.

#### Prices for the different orders

All count comparisons use the same fixed centres. Only the permutation estimates use probabilities on orders.

| Problem | Window | Reference | Log term | Budget | Discrepancy or status |
|---|---|---|---|---|---|
| [Entry masks](#chart-rotor-entry) | Through $x$ | Density $\asymp \ell^{-2}$ | Signed sum $O(1)$ | $H$ centres | $R\asymp X/\ell^2$ |
| [Two projections](#chart-rotor-intersection) | Distinct late $p,q$ | Four progressions | $u=1+\log(X/(pq))$ | One phase each | $O(X/(pqu^2))$ hits |
| [Departure integral](#chart-rotor-integral) | Every order | $t=\max(T,B)/R$ | $\mathcal L$ | One exit per labelled site | Error $O(1/(xt))$ |
| [Clipping](#chart-rotor-clipping) | Increasing | $B=R/b$ | Cap $\log b$ | Actual first hits | $O(1)$ difference after clipping |
| [Factored arm](#chart-rotor-rectangle) | Power-sized axes | Coprime mass divided by $\varphi(d)$ | Any fixed saving $A$ | Through $X^{1/2-\delta}$ | Total error $O(X/L^A)$ |
| [One-label supply](#chart-rotor-switch) | $a=0.15$ | $W$ | Switch at $u=0.285$ | One orientation | Lower limit above $0.018$ in units of $W$ |
| [Forced exits](#chart-rotor-forced) | $p>Y$ | Entry $R$ | No extra charge | Permanent or singleton | At least $R/20000$ eventually |
| [Preassignment](#chart-rotor-fixed) | One rule fixed first | Entry $R$ | No switch needed | Exits above $Y$ or permanent | At least a fixed fraction |
| [Worst assignments](#chart-rotor-permute) | Uniform late order | Floor $R/b$ | $\min(x\sqrt t,Yt)$ | Worst phase excess at each step | Exponentially small exceptional fraction |
| [Endpoint floor](#chart-rotor-endpoint) | $b=x$ | Uniform late order | $\mathcal L$ | Worst rectangle error | Mean $O(1/\ell)$ |
| [Cyclic cut](#chart-rotor-cut) | Two increasing runs | No floor | $\log(R/(T+R/y))$ | Every assignment | Full excess $O(1)$ |
| [Cyclic stop](#chart-rotor-stop) | Selected $y$ | $g(q)$ at each step | $\log(R/(T+g(y)))$ | Actual rule | Signed sum within $O(1)$ |
| [Transfer](#chart-rotor-transfer) | $y\le Q$ | Same permanent set | $\log((T+g(y))/(T+g(Q)))$ | Add $G^{\mathrm{inc}}$ | Difference recovered up to $O(1)$ |
| [Mean quarter](#chart-rotor-average) | $b=\lceil z^{1/4}\rceil$ | Uniform late order | Mean $\mathcal L+O(1)$ | Strict lower limit below $1/4$ in units of $\ell$ | Equivalent to quantitative growth of $T$ along a subsequence |
| [Physical quarter](#chart-rotor-quarter) | Original order | Fixed origin | $\mathcal L+\Delta_z$ | Same strict inequality | Open |
| [Incompatible steps](#chart-rotor-conflict) | 14 sites after 5 | Four assignments | Floor $14/3$ | Separate $11/56$ | Joint $23/126$ |
| [A finite return](#chart-rotor-jump) | $z=1000$, cut 43 | $58\,382$ at entry | $g(q)=H\log q/q$ | Test 13 after the return | $16\,464$ at crossing, $8\,134$ after continuation |
