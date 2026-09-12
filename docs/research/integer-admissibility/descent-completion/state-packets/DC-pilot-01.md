# Completion theory — pilot 01

Date: 2026-09-11. Pure-theory selection; imported proved unless noted.
Requires the complete [shared core 01](../../state-packets/pilots/IA-core-pilot-01.md)
dated 2026-09-11. No other packet is a required attachment for these statements.

## MCC equivalence and carry range — TRA-S120

Define the row assertion MCC by the first line:

```math
\begin{aligned}
\mathrm{MCC}
&\iff\forall L\in\mathcal Z_{u,z},\ E(I(L))\ge D
\Longrightarrow\exists K<L:\ K\in\mathcal Z_{u,z}\\
&\iff\operatorname{MinPhase}_0\subseteq\{L:E(I(L))<D\}\\
&\iff\forall L\in\mathcal Z_{u,z}\ \exists K\le L:
K\in\mathcal Z_{u,z},\ E(I(K))<D.
\tag{TRA-S120.1}
\end{aligned}
```

```math
\mathcal Z_{u,z}\cap\{L:E(I(L))<D\}=\varnothing
\Longrightarrow
(\mathrm{MCC}\iff\operatorname{MinPhase}_0=\varnothing
\iff\mathcal Z_{u,z}=\varnothing).
\tag{TRA-S120.2}
```

**Bound Result.** For $L\in\mathcal Z_{u,z}$,

```math
j(I(L))=\left\lfloor\frac{\lfloor m_{\mathrm{mech}}\rfloor-x_L}{4}\right\rfloor,
\quad K<L,\ K\in\mathcal Z_{u,z}
\Longrightarrow x_K=x_L+4m,\quad
1\le m\le j(I(L)),\quad S_+(I(L)\setminus I(K))=mD.
\tag{TRA-S120.3}
```

MCC itself is not proved. The integer range is necessary, not an attainment claim.

## Exact legal-source equivalence — RR-R2

```math
\operatorname{Desc}(L)=\{\mathbf k\in\mathbb Z^{u+1}:k_0=k_u=0,
\ 0\le k_t\le L_t,\ k_{t+1}-k_t\ge-g_t(L)\}.
```

For $\mathbf k\in\operatorname{Desc}(L)$, $K=L-\mathbf k$ is legal and

```math
[\rho(w(K))]_D=[\rho(w(L))]_D
\iff\mathsf A_L^{-1}(2^{\mathbf k}-\mathbf1)\in\mathbb Z^u.
\tag{RR-R2.2}
```

The vector uses $0\le t<u$; exponentiation is componentwise.
This equivalence does not assert a nonzero $\mathbf k$ exists.

## First crossing and fixed boundary — TRA-S121–S123

Let $L\in\mathcal Z_{u,z}$ and $F\subsetneq I(L)$ be an inclusion-minimal
upper filter with $S_+(F)>D$. Put $e=S_+(F)-D$,
$r_{\mathrm{cross}}=\#\operatorname{Min}_\Gamma F\ge2$, and
$I(K)=I(L)\setminus F$. Minimality is among filters reaching at least $D$.

**Bound Result.**

```math
x_K=x_L+4+4e/D,\quad0<4e/D<4/(r_{\mathrm{cross}}-1),\quad
\operatorname{Cof}_D(w(K)):=D/\gcd(D,\rho(w(K)))=D/\gcd(D,e)
>r_{\mathrm{cross}}-1.
\tag{TRA-S121.1}
```

With $u\ge5$, $1/2<z/u<2/3$,

```math
\nu_2(e)\in\{0,1,2\},\quad
\min\{j:\text{parities of }x_K\text{ and }x_L+4\text{ differ at }j\}
=2+\nu_2(e)\in\{2,3,4\}.
\tag{TRA-S122.1}
```

$\nu_2$ is dyadic valuation; parity on odd-denominator rationals is reduction
modulo two, iterated with the corresponding Collatz branch. Positions start at zero.

A corrected zero descendant sharing $K$'s first $p\ge2$ physical bits and
its exact suffix with $k_{\mathrm{tail}}\ge0$ odd departures necessarily has

```math
m\equiv1+D^{-1}e\pmod{2^{p-2}3^{k_{\mathrm{tail}}}},\quad
1\le m\le j(I(L)).
\tag{TRA-S123.1}
```

On the preceding strip also $m\ge2$ and $m\not\equiv1\pmod8$.
Congruences use the inverse of $D$ modulo the displayed modulus. Admission
does not imply a legal contained word with numerator $(x_L+4m)D$.

## All-phase minimal controls — selected TRA-S98

For $0\le c\le z-2$, $c\in\mathbb Z$, put

```math
\tau_c=\lceil(c+1)u/z\rceil,\quad b_c=\tau_c+c,\quad
L_t^{\mathrm{cap},c}=(U_t-c)_+\ (t<u),\quad L_u^{\mathrm{cap},c}=0,
\quad\operatorname{PrefDown}_c=\{L\in\mathcal L_{u,z}:L\le L^{\mathrm{cap},c}\}.
```

Here $(x)_+=\max(x,0)$. Then

```math
\operatorname{PrefDown}_c=\{L\in\mathcal L_{u,z}:L_t=0\ (t<\tau_c)\},
\quad2^{b_c}>m_{\mathrm{mech}}\Longrightarrow
\forall a:\quad
\operatorname{PrefDown}_c\cap\operatorname{PhaseFib}_a
\subseteq\operatorname{MinPhase}_a,\quad
\#(\operatorname{PrefDown}_c\cap\operatorname{PhaseFib}_a)\le1.
\tag{TRA-S98.2–3}
```

This is full minimality, not merely a bounded-move test. It is not a zero
counterexample; phase membership is not asserted.

Sources: [S120–S123](../../tractable-row-atlas/results/tra-mcc-results.md),
[S98](../../tractable-row-atlas/results/tra-phase-minimal-results.md),
[RR-R2](../../relative-response/results/relative-response-results.md).
