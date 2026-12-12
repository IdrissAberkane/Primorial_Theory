# CH06 · Multiplicative bounds on divisor faces

**12 December 2026.** [DivisorFaces.lean](Checked/DivisorFaces.lean) checks 25 theorems in `Primorial.DivisorFaces` using Lean 4.36.0 and its bundled `Std`. The program treats the finite step from the pointwise [Chapter 5](../Chapters/CH05.md) estimate to the hereditary bounds of [Chapter 6](../Chapters/CH06.md). The question comes from [ARC §08](../Archive/S08.md).

## What the proof assumes

The fixed included primes have product $d_0>0$. The fixed excluded primes are omitted. Each free axis $q$ chooses between leaving the current positive index $d$ unchanged and replacing it by $dq$. The code counts labelled choices. For distinct free primes not in $d_0$, unique factorization gives a bijection between choices and the divisors in the face. The algebra also works for repeated labels with multiplicity.

A nonnegative function $H$ satisfies $H(dq)=H(d)w(q)$ on positive indices. A quantity $f$ on the vertices satisfies $f(d)\le H(d)$. With two nonnegative weights $a(q),b(q)$ per axis, the weighted sum is bounded by

$$
 H(d_0)\prod_{q\in F}\left(a(q)+b(q)w(q)\right).
$$

For $f=H$ the formula is exact. The sum of the weights uses $w=1$. The ordinary average takes $a=b=1$ and divides by $2^{|F|}$. In the CCT application set $f=\mathscr D$, with value one on empty rows, $H(d)=C d^{-1/24}$ and $w(q)=q^{-1/24}$. The constant absorbs the small rows. The formal proof assumes the pointwise input. The written proof in Chapter 5 supplies the analytic estimate. The value one for an empty row belongs to this extension of the bound, with no angular mean assigned to that row.

The reverse comparison uses a jump of the angular counting function. Every nonempty row of $K$ angles has a jump of at least $1/K$, so $\mathscr D(d)\ge d^{-1/2}$ since $K\le\sqrt d$. The empty-row convention also satisfies this inequality. Applying `mass_mono` and `exact_product` to this lower function gives the corresponding independent lower product with exponent $1/2$.

The equality `exact_product` also allows signed functions. For a finite prime set $S$, the choice $H(d)=(-1)^{\sum_{q\in S}v_q(d)}$ gives $w(q)=-1$ on $S$ and $+1$ off $S$. With both weights equal to one, a face average annihilates this sign precisely when a free axis belongs to $S$. The [figure generator](../Tools/ch06_boundary.py) verifies the resulting variance formula in rational arithmetic for all seven dimensions of the 30,030 cube.

## Conditioning and moments

The inclusion probability $p(q,d)$ can use the earlier decisions encoded in the product $d$. For distinct primes the product identifies that full history. Give each direction an inclusion lower bound $r(q)$ with $0\le r(q)\le p(q,d)\le1$. Assume $0\le w(q)\le1$. If the two continuation bounds are $B,Bw(q)$, one step gives

$$
 (1-p)x+py\le (1-r+rw)B
 \quad\text{for}\quad x\le B,\quad y\le Bw,\quad B\ge0.
$$

The gain from replacing $p$ by $r$ in the bound is $(p-r)(1-w)B\ge0$. Applying the inequality from the leaves upwards yields the independent product bound at the lower probabilities. This argument permits $f(dq)>f(d)$.

The second moment uses $H^2$ and $w^2$. The same product theorem applies to any positive moment once the corresponding pointwise and multiplicative identities are supplied. The threshold theorem bounds the weighted sum of $\tau\mathbf1_{\{f\ge\tau\}}$. The threshold must be positive to divide by it.

## Independent finite comparison

The [face certificate](../Certificates/ch06_faces.py) enumerates all 64 divisors of $30030$ directly. It computes the angular discrepancy both by the range of the centred counting function and by the greatest surplus on a circular sector. The three empty rows are $1,2,3$. Both square-root endpoint conventions coincide because every divisor is squarefree.

The vertex values for $d_0=5$ and $F=\{2,3\}$ are

| $d$ | 5 | 10 | 15 | 30 |
|---|---:|---:|---:|---:|
| $\mathscr D(d)$ | $1$ | $2/3$ | $1/2$ | $1$ |

Their mean is $19/24$. The edge from 15 to 30 has mean $3/4$, greater than the value at 15. The formal example checks the arithmetic in units of $1/6$ with the four observed values given explicitly.

On this finite cube $\max_d d\,\mathscr D(d)^{24}=30$, attained only at 30. The certificate uses the resulting finite bound $(30/d)^{1/24}$ to test the transfer. No global numerical value of $C$ is inferred. All 729 faces were checked against direct divisor filtering, giving 4,096 vertex incidences. Uniform, independent and history-dependent rules gave 2,187 probability laws. At orders 1 and 2, integer bisection encloses each 24th root in a rational interval of width at most $10^{-12}$. At orders 24 and 48 all formulas are rational. The 8,748 two-sided moment comparisons and 26,244 threshold comparisons passed. For the lower adaptive comparison the test uses the upper conditional inclusion probabilities, by reversing the one-step argument for the decreasing lower function $d^{-1/2}$. For the two rational orders the adaptive bound was strict in 1,278 comparisons.

## Compiler record

| Theorems | Scope |
|---|---|
| `vertex_count`, `base_vertex`, `divides_vertex` | Cardinality, inclusion of the base and divisibility at every vertex |
| `total_append`, `free_sum`, `mass_append`, `factors_append` | Labelled sums and composition of blocks of axes |
| `exact_product`, `total_weight`, `forced_out`, `forced_in` | Multiplicative factorization and frozen choices |
| `independent`, `normalized` | Independent specialization and total probability |
| `mass_mono`, `weighted_face`, `uniform_face`, `base_lower` | Comparison on a face and the base contribution |
| `second_envelope`, `second_majorant`, `second_moment` | Squaring the pointwise hypotheses and transferring the second moment |
| `one_step`, `factors_pos`, `adaptive_face` | Backward induction for conditional inclusion probabilities |
| `threshold`, `example_mean` | Tail comparison and the example above |

Compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Source SHA-256 `d3c89a21df2931aa56f93120f391fde1633b8b9147dafb643c71f50a3850ab06`. All declarations passed with warnings treated as errors. Each has a `#print axioms` command. The proofs of `base_vertex` and `independent` use no axioms. The proofs of `divides_vertex`, `mass_append` and `example_mean` use `propext`. The proof of `vertex_count` uses `propext` and `Quot.sound`. The other proofs use `propext`, `Classical.choice` and `Quot.sound`.

Run from the project root.

```sh
python3 -B Certificates/ch06_faces.py
cd Lean
lean -DwarningAsError=true Checked/DivisorFaces.lean
```
