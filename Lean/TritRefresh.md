# CH11 · Three successive lifts on the V clock

**12 December 2026.** [TritRefresh.lean](Checked/TritRefresh.lean) checks ten declarations in the namespace Primorial.TritRefresh for CH11.PROP009 in [Chapter 11](../Chapters/CH11.md). It works for signed integer inputs. The power identity uses the cubing calculation of [Clocks](Checked/Clocks.lean).

Take $q=3^{r+1}$ and $b=2$ for A or $b=4$ for C. If $3y+1=bx$, then $V^{jq}x$ satisfies the same divisibility test. Its horizontal image has residue $y+(q/3)(bj\bmod3)$ modulo $q$. The three choices $j=0,1,2$ give all three lifts of the original output modulo $q/3$. The chapter combines this calculation with the branch permutations and specifies the population and multiplicities for the count.

| Theorem | Scope | Axioms |
|---|---|---|
| coordinate | Iterating V multiplies $3x+1$ by the corresponding power of four. | propext, Classical.choice, Quot.sound |
| power_lap | Cubing gives the first significant ternary digit of $4^{3^r}-1$. | propext, Classical.choice, Quot.sound |
| lap | One lap of $3^r$ steps shifts an input by $3^r$ modulo $3^{r+1}$. | propext, Classical.choice, Quot.sound |
| concatenate | Successive V waits add. | propext |
| laps | The first changed digit advances by the number of laps modulo three. | propext, Classical.choice, Quot.sound |
| shift | The horizontal step stays legal and its shift has the stated integer expression. | propext, Classical.choice, Quot.sound |
| reduced_shift | Only $bj\bmod3$ affects the output residue after $j$ laps. | propext, Classical.choice, Quot.sound |
| orientations | A gives the order $0,2,1$ and C gives $0,1,2$. | None |
| distinct_lifts | The three labels specify distinct residues. | propext, Quot.sound |
| totals | Three copies of each active third give one complete population per letter and two in total. | propext, Classical.choice, Quot.sound |

Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. From the project directory run

    cd Lean
    lean -DwarningAsError=true Checked/TritRefresh.lean

SHA-256 of Checked/TritRefresh.lean is 7051878de13e4723887c2aa4105d3b1d7d288990ec46f66f9d602de924460fcf.
