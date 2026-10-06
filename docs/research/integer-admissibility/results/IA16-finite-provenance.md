# IA 16 Finite Compute Provenance

Date: 2026-09-04

Status: active provenance companion to
[`IA16-finite-report.md`](./IA16-finite-report.md)

## Source Map

| Label | Preregistration | Compute return | Operational manifest |
|---|---|---|---|
| `XRS-E1` | [XRS-CG0](../cross-row-structure/preregistrations/2026-09-03-XRS-cg0-01.md) | [XRS-CG0](../cross-row-structure/compute-returns/2026-09-03-XRS-cg0-01.md) | `working_data/cross-row-structure/IA14.6-cg0-01-summary.md` |
| `XRS-E2` | [XRS-PL1](../cross-row-structure/preregistrations/2026-09-03-XRS-pl1-01.md) | [XRS-PL1](../cross-row-structure/compute-returns/2026-09-03-XRS-pl1-01.md) | `working_data/cross-row-structure/IA15-pl1-01-summary.md` |
| `TFT-E1` | [TFT-RP0](../target-fiber-testing/preregistrations/2026-09-04-TFT-rp0-01.md), [TFT-0](../target-fiber-testing/preregistrations/2026-09-03-TFT-t0-01.md) | [TFT-RP0](../target-fiber-testing/compute-returns/2026-09-04-TFT-rp0-01.md), [TFT-0](../target-fiber-testing/compute-returns/2026-09-03-TFT-t0-01.md) | `working_data/target-fiber-testing/TFT-rp0-01-summary.md`, `TFT-t0-01-summary.md` |
| `TFT-E2` | [TFT-HL0](../target-fiber-testing/preregistrations/2026-09-04-TFT-hl0-01.md), [HL1D3](../target-fiber-testing/preregistrations/2026-09-04-TFT-hl1d3-01.md), [HL1S](../target-fiber-testing/preregistrations/2026-09-04-TFT-hl1s-01.md), [HL1P](../target-fiber-testing/preregistrations/2026-09-04-TFT-hl1p-01.md) | [TFT-HL0](../target-fiber-testing/compute-returns/2026-09-04-TFT-hl0-01.md), [HL1D3](../target-fiber-testing/compute-returns/2026-09-04-TFT-hl1d3-01.md), [HL1S](../target-fiber-testing/compute-returns/2026-09-04-TFT-hl1s-01.md), [HL1P](../target-fiber-testing/compute-returns/2026-09-04-TFT-hl1p-01.md) | `working_data/target-fiber-testing/TFT-hl0-01-summary.md`, `TFT-hl1d3-01-summary.md`, `TFT-hl1s-01-summary.md`, `TFT-hl1p-01-summary.md` |

Raw streams, logs, checkpoints, exact commands, arithmetic models, audit
counts, and SHA-256 values remain source-authoritative in the listed manifests
and returns.

## Implementations And Focused Tests

| Labels | Implementations | Tests |
|---|---|---|
| `XRS-E1` | `tools/probe_ia146_cg0.py` | `tests/test_probe_ia146_cg0.py` |
| `XRS-E2` | `tools/probe_ia15_pl1.py` | `tests/test_probe_ia15_pl1.py` |
| `TFT-E1` | `tools/probe_tft_root_phase.py`, `tools/probe_tft0.py` | `tests/test_probe_tft_root_phase.py`, `tests/test_probe_tft0.py` |
| `TFT-E2` | `tools/probe_tft_hole_landing.py`, `tools/probe_tft_hl_depth3.py`, `tools/probe_tft_hl_survival.py`, `tools/probe_tft_hl_pivot.py` | `tests/test_probe_tft_hole_landing.py`, `tests/test_probe_tft_hl_depth3.py`, `tests/test_probe_tft_hl_survival.py`, `tests/test_probe_tft_hl_pivot.py` |

## Report Identity

SHA-256:
`dab7e847c288001f79482311119d908aa1aa364901638dd4d05d76fbec5c3108`.
