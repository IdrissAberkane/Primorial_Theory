# Where did Maxwell’s demon park the missing spectra?

Take any thirty consecutive integers. Test each integer and its neighbour two steps ahead for divisibility by 2, 3 and 5. Exactly three pairs pass. Now add 7. Can it strike all three?

One new prime has given us two forbidden residues. Whether two residues suffice depends on **where the three survivors stand**. Their number alone has stopped answering the question. On a shorter interval even a perfect mirror can hide complete extinction.

This is the starting point of **Primorial Theory**. A complete block gives exact balance, called Haar measure. We want to know how much balance arithmetic forces on a chosen part of the block. The part may be a short interval, an arithmetic progression, or a region whose boundary we can measure. The observation may be as precise as a single prime pair.

Suppose Maxwell’s demon has crowded every eligible spectrum elsewhere. Follow the missing mass. Which exchanges of the observations still leave their joint probabilities unchanged? Which quantities are conserved? Which permutations of the arithmetic addresses are possible? These are the three questions of **[FINOGA](#finoga)**, named for **de Finetti, Noether and Galois**.

Start with eighteen places. Then [return to thirty](#FINOGA.EX001) to see why the answer changes.

## From perfect Haar to micro-Haar {#micro-haar}

Write the residues of an integer side by side, one for each of a finite list of pairwise coprime moduli. This is its **spectrum**. Multiply the moduli to obtain the **CRT master modulus** $M$. In any $M$ consecutive integers the Chinese remainder theorem gives each spectrum exactly once. Uniform counting on this product is Haar measure. Mark a nonempty set $E$ of eligible spectra. Every mark occurs once, so conditioning on eligibility gives uniform counting on $E$. The marks can have very unequal gaps in integer order.

On the wheel through seven, $M=2\cdot3\cdot5\cdot7=210$. Mark a start $n$ when neither $n$ nor $n+2$ is divisible by any of the four primes. At 2 the forbidden residues $0,-2$ coincide. The four axes leave $1\cdot1\cdot3\cdot5=15$ marks. Read the eighteen integers from 72 through 89. **All fifteen marks are elsewhere.** The other 192 sites carry fifteen marks against a mean of $96/7$, exactly the surplus of $9/7$ missing from our eighteen. The next eighteen integers contain two.

<!-- wheel-lab -->

**Can we find all the empty windows by exchange alone?** Keep the eighteen places together and try every launch. Exactly 24 launches miss every mark. For each pair of launches 105 apart, hide which launch we used. Keep its yes-or-no answer and place its parity beside an independent fair bit. Would exchanging the two bits change the joint law? It would precisely when the two launches give different answers. Do the same at five, in groups of launches 42 apart. Given the total 24, [just these two lists of changes](#ANSWER.EX002) locate every failure. This is how de Finetti’s question can recover the geography of a missing population.

The same test becomes a test of primality when both endpoints lie in the **Legendre window** $(p,p^2]$ and the wheel uses all primes through $p$. Each composite there has a prime factor at most $p$. Choose *The prime test* above. At $p=7$ the forty starts $8,\ldots,47$ give $11,17,29,41$. If we label a pair by its centre $c=n+1$, these are $12,18,30,42$ and the forbidden residues become $\pm1$. [The change of coordinates](#PARK.PROP002) preserves the two endpoints.

As $p$ grows, the window occupies a vanishing fraction of the full primorial block. **Micro-Haar** asks how closely a specified observation on such a small volume follows its Haar prediction. At one prime the counts on an interval differ by at most one. At full resolution uniform sampling on $L<M$ consecutive sites misses $M-L$ addresses, giving [total variation](#TENSOR.THM003) $1-L/M$. The twin test asks about just one event. The answers at these three resolutions can be very different.

## The same experiment on any volume {#demon-model}

An arithmetic volume can be a list of integers, a progression, or paths with weights. Give each address $x$ weight $w_x\ge0$ and a spectrum $s(x)$. Keep repeated visits if the experiment counts paths. With total weight $W>0$ and Haar fraction $d=\#E/M$, write

$$
 S=\sum_x w_x\mathbf1_E(s(x)),\qquad D=S-Wd.
$$

Under one uniform translation of **all** the spectra, each address passes with probability $d$, so the mean is $Wd$. If only a subgroup moves, [use the accessible classes](#TENSOR.COR001) to compute the mean instead. A void costs the entire mean. On a partition of one complete block with unit weights, the signed discrepancies sum to zero. This is the first [parking constraint](#chart-parking-11).

The demon is a way of reasoning backwards. In a placement problem we specify which moves it may make. In a question about actual integers we keep the order, labels and origin fixed and **assume the failure**. A last twin pair would force $S=0$ on $p<n\le p^2-2$ for every sufficiently large prime $p$. For the [twin problem](#chart-twins) it suffices to prove $D>-Wd$ there for unbounded $p$. A small fraction of empty translates could still include [the prescribed origin](#chart-null).

**How much information reaches a particular interval?** On the forty starts of the prime test at seven, report how many starts pass each single prime and each pair of primes. Hide the starting point. Among forty consecutive sites those ten numbers [guarantee at least three surviving pairs](#FINOGA.EX002). Among forty arbitrary sites the very same numbers allow zero. This is a place where counting, exchangeability and integer order have to work together.

## How the constraints reinforce one another {#shuttles}

At 72 the two starts left by the tests through five are 77 and 89. Move from each start to its centre by adding one. Modulo seven the centres are $1$ and $-1$. Exchanging them preserves the law of a fair draw. Seven strikes **both**. Change the centre of reflection by just one tick and that exchangeability breaks. [Measuring the break](#FINOGA.THM001) turns symmetry into a bound on the loss.

A **shuttle lemma** carries a constraint from one observation to another. Follow the empty window at 72 through three such steps.

1. **From a void to a missing intersection.** The tests at 2 and 3 leave $77,83,89$. Adding 5 leaves $77,89$. Adding 7 instead leaves $83$. The two lists have no start in common. With $B=\{2,3\}$, let $S_B$ count the starts passing those axes and $S_{B5},S_{B7}$ the two refinements. A void forces $S_{B5}+S_{B7}\le S_B$. The [Haar means](#FACE.THM002) go the other way by $9/5+15/7-3=33/35$. At least one of the three absolute errors must reach $11/35$.
2. **From counts to order.** Minimize the largest absolute count error over the fourteen nonempty proper subsets of the four primes, still requiring a void of mass eighteen. The minimum rises from [11/35 for divisible weights](#chart-face-weights) to [4/5 for whole observations](#chart-face-integral) to [8/7 for consecutive integers](#chart-face-ordered). Each condition narrows the set of possibilities. Only starts 72 and 119 attain the last minimum.
3. **From order to information.** Of 210 equally likely starts, [24 give a void](#chart-phase). Of those 24, only two minimize its visibility. The [conditional price](#chart-quiet-void) in bits gives
   $$
   \log_2(210/24)+\log_2(24/2)=\log_2 105.
   $$
   Repeating the second test after it has passed adds zero bits.

The three minima measure the same error under successively tighter rules. The two logarithms measure successive restrictions under one law. That is why we **tighten** the first bounds and **add** the second costs.

**What reaches the actual window?** At each odd prime the twin strike has the same two forbidden ticks. [Two particular mirrors](#FOLD.THM001) turn their excess into a signed boundary sum. We can bound that sum by the two exchange costs, or use the average over all pivots. On the [physical window at 23](#FOLD.EX001), the average alone guarantees six pairs and the two mirrors alone guarantee seven. Choosing the better bound at each step guarantees nine. They price the same loss, so we take the smaller price before passing it on. At 41, [splitting the votes into two groups](#FOLD.EX003) before we choose the cheaper reading raises the guarantee from 23 pairs to 24.

## Three questions to keep beside the proofs {#reader-key}

* **What moves?** A start $n$ and its centre $n+1$ specify the same pair. A phase moves the whole list together. A pivot $t$ reflects one residue $x$ to $2t-x$. A permutation of observed answers can leave all the sites in place.
* **What is being measured?** $S$ counts passes, $W$ counts weight and $D=S-Wd$ measures surplus against density $d$. Divide by $W$ to compare probabilities. Total variation, or TV, is the largest absolute probability change of a single event. A [signed mixture](#transport) represents the answer law by weighted models. Even perfectly exchangeable finite answers can require negative weights.
* **What stays visible?** Name every retained label. An exchange that preserves the answers can fail as soon as we keep a [prime name](#partners), a [timing](#chart-timing-swap) or a [height](#LAUNCH.THM001). In each case compare both orders with that label still attached.

## A census of the layers {#layer-census}

**Where can mass go?** [Noether](#CH13.THM001) keeps the total in each connected component of the allowed moves. [Peano](#CH02.THM001) leaves only rotations if every directed successor is preserved. Fix zero as well and the placement is unique. [The Euclidian layer](#TENSOR.THM002) divides the length by each period. Only the unfinished turn can contribute an error. [Gauss–Green](#chart-ch14-59) reads a deficit as net flow across the boundary. Routing the loss of $9/7$ on our interval through two end edges forces at least $9/14$ across one of them.

**Which tests see it?** The [divisor hypercube](#CH23.PROP013) records what each subset of prime axes sees. One interaction can appear on many faces. [Chinese chains](#TARIFF.PROP004) let us follow the same binary choices on several axes. Appending a bit $b$ acts by $x\mapsto2x+b$, a permutation on each odd clock, while parity is fixed by $b$. [Galois](#CH25.LEM025) can restrict the clocks themselves. For a prime divisor of $F_p$ at prime index $p>5$, the Frobenius map fixes or exchanges the roots of $X^2-X-1$. This determines which of two progressions contains the divisor. [Ramsey](#chart-ramsey-six) asks what every colouring must reveal. In two colours on the edges of six vertices, at least two triangles are monochromatic. Their locations are free.

**Which exchanges survive?** For [Bruno de Finetti, the Galois of Mixingness](#galois-of-mixingness), exchangeability concerns the **joint law**. On this wheel a walk remembers the distances between trials. Independent draws with replacement from one hidden window let us permute the trials freely. The [limiting hit frequency](#exchangeable-limit) survives every such permutation. Its mass at zero gives the [fraction of empty windows](#chart-empty-law).

**What did we learn?** [Price the next observation](#CH23.THM019) given what is already known. [Gödel coding](#CH23.THM021) puts a word at an integer address. Requiring that word to execute there adds a [compatibility test](#CH23.THM022). [Kolmogorov](#TENSOR.PROP002) asks how short a description suffices with the decoding rule specified. Even a very short rule can single out a whole half of a wheel.

**What changes when words generate the volume?** A [μ-arithmetic](#CH03) gives $\mu$ unary moves, each with a domain of legal inputs. A count of paths and a count of distinct endpoints can differ. [ACV quasicrystallinity](#CH07.THM010) shows why the choice matters. Index consecutive B sites along a V ray one step apart. At each site repeat the word VVA to the [first non-B colour](#CH07.PROP005), A or C. At lag $3^m$ the limiting fraction of disagreements is $2/3^{m+1}$. Exact coverage of ternary phases coexists with nearly repeating colours at arbitrarily large lags.

A general shuttle connects several of these readings. For an affine observation on a lattice, [push the signed boundary through the observation](#CH23.THM033). When the induced moves connect all children of a uniform reference split, [bound the conditional error](#CH23.THM032). Repeat inside each observed history and [combine the losses with their actual weights](#CH23.THM031). Disconnected orbits require their own mass comparison. A [common cut](#chart-ch23-255) can invalidate multiplication of separate estimates.

## Change the eligible event, keep the question {#adapters}

**[Mersenne](#chart-mersenne) and [Fibonacci](#chart-fibonacci) primes.** The direction of the test reverses. For prime $p>5$, take $N_p=2^p-1$ or $F_p$. Test primes $\ell\le\sqrt{N_p}$ in the classes $1$ or, respectively, $\pm1$ modulo $2p$. Count those dividing $N_p+2pt$ with one shared CRT address $t$. The [Haar mean](#CH25.PROP019) is $\lambda_p=\sum_\ell 1/\ell$. A last prime in either family would force **at least one divisor hit** at $t=0$ on every sufficiently late prime index in that family, an excess of at least $1-\lambda_p$. For example $F_{19}=37\cdot113$ needs the minus class since $37\equiv-1\pmod{38}$. Compare [four decisions at zero](#INDEX.EX001). At a [shared prime](#INDEX.EX002), two hits can cost more to assign to distinct witnesses. Count each success [once](#MATCH.THM001), then ask [how many assignments](#ORIENT.THM001) it supports.

**[Odd $k$-multiperfect candidates and the Mersenne Forest](#forest).** Fix an odd $N=\prod_i p_i^{e_i}>1$ and an integer $k\ge2$. The equation $\sigma(N)=kN$ says that the sum of all positive divisors is $kN$. Freeze the exponents and test this equation modulo new [prime divisors of repunits](#MF.PROP001) $r\nmid kN$ with $r-1\ge2\min_i e_i$. In each column at most half the unit tuples pass. Under the CRT product law across $L$ distinct columns the [joint fraction](#MF.THM004) is at most $2^{-L}$. A [solution](#chart-forest-5) would make **the same tuple** pass every column. A shrinking fraction alone cannot [exclude that tuple](#chart-forest-8). On the inside, [retain the same digits](#MF.THM006) to check the valuation and the unit. On the outside, [keep just one residue](#MF.THM021) of a random divisor. In both tests the symmetry depends on exactly which answers travel together.

**[Robin’s inequality](#robin).** At $10080$ two reports on the same address each win alone 103 times in 311 retained trials at [the balancing rate](#HARM.EX001). With no further information their order is exchangeable. Keeping just the divisibility bit at three reveals a displacement of $128/311$. Now use [the rate set by the size of the integer](#HARM.THM007). Even after shuffling the reports, the [least signed cost at four positions](#HARM.THM009) decides the strict comparison at that integer. Requiring it at every integer above 5040 is equivalent to RH.

**[The strong Primorial Conjecture](#chart-trials).** Can every mathematical question be expressed as a negentropic constraint on an arithmetic volume or a filtration of such volumes? For example, forcing support into an event of Haar mass $u>0$ costs at least $-\log_2 u$ [bits of relative entropy](#chart-ch25-3). The challenge is to derive the trials from the objects, tests and symmetries **before knowing the answer**. Joint tests must retain a common address, refinements must preserve earlier readings and the [order of limits](#chart-order) must recover the assertion. [Chapter 27](#CH27.CONJ001) proves a finite transitive case. The general construction remains open.

**See two layers do more together.** On [six actual centres](#FTR.PROP002), each of two methods gives an upper bound too large to exclude a void. Choosing the sharper bound at each of two primes brings the cost down to $5/6$ of the threshold. This time the combined argument forces a surviving pair.

[Test the two mirrors](#finoga), [meet the Giants](#giants), [read the first discrepancy chart](#blowout) or [begin with Euclid](#foreword).
