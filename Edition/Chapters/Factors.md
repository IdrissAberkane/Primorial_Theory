# Can we ask for a fourth factor?

At the centre $384$ the right endpoint is $385=5\cdot7\cdot11$. Put its three factors in a bag and draw them without replacement. Every order has the same probability. Now ask for a fourth draw which makes all four positions exchangeable and keeps the original three-position law.

It cannot be done. Put in a second five and shuffle the four slips. Two out of four choices of the omitted position leave the required three different factors. In fact **one half is the best possible probability**, even if the supplier can change all four slips. Allowing an infinite supply brings the best probability down to $2/9$.

![Duplicating a five allows two of the four triples of positions. Independent draws from three equally likely factors give six successes in twenty-seven.](../Figures/factors.svg)

There is a different experiment on the same centre. Keep the integer fixed and ask whether a prime drawn from a fixed list strikes it. Draw the questions independently with replacement. These answers extend to any length. So does their mixture over an unknown centre. The distinction between **asking about a factor** and **drawing the factors themselves** matters even when all observed positions are exchangeable.

We will use the obstruction to an extra draw to measure the [variance at zero](#ZERO.THM001). The measuring device is the minimum negative mass needed to represent a short law by longer exchangeable laws. At the end we recover the same conserved sum after every possible history of prime strikes.

## FACT.EX001 · Five centres on the physical line

Use [the physical filter](#zero-setting) at $p=97$, $\epsilon=.01$, with $R$ and the history empty. Write $X=p^2$ and $m=y+1$. Of the 299 retained centres, 187 have no striking label, 102 have one and ten have three. Among the ten, keep $4X/5\le m\le X$ and require each larger factor to exceed $5/4$ times each smaller one. Five remain.

$$
\begin{array}{c|c|c}
 y & y-1 & m\\ \hline
 7842&7841&11\cdot23\cdot31\\
 8040&8039&11\cdot17\cdot43\\
 8670&8669&13\cdot23\cdot29\\
 9060&9059&13\cdot17\cdot41\\
 9138&9137&13\cdot19\cdot37
\end{array}
$$

To reproduce the count, run through $99\le y<9409$ and factor both endpoints by trial division. Require $y-1$ prime and $m$ squarefree. The early cutoff lies between eight and nine, and the upper end of the excluded band between twelve and thirteen. Reject a right endpoint with a factor at most eight, two factors at most twelve or just two factors both at most 97. The [finite calculation](#factor-extension) keeps the ten triples before making the last selection.

A uniform choice of one of these five centres, followed by uniform order, gives thirty equally likely words. The three positions are exchangeable. The product belongs to a short interval. Change one factor while keeping the other two. The two possible values of that last factor must be within a ratio of $5/4$ of one another. They cannot both occur together in any retained word. This is the obstruction we shall use.

## FACT.LEM001 · Counting compatible triples of positions

Fix a real interval $I$ of length $h>0$. Call two letters close if their logarithms differ by at most $h$. Call a triple **good** if the sum of its logarithms belongs to $I$ and no two letters are close. Use positive letters from a finite alphabet. For [the five centres](#FACT.EX001) take $I=[\log(4X/5),\log X]$.

Write $a,b,c$ for the three balanced sizes
$$
 a=\lfloor n/3\rfloor,\quad b=\lfloor(n+1)/3\rfloor,\quad c=\lfloor(n+2)/3\rfloor,\qquad n\ge3 .
$$
In any list of $n$ letters, repetitions permitted, at most $abc$ of the $\binom n3$ triples of positions are good. If one good triple is available, repeating its letters $a,b,c$ times attains this bound.

**Proof.** Fix the alphabet. Among lists maximizing the count, choose one using the fewest letters. If the count is zero we are done. Otherwise any two used letters must occur together in a good triple on the support. Indeed, if they never occur together, transferring copies between them makes the count linear in the number transferred. One of the endpoints is at least as good and removes a letter.

Thus the logarithms $t_1<\cdots<t_k$ of all used letters are separated by more than $h$. If $k\ge4$, a completion of the two smallest has sum at most $t_1+t_2+t_k$. A completion of the two largest has sum at least $t_1+t_{k-1}+t_k$. These two sums cannot both belong to $I$. Only three letters remain, and the product of their multiplicities is largest at the balanced split. ∎

## FACT.THM001 · The distance to a longer exchangeable law

Let $P$ be an exchangeable law on three distinct letters in random order, allowing an arbitrary distribution on the unordered triples. Let $\mathcal E_n$ be the laws of the first three positions of an exchangeable list of length $n$ on the same alphabet, with repetitions allowed. Include $\mathcal E_\infty$ for infinite sequences. Set
$$
 g_n=\frac{abc}{\binom n3},\qquad g_\infty=\frac29 .
$$
If every observed triple is good for the same $I$, then
$$
 \boxed{\quad
 \inf_{Q\in\mathcal E_n}\operatorname{TV}(P,Q)=1-g_n,\qquad
 \inf_{Q\in\mathcal E_n}D_{\mathrm{KL}}(P\Vert Q)=\log(1/g_n).
 \quad}
$$
Total variation is the largest absolute difference of probabilities of the same event. Relative entropy sums $P(w)\log(P(w)/Q(w))$ over observed words of positive probability. It measures the extra cost in nats of describing the ordered triple with the comparison law, infinite when the latter misses an observed word. Both formulas hold for every $n\ge3$ and at infinity.

**Proof.** Exchangeability makes the first three positions typical of all triples of positions. The [list bound](#FACT.LEM001) gives $Q(\text{good})\le g_n$. For an infinite sequence apply this to every finite prefix and pass to the limit. The event alone gives the lower bound in variation. Pooling probabilities on the event and its complement gives the relative entropy bound by the log-sum inequality.

For the converse draw a triple from $P$, repeat the three letters in the balanced sizes in random assignment and shuffle the list. At infinity take independent draws from their empirical law, giving each letter mass $1/3$. With probability $g_n$ we see the three different letters and reproduce $P$ exactly. The other words have repetitions. This gives both equalities. ∎

If the probability of failing the good test is $\delta$, the upper bounds persist. The lower bounds lose at most $\delta$ in variation and $\delta\log(1/g_n)+H_2(\delta)$ in relative entropy, where $H_2$ is binary entropy in nats. The latter follows by dropping the nonnegative contribution $-\delta\log Q(\text{failure})$ after pooling. In particular these errors are uniform in the requested length since $g_n\ge2/9$ by the independent construction and the list bound whenever good triples exist.

## FACT.PROP001 · A pair can reveal the obstruction

For a site with a single label, [the other factor](#ZERO.THM003) is a prime above $p$. Put the two in random order. For this two-letter law use the analogous classes of two-position marginals for $n\ge2$. The preceding distance formulas hold exactly with
$$
 g_n^{(2)}=\frac{\lfloor n^2/4\rfloor}{\binom n2},\qquad g_\infty^{(2)}=1/2.
$$
Indeed, the two letters must straddle $p$. The balanced split maximizes such pairs and repeating the two letters with balanced counts attains the bound.

For a pair from **three** factors the cut at $X^{1/3}$ gives another test. In any family of at least $c_*M$ triple sites for a fixed $c_*>0$ under [the size assumptions](#zero-setting), all but $O(M/L^2)$ triples straddle the cut by [the single-strip estimate](#ZERO.THM003) at $K=1$. Here $H=X-p-2$, $L=\log H$ and $M=H/L^2$. Two of the three pairs in a straddling triple cross it. Thus the distance of this pair law from infinite exchangeability is at least $1/6-O_{c_*,\epsilon}(L^{-2})$.

Even four positions cost a positive amount bounded away from zero in this last experiment. Subtract the true mean log factor and clip the result to $[-L,L]$, calling the new variable $Z$. Clipping leaves the observed factors unchanged for large $p$ since they lie between $X^{1/4-\epsilon}$ and $X^{3/4+\epsilon}$. Under every exchangeable list of length four the expected value of
$$
 (Z_1^2+Z_2^2)/2+3Z_1Z_2
$$
is nonnegative by squaring the sum of all four variables. Under the observed law it is $-\operatorname{Var}(Z_1)/2+O(1)$ by [the correlation identity](#ZERO.COR001), and $\operatorname{Var}(Z_1)\asymp L^2$. The range of the displayed test is at most $8L^2$. Dividing the expectation gap by this range proves the claim. The exact distance $1/2$ at length four in FACT.THM001 concerns the **whole triple** on a good family.

## How much negative mass is needed?

Probability mixtures cannot give probability one to an event to which each component gives at most $g_n<1$. Allow signed coefficients and require exact representation. Following [the binary experiment](#FTR.LEM001), define
$$
 \nu_n(P)=\inf\left\{\sum_{\lambda_j<0}(-\lambda_j):
                    P=\sum_j\lambda_jQ_j,\quad Q_j\in\mathcal E_n\right\}.
$$
Every such representation has total mass one. Its sum of absolute coefficients is one plus twice the negative mass. A payoff with absolute expectation at most one under every comparison law has absolute expectation at most this sum under $P$.

For the pair straddling $p$ the answer is $1/g_n^{(2)}-1$. The event gives the lower bound by charging only positive coefficients. In the balanced construction divide by $g_n^{(2)}$ and subtract the excess diagonal law, a mixture of constant lists.

For three factors the good-event bound at infinity gives only $1/g_\infty-1=7/2$. We will prove that the correct answer is **four**. The mixed triples that must be subtracted explain the difference.

## FACT.LEM002 · The correction when three does not divide the length

For a fixed list of $n$ positions write $K$ for its number of good unordered triples. Let $s_i$ be the number of entries close to entry $i$, **including itself**. With $a,b,c$ as in [the list bound](#FACT.LEM001), put
$$
 \lambda=n(1/a+1/b+1/c)-3,\qquad
 J=\sum_i s_i(n-s_i).
$$
Then
$$
 \boxed{\quad \lambda K\le J\le n\lfloor n^2/4\rfloor .\quad}
$$
In a balanced list made from one good triple the left inequality is equality. Here $\lambda=6$ when $3\mid n$ and $\lambda=6+2/(a(a+1))$ otherwise. This small correction changes the exact signed price even at length five.

**Proof.** The upper bound holds term by term. To prove the lower bound minimize $J-\lambda K$ over multiplicities of total $n$ on the given alphabet, taking the smallest support among minimizers. Merge any two close letters by moving copies from one to the other. The number of good triples varies linearly since a good triple cannot contain both. The two letters' own neighbourhood sizes stay fixed, hence their combined contribution to $J$ varies linearly. For each other letter its neighbourhood size varies linearly, so its contribution is concave. A minimum at an endpoint would remove a letter. Thus all different letters on this support are far apart.

With multiplicities $w_i$ on this reduced support, $J$ is the sum over unordered pairs of different letters of $w_iw_j(w_i+w_j)$. A pair has at most one good completion by the width of $I$. If three weights $u,v,w$ form a good triple, their three pair contributions total
$$
 6uvw+u(v-w)^2+v(u-w)^2+w(u-v)^2 .
$$
Thus $J\ge6K$. For support size three with a good triple the ratio $J/K$ is $n(1/u+1/v+1/w)-3$, minimized by balanced integers by convexity. Smaller supports have $K=0$.

For support size at least four we show $J-6K\ge n$. Say a letter is full if every other letter occurs with it in a good triple. **At most one is full.** Otherwise remove two full letters and their common third. Each removed full letter induces a perfect matching of the remaining letters by completing its incident triples. For a fixed letter the sums of logs in these matched pairs all lie in an interval of width $h$. The smallest must match the largest, since otherwise the pair containing the largest exceeds the pair containing the smallest by more than $h$. Repeating gives the unique matching in reverse order. Thus the two matchings coincide on the nonempty remainder, giving a pair two completions.

With no full letter the uncovered pairs contribute at least $\sum_i w_i^2\ge n$, since each letter has an uncovered neighbour of weight at least one. With one full letter of weight $u$, the support size is odd and at least five. Each other letter misses at least two neighbours because its covered neighbours come in pairs. This gives at least $2(n-u)$, enough for $u\le n/2$. For $u>n/2$, take an incident triple with other weights $v,w$. Since $v+w\le n-u-2$, the two terms
$$
 v(u-w)^2+w(u-v)^2\ \ge\ (2u-v-w)^2/2\ \ge\ (u+2)^2/2\ \ge\ n
$$
suffice. Finally $(\lambda-6)K\le n$ by the [balanced bound](#FACT.LEM001). Indeed when $n=3a+1$ or $3a+2$ its upper bounds are $2a$ or $2(a+1)$ respectively. This proves the claim. ∎

## FACT.THM002 · The exact signed price for every length

In the comparison list with three balanced multiplicities define $r_n$ to be the probability that three draws without replacement show exactly two different letters. Define $\theta_n$ to be that probability in a list with just **two** balanced multiplicities. Write
$$
 H_n=\binom n3,\qquad C_n=\lfloor n^2/4\rfloor,\qquad
 r_n=\frac{\binom a2(n-a)+\binom b2(n-b)+\binom c2(n-c)}{H_n},
 \qquad \theta_n=\frac{3C_n}{n(n-1)} .
$$
Set
$$
 \eta_n=\frac{r_n}{g_n\theta_n},\qquad \eta_\infty=4.
$$
Thus $\eta_3=0$, $\eta_4=1$ and $\eta_5=5/3$. For an exchangeable law supported on good triples the minimum negative mass is $\eta_n$. There is a useful stronger version. Mix such an exchangeable law with any law of constant words $(q,q,q)$. If $u$ is the fraction of triples with three different letters then
$$
 \boxed{\qquad \nu_n(P)=u\,\eta_n .\qquad}
$$

**Constructing the representation.** Given a good triple, use three comparison laws. In the first make the balanced three-letter list. In the second choose two letters uniformly and make their balanced list. In the third choose a single letter uniformly and repeat it. Always randomize the assignment of multiplicities and shuffle the list. Use respective weights
$$
 1/g_n,\qquad -\eta_n,\qquad 1-1/g_n+\eta_n .
$$
Conditional on any of the patterns of multiplicities, the respective laws agree whenever defined, by the symmetries of letters and positions. The three-distinct contribution has mass one. The two-distinct contributions cancel because $r_n/g_n=\eta_n\theta_n$. Total mass one then cancels the constant words as well.

The last coefficient is nonnegative. At three it vanishes. At $n\ge4$ compare the probability of three equal letters with that of exactly two equal letters. For each multiplicity $j\ge2$ in the first list their contributions have ratio
$$
 \frac{\binom j3}{\binom j2(n-j)}
 =\frac{j-2}{3(n-j)}\le\frac{n-4}{3n}\le\frac{1-\theta_n}{\theta_n}
$$
since $j\le n/2$ and $C_n\le n^2/4$. Thus $1-g_n-r_n\le r_n(1-\theta_n)/\theta_n$ as required.

At infinity use independent repetitions, uniform on the chosen three, two or one letters. The weights become $9/2,-4,1/2$. Average the construction over the sampled triple. Constant words can be represented directly with positive mass. These constructions give the upper bound. In particular any law with three distinct letters in random order has a representation of negative mass at most four, even without the good condition.

**Proving that every subtraction is needed.** On a word of three letters let $G$ indicate a good triple, $B$ indicate that some pairs are close and some far, and $D$ be the fraction of its three pairs that are far. Consider
$$
 f_n=1+\frac{2H_n}{n C_n}
          \left(\lambda G-2B-\frac{6D}{n-2}\right).
$$
In a uniform sample of three different positions from a fixed list,
$$
 H_n\mathbb E(2B+6D/(n-2))=J .
$$
Indeed, a mixed triple has two vertices seeing one near and one far neighbour, giving $2H_n\mathbb E B=\sum_i(s_i-1)(n-s_i)$. A far pair occurs with $n-2$ possible third positions, giving the remaining $\sum_i(n-s_i)$. By [the correction lemma](#FACT.LEM002),
$$
 \mathbb E f_n=1+\frac{2}{n C_n}(\lambda K-J)\in[-1,1].
$$
The same holds for any exchangeable list by averaging. The three balanced constructions have expected payoffs $1,-1,1$ respectively. In the two-letter case $K=0$ and $J=n C_n$. Hence the signed combination gives $1+2\eta_n$ on a good triple, while a constant word pays one. The absolute coefficient sum must be at least $1+2u\eta_n$.

On an infinite list take the limit of the same payoff inequalities on finite prefixes. The limiting test is
$$
 f_\infty=1+8G-\tfrac83 B .
$$
It pays nine on good triples and one on constant words. This also proves optimality when the comparison is restricted to mixtures of independent repetitions with a common distribution in each component. ∎

**Uniform error rule.** Allow a probability $\delta$ of triples with different letters that fail the good test. Keep $u$ as the total probability of three distinct letters. The upper construction still applies. The payoff is at least $-5/3$ everywhere. Indeed when $B=1$ at most two pairs are far, giving the lower bound $1-2/\theta_n$, and when $B=0$ the subtracted term is no larger. Since $\theta_n\ge3/4$ this suffices. As $\eta_n\le4$ by restriction from infinity, the total loss in expected payoff is at most $(32/3)\delta$. Thus
$$
 0\le u\eta_n-\nu_n(P)\le(16/3)\delta.
$$
The [finite checks](#factor-payoff) compare the two payoff extremes, the signed coefficients and the probabilities of individual words.

## FACT.THM003 · An exchange experiment that recovers the variance

Fix the physical filter, an arbitrary history $\mathcal P$ and the whole window or any one of its subvolumes. Write $N$ for the remaining population, $T$ for its twins, $t$ for the number of triple sites and $A$ for the total number of incidences of labels on remaining sites, formerly $A_1$.

**Draw an incidence uniformly.** Record the label first. At a triple site follow it by the other two labels in random order. At a singleton repeat the same label twice more. This time we want a record of the *strikes*, so the large cofactor stays out. Every triple site supplies three tickets to the draw, a singleton one ticket and a twin none. Each of the six orders of a given triple has probability $1/(2A)$. Call the law of the word $P$.

**Mark the sites before any strikes.** Within each mark, require the triples to be good for a common strip. The strip may vary with the mark. A sufficiently narrow strip per triple always works because the factors are distinct. Constant words can go in any class. The mark $J$ stays fixed under permutations of positions. For each nonempty class take the least negative mass for its observed law separately. Set
$$
 \bar\nu_n=\sum_j\Pr(J=j)\nu_n(P_{\,\mid J=j}),\qquad 4\le n\le\infty .
$$
Each comparison may use the full alphabet. In particular we impose no strip restriction on the longer list. Then
$$
 A\bar\nu_n=3t\eta_n,\qquad
 \boxed{\quad N\Delta_{\mathcal P}=3T=3(N-A)+\frac{2A\bar\nu_n}{\eta_n}.\quad}
$$
Here the subscript on $\Delta_{\mathcal P}$ denotes the history as in [the variance identity](#ZERO.THM001). When $A=0$ the unnormalized cost is zero and $N=T$. On the empty population only the unnormalized sums are defined.

**Proof.** Each class with $A_j$ incidences and $t_j$ triple sites has fraction $3t_j/A_j$ of three-distinct words. Apply [the exact signed formula](#FACT.THM002) within that class, then multiply by $A_j$ and sum. There are $A-3t$ singletons, so $T=N-A+2t$. Removing whole rows leaves the hypotheses true. This proves both formulas after every history. ∎

At infinity a void therefore requires exactly $A\bar\nu_\infty=6(A-N)$. If we erase the marks, pooling the separate representations gives $\nu_n(P)\le\bar\nu_n$. Thus the strict inequality
$$
 2A\nu_n(P)>3\eta_n(A-N)
$$
would certify a twin at this address. An estimate of the cost using the struck rows alone still has to beat a threshold involving **all** the rows.

This is where the three FINOGA questions meet. Which permutations are allowed? They exchange positions **within** the observed word. How far does exchangeability continue? Each marked triple costs one negative unit at four and four at infinity. What is conserved? After subtracting the incidence count with the indicated coefficient, the result is $3T$ at either length. The unnormalized terms add on disjoint pieces of a volume. Two histories can contain the same rows, so adding their charges as if they were disjoint would count them twice.

## FACT.COR001 · Very little information suffices to keep the marks

Use the [large-window hypotheses](#zero-setting). Give constant words and all good triples for $I=[\log X-\log L,\log X]$ a common default mark. There is a choice of the remaining marks such that, uniformly over histories and subvolumes,
$$
 0\le A(\bar\nu_n-\nu_n(P))\ll_\epsilon M\frac{\log L}{L},
 \qquad A\,\mathcal H(J)\ll_\epsilon M\frac{(\log L)^2}{L}.
$$
The entropy is in nats. The zero-mass convention applies again. In particular these are absolute bounds even if few sites remain.

**Proof.** The proof of [the factor estimate](#ZERO.LEM001) bounds the number below $X/L$ by $O_\epsilon(M/L)$ and the number containing a specified pair $q,r$ by $O_\epsilon(M/(qr))$. For each $q$, primes $r$ within log distance $\log L$ occupy $O(\log L)$ intervals of unit log width above $z/e$. Prime counting gives reciprocal mass $O_\epsilon(1/L)$ per interval. Sum over $q$ using $\sum_{z<q\le p}1/q=O_\epsilon(1)$. Thus the number $E$ of nondefault incidences is $O_\epsilon(M\log L/L)$. Apply the uniform error rule in [the signed theorem](#FACT.THM002) with $\delta=E/A$.

To keep actual strips, let $k$ be the least integer $\ge0$ such that the smallest pairwise log gap exceeds $2^{-k}$. Mark each exceptional triple with
$$
 (k,j),\qquad j=\lfloor 2^k\log(X/m)\rfloor .
$$
Each marker gives a strip of width $2^{-k}$. For a log distance $u\le1$ the reciprocal sum of **distinct** neighbours of $q$ is also $O(u)$. Indeed count the nonzero integer offsets of size at most $2qu$ and use $r\ge q/e$. For $i\ge1$ this gives $O_\epsilon(M\min(1/L,2^{1-i}))$ incidences with $k\ge i$ on exceptional rows. Summing over $i$ gives total $k$ of order at most $M\log L/L$.

The binary decision to leave the default costs at most $E\log(eA/E)$ in total, interpreted as zero for $E=0$. Encode $k$ in unary and then $j$ in $O(1+k+\log L)$ bits since $\log(X/m)\le\log X$. As $A=O_\epsilon(M)$ this gives the entropy estimate. ∎

For a second construction keep the default strip. On the exceptional triples pad every prime to the bit length of $p$ with leading zeros. Record a digit position separating one prime from the others, the value of its lone bit and a second digit position separating the remaining two. Use the first possible position at each step. Each mark gives one colouring of the entire alphabet. Give the first colour to every letter with the lone value in the first position and split the rest by their bit at the second. Map the three colours to letters with logs $0,2,4$. Each exceptional triple now has all three colours and is good for $[5,6]$. Applying the payoff to the colours gives the lower bound on the original alphabet and the original signed construction still works. This takes at most twice the square of the bit length of $p$ exceptional marks.

**Back to the shell.** Under a void, [the fixed shell](#ZERO.COR002) has at least $cM$ sites of one fixed degree throughout the stated reciprocal budget. For singletons the [two actual factors](#FACT.PROP001) have infinite extension costs $1/2$ in variation and $\log 2$ in relative entropy. For triples alone the failure fraction is $O_{c,\epsilon}(\log L/L)$. By [the distance formulas](#FACT.THM001) and the signed bound the respective costs approach $7/9$, $\log(9/2)$ and four in negative mass, uniformly over those histories. At length four the limits for whole triples are $1/2$, $\log 2$ and one. The shell can be chosen before the history. Shells from different anchors may overlap.

## FACT.PROP002 · Erasing a mark can save negative mass

Return to [ninety-seven](#FACT.EX001). When both the site among **all ten** triple sites and the order of its factors are uniform, the two positive distances still have their exact values for every length. Yet the minimum negative mass at infinity is at most $4-23/2520$, strictly smaller than on the five selected triples.

**Positive comparison.** Use membership in the ten triples as the event. In the least-support argument of [the list bound](#FACT.LEM001), a support of size at least four would require every letter to occur in at least two triples on that support. Delete all letters occurring only once. The remaining triples are
$$
 (13,17,23),\quad (11,13,41),\quad (11,17,37),\quad (13,17,41).
$$
Deleting 23 and 37 leaves only two triples. Deleting 11 and 17 leaves none. The balanced bound therefore applies to this event. The construction attaining it is unchanged.

**Signed comparison.** Write $C_S$ for three independent uniform draws from the set $S$, using subscripts without braces. Start with the signed construction for each triple averaged over the ten. Put $(a,b,c,d)=(13,41,11,17)$. Write $U$ for three independent draws from these letters with probabilities $(1/3,1/3,1/6,1/6)$ and $W_{ij}$ for draws from $i,j$ with probabilities $8/15,7/15$. The following signed law vanishes on every word.
$$
\begin{aligned}
0={}&U-\tfrac12(C_{abc}+C_{abd})-\tfrac14(C_{acd}+C_{bcd})+\tfrac19 C_{cd}\\
&+\sum_{i\in\{a,b\},\,j\in\{c,d\}}
       \left(\tfrac23 C_{ij}-\tfrac{125}{224}W_{ij}\right)\\
&+\tfrac1{84}(C_a+C_b)-\tfrac5{144}(C_c+C_d).
\end{aligned}
$$
For verification the terms through the four triples cancel the distinct words. They leave $0,-1/72,-1/108,-1/54$ on $aab,ccd,iij,ijj$ respectively. The pair terms cancel these and leave $-1/84,5/144$ on $aaa,ccc$. Symmetry gives every other word. The [exact calculation](#factor-extension) checks all 64 entries.

Add one fifth of this zero law. The triples $abc,abd$ are present, $acd,bcd$ absent, and all six pairs occur. Each original triple contributes $27/60$ on its triple, $-8/60$ per pair and $1/60$ per letter. Thus no positive coefficient becomes negative and the uniform pair coefficients stay nonpositive. Negative mass falls by
$$
 \frac15\left(\frac19+4\left(\frac23-\frac{125}{224}\right)-\frac12\right)
 =\frac{23}{2520}.
$$
This proves strict saving without claiming the minimum. The example also gives strict saving for the full incidence law, since one can mix the improved triple representation with the unchanged constant words. ∎

## FACT.EX002 · An invisible row changes the answer

Use [the two intervals at twenty-three](#ZERO.EX001). Before any strike both have $A=5$, $t=1$ and the same law on recorded words. The negative masses are $3/5$ at four and $12/5$ at infinity. Both lengths give a contribution of six to the conserved sum. On $349$ through $419$ the other term is $3(3-5)=-6$. Add centre $420$ and the other term becomes $3(4-5)=-3$. The answer changes from zero to three. Strike five and the only remaining incidence is at $402$. The difference of three survives.

<!-- factor-lab -->

On the complete example at ninety-seven, $A=132$ gives $\bar\nu_\infty=10/11$. The result is $3(299-132)+60=561$. The comparison uses explicit locations. A proof at unbounded cutoffs would have to control the number of rows invisible to the draw, or obtain a strict bound against the threshold by other means.

## What changes when a draw is added?

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [Five centres](#chart-fact-five) | Physical window at 97 | Ten triples | Integers | One strip and separated factors | Five good triples |
| [Good lists](#chart-fact-lists) | $n$ positions | Balanced sizes | Triples | Count good subsets | At most $abc$ |
| [Positive distance](#chart-fact-tv) | Good triples | Longer list | Probability and nats | Extend to $n$ | $1-g_n$ and $\log(1/g_n)$ |
| [Two draws](#chart-fact-pairs) | One positive degree | Ordered at random | Probability | Cross a cut | Exact for singletons |
| [Correction](#chart-fact-round) | Integer list | Neighbour counts | Pairs per position | Allow repeats | $\lambda K\le J$ |
| [Signed distance](#chart-fact-signed) | Good and constant words | Longer list | Negative mass | Exact representation | $u\eta_n$ |
| [Variance](#chart-fact-variance) | All histories | Marked incidences | Unnormalized | Restore $N-A$ | Exactly $3T$ |
| [Marks](#chart-fact-marks) | Residual population | One default | Nats | Encode exceptions | Total $O(M(\log L)^2/L)$ |
| [Erasure](#chart-fact-erase) | Ten triples at 97 | Product cubes | Negative mass | Pool marks | Save at least $23/2520$ |
| [Boundary](#chart-fact-boundary) | Two intervals at 23 | Same incidences | Rows | Add one twin | Excess sum rises by three |
