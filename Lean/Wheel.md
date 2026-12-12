# CH04 · Opposite turns on the ACV wheel

**12 December 2026.** [Wheel.lean](Checked/Wheel.lean) checks seven theorems in `Primorial.Wheel` for CH04.PROP003 in [Chapter 4](../Chapters/CH04.md). Coverage is partial.

Write $Z(x)=3x+1$, $m=3^k$, $n=3m$ and $r=4^d$ with $d$ a nonnegative integer. The backward turn at $x$ is tested by applying $V^d$ to the candidate output $a$. The legal equations are $Z(a)=2x$ and $Z(c)=4y$. The unit checks both shift tests in this form, with no division of residue classes. For the pairing it suffices to assume $n$ and $2x$ coprime. This holds at every ternary precision for an A input since $x$ is 2 modulo 3.

| Declaration | Verified statement |
|---|---|
| `conjugacy` | $Z(V^d x)=4^d Z(x)$. |
| `lift` | $3m$ divides $Z(a)-Z(b)$ exactly when $m$ divides $a-b$. |
| `backward` | Given $Z(a)=2x$, the test $V^d a\equiv x\pmod m$ is equivalent to $2xr\equiv Z(x)\pmod n$. |
| `forward` | Given $Z(c)=4y$, the test $c\equiv V^d y\pmod m$ is equivalent to $4y\equiv r Z(y)\pmod n$. |
| `pairing_identity` | $Z(x)Z(y)-8xy=(x+3)(y+3)-8$. |
| `paired` | Given $2xr\equiv Z(x)\pmod n$ and the coprimality hypothesis, $4y\equiv rZ(y)\pmod n$ holds exactly when $(x+3)(y+3)\equiv8\pmod n$. |
| `example_nine` | The legal equations hold at $x=11,a=7,y=13,c=17$. Both turns of length one hold modulo nine, and the pairing holds modulo 27. |

The first six results use `propext`, `Classical.choice` and `Quot.sound`. The example uses no axioms. The order of four, enumeration of all shifts, and direction of the successive ternary digits are outside this unit.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the unit using bundled `Std`. The file includes a `#print axioms` command for every theorem. From the project directory run

```sh
cd Lean
lean -DwarningAsError=true Checked/Wheel.lean
```

SHA-256 of `Checked/Wheel.lean` is `6cd724dce368c1eb9b5033fc47c86eb680e6741425869cba4244f6ba527d8438`.
