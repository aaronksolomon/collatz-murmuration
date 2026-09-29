# CR08 LOP8/07 — Compact independent review receipts

Owner/relay: LOP8. These receipts preserve independent coordinator reviews and
link exact sources; acceptance has only the stated scope. API returns are
attributed separately and remain candidates until checked. The
[series manifest](../2026-09-29-cr08-LOP8-01-files/run.md) owns call accounting.
Append corrections; retain earlier dispositions.

## A1 — Sol01 disconnected assembly

- Reviewer: independent coordinator helper `pilot_gate_audit`; assembler:
  separate helper `puma_pilot_review`. LOP8 records the returned review.
- Input: [sol01-input.md](sol01-input.md), 124,344 bytes; SHA256
  `fab5aeb2ada2ad14ee56f09f4efb96f52c35e0c454ee217531d2ad36585016ea`;
  source cutoff `abfec3573b581c87bd5d1bcce23d108e92baa48a`.
- **Verdict: accepted for the stated analytic audit.** Reuses ARV8's unchanged
  baseline and INR8's unchanged ternary-pruning review. Independently verifies
  added RR-R11 alias, RR-R19 completion interface and full RR-R24; ORCA's frozen
  object, selected O1–O3, RAVN's review and O4–O8 match pinned source text.
  Declared omission of O1.6 removes no needed premise.
- Scope check: u>=1024 and conditional-minimality hypotheses, transition window
  and first-period range preserved; excess variables and complement types
  distinguished. Zero survivors, nonfiring, clipped/empty layers and missing
  survivor demand are explicit. No material self-containment blocker remains.
- Consequence: ready for independent Sol analysis alongside KITE7. This is
  neither acceptance of O4–O8 nor evidence of dispatch.

## A2 — RAVN7/03 C9–C10 localization

- Reviewer: independent coordinator helper `ravn_pilot_review`; sources:
  [RAVN7/03 R4](../2026-09-29-cr08-RAVN7-03-work.md), new R4 at
  `f222e1db164265392136dd6953711d23483975bb`, with syntax normalization
  published in `f9dc5b76`; ORCA O3, RR-R23.5/R55 and RAVN C7.
- **Verdict: sound conditional bookkeeping with an endpoint citation required.**
  Legal depth-(b+1) branches are disjoint literal parity subprogressions;
  summing C7 over branches actually hit by the extra-vacancy set needs no
  equidistribution. C9.6–C10.3 follow from the typed partition and branch cap.
  At most one empty-child survivor justifies the separate subtraction; empty
  terminal mismatch is already included in capacity. C10.4's odd-multiplier
  first-disagreement/head-failure statement is sound.
- Endpoint: at b=n−1, legal branches are full words and later prefix failure
  is empty. Calling every head rejection a strict-before-n failure requires
  RR-R55's explicit completeness assertion for its depth-(n−1) candidates;
  RR-R23 alone does not exclude first rejection only at length n. No new
  counterexample was demonstrated. Cite the imported assertion explicitly,
  or restrict the claimed strict-before-n population away from this endpoint.
- Strongest-prior delta: localizes accepted extra vacancy to actually hit
  legal branches, then uses C7 capacity. It forces no occupancy and prices no
  failure. Large head failure or head–tail capacity can absorb the bound.
- Next discriminator: price actual failures or bound the same-parent head–tail
  product. R5's later head-factor elimination is reviewed separately in A3.

## A3 — RAVN7/03 R5 odd-head reduction

- Reviewer: `ravn_pilot_review`; R5 at `093e8e02`, reviewed against C7/C9,
  RR-R21.1/R29.9/R57.1 and ORCA O3. This receipt does not cover later R6.
- **Verdict: C11–C12 are sound conditional corollaries; uniform superiority
  and firing are unproved.** Exactly Delta of the residues modulo 2 Delta
  are odd, so the number of hit legal branches is at most Delta. Empty-child
  accounting remains safe. The best available factor is the actual hit count,
  or min(PrefCnt_L(b+1), Delta); replacing PrefCnt by Delta alone is not
  uniformly stronger. Route that wording correction to the author.
- Scale caveat: set epsilon=Lambda−1. O3 bounds the extra-vacancy interval
  length by ceil(1/(27 epsilon)), hence its population is O(1/epsilon).
  In the transition window Q_b<=E_L<2Q_b, RR-R57/R21 give
  C/(8 Lambda)−1/48 < Delta < u/12, with C=4S_L/3^u. Along an unbounded
  hypothetical-zero family with Lambda tending to one, choose fixed
  0<eta<eta_circ; RR-R29.9 gives C>eta u eventually, so Delta=Theta(u).
  C11.4's clean-tail penalty is already
  Theta(u squared); C12.2's repayment threshold is O(1/(epsilon u squared)).
  If epsilon u squared tends to infinity it cannot force even tau_k>1.
  Nontriviality of these Delta-substituted C11.4/C12.2 bounds along a firing
  subsequence requires at least epsilon=O(u to the −2), plus favorable
  clipping and terminal gates. This does not restrict sharper actual-H_J or
  PrefCnt bounds, or every R5 use. No cited result forces this regime.
- Routing: WOLF receives the exact failure set with the free-failure option
  retained. FALC should use the finite repayment ratio only after checking
  it exceeds one. Preserve A2's deepest-endpoint completeness qualification.

## A4 — FALC7/01 F2 support-run / repair-gap transfer

- Reviewer: `puma_pilot_review`; source
  `f9b0bc848bdb601200e7179dfd89db96d15d065f`, FALC F2.1–F2.10;
  RR-C.1–C.2, CBR-Z.2/R25.1–R25.5/R32.1–R32.6.
- **Verdict: accepted as conditional same-witness consequences.** Consecutive
  valuations force consecutive phases; a maximal run of length ell has
  ell−1 internal zero gaps and a positive terminal gap, including the final
  phase endpoint. Its terminal valuation satisfies nu_q=nu_r+ell−1, hence
  kappa_q+m(g_q)>=ell. Distinct runs have distinct terminal phases. The Q_k
  cap needs the same histogram, common strict state ceiling and distinct
  least-period states. The disjoint deep-repair/shallow-repair split plus
  LTE proves F2.10 without duplicate charges.
- Strongest-prior limit: if sigma is the number of positive-height phases,
  disjoint runs already give A_k<=floor(sigma/k) and the count of runs of
  length at least L <=floor(sigma/L). Both generic F2.6 bounds are weaker;
  substituting generic R32 tails in F2.10 also cannot improve this elementary
  bound. The useful transfer is to the actual same-state CRT population.
- Next: test actual Q_k against surviving support patterns, comparing directly
  with CBR-R25.5 at nu_q>=ell−1. No charge per failed multiplier or required
  survivor population follows. Preserve sparse-failure/zero-survivor cases.

## A5 — WOLF7/01 W4–W5 and physical-payer overlap

- Reviewer: `pilot_gate_audit`; WOLF at `c2031983`, source cutoff
  `f9b0bc848bdb601200e7179dfd89db96d15d065f`;
  RR-R24.6–R24.7/R29.10, CBR-Z.2/R25.3/R26/R28.4/R28.7/R32.6.
- **Verdict: W4–W5 accepted with scope restrictions; preceding W2 needs an
  author correction.** W4 correctly lets many failed sources reuse one
  physical phase; it invalidates one-distinct-repair-site-per-source inference,
  not every possible extra arithmetic surcharge for reuse.
- W2's statement that zero-height-one payers are never positive-gap sites is
  too strong: L_t=L_(t+1)=0 and a_t=1 gives g_t=1 at the same phase. W1.3
  has disjoint parity-position/source classes whose phase images can overlap.
  Deduplicate both images; a zero-height-one failure by itself proves no
  additional repair charge. W4's telescoping and W5 remain unaffected.
- W5 is a necessary same-canonical-root intersection. Retain
  1<=m_*<2^(n−2), the cheap-head inequality, least-period integer-zero
  context, and both open interval endpoints. The spacing 4m_*<q<=8m_*
  is correct. With A=X_src(p), B=min(X_row,m_mech−4m_*), and
  k_min=max(0,floor((A−e)/q)+1), its intersection is nonempty exactly when
  e+q k_min<B. No class has yet been proved to fail that test.
- Strongest-prior delta: a cross-result specialization of the RR24 dyadic
  fiber and CBR28 interval; CBR26 already owns general same-root intersection
  and RR24 credits DX-R5 cylinder arithmetic. Bare cheap-head feasibility
  from RR29.10 is an adverse control, not an integer-zero counterexample.
  Uniform empty intersections or covering forbidden bands remain required.
