# CH11 · Finite renewal coefficients

**12 December 2026.** [RenewalRatio.lean](Checked/RenewalRatio.lean) checks nine declarations in Primorial.RenewalRatio for CH11.THM010 in [Chapter 11](../Chapters/CH11.md). All nine use only propext and Quot.sound. The chapter supplies the probabilistic interpretation and limiting argument.

Write $n=k-1$ with $k\ge 1$. The lattice coefficient $P(n,d)=\binom{n+d}{d}$ is defined by the Pascal recursion with unit values on both axes. The second recursion counts schedules by the total used in the first $k-1$ slots. For $p(k,d)=P(k-1,d)/2^{k+d}$ the mass identities clear both powers of two. At $d=k$ the lower bound is $p(k,k)\ge 1/(4k)$.

| Theorem | Scope |
|---|---|
| stars_bars | The recursive sum over feasible partial totals equals $P(n,d)$. |
| step | The interior recurrence is the sum of the two preceding lattice cells. |
| symmetric | Interchanging bars and stars leaves the coefficient unchanged. |
| adjacent | $(d+1)P(n,d+1)=(n+d+1)P(n,d)$. |
| next_slot | $(n+1)P(n+1,d)=(n+d+1)P(n,d)$. |
| diagonal | $P(n+1,n+1)=2P(n,n+1)$. |
| central_bound | $4^n\le(n+1)P(n,n+1)$. |
| mass_wait | $2(d+1)p(k,d+1)=(k+d)p(k,d)$ after clearing denominators. |
| mass_slot | $2k p(k+1,d)=(k+d)p(k,d)$ after clearing denominators. |

Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. From the project directory run

    cd Lean
    lean -DwarningAsError=true Checked/RenewalRatio.lean

SHA-256 of Checked/RenewalRatio.lean is 972671a8d26a3df98b6b2f527974f6afff0469dbf4fa5dba0caf832e1a4d464a.
