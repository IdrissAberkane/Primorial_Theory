# SR6 · Order of the late tests

**Disposition.** Include the fixed-origin comparison in the twin-prime discussion following [Chapter 25](../../Chapters/CH25.md#CH25.COR001), with the analytic lemma and proof in the same section or a supporting appendix. Keep the question about the increasing path open. The [intake](../../NextVersion/StaticReview.md) and its archive identify the three sources by the filenames below. This audit used the Markdown and numerical tables as evidence and ran no program from that archive.

## Decisions and qualifications

| Source | Decision | Location and scope |
|---|---|---|
| Shuffle.md, §§1–2 | Include | ROTATE.LEM001 and PROP001. Charge disjoint departure intervals, measure the clipped and signed sums in nats, and compare them only after a common cap. The actual rule always departs at the first test read. |
| Shuffle.md, §§3–5 | Strengthen | ROTATE.THM002 and COR001. One probability event controls even the sum of stepwise worst scores. A prescribed assignment can use the deterministic early count. The family of all assignments needs a common supply of forced late departures or permanent sites. |
| Singletons.md, §§1–5 | Revise and include with analytic inputs stated | ROTATE.LEM002 and THM001. The one-orientation inequality at exponent $1/3$ is recovered exactly. A second charge for all-large triples allows an earlier switch and a positive lower bound at $X^{3/20}$. The finite proof of the numerical margins does not verify the prime distribution inputs. |
| Rotation.md, §§1–5 | Strengthen | ROTATE.THM003 and COR001. Take records only above $Y=z^{3/10}$. This makes the cut interior even relative to $Y$. The comparison of the two physical stops uses true first hits. |
| OrderCases.md, §§1, 2 and 4 | Include selected examples | ROTATE.EX001. One physical subinterval refutes additivity of separate suprema. The grid at 1000 illustrates the change of threshold on return. |
| Transfer of a typical order to the increasing order | Decline | A fixed permutation can belong to every exceptional set. Neither the finite cases nor the average proves the strict quarter. |

## Audit of the analytic step

The pre-existing [prefix certificate](../Chapters/Prices.md#PAIR.THM001) supplies the fixed-origin count through both entry powers, with room in the exponent. The [short sieve](../../Chapters/CH25.md#CH25.LEM002) controls each progressional class. An earlier bounded signed sum follows directly from [the relative estimate](../../Chapters/CH22.md#CH22.THM004), using whole periods and a final remainder if necessary. This avoids applying the prefix theorem at $z^{200/427}$ with an interval of length $H\sim z^2/6$ exactly at the boundary. For a limiting lower exponent one can first take any smaller exponent.

The estimates needed on the prime arm are the classical Bombieri–Vinogradov theorem for prime indicators below a fixed power margin from $1/2$ and the ordinary dimension-one linear sieve. The lower sieve parameter is in $(2,4]$. The marked upper parameter is in $(1,3]$ at a sufficiently small fixed power margin, since $(1/2-u)/a>1$ and $(1/2-a)/a\le3$. The switched upper sieve uses parameter tending to $5/2$. Small powers of logarithms in the weighted error sums can be absorbed by the available savings. The marked divisor $qd$ identifies $q$ because the other prime factors are all at most $X^a$. The argument uses no conjectural prime-pair theorem.

The packet invokes an external convolution theorem on rectangles. ROTATE.LEM002 instead proves precisely the needed estimate from the [Siegel–Walfisz input](../../Chapters/CH21.md#CH21.PROP007), elementary character theory and a separated-frequency calculation. The restriction by the extra factor of an imprimitive modulus must stay on **both** axes. For fixed extra factor the coefficient sequences are independent of the primitive conductor. A coprime principal term cannot be replaced by the full mass without estimating products meeting the modulus. The large prime factors give that error with a power saving. No distribution result for a sharp product cutoff is assumed. The edition now derives the specific prime and linear estimates from [the one-endpoint argument](../Chapters/Static.md#STOP.THM006). The transition strips can be costed per residue with integer counts. The smooth estimates use a larger log saving before paying the derivative costs. The two profile bounds also follow on the required range through four. All three applications absorb the polynomial weights before sending the sieve approximation tolerance to zero. These arguments avoid relying on external theorem numbers in the packet.

At $u=1/3$ the all-large triple integral vanishes. The first integral then equals the source's $J(a)$. For a lower $u$, the argument with four factors requires $a+3u\ge1$. With three large factors and a squarefree product, any of the three can be marked. Charge one third for each, leaving the other two sorted. The upper count is allowed to include equal factors, and the original lower count discarded squares at cost $o(W)$. The switched count before weighting has coefficient four because the candidate prime interval is half of $X$ and the sieve multiplier is $8C_2/L$. In the final semiprime exclusion both primes must exceed $z/2$ if both are at most $z$. This removes $o(W)$ products by a two-class upper sieve in the other factor.

## Why the order matters

The random orders here only permute fixed labels. In [PRICE.THM001](../Chapters/Prices.md#PRICE.THM001) randomness also enters the residue placements on the translated board. No estimate for its exceptional phases implies an estimate at this particular origin.

The upper cover of nonpermanent competitors can count several unread labels on a site. Its use is confined to bounding the excess. Departures in the logarithmic integral are disjoint. The new small-prime estimate bounds the total of these covers by half a square of weighted priorities. The separate large-prime concentration starts at $Y$ because the strengthened singleton bound guarantees enough forced exits above that threshold. For $b=x$ the tail exponent is at least a constant times $z^{1/25}$. The rectangle error then need only be bounded for a worst order, while its expected supremum is $O(1/\log z)$.

For the cyclic cut, the record comparison is with the preceding cumulative value of each suffix. The final pre-test population is positive even under extinction. A regularized logarithm is essential since the last test may remove everybody. At the physical stop the decreasing threshold is reset on returning to the smaller primes. The suffix through the upper half of the second run prevents a crossing at this jump only for sufficiently large $z$. The individual endpoint correction is bounded because actual prime endpoints remain throughout. This comparison does not extend an arbitrary assigned-departure experiment to an individual-prime sieve.

## Independent finite evidence

The accompanying standard-library script uses integer outward rounding and a rational tail for the inverse-hyperbolic-tangent series. With 4096 equal subintervals per nonempty range, lower bounds for the coefficient in units of $W$ are as follows.

| $a$ | $u$ | Lower bound |
|---|---|---|
| $1/8$ | $1/3$ | $0.08453696$ |
| $0.126$ | $1/3$ | $0.07209440$ |
| $0.13$ | $1/3$ | $0.02250085$ |
| $0.13$ | $0.30$ | $0.15128041$ |
| $0.15$ | $0.285$ | $0.01862305$ |

The first three agree at the displayed precision with data/singletons.csv. Exact enumeration finds a strict discrepancy in 4504 of the 5040 orders on the 29 subinterval, checking all 20160 assignments and orders and the stepwise extremum in all 448 distinct step contexts. At 1000 independent integer divisibility tests recover the 18429 singleton labels, 506 forced sites at the selected prime, the cut at 43, the stop on returning to 13 and the two terminal counts. This checks selected entries in data/shuffle_joint.csv and data/rotation.csv, without claiming a replay of every grid.
