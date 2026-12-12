# CH11 · Rank-one reproduction on a ternary wheel

**12 December 2026.** [RankOne.lean](Checked/RankOne.lean) checks five declarations in Primorial.RankOne for CH11.PROP009 in [Chapter 11](../Chapters/CH11.md).

Take integer coefficients $a,c$ representing inverses of two and four modulo $3^r$. The transfer on a periodic function is $Mf(x)=f(a(3x+1))+f(c(3x+1))$. All five claims hold even for arbitrary integer coefficients. Identifying this formula with the actual three waits uses the branch and clock laws. The description of the surviving input classes is the written proof.

| Theorem | Scope | Axioms |
|---|---|---|
| lift | Applying either inverse branch adds at least one trit of agreement. | propext |
| descend | A period of $3^{r+1}$ becomes a period of $3^r$. | propext |
| collapse | The $r$th power returns equal counts at every pair of phases. | propext |
| double | One application doubles a constant input. | propext, Quot.sound |
| copies | At $n$ iterations a constant input is multiplied by $2^n$. | propext, Quot.sound |

Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. From the project directory run

    cd Lean
    lean -DwarningAsError=true Checked/RankOne.lean

SHA-256 of Checked/RankOne.lean is c1419215436a4832f800db712c0e7ada5d6c0b41d055d99b015c542bb2a28ce1.
