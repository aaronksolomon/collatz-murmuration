# Coupled Seam/Adjacency Compute Return

Date: 2026-08-08

Status: exact finite outcome addendum for theory handoff

Use with
[`unit-seam-compute-return-corrected-2026-08-07.md`](./unit-seam-compute-return-corrected-2026-08-07.md).
No repository access or prior chat is assumed.

## Computed

- For every stored coupled lift,
  $\Delta\mathbf q=\mathbf q^{\mathrm{snap}}(K)-\mathbf q^{\mathrm{par}}(\mathbf e^J)$;
  on the canonical longest zero corridor $I=[p,q)$, computed
  $h_I=C_p/2^{N_I}$ and
  $\operatorname{ord}[\Delta\mathbf q]=D/\gcd(D,h_I)$ exactly.
- On stored parent graphs, exhausted edges $L'=L+\mathbf1_t$ and computed
  $\Delta\mathbf q(L')-\Delta\mathbf q(L)$; separately split one prescribed
  $(29,17)$ seam by fixed child height.

## Exact Statistics

- Seam spectrum: `1,126,477` legal inverse-top lifts; `7` rows through
  $u=17$; `42` unit-charge lifts; `42` distinct canonical active seam words.

| $(u,z)$ | lifts | $|h_I|=1$ | full order | $\min|h_I|$ |
|---|---:|---:|---:|---:|
| $(5,3)$ | 6 | 2 | 6 | 1 |
| $(8,5)$ | 98 | 1 | 83 | 1 |
| $(11,7)$ | 1,767 | 3 | 1,605 | 1 |
| $(13,8)$ | 9,689 | 5 | 9,689 | 1 |
| $(14,9)$ | 35,529 | 2 | 35,074 | 1 |
| $(17,10)$ | 312,454 | 29 | 247,674 | 1 |
| $(17,11)$ | 766,934 | 0 | 765,117 | 7 |

- One-cell adjacency through $u=14$: `47,089` vertices; `215,110` edges;
  jump-support ranges by row:
  $(5,3):0$--$5$, $(8,5):4$--$8$, $(11,7):2$--$11$,
  $(13,8):2$--$13$, $(14,9):1$--$14$.
- At $(14,9)$: median jump support `12/14`; `42,483/167,952`
  edges have full support. At $(13,8)$: median `12/13`; `4/40,691`
  edges have support at most `4`.
- $(29,17)$, $+\operatorname{Rot}^0\boldsymbol\delta^\star$, fixed child
  heights $0\le h\le17$, two-second SMT limit per height:
  exact `UNSAT` at $h\in\{0,14,15,16,17\}$; `UNKNOWN` at $1\le h\le13$;
  no `SAT`. Other signed rotations untested.
- Generic coupled SMT calibration on the known $(17,10)$ lift/template at
  child height `1`: `UNKNOWN` after `10` seconds; the independently exact
  certificate remains unchanged.

## Selected Cases

- $(17,10)$ lift `59469`:
  $\Delta\mathbf q=\operatorname{Rot}^{10}\boldsymbol\delta^\star$,
  support `4`, active span `5`, $\lVert\Delta\mathbf q\rVert_\infty=2$,
  $h_I=1$, order $D$.
- $(17,11)$ lift `5042`: support `9`, active span `11`, norm `3`, $h_I=7$,
  order $D$; canonical active word
  $(-1,0,2,-1,0,-2,1,2,-3,-2,2)$. Lift `732138` also has $h_I=7$.
- Adjacency: $(5,3)$ lifts `5`--`6` differ by one parent cell and have
  identical $\Delta\mathbf q$; $(14,9)$ lifts `8052`--`15281` differ at phase
  `3` and their mismatch jump is the phase-`3` unit vector.

## Artifacts / Boundary

- Reviewed report and exact artifact links:
  [`aps_coupled_strategy_probe_summary.md`](../../../../../working_data/adversarial_pseudocycle/aps_coupled_strategy_probe_summary.md).
- Canonical finite findings:
  [`adversarial-pseudocycle-emp-results.md`](../adversarial-pseudocycle-emp-results.md),
  `APS-E1`--`APS-E2`.
- Focused validation: `29` tests passed; exact integer arithmetic throughout;
  SMT `UNKNOWN` is inconclusive.
- No claim beyond the stated finite rows, no unbounded seam family, no
  primitive zero-subsum reduction, and no complete $(29,17)$ disposition.

Please assess the exact mathematical consequences and candidate theorem
interfaces without treating any `UNKNOWN` or finite absence as `UNSAT` or an
all-row statement.
