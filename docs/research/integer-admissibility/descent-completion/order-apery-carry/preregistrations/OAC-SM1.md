# OAC Support-Scale Severity Map 01 — Preregistration

Date: 2026-09-05

Status: authorized exact row probe; no ideal enumeration and no theorem claim

## Question

At the first scale supporting $934$ ambient bottom cells, which rows are
already covered by the exact exposure or generator-window inequalities, and
which rows retain an adverse signed margin?

For every analyzed row compute the exact ordered bottom spectrum, its prefix
sums

```math
\mu_{933},\qquad \mu_{934},
```

the exposure margin $\mu_{933}-D$, the actual cycle-quotient window, and,
when that window is nonempty, the generator-window margin.

## Exact Panel

The deterministic core contains, for every $935\le z\le950$, the first $24$
coprime values of $u$ descending from the largest $u$ with
$2^{u+z}-3^u>1$. This gives $384$ exact rows ranging from closest-to-critical
through deliberately adverse offsets.

A separate prime scout visits rows lexicographically by $(z,r)$, where
$935\le z\le1200$ and $0\le r<32$ is closest-positive coprime rank. It stops
after either three GMP prime-typed determinants or $4096$ candidates. Every
retained prime-typed row is added to the exact panel. Composite and
prime-typed labels remain separate from the full-$D$ inequalities.

The run stops at $600$ seconds or on the first arithmetic/model discrepancy.
It emits a heartbeat at most every $2$ seconds.

## Exact Arithmetic And Controls

- Generate the bottom spectrum from the proved $4/3$--$8/9$ recurrence and
  cross-check its endpoints against the closed formula.
- Cross-check the least-$934$ selection by full sort and bounded selection.
- Compute $\rho_{\mathrm{mech}}$ by an exact term recurrence and check its
  complement identity and divisibility by $4$.
- Construct the least quotient directly from all lower-bound and congruence
  conditions; classify an empty actual window before either structural
  inequality.
- Record GMP `composite`, `probable_prime`, and `definite_prime` statuses
  without treating probable primality as proof.

## Dispositions

- `SM1-N`: actual quotient window empty.
- `SM1-C`: nonempty window and strict generator-window exclusion.
- `SM1-E`: nonempty window, no generator-window exclusion, and
  $\mu_{933}\ge D$.
- `SM1-X`: nonempty window and neither inequality fires.
- `SM1-A`: arithmetic, ordering, quotient, or certificate audit failure.
- `SM1-U`: exact unresolved suffix at the wall ceiling.

Every row preserves its determinant, quotient bounds, exact margins,
lightest-$934$ labels, spectrum digest, cutoff weights, and primality status.

## Durable Artifacts

Prefix: `working_data/oac-sm1-20260905`.

Detached command:

```text
screen -dmS ia161-bs-c2 /bin/zsh working_data/run_oac_sm1_20260905.zsh
```

The run streams a row CSV, spectrum JSONL, prime-scout JSONL, event and
failure JSONL, atomic checkpoint, and operational manifest.
