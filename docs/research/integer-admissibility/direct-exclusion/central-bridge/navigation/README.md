# IA Central Bridge

Status: retained source workspace and bounded Direction 05 low-height
testbed; not a standalone active architecture
Opened: 2026-07-19

This workspace develops and stress-tests the general bridge reduction joining
Knight-order boundary structure, repayment arithmetic, rooted Green loss, and
cycle-conditional orbit geometry.  The work ledger preserves chronological
decisions; the results file governs theorem status; complete external theory
returns are checkpointed separately so the ledger can remain compact.

## Documents

- [`central-bridge-results.md`](../results/central-bridge-results.md) — canonical exact
  results CBR-R1--CBR-R19 and finite certificates CBR-C1--CBR-C2.
- [`central-bridge-work-02.md`](../work/central-bridge-work-02.md) — retained
  append-only work ledger.
- [`central-bridge-work.md`](../work/central-bridge-work.md) — closed predecessor
  ledger through CBR-R19.
- [`central-bridge-emp-results.md`](../results/central-bridge-emp-results.md) — durable
  direction-shaping empirical findings.
- [`snapshots/README.md`](../snapshots/README.md) — dated full theory-return
  checkpoints and their audit status.
- [`../state-packets/ia-state-packet-06.md`](../../../state-packets/archive/packet-06/ia-state-packet-06.md)
  — current task-neutral IA handoff, including the canonical consolidation
  and the retained CBR negative and low-height interfaces.

Raw probe records, logs, metadata, and consolidated reports remain under
`working_data/central_bridge_falsification/`.  That historical path and the
now-canonical `CBR-*` labels are stable provenance; neither defines the broader
purpose of this workspace.

## Snapshot Policy

Preserve every substantial external theory return as a dated, lossless object
under `snapshots/` before reducing it into a work-ledger entry.  The ledger
should give only a compact summary, audit disposition, result locations, and
unpromoted-direction boundary.  A snapshot records what was received; it is
not proof or adopted strategy.  Repairs or syntheses, when needed, should be
separate files linked to the byte-exact original.
