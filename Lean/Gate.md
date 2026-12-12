# CH06 · Character projection through a legal suffix

**12 December 2026.** [Gate.lean](Checked/Gate.lean) checks 20 theorems in `Primorial.Gate` for CH06.PROP002 in [Chapter 6](../Chapters/CH06.md).

The suffix is $(Bx-c)/D$ in the code, where $B$ denotes the multiplier called $M$ in the chapter. The input labels are integers. The result uses a character $\chi$ satisfying $\chi(a+b)=\chi(a)\chi(b)$ and $\chi(a)=1$ exactly when $DQ\mid a$. The target is a commutative ring without zero divisors. The intended specialization is $\chi(a)=\exp(2\pi i a/(DQ))$ with $D,Q>0$. The divisibility test itself uses only integer arithmetic. [Inherited.lean](Checked/Inherited.lean) treats its equivalence with a full list of intermediate integer divisions.

## The checked identity

The sum over $0\le v<D$ of $\chi((h+vQ)a)$ equals $D\chi(ha)$ for $D\mid a$ and zero otherwise. For an input $x$ take $a=Bx-c$. A legal numerator $a=Dy$ gives $\chi(ha)=\mathrm e_Q(hy)$. A protected choice indexed by $u$ shifts the input by $Du$ and the output by $Bu$. This yields a factor independent of the lift $v$.

| Declarations | Verification |
|---|---|
| `total_add`, `total_nil`, `ratio_one`, `protected_frequency` | Additivity of a finite total and the condition for all lifted phases to agree. |
| `telescope`, `terminal_wave`, `point` | The geometric difference vanishes after $D$ terms. Its ratio is one exactly at a legal numerator. |
| `projection`, `suffix_phase` | Sum the pointwise projection on every label of a finite list and read its legal output phase. |
| `same_gate`, `protected_shift`, `row_append`, `shifted`, `one_axis` | The indicator survives a shift by $Du$. A full independent axis factors out of the selected sum. |
| `shielded`, `projected_box` | Iterate over all protected axes and combine their factors with the projected sum. Empty lists and repeated labels are allowed. |
| `example_outputs`, `example_residues`, `example_lifts`, `example_factors` | At $D=Q=3$ the surviving residue counts are $(2,1,1)$ before the protected switch and $(3,3,2)$ afterwards. Each lifted list visits all nine phases and has one extra zero. The joint raw character sum equals the product of the two raw sums. |

The Lean identity uses unnormalized sums, including the factor $D$ on the right. Dividing by the number of input labels and by $D$ gives the unnormalized expectation in the chapter. Conditioning also requires positive surviving mass. The complex specialization, general probability weights and cosine inequalities are written arguments.

## Exact comparisons

The [projection certificate](../Certificates/ch06_gate.py) compares direct filtering with the sum over lifted frequencies. It computes the phase sums as polynomials with integer coefficients, then reduces their difference modulo the cyclotomic polynomial of order $DQ$. The protected factors are also compared as full residue histograms. The 630 cases include 157 empty filtered lists and 330 with $\gcd(D,Q)>1$. They give 27,060 frequency lifts and 4,305 comparisons, including repeated labels and nonuniform integer weights. At $x=5+2i+4j+60s$ with $i,s$ binary and $0\le j<5$, direct calculation of squared ternary norms gives normalized moduli $1/4$, $1/2$ and $1/8$ for the filtered part, protected part and entire conditioned box.

The certificate also checks $D=Q=3$ with six free binary switches and one protected switch. Expanding $64\cos^6(\pi k/9)$ into the powers of a ninth root gives a sum of $57$ over each of the two nonzero classes of $k$ modulo three, and $2$ over $k=3,6$. Direct filtering of $5+2u+384s$ with $0\le u<64$ and binary $s$ gives counts $(15,15,14)$ and modulus $1/44$ after normalization.

## Reproduction

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked the file using bundled `Std`. Each theorem has a `#print axioms` entry. The compiler reported no axioms for `example_lifts` and a subset of `propext`, `Classical.choice` and `Quot.sound` for every other theorem. From the project directory run

```sh
(cd Lean && lean -DwarningAsError=true Checked/Gate.lean)
python3 -B Certificates/ch06_gate.py
```

SHA-256 of `Checked/Gate.lean` is `99fee1c0ceaf8091e430fe0d1e2b1c935854188c8a947ac76789418d8e9796a4`.
