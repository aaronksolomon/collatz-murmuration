# EIS High-Row Witness-Signature Compute Return

Date: 2026-08-18

Status: completed exact postprocessing of retained finite witnesses; factual
return only; no interpretation or promotion

- **Notation.** Put $Q=q_0^e\parallel D$. For the ordered block
  $B=(g_j)_{j=1}^{\ell}$ between consecutive recorded target returns, write
  $g_j=\Phi(p_j,q_j)=uz-p_ju-q_jz$,
  $\delta_j=(\alpha-1)\alpha^{g_j}\pmod Q$,
  $\widehat c(B)=((p_j-p_{\min},q_j-q_{\min}))_j$, and
  $\widehat\delta(B)=(\delta_j\delta_1^{-1})_j\pmod Q$. The exact combined
  signature is $(Q,\widehat c(B),\widehat\delta(B))$.

- **Pinned replay.** The audit read the $600$ retained
  `order_and_chain_convex` witnesses from `EIS-hirow-01` and `EIS-hirow-02`,
  rebuilt each of the $24$ distinct row posets, and replayed every stored
  linear-extension seed through its recorded upper position. All $600/600$
  lower, middle, and upper bridges matched their stored values; direct and
  compressed endpoints agreed at all $1{,}800$ replayed states.

- **First-return blocks.** All $600/600$ blocks satisfied
  $\sum_{j=1}^{\ell}\delta_j\equiv0\pmod Q$, and none had a proper zero-sum
  replay prefix. Block sizes ranged from $2$ to $257$ (median $7$, mean
  $15.4883$); $81$ blocks had size $2$ and $81$ had size $3$. Under adjacency
  by a gap difference of $u$ or $z$, every induced block was disconnected;
  component counts ranged from $2$ to $152$ (median $6$).

- **Signature counts.** The $600$ blocks gave $592$ distinct translated-shape
  signatures: $7$ repeated groups containing $15$ witnesses, of which $3$
  groups crossed distinct $n$. They gave $429$ distinct normalized-residue
  signatures within fixed $Q$: $34$ repeated groups containing $205$
  witnesses, of which $31$ crossed distinct $n$. They gave $592$ distinct
  combined signatures: $7$ repeated groups containing $15$ witnesses, of
  which $3$ crossed distinct $n$. Every repeated combined group had
  $(Q,\ell)=(7,2)$.

- **Cross-scale combined case 1.** The signature
  $(7,((8,0),(0,11)),(1,6))$ occurred three times: on $(101,58,43)$ with
  ordered cells $(35;12,41),(26;4,52)$, and twice on $(127,74,53)$ with
  $(7;35,25),(16;27,36)$ and $(31;49,5),(40;41,16)$, where each cell is
  displayed as $(g;p,q)$.

- **Cross-scale combined case 2.** The signature
  $(7,((0,1),(1,0)),(1,6))$ occurred on $(101,58,43)$ at
  $(38;29,18),(23;30,17)$ and on $(191,112,79)$ at
  $(44;25,76),(11;26,75)$.

- **Cross-scale combined case 3.** The signature
  $(7,((0,9),(6,0)),(1,6))$ occurred on $(127,74,53)$ at
  $(7;35,25),(40;41,16)$ and on $(1535,922,613)$ at
  $(545;395,327),(530;401,318)$.

- **Artifacts.** Operational manifest:
  `working_data/endpoint-image-tractability/EIS-witsig-01-summary.md`.
  The same prefix contains one block row per witness, full ordered cell
  records, every repeated group, events, terminal checkpoint, and log. Input
  hashes and the exact grouping rules are pinned in
  [`2026-08-18-EIS-witsig-prereg.md`](../preregistrations/2026-08-18-EIS-witsig-prereg.md).
  The source-series return is
  [`2026-08-18-EIS-hirow-compute.md`](./2026-08-18-EIS-hirow-compute.md).

- **Boundary.** The audit made no new random choices. A repeated signature is
  an exact recurrence among the retained finite blocks; it does not prove
  legality, target neutrality, or occurrence on an infinite row family.
