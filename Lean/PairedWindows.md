# Chapter 25 · PairedWindows

**14 December 2026.** The [Lean unit](Checked/PairedWindows.lean) checks ten declarations for [Chapter 25, Part II](../Chapters/CH25.md). Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, uses the bundled Std library. From this directory run `lean -DwarningAsError=true Checked/PairedWindows.lean`. Each declaration also checks independently after `import Std`.

| Declaration | Checked scope |
|---|---|
| `midpoint` | If $n,m,b$ are natural numbers with $n\le m$ and $n+m=2b$, the offset $b-n$ recovers both endpoints $n=b-(b-n)$ and $m=b+(b-n)$. |
| `goldbachAtFifteen` | At $b=15$ and $z=6$, the core $0\le d<9$ passes $\gcd((15-d)(15+d),30)=1$ precisely at $2,4,8$. |
| `boundedCore` | Given a natural total equal to the sum of core and edge counts and bounded by $C$, the core is at most $C$. The total vanishes exactly when both counts vanish. |
| `sophieAtSeven` | The integers $8\le n\le24$ passing $\gcd(n(2n+1),210)=1$ are exactly $11,23$. |
| `forcedInterior` | For natural numbers, if $r<n+j$ and $r$ divides $n+j$, the cofactor exceeds one. To infer compositeness one also needs $r>1$. |
| `gapSix` | At every $n=73+2310t$ with $t$ natural, $n+1,\ldots,n+5$ are divisible respectively by $2,3,2,7,2$. |
| `laneCount` | For integer $a,b$ and positive integer $w$, $w(\lfloor b/w\rfloor-\lfloor a/w\rfloor)$ differs from $b-a$ by less than $w$ in absolute value. Apply separately to each residue by subtracting its representative from both window bounds. |
| `unequalVoids` | Over the 210 starting residues, at length 13 the number of entirely rejected translates is 44 for $n(n+2)$ and 42 for $n(2n+1)$, testing coprimality to 210. The kernel checks these enumerations. |
| `shiftedVoid` | For natural overlap count $e$, lost count $l$ and incoming count $r\le k$, the vanishing of $e+l$ implies $e+r\le k$. The geometric bound on incoming positions is a separate argument. |
| `collisionAverage` | For integral $q$, $(q-1)^2=q(q-2)+1$. For $q>2$ this gives $1+1/(q(q-2))=(1-1/(q-1)^2)^{-1}$ by clearing nonzero denominators. |

**Partial formal coverage.** The manuscript supplies the prime tests, edge classification, admissible progression construction, class decomposition, asymptotic estimates and interpretation of the translated probabilities. The enumerations refer only to their specified finite inputs.

**SHA-256** `e073aad21f1b6d214a61719d4dab69a039653acf6511205e117466bcf2b27f72`

## Compiler report

```text
'Primorial.PairedWindows.midpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PairedWindows.goldbachAtFifteen' does not depend on any axioms
'Primorial.PairedWindows.boundedCore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PairedWindows.sophieAtSeven' does not depend on any axioms
'Primorial.PairedWindows.forcedInterior' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PairedWindows.gapSix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PairedWindows.laneCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PairedWindows.unequalVoids' does not depend on any axioms
'Primorial.PairedWindows.shiftedVoid' depends on axioms: [propext, Quot.sound]
'Primorial.PairedWindows.collisionAverage' depends on axioms: [propext, Classical.choice, Quot.sound]
```
