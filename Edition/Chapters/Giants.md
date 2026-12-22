# The Giants

Point to eighteen consecutive places on the wheel and I can count their marks. Hide those same places from me. Let me draw from them as often as I like, hearing only “hit” or “miss”. **How much of the demon’s work can I discover from the answers alone?**

## Bruno de Finetti, the Galois of Mixingness {#galois-of-mixingness}

<div class="giant-voice">
<p lang="fr">« le cas où la probabilité ne dépend pas de l’ordre des épreuves »</p>
<p>“The case in which the probability does not depend on the order of the trials.”</p>
<p><a href="https://www.numdam.org/item/AIHP_1937__7_1_1_0.pdf#page=29">Bruno de Finetti, <i>La prévision</i> (1937), p. 28</a> · translated from French</p>
</div>
<figure class="giant-portrait"><img src="../Portraits/DeFinetti.jpg" width="1015" height="1277" alt="Bruno de Finetti in profile, facing right and gesturing with both hands."><figcaption>Bruno de Finetti, June 1979. Photo courtesy of Fulvia de Finetti. <a href="https://imstat.org/wp-content/uploads/Bulletin36_3.pdf#page=7"><i>IMS Bulletin</i>, April 2007, p. 7</a>. Fair use for historical commentary.</figcaption></figure>

I call de Finetti the **Galois of Mixingness** because he teaches us to look for what a permutation cannot erase. Galois asks which permutations of the roots respect the arithmetic. De Finetti asks what we can recover about a law when every finite permutation of the trials respects it. Here the exact word is **exchangeability**.

That opening phrase, “the case in which”, matters. The same wheel lets us conduct two experiments. Only one of them allows every exchange.

In **FINOGA** I think of de **Fin**etti as the **Galois–Noether of exchangeability**. With **Ga**lois we identify which permutations are allowed. With **No**ether we look for what they conserve. De Finetti goes a step further for an infinite sequence of yes-or-no trials. Once the law permits every finite exchange, he tells us the form of every joint probability and how to recover the hidden bias from the answers themselves.

Arithmetic hands us a perfectly balanced population on a complete block. It also hands us an order in which to visit that population. We can now [watch a single prime break an exchange](#GIANT.COR001), even as the mirror of the entire wheel survives.

## One wheel, two readings {#giant-readings}

Keep the [fifteen twin starts](#lab) modulo 210. Choose a uniform starting point $U$ once and hide it. Write $e(n)=1$ when $n,n+2$ both pass the primes through seven, and zero otherwise.

**Walk.** Read $X_j=e(U+j)$ in order. Shifting every index together leaves the joint law unchanged. Each site passes with probability $1/14$. Yet

$$
 \Pr(X_0=X_2=1)=0,\qquad
 \Pr(X_0=X_6=1)=\frac{3}{210}.
$$

The first pair would require $U,U+2,U+4$ to avoid zero modulo three. They occupy all three classes. For the second pair the four numbers $U,U+2,U+6,U+8$ leave respectively $1,1,1,3$ choices for $U$ modulo $2,3,5,7$. The [joint CRT count](#chart-ch27-11) gives the three starts $11,101,191$. Exchanging coordinates 2 and 6 changes a probability by $1/70$. Translation symmetry has survived. [Exchangeability has failed](#chart-wheel-swap).

**Draw.** Keep that same hidden $U$. Each time choose an offset independently and uniformly from $0,\ldots,17$, with replacement. Record only the bit $Y_i$ at that site. Let $N$ count the marks in the hidden window and put $\Theta=N/18$. Given the window, the chance of any specified word of $k$ answers with $r$ hits is $\Theta^r(1-\Theta)^{k-r}$. Averaging over windows preserves the equality of all words with the same counts. These answers are exchangeable.

A single answer has the same price $1/14$ in both experiments. Drawing a fresh window every time would even give independent bits at that price. **Keeping the window** lets the answers tell us whether the demon has emptied it.

## What stays to infinity {#exchangeable-limit}

For any infinite exchangeable sequence of bits, work on the space of answer sequences with its countably additive probability law. Let $\mathcal I_n$ consist of the events unchanged by every permutation of the first $n$ positions. As the permutation groups grow, these fields of information shrink. For every event in $\mathcal I_n$ the first $n$ bits have equal integrals over that event. Their average is itself invariant. Hence

$$
 \mathbb E[Y_1\mid\mathcal I_n]=\frac{Y_1+\cdots+Y_n}{n}
 \longrightarrow \Theta=\mathbb E[Y_1\mid\mathcal I_\infty],
 \qquad \mathcal I_\infty=\bigcap_{n\ge1}\mathcal I_n .
$$

The [reverse martingale theorem](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf#page=258) gives the limit almost surely. To see the rest of [de Finetti’s representation](#chart-ch23-103), fix a word of length $k$. For $n\ge k$, average its indicator over permutations of the first $n$ bits. This gives its conditional probability given $\mathcal I_n$ by the same integration argument. It amounts to drawing $k$ positions without replacement. Drawing with replacement instead changes the probability by at most $\binom{k}{2}/n$, the chance bound for a repeated position. Passing to the limit gives

$$
 \Pr(\text{that word}\mid\mathcal I_\infty)=\Theta^r(1-\Theta)^{k-r}.
$$

Thus given the invariant information the trials are independent with the same success probability $\Theta$. The random Bernoulli measure with parameter $\Theta$ is the **directing measure**. The distribution of $\Theta$ is the **mixing law**. It is unique since the limiting frequency is read from the sequence itself. The [increasing history](#CH23.LEM009) tells the other side of the story. Having seen the first $n$ answers, we price the next hit by $\mathbb E[\Theta\mid Y_1,\ldots,Y_n]$. These predictions converge almost surely to $\Theta$ by [martingale convergence](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf#page=255), since the entire history determines the limiting frequency. Windows with that same frequency remain indistinguishable to this experiment.

Taking infinity seriously matters. Shuffle a row containing one zero and one one. Both orders cost half. An exchangeable third bit would have to disagree with each of the first two with probability one. This is impossible. A [finite symmetry](#chart-ch23-120) alone gives no such infinite sequence.

## GIANT.PROP001 · Two probabilities recover the empty fraction

For draws from an eighteen-site window on the wheel of 210, put $p_1=\Pr(Y_1=1)$ and $p_{11}=\Pr(Y_1=Y_2=1)$. For **any** distribution of the hidden start, including one restricted to a residue class,

$$
 \boxed{\Pr(N=0)=1-27p_1+162p_{11}.}
$$

**Proof.** The tests at two and three leave exactly three candidate sites in eighteen consecutive integers, six apart. Modulo five they occupy three consecutive classes around the circle. The allowed classes $1,2,4$ contain no such run. Consequently $N$ can only be $0,1,2$. On these three values the indicator of a void equals $(1-N)(2-N)/2$. Take expectations and use $p_1=\mathbb E[N]/18$ and $p_{11}=\mathbb E[N^2]/18^2$. The second identity uses independent draws given the same window. This proves the formula.

For a uniform start, $\mathbb E[N]=18/14=9/7$. Two distinct successes must be six or twelve apart. At spacing twelve the offsets $0,2,12,14$ leave $1,1,2,4$ classes on the four axes, hence eight starts. Each pair at spacing six fits in twelve windows and each pair at spacing twelve fits in six. There are $12\cdot3+6\cdot8=84$ windows with two marks. Of $210\cdot9/7=270$ visits to marks, these account for 168. That leaves 102 windows with one and 24 with none. In the formula, $p_1=1/14$ and $p_{11}=(102+4\cdot84)/(210\cdot18^2)$ give exactly $24/210$.

The same answer appears at infinity. The chance of $k$ misses in a row is

$$
 \frac{24}{210}+\frac{102}{210}\left(\frac{17}{18}\right)^k
 +\frac{84}{210}\left(\frac{16}{18}\right)^k
 \longrightarrow \frac4{35}.
$$

The [empty fraction](#chart-empty-law) is exactly the mass of the mixing law at zero. Two **probabilities** determine it here. Two observed misses would leave considerable doubt.

## Putting the address back {#marked-window}

Imagine rotating the marks by eighteen places while keeping the labels fixed. The empty window at 72 moves to 90. A uniform hidden start absorbs the rotation, so the entire law of the unlabelled draws is unchanged. The physical twin rule fixes the marks and forbids this move. The experiment alone has forgotten that restriction. Now disclose $U$ modulo six and then modulo thirty. The draw positions are still exchangeable. The allowed translations of the hidden start have narrowed.

![Two windows on the wheel. The starts 72 and 90 agree modulo six. At modulus thirty one of the seven possible starts in the class of 72 is empty, while none in the class of 90 is empty.](../Figures/giants.svg)

For $U\equiv12\pmod{30}$, the seven starts are $12,42,72,102,132,162,192$. Their counts are obtained by testing the three candidates six apart at five and seven. In the class $0\bmod30$ use $0,30,\ldots,180$. The [two-probability formula](#GIANT.PROP001) applies afresh in each class. The second class already excludes a void at 90. The first leaves one possibility. Reading the last coordinate singles out the void at 72.

This is a **shuttle**. The arithmetic bound $N\le2$ and independent sampling within a window convert two probabilities of the exchangeable law into the price of a void. CRT refinement restricts the addresses to which that price applies. For any partition into finer classes, the old price is the weighted mean of the new ones, by counting the same empty starts. If a class has $s$ equally likely starts, a single void already costs probability $1/s$. Any upper bound **strictly below** $1/s$ excludes every void in that class. The class of 72 attains the threshold exactly.

## Évariste Galois and the permutations we may keep {#giant-galois}

<figure class="giant-portrait">
<img src="../Portraits/Galois.jpg" width="945" height="1316" alt="Pencil portrait of the young Évariste Galois in a high collar.">
<figcaption>Évariste Galois, aged fifteen. <a href="https://commons.wikimedia.org/wiki/File:Galois-15ans.jpg">Anonymous drawing</a>, public domain.</figcaption>
</figure>

“Il y aura toujours un groupe de permutations des lettres” — “There will always be a group of permutations of the letters.” [Galois, *Mémoire*, Proposition I](https://fr.wikisource.org/wiki/%C5%92uvres_math%C3%A9matiques/7), translated from French.

The letters name roots. For a separable polynomial over a field, take the automorphisms of its splitting field fixing the base field. They act faithfully on the finite set of roots. We have an object small enough to hold in our hands, a finite group. Adjoining one root to the base restricts us to the subgroup fixing it.

On the [Fibonacci side](#chart-fibonacci) an actual permutation decides a sign. For a prime divisor $\ell$ of $F_p$ at prime index $p>5$, the map $x\mapsto x^\ell$ fixes or interchanges the two roots of $X^2-X-1$ over the finite field or its quadratic extension. The [two cases](#CH25.LEM025) put $\ell$ in the classes $+1$ or $-1$ modulo $2p$, respectively. Ignoring one permutation loses genuine divisors.

Galois recovers the group from the equation. De Finetti begins with the permutation symmetry of the law and recovers the distribution of a hidden parameter. The analogy runs in both directions.

## Emmy Noether and the quantity that survives {#giant-noether}

<figure class="giant-portrait">
<img src="../Portraits/Noether.jpg" width="500" height="762" alt="Emmy Noether in a striped blouse with a dark bow, resting one hand on a chair.">
<figcaption>Emmy Noether. <a href="https://commons.wikimedia.org/wiki/File:Noether.jpg">Anonymous photograph</a>, public domain.</figcaption>
</figure>

Noether speaks of “die neuerdings oft als „Erhaltungssätze“ bezeichneten Divergenzgleichungen”, the divergence equations recently often called conservation laws. [*Invariante Variationsprobleme*, §1, following Theorem I](https://de.wikisource.org/wiki/Invariante_Variationsprobleme), translated from German.

Under the hypotheses of her first theorem, a smooth finite-parameter group of continuous symmetries of an action yields conservation laws along solutions of the Euler–Lagrange equations. The arithmetic question takes its cue from this principle. We prove the discrete conservation law by counting.

Move a unit of mass along an allowed edge. Its departure and arrival cancel in the total on that connected component. For an observation $f$, the change is $f(\text{arrival})-f(\text{departure})$. This vanishes for every move exactly when $f$ is [constant on each component](#chart-ch13-4). Choose the indicator of our window. Only edges crossing the cut contribute. [Gauss–Green](#chart-ch14-59) now tells us where to look for the missing mass.

## Hillel Furstenberg and the distance between trials {#giant-furstenberg}

<figure class="giant-portrait">
<img src="../Portraits/Furstenberg.jpg" width="500" height="638" alt="Hillel Furstenberg with a white beard, in front of bookshelves.">
<figcaption>Hillel Furstenberg. Yosef Adest, Hebrew University. <a href="https://commons.wikimedia.org/wiki/File:Professor_Hillel_Furstenberg_Cropped.jpg">Crop by Masem</a> · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</figcaption>
</figure>

“certain procedures lead to random-like behavior unless there is a transparent reason for regularity” — [Furstenberg, interview with *The Daily Princetonian*, 2020](https://www.dailyprincetonian.com/article/2020/03/q-a-with-2020-abel-prize-laureate-hillel-furstenberg-gs-58).

Our walk remembers distances. Furstenberg’s [multiple recurrence theorem](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/furstenbergsz.pdf#page=2) shows how much one can deduce while retaining that order. In the [invertible case](https://users.math.uoc.gr/~frantzikinakis/Ergodic2013/FKO.pdf#page=1) used here, if $T$ preserves a probability measure and $A$ has positive measure, then for each positive integer $k$ there is some $n\ge1$ for which

$$
 \mu(A\cap T^{-n}A\cap\cdots\cap T^{-kn}A)>0 .
$$

On the finite wheel a full turn already gives a return. The [difference between two and six](#giant-readings) explains why the choice of return time matters. Recurrence allows the time to be found. The [physical twin window](#chart-twins) prescribes its location. The philosophical kinship with de Finetti is the decision to begin with the transformations preserving a law. Here they preserve the spacing too.

## Alain Connes and the order a permutation costs {#giant-connes}

<figure class="giant-portrait">
<img src="../Portraits/Connes.jpg" width="500" height="707" alt="Alain Connes speaking in Villeneuve-d’Ascq in 2012.">
<figcaption>Alain Connes, 2012. © <a href="https://www.sitemai.eu/">Peter Potrowl</a>. <a href="https://commons.wikimedia.org/wiki/File:Alain_Connes%2C_2012_%28cropped%29.jpg">Commons crop</a> · <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>.</figcaption>
</figure>

Read $0,1,2,3$ around a circle, including the return to zero. There is one descent. Exchange the middle entries. Now $0,2,1,3$ descends twice. To read it in increasing order on the integer line while retaining the residues, take $0,2,5,7,8$. The return now costs two turns.

[Alain Connes and Caterina Consani, §4.3, Proposition 4.8](https://arxiv.org/pdf/1309.0406#page=21) give this interpretation of cyclic descents. For a permutation of $m\ge2$ labels it takes at least one extra period at each descent to make the lifted sequence nondecreasing. Adding a period exactly at each descent suffices. So the count is the least $k$ for a lift satisfying $f(j+m)=f(j)+km$. A permutation can keep every label and change the [cost of preserving order](#chart-cyclic-lift).

In a separate direction Connes describes “the critical zeros of the Riemann zeta function as an absorption spectrum” in his [trace formula programme](https://arxiv.org/abs/math/9811068). He interprets the explicit formulas through the adèle class space. What draws me to both examples is the search for a structure in which a hidden constraint becomes measurable.

On 20 November 2026 [Levent Alpöge](https://alpo.ge/remark.pdf) released the proof of the [Riemann hypothesis](#chart-robin) that he and Claude developed and formalized in Lean. The next day, the [Lean FRO and the Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) confirmed that the theorem matches Mathlib’s statement exactly and that independent checkers verified the proof.

I read Connes’s approach as **Finettian in spirit**. Consider what happens when we decide to regard two objects as equivalent. De Finetti lets us forget the order of the trials and asks what information survives. For the rationals, [Connes](https://arxiv.org/pdf/math/9811068#page=2) identifies adèles that differ by multiplication by a nonzero rational. The ordinary space of orbits has poor topological properties. [Connes, Consani and Marcolli, §4](https://arxiv.org/pdf/math/0703392#page=16) keep track of the transformations themselves in a noncommutative algebra. The order in which we apply an observation and a transformation can carry information.

This is my comparison of methods. It makes no assumption about what Connes read or knew of de Finetti. The following finite calculation belongs to the twin wheel. It shows how noncommutativity can measure the failure of an exchange.

## GIANT.PROP002 · How to measure a broken exchange

On a wheel of $M$ sites, choose a start $U$ with any probability weights $w_u$. Use a fixed test $e$ taking values zero and one. Read $X_j=e(U+j)$, with addresses taken modulo $M$. Keep the first answer and swap the other two. Call the total variation distance between the laws of $(X_0,X_h,X_k)$ and $(X_0,X_k,X_h)$ the **exchange defect** $\delta_w(h,k)$. This is the largest change in the probability of any event in the three answers.

Let $b_j=\Pr(X_j=1)$ and $C_j=\Pr(X_0\ne X_j)$. Then

$$
 \boxed{\delta_w(h,k)=\max\{|b_h-b_k|,\ |C_h-C_k|\}.}
$$

**Proof.** Write $m=b_h-b_k$ and $a=\Pr(X_0=X_h=1)-\Pr(X_0=X_k=1)$. The swap interchanges just two pairs of words. The probability of $110$ minus that of $101$ is $a$. The probability of $010$ minus that of $001$ is $m-a$. Half the sum of absolute changes is therefore

$$
 |a|+|m-a|=\max\{|m|,|m-2a|\}.
$$

Indeed the sum of two absolute values is the larger absolute value of their sum and their difference. Expanding the two disagreement probabilities gives $C_h-C_k=m-2a$. $\square$

**The price of imposing symmetry.** Call the law $\nu$ and its swapped version $\nu'$. Any law unchanged by this swap is equally far from both, hence at least $\delta_w/2$ away by the triangle inequality. The average $(\nu+\nu')/2$ attains this distance. Even a signed mixture of iid laws is unchanged by the swap, since each component is. Allowing negative coefficients therefore cannot represent the ordered observations exactly when $\delta_w>0$. The midpoint solves just this one symmetry constraint.

**Where the boundary enters.** For a uniform start in an interval of length $L$, the two shifted sums giving $Lb_h$ and $Lb_k$ cancel on their overlap. At most $\min(L,|h-k|)$ terms remain on each side. Thus $|b_h-b_k|\le\min(1,|h-k|/L)$. On a complete turn this part vanishes.

**Where the order enters.** Compare shifting a list $f$ by $j$ places and keeping the marked entries with performing those operations in reverse order. Write $(S_j f)(u)=f(u+j)$ and $(Pf)(u)=e(u)f(u)$. Their commutator is

$$
 (K_j f)(u)=((S_jP-PS_j)f)(u)
           =(e(u+j)-e(u))f(u+j).
$$

The squared length of row $u$ of this matrix is one precisely when the two tests disagree. So $C_j$ is the weighted mean of those squared lengths. For a uniform start on the wheel it is $\operatorname{Tr}(K_jK_j^*)/M$, the sum of the squares of all entries divided by $M$. **It is the difference of two such averages that detects the broken exchange.** Both operations can fail to commute at both distances while the swap still preserves the law.

## GIANT.COR001 · The exchange that seven breaks for good

Return to the twin walk. Read the marks at offsets $0,12,18$. Through five, the reflection $u\mapsto-2-u$ preserves the twin test and exchanges the last two readings since $-12\equiv18\bmod30$. The law for a uniform start permits this swap. Through seven, the twin mirror is still exact, but $-12\not\equiv18\bmod210$. The exchange defect is now $2/105$. It stays positive on every subsequent primorial.

**Proof.** For a uniform start on a full turn write $J_M(j)$ for the number of starts passing at both offsets $0,j$, and $d_M$ for the fraction passing at one site. By [the exchange formula](#GIANT.PROP002) the defect is

$$
 \delta_M(h,k)=\frac{2}{M}|J_M(h)-J_M(k)|.
$$

On adjoining a fresh prime $q$, [the joint CRT count](#CH27.THM003) gives the number $a_q(j)$ of lifts of each previous joint hit.

$$
 a_q(j)=q-\#(\{0,2,j,j+2\}\bmod q),
 \qquad J_{Mq}(j)=a_q(j)J_M(j).
$$

Count distinct residues of all four offsets. If the swap was exact with common count $J$, its new defect is $2J|a_q(h)-a_q(k)|/(Mq)$. The prime breaks the exchange exactly when it distinguishes the two offset patterns by their residue counts and there was a joint hit to begin with.

Through five the two counts are both $1\cdot1\cdot2=2$. At seven the four offsets for spacing twelve reduce to $0,2,5,0$, leaving four classes. For spacing eighteen they reduce to $0,2,4,6$, leaving three. Thus the joint counts become eight and six. Of the fifteen marks, seven and nine respectively lack a marked partner. Each lost mark under a shift is matched by a gain elsewhere. This gives $14$ and $18$ disagreements in a full turn. The difference is four sites out of $210$.

![Offsets 12 and 18 each give two joint hits per thirty sites. Adding seven gives eight and six per two hundred and ten. On the fixed interval of starts 72 through 89 the exchange defect instead falls from two eighteenths to one eighteenth.](../Figures/giants-lift.svg)

For every prime $q>7$, all four residues are distinct at both spacings. Indeed the only possible prime divisors of the nonzero differences divide $2,10,12,14,16,18$ or $20$. Both joint probabilities now acquire the factor $1-4/q$, while the single probability acquires $1-2/q$. Write $M=p\#$ for the product of the primes through $p\ge7$. Since $d_{210}=1/14$ we have

$$
 \frac{\delta_M(12,18)}{d_M^2}
 =\frac{56}{15}\prod_{7<q\le p}
     \left(1-\frac{4}{(q-2)^2}\right)
 \ \ge\ \frac{392}{135},
$$

with the product over primes. Inserting all odd integers from eleven onwards only decreases the product. For odd $t$ from nine through $T$, the product of $(t-2)(t+2)/t^2$ telescopes to $7(T+2)/(9T)$. The absolute defect tends to zero since $\prod_{q\le p}(1-1/q)^{-1}\ge\sum_{n\le p}1/n$ by expanding geometric series. Relative to the independent pair scale $d_M^2$, the defect stays bounded away from zero. $\square$

**Back to the prescribed interval.** Use the same eighteen starts $72$ through $89$ as before. Only the base address is restricted. The two shifted tests may look outside the interval. Through five the only words other than $000$ occur at $77,83,89$, giving $110,001,111$ respectively. Through seven they become $000,001,011$. Thus the defect **falls** from $2/18$ to $1/18$ on these starts while it rises on the whole wheel.

Averaging any fixed sampling weights over all translations gives uniform weights. For each event, its change under the swap is the average of its signed changes on those translates. Hence the full-wheel defect is at most the average translated defect. At least one translate inherits the full-wheel lower bound. Picking that translate does not locate the physical origin.

Here FINOGA has given us three different pieces of information. The mirror permutes the sites legally at both stages. Counting on a complete turn conserves the total under every shift. The joint law tells us exactly which exchange disappeared and how large its loss remains on the scale of two hits.

## The finite object we still seek {#finite-mixing}

De Finetti gives us a precise mathematical object, the directing measure. The further ambition of Primorial Theory is to find an arithmetic counterpart to the **group of an equation**. Can we build, from the legal moves and the eligible spectra, a [finite object](#chart-finite-mixing) that predicts which exchanges survive each refinement and bounds the deficit at a named address?

The [groups of indistinguishable windows](#FINOGA.THM003) give one finite answer. They shrink as the observer learns more. At seven, all pairs of prime tests already confine the forty-site count to [three through five](#FINOGA.EX002). Exact recovery of the count can precede recovery of the start. Even the whole histogram can miss [a shift by one](#FINOGA.THM004).

The wheel suggests a second approach. Attach to every residue class of starts the distribution of the local frequency. Each parent distribution is the weighted average of its children. The mass at zero detects voids, and a marked chain of classes keeps the origin in view. But a complete table ends by listing every answer. The challenge is to deduce a useful bound **before** reaching the individual starts, from relations among the symmetries. One precise test would be to beat $1/s$ in a class of $s$ possible starts containing the prescribed one. On the [Legendre window](#chart-twins), the bound has to exclude a void at the prescribed origin for unbounded primes.

This is why de Finetti towers over the question of mixingness. Even after we grant every exchange of the trials, a hidden bias can persist forever. Finding what arithmetic permits that bias to be, and where it can persist, is the work of the layers together.

[Recover the group of the twin wheel](#exchange) · [Return to the census](#layer-census) · [Read the first discrepancy chart](#blowout) · [Follow the de Finetti angle](#CH23.LEM009)
