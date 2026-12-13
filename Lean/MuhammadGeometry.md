# CH09 · Geometry at fixed V expenditure

**13 December 2026.** [MuhammadGeometry.lean](Checked/MuhammadGeometry.lean) checks 11 theorems with Lean 4.36.0 and bundled Std. Its coverage of CH09.THM012 and CH09.PROP006 in [Chapter 9](../Chapters/CH09.md) is partial.

## A new direction at every positive budget

In the odd coordinate, `trit` proves that each V increments the input residue modulo three. The two launches in `launches` have residues $i+1$ and $i-1$ modulo three for $i\ge1$. The size estimate `grows` excludes the root, and `new_axis` proves that at least one launch is active. The equivalence `active_iff` identifies this test with a legal reduced horizontal step. The chapter derives the address correspondence and affine dimension.

## The first three rows

The function `segment` returns a list only upon reaching a blocked endpoint. Exhausting its allowance while another step is possible returns `none`. The computations `start`, `second` and `third` recover every successive fibre, with allowance four in each case. The nested zero-based indices supplied to `endpoint` are the horizontal run lengths.

For nonnegative integer coordinates the prism inequalities imply $a<2$, $b<5$ and $c<5$ by `bounded`. In that box, `census` gives 24 sites in the prism and 18 successful addresses. The computation `holes` lists the six unsuccessful sites within the prism. The real convex hull argument and its extension to later dimensions are in the chapter. These checks do not assume eventual blocking for arbitrary launches.

Run `lean -DwarningAsError=true Checked/MuhammadGeometry.lean` in this directory. The printed dependencies of `launches`, `new_axis` and `bounded` are `propext`, `Classical.choice` and `Quot.sound`. The lemmas `trit` and `grows` checked separately on standard input and the equivalence `active_iff` need `propext` and `Quot.sound`. The declarations `start`, `second` and `third` use no axioms. The computations `census` and `holes` use only `propext`.

SHA-256 `1fff0c8047cef23b8c04e47ff4f688d4cdb6362a115db02b8934f48ef939ca41`

## Verification output

```text
'Primorial.MuhammadGeometry.launches' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MuhammadGeometry.new_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MuhammadGeometry.active_iff' depends on axioms: [propext, Quot.sound]
'Primorial.MuhammadGeometry.start' does not depend on any axioms
'Primorial.MuhammadGeometry.second' does not depend on any axioms
'Primorial.MuhammadGeometry.third' does not depend on any axioms
'Primorial.MuhammadGeometry.census' depends on axioms: [propext]
'Primorial.MuhammadGeometry.holes' depends on axioms: [propext]
'Primorial.MuhammadGeometry.bounded' depends on axioms: [propext, Classical.choice, Quot.sound]
```
