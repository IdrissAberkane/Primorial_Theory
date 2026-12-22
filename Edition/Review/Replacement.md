# Replacement on the physical window

[Physical prefix](PhysicalPrefix.md) · [Second calculation](PhysicalAudit.md) · [Alignment](../Chapters/Alignment.md#ALIGN.THM002) · [Reuse](../Chapters/Reuse.md#REUSE.LEM001)

The stronger pair of exponents in the second calculation works with the original maximizing set. The global cutoff remains $w=H^\alpha$ and the local candidates still pass through $J^\alpha$, where $\alpha=100/427$. Thus the distribution of the first replacement, its [figure](../Figures/reuse.svg) and its [finite checks](../Checks/reuse.py) keep their original interpretation. The extra tests isolate a smaller population within those candidates.

## Two margins

In units of $2^{-26}$ the three exponents $b_0,\beta,\beta_+$ are respectively $15728640,15728688,15728689$. This makes two checks independent of rounded decimals.

* For a progression of one root, $100000(2^{26}-15728689)-76433\cdot2^{26}=8685697888>0$. Thus $4.27\cdot.179<1-\beta_+$ strictly. The upper coefficient $1.680$ applies **inside** this progression at $4.27$. The lower coefficient $.000018$ applies to the whole interval at $64/15$, by [the two distinct rows](../Chapters/Prices.md#PAIR.THM001).
* Summing both roots as in [the extra-band argument](../Chapters/Scans.md#SCAN.THM003), the loss coefficient is bounded above by $3.36b_0(\beta_+-b_0)/.179^2=9646875/537558777856$. Multiplication gives $1795\cdot537558777856-10^8\cdot9646875=230506251520>0$. This strict margin absorbs the uniform vanishing error. More than $5\cdot10^{-8}$ of $J V(J^{b_0})$ remains eventually.

The [rational check](../Checks/physical_audit.py) also verifies these comparisons. It gives no numerical onset for the asymptotic statements. In particular, substituting $\gamma=\beta-\alpha$ into the qualitative proof's outer exponent $\alpha+2\gamma$ would exceed $\beta_+$. The explicit proof uses the smaller gap $\beta_+-\beta=2^{-26}$.

## Which population pays for each conclusion

1. **Every interval.** The count before deleting $R$ holds for every interval of length $J$. On shorter sides only primes through $J^{\epsilon/48}$ enter the upper square used to bound losses. These are below $w$. Overlap between $R$ and the tests through $J^{\beta_+}$ is harmless. Summing the exception bound over dyadic lengths costs $O_\epsilon(H/L^{1+(4+\delta)(1-\epsilon)})=o(N)$ when $(4+\delta)(1-\epsilon)>4$.
2. **Almost every anchor.** In the shell proof the region of radius $J^\beta$ contains $O(J^\beta\log L)$ names, even including rejected sites. The fraction of the guaranteed supply chargeable to all these names is $O((\log J)^3(J^{-2^{-26}}+J^{\beta-1}))=o(1)$. A physical void then needs more than $J^\beta$ names absent throughout that region. A name can still recur at adjacent scales.
3. **All long sides.** For the original cutoffs, $\alpha/(15/64)=1280/1281$ gives $\eta=1/1281$ directly. More generally, [the common population](../Chapters/Reuse.md#REUSE.THM003) uses $J^u\le H^a\le J^{\beta_+}$. A prescribed root at $q\in R$ has progression length $\gg H^{.39}$ and costs $O(J/(qL^2))$ sites. Thus deleting $R$ costs only $O(J/L^3)$ on each side, without choosing new anchors. This permits [one assignment](../Chapters/Reuse.md#REUSE.THM004) on $D_a$ for each fixed choice. The exceptional anchors can vary with that assignment.

For $a\ge\beta_+$ the interval comparison above no longer supplies $D_a$. The global estimate with one prime endpoint does not imply the needed lower count on every long side. Likewise the later degree filter is contained in $D_a$ when $1/4-\epsilon>a$ and its sites pass $R$. These inclusions do not give a strict variance excess at zero.
