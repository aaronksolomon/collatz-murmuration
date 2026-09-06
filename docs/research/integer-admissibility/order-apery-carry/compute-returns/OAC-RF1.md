# OAC Two-Run Resultant Frontier 01 — Compute Return

Date: 2026-09-05

Status: complete directed-interval probe outcome

On

```math
(n,u,z)=(217976794617,137528045312,80448749305),
```

put

```math
X_\ell=\{1\}\cup[\ell,z-1]_{\mathbb Z},
\qquad
\mathcal R_u(X_\ell)
=2^z\operatorname{SqAv}_u(X_\ell)^{u/2}.
```

At $\ell=\lfloor z/2\rfloor=40224374652$, $512$-bit outward rounding
gives

```math
\log_2\!\left(\frac{\mathcal R_u(X_\ell)}D\right)
>2718129369.85320392015211776088.
```

Directed bisection required $36$ steps and certified the adjacent transition

```math
\log_2\!\left(\frac{\mathcal R_u(X_{58311678777})}D\right)
>0.0398672583975549980719651500630,
```

```math
\log_2\!\left(\frac{\mathcal R_u(X_{58311678778})}D\right)
<-0.099021630151284152243471649751.
```

The disposition is `RF1-X`. Monotonicity in $\ell$ makes these signs the
complete frontier for the declared family. A nonnegative margin means only
that the `TB-R8` upper bound does not exclude that pattern; it is not a
zero-fiber witness.

Full directed endpoints and scope are in
[`oac-rf1-20260905-certificate.json`](../../../../../working_data/oac-rf1-20260905-certificate.json)
and
[`oac-rf1-20260905-manifest.md`](../../../../../working_data/oac-rf1-20260905-manifest.md).
