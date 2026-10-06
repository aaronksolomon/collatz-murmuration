# Shared legal-phase core — pilot 01

Date: 2026-09-11. Pure-theory selection; imported proved statements.
This is not a replacement for Packet 14. Source labels retain their original
meaning; displayed subsets below do not enlarge the source conclusions.

## Common domain and definitions

```math
n=u+z,\quad u,z\in\mathbb Z_{>0},\quad0<z<u,\quad
\gcd(u,z)=1,\quad D=2^n-3^u>1,\quad\Lambda_{n,u}=2^n/3^u,
```

```math
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad a_t=U_{t+1}-U_t,
\qquad
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\}.
```

```math
g_t(L)=a_t+L_t-L_{t+1},\quad j_t(L)=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\quad
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},
```

```math
x_L=\rho(w(L))/D,\quad m_{\mathrm{mech}}=\rho(w(0))/D,\quad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
```

$U_t,m_t$ are local mechanical coordinates. The canonical root is not
assumed to be an orbit minimum. $K<L$ means coordinatewise containment
with inequality somewhere. For a residue $a\in\{0,\ldots,D-1\}$,

```math
\operatorname{PhaseFib}_a=\{L\in\mathcal L_{u,z}:[\rho(w(L))]_D=a\},\qquad
\operatorname{MinPhase}_a=\{L\in\operatorname{PhaseFib}_a:
\nexists K<L,\ K\in\operatorname{PhaseFib}_a\}.
```

Here $[x]_D$ denotes least nonnegative residue; $a$ is distinct from $a_t$.
Put $\Gamma=\langle u,z\rangle$, $P_{u,z}=\mathbb Z_{>0}\setminus\Gamma$,
ordered by $x\preceq y\iff y-x\in\Gamma$. The legal ideal and masses are

```math
I(L)=\{[zt]_u+(h-1)u:1\le t<u,\ 1\le h\le L_t\},\quad
\omega_t=2^{m_t}3^{u-1-t},\quad
s_+([zt]_u+(h-1)u)=\omega_t2^{-h}/4,\quad
S_+(F)=\sum_{g\in F}s_+(g).
```

The masses are integers. An upper filter $F$ of $I$ contains every
$y\in I$ above any of its elements. Proper here means $F\subsetneq I$,
so a nonempty ideal remains. Define

```math
E(\varnothing)=0,\quad
E(I)=\max_{F\subsetneq I\text{ upper}}S_+(F) (I\ne\varnothing),\quad
\operatorname{NoWrap}(I)\iff E(I)<D.
```

```math
\sigma(L)=\#\{t\bmod u:L_t>0\},\quad H(L)=\max_tL_t,\quad
c_{\mathrm{supp}}(L)=\#\{\text{cyclic components of }\{t:L_t>0\}\}.
```

## Imported proved identities

Packet 14 MW14.19b and the common contexts of TRA-S98–S126:

```math
\rho\text{ is injective on }\mathcal L_{u,z},\quad
\rho(w(0))-\rho(w(L))=4S_+(I(L)),\quad
0<x_L\le m_{\mathrm{mech}},\quad 0\notin\mathcal Z_{u,z}.
```

For legal $K<L$,

```math
x_K-x_L=4S_+(I(L)\setminus I(K))/D>0.
\tag{TRA-MCC.3}
```

Let $G=[4^{-1}\rho(w(0))]_D$. OAC's rung identity gives
$0<G<D$ and, for every zero parent,

```math
S_+(I(L))=G+j(I(L))D,\qquad j(I(L))\in\mathbb Z_{\ge0}.
```

The odd-state operator is cyclic:

```math
(\mathsf A_L f)_t=2^{1+g_t(L)}f_{t+1}-3f_t,\qquad
X^{\mathrm{odd}}(L)=\mathsf A_L^{-1}\mathbf1.
```

Physical states start at $X_0^{\mathrm{ph}}=x_L$ and obey
$X_{j+1}^{\mathrm{ph}}=(3^{w_j}X_j^{\mathrm{ph}}+w_j)/2$;
$X_t^{\mathrm{odd}}=X_{j_t(L)}^{\mathrm{ph}}$.
TRA-S105 gives positive rational profiles, common reduced denominator
$D/\gcd(D,\rho(w(L)))$, distinct physical states and

```math
X_t^{\mathrm{odd}}(L)<2^{L_t+1}m_{\mathrm{mech}},\qquad
X_j^{\mathrm{ph}}(L)<3\cdot2^{H(L)}m_{\mathrm{mech}}+\tfrac12.
\tag{TRA-MCC.4}
```

At zero these states are positive integers. No prime assumption, basin
floor, signed transfer or noncoprime extension is included.

Sources: [phase-minimal context](../../tractable-row-atlas/results/tra-phase-minimal-results.md),
[cofactor/state theorem](../../tractable-row-atlas/results/tra-phase-rejection-results.md),
[MCC context](../../tractable-row-atlas/results/tra-mcc-results.md).
