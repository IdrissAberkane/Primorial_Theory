# Powers, hidden digits and three corners of an equation

The multiples of nine give exactly the same histogram for $1+8=9$ and $2+7=9$. Yet the products of the distinct primes in the two triples are six and forty-two. To measure that difference the primorial tensor must read the summands too.

Three observations will matter. A final digit can empty nearly half a turn without disturbing any lower digit of its own axis. Two exponent lists can be tested along their last row and column. Three divisibility conditions on $a,b,a+b$ give a single cyclic reading on a **two-dimensional** window.

## How much can the last digit conceal?

### POWER.THM001 · The largest invisible gap {#POWER.THM001}

Take distinct primes $p_i$, positive depths $e_i$, clocks $q_i=p_i^{e_i}$ and period $M=\prod_i q_i$. On each clock allow exactly one of the $p_i$ lifts of every residue modulo $q_i/p_i$. Put
$$
 K=\prod_i p_i,\qquad B=M/K,\qquad b_i=M/q_i.
$$
Every row modulo $B$ has exactly one passing site among its $K$ lifts. Thus the density is $1/K$ and the law of **every** divisor reading of $B$ among survivors is uniform. If $\sum_i 1/p_i\le1$, the largest possible number of consecutive empty sites under this restriction is exactly
$$
 G=M\left(1-\sum_i\frac1{p_i}\right)+\sum_i b_i-1.
$$

**Proof.** Each row prescribes the lower digits on every axis. The retained children determine a unique lift by [CRT](#TENSOR.THM001). The unrestricted [largest gap bound](#BUDGET.THM001) with local passing counts $u_i=q_i/p_i$ gives the upper estimate. To attain it, permit $b_i j\bmod q_i$ for $0\le j<u_i$. Since $b_i$ is a unit, this meets the child requirement. All passing positions are the ordinary sums $\sum_i b_i j_i$, from zero to $\sum_i b_i(u_i-1)<M$. The missing terminal run has the stated length. ∎

Fix a start modulo $B$ and give all its lifts equal weight. At each subsequent offset the conditional probability of a hit is exactly $1/K$, so the conditional mean on $L$ sites is $L/K$, including in a row containing a start of the longest gap. This is the [uniform quotient experiment](#STEP.COR001) with the low row fixed before moving. It does not result from fixing one of its lifts.

**A counterexample on two fixed prime rows.** Use $q=3^m$, $r=7^n$. The allowed sums lie below $10M/21$ for $M=qr$. For $M>21$ the first $L=(M-1)/2$ sites contain all $M/21$ survivors and the next $L$ contain none. Their difference is $M/21$, against the literal budget $R=2q/3+6r/7$. Take $m=9,n=5$. Then
$$
 M=330\,812\,181,\qquad R=27\,528,\qquad
 L/21>7\,876\,480>8R\lceil\log_2 M\rceil=6\,386\,496 .
$$
Taking $n=\lceil m\log 3/\log 7\rceil$ makes the ratio of this deficit to $R\log M$ unbounded. Both primes stay fixed. Only the depths increase.

**Nonunit steps.** The same example occurs on $x_t=a+dt$ for any nonzero integer $d$. For each effective clock $q_i$ above, put $s_i=v_{p_i}(d)$ and use the original clock $p_i^{s_i}q_i$. Write its residues uniquely as
$$
 a+r+p_i^{s_i}u\bmod p_i^{s_i}q_i,\qquad
 0\le r<p_i^{s_i},\quad 0\le u<q_i.
$$
For each $r$ permit $u=(d/p_i^{s_i})b_i j\bmod q_i$ over the same list of $j$. Each old class still has one passing child. Only $r=0$ is accessible, and dividing by the unit $d/p_i^{s_i}$ gives precisely the preceding test in $t$, as in [TARIFF.LEM001](#TARIFF.LEM001). The effective budget and the two counts are unchanged.

## Beal’s equation on two exponent lists

### POWER.THM002 · A test before the winning exponents are known {#POWER.THM002}

Fix coprime integers $A,B\ge2$ and an integer $M>1$ prime to $AB$. For Beal’s equation take $M=C^z$ with $z>2$. In a primitive equality these coprimality hypotheses hold because a prime dividing any two bases would divide the third. Define
$$
 I=\max\{i\ge0:A^i<M\},\qquad J=\max\{j\ge0:B^j<M\}.
$$
If either bound is below three there is no candidate. Otherwise let $U=\langle A\rangle$, $V=\langle B\rangle$ in the unit group modulo $M$, $H=\#(UV)$, and
$$
 \psi(i,j)=A^i B^{-j}\bmod M.
$$
The individual cycles have lengths $P=\#U,Q=\#V$, calculated locally by [CH04.THM001](#CH04.THM001). Under uniform phases in the $P$ by $Q$ torus, $\psi$ is uniform on $UV$. If $-1\notin UV$, even the congruence is impossible. When $-1\in UV$, each element of $UV$ has mass $1/H$ and
$$
 H=\frac{PQ}{\#(U\cap V)}\ge IJ+\gcd(I-1,J-1)+1.
$$

Test just the following $L=I+J-5$ sites, counting the corner once.
$$
 \mathcal C=\{(I,j):3\le j\le J\}
       \cup\{(i,J):3\le i<I\}.
$$
The number of integer solutions to $A^i+B^j=M$ with $i,j>2$ is **exactly** the number of hits of $-1$ on this set. There are at most two. If there is a solution, its count exceeds the uniform-translation mean by at least
$$
 1-\frac{L}{H}\ge 1-\frac{I+J-5}{IJ}>\frac23 .
$$

**Proof.** The homomorphism has image $UV$. Every element of $U\cap V$ gives one pair in its kernel. This proves the uniformity and the formula for $H$.

Consider the $IJ$ lattice points $0\le i\le I-1$, $0\le j\le J-1$. Reflection in the centre interchanges the two open halves cut by the diagonal $i/(I-1)+j/(J-1)=1$. On the diagonal itself there are $g+1$ points for $g=\gcd(I-1,J-1)$, corresponding to $i/(I-1)=h/g$ for $0\le h\le g$. Thus the closed lower triangle contains $(IJ+g+1)/2$ points. On this triangle,
$$
 A^iB^j\le\max(A^{I-1},B^{J-1})< M/2 .
$$
Coprimality makes these integers distinct. Their negatives give as many further residues disjoint from the first list, all in $UV$ when $-1\in UV$. This proves the lower bound.

In the physical rectangle $3\le i\le I,\ 3\le j\le J$, both powers are positive and smaller than $M$. A sum divisible by $M$ must equal $M$. If $i<I$ and $j<J$ then both terms are smaller than $M/2$. This leaves precisely the two arms. Strict increase gives at most one answer on each. Finally $IJ-3(I+J-5)=(I-3)(J-3)+6>0$. ∎

The [one-cycle observation](#TARIFF.PROP006) ends its window at a given hit. Here the test set is fixed by the bases and the target. For instance $2^3+3^3=35$ gives $I=5,J=3,H=24$ and one hit against mean $1/8$. The target 35 illustrates the test outside the perfect-power restriction. For $A=2,B=3,M=5^3$, the target $-1$ is in the image and $H=100$. The two largest admissible powers are 64 and 81. Neither complement, 61 or 44, is a power of the opposite base. The five-site test gives zero despite local attainability.

If one base is one, say $A=1$, the remaining question is $B^J=M-1$ with $J\ge3$. At a solution with $M>2$ the order of $B$ is exactly $2J$. It divides $2J$ and exceeds $J$ because the first $J$ positive powers are between 1 and $M$. The one-site test has excess $1-1/(2J)$. Both bases one cannot give $C^z$ with $z>2$.

### POWER.COR001 · The exact translated price of the two arms {#POWER.COR001}

Continue with $-1\in UV$. Let $\kappa$ count pairs satisfying
$$
 1\le s\le I-3,\qquad 1\le t\le J-3,\qquad
 A^s B^t\equiv1\pmod M .
$$
Then $\kappa\le1$. For a single uniform translation of the entire test set on the exponent torus, the probabilities of exactly two hits, one hit, and no hits are respectively
$$
 \frac{\kappa}{H},\qquad\frac{L-2\kappa}{H},\qquad
 1-\frac{L-\kappa}{H}.
$$

**Proof.** The orders satisfy $P>I,Q>J$ since no positive power up to either cutoff is one modulo $M$. Hence no two sites on one arm have the same image. Across arms an equality is exactly the indicated congruence, with $s=I-i$ and $t=J-j$. The case $t=0$ is impossible. Two different collisions must increase both $s$ and $t$ together. Holding one coordinate fixed would violate the order bounds. Opposite changes would give equal residues of two positive powers of different coprime bases, both below $M$, hence equal integers, which is impossible. For simultaneous increase, both the first product and the ratio of the two products are integers greater than one congruent to one modulo $M$. Their product would exceed $M^2$, yet $A^sB^t<M^2$. Thus at most one value is repeated. A uniform translation multiplies every image by the same uniform group element, giving the three probabilities. ∎

For $A=2,B=3,M=22621$, $I=14$, $J=9$ and $2^{10}3^5=11M+1$. The two arms have eighteen sites but only seventeen distinct images. Here $2$ has order $22620$, so $-1$ occurs. Indeed $2^{22620}\equiv1$ and the powers with exponents $22620/q$ for $q=2,3,5,13,29$ give residues $22620,13088,12,1591,18264$ respectively. These are all the prime divisors of $22620$, proving the order. The double-hit price is $\log_2 22620$ bits. This is a translated congruence experiment.

## What an ABC window can see

### POWER.PROP001 · The sign on the largest-prime window {#POWER.PROP001}

Let $a+b=c$ be a positive coprime triple. Write $y$ for the largest prime divisor of $c$ and $k=c/y$. On $[y+1,y^2)$ put $L=y^2-y-1$. The menu specifying zero modulo every exact prime power of $c$ accepts all multiples of $c$. If $k>1$ then the count and signed discrepancy are
$$
 N=\left\lfloor\frac{y-1}{k}\right\rfloor,\qquad
 N-\frac Lc=\frac{1/y-[y-1]_k}{k},
$$
where $[\,\cdot\,]_k$ denotes least nonnegative remainder. The count is one precisely for $(y-1)/2<k\le y-1$. The discrepancy is positive precisely for $k\mid y-1$, and its positive value is only $1/c$.

**Proof.** Divide the [exact floor count](#TARIFF.PROP006) by writing $c=yk$. The lower endpoint excludes no positive multiple when $k>1$, and the allowed multipliers satisfy $km<y$. Subtract $L/c=(y-1-1/y)/k$. For $k=1$ the count is $y-2$ with error $-1+1/y$. ∎

A strict inequality $c>\operatorname{rad}(abc)^{1+\epsilon}$ with $\epsilon>0$ excludes $k=1$. Thus even a unique hit on this window gives no large **positive** excess. For $c=9$ the hit is outside and the error is $-5/9$. For $c=15633=193\cdot81$ the two hits give error $(1/193-30)/81$.

One can alter the question to require $v_p(n)=v_p(c)$ at **every** prime $p\le y$. This includes the zero valuations. At $e=v_p(c)$ allow the $p-1$ nonzero multiples of $p^e$ modulo $p^{e+1}$. The density is now $c^{-1}\prod_{p\le y}(1-1/p)$. The multiplier of $c$ must have no prime divisor at most $y$. Since every multiplier in this window is below $y$, only $c$ itself can pass, and it passes exactly for $1<k<y$. This different observation still depends on the sum alone.

**What changes if the target may move?** A choice of one allowed class on each exact prime power of $c$ realizes any prescribed singleton modulo $c$. Here $y\mid c$ while $L\equiv-1\bmod y$, so $s=[L]_c$ is nonzero. Across the $c$ choices there are $s$ counts of $\lceil L/c\rceil$ and $c-s$ of $\lfloor L/c\rfloor$. Thus the largest absolute discrepancy is
$$
 \max(s/c,1-s/c)\ge 1/2.
$$
This gives persistent discrepancy on these very windows for **every** sum, with no radical assumption. With the same period and density, making the window empty is possible exactly when $L<c$, equivalently $k\ge y-1$. There are then $c-L$ empty choices. This is the [one-turn intersection test](#TARIFF.LEM002).

### POWER.THM003 · An exact discrepancy price for all three terms {#POWER.THM003}

Let $a,b$ be coprime positive integers and $c=a+b$. Choose any
$$
 d_a\mid a,\quad d_b\mid b,\quad d_c\mid c,\qquad D=d_a d_b d_c.
$$
On integer pairs $(u,v)$ examine the three readings $u\bmod d_a$, $v\bmod d_b$, $(u+v)\bmod d_c$. Give each of the $D$ target triples equal weight. The physical target is the all-zero triple.

Use a fixed partition of the positive integers. Keep $\{1\}$ and bisect each interval $[2^j,2^{j+1})$ for $j\ge1$. Let $B(n)$ be the resulting bin containing $n$, with width $w_n$. Test the box
$$
 \mathcal W=B(a)\times B(b),\qquad S=w_a w_b.
$$
Write $p$ for the fraction of target triples attained on the box and $I=-\log_2 p$ for the price of a nonempty result. Then
$$
 \frac{S}{D\lceil ab/D\rceil}\le p\le\min(1,S/D).
$$
If $D\ge ab$ there is exactly **one** point at the physical target. Every attained target has one point, and
$$
 \boxed{\quad p=S/D,\qquad I=\log_2(D/S),\qquad
 \Delta_{\mathbf 0}=1-S/D.\quad}
$$
Under a uniform draw of a point in the box the resulting law on target triples then has total variation $1-S/D$ from uniform and entropy defect $I\log 2$ in nats.

**Proof.** The three moduli are pairwise coprime. A single cyclic label represents the three readings,
$$
 F(u,v)=bu-av\bmod D.
$$
Indeed the reductions are $bu$, $-av$ and $-a(u+v)$ respectively. The three multipliers are units on their corresponding nontrivial clocks. Apply [CRT](#TENSOR.THM001). In particular zero is attained by $(a,b)$. Independent uniform translations of the two coordinates modulo $D$ induce a uniform shift of the target, since $\gcd(a,b)=1$ makes the label map onto.

Before reduction all integer labels on the box are distinct. Equality would make the difference of the two points a multiple of $(a,b)$ and neither side permits such a nonzero step. The entire range of the labels has span
$$
 b(w_a-1)+a(w_b-1)<ab,
$$
since $w_n-1<n/2$ even for $n=1$. Thus each residue occurs at most $\lceil ab/D\rceil$ times. Counting the occupied labels proves both bounds and injectivity for $D\ge ab$. In this case the output law is uniform on precisely $S$ labels. Summing its excess over those labels gives the variation, and subtracting $\log S$ from $\log D$ gives the defect. ∎

### POWER.COR002 · A chart equivalent to ABC {#POWER.COR002}

Choose $d_n=n/\operatorname{rad}(n)$ for $n=a,b,c$, with $\operatorname{rad}(1)=1$. This keeps all repetitions after the first copy of each prime. Write $r=\operatorname{rad}(abc)$. Since $D=abc/r$, the preceding experiment gives
$$
 \boxed{\quad
 (\log_2(c/r))_+\le I\le (\log_2(c/r))_+ +4 .
 \quad}
$$
In particular the ABC conjecture is equivalent to the following requirement. For **every** $\epsilon>0$ there is a constant $K_\epsilon$ such that
$$
 I\le\epsilon\log_2 r+K_\epsilon
$$
on every such coprime positive triple.

**Proof.** The bin widths satisfy $n/4<w_n\le n$. For $c\ge r$ apply the exact formula with $ab/16<S\le ab$, losing at most four bits. For $c<r$ let $U=b(w_a-1)+a(w_b-1)$ be the span of the unreduced labels. If $U<D$ then $p=S/D>S/(ab)>1/16$. Otherwise each label occurs at most $1+U/D$ times, so
$$
 p\ge\frac{S}{U+D}\ge\frac{S}{2U}>
 \frac{1}{2(a/w_a+b/w_b)}>\frac1{16}.
$$
This gives the comparison. Taking logarithms of $c\le C_\epsilon r^{1+\epsilon}$ proves one direction of the equivalence. Exponentiating the lower comparison proves the other. ∎

**Why four bits are necessary.** Use $a=3^{147+294i}$ and $b=5^{294j}$ with $i\ge0$, $j\ge1$. Since $3^{147}\equiv-1$ and $5^{294}\equiv1\bmod343$, the sum $c$ is divisible by $7^3$. Hence $r\le15c/49<c$. The fractional parts of $\log_2 a$ and $\log_2 b$ can approach one from below simultaneously. Indeed the increments $294\log_2 3$ and $294\log_2 5$ are irrational by unique factorization, and the two indices are free. To see density for either increment, divide the circle into $n$ equal parts and take a difference of two of the first $n+1$ iterates in the same part. That positive index step advances by a nonzero signed distance below $1/n$ in magnitude. Repeated steps fill a net of mesh at most $1/n$ from any start. Along the resulting choices $a/w_a$ and $b/w_b$ both tend to four, so $I-\log_2(c/r)=\log_2(ab/S)\to4$.

Consequently $c>r^{1+\epsilon}$ forces a singleton on its box with discrepancy greater than $1-r^{-\epsilon}$. An unbounded excess $I-\epsilon\log_2 r$ for some fixed $\epsilon>0$ would refute ABC. The price is relative to independent uniform target labels **given** the three moduli. Deriving these moduli from a triple does not make the physical zero target a random draw.

For $1+8=9$ the three moduli are $1,4,3$, giving one hit against mean $4/12$. For $2+7=9$ they are $1,1,3$, with mean $2/3$. For $8+15625=15633$ they are $4,3125,27$. The box $[8,12)\times[12288,16384)$ has just one hit against mean $16384/337500$ even though the largest-prime window contains two multiples.

**The same chart for Beal.** A primitive equality gives $a=A^x$, $b=B^y$, $c=C^z$ and the three divisors $A^{x-1},B^{y-1},C^{z-1}$. Here $D/(ab)=c/(ABC)$. Since $(ABC)^3\le abc\le c^3/4$, injectivity always holds. With $\delta=1-1/x-1/y-1/z$,
$$
 I\ge\max\{2/3,\delta\log_2 c\},\qquad
 \Delta_{\mathbf0}=1-S/D\ge1-\min\{4^{-1/3},c^{-\delta}\}.
$$
Indeed $ABC\le c^{1/x+1/y+1/z}$. Unless all three exponents equal three, $\delta\ge1/12$. Even the weaker reconstruction from the powers alone therefore forces a large price along any unbounded sequence outside that signature. The condition $D\ge ab$ guarantees uniqueness once a primitive solution is present. It gives no existence claim.

## How expensive is the literal power menu?

### POWER.THM004 · Sharp cost of the repeated prime layers {#POWER.THM004}

Count individual forbidden classes in a product menu with one clock per active prime, allowing arbitrary depths. To select **exactly** the multiples of $n$ on the whole integer line, the least cost is
$$
 R(n)=\sum_{p^e\parallel n}(p^e-1).
$$
For fixed integer $k\ge1$ put
$$
 W_k(n)=\sum_{p^e\parallel n}(e-k+1)_+\log p.
$$
This is the logarithmic mass left after deleting the first $k-1$ copies of every prime. As $W=W_k(n)\to\infty$,
$$
 \boxed{\quad R(n)\ge
 \left(\frac1{k+1}-o(1)\right)\frac{W^{k+1}}{\log W}.\quad}
$$
The coefficient is sharp for every fixed $k$.

**Proof.** The product period must be a multiple of $n$ since zero passes. At a clock of depth $f\ge e$ the projection of all multiples is precisely the set of multiples of $p^e$ modulo $p^f$. The projection of a nonempty product is its full local passing set by [CRT](#TENSOR.THM001). Hence its cost there is $p^{f-e}(p^e-1)$, minimized at $f=e$. Taking these minima suffices.

It is enough to consider $R(n)\le W^{k+1}/\log W$. Each $e\log p$ is then $O_k(\log W)$. Pick $k/(k+1)<\rho<1$. The primes at most $W^\rho$ contribute $O_k(W^\rho\log W)=o(W)$ to $W$. Larger primes of depth at least $k+1$ each cost at least $W^{\rho(k+1)}-1$. Their total logarithmic contribution is $O_k(W^{(1-\rho)(k+1)})=o(W)$. Thus the set $S$ of primes of depth exactly $k$ has $\sum_{p\in S}\log p=W+o(W)$.

The ratio $(t^k-1)/\log t$ is increasing for $t>1$, since it equals $\int_0^k t^s\,ds$. Compare $S$ with all primes through $W$, charging omissions and additions at the threshold ratio. This gives
$$
 R(n)\ge\sum_{p\le W}(p^k-1)+
 \frac{W^k-1}{\log W}\left(\sum_{p\in S}\log p-\vartheta(W)\right),
 \qquad \vartheta(W)=\sum_{p\le W}\log p .
$$
By the prime number theorem $\vartheta(W)\sim W$ and partial summation gives $\sum_{p\le W}p^k\sim W^{k+1}/((k+1)\log W)$. The second term is of smaller order. For $n=(\prod_{p\le X}p)^k$ all the logarithmic mass in question is $\vartheta(X)$ and the preceding asymptotic is attained. ∎

### POWER.COR003 · A radical restriction raises the degree {#POWER.COR003}

Suppose $\operatorname{rad}(n)\le n^\alpha$ for fixed $0<\alpha<1$. With $T=\log n$, $k=\lceil1/\alpha\rceil$ and $\lambda=1-(k-1)\alpha>0$,
$$
 R(n)\ge\left(\frac{\lambda^{k+1}}{k+1}-o(1)\right)
                \frac{T^{k+1}}{\log T}.
$$
Indeed $W_k(n)\ge T-(k-1)\log\operatorname{rad}(n)\ge\lambda T$. This is sharp subject to the given restriction on $n$. For $\alpha=1/k$ use the same $k$th powers of primorials. For $1/k<\alpha<1/(k-1)$ choose $1/k<\beta<\alpha$ and put $\gamma=1-(k-1)\beta<\beta$. Give every prime through $\beta X$ depth $k-1$, increasing to $k$ through $\gamma X$. Then $T\sim X$ and $\log\operatorname{rad}(n)\sim\beta X$. The leading cost comes entirely from the deeper primes and has coefficient $\gamma^{k+1}/(k+1)$. Now let $\beta$ approach $\alpha$ from below, taking $X$ sufficiently large at each step. ∎

An ABC excess $c>\operatorname{rad}(abc)^{1+\epsilon}$ allows $\alpha=1/(1+\epsilon)$ for **the sum**. For $0<\epsilon\le1$ the cost of its exact multiples menu is at least
$$
 \left(\frac{1}{3}\left(\frac{\epsilon}{1+\epsilon}\right)^3-o(1)\right)
 \frac{(\log c)^3}{\log\log c}.
$$
Sharpness for unrestricted integers under a radical constraint does not imply sharpness among sums of coprime terms satisfying an ABC excess. This price counts the classes needed to specify the menu. If the task is simply to remove a known hit, [one extra targeted class](#TARIFF.LEM002) can suffice.

## Discrepancy blowout charts for powers {#power-charts}

The first four rows use the notation of [the last-digit test](#POWER.THM001). On the two arms $H$ is the size of the joint multiplicative image. The three-term box has area $S$. The last four rows charge individual forbidden classes for a predicate required to hold on the entire line.

| Problem | Window | Density or law | Log term | Budget or constraint | Loss or comparison |
|---|---|---|---|---|---|
| [Hidden gap](#chart-power-gap) | $G$ consecutive | $1/K$ | $\log_2 M$ | One child per old class | Exact maximum void loss $G/K$ |
| [Lower digits](#chart-power-fibre) | $L$ after any fixed row | All lifts uniform | None | Fix all penultimate readings | Mean still $L/K$ |
| [Two powers](#chart-power-halves) | Adjacent halves, $M=3^m7^n$ | $1/21$ | $\log_2 M$ | $R=2\cdot3^{m-1}+6\cdot7^{n-1}$ | Difference $M/21$ |
| [Nonunit step](#chart-power-stride) | Same in the index | Effective $1/21$ | Effective log | Same accessible cost | Void loss $L/21$ |
| [Exponent target](#chart-power-joint) | $P$ by $Q$ | Uniform on $UV$ | $\log_2 H$ | $-1\in UV$ required | Attained mass $1/H$ |
| [Beal arms](#chart-power-arms) | $I+J-5$ sites | $1/H$ if attainable | $\log_2 H$ | $H\ge IJ+1+\gcd(I-1,J-1)$ | Solution forces excess $>2/3$ |
| [Two hits](#chart-power-double) | Common translation | $\kappa/H$ | $\log_2 H$ | $\kappa\le1$ | At least one with chance $(L-\kappa)/H$ |
| [Base one](#chart-power-unit) | Last exponent $J$ | $1/(2J)$ at equality | $\log_2(2J)$ | $B^J=M-1$ | $1-1/(2J)$ |
| [Sign](#chart-power-sign) | $[y+1,y^2)$ | $1/c$ | None | $c=yk$, $k>1$ | Positive only at $1/c$ |
| [Exact valuations](#chart-power-valuation) | Same | $c^{-1}\prod_{p\le y}(1-1/p)$ | $\log c+\vartheta(y)$ | Every valuation through $y$ | Count $\mathbf1_{1<k<y}$ |
| [Moving the target](#chart-power-phase) | Same | $1/c$ | $s=[L]_c$ | Any one class modulo $c$ | Maximum absolute error $\ge1/2$ |
| [Same-density erasure](#chart-power-retune) | Same | $1/c$ | None | Preserve period $c$ | Exactly $(c-L)_+$ empty choices |
| [Three clocks](#chart-power-box) | Box of area $S$ | $1/D$ | $\log_2(D/S)$ | $D\ge ab$ | Excess $1-S/D$ |
| [Radical](#chart-power-radical) | All primitive triples | Target fraction $p$ | $I=-\log_2 p$ | $D=abc/r$ | Within four bits of $(\log_2(c/r))_+$ |
| [ABC](#chart-power-abc) | $c>r^{1+\epsilon}$ | $1/D$ | $\epsilon\log_2 r$ | Bounded excess open | Discrepancy $>1-r^{-\epsilon}$ |
| [Beal box](#chart-power-beal-box) | Primitive solution | $1/D$ | $\delta\log_2 c$ | $D/(ab)=c/(ABC)$ | At least $1-\min(4^{-1/3},c^{-\delta})$ |
| [Literal test](#chart-power-exact) | Entire line | $1/n$ | $\log n$ | Exact prime powers | $R(n)=\sum_{p^e\parallel n}(p^e-1)$ |
| [Layer $k$](#chart-power-layers) | $W_k=W\to\infty$ | $1/n$ | $\log W$ | Fixed $k$ | Sharp lower scale $W^{k+1}/((k+1)\log W)$ |
| [Small radical](#chart-power-degree) | $\operatorname{rad}(n)\le n^\alpha$ | $1/n$ | $\log T$ | $k=\lceil1/\alpha\rceil$ | Sharp leading coefficient $\lambda^{k+1}/(k+1)$ for $T^{k+1}/\log T$ |
| [ABC cost](#chart-power-abc-cost) | Fixed $0<\epsilon\le1$ | $1/c$ | $\log\log c$ | Exact multiples required | At least order $(\log c)^3/\log\log c$ |
