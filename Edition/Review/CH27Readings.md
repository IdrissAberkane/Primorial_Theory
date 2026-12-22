# Chapter 27 and Foundations · Additional readings

The second reading covers 35 passages in the base Chapter 27, seven in the foreword, one in the abstract and eight in the open questions. Of these 51 passages, 49 concern mathematics already located in the charts. The author’s reply to Wittgenstein at FOREWORD L33 and the bibliographic comparison with forcing at CH27 L3519 have no separate mathematical assertion. The latter nevertheless has its own conditional chart, extension-continuum, because it names the continuum hypothesis in passing. The comparison with forcing concerns stability under extension. Literal inclusion of finer cylinders proves persistence of certificates.

The arguments examined support the scoped claims, including the conditional statements and the reductions to open inequalities. The main risks are interpreting an unfinished scan as an undecided predicate, moving a limit through a quantifier, or applying a probability estimate to a particular arithmetic input. The following qualifications determine the chart assignments. Locations in the register follow the source headings. In particular L719, L1540 and L2232 introduce the next argument.

## Two stopping rules and the Robin comparison

At L719 and L773, the address law is common and the stopping rules differ. Modulo 105 the two scans give the following checks.

| Rule | Stops at 1, 2, 3 | Still scanning | Accepts the set of indices $\{2,3\}$ |
| --- | --- | ---: | ---: |
| First zero | 35, 14, 8 | 48 | 22 |
| First nonzero | 70, 28, 6 | 1 | 34 |

All unfinished columns already reject this particular set. For the first-zero score the next weight $v_j$ is smaller than the remaining tail $V_j$, so the two continuation intervals overlap. Their diameters tend to zero. For the first-nonzero score the difference $w_j-W_j=(q_j-2)/M_j$ is positive, which separates the two continuations.

At L1152 the matched modulus is attained by keeping the prefix and choosing opposite full tails. A first difference before position $k$ exceeds the allowed radius. A difference at $k$ requires the upper endpoint $G_k$ of the stated range and forces opposite later bits. The output distance is then $V_k-v_k<V_k$. At the first scale the inputs $1/3,2/3$ are a crossing pair at distance $W_1$, so an argument requiring every pair to share the prefix would fail.

At L1412, L1534 and L3448, the product over odd primes gives $V_k$ and including two gives $V_k/2$. Every absent prime still contributes a factor to $B_p(n)$. Extending the endpoint multiplies both $V_k$ and $B_p(n)$ by the same factor. The score comparison has the sign

$$
\log\frac{V_k\log\log n}{2e^{-\gamma}B_p(n)}
=\gamma-\log\frac{\sigma(n)}{n\log\log n}.
$$

The criterion requires strict positivity at every integer above 5040. At $10080$ the check is $2(156/175)/(16/35)=39/10$. The same $16/35$ is the probability of still seeking a zero through seven, the tail for keeping an exact residue certificate at $\log_2 7$ bits, and the optimal search miss at $\log_2 105$ bits. Keeping a witness pays for one prime with no extra charge for naming it. Searching pays for every visit. The finite twin-wheel product at seven recovers $(16/35)^2$ after division of $1/7$ by $175/256$. It determines no prime-pair frequency at a prescribed start.

## Logical limits, recoding and trial selection

- **L1540–1693.** A list of total length $L$ uses one uniform residue modulo $M_k^L$. Prime powers give independent rows, and uniform base digits give independent columns. At $k=L=2$ the integer 129 returns $(2,1)$. Fallback raises the mass of one from $10/15$ to $11/15$. The probability of any change is $1-(1-1/M_k)^L$, attained as a variation error by the event that some true label exceeds $k$. The two-column error is $29/225$. For three draws, exactly $11^3$ of $15^3$ triples miss label two. These checks address distinct events.
- **L1540, L1625 and OPEN_QUESTIONS L162.** Keep one list per variable for all outer choices. Remove the prime cutoff at fixed list lengths, then let list lengths grow from the innermost quantifier outward. For $y>x$ both finite tests reduce to $\max Y>\max X$. With independent full-support draws, growing $Y$ first gives one and growing $X$ first gives zero. The finite table is computable for a decidable predicate. Its computability supplies no uniform decision procedure for the infinite sentence.
- **L1817–1819.** Total surjections preserve witnesses and counterexamples for every fixed earlier tuple. The decidability assumption concerns the predicate pulled back to names. The proof never needs a general equality test on objects. Giving red the second name as well as the first reduces the blue mass from $1/3$ to $1/15$, a price increase of $\log_2 5$ bits.
- **L2165.** Actual twin starts have mass $u_x<1$ under the fixed full-support law since the draw one is excluded. The independent miss price $-r\log_2(1-u_x)$ grows at fixed $x$ exactly when such a later start exists. At fixed $r$ the price tends to zero as $x$ grows regardless of infinitude. Schedules chosen using unknown positive masses are conditional.
- **L2232–2432.** Specify the joint observations before comparing prices. For independent repetitions the log ratio on a repeated cell grows linearly, so a fixed total allowance forces equality on every observable cell. Before fallback the two continuation events differ in price by $\log_2\varphi(M_k)\ge k$ bits. Comparing only the fallback outputs discards the continuation flag.
- **L2481–2518.** Finite transitivity determines uniform mass. On a countable trial positive singleton masses and invariance are compatible exactly when each orbit is finite. Weights between distinct orbits remain free. In a specified sequence of finite trials, compactness permits the projected width criterion. The two-orbit example contracts by $1-2/q$ on a switching prime. The first three factors give width $1/7$, while switching on a subsequence of finite reciprocal sum leaves positive width. These arguments presuppose the choice of trials. The intrinsic assignment remains open.

## Scores, literal certificates and waiting

At L2870–2876 the all-zero prefix is the sole undecided cell for the even first-nonzero test. Its contribution to squared error is at most $1/(4M_k)$. At the all-zero address, the next reading terminates with probability $1-1/q_{k+1}$, so opposite parities give subsequential limits of zero and one. Almost sure convergence for a fixed order allows this exception.

At L2936–2992 disagreement on a cell of score $t$ is $2t(1-t)$. This gives $\Delta_k\le U(\tau>k)/2$, with equality precisely when every mixed cell has score $1/2$. For divisibility by three or five the one-step disagreement is $(2/3)(8/25)=48/225$. The next split gives seven yes and eight no classes. In contrast, the embedded integers give a dense null set. All cells meet it by CRT. Every cell also has positive measure outside it. Thus the complement has zero disagreement and unresolved mass one at every finite reading. This also settles FOREWORD L152.

At L3324–3387 the count constraints $N_0=1$ and $N_k\le N_{k+1}\le q_{k+1}N_k$ assume at least one exception. Retaining each representative in its own child prevents later choices from destroying earlier counts. At half mass, the step from eight to 53 uses 45 of 48 additional places. The rounding error for a prescribed mass is at most $1/M_k$, even at zero with the minimum count one. With no exceptions certification is immediate.

Three conclusions have different scopes.

1. Positive integer exceptions suffice for every permitted sequence of unresolved probabilities in increasing prime order. When the counts are computable, give new children the least positive representative in their class exceeding the stage, using a fixed order on available children. Integer $n$ must first appear by stage $n$ if it ever appears. This decides membership on integer inputs.
2. An arbitrary closed never-certified set can require arbitrary product addresses. A singleton containing no integer illustrates the restriction. A countable dense subset of the closed set suffices.
3. For $d\ge\max(1,\alpha)$ the unrounded counts in (170a) grow by a factor at least $3/e$ and at most the next prime. The tail is asymptotic to $d^\alpha k^{-\alpha}$. Telescoping the positive moment of order $\beta$ gives summands asymptotic to $\beta d^\alpha k^{\beta-1-\alpha}$. The borderline $\beta=\alpha$ diverges even though the wait is almost surely finite.

## Foundations and cross-chapter limits

- **FOREWORD L72, L90.** The entropy gain $\log r$ assumes all lifts at equal conditional mass. On the fixed thirty inputs the parent residue modulo thirty identifies each input and the conditional gain at seven vanishes. The six-mark example is conservation of counts. The empty ten lose two and the remaining twenty gain two.
- **FOREWORD L133, L135, L142.** Polignac requires every interior site composite. A Goldbach failure needs the empty core and the exclusion of every small-prime representation. The divisor-volume price uses natural logarithms and the strict Robin comparison above. The two Collatz cuts partition histories by different counts. A numerical coverage conclusion requires distinct endpoints.
- **FRONT_MATTER L15.** With $X=\sqrt n$ the exponent in CH05.THM002 becomes $7/164$ in $n$. The slack $7/164-1/24=1/984$ absorbs the logarithmic factor asymptotically. The band error is measured against $\pi(X)$. CH23.THM041 sums the centred raw clocks through $n-1$, with the terminal count $K(n)$ in the denominator. Selecting a subset by factor tests changes the law.
- **OPEN_QUESTIONS L33, L50.** At $s=9/8$ the late mass tends to zero by monotone exhaustion of the reached set, leaving the permanent term $(H-W_\infty)/H$. In the two-colour estimate the rounded input bounds in CH08.THM010 give $0.343157<p_\infty<0.343159$. At $L=128$ the multiplier for $0.34$ is below $0.99959$. Even at infinite height the multiplier for $0.35$ exceeds $1.0199$. The latter only removes this sufficient estimate. The small-height search reaches the maximum depth 39 at input 41. No eventual share bound follows from that finite search.
- **OPEN_QUESTIONS L96, L108, L112.** For twin, Sophie Germain and consecutive-gap scans one needs successful rows at arbitrarily large cutoffs. The joint price uses separated rows under a common translation. The $2m$ sites strictly between two squares yield the exact physical test at the specified square. A uniform translation of the start and a translation of the square root use different laws. The column $m^2+1$ tests one site. For general admissible irreducible polynomials the exact scan and the stronger translated price have different inputs. The latter uses the weighted root-count law (64) of Chapter 25.
- **OPEN_QUESTIONS L136, L142.** A first Robin failure lies on a record. The optimization at $p\ge13$ fixes exactly the primes through $p$ as support. The local equivalent is eventual strict $L_m<1$. The six counterexamples introduced at L142 address separate proposed inferences. In particular the interval $(p,p^2]$ has an atypical count and the dense null example can retain survivors. Neither establishes an empty square window.

## Checks

Ran the existing Python checks for Chapter 27 readings, orbits and filtrations, Chapter 8 renewal and the edition’s Chapter 27 additions. All passed. These included the matched moduli and Robin normalization, 1,143 occupied-count profiles through modulus 105, the orbit projections, the one-trit contraction inputs and 8,192 shared-list sentence errors. The finite calculations check examples and boundaries. The limiting statements use the arguments above.
