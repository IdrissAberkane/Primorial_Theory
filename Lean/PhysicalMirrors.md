# Physical mirrors · Formal checks

**15 December 2026.** The [Lean unit](Checked/PhysicalMirrors.lean) contains 14 theorems under `Primorial.PhysicalMirrors`. Each excerpt compiled both in the shared file and on its own with only `import Std`. The compiler was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. From this directory run `lean -DwarningAsError=true Checked/PhysicalMirrors.lean`.

## Arithmetic of two launches

| Record | Declaration | Checked scope |
|---|---|---|
| [CH02.LEM005](../Chapters/CH02.md) · DIA.L09 | `physicalIdentities` | On natural inputs of the required residues, $S$ preserves A-legality, $G$ preserves C-legality and $V$ sends C to A. The checked identities are $A(S(y))=S(A(y))$, $C(G(u))=G(C(u))$ and $A(V(u))=S(C(u))$. |
| [CH02.THM006](../Chapters/CH02.md) · DIA.L10 | `pairedStep` | Both $z$ and $2z+1$ admit a pure next step exactly when both are A-legal. |
| | `pairedSeats` | For every odd $q=2k+3\ge3$, the test $q\mid 2t+3$ on natural indices is equivalent to $t=k+jq$ for some natural $j$. |
| | `alternatingDigits` | With $n=z+1$, the two digit codes are $1+[n+1]_3$ and $1+[2n+1]_3$. For representatives $n=2^d,3\cdot2^d,5\cdot2^d$, induction on $d$ followed by a parity split gives the two displayed strings. The chapter supplies the reduction to these representatives. |
| [CH02.PROP003](../Chapters/CH02.md) · DIA.L12 | `translatedWait` | For arbitrary integer representatives, shifting $p$ by $b-a$ modulo $q$ preserves the wait from the new phase to $b$. The inverse translation recovers the initial residue. The application uses $q=3^d$. |
| | `mirrorCost` | With $a,c$ letter counts and common wait $t$, the two numerator costs sum to $4t+3(a+c)$. |

## Descent, parsing and measure

| Record | Declaration | Checked scope |
|---|---|---|
| [CH03.PROP005](../Chapters/CH03.md) · DIA.L22 | `targetLift` | Given integer numerator $u=3^d y$, the test $3^j\mid y+1$ is equivalent to $3^{d+j}\mid u+3^d$. |
| | `compensatedReturn` | If $3^j(z+1)=2^j L$, then $z<2^n$ is equivalent to $2^j L\le 3^j 2^n$. This includes the return at equality. |
| [CH03.THM006](../Chapters/CH03.md) · DIA.L23 | `seedChoice` | For $a=k+1$ and odd $M$ with $2^aM-1\not\equiv5\pmod8$, exactly one test holds among $3^aM\equiv3\pmod4$ and $k>0$ with $3^kM\equiv3\pmod4$. The first holds whenever $k=0$. |
| | `stripTail` | A natural number has an odd $V$-parent exactly at residue $5$ modulo $8$. The parent is unique and smaller. |
| [CH07.PROP006](../Chapters/CH07.md) · DIA.L24 | `cylinderStep` | For every odd $m$, divisibility of $mn$ by $2^b$ is equivalent to divisibility of $n$ by $2^b$. This gives cancellation on the difference of two indices. |
| | `ancestorStep` | Restricting to every $2^b$-th index multiplies the binary spacing by $2^b$. The mirror slope equation then forces ancestor increment $2\cdot3^{s+\ell}$. |
| [CH15.PROP009](../Chapters/CH15.md) · DIA.L31 | `pairedShare` | For rational $u,v,q$ with $u+v\ne0$, division of the two supplied masses cancels the shared weight $u+v$. The application uses $0<q<1$. |
| | `legacyShare` | Kernel reduction at $q=1/8$ checks $(1-q)/(1-q^3)=448/511=64/73$. |

**Partial formal coverage.** The chapters prove the iterated paths, valuation and simultaneous survival criterion, legal word domains and least waits, logarithmic heights, packet counts, complete partition and depth exception, history multiplicities, geometric sums and absolute convergence. The rational share calculation covers the algebra and the historical evaluation at $s=3/2$. The real weights at the default $s=9/8$ are treated in the written argument.

**SHA-256** `e50ecfcf2a46ea7d48a45f5b46843bea1c66ab6082f814b838f3415bfb4200ad`

## Compiler report

```text
'Primorial.PhysicalMirrors.physicalIdentities' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.pairedStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.pairedSeats' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.alternatingDigits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.translatedWait' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalMirrors.mirrorCost' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalMirrors.targetLift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.compensatedReturn' does not depend on any axioms
'Primorial.PhysicalMirrors.seedChoice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.stripTail' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalMirrors.cylinderStep' depends on axioms: [propext]
'Primorial.PhysicalMirrors.ancestorStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.pairedShare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalMirrors.legacyShare' depends on axioms: [propext, Classical.choice, Quot.sound]
```
