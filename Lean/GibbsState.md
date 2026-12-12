# Chapter 11 · GibbsState

**12 December 2026.** The [Lean unit](Checked/GibbsState.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH11.md) uses it for CH11.LEM001, THM001, PROP001 and COR001.

The unit proves invariance of weighted rational sums under reordering, restriction and complement, the centred response and quotient identities, covariance symmetry, a square decomposition, the algebraic variational gap with rational log placeholders and the threshold split. It also checks the legal edges and cross products for the three minimal budget witnesses. The strict positivity of variances, the logarithm arguments, open-domain differentiation and convex inversion rely on the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/GibbsState.lean` in this directory. The [integer and rational certificate](../Certificates/ch11_gibbs.py) compares independent gap enumerations, response identities and the ranks of 81 budget boxes.

**SHA-256** `a017ec7549e9f83b8200b9a73d403d304c6cee5be3217df6b1e23687431c1055`

## Compiler report

```text
'Primorial.GibbsState.cons' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.regroup' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.centered' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.response' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.symmetry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.quotient_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.square_response' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.gibbs_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.flat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.rank_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.GibbsState.starting_edges' does not depend on any axioms
'Primorial.GibbsState.first_witness' does not depend on any axioms
'Primorial.GibbsState.second_witness' does not depend on any axioms
'Primorial.GibbsState.third_witness' does not depend on any axioms
'Primorial.GibbsState.eliminate' depends on axioms: [propext, Classical.choice, Quot.sound]
```
