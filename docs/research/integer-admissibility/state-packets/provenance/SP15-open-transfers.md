# SP15 inherited open-material transfers

Date: 2026-09-15. Construction provenance only; not a research queue or theory attachment.

The current [directions](../../directions/ia-directions-17.md) retain the named
research areas below. The formulas reproduce the exact baseline targets for
continuity; they neither replace the directions outcome tree nor assert closure,
demotion, or proof. Symbols and governing hypotheses are those in the frozen
[SP14](../current/ia-state-packet-14.md), including its section context.
The tagged-display refinements in the [collection crosswalk](SP15-claim-crosswalk.csv)
record these transfers. Prose-level completeness remains a review gate.

## MW14.BHC9

Direction destination: `C-OBS`. Status remains **open**.

```math
(L,K)\in\mathcal I
\Longrightarrow
\left(
\operatorname{EndRes}_D(L)=0
\iff
\operatorname{EndRes}_D(K)=0
\right),
\tag{MW14.BHC9}
```

## MW14.O0

Direction destination: `COVER; V-TRANSFER`. Status remains **open**.

```math
\boxed{
\forall(u,z)\text{ satisfying }(MW14.1),\quad
\mathcal Z_{u,z}=\varnothing.
}
\tag{MW14.O0}
```

## MW14.O1

Direction destination: `D-SOURCE; D-REFINE`. Status remains **open**.

```math
\forall L\in\mathcal Z_{u,z}\cap\Omega_{b,c},\quad
j(I(L))>0
\Longrightarrow
\exists L'\in\mathcal Z_{u,z}\cap\Omega_{b,c}:\quad
I(L')\subsetneq I(L),\quad
j(I(L'))<j(I(L)),\quad
K_{b,c}(L')\ne K_{b,c}(L).
\tag{MW14.O1}
```

## MW14.O2b

Direction destination: `D-SOURCE; H-REPAIR`. Status remains **open**.

```math
\operatorname{Rect}_{u,z}
\left(\operatorname{Car}^{\mathbb Q}_{w(L)}\right)
\in\operatorname{NeuFilt}(I(L))
\qquad
(L\in\mathcal Z_{u,z},\ j(I(L))>0).
\tag{MW14.O2b}
```

## MW14.O3b

Direction destination: `X-COMPAT; C-COVER`. Status remains **open**.

```math
\text{on the row (MW14.XRS25.0)},\quad
\forall L\in\mathcal L_{u,z},\quad
\left[
\forall\mathcal C\in\pi_0(\mathcal G_{\ell_0}^{\mathrm{mech}}),\
|\mathcal C\setminus\mathcal A_{\ell_0}^{\mathrm{tr}}(L)|\le1
\right]
\Longrightarrow
\mathscr X_{\mathrm{crit}}(L)=\varnothing.
\tag{MW14.O3b}
```

## MW14.O4

Direction destination: `C-COVER; C-POLICY`. Status remains **open**.

```math
2^b3^c>m_{\mathrm{mech}}(n,u),\quad
\forall q\in K_{b,c}(\Omega_{b,c}),\quad
\operatorname{Hard}_{b,c}(q)
\Longrightarrow
\operatorname{CompFib}_{b,c}(q)\cap\mathcal Z_{u,z}=\varnothing.
\tag{MW14.O4}
```

## MW14.O5

Direction destination: `D-SOURCE; D-REFINE`. Status remains **open**.

```math
\begin{aligned}
\mathrm{SZ}:\quad
|\mathcal Z_{u,z}|\ge1
&\Longrightarrow |\mathcal Z_{u,z}|\ge2,
\\
\mathrm{BC}:\quad
|\mathcal Z_{u,z}|\ge2
&\Longrightarrow
\exists W\ne V\in\operatorname{CanZero}_{u,z}(D):
I_V\subsetneq I_W.
\end{aligned}
\tag{MW14.O5}
```

## MW14.O6

Direction destination: `H-TYPE`. Status remains **open**.

```math
\forall L\in\mathcal Z^-_{u,z},\quad
w(L)\text{ primitive}
\Longrightarrow
\mathcal C^-(L)
\in\{\operatorname{Orb}_T(-1),\operatorname{Orb}_T(-5),
\operatorname{Orb}_T(-17)\}.
\tag{MW14.O6}
```

## MW14.O6a

Direction destination: `H-TYPE; V-TRANSFER`. Status remains **open**.

```math
\forall n,u\in\mathbb Z_{>0},\quad
u<n,\quad D:=2^n-3^u>1,\quad\gcd(n,u)>1
\Longrightarrow
\nexists w\in\{0,1\}^n:\quad
|w|_1=u,\quad w\text{ primitive},\quad D\mid\rho(w).
\tag{MW14.O6a}
```

## MW14.O7

Direction destination: `C-OBS`. Status remains **open**.

```math
\forall L\in\mathcal L_{u,z}\ \exists K\in\mathcal L_{u,z}:\quad
(L,K)\in\mathcal I,\quad
\operatorname{EndRes}_D(K)\ne0,
\quad
\left[
\operatorname{EndRes}_D(L)=0
\Longleftrightarrow
\operatorname{EndRes}_D(K)=0
\right].
\tag{MW14.O7}
```

## MW14.O8a

Direction destination: `X-ARITH`. Status remains **open**.

```math
\exists R\in\mathbb Z_{\ge0},\quad R\le\frac{D-1}{2},\quad
\forall L\in\mathcal L_{u,z}:\qquad
\operatorname{PairRes}_{w(L),0}(R)
<\binom n2-\overline P_{w(L),R}.
\tag{MW14.O8a}
```

## Mixed-status material retained as theory

SP14’s open-interface section also contained definitions and proved or necessary
identities. `MW14.O2`, `O3`, `O3a`, and `O8` remain in CC; `MW14.O2a`
remains in DC; `MW14.O5a` remains in DX. The OAC ER/MCC predicates and
their conditional theorem remain in DC with their original hypotheses.
No assertion that an open premise holds is introduced.
