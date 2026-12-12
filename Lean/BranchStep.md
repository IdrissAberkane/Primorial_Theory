# CH11 · Reproduction and trit precision

**12 December 2026.** [BranchStep.lean](Checked/BranchStep.lean) checks eight declarations in the namespace Primorial.BranchStep for CH11.THM009 in [Chapter 11](../Chapters/CH11.md). The written proof applies the arithmetic to a distribution on residue classes.

For an odd modulus $q$, equality of the outputs of $i\mapsto 2i+1$ or $i\mapsto 4i+1$ modulo $q$ is equivalent to equality of the indices modulo $q$. On either legal horizontal class the input $3i+r$ therefore requires precision $3q$. The example counts unweighted immediate children. The scale-one identity is a separate rational calculation with inverse multiplier weights.

| Theorem | Scope | Axioms |
|---|---|---|
| branches | Evaluate A and C on their legal classes and V on all three. | propext, Classical.choice, Quot.sound |
| cancel_two | Cancel two in divisibility by an odd integer. | propext, Quot.sound |
| permutations | The two affine maps preserve and reflect equality of residues at odd precision. | propext, Quot.sound |
| cylinder | Equality of input classes at $3q$ is equality of their indices at $q$. | propext |
| offspring | The three branch counts from a complete row sum to $5q$, giving ratio $5/3$. | propext, Classical.choice, Quot.sound |
| scale_one | The V, A and C factors at exponent one give $1/4,1/2,1/4$ and sum to one. | propext, Classical.choice, Quot.sound |
| example_input | The odd inputs from 5 through 57 cover all residues once modulo 27. | None |
| example_output | There are 45 children, five per residue modulo nine. The total fails divisibility by 27. | propext |

Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. From the project directory run

    cd Lean
    lean -DwarningAsError=true Checked/BranchStep.lean

SHA-256 of Checked/BranchStep.lean is 9c267eb61c40682349dae8bf35671dd762106a1a59f608961f4b51ba980f494d.
