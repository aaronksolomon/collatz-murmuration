# OAC High-Row Severity Gate 01 — Compute Return

Date: 2026-09-05

Status: complete directed-interval certificate

On

```math
(n,u,z)=(217976794617,137528045312,80448749305),
```

$512$-bit outward rounding gives

```math
1.2964849256630198185992141580\times10^{-12}
<\varepsilon_{n,u}
<1.2964849256630198185992141581\times10^{-12},
```

```math
8.9865487086219626068977559542\times10^{-13}
<2^{\varepsilon_{n,u}}-1
<8.9865487086219626068977559543\times10^{-13}.
```

For $X_{\mathrm{lo}}=2^{71}+3$,

```math
X_{\mathrm{lo}}(2^{\varepsilon_{n,u}}-1)
>2.1218888209135924848\times10^9>1,
```

so $X_{\mathrm{lo}}$ satisfies the mass lower bound, and the imported
mechanical lower bound gives

```math
m_{\mathrm{mech}}-X_{\mathrm{lo}}
>34436597417287077393149.
```

Also,

```math
\frac{4\mu_{934}}D
<\frac{934}{6}
\frac{2^{\varepsilon_{n,u}}}{2^{\varepsilon_{n,u}}-1}
<173221858261843.414,
```

and therefore

```math
\frac{\rho_{\mathrm{mech}}-X_{\mathrm{lo}}D-4\mu_{934}}D
>34436597244065219131305.58>0.
```

The exact disposition is `HG1-E`: the actual quotient window is nonempty,
ER holds, and the generator-window exclusion does not fire.

Full directed endpoints and scope are in
[`oac-hg1-20260905-certificate.json`](../../../../../working_data/oac-hg1-20260905-certificate.json)
and
[`oac-hg1-20260905-manifest.md`](../../../../../working_data/oac-hg1-20260905-manifest.md).
