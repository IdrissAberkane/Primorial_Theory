# Chapter 18 · WaveVolume

**13 December 2026.** The [Lean unit](Checked/WaveVolume.lean) checks 11 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH18.md) uses it in part F.

**Checked components.** Integer polynomial evaluation of repeated differences, support shift, finite summation by parts, powers of geometric sums, the fourth difference, the odd cutoff, a power comparison, a numerator split and the atom in Figure 18.12. Formal coverage is partial. The complex estimates, row confinement and inversion argument use written proofs. The [finite checks](../Certificates/ch18_waves.py) are independent.

Run `lean -DwarningAsError=true Checked/WaveVolume.lean` in this directory.

**SHA-256** `2c6c342fad798cf7f78235fd53d35c839b47d1fbe8a0963bb8221df7818389a3`

## Compiler report

```text
'Primorial.WaveVolume.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.repeated' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.shifted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.abel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.geometric' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.box_power' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.four' does not depend on any axioms
'Primorial.WaveVolume.band' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.correction' does not depend on any axioms
'Primorial.WaveVolume.discretization' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WaveVolume.atom' does not depend on any axioms
```
