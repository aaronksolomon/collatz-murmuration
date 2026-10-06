# Signed Descent Noncoprime Empirical Results

Date: 2026-08-01

Status: active empirical-results layer

This file follows the empirical-results rules in
[`docs/research/results-file-standard.md`](../../../../results-file-standard.md).
It contains only bounded findings expected to constrain the noncoprime SDP
program. It is not a theorem source.

## SDN-E1. Reduced-Core Zeros Do Not Survive The Opening Full-Sheet Panel

**Status: Empirical — exhaustive on the stated finite domain.**

### Question And Definitions

For a positive noncoprime row, let $D_{\mathrm{red}}$ be the determinant of
the primitive row and $D$ the full determinant. For every normalized legal
bridge under a fixed height cap, the probe computes:

1. the $d$ flat reduced-residue sheet cores and their scalar sum;
2. the scalar core value modulo $D_{\mathrm{red}}$ at the primitive Knight
   unit;
3. the exact RT-R2 twisted-sheet character modulo $D$;
4. literal reduced-block repetition and the integral outer sheet boundary;
5. descent rank and maximum scalar-core coefficient; and
6. four exact implementation identities.

### Exact Domain

Every normalized legal bridge with $L_0=L_u=0$ and all displayed heights at
most the row cap was exhausted. No condition was imposed at the internal
reduced-clock seams $L_{ju_0}$:

| $(n,u)$ | $d$ | $(n_0,u_0)$ | Height cap | Legal bridges |
|---:|---:|---:|---:|---:|
| $(10,6)$ | 2 | $(5,3)$ | 3 | 23 |
| $(15,9)$ | 3 | $(5,3)$ | 3 | 352 |
| $(16,10)$ | 2 | $(8,5)$ | 3 | 499 |
| $(20,12)$ | 4 | $(5,3)$ | 3 | 5,623 |
| $(24,15)$ | 3 | $(8,5)$ | 2 | 17,838 |
| $(26,16)$ | 2 | $(13,8)$ | 2 | 48,339 |

The combined domain has $72{,}674$ bridges. There is no sampling and no
random seed.

### Method And Reproduction

Arithmetic is exact integer and modular arithmetic. Legal bridges stream from
a prefix generator and are not obtained by filtering all height words. Every
reduced-zero record is appended to JSONL as found. Metadata and the summary
are checkpointed every $1{,}000$ bridges, and progress is flushed to the log.

Tool:
[`tools/probe_sdn_sheet_core.py`](../../../../../../tools/probe_sdn_sheet_core.py)

Focused test:
[`tests/test_probe_sdn_sheet_core.py`](../../../../../../tests/test_probe_sdn_sheet_core.py)

Test command:

```bash
uv run pytest tests/test_probe_sdn_sheet_core.py -v
```

Detached reproduction command:

```bash
screen -dmS sdn-sheet-core-20260801 /bin/zsh \
  working_data/signed_descent_noncoprime/run_sheet_core_panel_20260801.zsh
```

Status command:

```bash
screen -ls
tail -n 40 working_data/signed_descent_noncoprime/sheet_core_panel_20260801.log
```

### Artifacts

- [summary](../../../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801_summary.md)
- [row counts](../../../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801_rows.csv)
- [reduced-zero records](../../../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801_reduced_zero.jsonl)
- [empty identity-failure stream](../../../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801_failures.jsonl)
- [metadata](../../../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801_metadata.json)
- [log](../../../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801.log)
- [launcher](../../../../../../working_data/signed_descent_noncoprime/run_sheet_core_panel_20260801.zsh)

### Finding

The exact counts are:

| $(n,u)$ | Reduced zero mod $D_{\mathrm{red}}$ | Full zero mod $D$ | Heterogeneous reduced zero |
|---:|---:|---:|---:|
| $(10,6)$ | 6 | 0 | 6 |
| $(15,9)$ | 64 | 0 | 64 |
| $(16,10)$ | 44 | 0 | 44 |
| $(20,12)$ | 1,152 | 0 | 1,152 |
| $(24,15)$ | 1,359 | 0 | 1,359 |
| $(26,16)$ | 40 | 0 | 40 |
| **Total** | **2,665** | **0** | **2,665** |

All four structural checks passed on all $72{,}674$ bridges. The largest
absolute coefficient in the scalar rank-$d$ core attained $d$ on every
displayed gcd class, so the proved coefficient range $[-d,d]$ is sharp on
this panel.

### Research Significance

Primitive-row cancellation is abundant even in this small exact domain, but
none of it survives the full sheet cofactor. This sharply supports the
proved architectural boundary: a scalar rank-$d$ core is a useful first gate,
not the noncoprime obstruction itself. Any high-rank argument that works only
modulo $D_{\mathrm{red}}$ must still control the sheet character or supply a
legal reduction that removes it.

### Boundary

Nothing is claimed beyond the six rows and their displayed height caps. The
absence of full-$D$ zeros is not an all-height or all-row theorem. Within each
displayed cap the panel does include arbitrary internal seam heights; it does
not impose the stronger endpoint-zero reduced-block condition
$L_{ju_0}=0$. A modular zero would still require the separate least-period
and cycle-facing interpretation appropriate to its row.
