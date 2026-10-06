# IA V2 Explainer — Corrective-Pass Checklist

Date opened: 2026-07-28

Status: core correction pass complete; deferred extensions and cleanup remain

This checklist governs the review-and-correction pass for
`ia-v2-explainer.md`. It supersedes `todo.md` as the active checklist for this
pass without altering that file; the older file remains historical primer and
drafting provenance. Do not copy its phase history into this checklist.

All required mathematical, prose, and active-figure tasks below are complete.
The unchecked lifted-cylinder item is an optional future visual extension; the
cleanup items remain approval-gated.

The intended reader is a professional colleague who is comfortable following
a technical argument but has a less extensive mathematical background. The
document should explain the research at that level without becoming a teaching
text.

## Review Inputs

- [x] Complete an independent RT audit against
  `resonant-transfer-results.md`, `theory-result-index.md`, and the active IA
  directions.
- [x] Incorporate the independent RE audit into the tasks below and record any
  additional exact source citations needed during implementation.
- [x] Incorporate the independent V2-manuscript and figure audits into the
  tasks below before marking mathematical or visual review complete.
- [x] Recheck the final task list against the current working tree so that
  concurrent draft changes are neither lost nor mistaken for corrective edits.

## Mathematical Corrections

### Resonant Extension

- [x] Audit every `RE-R*` theorem label, hypothesis, and status in Parts I and
  III against
  `docs/research/integer-admissibility/shared-research/resonant-extension/resonant-extension-results.md`;
  distinguish class-level equivalence from representative-level geometry.
- [x] Make the count and naming of the obstruction realizations consistent:
  do not alternate between “five faces” and six displayed realizations without
  explaining whether one is being grouped or omitted.
- [x] Preserve the exact positive-\(D\), coprime-row, legal-bridge, rooting,
  and lattice hypotheses wherever a Knight, Laurent, bridge-gauge, or
  admissibility statement uses them.
- [x] Distinguish the rank-\(u\) ambient ring
  \(\mathscr K_1=\mathbb Z[Y]/(Y^u-2)\) from the finite arithmetic
  quotient \(\mathscr K_{n,u}\cong\mathscr K_1/(2Y^z-3)\).
- [x] Remove any claim that coprimality makes
  \(\mathscr K_{n,u}\cong\mathbb Z/D\mathbb Z\) an integral domain; state the
  actual Bézout/evaluation role of coprimality.
- [x] Reverify the \((5,3)\) and \((8,5,3)\) worked examples against the
  source conventions for word orientation, root, bridge length, \(\rho\),
  \(\gamma\), lifted height, and the representative being evaluated.
- [x] Check every statement that a coordinate “is” another coordinate and
  replace it with the exact map, equality, congruence, quotient equality, or
  simultaneous-vanishing statement proved in the source.

### V2 Manuscript / Polynomial Realization

- [x] Audit all theorem and lemma numbers, statuses, and hypotheses against
  `docs/research/integer-admissibility/manuscript-v2/manuscript-draft.md` and
  the current manuscript proof-audit files.
- [x] Recheck the definitions of linear versus cyclic plateaux, the twisted
  wrap coefficient, support size, content, and the boundary-reconstruction
  formula; use one plateau convention consistently in prose and figures.
- [x] Verify that every displayed boundary polynomial and every coefficient
  vector in the worked examples follows the manuscript’s residue-order and
  exponent-order conventions.
- [x] Separate the integral factorization theorem from the positive orbit
  recovery theorem, retaining the exact conditions under which quotient
  coefficients are integral, positive, odd after rescaling, and fully
  supported.
- [x] State the exact finite or asymptotic scope of every gap-packing,
  complexity, zero-bridge, and singleton exclusion claim; do not present an
  imported analytic or computational input as an unrestricted internal
  theorem.
- [x] Reconcile the V2 status summary with the current proof-audit outcomes,
  including conditional imports and any theorem clauses whose scope is
  narrower than the surrounding prose.
- [x] Recheck all uses of \(K\), \(M\), \(B\), \(Q_L^\partial\),
  \(\mathcal V_L\), and \(\mathfrak r_{n,u}\) for collisions or silent changes
  of meaning between manuscript and canonical IA notation.

### Resonant Transfer

- [x] Replace the Part III domain/zero-divisor motivation with the correct
  statement: coprimality supplies the one-variable Bézout collapse, while
  \(\mathscr K_d\) and the quotient by \(h\) retain all temporal sheets on
  every positive-\(D\) row.
- [x] Correct the claim that a noncoprime orbit repeats one reduced block
  \(d\) times. Say that the mechanical skeleton has reduced period and that a
  legal full bridge decomposes into \(d\) reduced blocks which may differ;
  identical blocks are the proper-power case.
- [x] Distinguish integral coefficient sheets \(S^\sigma Y^r\) from Fourier
  characters \(S=\zeta\). State that \(S\) is a formal unit satisfying
  \(S^d=1\), not a primitive scalar root of unity.
- [x] State the character determinant correctly:
  \(\det_\zeta(m_h)=\pm(\mathsf U\zeta-\mathsf V)\). Explain that only the
  trivial character yields \(D_0\), while \(D_{\mathrm{cof}}\) is the product
  over all nontrivial characters and is a single character factor only for
  \(d=2\).
- [x] Add the augmentation–cofactor extension and its non-splitting warning:
  factorization \(D=D_0D_{\mathrm{cof}}\) does not give independent integral
  factors unless \(\gcd(D_0,d)=1\).
- [x] Retain the correct RT-R2 ring, basis, intertwiner, determinant, cyclic
  Smith form, quotient, and Bézout-gauge independence statements, with the
  positive-\(D\) scope visible.
- [x] Add the operational RT-R3 repayment criterion
  \(hU=V\iff WV\in D\mathscr K_d\), with \(U=WV/D\), rather than presenting
  only the cofactor identity \(hW=D\).
- [x] Explain the \(Y\)-boundary as a twisted position boundary: the wrap
  \(Y^{u_0}=2S^k\) both doubles and moves sheets.
- [x] Qualify the \(d=1\) identification: \((Y-1)V\) recovers the Part II
  boundary only for the dense bridge representative and as an equality in the
  quotient ring.
- [x] Add RT-R4’s compatible-boundary repayment equivalence and its actual
  primewise completeness statement: primes over \(D_0\) are detected by the
  \(Y\)-boundary and complementary primes by the \(S\)-boundary.
- [x] Attribute the exact legal block-difference and weighted defect-derivative
  interpretation of the \(S\)-boundary to RT-R8, retaining its concatenated
  endpoint-zero reduced-block scope.
- [x] Extend the formal exposition through RT-R5, because RT-R5 is the
  carry-completed legal representative connector needed to justify the
  claimed transverse link to Part II.
- [x] Replace claims that RT-R1–RT-R4 extend the whole polynomial machinery
  with the exact boundary: RT-R1–RT-R5 give a formal integral all-row
  connector, but signed boundaries do not independently preserve positivity,
  legality, support, or locality.
- [x] Add a compact current-frontier coda rather than full derivations of
  RT-R6–RT-R16. Group the acknowledged results as:
  augmentation/cofactor structure (RT-R6), sheet derivative and potential/work
  (RT-R8–RT-R9), legal lifted-cylinder seams and finite maps
  (RT-R12–RT-R14a), and the mechanical ceiling/fixed-lift consequences
  (RT-R16).
- [x] Mention RT-R7, RT-R10, RT-R11, and RT-R15 in the status map as companion
  pin, interval, finite-certificate, and peel results, preserving their exact
  proved, computer-assisted, conditional, and open boundaries; do not add
  tutorial derivations for them.
- [x] State the current noncoprime open problem precisely: exclude directed
  cycles of length at least two in the finitely many fixed-lift legal maps,
  rather than calling the entire noncoprime polynomial realization open.
- [x] Replace the global “gap after the plateau bound” conclusion with the
  active legal-positive transverse closure boundary from
  `ia-directions-05.md`.
- [x] Update the notation summary with the coprime scope of the old Knight
  unit, the twisted scalar pair \((\sigma,\gamma)\), and definitions of
  \(S,\mathsf U,\mathsf V,D_0,S_d,c,k,z_0\).
- [x] Replace the obsolete statement that canonical notation migration is
  unauthorized with the current relationship: the nine-family
  consolidation is complete, while later RT results remain authoritative in
  their source file until a later reconciliation.

## Figure Rebuilds And Legibility

- [x] Replace `fig11_multisheet_ring.png`; it currently treats \(S^0,S^1\) as
  character eigenvectors, asserts false scalar products \(hS^0=5\) and
  \(hS^1=-11\), and misstates the \(d=1\) quotient.
- [x] Consolidate the two duplicate \((6,2)\) sheet figures into one accurate
  integral-versus-character visual: show the action matrix on the integral
  basis \((1,S)\), then the character diagonalization with eigenvalues
  \(5,-11\), and explicitly label the non-unimodular change of basis.
- [x] Add a twisted-sheet grid or cylinder figure showing \(S\)-shifts,
  \(Y\)-steps, and the wrap \(Y^{u_0}=2S^k\); the figure must make clear that
  the two boundary directions are coupled.
- [x] Add a boundary-repayment commutative diagram showing multiplication by
  \(h\), the two boundary maps, compatibility/curl, and reconstruction. Use it
  to carry RT-R4 and RT-R5 rather than another table of prose.
- [ ] Deferred extension: add one advanced lifted-cylinder figure for the current frontier:
  reduced blocks with \((R_j,H_j)\), lifts \(k_j\), seam gluing, fixed-lift
  slabs, and the remaining directed-cycle question.
- [x] Rebuild `fig12_proof_roadmap.png` from the current dependency spine.
  Remove the false WU-R4-to-RT-R2 edge, include RT-R5, and group later RT
  results without drawing a dense edge for every theorem.
- [x] Retitle the roadmap as a selected dependency/interface map unless it
  genuinely includes every dependency claimed by “full.”
- [x] Remove crossing arrows, floating connectors, low-contrast subtitles, and
  text below the minimum readable size at the Markdown display width.
- [x] Check every figure against its generator source so that captions,
  symbols, colors, examples, theorem labels, and arithmetic agree exactly.
- [x] Ensure each figure demonstrates a mathematical transformation,
  dependency, or obstruction that is materially clearer visually; remove
  redundant word-box diagrams from the document body without deleting their
  files.
- [x] Preserve colorblind-safe redundancy through labels, line styles,
  markers, or direct annotations; do not encode distinctions by hue alone.

## Tone And Consolidation

- [x] Rewrite elementary “primer” passages as compact professional context:
  define only the concept needed for the next result and then return directly
  to the IA object.
- [x] Remove classroom phrasing, checkmark arithmetic, elementary exercise
  lists, and repeated “think of it as” analogies unless an analogy carries
  exact structural information.
- [x] Preserve the existing collegial voice, but address the reader as a peer
  who needs mathematical orientation rather than instruction.
- [x] Consolidate repeated explanations of quotient rings, repayment,
  splitting, sheets, and open problems so each idea has one authoritative
  explanation and later sections link back to it.
- [x] Keep the worked examples, but use each once as a continuous thread
  rather than restarting it in a primer, theorem statement, figure, and
  caption.
- [x] Give every section a short scope sentence distinguishing proved,
  computer-assisted proved, conditional, empirical, heuristic, and open
  content.
- [x] Use canonical notation consistently within a section and add an explicit
  translation when preserving source-local RE, manuscript, or RT notation.
- [x] Keep the main narrative selective: derive through RT-R5, summarize the
  RT-R6–RT-R16 frontier in one coda, and route full statements to the canonical
  sources.
- [x] Shorten figure captions to what the reader should notice; move proofs,
  caveats, and source scope into the surrounding prose.

## Validation

- [x] Perform a final line-by-line mathematical audit of every displayed
  equation, theorem label, status label, worked value, and implication against
  the cited authoritative source.
- [x] Verify that no implication silently crosses coprime/noncoprime,
  positive-\(D\)/unrestricted, legal/algebraic, class/representative, or
  signed/positive boundaries.
- [x] Reconcile the final status table and open-problem summary with
  `theory-result-index.md`, `resonant-transfer-results.md`, the manuscript
  proof audits, and `ia-directions-05.md`.
- [x] Regenerate every retained figure from `generate_figures.py` and confirm
  the script prints each saved path.
- [x] Inspect every retained figure at original resolution and at normal
  Markdown display width for clipping, overlap, contrast, symbol rendering,
  and legibility.
- [x] Verify every image link, document link, anchor, figure number, section
  number, and related-document path.
- [x] Check that the generated file set matches the images actually embedded
  in the explainer and that no caption points to a stale variant.
- [x] Run a prose pass for notation formatting under the repository math
  rules, including Greek symbols, multi-letter subscripts, min/max operators,
  and code-path formatting.
- [x] Review the final diff to confirm that unrelated dirty-worktree changes
  were preserved and that the corrective pass did not rewrite research source
  documents.
- [x] Obtain a final independent read for mathematical accuracy, professional
  tone, and figure comprehension before marking the pass complete.

## Deferred Cleanup Requiring Explicit Approval

- [ ] Inventory unused, duplicate, stale, or superseded figure assets and
  record which retained figure replaces each one.
- [ ] Defer deletion, renaming, or moving of generated-looking PNGs and other
  legacy assets until the user explicitly approves the exact file list.
- [ ] Defer rewriting or deleting `todo.md` and `outline.md`; they remain
  drafting provenance unless the user separately authorizes archival or
  replacement.
- [ ] Defer moving or consolidating the V1 explainer’s legacy asset directory
  until its references have been inventoried and the user approves the move.
- [ ] Keep PDFs untracked and do not create or retain a PDF deliverable without
  explicit user approval for that specific file.
