# Space--Scale Rigidity Empirical Results

Date: 2026-08-10

Status: active reviewed empirical-result layer

This file follows the workspace empirical-results rules in the
[`Research Results File Standard`](../../../../results-file-standard.md). It records
finite computational findings only; no asymptotic or cycle-exclusion claim is
made.

## SSR-E1. Exact Small-Row Endpoint And Activity Census

**Status: Exact census on the displayed finite domain.**

**Result Statement.** For every coprime positive row

```math
0<z<u,
\qquad
D=2^{u+z}-3^u>1,
\qquad
u+z\le18,
```

all nonzero legal chains were enumerated and their canonical towers were
reconstructed exactly. Across the $13$ rows there were $5{,}840$ nonzero
chains, $14{,}640$ intermediate levels, and $13{,}496$ full-additive-order
intermediate classes, a proportion

```math
\frac{13{,}496}{14{,}640}=0.921857923497\ldots.
```

The chains occupied $5{,}789$ rowwise endpoint classes, with $51$ collision
pairs, maximum endpoint-fiber size $2$, no same-height endpoint collision,
and no terminal hit. For the preregistered unit-capacity boundary test, all
$5{,}840$ class, full-order, and residual signatures had negative deficit.
Carry activity had positive deficit on $5{,}572$ chains, zero deficit on
$101$, negative deficit on $167$, and maximum deficit $50$.

This statement is confined to the exact rows above. It does not assert
asymptotic near-injectivity, terminal nonattainment beyond the census, or a
universal carry obstruction.

### Definitions And Method

For the canonical residual-class walk $\kappa_h$, residuals
$\mathbf q^{[h]}$, carries $\mathbf s^{[h]}$, and superlevel-boundary event
set $\mathcal B$, the activity sets were

```math
\begin{aligned}
X_{\mathrm{class}}&=\{h:[\mathbf e^{[h]}]\ne0\},\\
X_{\mathrm{full}}&=\{h:\operatorname{ord}(\kappa_h)=D\},\\
X_{\mathrm{res}}&=\{h:\mathbf q^{[h]}\ne2\mathbf q^{[h-1]}\},\\
X_{\mathrm{carry}}&=\{(h,t):s_t^{[h]}\ne0\},
\end{aligned}
```

with deficit $\Delta_{\mathfrak A}=|X_{\mathfrak A}|-|\mathcal B|$.
Every accepted chain passed exact legality, source reconstruction,
cokernel-walk, residual-section, carry, terminal-equivalence, and coarea
checks.

### Extremal Cases

The first endpoint collision occurs on $(u,z,D)=(5,3,13)$ at class $12$:

```math
L=(0,0,1,1,1,0),
\qquad
L'=(0,0,1,1,2,0).
```

The maximum carry deficit occurs on $(u,z,D)=(11,7,84997)$ at

```math
L=(0,0,1,1,2,3,3,4,5,5,6,0),
```

where $H=6$, $|\mathcal B|=12$, $|X_{\mathrm{carry}}|=62$, and
$\Delta_{\mathrm{carry}}=50$; all six intermediate classes have additive
order $84997$.

### Reproduction And Raw Artifacts

- compact report:
  [`ssr-qf01-compute-return-2026-08-10.md`](../prompts/ssr-qf01-compute-return-2026-08-10.md)
- factual run summary:
  `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_summary.md`
- raw bridges and rows:
  `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_bridges.csv`,
  `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_rows.csv`
- witnesses, worst cases, checkpoint, and log: the files with prefix
  `working_data/space-scale-rigidity/ssr_qf01_n18_20260809`
- preregistration: [`ssr-qf01-preregistration.md`](../preregistrations/ssr-qf01-preregistration.md)
- implementation and focused tests: `tools/probe_ssr_quick_fail.py` and
  `tests/test_probe_ssr_quick_fail.py`
