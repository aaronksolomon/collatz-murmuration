# TRA Padding Transfer 01

Date: 2026-09-08. Status: preregistered before padded-fiber enumeration.
Authorization: user's intelligent continuation; TRA-05/C2P.

## Domain And Discriminator

Retain the numerator, incoming order, excursion count and complete sieve
of `TRA-dense-01`. For exactly $r=3,4,5,6$, put

```math
\widehat H_r^-=(101)^r1001100\,0^{2r-4},\quad
\widehat H_r^+=(011)^r0100101\,0^{2r-4},\quad
(N,U)=(5r+3,2r+3),\quad s=1.
```

Enumerate every length-$N$, weight-$U$ word with numerator congruent to
$\rho(\widehat H_r^-)$ modulo $3^{U+1}$. Record the complete upward cone
above $\widehat H_r^-$ and its minimum excursion arity, including minimizing
words outside $[\widehat H_r^-,\widehat H_r^+]$.

This is exactly the numerator fiber available in the physical two-root
canonical embedding $Q=1^{2r+1}0^4 1$ on
$(n,u,z)=(7r+9,4r+5,3r+4)$ before additional priors. Do not claim every
fiber word is canonical: canonicality is established for the endpoint pair.
The embedded observation's necessary state-window set is already empty by
its leading-one prefix. This run tests padding's effect on arithmetic escape
resistance, not a surviving-state or new row-exclusion claim.

Controls: unchanged endpoint numerators and difference $3^{U+1}$,
same thin interval of exactly two endpoints, endpoint cover arity $r+2$,
complete denominator residue and dyadic replay. The production sieve tests
all lifts in the standard numerator interval and applies both exact weight
and exact numerator equality; no sampled or truncated inverse generator.

## Forecast And Branches

The unpadded audit gave unique upward escape at ranks 1–12, stronger than
its low-escape expectation. The new, distinct near-worst transfer forecast
is that padding opens an escape of arity at most two in at least one tested
case. Do not score the already proved cover preservation or empty window
as predictions.

- Small escape: retain the full cone and shortest witness; C2PT asks for an
  explicit padding-enabled identity and exact threshold, not an ambient census.
- Minimum greater than two: retain the exhausted cone and attained minimum;
  C2T asks whether the lower bound is uniform in rank or padding length.
- All four retain exactly the old unique upward endpoint: exact finite
  transfer passes, with the same uniform classification debt and empty window.
- Empty cone/failed identity: preserve the first discrepancy, invalidate and
  repair; the known upper endpoint rules out genuine maximality.
- Cap: preserve all attempted lifts, accepted words and next numerator;
  unfinished minimum is an upper bound, not a proved obstruction.

Complete all four declared cases irrespective of early fast failure.

## Operation

New tool `tools/probe_tra_pad.py`, wrapper `tools/run_tra_pad.zsh`;
reuse pure sieve/order helpers without changing the completed dense probe.
Deterministic, no seed. Each case tests at most $\lceil2^{3r}/3\rceil$
numerator lifts; total at most 99842. Cap 120 seconds, 128 MiB output,
3 GiB RSS. Hash preregistration, tool and helpers before evaluation.
Exclusive prefix `TRA-pad-01` under `working_data/tractable-row-atlas/`.
Stream all attempted lifts, retained fiber words, full upward cones and
minimizers, cases/events/checkpoints at most 1.5 seconds apart.

Launch `screen -dmS tra-pad-01 /bin/zsh tools/run_tra_pad.zsh`.
Status `tail -n 3 working_data/tractable-row-atlas/TRA-pad-01.log`.
Append operational status to the shared `TRA-c01-01-summary.md`; consolidate
all three probes into one factual ledger entry for this continuation round.
