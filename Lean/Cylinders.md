# CH01 · Verification of cylinders and affine words

[Checked unit](Checked/Cylinders.lean) · [Chapter 1](../Chapters/CH01.md) · [Notation](../Foundations/NOTATION.md) · [Proof audit](../PROOF_AUDIT.md)

**12 December 2026.** Lean checked all 14 theorems below in the namespace `Primorial.Cylinders`. The unit imports only `Std` bundled with [Lean 4.36.0](lean-toolchain), compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. It requires no network connection or Mathlib installation.

## Scope of the checks

Here `Fin m` consists of the natural numbers below $m$. In the table, **P** means `propext`, **C** means `Classical.choice` and **Q** means `Quot.sound`. Each row gives the output of `#print axioms` for its theorem.

| Theorem | Precise content | Axioms |
|---|---|---|
| `join_split` | For $m>0$, splitting a cell below $mr$ into its residue and quotient by $m$, then rejoining it, recovers that cell. | P, C, Q |
| `split_join` | For $m>0$, $a<m$ and $j<r$, joining as $a+mj$ gives a cell below $mr$ which splits back to $(a,j)$. No coprimality assumption. | P, C, Q |
| `refine_residue` | For natural observations $x$, $[x]_{mr}=[x]_m+m[\lfloor x/m\rfloor]_r$. The manuscript uses positive moduli. | P, C, Q |
| `progression_injective` | For natural $a,d$ with $\gcd(m,d)=1$, equal residues of $a+di$ and $a+dj$ imply $i=j$ when both indices are below $m$. | P, Q |
| `progression_hits` | Under the same hypotheses, each target below $m$ occurs. The proof counts distinct cells in a finite list. | P, C, Q |
| `crt_pair` | For coprime $m,r$ and specified residues $a<m,b<r$, exactly one $x<mr$ has both residues. The proof chooses the digit of $a+mj$ by the progression result. | P, C, Q |
| `reflections_15` | Multiplication by 11 reverses only the 3-coordinate and multiplication by 4 reverses only the 5-coordinate. Both square to the identity modulo 15 and their product reverses both signs. | P, C, Q |
| `additive_box_6` | For every natural offset and target, the box $a+2i+3j$ with $0\le i<3$, $0\le j<2$ realizes the target modulo 6 exactly once. | P, Q |
| `legal_cell` | For natural $d,N$, $D>0$, $\gcd(D,N)=1$, the congruence $Nx\equiv d\pmod D$ selects one residue class of natural inputs. | P, C, Q |
| `affine_chain` | Over integers, if $D\ne0$ and $\gcd(\lvert D\rvert,\lvert M\rvert)=1$, the composite equation $DEz=MNx-(Md+Dc)$ is equivalent to existence of an integer $y$ with $Dy=Nx-d$ and $Ez=My-c$. | P, C, Q |
| `affine_lifts` | Given an integer seed $Dy=Nx-d$ with $D\ne0$ and $\gcd(\lvert D\rvert,\lvert N\rvert)=1$, the complete integer graph consists of $(x+Dt,y+Nt)$ for integral $t$. | P, C, Q |
| `ac_cylinder` | For natural $u,y$, the two ACV equations $3a=2u$ and $3y+1=4a$ admit a natural intermediate $a$ precisely when $(u,y)=(6+9t,5+8t)$ for some natural $t$. | P, C, Q |
| `ac_decode` | For every such $t$, the output has depth-three code 13. The inverse parser first recovers $C$ and $4+6t$, then $A$ and $6+9t$. | P, Q |
| `decode_13` | Starting with 13 alone, the decoder reads a depth of three bits and returns the chronological list $[A,C]$. | None |

The arithmetic conventions follow GEN.P01, GEN.P03, GEN.P04, GEN.P11, GEN.P18, ISO.R32 and ARC §§03 and 05. For the affine equations, $D,E$ play the role of denominators. Interpreting both steps as rational maps requires $E\ne0$ as well. Positivity, extra branch restrictions and pruning must be checked separately. For $AC$, $u=(x+1)/2$ and $2^3+[5+8t]_8=13$. Removing the leading bit leaves $101_2$, a representative of the output cylinder.

The two-modulus CRT and two-step composition give the finite steps used in the chapter’s inductions. The general induction, the arbitrary-word decoding theorem, Haar measure, entropy and Fourier identities are outside this unit. The identities of residue cells do not assert numerical coverage by a root.

## Reproduction

From the project directory, with the pinned compiler installed, run

```sh
python3 -B Lean/check.py
```

For this unit alone, run the following from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Cylinders.lean
shasum -a 256 Checked/Cylinders.lean
```

Verified SHA-256 of `Checked/Cylinders.lean`

`38f7d5853c5e3717585084114064f2e65f1a6717df66cd49f8e60d7baae3341d`
