# Parent-only rejection theory — pilot 01

Date: 2026-09-11. Pure-theory selection; imported proved statements.
Requires the complete [shared core 01](../../../state-packets/pilots/IA-core-pilot-01.md)
dated 2026-09-11. No descent packet is required.

## Global clean-window packing — TRA-S124

**Bound Result.** For $1\le k<u$, $k\in\mathbb Z$,

```math
2^{\lfloor kn/u\rfloor}\ge2m_{\mathrm{mech}},\quad L\in\mathcal Z_{u,z}
\Longrightarrow
\sigma(L)+kc_{\mathrm{supp}}(L)\ge u-k-1,\quad
\sigma(L)\ge\operatorname{SuppFloor}_k:=\left\lceil\frac{u}{k+1}\right\rceil-1.
\tag{TRA-S124.1}
```

## Exposure, loss and no-wrap rejection — TRA-S125

**Bound Result.**

```math
L\in\mathcal L_{u,z},\ \sigma(L)\ge2
\Longrightarrow\frac{E(I(L))}{D}>
\frac{\sigma(L)-1}{48(\Lambda_{n,u}-1)},
\tag{TRA-S125.1}
```

```math
L\in\mathcal L_{u,z}\setminus\{0\}
\Longrightarrow m_{\mathrm{mech}}-x_L>
\frac{\sigma(L)}{12(\Lambda_{n,u}-1)}.
\tag{TRA-S125.2}
```

For $k$ satisfying S124's threshold,

```math
\operatorname{SuppFloor}_k-1\ge48(\Lambda_{n,u}-1)
\Longrightarrow\mathcal Z_{u,z}\cap\{L:E(I(L))<D\}=\varnothing,
\tag{TRA-S125.3}
```

```math
L\in\mathcal Z_{u,z}\Longrightarrow
j(I(L))\ge\left\lfloor\frac{\operatorname{SuppFloor}_k}
{48(\Lambda_{n,u}-1)}\right\rfloor.
\tag{TRA-S125.4}
```

## Height-one component rejection — TRA-S126

For a cyclic physical word $w$ of length $n$, define
$p_w^{\mathrm{cyc}}(\ell)=\#\{(w_j,\ldots,w_{j+\ell-1}):j\bmod n\}$.

**Bound Result.** For legal $L$, $H(L)=1$, $c=c_{\mathrm{supp}}(L)$,
and integer $1\le\ell<n$,

```math
p_{w(L)}^{\mathrm{cyc}}(\ell)\le\ell+1+c(2\ell-1),
\tag{TRA-S126.1}
```

```math
2^\ell\ge6m_{\mathrm{mech}}+\tfrac12,\quad
n>\ell+1+c(2\ell-1)\Longrightarrow L\notin\mathcal Z_{u,z},
\tag{TRA-S126.2}
```

```math
2^\ell\ge6m_{\mathrm{mech}}+\tfrac12,\quad L\in\mathcal Z_{u,z},\quad H(L)=1
\Longrightarrow c_{\mathrm{supp}}(L)\ge
\left\lceil\frac{n-\ell-1}{2\ell-1}\right\rceil.
\tag{TRA-S126.3}
```

These assertions need neither exposure nor phase-minimality. They do not
place every zero in the height-one class. No full-row exclusion follows
without covering the surviving classes.

Source and numbered proofs:
[TRA-S124–S126](../../../tractable-row-atlas/results/tra-mcc-results.md).
