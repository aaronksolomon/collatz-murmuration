# Adversarial Pseudocycle Results

Date: 2026-08-08

Status: active standalone results layer; no positive-cycle exclusion,
nonrejoining theorem, or analytic-nonviability theorem claimed

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. It promotes the verified nearest-lattice and top-peel deductions from
the theory returns preserved in [`snapshots/`](../snapshots). Chronology,
strategic assessment, and rejected overstatements remain in the
[`work ledger`](../work/adversarial-pseudocycle-work.md); the claim-by-claim checks
and notation repairs are in the initial
[`proof audit`](../archive/audits/adversarial-pseudocycle-proof-audit-2026-08-05.md), the
[`probe-reading audit`](../archive/audits/probe-adversarial-reading-proof-audit-2026-08-05.md),
the
[`dense/tomography audit`](../archive/audits/dense-residual-and-tomography-proof-audit-2026-08-05.md),
and the
[`phase-gap/tower/quantizer audit`](../archive/audits/phase-gap-residual-tower-quantizer-proof-audit-2026-08-06.md).
The unit-seam deductions are audited in the
[`analytic bottleneck/unit-seam audit`](../archive/audits/analytic-bottleneck-unit-seam-proof-audit-2026-08-07.md),
with the final maximal-torsion verification preserved in Entry 18 of the work
ledger and its immutable source snapshot. The corrected parent-depth and
general seam-order deductions are checked in the
[`corrected adversarial assessment audit`](../archive/audits/corrected-adversarial-assessment-proof-audit-2026-08-08.md).

## Common Result Context

Fix a positive binary-clock row

```math
n>u>0,
\qquad
z:=n-u,
\qquad
0<z<u,
\qquad
D:=2^n-3^u>1.
```

Put

```math
\varepsilon_{n,u}:=n-u\log_2 3>0.
```

Temporal indices lie in $\mathbb Z/u\mathbb Z$. Put

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
a_t:=U_{t+1}-U_t\in\{0,1\}.
```

Let $L=(L_t)_t$ be a maximum-rooted legal bridge of height
$H:=\operatorname{ht}(L)$:

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
g_t:=a_t+L_t-L_{t+1}\in\mathbb Z_{\ge0}.
```

Write

```math
\mathsf A:=\mathsf A_a^{\mathrm{br}},
\qquad
(\mathsf Ax)_t=2^{a_t+1}x_{t+1}-3x_t,
```

```math
v_t:=2^{H-L_t},
\qquad
\mathbf v:=\mathbf v(L)=(v_t)_t,
\qquad
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v\in\mathbb Q_{>0}^u.
```

For $q\in\mathbb Z^u$, use the canonical rooted transfer character

```math
\operatorname{Char}_{a,t}(q)
:=
\sum_{j=0}^{u-1}
\left(\prod_{i=0}^{j-1}2^{a_{t+i}+1}\right)
3^{u-1-j}q_{t+j},
```

so that

```math
\operatorname{Char}_{a,t}(\mathsf Ax)=Dx_t.
```

No coprimality hypothesis on $(u,z)$ is imposed unless a result says so.

## Imported Foundations And Terminology Firewall

1. `IA-R1.3` gives the cyclic transfer determinant and Smith form.
2. `IA-R2.0` gives the legal bridge gauge, positive rational Green response,
   and transfer character.
3. `IA-R3.42` gives the exact positive top-layer peel and its bounded debt
   $\mathbf b^J$.
4. `GES-R1` gives the common-clock normal form for decoded positive integral
   profiles. APS-R8 extends that conjugation to the rational Green response
   and separates its constant and transverse modes.
5. `GES-R6` identifies a different OAC carry overshoot with pseudo-orbit
   drift; it does not imply permanent nonrejoining.
6. `SDP-R18a` already owns the exact legal-profile count and rank
   distribution used in the adversarial assessment. They are not
   re-promoted here.

The vector $\mathbf q^{\mathrm{snap}}$ defined below is a bounded transfer
residual. It is not the canonical physical carry representative $\kappa$ of
`IA-R1.0`, and it is not an OAC exact carry (a neutral legal upper filter).

## APS-R1. Canonical Nearest-Lattice Shadow And Quantized Residual

**Status: Proved for every bridge in the common result context.**

**Bound Result.** Define the coordinatewise nearest-integer shadow, signed
rounding error, transfer residual, and centered character residue by

```math
m_t^{\mathrm{snap}}
:=
\left\lfloor\eta_t+\frac12\right\rfloor,
\qquad
\xi_t^{\mathrm{snap}}
:=m_t^{\mathrm{snap}}-\eta_t,
\tag{APS-R1.1}
```

```math
\mathbf q^{\mathrm{snap}}
:=
\mathsf A\mathbf m^{\mathrm{snap}}-\mathbf v
=
\mathsf A\boldsymbol\xi^{\mathrm{snap}}
\in\mathbb Z^u,
\tag{APS-R1.2}
```

```math
\mathfrak r_t^{\mathrm{snap}}
:=
D(\eta_t-m_t^{\mathrm{snap}})
=-D\xi_t^{\mathrm{snap}}.
\tag{APS-R1.3}
```

Then nearest integers are unique and

```math
-\frac12<\xi_t^{\mathrm{snap}}<\frac12,
\qquad
-\frac D2<\mathfrak r_t^{\mathrm{snap}}<\frac D2,
\tag{APS-R1.4}
```

```math
q_t^{\mathrm{snap}}
=
2^{a_t+1}\xi_{t+1}^{\mathrm{snap}}
-3\xi_t^{\mathrm{snap}},
\qquad
\operatorname{Char}_{a,t}(\mathbf q^{\mathrm{snap}})
=-\mathfrak r_t^{\mathrm{snap}}.
\tag{APS-R1.5}
```

The residual is an exact local representative of integrality:

```math
\boxed{
\mathbf q^{\mathrm{snap}}=0
\Longleftrightarrow
\boldsymbol\eta=\mathbf m^{\mathrm{snap}}
\Longleftrightarrow
\boldsymbol\eta\in\mathbb Z^u.}
\tag{APS-R1.5a}
```

The residual alphabet is

```math
a_t=0
\Longrightarrow
q_t^{\mathrm{snap}}\in\{-2,-1,0,1,2\},
\tag{APS-R1.6}
```

```math
a_t=1
\Longrightarrow
q_t^{\mathrm{snap}}\in\{-3,-2,-1,0,1,2,3\}.
\tag{APS-R1.7}
```

Finally,

```math
\boxed{
\boldsymbol\eta\notin\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty(\boldsymbol\eta,\mathbb Z^u)
\ge\frac17.}
\tag{APS-R1.8}
```

**Proof.** Because $D$ is odd and
$\eta_t=\operatorname{Char}_{a,t}(\mathbf v)/D$, no $\eta_t$ is a
half-integer. Equations (APS-R1.2), (APS-R1.3), and the character identity
give (APS-R1.5). Invertibility of $\mathsf A$ and uniqueness of nearest
rounding give (APS-R1.5a). The open ranges in (APS-R1.4) give residual intervals
$(-5/2,5/2)$ when $a_t=0$ and $(-7/2,7/2)$ when $a_t=1$, proving
(APS-R1.6)--(APS-R1.7).

If $\lVert\boldsymbol\xi^{\mathrm{snap}}\rVert_\infty<1/7$, then

```math
|q_t^{\mathrm{snap}}|
\le
(2^{a_t+1}+3)
\lVert\boldsymbol\xi^{\mathrm{snap}}\rVert_\infty
<1.
```

Integrality forces $\mathbf q^{\mathrm{snap}}=0$. Since $\mathsf A$ is
invertible, $\mathbf m^{\mathrm{snap}}=\boldsymbol\eta$, proving
(APS-R1.8). $\square$

**Discussion.** The bound is a uniform lattice gap, not a nonrejoining or
cycle-exclusion theorem. It allows a centered seam residue to be small at one
phase provided another coordinate makes the required excursion.

## APS-R2. Exact Dyadic Valuation Of The Green Numerator

**Status: Proved for every bridge in the common result context.**

**Bound Result.**

Put

```math
N_t^{\mathrm{Green}}
:=
\operatorname{Char}_{a,t}(\mathbf v)
=D\eta_t,
\qquad
k_t:=H-L_t.
```

Then

```math
\boxed{
\nu_2(N_t^{\mathrm{Green}})=k_t=H-L_t.}
\tag{APS-R2.1}
```

**Proof.** The $j=0$ character term is
$3^{u-1}2^{k_t}$. For $j\ge1$, its dyadic exponent exceeds $k_t$ by

```math
\sum_{i=0}^{j-1}(a_{t+i}+1)+k_{t+j}-k_t
=
\sum_{i=0}^{j-1}(g_{t+i}+1)>0.
\tag{APS-R2.2}
```

Thus the first term is the unique term of least dyadic valuation. $\square$

## APS-R3. Valuation-Coherent Top Correction And Excursion Gap

**Status: Proved for every nearest shadow satisfying the displayed
valuation-coherence hypothesis.**

**Bound Result.** Assume

```math
m_t^{\mathrm{snap}}>0,
\qquad
\nu_2(m_t^{\mathrm{snap}})=k_t
\qquad(t\in\mathbb Z/u\mathbb Z).
\tag{APS-R3.1}
```

Then there is a unique
$\boldsymbol\sigma^{\mathrm{snap}}\in\{-1,0,1\}^u$ such that

```math
\mathbf q^{\mathrm{snap}}=2\boldsymbol\sigma^{\mathrm{snap}},
\qquad
\operatorname{supp}\boldsymbol\sigma^{\mathrm{snap}}
\subseteq J_H:=\{t:L_t=H\}.
\tag{APS-R3.2}
```

Writing
$m_t^{\mathrm{snap}}=2^{k_t}y_t$ with $y_t$ positive and odd gives

```math
\boxed{
2^{g_t+1}y_{t+1}-3y_t
=1+2\sigma_t^{\mathrm{snap}}.}
\tag{APS-R3.3}
```

If $\boldsymbol\sigma^{\mathrm{snap}}\ne0$, then every correction changes
the sign of $\boldsymbol\xi^{\mathrm{snap}}$:

```math
\sigma_t^{\mathrm{snap}}=1
\Longrightarrow
\xi_t^{\mathrm{snap}}<0<\xi_{t+1}^{\mathrm{snap}},
\tag{APS-R3.4}
```

```math
\sigma_t^{\mathrm{snap}}=-1
\Longrightarrow
\xi_t^{\mathrm{snap}}>0>\xi_{t+1}^{\mathrm{snap}}.
\tag{APS-R3.5}
```

Consequently the nonzero corrections alternate cyclically, their number is
even, and

```math
E_t^{\mathrm{snap}}
:=\mathbf1_{\{\xi_t^{\mathrm{snap}}>0\}},
\qquad
\boxed{
\sigma_t^{\mathrm{snap}}
=E_{t+1}^{\mathrm{snap}}-E_t^{\mathrm{snap}}.}
\tag{APS-R3.5a}
```

Moreover,

```math
\boxed{
\boldsymbol\eta\notin\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty(\boldsymbol\eta,\mathbb Z^u)
\ge\frac27.}
\tag{APS-R3.6}
```

**Proof.** From (APS-R3.1),

```math
q_t^{\mathrm{snap}}
=
2^{k_t}
\left(2^{g_t+1}y_{t+1}-3y_t-1\right),
```

and the parenthesis is even. Hence
$2^{k_t+1}\mid q_t^{\mathrm{snap}}$. If $k_t\ge1$, the residual alphabet
forces $q_t^{\mathrm{snap}}=0$; if $k_t=0$, it forces
$q_t^{\mathrm{snap}}\in\{-2,0,2\}$. This proves
(APS-R3.2)--(APS-R3.3).

At a zero residual coordinate the homogeneous relation preserves sign; at a
nonzero correction (APS-R3.4)--(APS-R3.5) reverse it. This proves
(APS-R3.5a), cyclic alternation, and even correction count. At a nonzero
correction put
$x:=|\xi_t^{\mathrm{snap}}|$ and
$y:=|\xi_{t+1}^{\mathrm{snap}}|$. The residual equation and the open
half-unit bounds force the sign changes (APS-R3.4)--(APS-R3.5) and give

```math
3x+2^{a_t+1}y=2.
```

Therefore

```math
\max\{x,y\}
\ge
\frac{2}{3+2^{a_t+1}}
\ge\frac27,
```

which proves (APS-R3.6). When the residual is zero, invertibility gives an
integral repayment, so the nonintegral branch has a nonzero correction.
$\square$

## APS-R4. Endpoint Valuation Tomography

**Status: Proved for every nonzero valuation-coherent residual in APS-R3.**

**Bound Result.** Put

```math
\omega_t:=2^{t+U_t}3^{u-1-t},
\qquad
p:=\min\operatorname{supp}\boldsymbol\sigma^{\mathrm{snap}},
\qquad
q:=\max\operatorname{supp}\boldsymbol\sigma^{\mathrm{snap}}.
```

Then

```math
\mathfrak r_0^{\mathrm{snap}}
=
-2\sum_{t=0}^{u-1}\sigma_t^{\mathrm{snap}}\omega_t,
\tag{APS-R4.1}
```

```math
\boxed{
\nu_2(\mathfrak r_0^{\mathrm{snap}})=p+U_p+1,
\qquad
\nu_3(\mathfrak r_0^{\mathrm{snap}})=u-1-q.}
\tag{APS-R4.2}
```

Hence

```math
\boxed{
|\mathfrak r_0^{\mathrm{snap}}|
\ge
2^{p+U_p+1}3^{u-1-q}.}
\tag{APS-R4.3}
```

If $H>0$, then

```math
p\ge\left\lceil\frac{Hu}{z}\right\rceil,
\qquad
\boxed{
|\mathfrak r_0^{\mathrm{snap}}|
\ge
2^{H+\lceil Hu/z\rceil+1}3^{u-1-q}.}
\tag{APS-R4.4}
```

**Proof.** Equation (APS-R4.1) is APS-R1.5 evaluated by the mechanical
character. The dyadic exponents $t+U_t$ strictly increase, so the term at
$p$ is uniquely least $2$-adically. The ternary exponents $u-1-t$ strictly
decrease, so the term at $q$ is uniquely least $3$-adically. This proves
(APS-R4.2); coprimality of $2$ and $3$ gives (APS-R4.3). Legality gives
$L_p=H\le U_p$, hence
$p\ge\lceil Hu/z\rceil$, proving (APS-R4.4). $\square$

## APS-R5. Positive Excursion And Defect-Quotient Circuits

**Status: Proved for every nonzero valuation-coherent residual in APS-R3.**

List the correction phases cyclically as
$p_0,\ldots,p_{s-1}$, where $s\ge2$ is even, and orient them so that
$\sigma_{p_{i+1}}^{\mathrm{snap}}=-\sigma_{p_i}^{\mathrm{snap}}$. Define

```math
\ell_i^{\mathrm{exc}}
:=p_{i+1}-p_i\pmod u\in\{1,\ldots,u-1\},
```

```math
G_i^{\mathrm{exc}}
:=
\sum_{t=p_i}^{p_{i+1}-1}g_t,
\qquad
N_i^{\mathrm{exc}}
:=
\sum_{t=p_i}^{p_{i+1}-1}(a_t+1)
=\ell_i^{\mathrm{exc}}+G_i^{\mathrm{exc}},
\tag{APS-R5.1}
```

and

```math
R_i^{\mathrm{exc}}
:=
|\mathfrak r_{p_i}^{\mathrm{snap}}|
\in\left(0,\frac D2\right).
```

Then

```math
\boxed{
2^{N_i^{\mathrm{exc}}}R_{i+1}^{\mathrm{exc}}
+3^{\ell_i^{\mathrm{exc}}}R_i^{\mathrm{exc}}
=2D3^{\ell_i^{\mathrm{exc}}-1}.}
\tag{APS-R5.2}
```

Equivalently, with
$x_i^{\mathrm{exc}}:=R_i^{\mathrm{exc}}/D$ and
$\lambda_i^{\mathrm{exc}}:=2^{N_i^{\mathrm{exc}}}/3^{\ell_i^{\mathrm{exc}}}$,

```math
\boxed{
x_i^{\mathrm{exc}}
+\lambda_i^{\mathrm{exc}}x_{i+1}^{\mathrm{exc}}
=\frac23,
\qquad
0<x_i^{\mathrm{exc}}<\frac12,
\qquad
\prod_i\lambda_i^{\mathrm{exc}}=\frac{2^n}{3^u}>1.}
\tag{APS-R5.3}
```

Moreover,

```math
\nu_2(R_i^{\mathrm{exc}})=1,
\qquad
\nu_3(R_i^{\mathrm{exc}})=\ell_{i-1}^{\mathrm{exc}}-1.
\tag{APS-R5.4}
```

Thus

```math
M_i^{\mathrm{exc}}
:=
\frac{R_i^{\mathrm{exc}}}
{2\,3^{\ell_{i-1}^{\mathrm{exc}}-1}}
\in\mathbb Z_{>0},
\qquad
\gcd(M_i^{\mathrm{exc}},6)=1,
\tag{APS-R5.5}
```

and the exact defect-quotient circuit is

```math
\boxed{
2^{\ell_i^{\mathrm{exc}}+G_i^{\mathrm{exc}}}
M_{i+1}^{\mathrm{exc}}
+3^{\ell_{i-1}^{\mathrm{exc}}}M_i^{\mathrm{exc}}
=D.}
\tag{APS-R5.6}
```

It obeys

```math
\sum_i\ell_i^{\mathrm{exc}}=u,
\qquad
\sum_iG_i^{\mathrm{exc}}=z.
\tag{APS-R5.7}
```

**Proof.** From APS-R1 and APS-R3,

```math
2^{a_t+1}\mathfrak r_{t+1}^{\mathrm{snap}}
=
3\mathfrak r_t^{\mathrm{snap}}
-2D\sigma_t^{\mathrm{snap}}.
\tag{APS-R5.8}
```

There is no correction strictly between $p_i$ and $p_{i+1}$. Contracting
(APS-R5.8) across that interval and using
$\mathfrak r_{p_i}^{\mathrm{snap}}
=\sigma_{p_i}^{\mathrm{snap}}R_i^{\mathrm{exc}}$ proves (APS-R5.2).
Top-to-top equality gives
$\sum g_t=\sum a_t$, proving (APS-R5.1); full-cycle sums give
(APS-R5.3) and (APS-R5.7).

Apply APS-R4 after cyclically rooting at $p_i$. The current correction is
the first support point and the preceding correction is the last, proving
(APS-R5.4). Substitution of (APS-R5.5) into (APS-R5.2) gives
(APS-R5.6). $\square$

## APS-R6. Two-Correction Determinant Split

**Status: Proved for the correction-rank-two branch of APS-R5.**

**Bound Result.** Assume $s=2$. Abbreviate
$N_i:=N_i^{\mathrm{exc}}$ and $\ell_i:=\ell_i^{\mathrm{exc}}$. Then

```math
N_0+N_1=n,
\qquad
\ell_0+\ell_1=u,
```

```math
\boxed{
R_0^{\mathrm{exc}}
=2\,3^{\ell_1-1}(2^{N_0}-3^{\ell_0}),
\qquad
R_1^{\mathrm{exc}}
=2\,3^{\ell_0-1}(2^{N_1}-3^{\ell_1}).}
\tag{APS-R6.1}
```

In particular,

```math
2^{N_0}>3^{\ell_0},
\qquad
2^{N_1}>3^{\ell_1}.
\tag{APS-R6.2}
```

Put

```math
\varepsilon_i:=N_i-\ell_i\log_2 3,
\qquad
\varepsilon:=\varepsilon_{n,u}=n-u\log_2 3.
```

Then $\varepsilon_0,\varepsilon_1>0$,
$\varepsilon_0+\varepsilon_1=\varepsilon$, and

```math
\boxed{
4(2^{\varepsilon_i}-1)
<3(2^\varepsilon-1)
\qquad(i=0,1).}
\tag{APS-R6.3}
```

Equivalently, for

```math
A_{\mathrm{split}}(\varepsilon)
:=
\log_2\left(1+\frac34(2^\varepsilon-1)\right),
```

```math
\boxed{
\varepsilon-A_{\mathrm{split}}(\varepsilon)
<\varepsilon_i
<A_{\mathrm{split}}(\varepsilon).}
\tag{APS-R6.4}
```

**Proof.** Solve the two equations (APS-R5.2) using
$D=2^{N_0+N_1}-3^{\ell_0+\ell_1}$ to obtain (APS-R6.1). Positivity gives
(APS-R6.2). Rewriting, for example,

```math
R_0^{\mathrm{exc}}
=2\,3^{u-1}(2^{\varepsilon_0}-1)
```

and imposing $R_0^{\mathrm{exc}}<D/2$ gives (APS-R6.3); the second case is
symmetric. Monotonicity of $2^x$ and
$\varepsilon_1=\varepsilon-\varepsilon_0$ give (APS-R6.4). $\square$

**Discussion.** APS-R6 is a necessary condition, not an exclusion theorem.
It reduces a coherent two-correction adversary to two complementary positive
proper determinants whose excesses must share the full row excess.

## APS-R7. Minimal Top-Peel Pseudocycle

**Status: Proved for every positive exact repayment satisfying the displayed
minimal-height hypothesis.**

**Bound Result.**

Assume $L$ has positive integral repayment
$\mathbf y:=\mathsf A^{-1}\mathbf v\in\mathbb Z_{>0}^u$, has $H>0$, and
is height-minimal on its fixed row:

```math
\nexists\,K\in\operatorname{Legal}(a):
\operatorname{ht}(K)<H,
\quad
\mathsf A^{-1}\mathbf v(K)\in\mathbb Z_{>0}^u.
\tag{APS-R7.1}
```

Let

```math
J:=\{t:L_t=H\},
\qquad
e_t^J:=\mathbf1_J(t),
\qquad
L_t^-:=\min\{L_t,H-1\},
\qquad
v_t^-:=2^{H-1-L_t^-},
```

and import the IA-R3.42 top peel

```math
\mathbf y':=\frac{\mathbf y-\mathbf e^J}{2}\in\mathbb Z_{\ge0}^u,
\qquad
\mathsf A\mathbf y'=\mathbf v^-+\mathbf b^J,
\qquad
b_t^J=e_t^J-2^{a_t}e_{t+1}^J.
\tag{APS-R7.2}
```

Put

```math
\mathbf h^J:=\mathsf A^{-1}\mathbf b^J,
\qquad
\mathbf k^J:=\operatorname{nint}(\mathbf h^J),
\qquad
\mathbf m^-:=\mathbf y'-\mathbf k^J.
```

Then $\mathbf m^-$ is the coordinatewise nearest-integer shadow of
$\boldsymbol\zeta:=\mathsf A^{-1}\mathbf v^-$ and its transfer residual is

```math
\boxed{
\mathbf q^-
:=
\mathsf A\mathbf m^--\mathbf v^-
=
\mathbf b^J-\mathsf A\mathbf k^J
\ne0.}
\tag{APS-R7.3}
```

Consequently,

```math
\boxed{
\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf b^J,\mathbb Z^u)
\ge\frac17.}
\tag{APS-R7.4}
```

If $\mathbf m^-$ is positive and valuation-coherent for $L^-$, then there
is a nonzero alternating
$\boldsymbol\sigma^-\in\{-1,0,1\}^u$ with

```math
\operatorname{supp}\boldsymbol\sigma^-
\subseteq
\{t:L_t\ge H-1\},
\qquad
\boxed{
\mathbf b^J-2\boldsymbol\sigma^-
\in\mathsf A\mathbb Z^u,}
\tag{APS-R7.5}
```

and $\boldsymbol\sigma^-$ satisfies APS-R3--APS-R5 for the peeled bridge.

**Proof.** From (APS-R7.2),

```math
\boldsymbol\zeta
=
\mathbf y'-\mathsf A^{-1}\mathbf b^J.
```

Because $D$ is odd, no coordinate of $\mathbf h^J$ is a half-integer, and
nearest-integer rounding commutes with subtraction from the integral vector
$\mathbf y'$. This proves the formula for $\mathbf m^-$ and (APS-R7.3)
except nonvanishing.

If $\mathbf q^-=0$, then
$\boldsymbol\zeta=\mathbf m^-\in\mathbb Z^u$. Positive Green response gives
$\boldsymbol\zeta\in\mathbb Z_{>0}^u$, so $L^-$ contradicts
(APS-R7.1). Hence $\mathbf q^-\ne0$. Translation by the integral vector
$\mathbf y'$ identifies the lattice distances of $\boldsymbol\zeta$ and
$\mathbf h^J$; APS-R1 gives (APS-R7.4). Under valuation coherence, APS-R3
gives $\mathbf q^-=2\boldsymbol\sigma^-$, which is equivalent to
(APS-R7.5), with top support for $L^-$ equal to
$\{t:L_t\ge H-1\}$. $\square$

**Discussion.** The received phrase “minimal positive height” was too weak
unless the height-zero branch had already been excluded. Hypothesis
(APS-R7.1) states the exact condition used by the proof. In a cycle-facing
application, the established height-zero/nontrivial boundary must be imported
explicitly before invoking APS-R7.

## APS-R8. Periodic Near-Resonant Green Normal Form

**Status: Proved for every bridge in the common result context.**

Define the rational common-clock response and zero-prefix coordinate by

```math
X_t^{\mathrm{clk},\mathbb Q}(L)
:=2^{U_t-H}\eta_t,
\qquad
\mathfrak p_t(L):=U_t-L_t.
\tag{APS-R8.1}
```

Put

```math
\alpha_{n,u}^{\mathrm{clk}}:=2^{z/u},
\qquad
r_{n,u}^{\mathrm{nr}}
:=\frac{3}{2\alpha_{n,u}^{\mathrm{clk}}}
=2^{-\varepsilon_{n,u}/u}\in(0,1),
\tag{APS-R8.2}
```

Write $\{x\}:=x-\lfloor x\rfloor$ for the fractional part. Put

```math
Y_t^{\mathrm{nr}}(L)
:=(\alpha_{n,u}^{\mathrm{clk}})^{-t}
X_t^{\mathrm{clk},\mathbb Q}(L),
```

and

```math
b_t^{\mathrm{nr}}(L)
:=
2^{-1-z/u-L_t-\{tz/u\}}.
\tag{APS-R8.3}
```

Then $Y_{t+u}^{\mathrm{nr}}=Y_t^{\mathrm{nr}}$ and

```math
\boxed{
Y_{t+1}^{\mathrm{nr}}
-r_{n,u}^{\mathrm{nr}}Y_t^{\mathrm{nr}}
=b_t^{\mathrm{nr}}.}
\tag{APS-R8.4}
```

For

```math
\overline f:=\frac1u\sum_{t=0}^{u-1}f_t,
\qquad
\widehat f(k)
:=\frac1u\sum_{t=0}^{u-1}
f_t e^{-2\pi ikt/u},
```

the constant and nonconstant modes are

```math
\boxed{
\overline{Y^{\mathrm{nr}}}
=
\frac{\overline{b^{\mathrm{nr}}}}
{1-r_{n,u}^{\mathrm{nr}}},}
\tag{APS-R8.5}
```

```math
\boxed{
\widehat{Y^{\mathrm{nr}}}(k)
=
\frac{\widehat{b^{\mathrm{nr}}}(k)}
{e^{2\pi ik/u}-r_{n,u}^{\mathrm{nr}}}
\qquad(1\le k<u).}
\tag{APS-R8.6}
```

The exact integral-repayment condition is

```math
\boxed{
\boldsymbol\eta\in\mathbb Z_{>0}^u
\Longleftrightarrow
(\alpha_{n,u}^{\mathrm{clk}})^tY_t^{\mathrm{nr}}
\in
2^{\mathfrak p_t(L)}(2\mathbb Z+1)
\quad(0\le t<u).}
\tag{APS-R8.7}
```

**Proof.** Multiplying
$2^{a_t+1}\eta_{t+1}-3\eta_t=2^{H-L_t}$ by
$2^{U_t-H}$ and using $U_{t+1}=U_t+a_t$ gives

```math
2X_{t+1}^{\mathrm{clk},\mathbb Q}
-3X_t^{\mathrm{clk},\mathbb Q}
=2^{\mathfrak p_t(L)}.
\tag{APS-R8.8}
```

Because $U_u=z$ and $\eta_u=\eta_0$,
$X_u^{\mathrm{clk},\mathbb Q}=2^zX_0^{\mathrm{clk},\mathbb Q}$;
the definition of $Y^{\mathrm{nr}}$ is therefore periodic. Substitute
$X_t^{\mathrm{clk},\mathbb Q}
=(\alpha_{n,u}^{\mathrm{clk}})^tY_t^{\mathrm{nr}}$ into
(APS-R8.8). The forcing becomes

```math
\frac{2^{\mathfrak p_t(L)}}
{2(\alpha_{n,u}^{\mathrm{clk}})^{t+1}}
=2^{-1-z/u-L_t-\{tz/u\}},
```

which proves (APS-R8.4). Cyclic summation gives (APS-R8.5), and the declared
Fourier convention sends $Y_{t+1}$ to
$e^{2\pi ik/u}\widehat Y(k)$, proving (APS-R8.6).

If $\boldsymbol\eta$ is positive integral, APS-R2 and oddness of $D$ give
$\nu_2(\eta_t)=H-L_t$. Hence
$X_t^{\mathrm{clk},\mathbb Q}
=2^{\mathfrak p_t(L)}x_t$ for a positive odd integer $x_t$. Conversely,
the right side of (APS-R8.7) gives

```math
\eta_t
=2^{H-U_t}X_t^{\mathrm{clk},\mathbb Q}
\in2^{H-L_t}(2\mathbb Z+1)
\subset\mathbb Z_{>0}.
```

This proves (APS-R8.7). $\square$

**Discussion.** Equation (APS-R8.5) isolates the near-singular constant mode:
$r_{n,u}^{\mathrm{nr}}\to1$ makes its scale large. Equation (APS-R8.6)
retains the transverse forcing, while (APS-R8.7) shows that mere integrality
of the common-clock coordinates is insufficient; the exact dyadic valuation
and oddness pins are part of the lattice target. APS-R8 supplies a normal form,
not a coercive separation theorem.

## APS-R9. Even-Rank Defect-Circuit Integrality Collapse

**Status: Proved for every even-rank abstract APS-R5 composition in the
common result context.**

Let $s\ge2$ be even, and assume

```math
\ell_i\in\mathbb Z_{>0},
\qquad
G_i\in\mathbb Z_{\ge0},
\qquad
\sum_{i=0}^{s-1}\ell_i=u,
\qquad
\sum_{i=0}^{s-1}G_i=z.
\tag{APS-R9.1}
```

Put

```math
A_i:=2^{\ell_i+G_i},
\qquad
B_i:=3^{\ell_{i-1}},
```

and let $\mathsf C_{\ell,G}$ be the cyclic bidiagonal matrix defined by

```math
(\mathsf C_{\ell,G}\mathbf M)_i
:=B_iM_i+A_iM_{i+1}.
```

Then

```math
\boxed{
\det\mathsf C_{\ell,G}
=\prod_iB_i-\prod_iA_i
=3^u-2^n
=-D.}
\tag{APS-R9.2}
```

Consequently the unique rational solution of

```math
\mathsf C_{\ell,G}\mathbf M=D\mathbf1
\tag{APS-R9.3}
```

automatically satisfies

```math
\boxed{
\mathbf M\in\mathbb Z^s,
\qquad
\gcd(M_i,6)=1
\quad(0\le i<s).}
\tag{APS-R9.4}
```

**Proof.** The determinant expansion has only the diagonal permutation and
the full cyclic shift. Since $s$ is even, the cyclic shift has sign $-1$.
Using (APS-R9.1) gives (APS-R9.2). The matrix is therefore invertible.
In Cramer's rule for (APS-R9.3), the replaced column contributes a factor
$D$, which cancels the determinant $-D$; hence every $M_i$ is integral.

Modulo $2$, $A_i\equiv0$, $B_i\equiv1$, and $D\equiv1$, so
$M_i\equiv1\pmod2$. Modulo $3$, $B_i\equiv0$ and both $A_i$ and $D$ are
units, so $M_{i+1}\not\equiv0\pmod3$. This proves (APS-R9.4). $\square$

**Discussion.** For even correction rank, integrality and coprimality of the
abstract defect-quotient circuit impose no additional restriction beyond the
composition sums. Positivity, centeredness, legal top-return realizability,
and the top-debt congruence remain separate constraints.

## APS-R10. Closest-Row Localized Valuation-Failure Family

**Status: Proved for every integer $u\ge5$ on the coprime row $z=u-1$.**

**Bound Result.** Put

```math
n:=2u-1,
\qquad
z:=u-1,
\qquad
D:=2^{2u-1}-3^u,
\tag{APS-R10.1}
```

and define the height-two legal bridge

```math
L=(0,0,1,1,2,0,\ldots,0).
\tag{APS-R10.2}
```

Its canonical APS-R1 nearest shadow and residual are

```math
\boxed{
\mathbf m^{\mathrm{snap}}
=(4,8,7,6,5,4,\ldots,4),
\qquad
\mathbf q^{\mathrm{snap}}=\mathbf e_2.}
\tag{APS-R10.3}
```

The target and actual dyadic valuations differ exactly at phases $1$ and
$2$:

```math
\boxed{
\nu_2(m_t^{\mathrm{snap}})-(2-L_t)
=
\begin{cases}
1,&t=1,\\
-1,&t=2,\\
0,&t\notin\{1,2\}.
\end{cases}}
\tag{APS-R10.4}
```

Consequently the cyclic valuation-failure support has constant size two,
while its complementary coherent window and covering radius obey

```math
\boxed{
W_{mathrm{coh}}=u-2,
\qquad
R_{mathrm{fail}}=\left\lfloor\frac{u-1}{2}\right\rfloor.}
\tag{APS-R10.5}
```

**Proof.** On $z=u-1$ the mechanical increments are
$a_0=0$ and $a_t=1$ for $1\le t<u$. Direct substitution shows that
(APS-R10.2) is legal, with $H=2$, and that the displayed integer vector in
(APS-R10.3) satisfies

```math
\mathsf A\mathbf m^{\mathrm{snap}}
=\mathbf v(L)+\mathbf e_2.
\tag{APS-R10.6}
```

Put $\mathbf h:=\mathsf A^{-1}\mathbf e_2$. Positive Green response gives
$h_t>0$. The transfer-character weights for $\mathbf e_2$ are maximal at
phase $3$, where the length-$(u-1)$ product omits $a_2=1$ and gives

```math
Dh_3=2^{2u-3}.
```

Away from the source phase, successive weights change by $3/4$, except for
the single $a_0=0$ step, where the factor is $3/2$; for $u\ge5$ none exceeds
$Dh_3$. Moreover,

```math
\frac{2^{2u-3}}D<\frac12
\Longleftrightarrow
3^u<2^{2u-2},
```

and the final inequality holds for $u=5$ and is preserved after multiplying
the two sides by $3$ and $4$. Thus

```math
0<h_t<\frac12
\qquad(0\le t<u).
\tag{APS-R10.7}
```

Equation (APS-R10.6) gives
$\boldsymbol\eta=\mathbf m^{\mathrm{snap}}-\mathbf h$, so (APS-R10.7)
proves that the displayed $\mathbf m^{\mathrm{snap}}$ is the unique nearest
shadow and that its residual is $\mathbf e_2$. Direct valuation of its
coordinates proves (APS-R10.4). The complement of the adjacent failure set
$\{1,2\}$ has length $u-2$, and its cyclic covering radius is
$\lfloor(u-1)/2\rfloor$, proving (APS-R10.5). $\square$

**Discussion.** This family has an arbitrarily long valuation-coherent proper
window, but it also has a constant-size local failure witness. It therefore
rules out any claim that valuation failure must be dense, while neither
refuting a bounded-witness theorem nor producing a valuation-coherent APS-R5
pseudocycle.

### APS-R10a. Closest-Row Family Fails Both Inverse-Peel Gates

**Status: Proved for the APS-R10 family.**

The unique maximum phase of (APS-R10.2) is $4$, but

```math
g_3(L)=a_3+L_3-L_4=0.
```

Thus $J=\{4\}$ is the only nonempty candidate inverse top set and violates
the inverse-lift entrance condition:

```math
\boxed{
g_3(L)+e_3^J-e_4^J=-1<0.}
\tag{APS-R10a.1}
```

Even without legality, its required residual class is nonzero:

```math
\operatorname{Char}_{a,0}
(\mathbf e_4+2\mathbf q^{\mathrm{snap}})
=272\,3^{u-5}.
\tag{APS-R10a.2}
```

For $u=5$, $D=269\nmid272$. For $u\ge6$,

```math
0<272\,3^{u-5}<D,
```

and therefore

```math
\boxed{
D\nmid
\operatorname{Char}_{a,0}
(\mathbf e_4+2\mathbf q^{\mathrm{snap}}).}
\tag{APS-R10a.3}
```

**Proof.** The legality calculation gives (APS-R10a.1). Equation
(APS-R10.3) gives $\mathbf q^{\mathrm{snap}}=\mathbf e_2$. The mechanical
character weights of $\mathbf e_4$ and $2\mathbf e_2$ are respectively
$128\,3^{u-5}$ and $16\,3^{u-3}$, proving (APS-R10a.2). The strict inequality
in (APS-R10a.3) holds at $u=6$; replacing $u$ by $u+1$ multiplies its left
side by $3$, while
$D_{u+1}=4D_u+3^u>3D_u$. $\square$

**Discussion.** APS-R10 lies outside the cycle-facing strip and is excluded
before any global holonomy argument. Its role is to falsify dense-failure
claims, not to approximate a legal inverse peel.

## APS-R11. Canonical Inverse-Top Snap Collision

**Status: Proved for every legal inverse top lift in the common result
context.**

**Bound Result.**

Let $K$ be a legal bridge of height $H$, put

```math
\mathbf v:=\mathbf v(K),
\qquad
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v,
\qquad
\mathbf m:=\mathbf m^{\mathrm{snap}}(K),
\qquad
\mathbf q:=\mathbf q^{\mathrm{snap}}(K),
```

and let
$\varnothing\ne J\subseteq\{t:K_t=H\}$ with $0\notin J$. Put
$\mathbf e^J:=(\mathbf1_J(t))_t$ and $K^+:=K+\mathbf e^J$. Then

```math
\boxed{
K^+\text{ is legal}
\Longleftrightarrow
g_t(K)+e_t^J-e_{t+1}^J\ge0
\quad(t\in\mathbb Z/u\mathbb Z).}
\tag{APS-R11.1}
```

Assume (APS-R11.1), and define

```math
\mathbf c^{\mathrm{col}}
:=\mathbf e^J+2\mathbf q.
\tag{APS-R11.2}
```

Then the following are equivalent:

```math
\boxed{
\begin{aligned}
&K^+\text{ has positive integral repayment},\\
&\mathbf c^{\mathrm{col}}\in\mathsf A\mathbb Z^u,\\
&D\mid\operatorname{Char}_{a,0}(\mathbf c^{\mathrm{col}}).
\end{aligned}}
\tag{APS-R11.3}
```

Put

```math
b_t^J:=e_t^J-2^{a_t}e_{t+1}^J,
\qquad
\mathbf h^J:=\mathsf A^{-1}\mathbf b^J,
\qquad
\mathbf k^J:=\operatorname{nint}(\mathbf h^J),
```

```math
\mathbf q^{\mathrm{top}}(J)
:=\mathbf b^J-\mathsf A\mathbf k^J.
\tag{APS-R11.4}
```

Then (APS-R11.3) is also equivalent to the exact residual collision

```math
\boxed{
\mathbf q^{\mathrm{snap}}(K)
=\mathbf q^{\mathrm{top}}(J).}
\tag{APS-R11.5}
```

When these conditions hold, define the collision state

```math
\mathbf s^{\mathrm{col}}
:=\mathsf A^{-1}\mathbf c^{\mathrm{col}}
\in\mathbb Z^u.
\tag{APS-R11.6}
```

For

```math
Y_{\mathrm{snap}}(n,u)
:=
1+\frac{2}{3(2^{\varepsilon_{n,u}/u}-1)},
\tag{APS-R11.7}
```

one has

```math
\boxed{
0\le s_t^{\mathrm{col}}<Y_{\mathrm{snap}}(n,u)
<1+\frac{2000}{3}n^{14.3},
\qquad
s_t^{\mathrm{col}}\equiv e_t^J\pmod2.}
\tag{APS-R11.8}
```

In particular,

```math
t\in J
\Longrightarrow
s_t^{\mathrm{col}}\in2\mathbb Z_{\ge0}+1.
\tag{APS-R11.9}
```

If $K^+$ is a positive integral repayment of positive height that is
height-minimal on its fixed row, then

```math
\boxed{
\mathbf q^{\mathrm{snap}}(K)\ne0.}
\tag{APS-R11.10}
```

**Proof.** The source of $K^+$ is $2\mathbf v-\mathbf e^J$, which proves
(APS-R11.1) and gives

```math
\mathsf A\mathbf U=2\mathbf v-\mathbf e^J
\Longleftrightarrow
\mathbf e^J+2\mathbf q
=\mathsf A(2\mathbf m-\mathbf U).
```

This proves the first two lines of (APS-R11.3); positive Green response makes
every integral repayment of the positive source positive. The transfer
Smith form and rooted character give the third line.

The identity

```math
\mathsf A\mathbf e^J=-\mathbf e^J-2\mathbf b^J
```

reduces lattice membership to
$2(\mathbf q-\mathbf b^J)\in\mathsf A\mathbb Z^u$. Since the cokernel has
odd order $D$, multiplication by $2$ is invertible. Both
$\mathsf A^{-1}\mathbf q=\boldsymbol\xi^{\mathrm{snap}}$ and
$\mathsf A^{-1}\mathbf q^{\mathrm{top}}=\mathbf h^J-\mathbf k^J$ lie in
$(-1/2,1/2)^u$; two such vectors differing by an integer vector are equal.
This proves (APS-R11.5).

Put $\boldsymbol\alpha^J:=\mathsf A^{-1}\mathbf e^J$. From
$\mathbf q=\mathsf A\boldsymbol\xi^{\mathrm{snap}}$,

```math
\mathbf s^{\mathrm{col}}
=\boldsymbol\alpha^J+2\boldsymbol\xi^{\mathrm{snap}}.
```

Positive Green monotonicity and the mechanical geometric envelope give

```math
0<\alpha_t^J
\le(\mathsf A^{-1}\mathbf1)_t
\le\frac{2}{3(2^{\varepsilon_{n,u}/u}-1)}.
```

The open half-unit bound on $\boldsymbol\xi^{\mathrm{snap}}$ and integrality
of $\mathbf s^{\mathrm{col}}$ prove nonnegativity and the first bound in
(APS-R11.8). Modulo $2$, $\mathsf A$ is the identity, proving the parity
claim. Finally `CC-R11` gives
$2^{\varepsilon_{n,u}/u}-1>10^{-3}n^{-14.3}$, proving the polynomial bound.
If (APS-R11.10) failed, $K$ itself would have positive integral repayment at
smaller height, contradicting fixed-row height minimality. $\square$

**Discussion.** The collision state is height-independent and polynomially
bounded, but APS-R11 does not exclude it. Positive closure also retains the
established height-zero/nontrivial boundary before minimality can be invoked.

## APS-R12. Valuation-Defect Transport And Residual Walls

**Status: Proved whenever the APS-R1 nearest shadow is coordinatewise
positive.**

For a legal bridge $K$ of height $H$, put

```math
k_t:=H-K_t,
\qquad
r_t^{\mathrm{snap}}:=\nu_2(m_t^{\mathrm{snap}}),
\qquad
\delta_t^{\mathrm{snap}}:=r_t^{\mathrm{snap}}-k_t.
\tag{APS-R12.1}
```

If $q_t^{\mathrm{snap}}=0$ and
$m_t^{\mathrm{snap}}=2^{r_t^{\mathrm{snap}}}y_t$ with $y_t$ odd, then

```math
\boxed{
\delta_{t+1}^{\mathrm{snap}}
=
\begin{cases}
-(g_t+1),&\delta_t^{\mathrm{snap}}>0,\\
\delta_t^{\mathrm{snap}}-(g_t+1),&\delta_t^{\mathrm{snap}}<0,\\
\nu_2(3y_t+1)-(g_t+1),&\delta_t^{\mathrm{snap}}=0.
\end{cases}}
\tag{APS-R12.2}
```

Thus

```math
\delta_t^{\mathrm{snap}}>0, q_t^{\mathrm{snap}}=0
\Longrightarrow
\delta_{t+1}^{\mathrm{snap}}<0,
\tag{APS-R12.3}
```

```math
\delta_t^{\mathrm{snap}}<0, q_t^{\mathrm{snap}}=0
\Longrightarrow
\delta_{t+1}^{\mathrm{snap}}<\delta_t^{\mathrm{snap}}<0.
\tag{APS-R12.4}
```

On every maximal cyclic interval disjoint from
$\operatorname{supp}\mathbf q^{\mathrm{snap}}$, the nonzero valuation-defect
support is therefore a possibly empty suffix.

If both endpoints are coherent, then

```math
\boxed{
\delta_t^{\mathrm{snap}}=delta_{t+1}^{\mathrm{snap}}=0,
\quad k_t\ge1
\Longrightarrow
q_t^{\mathrm{snap}}=0.}
\tag{APS-R12.5}
```

The residual also obeys

```math
\boxed{
q_t^{\mathrm{snap}}
\equiv
m_t^{\mathrm{snap}}+\mathbf1_{\{K_t=H\}}
\pmod2,}
\tag{APS-R12.6}
```

and

```math
\boxed{
q_t^{\mathrm{snap}}\ne0
\Longrightarrow
\min\{k_t,r_t^{\mathrm{snap}},a_t+1+r_{t+1}^{\mathrm{snap}}\}\le1.}
\tag{APS-R12.7}
```

**Proof.** Substitute
$k_{t+1}=k_t+g_t-a_t$ into the snapped recurrence

```math
2^{a_t+1}m_{t+1}^{\mathrm{snap}}-3m_t^{\mathrm{snap}}
=2^{k_t}+q_t^{\mathrm{snap}}.
```

For $q_t^{\mathrm{snap}}=0$, taking the least dyadic valuation in the three
sign cases gives (APS-R12.2), hence (APS-R12.3)--(APS-R12.4) and the suffix
claim. At coherent endpoints, factoring out $2^{k_t}$ leaves an even factor,
so $2^{k_t+1}\mid q_t^{\mathrm{snap}}$; APS-R1's residual alphabet proves
(APS-R12.5). Reduction modulo $2$ proves (APS-R12.6). If all three entries in
the minimum of (APS-R12.7) exceeded $1$, every term in the recurrence would
be divisible by $4$, contradicting
$0<|q_t^{\mathrm{snap}}|\le3$. $\square$

## APS-R13. Collision-State Dense-Or-Zero Dichotomy

**Status: Proved for every snap collision in APS-R11.**

**Bound Result.**

Put

```math
r_{\mathrm{snap}}
:=|\operatorname{supp}\mathbf q^{\mathrm{snap}}|,
\qquad
B_{\mathrm{snap}}(n,u)
:=\left\lceil\log_2Y_{\mathrm{snap}}(n,u)\right\rceil.
\tag{APS-R13.1}
```

Then

```math
\operatorname{supp}\mathbf c^{\mathrm{col}}
=J\cup\operatorname{supp}\mathbf q^{\mathrm{snap}},
\qquad
-6\le c_t^{\mathrm{col}}\le7.
\tag{APS-R13.2}
```

On every interval $I=[p,p+\ell)$ with
$c_t^{\mathrm{col}}=0$ for $t\in I$,

```math
\boxed{
2^{N_I}s_{p+\ell}^{\mathrm{col}}
=3^\ell s_p^{\mathrm{col}},
\qquad
N_I:=\sum_{t\in I}(a_t+1),}
\tag{APS-R13.3}
```

and therefore

```math
2^{N_I}\mid s_p^{\mathrm{col}},
\qquad
3^\ell\mid s_{p+\ell}^{\mathrm{col}}.
\tag{APS-R13.4}
```

If $s_t^{\mathrm{col}}>0$ for every $t$, then

```math
\boxed{
|J\cup\operatorname{supp}\mathbf q^{\mathrm{snap}}|
\ge
\left\lceil\frac{u}{B_{\mathrm{snap}}(n,u)}\right\rceil.}
\tag{APS-R13.5}
```

If $s_t^{\mathrm{col}}>0$ and $s_{t+1}^{\mathrm{col}}=0$, exactly one of

```math
(s_t^{\mathrm{col}},e_t^J,q_t^{\mathrm{snap}})=(1,1,-2),
\tag{APS-R13.6}
```

```math
a_t=1,
\qquad
(s_t^{\mathrm{col}},e_t^J,q_t^{\mathrm{snap}})=(2,0,-3)
\tag{APS-R13.7}
```

holds. If $s_t^{\mathrm{col}}=0$ and $s_{t+1}^{\mathrm{col}}>0$, exactly one
of

```math
a_t=0:
\quad
(q_t^{\mathrm{snap}},s_{t+1}^{\mathrm{col}})=(1,1)\text{ or }(2,2),
\tag{APS-R13.8}
```

```math
a_t=1:
\quad
(q_t^{\mathrm{snap}},s_{t+1}^{\mathrm{col}})=(2,1)
\tag{APS-R13.9}
```

holds. Consequently every zero component consumes distinct negative-entry
and positive-exit residual phases, so

```math
\boxed{
\#\{\text{zero components of }\mathbf s^{\mathrm{col}}\}
\le\left\lfloor\frac{r_{\mathrm{snap}}}{2}\right\rfloor.}
\tag{APS-R13.10}
```

In particular,

```math
\boxed{
r_{\mathrm{snap}}=1
\Longrightarrow
\mathbf s^{\mathrm{col}}>0,
\qquad
|J|+1
\ge
\left\lceil\frac{u}{B_{\mathrm{snap}}(n,u)}\right\rceil.}
\tag{APS-R13.11}
```

**Proof.** Equation (APS-R13.3) is the contracted homogeneous transfer
identity. Coprimality of $2$ and $3$ gives (APS-R13.4). If
$s_p^{\mathrm{col}}>0$, then $2^\ell\le s_p^{\mathrm{col}}<Y_{\mathrm{snap}}$,
so $\ell<B_{\mathrm{snap}}$. Partitioning the cycle at the support of
$\mathbf c^{\mathrm{col}}$ proves (APS-R13.5).

At a positive-to-zero wall,
$c_t^{\mathrm{col}}=-3s_t^{\mathrm{col}}$; at a zero-to-positive wall,
$c_t^{\mathrm{col}}=2^{a_t+1}s_{t+1}^{\mathrm{col}}$. Intersecting these
identities with $e_t^J\in\{0,1\}$ and the APS-R1 residual alphabets gives
(APS-R13.6)--(APS-R13.9). Distinct entrance and exit walls prove
(APS-R13.10), and the rank-one case with (APS-R13.5) proves
(APS-R13.11). $\square$

**Discussion.** APS-R13 is a structural reduction, not collision exclusion.
Fixed residual rank leaves finitely many zero-wall types joined by positive
bounded-state segments; the full closing condition remains global.

## APS-R14. Predecessor Divisibility And Conditional Ternary Tomography

**Status: Proved for every selected top phase of an APS-R11 snap collision.**

**Bound Result.** Define

```math
B_{\mathrm{snap},3}(n,u)
:=1+\left\lfloor\log_3Y_{\mathrm{snap}}(n,u)\right\rfloor.
\tag{APS-R14.1}
```

Fix $r\in J$. Let $p$ be the preceding phase in the cyclic support of
$\mathbf c^{\mathrm{col}}$, let
$d:=d_{\mathrm{cyc}}(p,r)\in\{1,\ldots,u\}$ be the least positive cyclic
distance, and put

```math
N_{p,r}:=\sum_{t=p}^{r-1}(a_t+1),
```

where the sum follows the cyclic interval $[p,r)$. Then

```math
\boxed{
2^{N_{p,r}}s_r^{\mathrm{col}}
=3^{d-1}\left(3s_p^{\mathrm{col}}+c_p^{\mathrm{col}}\right).}
\tag{APS-R14.2}
```

Consequently

```math
\boxed{
3^{d-1}\mid s_r^{\mathrm{col}},
\qquad
d\le1+\left\lfloor\log_3s_r^{\mathrm{col}}\right\rfloor
\le B_{\mathrm{snap},3}(n,u).}
\tag{APS-R14.3}
```

If $3\nmid c_p^{\mathrm{col}}$, then the predecessor distance is recovered
exactly:

```math
\boxed{
\nu_3(s_r^{\mathrm{col}})=d-1.}
\tag{APS-R14.4}
```

If $3\mid c_p^{\mathrm{col}}$, then instead

```math
\nu_3(s_r^{\mathrm{col}})
=
\begin{cases}
d+\nu_3(s_p^{\mathrm{col}}+1),&c_p^{\mathrm{col}}=3,\\
d+\nu_3(s_p^{\mathrm{col}}+2),&c_p^{\mathrm{col}}=6,\\
d+\nu_3(s_p^{\mathrm{col}}-1),&c_p^{\mathrm{col}}=-3,\\
d+\nu_3(s_p^{\mathrm{col}}-2),&c_p^{\mathrm{col}}=-6,
\end{cases}
\tag{APS-R14.5}
```

with $(c_p^{\mathrm{col}},s_p^{\mathrm{col}})\ne(-3,1),(-6,2)$.

Let $G_J^{>B}$ be the set of cyclic gaps between consecutive phases of $J$
whose lengths exceed $B_{\mathrm{snap},3}(n,u)$. Then

```math
\boxed{
r_{\mathrm{snap}}(K)
\ge |G_J^{>B}|.}
\tag{APS-R14.6}
```

**Proof.** By the definition of $p$,
$c_t^{\mathrm{col}}=0$ on the open cyclic interval $(p,r)$. Iterating

```math
2^{a_t+1}s_{t+1}^{\mathrm{col}}
-3s_t^{\mathrm{col}}
=c_t^{\mathrm{col}}
```

across $[p,r)$ proves (APS-R14.2). Since $r\in J$, APS-R11.9 gives
$s_r^{\mathrm{col}}\ge1$. Coprimality of $2$ and $3$ proves the divisibility
in (APS-R14.3), and the state envelope APS-R11.8 proves both inequalities.
If $3\nmid c_p^{\mathrm{col}}$, then
$3s_p^{\mathrm{col}}+c_p^{\mathrm{col}}$ is a ternary unit, proving
(APS-R14.4). Factoring $3$ from the four divisible coefficients gives
(APS-R14.5); its two excluded pairs would make (APS-R14.2) force
$s_r^{\mathrm{col}}=0$. Finally, a $J$-gap longer than
$B_{\mathrm{snap},3}$ cannot have its later endpoint preceded in
$\operatorname{supp}\mathbf c^{\mathrm{col}}$ by its earlier endpoint.
Because $\operatorname{supp}\mathbf c^{\mathrm{col}}
=J\cup\operatorname{supp}\mathbf q^{\mathrm{snap}}$ by APS-R13.2, every
such disjoint gap contains a snap-residual phase, proving (APS-R14.6).
$\square$

**Discussion.** Exact support-only ternary tomography is false when
$3\mid c_p^{\mathrm{col}}$: the predecessor state controls the excess
valuation. The divisibility and logarithmic predecessor-distance conclusions
hold throughout the full coefficient alphabet.

## APS-R15. Parent Snap Collapse Of The Inverse-Top Minimax

**Status: Proved for every legal inverse top lift in APS-R11.**

Let $K^+:=K+\mathbf e^J$ and write

```math
\mathbf v^-:=\mathbf v(K),
\qquad
\mathbf v^+:=\mathbf v(K^+)=2\mathbf v^--\mathbf e^J,
```

```math
\boldsymbol\eta^\pm:=\mathsf A^{-1}\mathbf v^\pm,
\qquad
\mathbf m^\pm:=\operatorname{nint}(\boldsymbol\eta^\pm),
\qquad
\mathbf q^\pm:=\mathsf A\mathbf m^\pm-\mathbf v^\pm.
\tag{APS-R15.1}
```

For $\mathbf c^{\mathrm{col}}$ from APS-R11.2, define

```math
\widehat{\mathbf s}^{\mathrm{col}}
:=\operatorname{nint}
(\mathsf A^{-1}\mathbf c^{\mathrm{col}}),
\qquad
\widehat{\mathbf q}^{\mathrm{col}}
:=\mathsf A\widehat{\mathbf s}^{\mathrm{col}}
-\mathbf c^{\mathrm{col}}.
\tag{APS-R15.2}
```

Then

```math
\boxed{
\mathsf A^{-1}\mathbf c^{\mathrm{col}}
=2\mathbf m^--\boldsymbol\eta^+,
\qquad
\widehat{\mathbf s}^{\mathrm{col}}
=2\mathbf m^--\mathbf m^+,
\qquad
\widehat{\mathbf q}^{\mathrm{col}}=-\mathbf q^+.}
\tag{APS-R15.3}
```

Put

```math
r_t^{\mathrm{near}}(K,J)
:=\operatorname{cent}_D
\operatorname{Char}_{a,t}(\mathbf c^{\mathrm{col}}),
\qquad
\mu(K,J):=
\max_t\frac{|r_t^{\mathrm{near}}(K,J)|}{D}.
\tag{APS-R15.4}
```

The full phase orbit and minimax objective are exactly the negative parent
snap residues and parent nearest-lattice distance:

```math
\boxed{
r_t^{\mathrm{near}}(K,J)
=-\mathfrak r_t^{\mathrm{snap}}(K^+),
\qquad
\mu(K,J)
=\lVert\mathbf m^+-\boldsymbol\eta^+\rVert_\infty
=\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf v(K^+),\mathbb Z^u).}
\tag{APS-R15.5}
```

Consequently,

```math
\boxed{
\mathbf c^{\mathrm{col}}\in\mathsf A\mathbb Z^u
\Longleftrightarrow
\mathbf q^+=0
\Longleftrightarrow
K^+\text{ is integer-admissible}.}
\tag{APS-R15.6}
```

**Proof.** The source relation in APS-R15.1 and
$\mathbf q^-=\mathsf A\mathbf m^--\mathbf v^-$ give

```math
\mathbf c^{\mathrm{col}}
=\mathsf A(2\mathbf m^--\boldsymbol\eta^+).
```

Every coordinate of $\boldsymbol\eta^+$ has odd denominator dividing $D$,
so nearest rounding has no half-integer tie and commutes with subtraction
from $2\mathbf m^-$. This proves the first two identities in APS-R15.3;
direct substitution proves the third. Applying the phase character and
centering modulo $D$ proves APS-R15.5. The final equivalence is APS-R11.3
with the parent snap criterion APS-R1.5a. $\square$

**Discussion.** The snap--lift collision remains an exact and useful bounded
representation, but its zero test and its phase minimax are not independent
of ordinary parent integer admissibility and parent snapping.

## APS-R16. Cycle-Facing $9/59$ Transfer-Lattice Gap

**Status: Proved for every integer source on a row satisfying
$1/2<z/u<2/3$.**

**Bound Result.** Assume

```math
\frac12<\frac zu<\frac23.
\tag{APS-R16.1}
```

For $\mathbf v\in\mathbb Z^u$, put

```math
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v,
\qquad
\mathbf m:=\operatorname{nint}(\boldsymbol\eta),
\qquad
\boldsymbol\xi:=\mathbf m-\boldsymbol\eta,
\qquad
\mathbf q:=\mathsf A\boldsymbol\xi.
\tag{APS-R16.2}
```

Then

```math
\boxed{
\mathbf v\notin\mathsf A\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf v,\mathbb Z^u)
=\lVert\boldsymbol\xi\rVert_\infty
\ge\frac9{59}.}
\tag{APS-R16.3}
```

If $\lVert\boldsymbol\xi\rVert_\infty<1/6$, then

```math
\boxed{
a_t=0\Longrightarrow q_t=0,
\qquad
a_t=1\Longrightarrow q_t\in\{-1,0,1\}.}
\tag{APS-R16.4}
```

Every phase with $q_t=\sigma\in\{-1,1\}$ forces

```math
\boxed{
(a_t,a_{t+1},a_{t+2})=(1,1,0),
\qquad
(q_t,q_{t+1},q_{t+2})=(\sigma,0,0).}
\tag{APS-R16.5}
```

**Proof.** Equation APS-R16.4 follows from

```math
q_t=2^{a_t+1}\xi_{t+1}-3\xi_t
```

and integrality. The mechanical word in APS-R16.1 has neither `00` nor
`111`. If $q_t\ne0$, the tube transition forces
$1/9<|\xi_t|<1/6$ and $1/8<|\xi_{t+1}|<1/6$, with a sign change. The next
mechanical symbol must be one; an opposite impulse there would make the
following zero-symbol transport leave the tube. This proves APS-R16.5.
Writing $y:=|\xi_t|$, the same local orbit contains magnitude
$9(1-3y)/32$. Hence

```math
\lVert\boldsymbol\xi\rVert_\infty
\ge
\min_{1/9<y<1/6}
\max\left\{y,\frac{9(1-3y)}{32}\right\}
=\frac9{59}.
```

A nontrivial class has $\mathbf q\ne0$, proving APS-R16.3. $\square$

### APS-R16a. Strict Upper-Best $1/6$ Gap

**Status: Proved under APS-R16.1 and the displayed upper-best hypothesis.**

**Bound Result.** Put

```math
\varepsilon_{n,u}:=n-u\log_2 3
```

and assume

```math
\boxed{
\varepsilon_{n,u}
<\lceil\ell\log_2 3\rceil-\ell\log_2 3
\quad(1\le\ell<u).}
\tag{APS-R16a.1}
```

Then

```math
\boxed{
\mathbf v\notin\mathsf A\mathbb Z^u
\Longrightarrow
\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf v,\mathbb Z^u)
\ge\frac16.}
\tag{APS-R16a.2}
```

**Proof.** A nonzero orbit inside the strict $1/6$ tube alternates unit
impulses. Consecutive impulses cut the row into at least two proper blocks
$(N_i,\ell_i)$ satisfying

```math
1<\frac{2^{N_i}}{3^{\ell_i}}<2,
\qquad
N_i=\lceil\ell_i\log_2 3\rceil.
```

Their positive approximation errors sum to $\varepsilon_{n,u}$, so each is
strictly less than $\varepsilon_{n,u}$, contradicting APS-R16a.1. $\square$

### APS-R16b. Transfer-Only $1/6$ Counterexample

**Status: Exact counterexample on a cycle-facing mechanical row; no legal
bridge-source realization claimed.**

For

```math
(u,z,n)=(17,11,28),
\qquad
D=139295293,
```

let $q_3=1$, $q_6=-1$, $q_9=1$, $q_{12}=-1$, with all other $q_t=0$, and

```math
\mathbf r=
(-11359440,-17039160,-12779370,-19169055,
20447032,15335274,23002911,-17571640,-13178730,
-19768095,19997752,14998314,22497471,-17950720,
-13463040,-20194560,-15145920).
\tag{APS-R16b.1}
```

Exact substitution gives

```math
\boxed{
2^{a_t+1}r_{t+1}-3r_t=Dq_t
\quad(t\in\mathbb Z/17\mathbb Z),
\qquad
\frac{\lVert\mathbf r\rVert_\infty}{D}
=\frac{23002911}{139295293}<\frac16.}
\tag{APS-R16b.2}
```

Thus mechanical transfer dynamics alone cannot prove the $1/6$ gap on all
cycle-facing rows.

## APS-R17. Canonical All-Height Residual Tower

**Status: Proved for every positive-height legal bridge in the common result
context.**

For a legal bridge $L$ of height $H$, define, for $0\le h\le H$,

```math
L_t^{[h]}:=\min\{L_t,h\},
\qquad
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
v_t^{[h]}:=2^{h-L_t^{[h]}},
\tag{APS-R17.1}
```

```math
\boldsymbol\eta^{[h]}:=\mathsf A^{-1}\mathbf v^{[h]},
\qquad
\mathbf m^{[h]}:=\operatorname{nint}(\boldsymbol\eta^{[h]}),
```

```math
\mathbf q^{[h]}:=\mathsf A\mathbf m^{[h]}-\mathbf v^{[h]},
\qquad
\boldsymbol\xi^{[h]}:=\mathbf m^{[h]}-\boldsymbol\eta^{[h]}.
\tag{APS-R17.2}
```

For $1\le h\le H$, put

```math
\mathbf s^{[h]}:=2\mathbf m^{[h-1]}-\mathbf m^{[h]}.
\tag{APS-R17.3}
```

Then

```math
\boxed{
\mathbf v^{[h]}=2\mathbf v^{[h-1]}-\mathbf e^{[h]},
\qquad
\mathbf q^{[h]}
=\mathbf e^{[h]}+2\mathbf q^{[h-1]}
-\mathsf A\mathbf s^{[h]}.}
\tag{APS-R17.4}
```

Writing $\operatorname{cent}$ for coordinatewise centering modulo
$\mathbb Z$, the error tower is

```math
\boxed{
\boldsymbol\xi^{[h]}
=\operatorname{cent}
\left(
2\boldsymbol\xi^{[h-1]}
+\mathsf A^{-1}\mathbf e^{[h]}
\right).}
\tag{APS-R17.5}
```

### APS-R17a. Cycle-Facing First-Hit Separation

**Status: Proved for a fixed-row height-minimal positive integral bridge on
the cycle-facing strip.**

**Bound Result.** If $L$ is positive integral and height-minimal on its fixed
row, and $1/2<z/u<2/3$, then

```math
\boxed{
\mathbf q^{[H]}=0,
\qquad
\mathbf q^{[h]}\ne0,
\qquad
\lVert\boldsymbol\xi^{[h]}\rVert_\infty\ge\frac9{59}
\quad(1\le h<H).}
\tag{APS-R17a.1}
```

**Proof.** The source identity in APS-R17.4 is coordinatewise. Substitution
of the definitions proves the residual identity. Tie-free nearest rounding
gives APS-R17.5. Every $L^{[h]}$ is legal; integrality at a proper positive
height would contradict height minimality. Apply APS-R16 to its nonzero snap
residual. $\square$

**Discussion.** The tower records a discontinuous exact first hit at height
$H$; it does not exclude that hit.

## APS-R18. Top Parity Quantizer And Canonical Quantizer Collision

**Status: Proved for every binary mask, with the parent equivalence restricted
to legal inverse top lifts.**

For $\mathbf e\in\{0,1\}^u$, put

```math
\boldsymbol\alpha(\mathbf e):=\mathsf A^{-1}\mathbf e,
\qquad
\Pi_{\mathbf e}(\boldsymbol\alpha)
:=2\operatorname{nint}
\left(\frac{\boldsymbol\alpha+\mathbf e}{2}\right)-\mathbf e,
\tag{APS-R18.1}
```

```math
\mathbf q^{\mathrm{par}}(\mathbf e)
:=
\frac{
\mathsf A\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e)-\mathbf e
}{2}.
\tag{APS-R18.2}
```

Then $\Pi_{\mathbf e}(\boldsymbol\alpha)$ is the unique coordinatewise
nearest point to $\boldsymbol\alpha$ in
$\mathbf e+2\mathbb Z^u$, and

```math
\boxed{
\mathbf q^{\mathrm{par}}(\mathbf e)\in\mathbb Z^u,
\qquad
\mathsf A^{-1}\mathbf q^{\mathrm{par}}(\mathbf e)
=\frac{
\Pi_{\mathbf e}(\boldsymbol\alpha)-\boldsymbol\alpha
}{2}
\in\left(-\frac12,\frac12\right)^u.}
\tag{APS-R18.3}
```

For a top mask $\mathbf e^J$ from APS-R11,

```math
\boxed{
\mathbf q^{\mathrm{par}}(\mathbf e^J)
=\mathbf q^{\mathrm{top}}(J).}
\tag{APS-R18.4}
```

Consequently, for every legal inverse top lift $(K,J)$,

```math
\boxed{
K+\mathbf e^J\text{ is positive integer-admissible}
\Longleftrightarrow
\mathbf q^{\mathrm{snap}}(K)
=\mathbf q^{\mathrm{par}}(\mathbf e^J).}
\tag{APS-R18.5}
```

When equality holds,

```math
\boxed{
\mathbf s^{\mathrm{col}}
=\Pi_{\mathbf e^J}
(\mathsf A^{-1}\mathbf e^J).}
\tag{APS-R18.6}
```

**Proof.** Modulo $2$, $\mathsf A$ is the identity, proving integrality in
APS-R18.3. If one coordinate of $\boldsymbol\alpha$ were an integer, the
cyclic character criterion would make
$\boldsymbol\alpha\in\mathbb Z^u$, with
$\boldsymbol\alpha\equiv\mathbf e\pmod2$; hence no parity-rounding tie
occurs. For a top mask, APS-R11.4 gives

```math
\mathsf A\mathbf e^J=-\mathbf e^J-2\mathbf b^J.
```

Tie-free rounding then reduces APS-R18.2 to
$\mathbf b^J-\mathsf A\operatorname{nint}
(\mathsf A^{-1}\mathbf b^J)$, proving APS-R18.4. Equations APS-R18.5 and
APS-R18.6 follow from APS-R11.5--APS-R11.6. $\square$

**Discussion.** The parity quantizer is a simpler formula for the established
canonical top residual, not a third independent closure gate. On the
cycle-facing strip, APS-R16 implies that any proposed component residual
$\mathbf q_F$ with
$\operatorname{dist}_\infty(\mathsf A^{-1}\mathbf q_F,\mathbb Z^u)<9/59$
already lies in $\mathsf A\mathbb Z^u$; because the cokernel has odd order,
this is equivalent to exact neutrality of its binary mask $\mathbf e_F$.
Existence of such a proper component remains open.

## APS-R19. Binary Neutral-Mask Syndeticity

**Status: Proved for every nonzero binary source with positive integral Green
response.**

**Bound Result.** Let

```math
\mathbf f\in\{0,1\}^u\setminus\{\mathbf0\},
\qquad
\mathbf x:=\mathsf A^{-1}\mathbf f\in\mathbb Z_{>0}^u,
```

```math
B_{n,u}^{\mathrm{bin}}
:=\lVert\mathsf A^{-1}\mathbf1\rVert_\infty,
\qquad
G_{n,u}^{\mathrm{bin}}
:=\min\left\{
\left\lfloor\log_2B_{n,u}^{\mathrm{bin}}\right\rfloor,
\left\lfloor\log_3B_{n,u}^{\mathrm{bin}}\right\rfloor
\right\}.
\tag{APS-R19.1}
```

Then every cyclic zero run of $\mathbf f$ has length at most
$G_{n,u}^{\mathrm{bin}}$, and

```math
\boxed{
|\operatorname{supp}\mathbf f|
\ge
\left\lceil
\frac{u}{G_{n,u}^{\mathrm{bin}}+1}
\right\rceil.}
\tag{APS-R19.2}
```

**Proof.** Positivity gives
$1\le x_t\le B_{n,u}^{\mathrm{bin}}$. At any root, the first forward
supported term of
$D x_t=\operatorname{Char}_{a,t}(\mathbf f)$ is uniquely least
$2$-adically, so the forward zero length is at most
$\lfloor\log_2B_{n,u}^{\mathrm{bin}}\rfloor$. The last supported term is
uniquely least $3$-adically, giving the corresponding ternary bound on the
backward zero length. Every zero run satisfies both bounds. Partitioning the
cycle at $\operatorname{supp}\mathbf f$ proves APS-R19.2. $\square$

**Discussion.** Any exact nonzero binary neutral mask has growing support
whenever $B_{n,u}^{\mathrm{bin}}$ is polynomially bounded. This does not
produce a neutral mask or prove ordered residual extraction.

## APS-R20. Canonical Parent Obstruction And Unit-Seam Factorization

**Status: Proved for every legal inverse top lift in the common result
context.**

Let $K^+=K+\mathbf e^J$ be a legal inverse top lift and put

```math
\mathbf m:=\mathbf m^{\mathrm{snap}}(K),
\qquad
\mathbf s:=\Pi_{\mathbf e^J}(\mathsf A^{-1}\mathbf e^J),
\qquad
\Delta\mathbf q
:=\mathbf q^{\mathrm{snap}}(K)
-\mathbf q^{\mathrm{par}}(\mathbf e^J),
\tag{APS-R20.1}
```

```math
\mathbf v^+:=2\mathbf v(K)-\mathbf e^J,
\qquad
\mathbf U^\sharp:=2\mathbf m-\mathbf s\in\mathbb Z^u.
\tag{APS-R20.2}
```

Then

```math
\boxed{
\mathsf A\mathbf U^\sharp
=\mathbf v^++2\Delta\mathbf q,
\qquad
2[\Delta\mathbf q]=-[\mathbf v^+]
\ \text{in }\operatorname{coker}\mathsf A.}
\tag{APS-R20.3}
```

Moreover,

```math
\boxed{
\Delta\mathbf q=0
\Longleftrightarrow
[\Delta\mathbf q]=0
\Longleftrightarrow
\mathbf v^+\in\mathsf A\mathbb Z^u
\Longleftrightarrow
K^+\text{ is positive integer-admissible}.}
\tag{APS-R20.4}
```

For any cyclic interval $I=[p,q)$ of length $\ell$ on which
$\Delta q_t=0$, define

```math
N_I:=\sum_{t\in I}(a_t+1),
\qquad
C_t:=\operatorname{Char}_{a,t}(\Delta\mathbf q),
\qquad
S:=I^c=[q,p).
\tag{APS-R20.5}
```

There is a unique $h_I\in\mathbb Z$ such that

```math
\boxed{
C_p=2^{N_I}h_I,
\qquad
C_q=3^\ell h_I,
\qquad
\Theta_S(\Delta\mathbf q)=h_I.}
\tag{APS-R20.6}
```

Thus $|h_I|=1$ is exactly a primitive unit-charge complementary seam.

**Proof.** APS-R1 and APS-R18 give

```math
\mathsf A\mathbf m=\mathbf v(K)+\mathbf q^{\mathrm{snap}}(K),
\qquad
\mathsf A\mathbf s
=\mathbf e^J+2\mathbf q^{\mathrm{par}}(\mathbf e^J).
```

Subtracting the second identity from twice the first proves APS-R20.3.
Since $D$ is odd and
$\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z$, multiplication by
$2$ is invertible, so
$[\Delta\mathbf q]=0\Longleftrightarrow[\mathbf v^+]=0$.
Furthermore,

```math
\mathsf A^{-1}\Delta\mathbf q
=\mathsf A^{-1}\mathbf q^{\mathrm{snap}}(K)
-\mathsf A^{-1}\mathbf q^{\mathrm{par}}(\mathbf e^J)
\in(-1,1)^u.
```

If $[\Delta\mathbf q]=0$, this vector is integral and hence zero; invertibility
of $\mathsf A$ gives $\Delta\mathbf q=0$. APS-R18.5 proves the final
equivalence in APS-R20.4.

The character identity gives

```math
2^{a_t+1}C_{t+1}-3C_t=D\Delta q_t.
```

Contracting the zero interval $I$ yields
$2^{N_I}C_q=3^\ell C_p$. Coprimality of $2^{N_I}$ and $3^\ell$ gives the
unique integer $h_I$ in APS-R20.6. Applying IA-R1.2 to the complementary
arc $S$ gives

```math
D\Theta_S(\Delta\mathbf q)
=2^{n-N_I}C_p-3^{u-\ell}C_q
=(2^n-3^u)h_I=Dh_I,
```

which completes the proof. $\square$

**Compute Support.** On the exact legal inverse-top census at $(u,z)=(17,10)$,
lift `59469` has

```math
\Delta\mathbf q
=(0,0,0,0,0,0,0,0,0,0,0,1,-2,1,0,1,0).
```

For $I=[16,11)$, $(\ell,N_I)=(12,19)$ and
$(C_{16},C_{11})=(2^{19},3^{12})$, so $h_I=1$. The exact finite domain,
method, raw artifacts, and checksums are recorded in
[`aps_quantizer_collision_probe_summary.md`](../../../../../../working_data/adversarial_pseudocycle/aps_quantizer_collision_probe_summary.md).

**Discussion.** The mismatch is a centered representative of the single
parent cokernel class, not an independent additive obstruction.

## APS-R21. Abstract Fixed-Support Primitive Unit-Seam Family

**Status: Proved for the stated abstract mechanical transfer family; no legal
bridge or joint quantizer realization is asserted.**

**Bound Result.** Put $\lambda:=\log_2 3$. Let $u\ge6$ and

```math
n:=\lceil u\lambda\rceil,
\qquad
z:=n-u,
\qquad
\frac12<\frac zu<\frac35,
\tag{APS-R21.1}
```

```math
\log_2\frac{64}{63}
<\varepsilon_{n,u}:=n-u\lambda
<\log_2\frac{28}{27}.
\tag{APS-R21.2}
```

For the rooted mechanical word $a_t$ of the common context, define
$\boldsymbol\delta^\star\in\mathbb Z^u$ by

```math
(\delta_1^\star,\ldots,\delta_5^\star)=(1,-2,1,0,1),
\qquad
\delta_t^\star=0\quad(t\notin\{1,2,3,4,5\}).
\tag{APS-R21.3}
```

Then

```math
\boxed{
\left\lVert\mathsf A^{-1}\boldsymbol\delta^\star\right\rVert_\infty
<\frac12,
\qquad
|\operatorname{supp}\boldsymbol\delta^\star|=4,
\qquad
\operatorname{zrun}_{\mathrm{cyc}}(\boldsymbol\delta^\star)=u-5,
\qquad
\Theta_{[1,6)}(\boldsymbol\delta^\star)=1,}
\tag{APS-R21.4}
```

where $\operatorname{zrun}_{\mathrm{cyc}}$ denotes longest cyclic zero-run
length. There are arbitrarily large $u$ satisfying
APS-R21.1--APS-R21.2:

```math
\boxed{
\forall U\ge1\ \exists u>U
\text{ satisfying APS-R21.1--APS-R21.2}.}
\tag{APS-R21.5}
```

**Proof.** Set

```math
X:=2^{n-8},
\qquad
Y:=3^{u-5},
\qquad
R:=\frac YX=\frac{256}{243}2^{-\varepsilon_{n,u}}.
```

APS-R21.2 is equivalent to

```math
\frac{64}{63}<R<\frac{28}{27},
\qquad
D=256X-243Y=X(256-243R)>4X.
\tag{APS-R21.6}
```

APS-R21.1 gives $(a_1,\ldots,a_5)=(1,0,1,0,1)$. Direct interval
contraction gives $\Theta_{[1,6)}(\boldsymbol\delta^\star)=1$. If

```math
C_t:=\operatorname{Char}_{a,t}(\boldsymbol\delta^\star),
```

then the six seam endpoint numerators are

```math
\begin{aligned}
C_1&=Y,&
C_2&=64X-60Y,&
C_3&=-160X+153Y,\\
C_4&=-56X+54Y,&
C_5&=-84X+81Y,&
C_6&=X.
\end{aligned}
\tag{APS-R21.7}
```

Writing every term as $X$ times a linear function of $R$, the six
inequalities $2|C_j|<D$ reduce respectively to

```math
R<\frac{256}{245},
\quad
R<\frac{128}{123},
\quad
R>\frac{64}{63},
\quad
R<\frac{16}{15},
\quad
R<\frac{88}{81},
\quad
R<\frac{254}{243},
```

all of which follow from APS-R21.6.

On the complementary zero-source factor, a prefix of length $j$ transports
$C_6=X$ by

```math
M_j=\frac{3^j}{2^{j+A_j}},
\qquad
A_j:=\sum_{t=6}^{5+j}a_t.
```

Mechanical balancedness gives $jz/u-A_j<1$, while
$\lambda-n/u=-\varepsilon_{n,u}/u<0$. Hence

```math
\log_2M_j
=j\left(\lambda-\frac nu\right)
+\left(\frac{jz}{u}-A_j\right)<1,
```

so $0<M_j<2$ and $|C_t|<2X<D/2$ throughout the complement. Therefore
$C_t/D=(\mathsf A^{-1}\boldsymbol\delta^\star)_t\in(-1/2,1/2)$ at every
phase. The support, zero-run, and unit-charge claims in APS-R21.4 are
immediate from APS-R21.3 and the contraction above.

Finally, $\lambda$ is irrational, so $\{u\lambda\}$ is dense modulo $1$.
APS-R21.2 selects a nonempty open interval of these fractional parts; for all
sufficiently large selected $u$, $z/u$ lies in $(1/2,3/5)$. This proves
APS-R21.5. $\square$

**Discussion.** APS-R21 is an ambient transfer-family obstruction to any
generic exclusion based only on centeredness, bounded coefficients, support
density, or bounded zero-run length. It does not put
$\boldsymbol\delta^\star$ in the difference of the legal snap-residual and
legal top-parity-residual images, and it does not establish an unbounded legal
near-collision family.

## APS-R22. Maximal-Cokernel-Order Of The Unit-Seam Mismatch

**Status: Proved for the $(u,z)=(17,10)$ lift-$59469$ unit-seam pair from
APS-R20's compute support; local repair is a finite certificate.**

### APS-R22.1. Generator status of the mismatch class

For the exact legal inverse-top pair $(K,J)$ with $(u,z)=(17,10)$ and
$\Delta\mathbf q=(0,\ldots,0,1,-2,1,0,1,0)$ from APS-R20, let
$I=[16,11)$ be the twelve-phase zero-mismatch corridor with
$(\ell_I,N_I)=(12,19)$.

From APS-R20.6, $h_I=1$, so

```math
C_{\mathrm{in}}
:=C_{16}
=2^{N_I}h_I
=2^{19}.
```

Since $D=2^{27}-3^{17}$ is odd,

```math
\gcd(2^{19},D)=1.
```

The additive order of $[\Delta\mathbf q]$ in
$\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z$ is

```math
\boxed{
\operatorname{ord}[\Delta\mathbf q]
=\frac{D}{\gcd(C_{\mathrm{in}},D)}
=D.
}
\tag{APS-R22.1}
```

Because $2[\Delta\mathbf q]=-[\mathbf v^+]$ (APS-R20.3) and $D$ is odd, the
candidate parent obstruction $[\mathbf v^+]$ also generates
$\operatorname{coker}\mathsf A$:

```math
\boxed{
\operatorname{ord}[\mathbf v^+]=D.
}
\tag{APS-R22.2}
```

In particular, $[\Delta\mathbf q]$ does not vanish modulo any nontrivial
divisor of $D$. No proper-divisor projection, common-factor extraction, or
projected-zero descent reduces the obstruction.

**Proof.** Let $C_t:=\operatorname{Char}_{a,t}(\Delta\mathbf q)$. From
APS-R1.5 and the character transport identity, the class of $[\Delta\mathbf q]$
in $\operatorname{coker}\mathsf A$ is represented by
$C_{\mathrm{in}}\bmod D$. The additive order formula for cyclic groups gives
(APS-R22.1). Invertibility of multiplication by $2$ in $\mathbb Z/D\mathbb Z$
(since $D$ is odd) and APS-R20.3 give (APS-R22.2). $\square$

**Discussion.** This is the most adversarial possible combination: Hamming
distance $4$ between the two quantizer images, yet cokernel order $D$. The
two decoders are locally extremely close while their difference generates the
entire obstruction group.

### APS-R22.3. Local seam repair

On the seam phases $S=[11,16)$ with
$(a_S,\Delta q_S)=((1,0,1,0,1),(1,-2,1,0,1))$,
the open correction equation

```math
\mathsf A_S\mathbf y=-2\Delta\mathbf q_S
```

has the exact integer solution

```math
\mathbf y=(-138,-104,-154,-116,-174,-131).
\tag{APS-R22.3}
```

The corresponding corrected pseudo-parent states on phases $11,\ldots,16$ are

```math
\boxed{
(257,193,290,218,328,247),
}
\tag{APS-R22.4}
```

which are strictly positive and satisfy the exact unperturbed parent equations
on the complete seam.

**Proof.** The open path operator $\mathsf A_S$ is a bidiagonal matrix with
trivial Smith form (all diagonal entries equal $1$), so the correction
equation always has integer solutions. The pseudo-parent states on $S$ without
correction are $(395,297,444,334,502,378)$ (from the explicit $\mathbf U^\sharp$
in APS-R20's compute support); adding $\mathbf y$ gives (APS-R22.4).
Strict positivity is immediate by inspection. $\square$

**Discussion.** Combined with the zero-mismatch corridor (which is already an
exact positive local parent trajectory), APS-R22.3 shows that:

- the corridor is a positive exact local parent trajectory;
- the seam is separately a positive exact local parent trajectory;
- they fail only to glue at their common endpoints.

The obstruction is not local positivity, local integrality, or local source
compatibility. It is one global holonomy at the single cyclic closure point.
Proper-window CRT localization can fit a state in each piece; it cannot enforce
global consistency across the gluing seam.

## APS-R23. Coupled Parent-Depth And Seam-Order Normal Form

**Status: Proved for every nonzero legal parent bridge and its canonical
top-clipped child in the common result context.**

### APS-R23.1. Parent-depth coordinates and forced top coupling

Let $L$ be a nonzero legal bridge of height $H\ge1$. Define its typed parent
depth path by

```math
r_t^{\mathrm{dep}}(L):=H-L_t.
\tag{APS-R23.1}
```

Then legal bridges of height $H$ are in bijection with integral paths
$\mathbf r^{\mathrm{dep}}=(r_t^{\mathrm{dep}})_{t=0}^u$ satisfying

```math
\boxed{
r_0^{\mathrm{dep}}=r_u^{\mathrm{dep}}=H,
\quad
0\le r_t^{\mathrm{dep}}\le H,
\quad
\min_{0\le t<u}r_t^{\mathrm{dep}}=0,
\quad
a_t+r_{t+1}^{\mathrm{dep}}-r_t^{\mathrm{dep}}\ge0.}
\tag{APS-R23.2}
```

The inverse is $L_t=H-r_t^{\mathrm{dep}}$, and the legal gaps are exactly

```math
g_t(L)=a_t+r_{t+1}^{\mathrm{dep}}-r_t^{\mathrm{dep}}.
\tag{APS-R23.3}
```

Put

```math
e_t^J:=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
\qquad
K_t:=L_t-e_t^J=\min\{L_t,H-1\}.
```

Then $K$ is a legal bridge of height $H-1$, $L=K+\mathbf e^J$ is its legal
inverse top lift, and both the mask and the child source depth are forced by
the single parent-depth path:

```math
\boxed{
e_t^J=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
\qquad
d_t^{\mathrm{clip}}
:=(H-1)-K_t
=(r_t^{\mathrm{dep}}-1)_+.}
\tag{APS-R23.4}
```

Consequently,

```math
\boxed{
v_t(K)=2^{d_t^{\mathrm{clip}}},
\qquad
v_t^+:=2v_t(K)-e_t^J=2^{r_t^{\mathrm{dep}}}=v_t(L).}
\tag{APS-R23.5}
```

**Proof.** Substituting $L_t=H-r_t^{\mathrm{dep}}$ gives
APS-R23.2--APS-R23.3 and the stated bijection. Clipping the maximum level can
change a gap only when exactly one endpoint has height $H$. If the left
endpoint is clipped, the original gap is at least $1$; in the other case the
gap increases. Hence $K$ is legal. The remaining identities follow directly
from the definitions. $\square$

### APS-R23.2. Exact coupled pseudo-parent equation

For the canonical child $K$ and forced mask $\mathbf e^J$ above, retain the
APS-R20 definitions

```math
\Delta\mathbf q
:=\mathbf q^{\mathrm{snap}}(K)
-\mathbf q^{\mathrm{par}}(\mathbf e^J),
\qquad
\mathbf U^\sharp
:=2\mathbf m^{\mathrm{snap}}(K)
-\Pi_{\mathbf e^J}(\mathsf A^{-1}\mathbf e^J).
```

Then

```math
\boxed{
\mathsf A\mathbf U^\sharp
=2^{\mathbf r^{\mathrm{dep}}}+2\Delta\mathbf q,
\qquad
\Delta\mathbf q=0
\Longleftrightarrow
L\text{ is positive integer-admissible}.}
\tag{APS-R23.6}
```

Here $2^{\mathbf r^{\mathrm{dep}}}$ is coordinatewise. Thus the snap decoder,
the parity decoder, and the inverse-top mask are coupled functions of one
legal parent-depth path; they are not independently selectable data.

**Proof.** APS-R23.5 identifies $\mathbf v^+$ in APS-R20 with
$2^{\mathbf r^{\mathrm{dep}}}=\mathbf v(L)$. Equation APS-R20.3 and the exact
closure equivalence APS-R20.4 then give APS-R23.6. $\square$

### APS-R23.3. General seam-charge order and exact closure

**Bound Result.**

Let $I=[p,q)$ be any cyclic interval on which $\Delta q_t=0$, and let $h_I$
be the integral seam charge from APS-R20.6. Then

```math
\boxed{
\operatorname{ord}_{\operatorname{coker}\mathsf A}
 [\Delta\mathbf q]
=\frac{D}{\gcd(D,h_I)},
\qquad
\operatorname{ord}_{\operatorname{coker}\mathsf A}
 [\mathbf v(L)]
=\frac{D}{\gcd(D,h_I)}.}
\tag{APS-R23.7}
```

In particular,

```math
\boxed{
h_I=0
\Longleftrightarrow
\Delta\mathbf q=0
\Longleftrightarrow
L\text{ is positive integer-admissible},
\qquad
|h_I|=1
\Longrightarrow
\operatorname{ord}[\Delta\mathbf q]=D.}
\tag{APS-R23.8}
```

**Proof.** The character representative of $[\Delta\mathbf q]$ at $p$ is
$C_p\bmod D$. By APS-R20.6,
$C_p=2^{N_I}h_I$. Since $D$ is odd,
$\gcd(D,C_p)=\gcd(D,h_I)$, and the cyclic-group order formula proves the
first equality in APS-R23.7. APS-R20.3 and invertibility of multiplication by
$2$ modulo $D$ give the second. If $h_I=0$, then the mismatch class vanishes,
so APS-R20.4 gives $\Delta\mathbf q=0$ and exact parent closure. The converse
and the unit-charge conclusion are immediate. $\square$

**Discussion.** APS-R23 converts the inverse-top search into a single legal
depth-path problem and makes the seam charge an exact order statistic. It does
not prove that a primitive seam occurs in an unbounded legal family, that a
finite seam grammar exists, or that bounded-local methods are asymptotically
insufficient.

## APS-R24. Zero-Corridor Seam--Resonance Lower Bounds

**Status: Proved for every zero-mismatch corridor of a canonical coupled
parent in the common result context.**

**Bound Result.** Let $I=[p,q)$ be a cyclic zero-mismatch corridor and retain
$N_I$, $h_I$, and $S=I^c$ from APS-R20. Define

```math
\ell_I:=|I|,
\qquad
\ell_S:=|S|=u-\ell_I,
\qquad
N_S:=\sum_{t\in S}(a_t+1)=n-N_I.
```

Then

```math
\boxed{
|h_I|
<
\min\left\{
2^{N_S}\left(1-2^{-\varepsilon_{n,u}}\right),
3^{\ell_S}\left(2^{\varepsilon_{n,u}}-1\right)
\right\}.}
\tag{APS-R24.1}
```

For $h_I\ne0$, equivalently,

```math
\boxed{
N_S>
\log_2|h_I|
-\log_2\left(1-2^{-\varepsilon_{n,u}}\right),
}
\tag{APS-R24.2}
```

```math
\boxed{
\ell_S>
\log_3|h_I|
-\log_3\left(2^{\varepsilon_{n,u}}-1\right).
}
\tag{APS-R24.3}
```

Consequently, along any sequence of nonzero seams with
$\varepsilon_{n,u}\to0^+$,

```math
\boxed{
N_S>
\log_2\frac1{\varepsilon_{n,u}}
-\log_2(\log 2)+O(\varepsilon_{n,u}),
\qquad
\ell_S>
\log_3\frac1{\varepsilon_{n,u}}
-\log_3(\log 2)+O(\varepsilon_{n,u}).
}
\tag{APS-R24.4}
```

In particular, a nonzero seam with bounded $\ell_S$ cannot persist while
$\varepsilon_{n,u}\to0^+$.

**Proof.** Put

```math
\boldsymbol\xi^\Delta:=\mathsf A^{-1}\Delta\mathbf q.
```

Each of the two canonical decoder errors belongs coordinatewise to
$(-1/2,1/2)$, so their difference satisfies
$\boldsymbol\xi^\Delta\in(-1,1)^u$. By the transfer-character identity,

```math
C_t=\operatorname{Char}_{a,t}(\Delta\mathbf q)
=D\xi_t^\Delta,
```

and hence $|C_t|<D$. APS-R20.6 gives
$C_p=2^{N_I}h_I$ and $C_q=3^{\ell_I}h_I$. Therefore

```math
2^{N_I}|h_I|<D,
\qquad
3^{\ell_I}|h_I|<D.
```

Using

```math
D=2^n\left(1-2^{-\varepsilon_{n,u}}\right)
=3^u\left(2^{\varepsilon_{n,u}}-1\right)
```

and $N_S=n-N_I$, $\ell_S=u-\ell_I$ proves APS-R24.1. Taking logarithms
gives APS-R24.2--APS-R24.3. If $h_I\ne0$, then $|h_I|\ge1$; the expansions
$1-2^{-\varepsilon}=(\log 2)\varepsilon+O(\varepsilon^2)$ and
$2^\varepsilon-1=(\log 2)\varepsilon+O(\varepsilon^2)$ prove APS-R24.4.
$\square$

**Discussion.** APS-R24 is a necessary lower bound. It does not prove that a
seam attaining this scale exists, does not give an upper bound, and therefore
does not establish the proposed two-sided ``critical $O(\log n)$ seam'' band.

## Consequences And Open Boundary

The proved implication is

```math
\text{height-minimal positive exact repayment}
\Longrightarrow
\text{nonzero bounded top-peel pseudocycle}
\Longrightarrow
\begin{cases}
\text{failure of positivity or valuation coherence},\\
\text{alternating top-band defect-quotient circuit}.
\end{cases}
```

At the abstract APS-R5 level, APS-R9 removes integrality and coprimality as
possible coercive gates for even-rank excursion compositions. It does not
make a positive centered circuit legally realizable.

APS-R10 shows that the local-wall branch can remain confined to two adjacent
phases while the complementary valuation-coherent window grows without bound.
The two-phase failure itself remains a bounded local witness.

APS-R10a shows that this explicit family fails both inverse-peel gates.
APS-R11 replaces the abstract-circuit realizability question by an exact
collision of two canonical bounded residuals and a height-free polynomially
bounded integer state. APS-R12--APS-R13 then constrain its valuation walls,
source-free intervals, zero components, and rank-one branch. APS-R14 repairs
the rejected support tomography: it gives unconditional predecessor
divisibility and logarithmic distance, with exact ternary recovery only for
ternary-unit predecessor coefficients.

APS-R15 identifies the collision minimax exactly with the parent bridge's
ordinary nearest-lattice distance. APS-R16 improves the universal $1/7$ gap
to $9/59$ throughout the cycle-facing strip, while its exact counterexample
prevents a transfer-only universal $1/6$ claim. APS-R17 organizes the
canonical snap errors of every bridge truncation into a nested residual
tower and gives a $9/59$ first-hit separation below a height-minimal exact
top. APS-R18 identifies the top parity quantizer with the existing canonical
top residual, and APS-R19 forces every exact binary neutral mask to have
syndetic support. APS-R20 identifies the quantizer mismatch with the sole
parent cokernel class and factors every zero corridor through one integral
seam charge. APS-R21 constructs arbitrarily long abstract centered unit-seam
residuals with fixed support four. APS-R22 proves that the exact $(u,z)=(17,10)$
unit-seam mismatch generates the full obstruction group ($\operatorname{ord}[\Delta\mathbf q]=D$)
and that the seam phases separately admit a positive exact local parent
trajectory, leaving one global holonomy as the sole obstruction. APS-R23
reparameterizes every legal parent by one coupled depth path and generalizes
the finite unit-charge calculation to the exact order formula
$D/\gcd(D,h_I)$ for every zero-corridor seam charge. APS-R24 forces every
nonzero seam to grow in both temporal length and binary mass as the row excess
$\varepsilon_{n,u}$ tends to zero.
None of these results excludes the final exact hit, produces a proper neutral
component, or proves legal realizability of the abstract seam family.

The following interfaces remain conjectural and unavailable as premises.

- `APS-C1` — a first positivity/valuation failure forces incompatible proper
  state-window reconstructions or a nonzero bounded holonomy.
- `APS-C2` — no nonzero alternating top-debt correction can satisfy
  (APS-R7.5), centeredness, primitivity, and the APS-R5 circuit.
- `APS-C3` — a high-correction circuit contains a proper closed correction
  subcircuit, neutral legal filter, proper period, or impossible holonomy.
- `APS-C4` — for every cycle-facing nonintegral legal bridge $K$ and every
  nonempty legal inverse top lift $J$,

  ```math
  \mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)
  \notin\mathsf A\mathbb Z^u.
  ```

  Together with the established height-zero/nontrivial boundary, this
  residual-collision exclusion would close positive integer admissibility.

Nothing here proves that analytic closure is nonviable, proves permanent
nonrejoining, excludes either local-wall or coherent-excursion branches, or
closes positive integer admissibility. The first adversarial return is a
research assessment; its proposed seam-lift, bounded-witness, and optimized
pseudocycle tests are not theorems.

## Source Map

| Result | Source material | Canonical imports |
|---|---|---|
| `APS-R1` | second return, Proposition A | `IA-R1.3`, `IA-R2.0` |
| `APS-R2` | second return, Proposition B1 | transfer character and legality |
| `APS-R3` | second return, Propositions B2--B4 | `APS-R1`, `APS-R2` |
| `APS-R4` | second return, endpoint tomography | mechanical character weights |
| `APS-R5` | second return, Propositions C1--C2 | `APS-R3`, `APS-R4` |
| `APS-R6` | second return, two-correction branch | `APS-R5` |
| `APS-R7` | second return, top-peel construction | `IA-R3.42`, `APS-R1`, `APS-R3` |
| `APS-R8` | omitted initial coercivity/state survey, repaired normal form | `GES-R1`, `APS-R2` |
| `APS-R9` | probe-triggered symbolic circuit audit | `APS-R5` |
| `APS-R10` | valuation-geometry probe, promoted exact family | `APS-R1`, `APS-R2` |
| `APS-R10a` | fourth return, closest-row calibration | `APS-R10`, `APS-R11` character criterion |
| `APS-R11` | fourth return, snap–lift theorem | `IA-R1.3`, `IA-R2.0`, `CC-R11`, `APS-R1`, `IA-R3.42` |
| `APS-R12` | fourth return, valuation-defect dynamics | `APS-R1`, `APS-R2` |
| `APS-R13` | fourth return, dense-or-zero collision circuit | `APS-R1`, `APS-R11`, `APS-R12` |
| `APS-R14` | seventh return, repaired predecessor tomography | `APS-R11`, `APS-R13` |
| `APS-R15` | eighth/ninth returns, minimax collapse | `APS-R1`, `APS-R11` |
| `APS-R16` | ninth return, cycle-facing tube audit | `APS-R1`, mechanical balancedness |
| `APS-R17` | ninth return, all-height residual tower | `APS-R15`, `APS-R16` |
| `APS-R18` | tenth return, parity-quantizer reduction | `APS-R11`, `APS-R15` |
| `APS-R19` | tenth return, binary neutral-mask tomography | `APS-R2`, positive Green response |
| `APS-R20` | eleventh return, canonical obstruction and seam charge | `IA-R1`, `APS-R1`, `APS-R18` |
| `APS-R21` | eleventh return, abstract primitive unit-seam family | `IA-R1`, mechanical balancedness |
| `APS-R22` | twelfth return, maximal-cokernel-order and local seam repair | `APS-R20`, `APS-R20` compute support |
| `APS-R23` | thirteenth return, corrected parent-depth and seam-order normal form | `APS-R20`, `APS-R22` order argument |
| `APS-R24` | fourteenth return, seam--resonance uncertainty law | `APS-R1`, `APS-R20` |
