# CH04 · The shortest arc containing a run

**12 December 2026.** [Semicircle.lean](Checked/Semicircle.lean) checks six declarations in `Primorial.Semicircle` for CH04.PROP005 in [Chapter 4](../Chapters/CH04.md). Formal coverage is partial.

The function `orbit` iterates $V(x)=4x+1$ from 1. The test `visit` evaluates the actual integer trajectory. It checks each proposed tick $p$ by comparing the current integer with $V^p(1)$ modulo $q$, with $0\le p<q$. At each step it requires $3y+1=bx$ where $b=2$ for A and $b=4$ for C. At the final tick it checks that another application of the same letter is illegal.

The predicate `onArc q s d p` requires $s,p<q$ and clockwise distance at most $d$ ticks from $s$ to $p$, including both endpoints. For three ordered points $a\le b\le c$, any covering arc has length at least $q$ minus one of the gaps $b-a,c-b,q+a-c$. The two lower bounds below use only the outputs, and the matching upper bounds include the launch. Allowing the start of an arc to lie between ticks leaves the minimum unchanged, since the containing arc can be shortened up to the first and last covered ticks.

| Declaration | Verified statement |
|---|---|
| `a_ticks` | At $V^{121}(1)$ the launch and five A outputs have ticks $121,202,175,157,91,53$ modulo 243. |
| `c_ticks` | At $V^{27}(1)$ the launch and three C outputs have ticks $0,9,21,25$ modulo 27. |
| `three_gaps` | Three points covered by one arc obey $q+a\le d+b$ or $q+b\le d+c$ or $c\le d+a$. |
| `a_span` | Every arc containing the five A outputs has length at least 149 ticks. |
| `c_span` | Every arc containing the three C outputs has length at least 15 ticks. |
| `optimal_arcs` | The arcs from 53 through 202 on 243 ticks and from 21 through 9 on 27 ticks attain these bounds. |

The two trajectory checks use no axioms. The gap lemma and the two upper bounds use `propext` and `Quot.sound`. Both lower bounds also use `Classical.choice`. The uniqueness of the clock positions, reduction from continuous to tick endpoints and general depth arguments are supplied by the chapter.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, verified the unit using bundled `Std`. All six theorems include `#print axioms` checks. Run from the project directory.

```sh
cd Lean
lean -DwarningAsError=true Checked/Semicircle.lean
```

SHA-256 of `Checked/Semicircle.lean` is `97f6e604d6c94495079bb1dcf8d1c9edd7e0a3c4c476a56126415e5135507053`.
