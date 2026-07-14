# Rho Cascade

Shifted-$\rho$ dyadic affine cascade, Haar/Walsh recurrences, local-ladder
conjecture, and modular divisibility probes.

## Contents

- `rho-dyadic-affine-cascade.md` — compact overview: shifted coordinate
  $(2^{n+3}-\rho)/3^u$, exact two-branch affine recursion, mean-normalized
  martingale normalization $G_k$, and Haar/Walsh recurrences.
- `rho-fixed-row-cascade-analysis.md` — active row-conditioned analysis:
  exact product-tail comparison, fixed-row moment DP, near-critical row scans,
  and the high-frontier effective-diffuseness theorem target
  ($R\ge0.90 \Rightarrow E/m\ge0.80$).
- `rho-local-ladder-proof-work.md` — local-ladder proof search: oriented
  transfers, centered-walk slack, primitive-row proof, and remaining
  nonprimitive obstruction.  Treated as a working conjecture; proof closure
  deferred.
- `rho-local-ladder-coordinate-bridge-work.md` — condensed GPT-5.5
  refinement: one-bit rooted $F_i(g)=\rho_i(b(g))$ bridge, formal coordinates
  $X_i=F_i/D$, adjacent-root orbit recurrence, and the remaining zero-return
  chain positivity debt.
- `rho-local-ladder-plateau-cut-work.md` — active next-phase ledger for the
  plateau-realizable rooted cut system: corridor/defect coordinates,
  word-geometry equation, legal cut compression, and the $K$-polytope target.
- `rho-local-ladder-terminal-full-work.md` — focused continuation ledger for
  the terminal-full all-active long-orbit debt: baseline coordinates,
  primitive-root descent, and carry-corrected skew-period targets.
- `rho-local-ladder-results.md` — historical theorem-facing result file for
  established local-ladder lemmas, exact reductions, useful computational
  findings, falsified routes, and the proof chain through the first monodromy
  round.
- `rho-local-ladder-results-v2.md` — historical compact result map organized
  around terminal-full column-floor baselines, constant-slope $\tau$-block
  monodromy, cyclic Green kernels, and scalar forcing-ratio repayment.
- `rho-local-ladder-results-v3.md` — preferred standalone theorem-facing result
  file: full fixed-row context, compact proofs and derivations, all relevant
  historical RLL results, the constant-slope Green reduction, the common
  height kernel, exact height-repayment and orbit-density simplifications,
  explicit empirical/conjectural labels, IA context, open obligations, and a
  source crosswalk.
- `rho-ll-directions.md` — canonical current RLL direction synthesis:
  selector-duality certificates, separable positive kernels, canonical
  low-slack profiles, exact $\Gamma$ classification, legal/abstract empirical
  separation, and the precise interface with IA.
- `rho-local-ladder-theory-directions.md` — superseded historical direction
  snapshot from the pre-selector/Green phase.
- `rho-ll-work.md` — active append-only RLL work ledger after the monodromy
  review and exact R31–R33 simplifications.
- `rho-weighted-gluing-invariant-work.md` — historical work ledger for the
  weighted-gluing and first affine-monodromy round: canonical gluing
  signatures, near-extremizer tables, transport-saturation tests, and
  candidate weighted invariants.
- `rho-monodromy-work.md` — completed affine-monodromy-phase ledger:
  terminal-full column-floor baselines, $\tau$-block monodromy,
  center/displacement reduction, forcing-profile probes, and the first
  selector/Green audit.
- `rho-collatz-connection-directions.md` — bridge note from the $\rho$
  local-ladder rigidity picture to the larger Collatz cycle-exclusion subproblem,
  including floor loss, integer admissibility, contact rigidity, and
  cycle-like exceptional geometries.
- `local-ladder-plain-english.md` — non-technical summary of the local ladder
  conjecture: what $\rho$ is, why it matters, and what the conjecture says
  about fixed-row cyclic $\rho_{\min}$ geometry.
- `unified-ladder-slack-characterization.md` — envelope theorem (2026-06-10):
  global local-ladder order, finite-shell deficit templates near AB, and
  conditional slack bounds for the high-floor region.
- `rho-divisibility-tree-probe.md` — exact small-row placement test for
  $D\mid\rho$ and $\gcd(D,\rho)$ inside the fixed-row $\rho_{\min}$ ascent
  landscape.  Result: negative for direct ladder-to-integrality route.
- `rho-cf-spectrum-probe-survey.md` — probe series for the cascade
  characteristic function to modular density bridge.  Negative except the
  AP-singleton exact formula for $n=2u$ rows.
- `high-epoch-divisibility-probe-design.md` — design for row-scale testers at
  $n\approx10^4,10^7,10^{10}$, including `gmpy2` integer/float strategy,
  position-stream word representations, modular/fingerprint $\rho$ engines,
  and streaming output contracts.
- `rho-modular-cycle-obstruction.md` — 2026-06-08 review of DP probes around
  the cyclic numerator $\rho$ program: surviving probes, corrections, and
  small-row checks.
