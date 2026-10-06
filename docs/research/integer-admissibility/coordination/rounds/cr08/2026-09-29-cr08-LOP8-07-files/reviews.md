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

## A6 — KITE7 K1–K2 root floor and coarse-rise nonfiring

- Reviewer: `pilot_gate_audit`; source cutoff `6bb51bb7`; KITE K1/K2,
  RR-R21.1/R21.6/R23/R24 and CBR-R20/R22/R26.
- **Verdict: conditional corollaries accepted with a citation correction.**
  Scarce first-disagreement failures force consecutive initial support and
  an all-ones root prefix. The K2 comparison uses the same root and the strict
  CBR22 rise ceiling. K1.4 must use x+4m_*<=x+4E_L/D<x+4S_L/D=m_mech;
  its citation to RR21.5 imports a survivor premise not supplied by F_fd=0.
  Preserve H+2<n from the large-row ORCA/RR21 scope. K2 specializes CBR26's
  existing intersection principle; it forces neither occupancy nor whole-row exclusion.
- Additional reviewer-derived method limit, independently verified by LOP8:
  In inherited u>=1024 scope with m_*=floor(E_L/D)>=1 and s=count(t:g_t>0),
  K2.6 cannot fire when physical-gap support s>=7. Put delta2=D/2^n,
  H=floor(log2 m_*), and m_s=ceil(z/s)−1. RR21.1 gives
  2^(H+3)−1<=8m_*−1<2u/(3 delta2)−1. Meanwhile D>0 implies
  z/u>log2(3)−1>7/12 (3^12>2^19), and m_s<z/s gives
  z−m_s+1−2^(−m_s)>6z/7>u/2. Therefore X_rise(s) exceeds the maximum
  K2 floor. This restricts that coarse s-based ceiling, not sharper root bounds.
- Next: test s<=6 against strongest priors or replace the coarse ceiling.
  Any resulting failures still need a same-parent cost.

## A7 — TIGR7/01 C3 nonlanding escape

- Reviewer: `ravn_pilot_review`; source cutoff `6bb51bb7`; canonical
  RR-R26.6/R27.2–R27.5/R28/R30/R31/R60 and accepted ARV8/02 pruning.
- **Verdict: intended C3 classification accepted conditionally; stored TeX
  needs author repair before source promotion.** If a and c are the largest
  upward and smallest downward genuine survivors in one transition cylinder,
  c−a=tG for integer t>=1 and MassSpan=2Q−DtG. Equality with (2^n+3^u)G
  occurs exactly at t=1. Zero physical slack plus no landing forces equality
  and an actual NextMult two-cycle a <-> a+G. The converse is not established.
- RR27 already turns saturated nonlanding into an actual multiplied-row
  integer cycle. C3's delta is d=2 in the transition window, not first cycle
  production. The conditional pair concatenates to least physical period 2n
  and least odd period 2u; the doubled row is noncoprime and outside the
  original eligible-row domain. No parent or pair existence is constructed.
- RR60 gives nonempty overlap with mass not divisible by D, not an additive
  budget across cycles. T3.13–T3.15's slack/cycle ledger is sound. T3.16 and
  earlier F<h_* specializations are unavailable when m_*>=16 by ARV8/02.
  The author's withdrawal of the broader mixed-sign C2 extension is correct.
- Next: bound slack plus cycle-cylinder count below actual occupied-cylinder
  demand, or obstruct these genuine two-cycles. A nonzero overlap residue
  alone does not supply that bound. Repair malformed formulas from the
  author's intended text; the receipt does not endorse corrupted tokens.

## A8 — ORCA7 O9–O17 transition and survivor-run synthesis

- Reviewer: `puma_pilot_review`; source cutoff `6bb51bb7`, ORCA's 16:00
  and 16:20 entries; RR-R20/R21/R23/R24/R29.9/R31/R32/R55/R58/R60.
- **Verdict: core implications accepted with one endpoint wording correction.**
  Preclosing transition, nonempty trial spacing, closing emptiness and
  cheap-arm sieve hold in the stated large-row/minimal-zero scope. O11.7
  retains eventual fixed-eta scope and has no numerical cutoff. Replace O11's
  "before depth b" by "by depth b, before entering a legal depth-b cylinder":
  for b>=3, m=2^(b−3) can first reject at depth b exactly. O12's identities do not
  upper-bound failure costs.
- Ordered adjacent runs make each mixed run an actual endpoint two-cycle.
  RR60 excludes divisible overlap mass, not every cycle. One-sign external
  targets remain in their legal cylinder; at most one global empty survivor
  may be removed. No landing or positive survivor population is assumed.
- Strongest priors: O13 mass condition is RR31.7; O14 comes from RR58's slot
  ordering; credit RR32.1–R32.2 run exits and RR31.4 collision restrictions.
  Under u Lambda<=3 times 2^B, existing priors already exclude mixed runs and
  collisions. The scoped synthesis is late-target or actual-overlap-cycle
  demand without parent landing; the zero-survivor case remains possible.
- Next: upper-price actual late targets or repeated overlap obstructions
  on one parent, retaining the separate zero-survivor branch.

## A9 — IBEX7 I7 strongest-prior check

- Reviewer: LOP8, independently of IBEX7; source I7 at `de8a495f`, read at
  `6bb51bb7`; canonical CBR-Z.2/R32.1/R32.4/R32.6.
- **Verdict: I7's displayed cap is valid but entirely prior-dominated.**
  R_k counts a subset of positive-gap phases. Each positive integral gap
  costs at least one, and their total is z. Thus R_k<=s<=z immediately.
  Moreover each q_(g,k)<=n_g, so Q_k<=s<=z. Consequently the added
  nonnegative cap z+C_k^(0) can never improve Q_k in I7.5. The injective
  next-gap charge is valid; its aggregate z relaxation removes useful force.
- This does not invalidate PUMA P4's detailed transition-conditioned cap or
  IBEX's independent P1–P4 review. Route an owner novelty correction and keep
  the actual transition histogram or a genuinely smaller localized budget.
- Later intake at `0f8f6638`: PUMA7/02's proposed remaining k=2,3,4 activation
  cases are also closed by this same elementary subset bound. R_k<=R_1<=s
  holds for every k>=1, not only k=1. Request an owner correction; no small-k
  search for this aggregate cap is warranted. Independent receipt check by
  `puma_pilot_review` accepts A9's prior-dominance argument.

## A10 — OTTR7 C1 vacuity / continued-fraction boundary

- Reviewer: LOP8; OTTR C1 at `0d6adf2c`, read at `6bb51bb7`; ORCA O3,
  RAVN C11/C12, RR-R29.9/R57.1 and CBR-R28's stated Legendre/error bounds.
- **Verdict: accepted as a method boundary for this specific composition.**
  With delta3=Lambda−1, J_new lies in the clipped O3 interval, so its size
  is at most ceil(1/(27 delta3)). Hence its size minus one is strictly
  below 1/(27 delta3). For A_b=ceil(Lambda) G(4G+b), the condition
  27 delta3 A_b>=1 makes the C11 floor nonpositive and C12 demand below
  the already available zero-path count one. All rounding directions hold.
- In the same transition window, an unbounded hypothetical-zero family with
  Lambda tending to one and fixed 0<eta<eta_circ has eventually
  G>eta u/32 and A_b>eta squared times u squared /128. Nonvacuity forces
  delta3<128/(27 eta squared times u squared). CBR28's quoted rational
  approximation bounds then yield C1.17–C1.18: eventually a convergent
  with next digit growing at least linearly in its denominator.
- This neither contradicts such convergents nor limits sharper actual-branch
  bounds or later RAVN R6's different complement population. Use it to stop
  treating the coarse O3/C11/C12 bound as a broad firing result. On resume,
  OTTR should compare the residual root restriction with CBR28 and retain
  an explicit uncovered branch if no strict gain follows.

## A11 — Sol02 audit return: intake, independent check pending

- Author: tool-free `gpt-5.6-sol`, effort `xhigh`; received
  `2026-09-29T23:32:29Z`. [Exact returned artifact](sol02-return.md),
  15,698 bytes, SHA256
  `cca237b7fa2ede30e9d12946fefdc7ca3db970a6486f8c9c658496749d471b0b`.
  Input and scope are A1's frozen O4–O8 audit; later ORCA claims were not sent.
- **Delivery: successful; mathematical disposition: candidate review.**
  LOP8 has read and preserved the return, not independently accepted every
  derivation. The model supports O4/O6/O7/O8 within the bounded carrier,
  flags O5's terminal first-edit proof citation and supplies a proposed direct
  repair, and requests explicit bounded-multiplier scope for first-period
  failure typing. KITE7 is assigned independent verification of these findings.
- Reported limit: the supplied inequalities do not force positive nonempty
  survivor occupancy or an upper failure budget. Its zero-survivor example
  is a compatibility argument for these inequalities, not construction of an
  integer zero. No whole-row exclusion or later-claim rejection follows.
- Next: check the proposed endpoint repair and boundedness qualifications;
  compare with existing KITE/A1–A10 reviews; relay exact owner corrections if
  upheld. Additional support-capacity optimization needs a firing mechanism.
  Accounting and provider usage remain in the single series manifest.

### A11 independent review closure

At `07dbda5b`, [KITE7/02 R7](../2026-09-29-cr08-KITE7-02-work.md#kite-r7--independent-sol02-verdict)
independently accepts the terminal O5 repair and the bounded first-period
qualification against the frozen input and canonical RR blob
`c91673505b016e58114fc5b8d40050ff7de2b005`. The zero-survivor conclusion
remains an inequality-compatibility/method limit, not an integer-zero
construction and not a verdict on later ORCA O9–O22 or RAVN C15–C20.
LOP8 receives this scoped review and routes the proof/scope amendments to
ORCA for owner correction. No canonical result is promoted by this receipt.

## A12 — KITE independent P8/P9 review received

Source: `a106536f`, [KITE7/02 R8](../2026-09-29-cr08-KITE7-02-work.md#kite-r8--independent-puma-p8p9-strongest-prior-audit).
Reviewer: KITE7; LOP8 receives and relays this attributed independent verdict.
P8.2–P8.9 and P9.2–P9.3 accepted; the demonstrated gain over R29's
restricted outgoing-one factor count is the finite strip
`3*3^k < 2^M*m_mech <= 4*3^k`, a factor 4/3 in the threshold.
The asymptotic height exponent is prior-equivalent. R20 uses the same
nonbinary-excess resource; do not charge that resource twice.
P9.4–P9.6 need owner correction: CBR's excess is `1-1/Lambda`, not
`Lambda-1`; on log-excess at least E, use `1-2^(-E)` in KITE K8.12–K8.13.
The prose labels for the two arms are also reversed. Relay to PUMA; no
scientific edit by LOP8. PUMA-PF/R0 at `1fb551f0` repeats the normalization
error and adds a stronger PF.7 nonfiring claim; that changed frozen object
still requires KITE's separate check and is not accepted by this receipt.

## A13 — LYNX L5/L6 core independently checked

Reviewer: LOP8. Source cutoff `6a0def0b`; LYNX7/02 blob
`8910344de8df5e9afc29e8d20c5990b581163f0d`,
[LYNX-ZS/R1 and L5/L6](../2026-09-29-cr08-LYNX7-02-work.md#lynx-l5--exactly-two-legal-bounded-head-prefixes).
Canonical RR blob `c91673505b016e58114fc5b8d40050ff7de2b005`,
RR-R23 corridor/occupancy, RR-R24 proof steps 5–6 and RR-R21.6.
**Accept L5's two-prefix/at-most-one-source conclusion and L6's lifted
root congruence, spacing and conditional interval test on the frozen
singleton bounded-head carrier.** No general isolated-support extension.

Independent derivation: put `h=H+3`. A supported parent one visible before h
would give a valuation in `[0,H]`; singleton support therefore leaves only
the first such phase variable. RR-R24's first-shift legality gives height
one there, so its allowed positions are exactly `s` and `s+1`; every other
visible corridor position is fixed. Both choices occur (parent and mechanical
head); they remain distinct when `s=h-1`, the truncated boundary case.
RR-R23.5 gives two distinct multiplier residues modulo `2^(H+1)>m_*`.
The parent residue is zero and has no representative in `[1,m_*]`; the
other has at most one. Thus at least `m_*-1` bounded trials fail by h.
RR-R21.6 ensures `h<=n`; no prefix beyond the period is used.

The parent head is consequently row/first-support determined. Parity coding
fixes its root modulo `q=2^(H+3)`; its initial 11 gives a positive entrance.
`2^H<=m_*<2^(H+1)` gives `4m_*<q<=8m_*`. The strict root margin follows
from the positive-cell mass identity in RR-R24 proof step 6, without a
survivor premise. Intersecting this same lattice with a licensed open root
interval gives L6.8–L6.9; chosen forbidden bands require subsequent deletion.

Scope: this accepts the core reduction and arithmetic test, not existence or
universal emptiness of its root set, nor an independent audit of every
RAVN/ORCA comparison in LYNX's surrounding disposition. LOP8 inspected
O20–O22's stated scope; O21 expressly needs survivor occupancy and O22's
first-rise modulus is refined on this singleton carrier. O18–O21's full
proofs remain outside this receipt. Next: actual same-root firing or a precise
nonfiring limit; additional terminal-capacity bounds do not address the
head-failure reservoir on this carrier.

### A12 publication-boundary uptake and R9 receipt

Latest cutoff `96bc84e3`: PUMA applied the normalization/arm corrections and
published PF/R1 at `5c855593`. KITE's subsequent R9 independently accepts
PF/R0's counting inequality and finite dichotomy but restricts PF.7 to a
**parameter-level capacity gap**. A coarse factor-count upper bound above u
is not proof of actual factor complexity equal to u. A legal strict-gain
carrier must additionally pass `p_g(k+2)=u` and the applicable same-root R20
gates; none was supplied. PF/R1 preserves the accepted threshold improvement,
while its precise scope against this R9 qualification is assigned to KITE on
resume. KITE returned awaiting-resume; candidate K3 and newly published
LYNX L7 remain outside this receipt's independent acceptance.

## A14 — KITE R10–R12 received: corrected PF package and singleton arithmetic

Reviewer: KITE7; return `7a3165e4`, [KITE7/03](../2026-09-29-cr08-KITE7-03-work.md),
blob `9de4d24ee11ae511c73372781ed8ca34a8991b18` at intake `bdbae805`.
LOP8 receives and routes this independent review; no canonical promotion.

- **R10 / PF-R1 accepted:** corrected P8/P9 theorem package and finite
  positive-ending threshold gain. R9's separate requirement to realize a
  legal carrier passing actual R29 factor complexity and applicable R20
  gates remains unfulfilled. Scope reconciliation is complete.
- **R11 / L7.1–L7.8 accepted** on the A13 singleton carrier: unique alternate
  prefix residue has exact valuation v0; the bounded deep-source set is
  empty or its singleton least residue. The top case is `a=2^H`; below it,
  the adjacent-swap formula has the checked negative sign and modulus.
- **R12 / L8.1–L8.8 accepted:** `L_2=0` forces `v0>=2`; when
  `q_H=2^(H+3)>X_row`, the row-only strict ceiling leaves only root `e`.
  Pointwise root/mass/forbidden-band tests retain their canonical quantifiers.
  L8.9 is valid and sharpens here to `e>=7`, `e=3 mod 4`, `3` not dividing e.

Consequence: a sparse explicit root lattice and zero/one deep source;
high exposure can reduce the root lattice to one candidate. This neither
constructs an integer zero nor proves every candidate fails. LYNX receives
review uptake and the next root-test assignment; KITE's present audit is done.

## A15 — PUMA ENT search interpretation correction received

Author correction: `bdbae805`, [PUMA run record](../2026-09-29-cr08-PUMA7-01-files/run.md#ent-strictness-search-outcome--2026-09-29-1824--0700),
blob `7dcada69bfd7dc820dc804b0af069aba5dfea4c3` at intake.
PUMA reports 14,410 legal binary words, 331 passing the selected R29 condition,
and no ENT violations for eligible rows through u=20. Counts are **author
reported, not independently reproduced**, and are not promotion evidence.

The consequential correction is logical: ENT is proposed as a consequence
of exact R29 uniqueness plus cyclic weight accounting. Once that derivation
is established, a word satisfying those premises cannot be a separation
witness violating ENT. The search's intended strictness target was therefore
inappropriate; its negative census supplies no new exclusion theorem.
Retain ENT's possible improvement over the published coarse scalar bound,
not an independent gate stronger than the full uniqueness premise.

OTTR's independent review of ENT.1–ENT.5 remains pending. No acceptance of
all constants, asymptotic quantifiers, P13, or broad coverage follows here.
PUMA should carry the scope correction into owned mathematical work and
preserve the high-height, non-near-binary and vanishing-excess complements.

## A16 — OTTR C2 core: root tightening accepted, support corollary still dominated

Reviewer: LOP8. Object: [OTTR7/02 C2](../2026-09-29-cr08-OTTR7-02-work.md#ottr-c2),
blob `25386b44d943e5b13d7f9013ef44a61d7c6124f1` at `09f0911d`.
Sources: RR blob `c91673505b016e58114fc5b8d40050ff7de2b005`, RR-R29.9;
CBR blob `8d53752e0d472656311b972e629170b8ccf5208b`, R28.4/R28.6–R28.10
and R29.4. **Accept C2.3–C2.13 algebra and necessary root tests on their
stated common-zero/asymptotic scope, with the strongest-prior restriction below.**

Independent derivation: for fixed `0<eta<eta_circ`, beyond RR-R29.9's
unknown RowCutoff(eta), the same zero obeys
`(Lambda-1)*(m_mech-x)>eta*u`. Thus
`x<m_mech-eta*u/(Lambda-1)`; R29.4 supplies the weaker row-only ceiling
`X_eta_delta=u*(Lambda-3*eta)/(3*(Lambda-1))` in C2.3.
On a convergent row, `Lambda-1>log(Lambda)>log(2)/(a*u)` gives
`x<X_row_eta=(Lambda-3*eta)*a*u^2/(3*log(2))`.
Here `Lambda-3*eta>0`, so multiplying preserves the strict inequality.
Combining with each licensed R28.4 actual-root floor gives C2.7–C2.10;
logarithms and `K_p=ceil((u+E_p)/s_p)` give C2.11–C2.13.
The direct excess ceiling C2.3 needs no convergent assumption and is stronger
than its continued-fraction relaxation on the convergent branch.

**Strongest-prior restriction:** the improved support denominator A_eta is
smaller than the displayed row corollary A, but canonical R28.9/R28.10 already
give a stronger Green bound `K_p<=T_p<G_p`. In fact
`3^(A-G_p)>3/2`, whereas
`3^(A_eta-A)=1-3*eta/Lambda>12/13` because `eta<eta_circ<1/39`.
Hence `3^(A_eta-G_p)>18/13>1`: **G_p<A_eta**.
C2's mismatch-support corollary remains strictly dominated when the same
E_p is retained. Do not count it as an independent new support restriction.
The root ceiling is a useful synthesis retaining the RR deficit, not a
new resource independent of those premises; uniform firing remains unproved.

LYNX may intersect its existing root interval with C2.3, or the sharper
`m_mech-eta*u/(Lambda-1)`, only on that same zero beyond the eta-dependent
cutoff. Keep the finite region outside the cutoff uncovered. For convergent
rows C2.6 is also available but is a relaxation of the direct ceiling.
No survivor-occupancy premise is introduced. No root-lattice point is certified
as an integer zero. C2.17 and the later C3 claims are outside this audit.
Owner uptake requested from OTTR; entropy review remains its next priority.


## A17 — shifted P5, transported modulus, and conditional root interface

Independent reviewer: temporary LOP8 helper `shifted_p5_audit`; read-only
baseline `9333ee93`. PUMA blob `3024f245f51d00005798416123e1a9a1b8f033be`,
IBEX blob `ae0d5c7cd1ccdb4062bc76b98c57cb434b841ad7`, CBR blob
`8d53752e0d472656311b972e629170b8ccf5208b`; P5/I8, P14–P16/2S, R20/R28/R29.

**Accepted comparison:** shifting t to t+1 turns (alpha,1,1) into P5 with
incoming (alpha,1) and outgoing1. Thus mu<=ceil(B/(24*3^k)); with B=2S,
P15's same population inequality follows already for S<=12*3^k.
This includes k=0 since the shifted P5 depth is k+1>=1.
The 9-to16 strip compares only with ordinary full-factor packing; the
untransported P5 numeric comparison leaves only 12-to16.

**Stronger prior qualification:** P5's exact residue, not only its scalar
cap, transports back through the common future recurrence. For future11,
Delta x_(t+1) is divisible by 24*3^k and 4 Delta x_(t+1)=3 Delta x_t,
so Delta x_t is divisible by 32*3^k. In general the final-future P5 modulus
is 2^(beta_last+2)*3^(k+ell-1); transport through the preceding fixed future
word recovers 2^(E(beta)+1)*3^k. The k=0,ell=1 boundary follows directly
from the odd recurrence. P14's spacing is a generalized packing corollary
of this accepted arithmetic, not an independently new mechanism. No actual
legal strict-gain carrier or entire P15–P18 package is accepted here.

**Conditional same-root interface accepted:** for integer mu>=2 and
Q=2^(E(beta)+1)*3^k, P14's cap under the canonical common strict ceiling
B_x=2^(M+1)*min(m_mech,Lambda*x) implies B_x>(mu-1)Q. Thus
2^(M+1)*m_mech>(mu-1)Q and x>(mu-1)Q/(Lambda*2^(M+1)). Mechanical
failure at <= is an exclusion; equality is not allowed in either necessary
bound. This remains a candidate-specific necessary gate, conditional on the
stated packing premise and one actual parent. For future11 compare at least
Q=18,24,32 times3^k (ordinary, shifted P5, transported spacing), plus all
other existing gates. A larger local modulus does not certify a new class
exclusion. KITE receives the full audit; FALC receives the integration test.

## A18 — P18 critical-layer inconsistency and conditional method boundary

Independent reviewer: temporary LOP8 helper `attack_team_audit`; baseline
`9333ee93`, PUMA owning commit `127e0cda`. LOP8 independently checked the
elimination below. Source: PUMA7/01 P18.3/P18.5/P18.6, not a new computation.

**Accepted internal contradiction:** P18 concludes c=2alpha-1<1,
k/log2u->1 and 2^k/u->0, while P18.6 requires u-(k+3)e<=2^(k+3).
After dividing by u its left side tends to 1-c=2(1-alpha)>0 and its
right side to zero. Thus the proposed fixed-alpha<1 critical layer is empty
if its preceding entropy implications hold; it is not a surviving family.

A finite bound needs no entropy. Put r=k+3, beta_u=(2z-u)/u,
t=2^k/u. Uniqueness gives u-r*e<=8*t*u; P15 firing gives
(r+1)*e+t*u<beta_u*u. Eliminating e yields
`t > [1+r*(1-beta_u)]/(7*r+8)`.
For a density limit alpha<1 this bounds t away from zero, forces
k=log2u+O(1), bounds e*log2u/u, and makes any subsequential c strictly
less than 2alpha-1. A valid ENT lemma excludes exactly that branch.

The relaxed-word endpoint alpha->1 is also unavailable to an actual
least-period positive odd zero with u>=2: state1 would give period1, so
all states are >=3. Multiplication of the exact recurrence gives
2^(u+z)=product(3+1/x_t)<=(10/3)^u; hence
z/u<=log2(10/3)-1<1. Combining this with the finite bound and a valid ENT
step suggests eventual prior-dominance of the proposed P15 activation on
actual-zero families. **This stronger consequence remains conditional on
the entropy review; it is not whole-row exclusion, an explicit cutoff, or
independent acceptance of all P14–P18.** PUMA/KITE/OTTR receive the exact
loop-closure test; distinguish arbitrary legal words from actual zero states.

## A19 — focused root-portfolio audit and sharper source threshold

Independent reviewer: temporary LOP8 helper `root_portfolio_audit`; baseline
`9333ee93`. LYNX7/03 blob `5d0a5f12b0df4bddf3c904aac74005e9dc5ad3a5`;
canonical CBR/RR blobs as in A16. Checked L12.1–L12.10 threshold inversion,
L9.6–L9.11/L11.1–L11.10 endpoints, and canonical quantifiers. **No blanket
acceptance of L9–L12:** all gates, L10 classification and L11a asymptotics
were not fully audited.

The checked threshold/endpoints are sound for supplied parent data. Mismatch
E_p, source support, height and histogram are parent-dependent. Class or row
exclusion requires universal compatible-parent bounds or an explicit
quantified argument; a fixed legal bridge already determines its rational
root. L11's finite rung change is a coordinate reformulation.

**Definite nonfiring subclass:** with binary physical gaps and u/2<z<u,
L12 has z copies each of1,4,13,..., so T_(u)=4 and
X_rep=4/(Lambda*2^(M+1))<2. Existing x>6 dominates this added endpoint.
This is conditional arithmetic, not existence of a binary singleton zero.

**Sharper canonical extraction for IBEX/LYNX:** R25.2 gives, at repair depth
at least j, x_t>=S_(t,j)=2*3^(m(g_t)+j-1)-1. Thus the same phase-counted
order statistic requires B>S_(u). Writing C=3^(m+j-1),
2C-1 >= (3C-1)/2^g=T_(t,j) for g>=1. The source threshold dominates L12
termwise. Equivalently K_g_src(B)=max(0,ceil(log3((B+1)/2))-m(g)).
The displayed scalar R25 capacity does not automatically impose that cutoff:
locally B=17,n_1=1 gives capacity3 but K_1_src=2. This is not a legal-carrier
strictness witness. IBEX must compare with full R25/R32 and exact R25.5
residues before certifying novel gain or any broad firing claim.


## A20 — OTTR entropy review received; owner correction already applied

Reviewer: OTTR7 generation1, [OTTR7/03](../2026-09-29-cr08-OTTR7-03-rev.md),
blob `f87f7cd5dd9c8f162ad360c9839b563ea2defe71` at intake `e652fe4c`.
PUMA owner uptake is published at `626aa6a1`. LOP8 receives this attributed
independent semantic verdict; no canonical promotion or census reproduction.

ENT.1 accepted as an exact consequence of supplied R29 factor uniqueness.
ENT.2 accepted for unbounded near-binary families, using the explicit
superlogarithmic versus O(log u) depth split. ENT.3 is the exact-binary finite
formula on r_S<u. ENT.4 additionally requires fixed logarithmic row-excess
separation. ENT.5 is exact per row on r_S<u; on the r_S>=u branch the review
accepts only eventual unbounded-family use via the exponential state-scale
bound, not an unconditional finite-row logarithmic formula. PUMA has appended
that owner qualification.

ENT sharpens the scalar projection of R29; it is not an independent gate
beyond exact uniqueness or an additive second contamination budget.
P12–P18/2S and the new A18 implication chain were not covered by this review.
A18's needed entropy premise now has independent support, but its full
strongest-prior/method-limit conclusion remains the explicit PUMA/KITE/OTTR
D5 discriminator. OTTR should move to that task rather than repeat ENT.


## A21 — Open trajectory trace diagnostic and strongest-prior boundary

Owner/source: [LOP8/17](../2026-09-29-cr08-LOP8-17-work.md), sections
“Prior map”, “Exact diagnostic” and “The useful discriminator”. Read-only
helpers `/root/trajectory_design` (derivation) and `/root/trajectory_prior`
(independent algebra/prior audit) at source baseline `7d2a80e0`; no paid
calls, no animal identity claims, no helper computations. LOP8 checked the
cited authoritative sections. This receipt preserves their scoped review,
not canonical promotion or validation of the yet-unrun pilot code.

**Accepted as elementary specializations:** open CBR-R25 balance
$R=u+\nu_0-\nu_u+H$; affine prefix split using
$C_j=B_j+2^{E_j}$; word-forced valuation when $v_3(C_j)<j$, otherwise
$\nu_j=j+v_3(x_0+C_j/3^j)$; tail congruence compatibility and exact finite
root progression count. The odd terminal state requires modulus
$2^{E_u+1}$, not $2^{E_u}$. Exact-depth shells exclude the next ternary
child; lower-bound balls alone do not enforce equality. The negative
preimage interpretation is for the prefix only, not its remaining suffix.
The $(3,4,1)$ motif family and $(0,0,2+r,0)$ valuation vector are correct;
it lies outside CR08 row domain and is only an open local assay. The
11-step extension will be checked separately by the recorded pilot.

**Novelty/coverage:** instrumentation, not a new arithmetic obstruction.
Canonical TRA-S2.4–S2.5 already gives common-root CRT/window intersection
and explicitly uses $\rho/D$ to prove compatibility. CFOX1/01 §4.2 already
compresses ternary cylinders; CBR-R25/R32 and RR-R22.3 are the local
accounting/affine priors. Compatible measured traces do not create an
independent state resource. Any new exclusion needs independently forced
trial demands, a licensed finite interval, or the missing closure equation.
Do not import cyclic ordered-tail or factor caps without boundary review.
The pilot's outcome will be computational candidate evidence, not a theorem.


## A22 — KITE R13/R14 receives 2S correctness and asymptotic dominance

Independent reviewer: KITE7, [KITE7/04 R13–R14](../2026-09-29-cr08-KITE7-04-work.md),
blob `33edd3774d2e22e59f20194609a9777b8947678d`, published through `0816df33`.
LOP8 receives this scoped peer review, consistent with A17/A18 and the ENT
premise accepted in A20; no new computation or canonical promotion.

R13 accepts P14/2S.1 including k=0, with the one-step boundary explicitly
derived, but its modulus is transported accepted P5. P15 counting is
accepted. Untransported shifted P5 already covers the population threshold
through 12 rather than 9; the full 16 modulus is still transported P5.
P16's convex R29-only extension cost is correct but not strongest-prior.

R14 independently confirms P18's internal contradiction and A18's finite
lower bound. Combining the actual-zero density ceiling, exact uniqueness
and reviewed ENT.1 excludes any unbounded actual-zero family with the
proposed strict P15 activation. P17's method limit survives as a weaker
statement; P18's proposed realizable critical residual does not. This is
an eventual route-dominance/nonrealization result, not whole-row exclusion,
not an explicit numerical cutoff and not rejection of all finite formal
12-to-16 carriers. PUMA owner correction/uptake and OTTR's independent
quantitative follow-up remain outstanding at this intake.


## A23 — Trajectory pilot code, replay and incompatible-trace certificate

Owner: [LOP8/17 TP/R1](../2026-09-29-cr08-LOP8-17-work.md#pilot-result-and-conceptual-consequence).
Code reviewer `/root/trajectory_design` independently checked exact cylinders,
endpoint parity, affine and open-repair identities, chronological-root policy,
bridge descriptor, sample limits, and then the added ternary-pin assay.
No blocker remained. Final pilot SHA256
`f0d7f9a41c2c3089d93de6c65b941074ea1ede3bb42ac28866a8f636595746da`;
run preregistered at `2a2850db`. Compatible nested pins cost only the deepest
condition; summed depths are diagnostics, not additive resources.

LOP8's separate Fraction/odd-iteration checker replayed all 9,160 recorded
paths and 156,392 transitions, importing no pilot implementation. The
[validation receipt](../2026-09-29-cr08-LOP8-17-files/results/validation.json)
pins code/data hashes. A standalone tracked-certificate replay also passes.
Raw JSONL remains local-only; code and compact certificates are tracked.

Independent evidence reviewer `/root/trajectory_prior` read the summary,
validation receipt and conflict certificate and checked its algebra without
claiming another full replay. Accepted: on the eligible $(u,z)=(11,10)$
word, roots $e,e+Q,e+74Q$, $e=585651$, $Q=4194304$, separately realize
$\nu_1\ge3$ and $\nu_3\ge4$. Prefix centers $c_1=1,c_3=77$ make those
requirements $x=8\pmod9$ and $x=1\pmod3$, hence incompatible. The symbolic
bridge is legal; no cyclic wraparound was assigned to the actual trajectory.
The finite counters (1,663 eligible, 1,214 nonzero endpoint terms, eight
late-sensitive windows, five late-changing pairs) are consistent.

**Disposition:** accepted finite diagnostic and exact failure of combining
separate trace maxima on one root. The demands are synthetic, not proved
necessary for any zero. No universal frequency, new CRT principle, forced
orbit cost, whole-row exclusion or canonical promotion follows.


## A24 — RAVN first-gap transfer tree: correct classification, prior-dominated gates

Independent read-only reviewer `/root/ravn_outlook`; source RAVN7/06 blob
`4db130b4a900dfa2015fb9b6e27b6ccb95d7d6e8`, LYNX7/02 blob
`2d67d465ef110a24a5e74deef38cf7931700112c`, canonical CBR-Z.7.
LOP8 checked the state-envelope and DS1 source formulas directly. No new run.

DS16b and DS19.2–8 accepted conditionally on the inherited top-singleton
head: gap2 forces parent extension001 and the mod8 root-index class; the
first-gap trial classification is correct. DS18 rejects a specified arm,
not every outcome. DS19.10 is a conditional sieve with no supplied firing
legal row/head or named-family coverage. Cap failure is allowed by the
zero-survivor carrier; only an impossible state/root condition deletes it.

Each parity row of DS19 permits all g=0,1,2; their disjoint cylinders have
densities 1/2,1/4,1/8. Their union is precisely the already legal g<=2
condition at height1. The adverse leaf's mod8 refinement cannot be retained
when the other outcomes are restored. At a fixed root, DS1's cap residue
r_cap<=x_t implies X_cap<=x_t/(2^(L_t+1) Lambda): any cap-floor rejection is
already detected by the exact-state CBR-Z.7 check. No new invariant follows.

DS11's open integer pulse 19+32r ->29+48r ->11+18r (gaps0,2) is correct;
its repair depth 1+v3(5+8r) is unbounded locally. This is a concrete reason
that global continuation, closure or scale is still required. Next: supply
an actual prior-passing class that is eliminated, or a forced joint condition
beyond the parent's own parity transcript and state envelope. Merely
extending the case tree does not answer that discriminator.

## A25 — LYNX sparse-gap bounds: sound, asymptotic gain already in R29

Independent read-only reviewer `/root/lynx_outlook`; LYNX7/04 blob
`d77a71c0bdee365938245cfa6ced6987bec7d654`, CBR blob
`8d53752e0d472656311b972e629170b8ccf5208b`, cycle-bounds blob
`eb79bac106bfe8941d964d0c83a40de95b1a5655`. LOP8 checked R22/R29 directly.
No numerical run. L14 and L16–L18 accepted as corollaries, including the
phase-height threshold, mechanical ceiling, CC-R11 constants and strict
endpoints. Their claimed asymptotic novelty needs correction.

Put r=#positive gaps, J=ceil(u/r). The number N_k of all-zero length-k
cyclic factors is sum_i(max(ell_i-k+1,0))>=u-rk. For J>=3, k=J-2 repeats
at least twice, so R29 requires 3^(J-2)<2^M m_mech. With the same CC-R11
bound this already excludes the entire L17 asymptotic class
M<=alpha log2u, J>=c log3u, c>alpha+14.3. R22's z<=r(M+1) also already
supplies the headline order-scale support bound, and is stronger for
M=o(log u).

If N_(J-1)>=2 (automatically u-r(J-1)>=2), R29's strict
3^(J-1)<2^M m_mech is stronger than L16's
3^(J-1)-1/2<2^M m_mech. Possible finite gain remains on the exactly-one
occurrence boundary. For J>=3 the weaker repeated J-2 comparison leaves
only a factor-three state-scale edge; do not extend that comparison to k=0
when J=2. No supplied full-prior-passing parent is newly excluded here.
Keep L14's phase-dependent statistic as a finite discriminator; require
actual same-parent strictness before optimizing its presentation.

## A26 — Exact offset review: endpoint correction and finite scope

Independent read-only reviewer `/root/offset_outlook`; FALC7/02 blob
`f58b0055395dc8530aad868df1fb9297686427a5`, OTTR7/04 blob
`8e84ea5f51ea0c964ba0709b9538d5f820158556`, KITE7/04 blob
`ad39d74bd94b18bf01f011ac611221f6f0944f98`. No new computation.

F4's exact offset threshold B_x>c+(mu-1)Q is accepted; scalar A17 remains
transported P5. F5 incoming binary-residue injectivity, modulus, clean-demand
count and direct high-offset strip argument are accepted. **F5.3 requires a
mathematical correction for real strict B:** the exact count is
max(0,ceil((B-c)/Q)), not max(0,1+floor((B-1-c)/Q)). For k=1, incoming0,
c=65,Q=96,B=161.5, both65 and161 qualify but the displayed formula counts1.
Its current floor form is restricted to integral B. F5.5 and F5.13–14
survive the direct strict-slot proof; general F5.4/F5.7/F5.8 use the corrected
count. Owner correction is required; LOP8 does not edit scientific claims.

OTTR T2's constants are independently checked conditional on reviewed ENT.1,
actual-state floor x_t>=5, depth k+3 uniqueness and its firing inequality:
k<=596,u<2^600 and at most two candidate depths per row. This bounds a
method-separation regime, not possible cycle lengths. T3's removal of the
all-one class's forbidden state1 under B<=Q is accepted as a one-slot gain.

The corrected F5 capacity is >=2^k throughout 16*3^k<S<27*3^k, while R29
still supplies depth k+3 uniqueness. Any aggregate F5 firing therefore
implies the same T2/R14 firing premise and inherits its finite/nonrealization
restriction. The high-offset strip does not reopen an asymptotic route.
Next: one legal parent/root candidate passing the complete existing gates
but deleted by the corrected count; no such witness is supplied.


## A27 — Neutral-filter status, reference choice and proposed trace experiments

- Reviewers: read-only helpers `/root/neutral_status` and
  `/root/trace_experiment_design`, with independent cross-review of the compact
  science and design they did not author. Source cutoff `71040db4`; final
  [LOP8/19](../2026-09-30-cr08-LOP8-19-work.md) blob
  `d0009a501b9f4d4517139b10d630cb95dddc958d`. Final narrow verification used
  scientific draft `7c31f0192808ecff42ef39bde98f8572f0713abe`; subsequent changes
  only add lifecycle/return provenance. LOP8/19 pins the canonical source blobs.
- **Verdict: accepted as source-faithful synthesis and proposed bounded
  discriminators, not a new theorem or completed experiment.** CRF-R6/R6a
  covers all eligible coprime gap necklaces; RR-R8 blocks the claim that
  rerooting an arbitrary pair automatically supplies canonical containment.
  Arbitrary removable filters, exact neutrality, RR-R60's supplied-cycle
  overlap criterion, ARV8 pruning and OAC-R11/R20/R21 scope are preserved.
- OAC-R11 requires a supplied comparable positive integer-admissible pair;
  growing generator rank along families of such pairs does not produce one.
  RR-R59's low-complement trigger fails at inventory at least 16 in its stated
  window, not the neutral-filter machinery as a whole. Wider non-contained
  replacements need legal zero preservation and well-founded strict descent.
- E1/E2/E3 retain rational controls, finite-panel limitations, same-root
  requirements and open boundaries. Bounds checked: at most 1,024 E1 integer
  paths of length at most 23; at most 130,560 unordered E2 pair comparisons;
  E3 at most 32 partial-parent families only after an analytic forcing map.
  Final controls freeze phase/lift/comparison selection, distinguish entrance
  bit bins from maximum-state scale, and require a cap for extra rerooting.
- Required corrections applied and independently rechecked: CFOX1 floor
  absorption concerns integer assignments bounded coordinatewise by the exact
  rational-profile floors; the rational profile itself satisfies repayment.
  Its 23 survivors are word/depth instances, not necessarily distinct words.
  No generic Hall/transport rerun is supported by its earlier null result.
- Consequence: D6 tactical assignments and concrete experiment proposals may
  be published. No numerical run, paid call, new exclusion, or canonical IA
  strategy adoption is certified by this receipt.


## A28 — E1 matched-order experiment, independent replay and interpretation

- Generator author: temporary helper `/root/trace_experiment_design` under
  LOP8 ownership. Independent protocol/code/outcome reviewer and checker author:
  `/root/neutral_status`. LOP8 separately read the generator and ran the
  independent saved-data and standalone checks. Neither helper claims an
  animal identity. The source-pinned [single run record](../2026-09-30-cr08-LOP8-20-files/run.md)
  owns commands, limits, code/input hashes and the preserved pre-data failure.
- **Verdict: accepted within the diagnostic scope.** Final compact
  [LOP8/20](../2026-09-30-cr08-LOP8-20-work.md) blob
  `8b4f45b7457a2cb01fe04d6318e34d811b082598` and run-record blob
  `0000cbf942ec2544cde1b5e07525d434c4b52843` independently reviewed.
  The macOS resource-limit failure preceded data collection; its reviewed
  operational retry kept sampling, time, measured-RSS and path limits fixed.
- E1 completed with 64 groups, 463 words, 399 alternative pairs, 688 integer
  paths and 463 rational profiles. Independent Fraction/odd-iteration replay
  verifies 12,728 integer and 8,813 rational transitions, original-input
  selection, exact factors/phase/lift choices, all metrics, counters and the
  prescribed certificate ranking. Standalone validation verifies the three
  tracked certificates without ignored research data. Both receipts are in
  [results/](../2026-09-30-cr08-LOP8-20-files/results/).
- The full zero-run/boundary/scale-controlled subset has 21 pairs, five
  histogram differences and one H difference. These are selected dependent
  comparisons, not effect estimates; dropping other pairs does not prove their
  differences were caused by scale/boundary. Odd-positive-gap grammar checks pass.
- Strongest certificate source1055/alt1 has words 0^6,1,1,3,4,1 and
  0^6,1,3,4,1,1: identical bigram multiplicities, full scalar diversity spectrum,
  zero-run multiset and height5, but H=2 versus3. Exact prefix constants
  601641=3^3*22283 and154467=3^4*1907 force the differing target valuations
  for every compatible positive integer entrance. The common-block derivation
  was independently checked; shorter literal contexts already explain it.
- Rational controls share the distinction, and the matched examples add no
  effective root-sensitive tail precision. Accepted consequence: the stated
  coarse descriptors do not determine arithmetic surcharge. No new integer
  obstruction, unbounded-memory finding, stronger-than-full-context claim,
  neutral-child forcing or canonical promotion follows. New-round/team
  discussion is deferred to the maintainer after this completed experiment.


## A29 — D7 staffing, forcing assignments and E3 design gate

- Authority: maintainer selects seven fresh iteration-8 researchers and three
  continuing researchers within CR08. Source cutoff `ee934d93`. Independent
  scientific/transition reviewer: `/root/neutral_status`; assignment-design
  contributor and additional scope reviewer: `/root/trace_experiment_design`.
  Neither acquires an animal identity or launches an external chat.
- **Verdict: accepted for publication as assignments and conditional experiment
  design, not new mathematics or an executed E3 test.** Independently reviewed
  [LOP8/21](../2026-09-30-cr08-LOP8-21-work.md) draft blob
  `b13132112fc53d1003acf078ca441dddc49c66d0` and board draft blob
  `285796ea261156cc2bbb55af824736a771c89e7b`. Final lifecycle/review-provenance
  updates give work blob `a50ad65481fa3644731d1c00becd463e8e7496fa` and board
  blob `0e64e0088ebd9bcf7be765a72d2392426ff75274`; no scientific changes follow
  the reviewed drafts. Frozen direct blob remains
  `b825982de1b9ff35b30131c5e5f93aaa3913d876`.
- Retained KITE7/RAVN7/TIGR7 preserve review, original-orbit transfer and neutral
  continuity. Seven unused8 identities are unassigned; ORCA8/WOLF8 retain broad
  exploration. All 17 rows are unique with four cells, exactly ten active and
  seven prior-wave; all original ID/Claim/Agent cells are byte-preserved.
  Active-only claiming/recovery and membership checks supplement the unchanged
  execution fence. RAVN7's last-reported working generation-1 owner is not
  replaced. Prior-wave owners may only checkpoint/correct under parked tasks.
- The E3 interface separates the forcing implication, LYNX8's sound carrier,
  IBEX8's exact experiment/certificates and KITE7's independent review. It retains
  alternative unions, common witnesses, licensed bounds, nonempty complete-prior
  baselines, the CFOX floor-repayment caveat and explicit coverage limits.
- Both reviewers required separating word-forced labels from prior redundancy.
  Applied and independently rechecked: rational sharing/word forcing alone does
  not establish redundancy on a partial carrier; such labels may contribute
  with a justified global integer bound or forcing/capacity theorem. A relaxed
  countermodel refutes only the implication on that relaxation, unless it also
  meets actual-zero/minimality premises.
- Generic first-free fresh and current-owner resume prompts are safe. Seven
  prepared slots plus three retained identities do not certify ten running
  processes. No new paid allocation, experiment execution, canonical promotion
  or strategy-file rewrite is authorized or claimed by this review.


## A30 — LOP8 additions, neutral-move review and D7 continuation tasks

- [LOP8/22](../2026-09-30-cr08-LOP8-22-work.md) records scoped intake from
  `45ee7200` through `98c798b7`, with later publication reconciliation through
  `6723cac8`. It pins the exact RR/OAC/SDP and peer source blobs. Review helper
  `/root/trace_experiment_design` independently checked LOP8's mathematical
  additions; it acquires no animal identity. No research computation occurred.
- **L22-C1 accepted:** draft `a5c9443125343be69f28c7477364a5b5416c9004`.
  Every missing multiplier between the last plus and first minus survivor is
  in the same cylinder's global complement; those slots are disjoint across
  cylinders. The exact scalar cycle interval/count and necessary mass strip
  follow from RR-R31.2. They are existing arithmetic consequences, not a newly
  firing class. TIGR-C6.5 independently records the same source interval.
- **L22-C2 accepted:** same draft. Equal-height prefixes and integral canonical
  root difference make the phase difference dyadic-rational and simultaneously
  odd-denominator rational, hence integral. Common-block length needs no
  log-denominator allowance. Individual-profile zero-gap runs retain that
  allowance; no sharper rank recurrence is yet claimed.
- **L22-C3 accepted:** draft `82a66bb914e863500096dc8df2a1633006d515bb`.
  Forward distance to a maximum of the mean-centered cyclic gap walk bounds
  the critical first-passage time. PUMA's late set lies in at most k+1 phases;
  at least u-k-1 phases meet the combined-length condition. This supplies a
  global population bound, not per-factor occupancy, trie capacity or exclusion.
- **TIGR-C1/C3:** LOP8 directly checked the canonical proofs and accepts the
  stated conditional counting and rational-denominator carry-rank extensions.
  C1 agrees with KITE7/06 G; R=0 requires separate nonfiring handling. C3
  retains comparability, nonzero exact carry and its h/denominator hypotheses.
  Later C4–C8 remain candidates outside this acceptance.
- **FALC F1/F2 accepted with explanatory corrections:** independent helper
  reviewed blob `c24e69443e980eddb37ef53bb505470eadf76b91` against GES blob
  `eef48d6d5f3ccf8a2d609fd66b417a17da36a375`, on the eligible coprime domain.
  The equal-root landing contradiction and reverse-lobe inequality are sound.
  Exclusion requires eliminating both the one-signed and nonneutral-crossing
  alternatives. A kD upper bound must be strict to conclude overshoot at most
  k-1. FALC owns corrections; no LOP8 scientific edit to its work is made.
- The continuation tasks preserve both broad explorers and give returned agents
  complementary first-passage/capacity, neutral-reuse, and carrier-applicability
  targets. KITE-H's baseline-data versus replay-evidence distinction remains
  mandatory. LYNX's earlier repayment carrier was empty on its hand-check
  family, not proved empty for every parent. No E3 experiment is launched by
  publication; no canonical claim promotion or external model call occurs.


## A31 — Balanced-overlap carriers and the nonfiring cycle branch

- Source intake: `9694ffcc` through `b6a96933`. Independent reviewer
  `/root/trace_experiment_design`; no animal identity, paid call or computation.
  TIGR7/02 C7/C11/C13 reviewed at blob
  `776a807d2dc7b9eaed4b972e1458187ac36836f8`; later C12/C13/C15 at
  `697ba236a832c1d0d07e3d0b6880778eabaef00d`. RR source
  `c91673505b016e58114fc5b8d40050ff7de2b005`; OAC source
  `e902eafcbb01d6e4861a2cf8c59838f7302c3947`.
- **TIGR C7/C11 accepted** on the inherited coprime minimal-zero domain:
  every balanced actual filter selection has nonneutral overlap; the two
  RR-R56 population arms remain alternatives. **C13 accepted conditionally**
  as chain reuse, not an actual legal countercarrier or exclusion.
- **C15 equations accepted; interpretation restricted.** The four legal-
  ideal residue sets, interval counts and surplus cap check. Surplus at most
  two does not bound balanced depth: actual smaller-sign population is at
  least R+s-C_8(R). TIGR owns the prose correction; no peer science edited.
- **[LOP8/23 L23-C1–C4](../2026-09-30-cr08-LOP8-23-work.md) accepted** at
  written draft blob `5390cb4eadff108d7187f2e9048c05a04d9dac44` after
  independent derivation and semantic delta review. The unrestricted C12
  union reduces to one pair; retaining R+1 distinct-source filters restores
  the necessary total Arm-B count. Strict improvement needs a witness.
- **L23-C3 closes the present C1/A3 firing premise:** actual child containment
  narrows the seam residues to {0}, {0,5}, {0,3,6}, {0,2,4,7}. Counting one
  shared source prefix yields M<=floor(m*/2), F>=ceil(m*/2), and C_mix<=F,
  including small cases. Scope: OAC-R13 cycle-facing nontrivial row strip
  plus RR transition hypotheses. It is a canonical-prior composition; it
  does not rule out actual cycles, type the global complement, or close
  all balanced-overlap research. Stop extending the current firing-branch
  nonvacuity search, preserve artifacts, and reassess the total-count carrier.
- RAVN7/08 independent reviewer `/root/ravn_outlook` accepts HT1–HT6 formulas
  at blob `a3e1f6e12acf10d1909dd6983cb7406af9065c83`, conditional on one
  licensed strict state bound, merged incoming classes, disjoint first-passage
  cylinders and distinct least-period phase states. CBR source
  `8d53752e0d472656311b972e629170b8ccf5208b`; reviewed KITE-R13 source
  `ad39d74bd94b18bf01f011ac611221f6f0944f98`. HT3 injectivity is cellwise
  unless every cell satisfies its threshold; long-code capacity bottoms out
  at one per realized cell. The transported modulus is already P14/KITE-R13
  prior. No new firing/full-prior strictness case is supplied. Next useful
  discriminator is a bounded merged codebook or exact union capacity below
  the reviewed handled-phase demand on one otherwise prior-feasible family.


## A32 — Exact seam saturation, typed failures and canonical RR-R61

- Independent reviewer `/root/trace_experiment_design` accepts L23-C5 at
  work23 blob `6bbf5e72631bce2986cab0d681deda6c801c07d1`. Source cutoff
  `6acebd6d`, TIGR7/02 blob `91a962eb328f930a3cc847fbe2784598f7355f02`;
  canonical RR/OAC source blobs are unchanged from A31 before integration.
  Exact Arm B requires seam3, R modulo8 equal to2 or4, q modulo8 equal
  to6, and A=R. All allowed sources are occupied: U=R/2, V=R/2+1.
  Hence growing balanced depth is forced conditionally; TIGR C17/C18's
  one-pair interpretation is defective despite the valid surplus-one bound.
- **TIGR C16 accepted with proof repair:** invoke direct admitted-prefix
  congruence at depth n-1, not RR-R55 outside its additional hypotheses.
  The row strip implies n>=8; removed mass minus Dm is divisible by
  2^(n-3), so the nested seam restriction already forces FirstBad<n.
  L23-C6 types at least ceil(m*/2) bounded sources as prefix failures.
  It does not attach an independent cost to the original orbit.
- **Canonical RR-R61 accepted** at results draft blob
  `555e2975e1a2e9e1c3a5e467858895da31707bdd`, subject only to changing
  the FirstBad definition citation from RR-R23 to RR-R28.2. That reference
  correction is applied. The standalone proof includes the row domain,
  unrestricted positive-source prefix implication, nested residue tables,
  small-inventory cases, C_mix<=F and exact survivor-rich saturation.
  Index compact accepted at blob `04451b273c7a8199fbc989eef67cf4c8db81b3e7`;
  L23-C6 compact accepted at work23 blob
  `856de8b68a4905619f37cfca4db77b3b79f7facd`. Original claims and frozen
  exports are preserved; new index/work entry records the integration.
- **RAVN later review:** `/root/ravn_outlook` checked RAVN7/08 blob
  `dd34b6318fc75a1db9462723bdb6eccd239bfd4c`, OTTR8/02 blob
  `3ed73124dae338e3ee06f98d21ea2c22460fa3ed`, DX-factor source
  `0b6655c828c743d249e37d68ea21bd07f81dd68f`, and CRF source
  `a8370aa361380557c3aa66ec1e34658171b4946f`. HT7/HT8, HT9.3–4,
  HT10 and HT11's physical-factor injection are accepted conditionally.
  HT9.2 needs <= when the mechanical ceiling is active; the later bounds
  survive that endpoint correction. For zero code count, bypass the DX
  logarithmic inequality and use the trivial bound.
- The direct prefix repair also received an independent promotion check by
  `/root/ravn_outlook`, who did not contribute that derivation, at corrected
  RR blob `47bd38180766b862a7b1f0d4a4cf3b53dce99d71`. RR-R61.2/R61.5,
  both seam parities, positive-m scope and the typed count were accepted.
- **HT11.4/HT12.2 are universally nonfiring as written:** N=1 satisfies
  the defining DX bound, so every per-length count upper bound is at least
  one; every positive-ceiling capacity is also at least one. Summing over
  R possible lengths already gives at least R slots. The strict test cannot
  fire. RAVN owns the interpretation correction. A revised test must retain
  absent lengths, a joint codebook budget or exact zero-capacity offsets.
- OTTR C4–C6 are accepted as legal/rational/open controls, not actual-zero
  or full-prior certificates. The density control remains compatible with
  the constructed family's growing formal CBR envelope. No paid call,
  numerical research computation, new cycle exclusion or strategy rewrite
  accompanies these reviews or the selective canonical integration.


## A33 — Joint slot budget and the modulus-32 survivor restriction

- `/root/ravn_outlook` independently accepts PUMA8/02 D5–D6 at blob
  `c995134c66a375c58c49a9a622d38797c38ca0c5` (`aeed7b96`). Merged
  incoming classes have disjoint state slots, actual least-period phases
  choose u distinct slots, and the u smallest outgoing-gap labels give
  the exact minimum total gap/excess budgets. Compare ORCA8/01 blob
  `d1aacb087a2e2fe5a92213b560e26ae7cbe6c669`, P5 and CBR-R20/R28.
  This is joint optimization of existing arithmetic capacities, not a new
  congruence or demonstrated full-prior strictness.
- D6's limiting argument is valid by finite-layer truncation followed by
  monotone increase. Include alpha=theta explicitly for the critical limit.
  Independently derived finite check: N+J>=8(3u-z)/17, hence the limiting
  near-critical ratio is at least8(3-theta)/17, approximately1.1365 when
  J=o(u). First reject N<u by ordinary packing. Singleton classes can
  still have exact outgoing-gap incompatibility even without multiplicity
  pressure. PUMA's subsequent D7/D8 text is outside this exact source review.
- LOP8's registered low-binary probe completed all12 cases: four specified
  rows, K=4,5,6. Code blob `cfa741d32b816d10f9fc66db3b105ecf5b558fbd`;
  [manifest and evidence](../2026-09-30-cr08-LOP8-23-files/run.md). Mod16
  permits a full lift; mod32/64 do not on these rows. Only R=2,4 survive
  the registered mod32 checks. These are finite outward-residue observations;
  raw JSONL is local, while code, complete summary and one exact projection
  example are tracked. No full-mass or integer-cycle conclusion comes from
  the sample.
- `/root/trace_experiment_design` supplied the analytic low-cell projection
  lemma and seven-cell mod32 derivation; LOP8 independently checked the
  poset, normalized weights, images and small-row cases. Separate reviewer
  `/root/ravn_outlook` independently derived and accepted the whole argument
  from OAC blob `e902eafcbb01d6e4861a2cf8c59838f7302c3947` and RR61
  blob `47bd38180766b862a7b1f0d4a4cf3b53dce99d71`, without using the probe.
  **RR62 restricts the conditional rich arm to R=2,4** with parent P1/q=14
  modulo16 or P2/q=6 modulo16. The full-row positive-strip small cases are
  covered. Proper/nonempty mass filters remain unproved; this is neither
  existence nor whole-row exclusion. A small inventory is justified by this
  new obstruction, not by the previously invalid surplus-one inference.
- Final source-to-result check accepted RR62 blob
  `e2bf13deaa2dd8d2abeec85ceda982d0925b8e1b`, index blob
  `40899dd59ff861431acb0e7d6b65823c77d527f0`, and L23-C7 compact at
  `54806d04b90b0eae91b6c2a9996fa30317759312`. Reviewer
  `/root/ravn_outlook` had no derivation role in this result.


## A34 — Ternary residual cases and LYNX certificate replay

- `/root/trace_experiment_design` accepts TIGR C24/C25 at blob
  `ea10020733d458cefb2f6115be269c3c113f8b5b`, with RR source
  `e2bf13deaa2dd8d2abeec85ceda982d0925b8e1b` and unchanged OAC source.
  The plus/minus return inventories independently force R=2,4. All five
  mod24 cases check, including exclusion when the only omitted return
  residue would be zero. The common root is a ternary unit, so its forbidden
  return class is nonzero. C25's six cross pairs and three balanced 2x2
  tests, and its required incomparabilities, are correct.
- The return-unit fact is explicit in RR-R58/R60 proofs; the cited RR-R59
  proof is not its source. Owner citation repair requested. Ternary return
  conditions apply to actual returns with one root residue; literal mass
  filters alone do not realize them. Seam-permitted comparability does not
  establish a realizing pair. These claims are reviewed but not separately
  promoted by this receipt.
- LOP8 independently replayed LYNX checker blob
  `17f74013d16d1af69eb9494f4d49cf4fac4ae654` and checked all23 mapped
  numeric/certificate fields against saved blob
  `a43c0a970e50ba711a0c9a93e4cdfbeb80e7e6fa`. The JSON schema and big-integer
  presentation differ, but the mathematics agrees. The (56,33) parent passes
  its recorded scalar/R29 context and fails all three forced literal masses
  by canonical last-edit ternary arithmetic. **OLD_PRIOR_SOURCE_REJECTION**
  is reproduced; C7 was never reached. No new search, general Arm-B exclusion
  or independently certified full-prior nonvacuity follows from this replay.

## A35 — Local abstraction pass: filters, slots and return defect

- Source cutoff `57334c49`; owned synthesis
  [LOP8/24](../2026-09-30-cr08-LOP8-24-work.md). RR, OAC, SDP, GES,
  PUMA and trajectory-survey source blobs are pinned in that contribution.
  No paid call, research computation, canonical promotion or animal dispatch.
- Independent complementary review: `/root/slot_abstraction` accepts A1–A3
  (filter/state identities, boundary path, exact-mass uniqueness, isotone
  family atoms and generated legal lattice); `/root/filter_abstraction`
  accepts A4 (per-residue slot quotas, sorted-cost minimum, threshold dual
  and exact coefficient-support specification). Each reviewed the other's
  contribution, not its own. Both checked A6 from the authoritative sources.
- Reviewed draft `965344175b2a876b5d1fcf2cbda46136aa36d3d3` accepted with
  explicit A3 total-family/RR62-branch and A6 full-itinerary-realization
  qualifications. Both applied at substantive draft
  `0b0f5d00975d282da34111236653b4f86c5f1e88`; remaining edits are links and
  review/status metadata. OAC-R5's integer threshold k>=D+1 is retained.
- These are exact reformulations, elementary optimization consequences and
  source synthesis, not new exclusion or demonstrated full-prior strictness.
  The generated filter lattice may expose additional jointly required legal
  combinations, but forcing neutrality remains open. Exact masses are unique
  per fixed parent; partial parent realizations still have unresolved freedom.
- Matched return bits impose a spacing on actual drift; bounded fully realized
  survival plus RR-R21's logarithmic matching threshold gives exact closure.
  Prefix survival alone does not. GES-R6's subunit formal drift can instead
  force itinerary departure. No probability of future cycling is inferred.
- A5 is accepted as scoped synthesis: a filter-response-to-original-orbit
  occupancy theorem is still missing, and the same cyclic obstruction cannot
  be charged independently at each phase. Maintainer preference is filter
  first after this local pass, retaining supporting arithmetic generalization.

## A36 — Final D8 continuation scope and strongest-prior map

- Preparation: [LOP8/25](../2026-09-30-cr08-LOP8-25-work.md), source cutoff
  `981a260e71946feffa03e192dd1703602f0e87a4`. Ten existing identities continue;
  filter-first constructive/adversarial work and the state-slot channel remain.
  Every task explicitly requires LOP8/24 A1–A3/A5, including the generated
  union/intersection lattice. Preparation invokes no animal chat or paid call.
- Complementary independent source review at draft
  `0d2cf8e52dfa9daa2f215d4f96cfe9cca6b7f35c`:
  `/root/slot_abstraction` accepts the filter-source additions and task scopes;
  `/root/filter_abstraction` accepts the slot/transfer-source additions and
  outcome/coverage discipline. Each independently checked the other's source
  contributions. No new research theorem or canonical promotion is claimed.
- The map now explicitly includes SDP boundary paths; RWZ truncated edges,
  rooting and exchange components; RR all-coordinate valuation and existing
  survivor/orbit inventory coupling; AOP product/class quotas; canonical RR24/25
  query controls and RR32's affine reuse limit. Existing source statements own
  their mathematics. The target-specific map is not an exhaustive repo index.
- Required precision applied: exact per-class/per-gap multiplicity capacities
  imply quota-cost bounds; class cardinalities alone do not. CBR-R26 is now
  explicit. RR32 has unbounded total sources but only two landing sources at
  its single failed slot; it does not refute bounded landing multiplicity or
  every actual-zero transfer. Corrections recorded at draft
  `a64af72a65074e321849ed17ab27e7721292da84`.
- Additional EIS-R27a difference-only information limit independently accepted
  by `/root/filter_abstraction` at draft
  `d3f007bf33f4bbfb61e132dc6ce99f002f7f9f5f`. It does not apply after retained
  words, residues or an absolute carry restore the discarded anchor.
- Source checks include canonical RR blob
  `e2bf13deaa2dd8d2abeec85ceda982d0925b8e1b`, RWZ blob
  `697a98dcd882bb78991d0fd5e1029f5b414854f8`, EIS blob
  `e1a5c59574be58ec8a1d261ba1de956274583805`, and AOP blob
  `d8a1200b0007c275d51050c2a9b7a5f9fa17ef94`; other exact-source baselines
  are inherited from A35 and the named source cutoff.
- No-go conclusions require a declared premise/observation class and witness
  level. Both RR56 arms, R2/R4, no-wrap/exposed cases and supplied-versus-forced
  distinctions remain explicit. Negative, dominated and unresolved outcomes
  have durable return paths. LOP8 closes out the final wave only after returns;
  no migration or automatic extra wave is authorized by this preparation.

## A37 — Actual finite integer constructions and their cycle boundary

- Owned [LOP8/26](../2026-09-30-cr08-LOP8-26-work.md), source cutoff
  `78044110`; construction launched after coordination at main `cd2b0799`.
  No canonical promotion or paid call. Exact bounded panel/run record and
  executable certificates are in the matching L26 files directory.
- Complementary semantic review: `/root/slot_abstraction` independently
  accepts C1's CRT/terminal-bit/ternary-shadow construction and C4's actual
  parent/child relative defect identity. `/root/filter_abstraction`, a
  contributor to C1/C4, independently accepts C2's open repair/product
  boundary and C3's two-copy state-ceiling obstruction at work blob
  `f07f12e10bf95ccbec691bf4f1599830a66d6c6b`. Contributor checks are not
  counted as sole independent review of their own claims.
- Scope is exact finite realization. Matching endpoint valuations gives the
  cycle-shaped repair sum; matching endpoint states is needed for the exact
  cycle product. Two nonclosing copies of one legal word exceed that word's
  genuine-cycle common state ceiling. This does not exclude repeated short
  blocks inside a longer proposed cycle.
- Saved-output/prose review by `/root/filter_abstraction` accepts work blob
  `a669c9e398572e2acfc0fd0059cbbb50c157610b` against raw-summary blob
  `7444e0afe1c082a24b400bbc0568fdc449e759d9` and certificate blob
  `cbe4447abef9f9ddf38b401b9c89dd9078c5b308`. The optional clarification
  that the target trace belongs to the word's rational periodic realization
  is applied. Table return gaps are first-block gaps, not whole-window gaps.
- Constructor static review by `/root/slot_abstraction` accepted the math;
  terminal distinctness, explicit product factor, loop progress and final
  deadline checks were added before execution. Constructor blob
  `2e79ec5f512c17952f13104d9ccd1284d6ed2e97` completed all nine trace cases
  and fixed controls in 9.344s. Every trace case passes its finite local bundle
  and fails the genuine cycle ceilings/product; none is a complete-prior zero.
- Independent verifier authored by `/root/slot_abstraction`, statically
  reviewed by `/root/filter_abstraction`, uses the defining weighted sum and
  observed outgoing valuations rather than importing constructor functions.
  Execution receipt is recorded in L26 run.md and the compact verification
  artifact; raw logs are local-only. Source theory remains owned by the
  canonical CBR/RR/AOP statements.

## A38 — D8 peer-review uptake and coordination cutoff

- [LOP8/27](../2026-09-30-cr08-LOP8-27-work.md) records the maintainer's
  requested interruption and task routing. Final intake cutoff `7770d42c`:
  all ten researchers report awaiting-resume; these are publication states.
  OTTR/PUMA have targeted follow-up reviews, not an automatic new wave.
- KITE7/07 blob `61a87d5434ae2e3c72ced02d403be4c992a914b4` independently
  accepts TIGR7/03 C1/C2/C4 at blob
  `38b4662d6c053a52d5925816db833b46847a2f58`, with the supplied RR62 R4
  family scope: the minus-generated neutral candidate would be 2D, while
  RR20.3 and the supplied plus child forbid any such legal filter. Minus-only
  forcing is closed; genuine mixed-sign/Collatz information remains needed.
  KITE also verifies the low-cell floor's R2 extension, without excluding R2.
- KITE accepts TIGR C3 and its own corrected D8-A only at their abstract
  relaxation scopes. The (17,10) atom model fails the actual low-cell floor.
  These are not exact common-parent or integer-cycle counterexamples.
- WOLF8/03 blob `540e2c27b0a62a79b82050074f1e3494e5723aae` corrects its
  initial fixed-parent ambiguity target and independently accepts FALC F5/F6;
  KITE supplies a separate acceptance of FALC8/03 blob
  `73d4f2721767f0a3e5685af7da8ca8af11631c4c`. F5 is an actual positive
  legal neutral-free full filter lattice omitting the full-zero premise;
  F6 is residual shifted-target covariance, not forced attainment.
- LYNX's later finite individual-source rejection is owner-reported and not
  independently replayed in this coordination check. PUMA/ORCA/RAVN/OTTR
  claims retain their own review status; the routing receipt is not blanket
  acceptance. Full prior comparison, R2/other RR56 arm and whole-row scope
  remain explicit closeout obligations.
