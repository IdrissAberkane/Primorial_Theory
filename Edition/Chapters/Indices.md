# Can one new prime serve two rows?

The demon has a different job here. To keep twins out of a window it must arrange at least one strike at every candidate centre. To keep Mersenne primes out of a block of prime exponents it must arrange at least one **divisor** on every row. The same holds for Fibonacci primes. Now the possibilities at a new prime depend on which exponent we are testing.

## INDEX.EX001 · Four decisions at zero

For a prime $p>5$ take $N_p=2^p-1$ or $F_p$, where $F_0=0$, $F_1=1$ and each next term is the sum of the preceding two. Test primes $\ell\le\lfloor\sqrt{N_p}\rfloor$. A divisor of a [Mersenne term](#CH25.PROP018) has residue 1 modulo $2p$. For a [Fibonacci term](#CH25.LEM025) the two possible residues are $1,-1$. Here is the full basic test on four rows.

* $M_{11}=2047$. Of 23 and 45, only 23 is on the prime list. It divides, leaving 89.
* $M_{13}=8191$. The candidates are $27,53,79$. Only the last two are prime. Neither divides, so the term is prime.
* $F_{17}=1597$. The candidates $33,35$ are composite. The empty trial list certifies a prime term.
* $F_{19}=4181$. Of $37,39$ only 37 is prime. It divides, leaving 113. Retaining only the plus sign would have given the wrong answer.

Here and below **eligible at zero** means that the term is prime. At other addresses we ask only whether its fixed list gives a hit. For any one family the arithmetic volume is a set of prime indices, often $X<p\le2X$. Its master modulus is the product of the distinct primes on all the lists. One common uniform address $t$ gives the independent digits $t\bmod\ell$ of this product. Each row asks for
$$
 t\bmod\ell=-N_p(2p)^{-1}\bmod\ell .
$$
Thus the [mean number of hits](#CH25.PROP019) is $\lambda_p=\sum_{\ell\in\mathcal Q_p}1/\ell$. For example at $M_{13}$ the two requested digits are 5 at 53 and 4 at 79. Both differ from zero. The [stronger divisor test](#CH25.LEM026) can discard 53 because it is neither 1 nor $-1$ modulo eight. This changes the reference mean and preserves the physical answer.

**What forces different witnesses?** Within one family two different prime indices have coprime values by [strong divisibility](#CH25.LEM024). At zero a prime cannot hit both. If the demon has removed every prime term from the volume, the hits there give a **matching**, one prime for each row with no prime serving twice. At a translated address merely hitting every row can be cheaper. Nor may we assume coprimality [between the two families](#CH25.COR008).

## INDEX.LEM001 · Exchange one digit after asking for a matching

Take any finite system of rows making residue requests on prime lists. Fix all digits except the new one at $q$, recording the earlier outcome as $u$ with probability $w_u$. The new digit is independent and uniform on a common allowed set. Let $V_u$ consist of its values giving a full matching.

If the earlier hits already match all rows, $V_u$ is the whole allowed set. Otherwise, erase one row at a time. Whenever the remaining rows can be matched, include that erased row’s request at $q$ if it has an allowed one. The union is exactly $V_u$. Indeed any new matching has to use $q$ once. Deleting its recipient leaves the required old matching. Conversely we may extend any such old matching by that request.

Now give the observer a successful address chosen according to the conditional law. For two distinct allowed digits $s,t$ put
$$
 D=\sum_u w_u\#V_u,\quad
 L=\sum_{s\in V_u,\,t\notin V_u}w_u,\qquad
 R=\sum_{t\in V_u,\,s\notin V_u}w_u .
$$
Suppose $D>0$. Exchange $s$ and $t$ on the new clock. The total variation between the original and the exchanged success laws is
$$
 \boxed{\quad\frac{L+R}{D}\quad\text{with the old digits,}\qquad
              \frac{|L-R|}{D}\quad\text{without them.}\quad}
$$
In particular the full group of permutations of the new digit preserving the conditional law permutes freely within classes of **identical columns** $(\mathbf1_{s\in V_u})_{u:w_u>0}$. Once the old digits are erased, a class needs only identical **column mass** $\sum_{u:s\in V_u}w_u$.

**Proof.** Each allowed cell in a successful row $u$ has conditional mass $w_u/D$. In a row with exactly one of the two digits, the moved mass is $w_u/D$. Summing before taking absolute values cancels two copies of the smaller of $L,R$. For a general permutation compare the probability at each cell, or at each column after projection. This proves both group descriptions. ∎

Here is FINOGA in this experiment. **Galois** supplies the actual residue restrictions, including the [permutation of the Fibonacci roots](#CH25.LEM025). **Noether** asks what the exchange leaves unchanged. Each $\#V_u$ and their weighted sum survive every relabelling. **De Finetti** asks what the observer could exchange without changing the law. For an involution $\tau$, a reading $Y$ paired with $\tau Y$ is exchangeable exactly when $Y$ has the same law as $\tau Y$. The two defects above measure this failure exactly, since the first coordinate recovers $Y$.

## INDEX.PROP001 · A shared request and a repeated payment

Suppose two rows have independent private hit events of probabilities $a,b$. Each requests one digit at the same new prime $q$, with probability $w=1/q$, independently of the private tests. Whether the two digits coincide or differ, the matching probability is
$$
 P=ab+w\{a(1-b)+b(1-a)\}.
$$
If both private tests succeed, any digit works. If just one succeeds, exactly the request of the other row works. If neither succeeds, no digit gives a matching. This proves the formula. When the requests coincide, the chance of hitting both rows exceeds $P$ by $(1-a)(1-b)w$. With distinct requests it equals $P$. The product of the marginal hit probabilities in either case exceeds $P$ by
$$
 (a+(1-a)w)(b+(1-b)w)-P=(1-a)(1-b)w^2 .
$$
Thus a repeated prime has a price even when its two requested phases disagree.

## INDEX.EX002 · Two ways of seeing 173

Take [the restricted lists](#CH25.THM021) for $F_{29}$ and $F_{43}$. The first row asks for 44 at 59 or 127 at 173. The second asks for 168 at 257 or 66 at 173. We use these short lists to study matching. A decision about primality needs the full divisor test.

![Before adding 173, the two private digits leave four possibilities. When just one row is paid, only the request of the other row gives a matching. Swapping 66 and 127 changes 314 of the 487 successes.](../Figures/indices.svg)

At 66 the first row needs the hit at 59, leaving 257 choices. At 127 there are 59 choices. Each other column admits one choice. This gives $D=487$ in counting units. The two special columns have one success in common. Hence the observer who sees all digits measures $314/487$, while the one seeing just 173 measures $198/487$. On this clock the two groups both permute the other 171 digits freely and fix the two special digits. Equal groups do not imply equal defects.

<!-- index-lab -->

[Check the counts](#index-certificate) after excluding the two known off-list requests, as in [the conditioned test](#CH25.THM022). The 59 and 257 clocks then give 58 and 256 possibilities. The number of successes drops to 485. Alternatively keep the original private tests and give both rows the same request at 173. This is a separate model. The number of matchings counted once per successful address remains 487. A further $58\cdot256$ addresses hit both rows but cannot pay them separately.

What if many such pairs of lists interact? We next [count the assignments that describe the same success](#matching).

## Discrepancy blowout chart for prime indices

| Problem | Volume | Reference | Units | Test | Conclusion |
|---|---|---|---|---|---|
| [Four decisions](#chart-index-rows) | Prime indices | Full divisor lists | Hits | Test zero | Two eligible, two excluded |
| [New digit](#chart-index-digit) | One more prime | Successful addresses | Variation | Exchange two phases | $(L+R)/D$ or $\lvert L-R\rvert/D$ |
| [Symmetry group](#chart-index-group) | Conditional law | Permute the new digit | Classes | Retain or erase history | Identical columns or equal masses |
| [One shared prime](#chart-index-double) | Two rows | Private hits independent | Probability | Match distinct primes | Product excess $(1-a)(1-b)w^2$ |
| [Actual phases](#chart-index-173) | Restricted lists | 487 successes | Variation | Exchange 66 and 127 | $314/487$ or $198/487$ |
