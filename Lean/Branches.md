# CH04 · Verification of branch phases and nearest representatives

[Checked unit](Checked/Branches.lean) · [Chapter 4](../Chapters/CH04.md) · [Notation](../Foundations/NOTATION.md) · [Proof audit](../PROOF_AUDIT.md)

**12 December 2026.** Lean checked 22 theorems in `Primorial.Branches`. The unit imports only `Std` from [Lean 4.36.0](lean-toolchain), compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. It uses no Mathlib or network access.

## Coordinates of a branch

For positive integers $D,R,S$, the phase $p/D$ gives a child numerator $B(D,p,n)=p+Dn$ at denominator $DR$ when divided by $R$ after adding $n$. An old frequency $h/D$ with an added $n/R$ therefore uses $p=Rh$. Its frequency is $(Rh+Dn)/(DR)$. The sign convention agrees with the positive exponent in [ARC §04](../Archive/S04.md).

For two successive radices, use $j=n+Rm$ for the branch and $t=Su+v$ for the sample index. Here $n,u$ range from $0$ to $R-1$, while $m,v$ range from $0$ to $S-1$. The exact identity behind the split is

$$
\frac{(Su+v)(p+D(n+Rm))}{DRS}
=
u\frac{p+Dn}{DR}
+v\frac{p+Dn+DRm}{DRS}
+um.
$$

The last term counts whole turns. The proof in Lean clears denominators. In particular it retains $vn/(RS)$, which couples the two digits. Taking $p=RSh$ gives the split for the old frequency $h/D$.

## Scope of the checks

The last column reports `#print axioms`. **P** stands for `propext`, **C** for `Classical.choice` and **Q** for `Quot.sound`. All integer divisions use Euclidean remainders. The centring convention agrees with the [affine unit](Spiral.md).

| Theorem | Precise content | Axioms |
|---|---|---|
| `join_index` | Legal digits $n,m$ encode an index below $RS$. Remainder and quotient by $R$ recover them. | P, Q |
| `split_index` | Every index $0\le j<RS$ with $R>0$ has such digits and is recovered by the encoding. | P, Q |
| `time_index` | The time index $Su+v$ lies in the same range and division by $S$ recovers $u,v$. | P, Q |
| `nested_branch` | $B(DR,B(D,p,n),m)=B(D,p,n+Rm)$. | P, C, Q |
| `phase_split` | The displayed identity after clearing $DRS$, including the exact term $DRS\,um$. | P, C, Q |
| `phase_mod` | The two phase numerators agree modulo $DRS$ after removing the whole turns. | P, C, Q |
| `root_split` | At $D=1,p=0$ the residue modulo $RS$ has numerator $Sun+vn+Rvm$, giving the $R$- and $S$-root phases and the retained twist. | P, C, Q |
| `kernel_phase` | With $p=RSh$, the $u$ frequency is $Sh/D+n/R$ and the $v$ frequency is $h/D+n/(RS)+m/S$, as a common-denominator congruence. | P, C, Q |
| `root_power` | Multiplying the phase numerator by $R$ gives $Rp$ modulo $DR$ for every $n$. | P, C, Q |
| `nearest` | If $2\lvert k\rvert\le D$, then $\lvert k\rvert\le\lvert k+Dn\rvert$ for every integer $n$. | P, Q |
| `nearest_strict` | The comparison is strict for $2\lvert k\rvert<D$ and $n\ne0$. | P, Q |
| `half_tie` | If $2k=D$, taking $n=-1$ gives $-k$. | P, C, Q |
| `wrapped_strict` | For $2\lvert k\rvert<D$ and $0<n<R$, every representative $k+Dn+DRj$ has greater absolute value than $k$. | P, C, Q |
| `centre_split` | Every $p$ has the form $\sigma_D(p)+Dc$ for some integer $c$. | P, C, Q |
| `centre_label` | If $p=k+Dc$ and $D\ne0$, then $p+Dn\equiv k\bmod DR$ iff $n\equiv-c\bmod R$. | P, C, Q |
| `gauss_interior` | For $\gcd(D,R)=1$ and $0<2h<D$, $k=\sigma_D(Rh)$ is nonzero and $2\lvert k\rvert<D$. | P, C, Q |
| `gauss_nearest` | Under these assumptions the centred child is strictly closer than all wraps of every other child. | P, C, Q |
| `gauss_flip` | For $D>0$, $\sigma_D(Rh)<0$ iff $2[Rh]_D>D$. | P, C, Q |
| `gauss_list` | Filtering an arbitrary list by the two preceding sign tests gives identical lists, including multiplicities. | P, C, Q |
| `seven_flips` | For $D=7,R=3$ the old positive representatives $1,2,3$ have exactly one flip, at $h=2$. | None |
| `seven_complete` | For $D=7,R=3,h=1$ all three labels fail the cancellation test at $L=3$. | None |
| `seven_window` | At $L=7$ the centred numerator $3$ passes the test. The next numerator $10$ has $7\cdot10\equiv7\bmod21$ and fails it. | None |

For $N=DR$ the predicate `cancelled N L z` means $z\not\equiv0\bmod N$ and $Lz\equiv0\bmod N$. With $N=21$, the first branch has $z=3$ and completes a full cycle in seven samples. The next branch has $z=10$ and leaves a nonzero phase after seven samples. The modular tests distinguish the two windows. The complex geometric sum, its magnitude ordering and the energy identities are proved in the manuscript. This unit checks their integer inputs.

## Reproduction

From the project directory, check all units with

```sh
python3 -B Lean/check.py
```

For this unit alone, run the following from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Branches.lean
shasum -a 256 Checked/Branches.lean
```

Verified SHA-256 of `Checked/Branches.lean`

`59f96c04ea8851a1292f52ac5dab2a53b8e0bf7110ccdf0264674511009b5894`
