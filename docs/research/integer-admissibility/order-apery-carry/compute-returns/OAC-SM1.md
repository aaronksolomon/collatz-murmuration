# OAC Support-Scale Severity Map 01 — Compute Return

Date: 2026-09-05

Status: complete exact finite probe outcome; no extrapolation

Let $\mathcal R$ be the $384$ core rows with $935\le z\le950$ and closest
coprime rank $0\le r<24$, together with the three GMP probable-prime rows
retained by the preregistered scout. For each row let

```math
U=\left\lfloor\frac{\rho_{\mathrm{mech}}}{D}\right\rfloor,
\qquad
X_{\mathrm{lo}}=X_{u,z}^{\mathrm{cyc,lo}},
\qquad
\Delta_{\mathrm{ER}}=\mu_{933}-D.
```

The exact panel values are

```math
|\mathcal R|=387,
\qquad
|\{R\in\mathcal R:U<X_{\mathrm{lo}}\}|=387,
```

```math
\max_{R\in\mathcal R}U=13827,
\qquad
X_{\mathrm{lo}}=2^{71}+3=2361183241434822606851
\quad(R\in\mathcal R),
```

and

```math
|\{R:\Delta_{\mathrm{ER}}\ge0\}|=373,
\qquad
|\{R:\Delta_{\mathrm{ER}}<0\}|=14.
```

The prime scout examined $1713$ rows and retained:

| $(n,u,z)$ | rank | GMP status | decimal $\varepsilon_{n,u}$ | $U$ | sign of $\Delta_{\mathrm{ER}}$ |
|---|---:|---|---:|---:|---:|
| $(2583,1628,955)$ | $3$ | probable prime | $2.6810488259577366$ | $210$ | $+$ |
| $(2624,1651,973)$ | $10$ | probable prime | $7.2269113093711444$ | $79$ | $+$ |
| $(2637,1649,988)$ | $16$ | probable prime | $23.396836310813457$ | $24$ | $-$ |

Exact row values and spectrum certificates are in
[`oac-sm1-20260905-rows.csv`](../../../../../working_data/oac-sm1-20260905-rows.csv)
and
[`oac-sm1-20260905-spectra.jsonl`](../../../../../working_data/oac-sm1-20260905-spectra.jsonl).
The exact domain, command, status, and remaining artifacts are in
[`oac-sm1-20260905-manifest.md`](../../../../../working_data/oac-sm1-20260905-manifest.md).
