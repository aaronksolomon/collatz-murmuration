# OAC Bottom-Connector Probe 01 — Preregistration

Date: 2026-09-05

Status: authorized finite probe; no theorem claim

## Question

On the complete positive coprime panel below, does every legal ideal $I$ with

```math
|\operatorname{Min}(I)|\ge3,
\qquad
E(I):=S_+(I)-\min_{g\in\operatorname{Min}(I)}s_+(g)\ge D
```

have a proper bottom subset $X\subseteq\operatorname{Min}(I)$ satisfying

```math
0<S_+(X)<S_+(I),
\qquad
S_+(X)\equiv S_+(I)\pmod D?
```

This is an ambient legal-geometry implication. It assumes neither a zero
fiber nor the cycle-facing support floor.

## Exact Domain And Order

- All $(u,z)$ with $3\le u\le10$, $1\le z<u$, $\gcd(u,z)=1$, and
  $D=2^{u+z}-3^u>1$.
- Rows are ordered by $(n,u,z)$, where $n=u+z$.
- Within a row, bridges are ordered by ideal area, maximum height, and then
  lexicographic bridge tuple.
- The search stops after the first exact counterexample. If none occurs, the
  complete panel is reported.
- Wall ceiling: $300$ seconds. Heartbeat ceiling: $2$ seconds.

## Preflight Obligations

Before the predicate search, the run must check on every declared row:

1. bridge count against $\binom{n}{u}/n$;
2. bridge--gap inversion and bridge--ideal area;
3. temporal-cell mass against the independent gap-label formula;
4. boundary and poset definitions of $\operatorname{Min}(I)$;
5. mechanical numerator against the complement-mass identity;
6. full sort against bounded selection for every available bottom spectrum;
7. the actual quotient lower endpoint against its defining congruences.

Any mismatch is an invalid-model disposition and blocks interpretation.

## Dispositions

- `BC1-X`: first eligible $I$ without the prescribed subset. Preserve its
  bridge, exact ideal, bottom labels and masses, exposure, target residue, and
  the complete proper-subset table.
- `BC1-S`: every eligible ideal in the full panel has a witness. Preserve all
  counts and the sharpest witness margins; do not extrapolate.
- `BC1-N`: the full panel has no eligible ideal. Preserve the vacuity count.
- `BC1-U`: the wall ceiling leaves an exact unresolved suffix.
- `BC1-A`: a representation or certificate replay fails.

## Durable Artifacts

Prefix: `working_data/oac-bs-c1-20260905`.

- row CSV, eligible-ideal JSONL, event JSONL, failure JSONL;
- atomic checkpoint JSON;
- exact counterexample JSON when `BC1-X` fires; and
- one operational manifest cross-linking the command, log, domain, status,
  counters, and artifacts.

Detached command:

```text
screen -dmS ia161-bs-c1 /bin/zsh working_data/run_oac_bs_c1_20260905.zsh
```
