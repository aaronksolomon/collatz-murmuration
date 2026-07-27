# IA State Packet 06 — Provenance And Audit Boundary

Date: 2026-07-27

## Governing Sources

- `ia-canonical-symbol-glossary.md`;
- `canonical-results-consolidation/family-drafts/ia-r1-*` through
  `family-drafts/ia-r9-*`;
- `canonical-results-consolidation/canonical-provenance-crosswalk.md`;
- `cap-tower-first-return/cap-tower-first-return-results.md`;
- `cap-tower-first-return/cap-tower-first-return-emp-results.md`;
- `resonant-transfer/resonant-transfer-emp-results.md`;
- `wall-unification/wall-unification-emp-results.md`;
- `central-bridge/central-bridge-emp-results.md`;
- `prime-local-coordination/prime-local-coordination-emp-results.md`;
- `state-packets/README.md`.

## Construction Boundary

Packet 06 was restarted from the nine comparison-audited canonical IA
families. Packet 05 is an abandoned construction draft and is not a source of
the canonical IA statements.

Source-local formulations are retained only in the explicitly separated IAH
section when the canonical crosswalk marks them `IAH historical family`.
Whole historical source ranges are not imported. CTF-R1--CTF-R4 remain
post-canonical named results and use their audited family-local cap notation.
The separate companion register exactly reproduces the crosswalk's
independent IA-code promotion queue; it does not replace canonical IA
statements with predecessor formulations.

## Notation Replacements

- historical $D_0$ → canonical $D_{\mathrm{red}}$;
- historical $S_d$ → canonical $D_{\mathrm{cof}}$;
- historical $K^{(j)}$ → canonical $L^{[s]}$;
- historical $H_r^{\mathrm K}$ → canonical $L_r^{\mathrm K}$;
- historical $Q_L^\partial$ → canonical $Q_L^{\mathrm K}$;
- historical $\mathcal T_d$ → canonical $\mathsf A_d^{\mathrm{out}}$;
- historical $\mathcal G_a^{-1}$ → canonical $\mathsf G_a^{\mathrm{br}}$;
- historical bridge numerator $F(L)$ → canonical $\rho(L)$;
- historical cylinder pair $(R,H)$ → canonical
  $(\operatorname{ent},\operatorname{end})$.

## Style Boundary

- theorem state is formula-first;
- no prose result table is used;
- every retained proof note is a single italic mechanics line;
- empirical state is compressed to exact domains and counts;
- explanatory commentary is excluded;
- open and insufficient mechanisms are displayed as failed or unproved
  implications.

## Exact Negative Certificate

The CTF relaxed adjacent-minimum certificate was re-evaluated directly:

\[
32(155)-27(183)=19,\qquad
8(175)-9(155)=5,\qquad
183\ge155\le175.
\]

On $(12,7)$ the bridges

\[
(0,0,0,1,0,1,0,0),\qquad
(0,0,0,1,1,0,1,0)
\]

produce the two arc types. The certificate is not a same-bridge adjacency and
not a directed circuit.
