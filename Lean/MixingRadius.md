# CH09 · Mixing throughout a physical height section

**12 December 2026.** [MixingRadius.lean](Checked/MixingRadius.lean) checks 14 theorems for [Chapter 9](../Chapters/CH09.md) in Lean 4.36.0 with bundled Std. Formal coverage is partial.

## Scope of verification

| Theorems | Scope |
|---|---|
| `boxes`, `split`, `inside`, `outside` | Sum of displacements in the free gap coordinates, concatenation and integer comparisons at the two simplex boundaries. |
| `half`, `rounds`, `backwards`, `final_depth` | Number of recursive splits and growth of the split dimensions read backwards. |
| `distortion`, `relative_loss`, `tail_charge` | Cleared inequalities for the enlargement, the prefix deviation and the squared tail parameter. |
| `mixture`, `radius`, `per_phase` | Error after mixing successful and failed groups, uniform initial reserve through depth $K$ and a sufficient lower count in each residue. |

The gap records allow arbitrary least waits in $\{0,1,2\}$, including those determined by preceding gaps. The arguments converting them to ACV addresses and measurable boxes, evaluating volumes and binomial probabilities, and estimating real functions are written proofs. For example, `mixture` uses the weaker stopping estimate $6/a$ for the rail ratio in the total variation bound. The sharper numerical estimate in the chapter is needed to absorb failed prefixes into the absolute cell bound.

## Independent finite checks

[The certificate](../Certificates/ch09_radius.py) uses the half-coordinate, with the compulsory initial V only for a nonempty pattern at the reduced root 1. It enumerates 496 height sections for four initial values, all 31 patterns through depth four and four height ceilings. Only a prefix whose best possible descent is insufficient can be discarded. The checks cover 15,818 terminal rails, 74,073 addresses and 5,952 phase cells. They bound the real parameter by the integer comparison $2^{158}<3^{100}<2^{159}$ and round the bounds inward for the tested cases.

For dimensions 64 through 1,024 at powers of two the certificate sums exact binomial probabilities at $9/16$. At dimension 1,024 it also includes the two simplex volumes. Rational comparisons on the exponential series justify the numerical margins and the split example. [Figure 9.12](../Figures/Original/CH09-12.svg) compares two sufficient heights. Its plotted exponents run from 8 through 30, within the certificate's range of 0 through 80.

## Reproduction

Run in the project directory.

```sh
(cd Lean && lean -DwarningAsError=true Checked/MixingRadius.lean)
python3 -B Certificates/ch09_radius.py
python3 -B Tools/ch09_radius.py
```

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, checked all 14 declarations with warnings treated as errors. Each has a `#print axioms` entry and uses a subset of `propext`, `Classical.choice` and `Quot.sound`.

SHA-256 of `Checked/MixingRadius.lean` is `3be8a8eb6d71048895c197e778a72e09a210aa25ef04173c39b89836dc17bc9d`.
