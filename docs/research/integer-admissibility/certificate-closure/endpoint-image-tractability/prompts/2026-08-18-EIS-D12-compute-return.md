# EIS Direction-12 Compute Handoff Since The Last Theory Return

Date: 2026-08-18

Status: factual finite-compute return only; no interpretation

## Reconciled Symbol Lookup

- The received $\tau_M=-\kappa_M^{-1}$ is now
  $\operatorname{Tgt}_{S_+}(M)$; thus
  $Z_M:=\{I\in\mathcal J_{u,z}:E_M(I)=0\}
  =\{I:S_+(I)\equiv\operatorname{Tgt}_{S_+}(M)\pmod M\}$.
- Below $Q=q_0^e\parallel D$ denotes a tested full prime-power modulus;
  $(p,q)$ remain the Frobenius coordinates in
  $g=\Phi(p,q)=uz-pu-qz$.

## A. Exact Direction-12 Audits

- **Domain.** Exact arithmetic on all $216{,}245$ legal ideals on the $22$
  coprime positive rows $n=u+z\le23$; local-target and CRT audits on all $13$
  such rows with $n\le18$; complete interval/component enumeration on
  $(n,u,z,D)=(21,13,8,502829)$.
- **Mass/target.** For all $216{,}245$ ideals,
  $E_D(I)\equiv1+\kappa_DS_+(I)\pmod D$; failures $0$; full-$D$ target hits
  $0$. Exactly $16{,}988$ ideals had $\gcd(D,E_D(I))>1$ and $199{,}257$ had
  gcd $1$, across $20$ divisor values. Both endpoint collisions satisfied
  $S_+(I)-S_+(J)=D$ and wrap $m=1$.
- **Local target sets.** Among $21$ full-prime-power sets $Z_Q$, $12$ were
  empty and $9$ nonempty. Exactly
  $(n,u,z,Q,|Z_Q|)=(12,7,5,23,2)$ was meet- and join-closed; the other $8$
  nonempty sets failed both. All $9$ nonempty sets failed order/chain
  convexity. Retained first witnesses: $25$.
- **Component aliases.** The $(13,8)$ census checked $13{,}478{,}541$
  comparable intervals and retained $1{,}331{,}349$ distinct connected
  components. Of these, $1{,}286{,}978$ occupied $189{,}616$ repeated
  $S_+$-mass classes and $44{,}371$ had singleton mass. The repeated classes
  contained $6{,}303{,}138$ unordered equal-mass pairs: $536{,}120$ direct
  oriented `EIS-R7.1` pairs and $5{,}767{,}018$ without a direct rule; class
  size range $2$--$44$. A one-step rule applied to $1{,}319{,}452$
  components and retained connected support for $1{,}011{,}482$; maximum
  applicable-rule count $44$.
- **CRT minimal nonfaces.** Exactly $13$: $11$ singleton empty-target
  nonfaces and two pair nonfaces. On $(n,u,z)=(15,8,7)$, $(Q_1,Q_2)=(73,359)$
  had $(|Z_{Q_1}|,|Z_{Q_2}|)=(10,1)$, $\lambda=10/429$, and independent-subset
  disjointness probability $419/429$. On $(17,9,8)$, $(29,167)$ had
  $(47,11)$, $\lambda=47/130$, and probability
  $1676690819501158222227/2424799964620349393042$.

## B. High-Row Local-Target Series

- **Domain.** Six-row pilot plus independently seeded $24$-row expansion:
  $30$ run-row records on $24$ distinct rows,
  $n\in\{101,127,191,255,1001,1023,1535,2047\}$ and
  $Q\in\{5,7,17,23,29,31,49,125\}$.
- **Uniform controls.** $150{,}000$ exact-uniform legal ideals
  ($5{,}000$ per run-row), with $16{,}522$ target hits. The calibration $1/Q$
  lay in the rowwise $95\%$ Wilson interval on $27/30$ run-row records; the
  exceptions were $(1023,619,404,29)$ below and $(191,116,75,23)$,
  $(255,157,98,23)$ above.
- **Meet/join.** Among $284{,}852$ unordered target-pair trials, both
  $I\cap J$ and $I\cup J$ missed $Z_Q$ in $250{,}849$ trials ($88.0629\%$),
  both lay in $Z_Q$ in $34{,}003$, and one-sided outcomes numbered $0$.
  Every run-row retained exact meet- and join-failure witnesses.
- **Chains.** $600$ complete reproducible random maximal chains;
  $70{,}303{,}720$ visited ideal states; $7{,}540{,}771$ target states;
  $600/600$ exact order/chain-convexity witnesses, including $240/240$ chains
  at $n\ge1000$. Expansion upper target positions ranged $3$--$604$ (median
  $16$); target-return separations ranged $2$--$257$ (median $6$).
- **Exhausted sampled pools.** On $(n,u,z,Q)=(191,113,78,125)$, the sampled
  target pool contained $37$ ideals and all $666$ within-pool pairs split
  $662$ both-miss/$4$ both-pass. On $(2047,1226,821,49)$, the sampled target
  pool contained $92$ ideals and all $4{,}186$ within-pool pairs split
  $4{,}105$ both-miss/$81$ both-pass.

## C. Exact Replay And Block Signatures

For each retained chain witness let $B=(g_j)_{j=1}^{\ell}=I_b\setminus I_a$,
$\delta_j=(\alpha-1)\alpha^{g_j}\pmod Q$,
$\widehat c(B)=((p_j-p_{\min},q_j-q_{\min}))_j$, and
$\widehat\delta(B)=(\delta_j\delta_1^{-1})_j\pmod Q$.

- All $600/600$ seeds reproduced the stored lower/middle/upper bridges; direct
  and compressed endpoints agreed at all $1{,}800$ retained states. Every
  block satisfied $\sum_j\delta_j\equiv0\pmod Q$ with no proper zero-sum
  replay prefix.
- Block size range $2$--$257$, median $7$, mean $15.4883$; $81$ blocks each
  of sizes $2$ and $3$. Under adjacency by gap difference $u$ or $z$, all
  $600$ induced blocks were disconnected; component-count range $2$--$152$,
  median $6$.
- Translated shapes: $592$ distinct; $7$ repeated groups/$15$ members/$3$
  groups crossing distinct $n$. Normalized residues within fixed $Q$: $429$
  distinct; $34$ repeated groups/$205$ members/$31$ cross-scale. Combined
  $(Q,\widehat c,\widehat\delta)$ signatures: $592$ distinct; $7$ repeated
  groups/$15$ members/$3$ cross-scale. Every repeated combined group had
  $(Q,\ell)=(7,2)$.

## Selected Exact Cases

- **Collision alias.** On $(21,13,8,502829)$, mass $627488$ had exactly two
  connected components, of sizes $17$ and $21$, joined by exactly one direct
  `EIS-R7.1` edge $(p,q,k)=(3,8,4)$ from size $21$ to size $17$. Both endpoint
  collisions paired this mass with $124659$, and $627488-124659=D$.
- **Large-row exhausted pool/witness.** On $(2047,1226,821,Q=49)$ all
  $\binom{92}{2}=4{,}186$ pairs within the sampled target pool split
  $4{,}105$ both-miss/$81$ both-pass; one retained chain witness had positions
  $(26,27,34)$ and endpoints $(0,46,0)$.
- **Cross-scale block.** The combined signature
  $(Q,\widehat c,\widehat\delta)=(7,((0,9),(6,0)),(1,6))$ occurred on
  $(127,74,53)$ with ordered $(g;p,q)$ cells
  $(7;35,25),(40;41,16)$ and on $(1535,922,613)$ with
  $(545;395,327),(530;401,318)$.

## Scope

- Section A is exact on its stated finite domains. Sections B--C use sampled
  profiles, pairs, and chains except for explicitly exhausted pair pools;
  each retained witness and every replay check is exact.
- No statement above extends to an infinite row family. No canonical
  refinement normal form, confluence theorem, CRT-Helly theorem, or cycle
  exclusion was computed.
