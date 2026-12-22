# Three ways to test a proposed answer

The first number in each equation link is the chapter. Follow a question across chapters or use the links at the end of each result to return to its hypotheses.

## Can one translated interval miss a whole population?

In 25.(1)–25.(4) one choice of origin moves every position. Exactly fifteen points pass the twin test on the wheel of length $210$. The gaps tell us which windows can miss them all. For example, among the $120$ starts missing six sites, $48$ miss twelve and $24$ miss eighteen. Conditional on missing six, the added price for reaching eighteen is $\log_2(120/24)=\log_2 5$ bits. Charging the full twelve-site and eighteen-site prices would count the first six twice.

CH25.LEM003 and CH25.THM002 give a lower estimate after the small-prime phases have been fixed. The resulting price concerns the share of origins with an exceptional count. To exclude the particular origin representing the integers would require control there. When the population changes, check again which primes act, how the size of the interval is measured and which variables are shared.

## The proof of the Riemann hypothesis

On 20 November 2026 Levent Alpöge announced the proof of the Riemann hypothesis that he and Claude developed and formalized in Lean (https://alpo.ge/remark.pdf). On 21 November the Lean FRO and the Mathlib Initiative confirmed that the proof compiled, that its statement matched Mathlib’s exactly and that independent checkers verified it (https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

Robin’s criterion turns this theorem into a strict inequality for every integer $n>5040$. Chapters 26 and 27 carry it to the harmonic window and the waiting time for the first zero.

## Sources for Robin’s criterion

The equivalence used in 26.(1) is G. Robin, Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann, Journal de Mathématiques Pures et Appliquées 63 (1984), 187–213. See also A. Akbary and Z. Friggstad, Superabundant Numbers and the Riemann Hypothesis, Theorems 2–3. CH26.THM001 verifies the passage to records with the exceptional boundary included. For exponent ordering see L. Alaoglu and P. Erdős, On highly composite and similar numbers, Transactions of the American Mathematical Society 56 (1944), 448–469, Theorem 1. The record calculations here use integer enumeration. The sequence comparisons in the chapter plan use OEIS A004394, A293635, A340014 and A307035.

For an integer $n>5040$ form the ratio $e^\gamma\log\log n/(\sigma(n)/n)$. Its natural logarithm is $\gamma-F(n)$ in 26.(2). A positive value passes. Zero fails the strict test. On a complete prime support through $p\ge13$, use 26.(125) and 26.(203) to write the same number as $C_p-E_p+(T+B-C_p)$. The last parenthesis is nonnegative and vanishes at an optimal profile. The five smaller supports are treated in CH26.LEM017.

Now read the odd primes until the first zero. By 27.(81)–27.(84) and 27.(171), the ratio above is the probability of still reading divided by the right side of 27.(172). An extra prime absent from $n$ multiplies both by $1-1/q$. This also explains why the factor of two is needed when restoring the even prime. Equation 27.(172b) recovers the square of this probability from the full twin wheel in 25.(19). At $10080$ the ratio uses $48$ survivors among $105$ addresses, which give the exact divisor quotient $39/10$ by 27.(173).

## The signed prime product

J.-L. Nicolas, Small values of the Euler function and the Riemann hypothesis, Acta Arithmetica 155 (2012), 311–321, supplies two different inputs. CH26.LEM019 proves the extremal comparison and failure oscillation used in CH26.THM019. The spectral representation in CH26.LEM020 uses the estimate conditional on RH. In particular the conditional expansion 26.(265) cannot establish its own hypothesis. The eventual local criterion 26.(270) uses both directions of the dichotomy.

## Trial laws and logical order

CH27.THM009 fixes the sampling laws before the test and takes limits from the innermost quantifier outwards. In 27.(105)–27.(108) every finite pair of lists gives the same answer to the two sentences. With the left list fixed a sufficiently long right list almost surely beats its maximum. With the right list fixed a sufficiently long left list almost surely reaches it. The two ordered limits are therefore one and zero. The diagonal measures a third experiment.

The other use of a limit keeps one address and reveals its coordinates. CH27.THM017 shows that scores equal to one on every finite cell allow any limiting fraction of unresolved addresses. A score measures volume. A finite certificate must cover every continuation in its cell, including those of measure zero. CH27.CONJ001 asks when the observations and their laws can be specified intrinsically. With a fixed tower of finite trials, 27.(133a) tests uniqueness by projecting every admissible law back to a fixed level. In 27.(133b), changing the bit on every zero forces uniqueness even though each wheel still has two orbits.
