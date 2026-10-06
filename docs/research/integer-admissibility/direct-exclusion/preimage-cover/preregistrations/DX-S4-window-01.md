# DX-S4 bounded-memory window language 01

Date: 2026-09-12. Authorized continuation under
[S4](../planning/DX-small-lab-02.md); preregistered before launch.

Exact $(n,u,\ell)$ panel, in order:
$(13,8,6),(27,17,8),(27,17,10),(27,17,11),(100,63,12),
(149,94,14),(149,94,16),(149,94,20)$.

Count canonical legal words passing the DX-R4 **single-start** test on every
nonwrapping length-$\ell$ odd-start factor. No capacity, endpoint, full-prefix
root tracking or cyclic-seam test. States after $N$ bits retain total weight,
last $\ell-1$ bits, path multiplicity and one representative prefix. For a
completed window beginning at $j=N-\ell$, its temporal start is
$t=|w[0:N]|_1-|w[j:N]|_1$ and its height is $m_t-j$. Use the same strict
nonroot cap and root floor as S1. Canonical barrier/total-weight constraints
apply at every extension. Final accepted path count is a relaxation of the
cyclic survivor count, not a claim that its words have zero phase.

Controls: compare against independent exhaustive nonwrapping-factor evaluation
on the small complete legal domains; check root/cylinder lifting and accepted
representatives. An empty complete automaton is a finite certificate under its
specified predicates. Nonempty output exports seam/global compatibility debt;
resource limits export the exact weighted frontier. No fixed-length monotonic
claim, no sampled coverage estimate, no automatic memory increase.

Ceilings: 50000 states per layer, 2000000 transitions per pair, 600 seconds
overall. Stream accepted-state deltas at most every 1024 parent expansions,
completed layer checkpoints and depth summaries; three-second heartbeat.
Partial output retains unexpanded parent offsets and accepted child deltas.
Runner `tools/run_dx_window.zsh`, detached session `dx-s4`.
Outputs `working_data/direct_exclusion/DX-S4-01/`, sibling log; shared manifest
`notes/DX-small-summary.md`. Focused tests only. No empirical promotion.
