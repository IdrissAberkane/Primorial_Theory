# Chinese chains · What changes when a word specifies an integer?

[MIX.S20](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L2240-L2403) has one declaration, **MIX.LEMMA033**. Keep the [source judgment](../../NextVersion/source-ranks-judgments.tsv) as a general identity with a specific use in the example. Its proof home is [TARIFF.PROP004](../Chapters/Tariffs.md#TARIFF.PROP004). The thirteen computational declarations end in S19. Lines 2317–2403 contain the bibliography and end matter.

## Syntax, arithmetic and endpoints

* **Lines 2246–2280.** Define erasure first on symbols. Send L to 0, R to 1 and each parenthesis separately to the empty word. Extend by concatenation and restrict to the generated language. The displayed empty pair on line 2259 is itself outside that language. The symbol rule makes the intended definition precise and independent of the parse. Horizontal lengths add. Wrapping changes neither length nor value. The empty binary word can be used separately at depth zero.
* **Lines 2282–2296.** If $u,v$ denote erased words, then $s(uv)=2^{|v|}s(u)+s(v)$ and $U_{uv}=U_v\circ U_u$, where $U_u(B)=2^{|u|}B+s(u)$. This proves the update in [MIX.S02, lines 384–424](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L384-L424) and [NEG.S03, lines 551–673](../../NextVersion/Negentropy_Tariffs.tex#L551-L673). Retain MIX.LEMMA004, MIX.PROPOSITION003–004, MIX.COROLLARY001 and the extension NEG.LEMMA002 to odd CRT products. Evaluation works at every modulus. Invertibility for positive length requires an odd modulus.
* **Lines 2298–2313.** Erasing $(L)(RL)R$ gives $0101$. Starting at 1 the successive states are $2,5,10,21$. The cylinder is $[16,32)$, from word $0000$ through $1111$. There is one four-bit suffix per integer, with the leading zero retained. Arbitrarily many parenthesized spellings give that same suffix. A probability on spellings requires a separate choice of weights.

* **Lines 2317–2403.** The bibliography contains sixteen distinct keys. Neither the computation section nor the chain appendix calls one with a citation command. Keep those entries as provenance, as in the [reference review](SourceReferences.md). They add no declaration to MIX.S20 and provide no specific proof of the missing simulation or of a count estimate for every mask.

The [profinite statement at MIX line 793](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L792-L793) needs the **odd** factor $\prod_{p>2}\mathbb Z_p$. A fixed word acts there by an affine Haar-preserving bijection. A nonzero translation moves the additive identity. On the full profinite integers a word of length $m$ has image the class $s\bmod 2^m$, of Haar mass $2^{-m}$. A uniform old residue and a fixed word give a different experiment from a fixed old integer and a uniform word.

## A FINOGA check at the new prime

Fix the seed $B=1$ and choose one of the sixteen words uniformly. The four bit positions are exchangeable. Modulo 15 each residue occurs once except 1, which occurs twice. TV from uniform is $2/16-1/15=7/120$. For the twin test treat the integers as **centres**. Passing two and three selects the multiples of six. In a separate experiment take the physical Legendre centres $[p+2,p^2)$ at $p=5$.

| Centres sampled once each | After two and three | Labels at five | Defects at pivots 0 through 4 | After five |
|---|---|---|---|---|
| $[16,32)$ | $18,24,30$ | $3,4,0$ | $(2,1,1,2,0)/3$ | $18,30$ |
| $[7,25)$ | $12,18,24$ | $2,3,4$ | $(1,1,2,0,2)/3$ | $12,18$ |

Each defect compares the ordered pair $(X,2t-X)$ with its reversal under the actual conditional law at five. The mean is $2/5$ in both rows by [PIVOT.THM001](../Chapters/Pivots.md#PIVOT.THM001). One strike at residue 4 gives excess $1/3-2/5=-1/15$. The [conservation identity](../Chapters/Finoga.md#FINOGA.THM002) gives $3(3/5)-2=-1/5$. The surviving pairs in the physical row are $(11,13)$ and $(17,19)$. Centre 24 fails because the endpoint 25 must be tested. The first row extends beyond the square cutoff and only tests the specified menu.

In the physical row the three words $01100,10010,11000$ all have weight two. Uniformly permuting bit positions would populate all ten words of that weight. A perfectly known weight therefore leaves the actual strike unresolved. The exchange of observed residues and their reflections is a different symmetry.

## Where a proposed transfer fails

1. In [NEG.LEMMA012, lines 1447–1505](../../NextVersion/Negentropy_Tariffs.tex#L1447-L1505) use the very same word $0101$ on the whole wheel of 15, with zero forbidden at both 3 and 5. The map is $x\mapsto x+5$. It preserves the total of eight passing sites. Yet the indicator changes at every site with label 0 or 1 modulo 3 and nonzero label modulo 5. That gives eight changes against the proposed four. The coordinate bound needs the multiplicity of each projected residue. Injectivity on each projection suffices.
2. In [MIX.LEMMA005, line 454](../../NextVersion/Primorial_Mixing_and_Discrepancy_Tariffs.tex#L437-L455) compare $[0,16)$ and $[16,32)$. Class 4 modulo 5 occurs three times in each. Reject multiples of two or three first. None of $4,9,14$ remains, while $19,29$ remain from $19,24,29$. Thus the correction on one forbidden class has magnitude two. This refutes the indicated proof step. [TARIFF.THM003](../Chapters/Tariffs.md#TARIFF.THM003) separately disproves the universal sibling estimate.

## What the linked chapters supply

| Input | Legitimate use and limit |
|---|---|
| [CH06.LEM001, PROP001, LEM002](../../Chapters/CH06.md) | Independent fair binary positions give the product of character factors for a complete cylinder. A prescribed dividing suffix needs its own legal launches. A binary spelling gives no such legality. |
| [CH20.LEM001, LEM005, COR008](../../Chapters/CH20.md) | Complete turns and the final remainder give the TV above. A joint angle coefficient uses the same integer at every prime. Cell averages and sectors compare specified sampling laws and do not locate the named strike. |
| [CH23.THM002, LEM008, THM021](../../Chapters/CH23.md) | A progression sees its accessible coset. A terminal test needs control of the residual after pricing the available observations. A repeated ACV execution restricts the address by an additional congruence. |
| [CH27.PROP001, THM013](../../Chapters/CH27.md) | Full CRT refinement preserves every old test. Equal child averaging uses uniform new labels. In a clipped cylinder the parent score instead uses the actual child masses. Neither a suffix length nor this probability identity supplies a simulation cost. |

[ALIGN.COR002](../Chapters/Alignment.md#ALIGN.COR002) counts aligned indices on progressions whose step is a unit at every selected prime. Its $O(L^6/2^k)$ probability uses each of the $2^k$ words once and $2^k\le Y$ under the hypotheses of ALIGN.THM001. The rank description conditions on the declared data. Neither scarcity nor a short code excludes address zero. The unbounded physical twin question and the computational separation remain open.

**Verification.** Direct enumeration checked all 1,023 binary strings of lengths zero through nine, every splitting point at seeds $-2,0,1,7$, and image sizes $Q/\gcd(Q,2^m)$ for $1\le Q\le31$. The two conditional laws, defect vectors and counterexamples were independently recomputed with integer counts and rational arithmetic. The general identities follow from the displayed formulas.
