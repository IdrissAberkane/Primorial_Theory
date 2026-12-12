# CH08 · All-depth transfer at physical height

**12 December 2026.** [LaunchTransfer.lean](Checked/LaunchTransfer.lean) checks five declarations in the namespace Primorial.LaunchTransfer for CH08.THM013 in [Chapter 8](../Chapters/CH08.md). The limiting argument uses the written proof.

| Theorem | Scope | Axioms |
|---|---|---|
| legal | Two identities give the VC and VCA outputs for every signed index. | propext, Classical.choice, Quot.sound |
| disjoint | The two output progressions are disjoint. | propext, Quot.sound |
| injective | Each progression recovers its index. | propext, Quot.sound |
| two_bits | At least one output lies in the band with four times the original bounds. | propext, Classical.choice, Quot.sound |
| fraction | A count of at least one ninth of a previous population is at least one tenth of the combined count. | propext, Quot.sound |

Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. From the project directory run

    cd Lean
    lean -DwarningAsError=true Checked/LaunchTransfer.lean

SHA-256 of Checked/LaunchTransfer.lean is cb7fcb57c12c91075b4fa5c4a8c3ebd80e6d5291f788eca6f2f669435f36f177.
