# CH09 · Pascal and Muhammad budget sections

**13 December 2026.** [BudgetConics.lean](Checked/BudgetConics.lean) checks eleven theorems with Lean 4.36.0 and bundled Std. Its coverage of CH09.THM013 in [Chapter 9](../Chapters/CH09.md) is partial.

## Scope of verification

The input $q=4kv$ stands for $Y^2$. Working with this square keeps the algebra integral for any pair of integer expenditures, including pairs with irrational $Y$.

- `cone`, `recover` and `swap` check the cone equation, recovery of twice the two counts, and reflection when they are exchanged.
- `budget_plane` and `normals` describe the plane in the coordinates $T=k+v$ and $D=k-v$. The latter computes the difference of the squared coefficients.
- `weighted_section` gives $(ak-bv)^2+abY^2=(ak+bv)^2$. The sum and difference in `principal_coordinates` recover $2ak$ and $2bv$.
- `projected` eliminates $T$ in the identity for $(D,Y)$. At $a+b=0$ this projection discards information. The identity `opposite_charges` retains $T$ for that case.
- `parabolas` verifies the two parabolic equations. The polynomial in `orthogonal` is the dot product of their gradients in the $(D,Y)$ plane at a common point.

The geometric interpretation over the reals, the range of each section on the positive cone and the role of arithmetic legality are outside this integer calculation.

Run `lean -DwarningAsError=true Checked/BudgetConics.lean` in this directory.

SHA-256 `b4060dda9c84de671e3c2b549f43489cc7bb1fbcc6605d88556cf61af9743363`

## Verification output

```text
'Primorial.BudgetConics.cone' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.recover' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.budget_plane' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.weighted_section' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.principal_coordinates' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.projected' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.parabolas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.swap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.orthogonal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.opposite_charges' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BudgetConics.normals' depends on axioms: [propext, Classical.choice, Quot.sound]
```
