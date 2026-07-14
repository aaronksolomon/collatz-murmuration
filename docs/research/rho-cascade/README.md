# Rho Cascade

Shifted-$\rho$ dyadic affine cascade, Haar/Walsh recurrences, and modular
divisibility probes.  The local-ladder conjecture and proof program has moved
to `../rho-local-ladder/`.

## Contents

- `rho-dyadic-affine-cascade.md` — compact overview: shifted coordinate
  $(2^{n+3}-\rho)/3^u$, exact two-branch affine recursion, mean-normalized
  martingale normalization $G_k$, and Haar/Walsh recurrences.
- `rho-fixed-row-cascade-analysis.md` — active row-conditioned analysis:
  exact product-tail comparison, fixed-row moment DP, near-critical row scans,
  and the high-frontier effective-diffuseness theorem target
  ($R\ge0.90 \Rightarrow E/m\ge0.80$).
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
- `ga-minus-gap-ordering.md` — ordering results for the $g_a^- $ gap in the
  fixed-row cascade context.
