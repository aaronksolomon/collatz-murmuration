# OAC Two-Run Resultant Frontier 01 — Preregistration

Date: 2026-09-05

Status: authorized directed-interval fast-failure probe

## Question

On the established row

```math
(n,u,z)=(217976794617,137528045312,80448749305),
```

test the `TB-R8` upper bound on the two-run minimal-layer family

```math
X_\ell=\{1\}\cup[\ell,z-1]_{\mathbb Z},
\qquad 3\le\ell\le z-1.
```

Here $c(X_\ell)=2$, $d_{X_\ell}=z$, and

```math
\operatorname{SqAv}_u(X_\ell)
=1+2^{-2/u}+2^{-4/u}+2^{-2\ell/u}+2^{-2z/u}.
```

## Adversarial Order

1. Test $\ell=\lfloor z/2\rfloor$ first.
2. If its certified logarithmic margin
   $\log_2(2^z\operatorname{SqAv}_u(X_\ell)^{u/2}/D)$ is positive, record
   the exact `RF1-X` non-firing witness.
3. Use monotonicity in $\ell$ and directed bisection to locate the last
   certified positive integer and first certified negative integer.
4. Stop on any interval overlap; do not assign its sign numerically.

The fixed row requires at most $40$ directed margin evaluations: the
half-row test, two endpoint checks, and at most $37$ bisection evaluations.
Exceeding that count is an `RF1-A` audit failure.

All evaluations use $512$-bit outward-rounded MPFR arithmetic and the exact
continued-fraction row. The probe does not assert that any $X_\ell$ lies in
the zero fiber.

## Dispositions

- `RF1-X`: the half-row pattern has resultant bound at least $D$; preserve
  the witness and transition boundary.
- `RF1-C`: the entire declared two-run family has upper bound below $D$.
- `RF1-U`: a required sign remains overlapped at the fixed precision.
- `RF1-A`: row, degree, run, monotonicity, or interval audit fails.

## Durable Artifacts

Prefix: `working_data/oac-rf1-20260905`.

```text
screen -dmS ia161-bs-c3 /bin/zsh working_data/run_oac_rf1_20260905.zsh
```

The run streams its bisection events, one-row CSV, atomic checkpoint,
certificate JSON, log, and operational manifest.
