# Can a small average defect hide a large reading?

At a prime $q$, draw one endpoint from an intact pair and one from the full list of surviving endpoints, independently and uniformly on their respective lists. Hide the two labels identifying the lists. Can an observer tell which draw came first?

In [the physical window](#static), a broken pair can leave one endpoint on the second list. This makes the question meaningful. The **signed price** of a residue is exactly twice the change in one event probability when the two draws exchange places. We will first keep the prime fixed. We will then give the observer a whole CRT address.

## READ.LEM001 · What one exchange measures

Keep the increasing physical tests, the individual departures, the paired departures and the inclusive stop fixed. At each charged prime put
$$
 P_q(a)=F_q(a)/(2R_q),\quad J_q(a)=E_q(a)/N_q .
$$
Here $R_q$ counts intact pairs, $N_q$ individual endpoints, and $F_q,E_q$ count their respective endpoints in class $a$ just **before** the test. On the event “first residue $a$, second residue different from $a$”, subtract the probability after the exchange from the one before. Twice this difference is
$$
 2\big(P_q(a)(1-J_q(a))-J_q(a)(1-P_q(a))\big)
 =2(P_q(a)-J_q(a))=f_q(a).
$$
It follows that the positive part $C_q(a)=[f_q(a)]_+$ satisfies
$$
 \sum_a C_q(a)=2\operatorname{TV}(P_q,J_q),\qquad
 \max_a C_q(a)=\max_a f_q(a)=\chi_q .
$$
Indeed the signed readings add to zero. This also proves that the two independent draws are exchangeable exactly when every reading vanishes. A single zero reading need not give this conclusion.

Keep $X=z^2$, $l=\log z$, $\beta=200/427$ and the split $x=\max(w,\lfloor z^\beta\rfloor)$ of [the original test](#STOP.LEM001). A late prime satisfies $x<q\le Q$, where $Q$ is the last charged prime. Put
$$
 M=\sum_{x<q\le Q}\chi_q,\qquad
 Y=\sum_{x<q\le Q}G_q(T_q),\qquad G_q=f_q\ \text{or}\ C_q .
$$
The variable $T_q$ selects a **reading**. Changing it leaves all the earlier physical decisions in place. The complete reference law $H_0$ is uniform on the CRT product of these clocks. Its digits are independent. The physical reading fixes them all at zero. The separate maximum $M$ omits just $O(1)$ of $\Xi_z$. By [the same estimates](#STOP.LEM001),
$$
 \max_{q,a}|G_q(a)|\ll l^{-3},\qquad
 0\le\mathbb E_{H_0}Y\le\sum_{x<q\le Q}2/q=O(1).
$$
For signed readings the expectation is exactly zero. The pairs of lists can be very different even when almost every digit has a small reading.

## READ.LEM002 · A variance bound for moving lists

For either choice, without any lower bound on the final twin count,
$$
 \operatorname{Var}_{H_0}(Y)\ll l/x.
$$

**Proof.** Each of the two populations is nested. Order individual endpoints by reverse time of departure, with the terminal endpoints first. In a separate list do this for both endpoints together at the departure of their pair. Each pretest list is now an initial segment in its own order. Its integers are distinct and in $[1,X]$.

Write $e(t)=\exp(2\pi\mathrm i t)$. For any segment $B$ of either list put $S_B(t)=\sum_{b\in B}e(bt)$. All the frequencies $a/q$, $1\le a<q\le z$ with $q$ prime, have circular separation at least $1/X$. Centre an interval of length $1/X$ at each. On that interval the central value of $|S_B|^2$ is at most its average plus the integral of the absolute derivative. Thus
$$
 \sum_{q,a}|S_B(a/q)|^2
 \le X\int_0^1 |S_B|^2+2\|S_B\|_2\|S'_B\|_2
 \le (1+4\pi)X\,\#B
$$
by orthogonality and the bound on the integers.

Group the primes by $r<q\le 2r$ and the corresponding prefix lengths by $m\le m_q<2m$, with dyadic bounds. Here $m_q$ denotes the length of the endpoint list in this proof only. For these prefixes build the binary subdivision of the first $2m$ positions, padding missing entries by zero. Each prefix uses at most one segment at each of $O(l)$ levels. Cauchy's inequality costs a factor $O(l)$. Summing the last display for all segments at one level costs $O(Xm)$ since they are disjoint. Thus the sum with the **different** prefixes $B_q$ at their respective frequencies is $O(Xm l^2)$ in this group.

For a uniform residue at $q$, the variance of its frequency in a list of length $m_q$ is
$$
 \frac1{q^2m_q^2}\sum_{a=1}^{q-1}|S_{B_q}(a/q)|^2
$$
by finite Fourier inversion. Both lists have at least $2R_q\ge 2H\log(q)/q\gg Xl/r$ entries by the inclusive stop. Summing $O(X l^2/(r^2 m))$ over the length groups gives $O(l/r)$. Summing over the prime ranges gives $O(l/x)$. Multiply the frequency difference by two, use the variance inequality for a difference and sum by independence across clocks. Clipping cannot increase variance, by comparison with an independent copy. ∎

An improvement uses the [one-prime endpoint argument](#STOP.THM006) to give $O_\theta(z^{-\theta})$ for each fixed $\beta<\theta<1/2$. Indeed through $z^\theta$ use $m_q\gg_\theta X/l^2$, costing $O_\theta(l^4/x^2)$ there. On the rest start the earlier estimate at $z^\theta$, giving $O(l/z^\theta)$. Apply this calculation with a slightly larger exponent still below $1/2$ to absorb $l$.

## READ.THM001 · A loss that hardly changes Haar

Fix $c>0$. Each of the signed and clipped readings satisfies
$$
 \boxed{\quad H_0\{Y\ge cl\}\le\exp(-c_1 l^5)\quad}
$$
eventually, with $c_1>0$ depending on $c$. Any law supported there has relative entropy at least $c_1 l^5$ from Haar. This statement concerns the fixed physical histograms even when the account stops early.

On the other hand suppose $M\ge cl$. Give each address a weight equal to its missed price $M-Y$. Normalize these weights to a probability law $H_1$. Then
$$
 \operatorname{TV}(H_1,H_0)\ll_c (lx)^{-1/2},
 \qquad D_{\mathrm{KL}}(H_1\Vert H_0)\ll_c 1/(lx) .
$$
Every permutation of the addresses therefore preserves this law to within $O_c((lx)^{-1/2})$ in variation. This includes each permutation of the labels on a single prime clock.

**Proof.** For a centred summand $Z$ take $|Z|\le b=B l^{-3}$ with one sufficiently large absolute $B$. For $s\ge0$, Taylor expansion gives
$$
 \log\mathbb E\exp(s Z)
 \le \frac{\operatorname{Var}(Z)}{b^2}(e^{sb}-1-sb).
$$
Sum over the independent clocks. With $sb=\beta l/2$, [the variance bound](#READ.LEM002) makes the sum $O(l^7 z^{-\beta/2})=o(1)$. The mean is bounded by [the exchange identity](#READ.LEM001). Markov's inequality at $cl$ gives the asserted exponent. Pooling the event and its complement in the relative entropy proves the cost for every forcing law.

Let $h=(M-Y)/(M-\mathbb E_{H_0}Y)$ be the density of $H_1$. Its mean is one, with variance $O_c(1/(lx))$. Apply Cauchy to $\mathbb E|h-1|/2$ and $\log h\le h-1$ on $h>0$ to the entropy. For any permutation compare both laws to their common uniform reference by the triangle inequality. ∎

At a [physical crossing](#STOP.THM001), the zero address itself gives a signed late reading at least $\beta l-3\log l-O(1)$. Thus for every fixed $0<c<\beta$ the rare event just studied **contains zero** on any such sequence. The near invariance of the missed-price law and the extreme behaviour of the distinguished address are compatible. No use of typical addresses can silently remove this exception.

## READ.COR001 · The cost along any order of disclosure

Take any law on late addresses. Reveal each digit once, choosing the next prime from the preceding observations. The physical test order defining the histograms remains unchanged. Given the past, compare the next digit of law $\mu_q$ with an independent fresh uniform reply of law $U_q$. Write
$$
 A_q=\operatorname{TV}(\mu_q\otimes U_q,U_q\otimes\mu_q)
$$
as in [the conditional exchange test](#CHOICE.THM003). For fixed $0<\epsilon<1$ and $c>0$, the probability of
$$
 Y\ge cl,\qquad\sum_{x<q\le Q}\chi_q A_q\le(1-\epsilon)cl
$$
is at most $\exp(-c_2 l^4)$ for some $c_2>0$. Under a law forcing the reading, the unweighted sum of the defects is consequently at least of order $l^4$ except with this probability.

**Proof.** Use the clipped reading to dominate both versions. Conditional on the past, projection gives $\operatorname{TV}(\mu_q,U_q)\le A_q$. The range of the exponential gives
$$
 \log\mathbb E_{\mu_q}e^{s C_q}
 \le\log\mathbb E_{U_q}e^{s C_q}+A_q(e^{s\chi_q}-1).
$$
Take $s=b_\epsilon l^3$ with $b_\epsilon>0$ small enough that the last parenthesis is at most $(1+\epsilon/2)s\chi_q$ at every step. The sum of the uniform logarithms is $O(s)$ by the same exponential chord and the bounded Haar mean. At each disclosure divide the exponential by its conditional expectation. The product has mean one by successive conditioning. Every prime occurs once, so the sum of the uniform logarithms is the same in every order. On the stated event the logarithm of the product is at least $scl\epsilon/2-O(s)$. Apply Markov and $\max\chi_q\ll l^{-3}$. ∎

A fixed zero word can afford these exchanges. At each disclosure its defect is $1-1/q$. To see what it would cost to **reuse the same physical centres**, keep the names of the primes in [a second experiment](#partners).

## Discrepancy blowout chart for late readings

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [One exchange](#chart-read-event) | Before a prime | Two endpoint lists | Probability | Interchange the draws | Signed price is twice the event difference |
| [Moving prefixes](#chart-read-variance) | Actual late clocks | Independent Haar | Variance | Signed or clipped | $O(l/x)$ |
| [Large readings](#chart-read-tail) | Same | Haar addresses | Nats | $Y\ge cl$ | At least order $l^5$ |
| [Lost price](#chart-read-weight) | $M\ge cl$ | Bias by $M-Y$ | Variation | Any permutation | $O_c((lx)^{-1/2})$ |
| [Fixed zero](#chart-read-zero) | Crossing sequence | Arithmetic address | Signed price | Retain late clocks | Zero belongs to the rare event |
| [Order of questions](#chart-read-order) | Any forcing law | Fresh uniforms | Exchange defects | Any prior-dependent order | Total order at least $l^4$ outside the stated exception |
