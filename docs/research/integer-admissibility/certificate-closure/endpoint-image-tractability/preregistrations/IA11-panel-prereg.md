# IA-11 Small-Panel Synchronization Audit Preregistration

Date: 2026-08-17

Status: authorized exact finite audit; revised before launch to add a
normalization-correct `EIS-R2` dataset; no theorem or cycle claim

Governing direction:
[`IA Direction 11`](../directions/ia-directions-11.md#8-computation-gate-and-decision-rules)

## Exact Domains

### Primary generated `EIS-R2` domain

Generate every legal profile directly in gap-ideal coordinates on every
coprime positive row

```math
0<z<u,qquad \gcd(u,z)=1,qquad
D=2^{u+z}-3^u>1,qquad u+z\le23.
```

This is an exact set of $22$ rows and $216{,}245$ legal profiles including
the zero profile. Evaluate $E_D(I)$ directly; no SSR endpoint coordinate is
used to select collisions. On the subpanel $u+z\le18$, additionally verify
the complete numerical identity

```math
|\mathcal J_{u,z}|^2
=
\sum_{K\subseteq U}
2^{|\mathcal C(K,U)|}
```

by enumerating every comparable ideal interval. On the full panel, verify
the signed component relation for every actual flat-core collision and
record its circuit data.

The cutoff $23$ is fixed before launch. It expands the prior profile domain
by more than a factor of thirty while remaining a small exact enumeration;
the run does not stop when a desired collision type appears.

### Secondary legacy-coordinate domain

Separately use the reviewed `SSR-E1` bridge ledger
`working_data/space-scale-rigidity/ssr_qf01_n18_audit_20260811_bridges.csv`,
SHA-256
`92241e32ee56ce88b2bdff05c37e6af19413124406a22107253d0ae62ccc1dae`.
It contains all $5{,}840$ nonzero legal profiles on the thirteen coprime
positive rows

```math
0<z<u,qquad \gcd(u,z)=1,qquad
D=2^{u+z}-3^u>1,qquad u+z\le18.
```

The zero profile is omitted from this legacy input and has flat endpoint one, so it
cannot change a divisor hit for $M>1$, a nontrivial endpoint collision, or a
coverage face. Profiles retain the unique maximum-walk legal root; no other
rotations are added. There is no randomness or sampling.

## Coordinate Reconciliation

For the gap ideal $I(L)\subseteq P_{u,z}$ and inverse Knight unit $\alpha$,
compute

```math
E_D(I):=1+(\alpha-1)\sum_{g\in I}\alpha^g\pmod D.
```

The preliminary exact convention check on the fixed input found a row unit
$c_{u,z}$ satisfying

```math
\operatorname{SSRend}(L)
=c_{u,z}2^{H(L)-1}E_D(I(L))\pmod D
```

for every input profile. The audit must reverify this identity rowwise before
using either coordinate. Failure is an implementation or source-convention
error and stops the run.

## Primary Statistics

### A. Legacy and flat collision separation

First generate and classify every actual flat collision through $u+z\le23$.
For every pair, record meet $K$, join $U$, connected components of
$U\setminus K$, component cells, sizes, signs, endpoint weights, exponent
spans, induced minimal/maximal counts, nesting, and whether the relation is
minimal under deletion of components.

As a secondary convention audit, for every one of the existing SSR endpoint
collision pairs, record heights,
flat endpoints, meet $K$, join $U$, connected components of $U\setminus K$,
component cells, sizes, signs, endpoint weights, exponent spans, induced
minimal/maximal counts, nesting, and whether the signed component relation
actually vanishes.

Independently group the legacy profiles by $E_D$ to compare the old panel
with the new direct enumeration.

The competing finite-panel outcomes are:

1. the legacy pairs survive normalization and yield `EIS-R2` circuits; or
2. height normalization separates some or all legacy pairs, and the actual
   flat collision spectrum is different.

No stochastic null model is needed for this exact coordinate audit. A
connected versus disconnected and two-component versus higher-component
classification is reported without extrapolation beyond the panel.

### B. CRT coverage complexes

For every divisor $M>1$ of every displayed $D$, compute

```math
\operatorname{Hit}_{u,z}(M)
=\#\{L:E_D(I(L))=0\pmod M\}.
```

Factor $D=\prod_iq_i$ into full prime powers and compute every face and
minimal nonface of $\operatorname{CovCx}_{u,z}$. Classify a first obstruction
as marginal when a minimal nonface has one vertex and as correlational when
all its vertices are covered but their product is not.

`EIS-R4`--`EIS-R5` predict

```math
M\mid D,qquad1<M\le z
\Longrightarrow
\operatorname{Hit}_{u,z}(M)>0.
```

Any violation stops the run as a theorem/convention mismatch. Above that
range, marginal and correlational failure are competing exact outcomes; no
preference is imposed.

## Retention And Scope

The run retains all generated profile, interval-check, row, divisor, nonface,
profile-normalization, legacy-pair, and flat-collision records. A pattern on
either finite panel remains a probe outcome and supporting evidence unless
separately reviewed for empirical-result promotion. Absence of a full-$D$
hit is not promoted.

The probe must stream profiles and collision rows, checkpoint within each
input row, flush row summaries and divisor counts at row completion, emit
progress to the detached log, and refuse to overwrite existing outputs.

## Launch Record

- session: `ia11_sync_01`
- wrapper: `tools/run_ia11_endpoint_audit.zsh`
- output prefix:
  `working_data/endpoint-image-tractability/IA11-sync-01`
- generated-circuit prefix:
  `working_data/endpoint-image-tractability/EIS-circuits-01`
- status: `screen -ls | rg ia11_sync_01`

The exact command and log path are recorded by the wrapper and the generated
operational manifest.
