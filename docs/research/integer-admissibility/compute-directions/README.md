# Integer-Admissibility Compute Directions

Status: active IA program convention

This folder contains cross-workspace computational program companions to the
active IA strategy. A compute direction explains why computation is useful,
which structural questions it must discriminate, how phases relate, what
witnesses and exact coordinates must be preserved, and how outcomes route
back to theory.

It is not any of the following:

- authorization to run a computation;
- a probe preregistration;
- an implementation design or run manifest;
- a compute return or interpretation artifact; or
- an empirical or theoretical result.

Every concrete run still receives a preregistration in the owning research
workspace, streams raw output to `working_data/`, maintains an operational
manifest, and receives one factual work-ledger entry when its round is
complete. Compute returns remain workspace-local and interpretation-neutral.

Use sequential files of the form `<epoch>-CDIR-NN.md`. A material change in a
compute program creates the next sequence number. The governing strategy
epoch decides whether a compute companion is active; this README is the stable
index.

## Active Companion

- [`IA13-CDIR-04.md`](./IA13-CDIR-04.md) — active exact boundary diagnostic:
  stored backward traces first, then stored arc-conditioned residuals;
  comparison is theory-gated and no phase is authorized by the companion.

## Frozen Sequence

- [`IA12-CDIR-03.md`](./IA12-CDIR-03.md) — completed row-scale transition
  diagnostics; its held-out trigger did not fire and RT-2 remained gated.
- [`IA12-CDIR-02.md`](./IA12-CDIR-02.md) — completed structural-coupling
  discriminants; its conditional-information, nonzero valuation, typed
  temporal-relaxation, and signed-lattice controls reached their stops.
- [`IA12-CDIR-01.md`](./IA12-CDIR-01.md) — completed cyclic multiscale hard-
  survivor atlas; Phases 01--04 completed and Phases 05--06 remained unrun at
  the legal-construction gate.

## Document Boundary

A compute direction should state:

1. the governing strategy and theorem boundary;
2. the structural question and falsification purpose;
3. exact objects and coordinate types to retain;
4. phase order and the dependency between phases;
5. required controls and non-extrapolation boundaries;
6. outcome-to-theory routing and stop conditions; and
7. the expected owner of each concrete preregistration.

Exact row panels, sample sizes, seeds, commands, resource ceilings, streaming
intervals, schemas, and launch sessions belong in preregistrations and run
manifests, not here.
