# SZA Penultimate Connector Failure — Proof Audit

Date: 2026-08-09

Status: complete; corrected exact claims promoted as `SZA-R17`--`SZA-R19`

Source snapshot:
[`penultimate-connector-failure-theory-return-2026-08-09.txt`](./snapshots/penultimate-connector-failure-theory-return-2026-08-09.txt)

## 1. Audit Boundary

The return answers the coordinate-typing task for the proposed penultimate
all-window connector. The audit checks it against `APS-R11`, `APS-R13`,
`APS-R18`, `APS-R23`, `CTF-R2`, and `SZA-R15`--`SZA-R16`.

Let $L$ be a hypothetical positive integral legal bridge of height $H$, let

```math
K_t:=\min\{L_t,H-1\},
\qquad
e_t:=\mathbf1_{\{L_t=H\}},
```

and use $\mathsf A$ for the phase transfer matrix. Put

```math
\mathbf v:=\mathbf v(K),
\quad
\mathbf q:=\mathbf q^{\mathrm{snap}}(K)
=\mathbf q^{\mathrm{par}}(\mathbf e),
\quad
\mathbf c^{\mathrm{col}}:=\mathbf e+2\mathbf q,
\quad
\mathbf s:=\mathsf A^{-1}\mathbf c^{\mathrm{col}}.
```

## 2. Claim Audit

| Received claim | Status | Audit disposition |
|---|---|---|
| $\mathbf s=-\mathbf e-2\mathbf k$ and $\mathbf y=2\mathbf m-\mathbf s$, $\mathbf y'=\mathbf m+\mathbf k$ | **Proved** | Promoted in `SZA-R17.1`--`R17.2`. |
| A canonical clipped-parent entrance is an $L_t=H-1$ phase | **Index repaired** | At the CTF entrance index $t_i$, $K_{t_i}=L_{t_i}=H-2$; the entered top coordinate is $t_i+1$. In particular $e_{t_i}=0$, so the parity conclusion survives. |
| The collision carry cannot be the canonical parent CTF amplitude | **Proved after index repair** | Promoted in `SZA-R17.3`. The carry is even at every clipped-parent entrance, whereas an integral CTF entrance amplitude is positive odd. |
| The arc defect is $\Theta_{I_i}(\mathbf c^{\mathrm{col}}-\mathbf v(K))$ | **Source repaired** | The canonical CTF arc source is $\mathbf q^{\mathrm{peel}}(K)$, not the dense source $\mathbf v(K)$. The correct defect is $\Theta_{I_i}(\mathbf c^{\mathrm{col}}-\mathbf q^{\mathrm{peel}}(K))$. |
| No collision-state entrance vector satisfies all canonical parent windows for rank $r\ge3$ | **Proved after source repair** | The corrected defect remains odd, while the adjacent maximal-window gcd is even. Promoted in `SZA-R17.4`--`R17.6`. |
| A maximal collision-state zero component is locally neutral | **Refuted** | APS-R13 boundary values force every such component to carry a nonzero seam. Promoted in `SZA-R17.7`--`R17.8`. No closed correction or height descent follows locally. |
| Collision algebra and positivity alone force a parent-window class | **Refuted exactly** | The transfer-only family varies the rooted defect through every residue modulo any fixed window modulus. Promoted in `SZA-R19`. No legal bridge-source realization is claimed. |
| Old-top coarse-root connector | **Open conditional proposal** | It is a different, noncanonical circuit and is not implied by APS collision positivity. Its proposed valuation law and boundary pins are not promoted. |
| Carry--valuation terminal system | **Proved exact equivalence** | Promoted in `SZA-R18`, under the legal parent-depth hypotheses of `APS-R23`. |

## 3. Carry Identities

Define

```math
b_t:=e_t-2^{a_t}e_{t+1},
\qquad
\mathbf k:=\operatorname{nint}(\mathsf A^{-1}\mathbf b).
```

`APS-R11.4` gives

```math
\mathbf q=\mathbf b-\mathsf A\mathbf k,
\qquad
\mathsf A\mathbf e=-\mathbf e-2\mathbf b.
```

Therefore

```math
\mathbf c^{\mathrm{col}}
=\mathbf e+2\mathbf q
=-\mathsf A(\mathbf e+2\mathbf k),
```

so injectivity of $\mathsf A$ gives

```math
\mathbf s=-\mathbf e-2\mathbf k.
```

If $\mathbf m=\mathbf m^{\mathrm{snap}}(K)$ and $\mathbf y$ is the terminal
repayment of $L$, then `APS-R11` gives
$\mathbf s=2\mathbf m-\mathbf y$. Hence, for
$\mathbf y':=(\mathbf y-\mathbf e)/2$,

```math
\mathbf y=2\mathbf m-\mathbf s,
\qquad
\mathbf y'=\mathbf m+\mathbf k.
```

Thus $\mathbf s$ is the bounded parity carry relating the actual
parent-scale shadow $\mathbf m$ and terminal state $\mathbf y$; it is not an
identified parent state.

## 4. Corrected Canonical-Entrance Obstruction

The top height of $K$ is $H-1$. If $t_i$ is a CTF top entrance of $K$, the
one-step entrance convention gives

```math
K_{t_i}=H-2,
\qquad
K_{t_i+1}=H-1.
```

Clipping changes only height-$H$ coordinates, so
$L_{t_i}=H-2$ and $e_{t_i}=0$. Consequently

```math
s_{t_i}\equiv e_{t_i}\equiv0\pmod2.
```

An integral CTF entrance amplitude is the odd part of a depth-one state and
is positive odd. Therefore $s_{t_i}$ cannot be that amplitude.

For the stronger window statement, let $I_i=[t_i,t_{i+1})$ be the canonical
top-return arcs of $K$, with

```math
A_i=2^{p_i},
\qquad
B_i=3^{d_i},
\qquad
c_i^-:=\Theta_{I_i}(\mathbf q^{\mathrm{peel}}(K)).
```

Set $z_i:=s_{t_i}$. Phase contraction gives

```math
A_i z_{i+1}-B_i z_i
=\Theta_{I_i}(\mathbf c^{\mathrm{col}}),
```

so the correct arc defect is

```math
\Delta_i
:=A_i z_{i+1}-B_i z_i-c_i^-
=\Theta_{I_i}
(\mathbf c^{\mathrm{col}}-\mathbf q^{\mathrm{peel}}(K)).
```

At $t_i$, $c_{t_i}^{\mathrm{col}}$ is even and CTF-R2 gives
$q_{t_i}^{\mathrm{peel}}=-1$. The first block-character coefficient is odd,
while every later coefficient contains a positive power of two. Hence
$\Delta_i$ is odd.

If every $z_i$ satisfied every proper two-sided window, `SZA-R15.4` would
give

```math
M_i
=2^{n-p_{i-2}-p_{i-1}}3^{u-d_i-d_{i+1}}
\mid Dz_i-Q_i.
```

Using $A_iQ_{i+1}-B_iQ_i=Dc_i^-$ shows

```math
G_i:=\gcd(A_iM_{i+1},B_iM_i)
=2^{n-p_{i-2}-p_{i-1}}
3^{u-d_{i+1}-d_{i+2}}
\mid\Delta_i,
```

because $\gcd(D,G_i)=1$. For rank at least three, the dyadic exponent in
$G_i$ is the positive sum on the remaining arcs, so $G_i$ is even. This
contradicts the oddness of $\Delta_i$.

## 5. Zero-Component Boundary

Let a maximal zero run of $\mathbf s$ lie between positive boundary states
$s_p,s_q$. `APS-R13` gives $s_p,s_q\in\{1,2\}$. If its contracted source
were zero, homogeneous transfer would give

```math
2^{N_I}s_q=3^{|I|}s_p,
\qquad |I|\ge1.
```

Since $3^{|I|}\mid s_q$, this is impossible. Every collision zero component
therefore carries a nonzero seam. APS-R13 alone supplies neither a closed
correction nor a legal height descent.

## 6. Exact Terminal Normal Form

Let $r_t:=H-L_t$, $e_t=\mathbf1_{\{r_t=0\}}$, and
$d_t:=(r_t-1)_+$. `APS-R23` gives $\mathbf v(K)=2^{\mathbf d}$ and
$\mathbf v(L)=2^{\mathbf r}=2\mathbf v(K)-\mathbf e$. By `APS-R18`, exact
terminal collision is equivalent to

```math
\mathsf A\mathbf m
=2^{\mathbf d}+\mathbf q^{\mathrm{par}}(\mathbf e).
```

With $\mathbf s(\mathbf e)=\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e)$,
put $\mathbf y=2\mathbf m-\mathbf s(\mathbf e)$. Then

```math
\mathsf A\mathbf y
=2(2^{\mathbf d}+\mathbf q^{\mathrm{par}})
-(\mathbf e+2\mathbf q^{\mathrm{par}})
=2^{\mathbf r}.
```

`APS-R8.7` supplies the remaining terminal condition exactly:
$\mathbf y\in2^{\mathbf r}(2\mathbb Z+1)^u_{>0}$. For $r_t\ge1$, this is
equivalent to

```math
m_t\equiv\frac{s_t(\mathbf e)}2+2^{r_t-1}\pmod{2^{r_t}}.
```

## 7. Promotion Decision

The corrected carry identities, canonical-parent parity/window obstruction,
zero-component nonneutrality, exact terminal normal form, and transfer-only
nonimplication family are promoted as `SZA-R17`--`SZA-R19`. The old-top
coarse-root resonance remains an unproved alternative hypothesis. Because
the direct `SZA Directions 02` architecture depended on the disproved
canonical connector, it is superseded by the narrower `SZA Directions 03`
epoch. No broader IA reconciliation is performed.
