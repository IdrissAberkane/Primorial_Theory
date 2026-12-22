# Open questions

Three conjectures carry open status in the claim ledger. Their entries come first. The remaining questions distinguish classical problems, premises needed by conditional arguments, suggestions for further work and shortcuts already ruled out. Each reference points to the result that locates the difficulty.

## The three manuscript conjectures

### Can small residue errors control the whole population at polynomial cost?

CH24.CONJ001 concerns two probability laws $\mu,\nu$ on the product of $d$ residue spaces with pairwise coprime moduli at least two. Let $n$ count the sites where they differ. Let $\epsilon_t$ be the largest absolute difference in mass on a cylinder fixing at most $t$ coordinates, with $0\le t<d$. Are there absolute constants $C,A>0$ such that
$$
2\le n<2^{t+1}\quad\Longrightarrow\quad
\operatorname{TV}(\mu,\nu)\le C n^A\epsilon_t\,?
$$

CH24.LEM001 and CH24.THM001 locate the first invisible difference at $2^{t+1}$ sites. Below that size the known loss here is at most $\exp(O((\log n)^2))$. For $m=t+1$ binary coordinates and $n=2^m-1$ sites, the sharp factor in (65) is $m2^{m-2}$. Its ratio to $n$ grows without bound, so $A>1$ is necessary.

### How much weight arrives late in the inverse tree?

For a positive odd $x$ put $Z(x)=3x+1$, give it weight $Z(x)^{-9/8}$ and write $H$ for the sum over all positive odds. Write $R$ for the closure of 1 and $R_k$ for the part reached with at most $k$ individual A or C letters, allowing all terminal V waits. Let $D_k$ be the weight of $R\setminus R_k$ divided by $H$.

CH24.CONJ002 asks whether $D_k\le C e^{-ck}$ for some $C,c>0$ and all $k\ge0$. The lower bound in that entry forces $c\le\log(20/17)$. By CH24.COR008 the question is equivalent to a logarithmic bound on odd steps among terminating inputs. An input that never terminates contributes nothing to $D_k$.

### Can a logical problem determine its arithmetic trials?

CH27.CONJ001 asks for an intrinsic construction from the objects, primitive tests and symmetries specified before the answer is known. Trials must place joint tests on common addresses, respect the symmetries, commute with uniform refinement and recover truth by the prescribed logical limits.

Equivalent presentations must agree on impossible joint cells and change the price of possible cells by at most the allowed number of bits per trial. CH27.LEM007, CH27.THM012 and CH27.COR010 make this comparison precise. Symmetry fixes the law on a supplied finite transitive space. The conjecture also asks how to choose the spaces.

## Reach, growth and the missing premises

### Does every positive odd integer reach 1?

CH03.THM002 identifies the Collatz question with full numerical reach from 1. At exponent $9/8$ let $W_k$ be the weight of $R_k$ and $U_k=H-W_k$. The outstanding weight splits into late arrivals and permanent omissions according to
$$
\frac{U_k}{H}=D_k+\frac{H-W_\infty}{H},\qquad W_\infty=\lim_{k\to\infty}W_k.
$$

CH24.COR007 gives $W_\infty/H>0.9653$. This estimates a weighted fraction. Full reach requires the second term to vanish.

### Does the one-colour test succeed infinitely often?

Let $p_{k,A}$ and $p_A^*$ be the weighted shares of $x\equiv2\bmod 3$ within $R_k$ and all positive odds respectively. At $9/8$, for $k\ge377$ with $U_k>0$, the test
$$
W_k(p_A^*-p_{k,A})\le0.005\,U_k
$$
forces $U_{k+1}<0.99926\,U_k$. Infinitely many successes suffice by nesting. CH24.THM007 and CH24.COR007 leave recurrence to be proved. The limiting condition $p_{\infty,A}\ge p_A^*$ is itself equivalent to full reach.

### Can both active colour shares be kept small on the outstanding set?

At $9/8$ measure the shares of the two classes $1,2\bmod3$ among the positive odds outside $R_k$, using the same weights. If each share is at most $0.34$ for all sufficiently large $k$ with $U_k>0$, CH08.THM010 gives geometric decay of $U_k$. The lower bound $Z(x)\ge128$ for the active inputs holds from $k=39$. The share hypothesis remains to be justified. Raising the cap to $0.35$ loses contraction in this estimate.

### Can one show that the weighted reading at the root tends to zero?

Fix $s>1$ and let $P$ assign probabilities proportional to $Z(x)^{-s}$ on the positive odds. Write $P_k$ for its conditional law on $R_k$. For odd moduli $q_k\to\infty$ put $C_k=\{x\mid x\equiv1\bmod q_k\}$. By CH24.THM008,
$$
1-\frac{P(C_k)}{P_k(C_k)}\longrightarrow0
$$
is equivalent to full reach. The residue always contains 1. Detecting a visit alone loses the information in its mass.

### How fast does the reached population grow?

Write $N(T)$ for the number of $x\in R$ with $Z(x)<T$. CH11.THM008 and CH11.COR008 give
$$
0.9007210804\ldots\le s_c=\limsup_{T\to\infty}\frac{\log N(T)}{\log T}\le1.
$$
What is the exact value of $s_c$? Restriction to a last A letter and any fixed residue modulo $3^r$ preserves the convergence set of the weighted series, including its endpoint. The same question therefore arises in every such phase.

### How regular are the two stationary laws on the ternary integers?

CH15.PROP002 compares observations after individual inverse letters with observations at X steps. Both laws are atomless. CH15.COR002 rules out a square-integrable density for either law. Does either admit a density with respect to Haar measure, and if so for which $1\le p<2$ does it belong to $L^p$?

## Further directions for arithmetic observations

### How small can a prime band be while retaining angular control?

Set $X=\sqrt n$. For the angles $[n]_q/q$ over a consecutive band of primes through $X$, CH05.THM002 bounds the error in any interval count by a constant times $\pi(X)X^{-7/82}(\log(2X))^{175/82}$. Dividing by the band size gives useful relative control when that size dominates the bound. Which shorter bands admit cancellation uniformly in the integer $n$?

### When do rigid packets admit simultaneous balance without logarithmic loss?

CH17.THM008 chooses translations along a chain of refinements to control the energy at several observations. CH17.PROP008 supplies families of divisors for which every placement incurs a logarithmic loss in energy at some observation. For requests with a bounded number of prime factors counted with multiplicity, join two primes when a requested divisor contains both. The loss is bounded uniformly in the number of packets and requests exactly when the primes can be ordered with a bounded number of earlier neighbours per prime. Which families admit a uniform bound when the number of prime factors in each request is unrestricted?

### Do short terminal samples of the assembled Mersenne angle fill the circle?

Let $P$ be the product of primes through $p$ and $W$ the product of $2^q-1$ over the same primes. CH23.THM042 treats a uniform exponent over a full period. For the last $J$ exponents take $P-a$ with $1\le a\le J\le p$ and $J\to\infty$. CH23.THM039 reduces the angle to a binary calculation. Do all fixed words of length $k$ occur with frequency tending to $2^{-k}$ in the first $J$ low digits of the inverse of $W$ modulo $2^J$?

### How much dependence accumulates across successive observations?

After a face, a digit or a waiting time is revealed, the reference law for the next answer must be conditioned on that history. CH23.THM045 gives the single-step comparison. Can one bound the sum of its dependence corrections along a growing sequence of cuts? Repeating a deterministic label can charge the same information twice.

## Classical targets and their arithmetic tests

A price in bits measures an event under a specified law. For translated windows the arithmetic question concerns the single shift zero. Even a very small probability of failure can leave that shift undecided.

### Which prime pairs recur infinitely often?

Twin primes require $p,p+2$ prime. The Sophie Germain question requires $p,2p+1$ prime. Polignac asks for consecutive primes at each prescribed positive even gap. CH25.COR001, CH25.PROP004 and CH25.THM004 turn each infinitude question into a test for successful scans at arbitrarily large cutoffs. CH25.COR008 bounds the cost of joint failures on suitably separated rows.

### Does the prime tuple asymptotic hold for every fixed admissible pattern?

Fix $k$ distinct shifts omitting some residue at every prime. CH25.COR004 identifies the expected asymptotic with convergence of the physical count divided by its sieve mean to $(e^\gamma/2)^k$. CH25.THM011 obtains the power law when the sites vary over the prescribed full-dimensional regions. Fixing every gap leaves only a line of starts.

### Is every even integer at least four a sum of two primes?

For $2b$ with $b\ge2$, CH25.LEM004 and CH25.COR002 say exactly what a Goldbach counterexample would require. The core at shift zero must be empty and there must be no representation with smaller prime at most $\lceil\sqrt{2b}\rceil$. CH25.THM003 controls the total over many centres. One failed centre would disprove the conjecture.

### Is there a prime between every pair of consecutive positive squares?

For each $m\ge1$, Legendre asks for a prime among the $2m$ integers strictly between $m^2$ and $(m+1)^2$. CH25.LEM007 and CH25.THM007 distinguish the translated row from the row anchored at a square. CH25.COR003 compares this scan with the first column $m^2+1$.

### Does the first column contain infinitely many primes?

The question for $m^2+1$ asks for successes in arbitrarily large blocks of indices $m$. More generally, fix an irreducible nonconstant integer polynomial of positive leading coefficient with no fixed prime divisor. CH25.PROP008 constructs the corresponding scan. CH25.THM006 gives a stronger bound on the cost of a translated failure under the stated hypothesis on the number of roots modulo primes.

### Are there infinitely many Proth primes?

For each $n\ge1$ test $c2^n+1$ over all odd $1\le c<2^n$. By CH25.THM008 the question is whether infinitely many rows contain a prime. CH25.LEM013 and CH25.PROP011 construct infinitely many prime Sierpiński coefficients, each giving composite values for every positive exponent. Those fixed coefficients leave other choices in the same row.

### Are there infinitely many interior Pierpont primes?

Require $2^a3^b+1$ prime with both exponents positive. Under one common additive translation CH25.THM009 identifies the probability of eventual empty shells with the mass at zero of the limiting normalized count. Even that mass remains undetermined. The conditional shell estimate in CH25.THM010 requires enough survivors after the early primes.

### Do the Erdős–Straus and Sierpiński unit fraction identities hold for every input?

The Erdős–Straus question takes $a=4$ and Sierpiński’s generalization takes $a=5$. Fix $n\ge2$. Seek three positive integer denominators, allowing repetitions. For a candidate smallest denominator $n/a<x\le3n/a$ reduce $a/n-1/x$ to $A/B$. Do the divisor residues of $B$ modulo $A$ meet their negatives for some such $x$? CH25.LEM018, CH25.THM013 and CH25.COR005 give the exact test. A failed input requires the full one bit on every candidate row.

### Which integers are sums of three signed cubes?

CH25.COR006 proves that $N\not\equiv\pm4\bmod9$ is necessary and sufficient for solvability modulo every positive integer. Is it sufficient for one triple of integers with sum of cubes exactly $N$? CH25.THM017 and CH25.THM018 analyse missing shells. A solution at an earlier height still counts.

### Are there infinitely many Mersenne primes and infinitely many Fibonacci primes?

These are separate questions. For either family CH25.COR007 prices the requirement of distinct factor witnesses at every prime index above a sufficiently large fixed cutoff through $T$. The cost under the unconditioned shift is asymptotic to $T/\log 2$ bits. CH25.THM024 examines a common address across heights. The arithmetic factor lists must still be tested at their actual values.

### Is the Robin margin always strictly positive beyond 5040?

Yes. Apply Robin’s criterion to the verified Riemann hypothesis. With $\sigma(n)$ the sum of divisors, set $F(n)=\log(\sigma(n)/(n\log\log n))$. Robin’s criterion makes $\gamma-F(n)>0$ for every $n>5040$ equivalent to the Riemann hypothesis. CH26.THM001 reduces a first failure to a record. CH26.THM016 computes the least margin over integers supported on exactly the primes through $p$ for each prime $p\ge13$.

CH26.THM020 and CH26.COR014 give another equivalent target, $L_m<1$ for every sufficiently large integer $m$, using counts in the band from $m^2$ to $16m^2$. Both assertions follow from the verified Riemann hypothesis. In fact the upper limit of $L_m$ is below $0.605$. This controls a weighted sum across the band. It gives no guarantee of a prime in each individual square interval.

## Shortcuts ruled out by counterexamples

The following questions have negative answers. They help locate which extra hypotheses any proposed proof would need.

### Does one height threshold give exact ternary launch balance for all roots?

CH08.COR005 rules out a common threshold. At root 1, any fully covered band of bit length $n\ge4$ has launch counts $(m+(-1)^n,m-(-1)^n,m)$ with $m=2^{n-4}$. The discrepancy tends to zero along such bands yet is positive in each. The calculation assumes coverage of the band.

### Must a long interval behave like a typical translation?

Reject multiples of every prime through $p$ on the interval $(p,p^2]$. CH20.LEM006 identifies the survivors as the primes there. CH22.COR003 shows that the relative fluctuations across uniform translations tend to zero while the survivor count on this particular interval divided by the translation mean tends to $e^\gamma/2$. Its deficit grows in units of the standard deviation.

### Does an exceptional set of Haar measure zero exclude ordinary integers?

CH25.THM005 constructs a dense exceptional set of measure zero containing all ordinary integers for a specified deficit test. A deficit can leave survivors. This example blocks an inference from probability one to the prescribed address without producing an empty physical row.

### Do strong divisibility and Mersenne growth force a prime pattern?

CH25.THM025 realizes arbitrary patterns of primality at prime indices in strong divisibility sequences with $\log V_n=n\log 2+O(\sqrt n)$. The arithmetic of the particular sequence has to enter the argument.

### Can finite truth tables determine the order of the logical limits?

On two finite nonempty lists both $\forall x\,\exists y\ (y>x)$ and $\exists y\,\forall x\ (y>x)$ ask whether the largest $y$ exceeds the largest $x$. Over all positive integers the first sentence is true and the second false. CH27.THM009 and CH27.THM010 explain why the quantifier order has to be retained.

### Does score one on every finite cell guarantee a finite certificate?

CH27.THM017 constructs predicates with at most countably many exceptions and score one on every finite cell. In increasing prime order the probability of never seeing a finite certificate can take any value from zero to one. The scores alone cannot determine the waiting law.
