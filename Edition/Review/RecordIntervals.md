# Record intervals and support optima · Two endpoint checks

**Finding.** For every prime $13\le p\le10^7$, the residual maximizing Robin’s score on the support through $p$ is unique and the resulting integer is a strict ordinary record. This conclusion requires neither enumerating every ordinary record in that range nor deciding Robin’s inequality. Beyond the range the general implication remains open.

## Where a tie matters

In [the exact recursion](../Chapters/Recursion.md#BLOCK.THM002), the rival must be **strictly smaller**. Equal gain then defeats the candidate. A separate enumeration by ordered exponents through $48P_7=24,504,480$ gives 597 profiles and 39 records. In this list
$$
 R(332640)=R(360360)=48/11.
$$
Only the first is a record. For $t=48$ the profile at width three loses to $1260$, widths four through six win, and width seven loses to $21621600$. The two outer losses, together with [the interval property](../Chapters/Recursion.md#BLOCK.THM001), exclude all further widths. A plot clipped at its budget alone could never certify that last statement.

In [the search](../Checks/recursion.py) the wider challenger pays the intervening product $z$ and the largest eligible tail is at most $\lfloor(t-1)/z\rfloor$. Once even 1 is ineligible, no larger gap can help. For the narrower challenger the bound is $zt-1$. Once this admits the largest available tail, further narrowing raises the target gain without increasing the available gain. The stopping rules and the inclusive last width agree with these comparisons. Inside the recursion the caps must be weakly decreasing so that sorting a replacement cannot violate one. The eventual zero cap follows already by testing when the next power of two reaches $r(r+1)$.

## The exact test with fractional tails

Write $b=\log t$ and let $U_2(x)$ be the greatest log gain on **optional** digits $(q,j)$, $j\ge2$, at log budget $x\ge0$. Allow each digit a fraction between zero and one, without restricting its base to the current support. In decreasing order of $g(q,j)/\log q$, take whole digits and at most one final fraction. Each positive rate threshold leaves a finite list since $g(q,j)<q^{-j}$. Moving mass to the higher rates proves optimality. Thus $U_2$ is continuous, strictly increasing and concave. Rate ties give the same value in either order.

At a [support optimum](../Chapters/Optima.md#OPT.LEM001), the unrestricted tangent comparison places every purchased digit strictly above every skipped digit. Thus $\log W_2(t)=U_2(b)$. The [two comparisons](../Chapters/Optima.md#OPT.THM002) work for **any** such equality with $t$ supported through $p=p_i$. Write $r=p_{i+1}$. Keep the first layer integral, allowing any width from zero on. Then $P_i t$ beats every strictly smaller competitor with a fractional tail exactly when
$$
 \begin{aligned}
 U_2(b+\log p)-U_2(b)&\le g(p,1),\\
 U_2(b)-U_2(b-\log r)&\ge g(r,1)\qquad (t>r).
 \end{aligned}
$$

For a width below $i$ let $L$ be the sum of the released first-digit costs. The increase $U_2(b+L)-U_2(b)$ per unit of $L$ decreases weakly as $L$ grows from $\log p$. Each released first-digit rate is at least the one at $p$. For a width above $i$ the first-digit cost $L$ begins at $\log r$. The loss $U_2(b)-U_2(b-L)$ per unit increases weakly, while each added first-digit rate is at most the one at $r$. If $L\ge b$ no strictly smaller rival of that width exists. At equal width strict increase suffices. Both comparisons allow equality since every strictly smaller challenger gives up some budget. Conversely, if a displayed test fails strictly, continuity allows a small budget reduction on the offending adjacent width while retaining a larger gain. The second test is required only when this reduction is possible.

This relaxed comparison covers every integer rival. First sort its prime exponents by [the digit exchange](../Chapters/Robin.md#ROB.LEM002), which never increases size or lowers gain. Its shifted tail is a feasible whole purchase. Failure of a fractional test need not produce an integer rival.

At fixed $t$ the first inequality becomes harder with increasing $p$ since the left side increases and the right side decreases. The second becomes easier with increasing $r$ for the same reason with the inequality reversed. Across a block of supports test the first at the **last** and the second at the **first**. Their intersection is an interval contained in the true record interval.

## What one price misses

At $p=71$ and $t=3326400$, the last purchase $(11,2)$ earns about $0.00314743$ per unit, less than $0.00317114$ on the new prime 73. A single price cannot separate all purchases from all omissions. But releasing $\log73$ debits that whole purchase, all of $(5,3)$ and $\log(73/55)/\log2$ of $(2,7)$. The cost exceeds $g(73,1)$ by about $14.53\%$ of that gain. In the other direction the budget $\log71$ buys $(2,8)$, $(3,5)$ and $\log(71/6)/\log13$ of $(13,2)$. The gain falls short of $g(71,1)$ by about $28.58\%$.

Of the 2,579 supports through 23,159, the particular tangent price at the optimum [certifies 95](../Chapters/Optima.md#OPT.EX001). Allow a price between the highest skipped optional rate and the lowest purchased one. Its interval must meet the interval between the first rates at $r$ and $p$. This certifies 2,347 supports. The new comparison certifies all of them with 81 tests on either side. Every maximizing residual in this initial range agrees individually with the earlier shifted record calculation.

## How to reproduce the larger census

Run `python3 -B Edition/Checks/record_intervals.py` at the repository root. The [certificate](../Checks/record_intervals.py) uses a prime sieve, integer bounds on primorials and outward decimal enclosures with 34 significant digits. It uses no table of ordinary records or downloaded numbers.

1. For $N=10^7$ start at $U=N^2>\log n$ by [the support bound](../Chapters/Optima.md#OPT.LEM001). With $b_2(v)$ the binary length, put $R=U b_2(U)$. Each purchase satisfies $q^j(b_2(q)-1)<R$. In particular $q^j<R$ and each column contributes at most $b_2(R)$ to $\log t$. Replace $U$ by $\lfloor3N/2\rfloor+1+\lfloor\sqrt R\rfloor b_2(R)$ whenever smaller, using $\theta(p)<3N/2$. Strict descent ends at $15,560,397$ with $R=373,449,528$.
2. The 894 listed digits have disjoint rate enclosures. An omitted digit has rate below $1/(R\log2)$, whereas the tangent price is above this threshold. Of the listed digits, 880 clear it. Thus the 881 prefixes including the empty one contain every optimum. For every fractional comparison the stored list reaches the requested budget. Integer products locate the last whole prefix before interpolation.
3. Enclose each needed primorial between two integers times a common power of two. After multiplying a block of 128 primes shift the lower product down and the upper up, retaining 128 leading bits with any upper carry. Repeat with a partial block for the requested endpoint. Apply the increasing logarithm with outward rounding. The [single crossing proof](../Chapters/Optima.md#OPT.THM001) permits midpoint searches with both sublists including the winning index. Each chosen score has a lower endpoint strictly above every competing upper endpoint. A singleton list needs no further comparisons. There are 24,243 score evaluations.
4. The 731 adjacent runs cover all 664,574 supports from 13 through 9,999,991, with 731 comparisons on each side. The smallest slack divided by the corresponding first-digit gain lies between $0.00038188239$ and $0.00038188240$ on the narrower side at $p=6486941$, and between $0.00008370014$ and $0.00008370015$ on the wider side at $p=1673183$. Monotonicity of the ratios on each run justifies checking their minima at the indicated ends.

[The enlarged calculation](../Chapters/Optima.md#OPT.EX002) and the original search answer different questions. [The ordinary census](Recursion.md) also bounds the Robin score above 5040 through $10^{10000}$. The larger support calculation here concerns record status alone.
