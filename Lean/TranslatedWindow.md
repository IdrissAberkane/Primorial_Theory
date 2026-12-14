# Chapter 25 · TranslatedWindow

**14 December 2026.** The [Lean unit](Checked/TranslatedWindow.lean) checks eight declarations for [Chapter 25, Part I](../Chapters/CH25.md). Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, uses the bundled Std library. From this directory run `lean -DwarningAsError=true Checked/TranslatedWindow.lean`.

| Declaration | Checked scope |
|---|---|
| `nestedMass` | For rational counts with $a\ne0$, $(b/a)(a/n)=b/n$. The count interpretation uses $0\le b\le a\le n$ and $n>0$. |
| `emptyGap` | For rational $s,m$ with $m\ne0$, $(s-m)/m=-1$ exactly when $s=0$. |
| `intervalRemainder` | For natural $H,D$, the remainder $r=H\bmod D$ satisfies $r(D-r)\le HD$ with natural subtraction. The interval calculation uses $D>0$. |
| `quarterErrors` | For natural counts after clearing denominators, $B\le R+e+f$, $4e\le B$ and $4f\le B$ imply $B\le 2R$. |
| `backwardProduct` | Successive multiplication of a rational parameter by a finite list of rational factors equals multiplication by their product. |
| `twinFactor` | For integral $q$, $q(q-2)=(q-1)^2-1$. The odd-prime Euler factor follows by dividing by $(q-1)^2$. |
| `twinsAtFive` | Filtering the 18 starts $6\le n\le23$ by $\gcd(n(n+2),30)=1$ returns exactly $11,17$. |
| `squareGuard` | For an integer hit count $h\ge0$ and integer $x$, $(1-h)x^2$ equals $x^2$ for zero hits and is nonpositive otherwise. |

**Partial formal coverage.** The manuscript supplies the probability model, entropy and Fourier arguments, sieve estimates, Laplace inequality and its iteration for real parameters, prime-product asymptotics and the interpretation of the physical twin window. The finite enumeration concerns one fixed cutoff.

**SHA-256** `f7151d88aee77941aa34171f0ac832381dd76f4c861549640243857a2975f6e7`

## Compiler report

```text
'Primorial.TranslatedWindow.nestedMass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TranslatedWindow.emptyGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TranslatedWindow.intervalRemainder' depends on axioms: [propext]
'Primorial.TranslatedWindow.quarterErrors' depends on axioms: [propext, Quot.sound]
'Primorial.TranslatedWindow.backwardProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TranslatedWindow.twinFactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TranslatedWindow.twinsAtFive' does not depend on any axioms
'Primorial.TranslatedWindow.squareGuard' depends on axioms: [propext, Classical.choice, Quot.sound]
```
