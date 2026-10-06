# IA-R3 — Integral Repayment And Noncoprime Sheets

Date: 2026-07-26

Status: comparison-audited canonical-family draft; source files and the
monolithic canonical file remain unchanged

This file follows
[`results-file-standard.md`](../../../results-file-standard.md), including its
stable-label, status, scope, derivation, and reusable-named-subresult rules.
It is the contained canonical draft for the `IA-R3` family and uses
[`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).
The master retains the established component tags `IA-R3.1`--`IA-R3.33`;
the nine accepted companions follow the live numbering order as
`IA-R3.34`--`IA-R3.42`.

## Definitions And Imported Foundations

Fix a positive-determinant row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

Its mechanical increments are

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

For every rooted legal bridge $L$, let $w(L)$ be its reconstructed rooted
binary word and put $\rho(L):=\rho(w(L))$.

Write

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
```

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_{\mathrm{red}}=\mathsf U-\mathsf V,
```

and

```math
D_{\mathrm{cof}}
:=
\frac{D}{D_{\mathrm{red}}}
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}.
```

Choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$. The twisted sheet Knight
ring, transfer factor, and outer sheet transfer are

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k),
```

```math
f_d:=2S^cY^{z_0}-3,
\qquad
(\mathsf A_d^{\mathrm{out}}\mathbf r)_s
:=
\mathsf U r_{s+1}-\mathsf V r_s.
```

The ring is free of rank $du_0=u$ over $\mathbb Z$, hence torsion-free.
Put

```math
W_{\mathrm{in}}
:=
\sum_{r=0}^{u_0-1}
3^{u_0-1-r}(2S^cY^{z_0})^r,
```

```math
W_{\mathrm{out}}
:=
\sum_{\ell=0}^{d-1}
(\mathsf U S)^\ell\mathsf V^{d-1-\ell},
\qquad
W:=W_{\mathrm{in}}W_{\mathrm{out}}.
```

For the coprime repayment interface, use

```math
P_2(X):=X^u-2,
\qquad
P_3(X):=X^n-3,
\qquad
f_1(X):=2X^z-3,
```

```math
W^{(2)}
:=
\sum_{r=0}^{u-1}3^{u-1-r}(2X^z)^r.
```

Let $\gamma\in\mathbb Z/D\mathbb Z$ be the canonical Knight unit satisfying
$\gamma^u=2$ and $\gamma^n=3$.

For a source polynomial $Q$ of degree less than $u$, define

```math
\beta_Q^{(2)}
:=
\frac1D[QW^{(2)}]_{P_2},
\qquad
\boldsymbol\beta^{(2)}[Q]_r
:=
[X^r]\beta_Q^{(2)}.
```

The following proved results are imported at their exact scopes.

- `IA-R1` supplies the Smith form and cyclic quotient
  $\mathscr K_d/(f_d)\cong\mathbb Z/D\mathbb Z$ and, for $d=1$, the
  coprime quotient criterion.
- `IA-R2` supplies the exact legal bridge language, sheet boundary complex,
  Green response, coarea decomposition, and the concatenated reduced-block
  derivative identity.
- `CBR-R2`--`CBR-R3` supply, on coprime positive-$D$ rows, the canonical
  Knight boundary $Q_L^{\mathrm K}$, dense profile $\mathcal V_L$, legality,
  layer decomposition, and boundary norm bounds used below.
- `RBN-R7` supplies the exact coprime integral repayment quotient and content
  test. Its use below is always restricted to coprime positive-$D$ rows.
- The external positive-cycle basin through $2^{71}$ and Laurent's
  two-logarithm estimate are imported only where explicitly stated.

For the sheet statements, let
$\boldsymbol\delta=(\delta_s)_{s\in\mathbb Z/d\mathbb Z}\in\mathbb Z^d$ and
define the orientation-fixed cofactor functional

```math
\Theta(\boldsymbol\delta)
:=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}\delta_s.
```

When reduced legal blocks occur, they are rooted endpoint-marked paths

```math
L^{[s]}
=
(L_t^{[s]})_{0\le t\le u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0,
```

and every cyclic sum uses only $0\le t<u_0$. Put

```math
\omega_t^{(0)}
:=
2^{t+\lfloor tz_0/u_0\rfloor}3^{u_0-1-t},
```

while the full-row mechanical weight is

```math
\omega_t
:=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
:=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(1-2^{-L_t^{[s]}}\right),
```

and

```math
\chi_{\mathrm{sh}}(L^{[s]})
:=
\left[
\mathsf U^{-1}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
\right]_{D_{\mathrm{red}}}.
```

Individual reduced blocks are never rerooted or reversed.

## IA-R3.0 — Master Integral Repayment And Noncoprime-Sheet Theorem

**Status: Proved.** Statements invoking the verified $2^{71}$ basin are
`Proved conditional` on that imported finite verification. All other
components have the hypotheses displayed beside them.

### Integral Inner–Outer Repayment

The integral cofactors satisfy

```math
\boxed{
f_dW_{\mathrm{in}}=\mathsf U S-\mathsf V,
\qquad
(\mathsf U S-\mathsf V)W_{\mathrm{out}}=D,
\qquad
f_dW=D.}
\tag{IA-R3.1}
```

Consequently, for $V\in\mathscr K_d$,

```math
\boxed{
f_dU=V\text{ for some }U\in\mathscr K_d
\iff
WV\in D\mathscr K_d,
\qquad
U=WV/D.}
\tag{IA-R3.2}
```

Repayment is equivalent to compatible repayment of both sheet-boundary
components:

```math
\boxed{
f_dU=V
\iff
\begin{cases}
f_dB_Y=(Y-1)V,\\
f_dB_S=(S-1)V,
\end{cases}
\qquad
U=J_YB_Y-2J_SB_S,}
\tag{IA-R3.3}
```

where

```math
J_Y=1+Y+\cdots+Y^{u_0-1},
\qquad
J_S=\frac{S^k-1}{S-1},
```

and $J_Y(Y-1)-2J_S(S-1)=1$ in $\mathscr K_d$.

The outer sheet quotient has the exact cyclic extension

```math
\boxed{
0
\longrightarrow
\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\longrightarrow
\mathbb Z/D\mathbb Z
\longrightarrow
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\longrightarrow0,}
\tag{IA-R3.4}
```

which splits exactly when

```math
\boxed{
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=
\gcd(D_{\mathrm{red}},d)
=1.}
\tag{IA-R3.5}
```

When $d=1$, for every $Q\in\mathbb Z[X]_{<u}$,

```math
\boxed{
Q(\gamma)\equiv0\pmod D
\iff
\beta_Q^{(2)}\in\mathbb Z[X]_{<u}
\text{ and }
Q=f_1\beta_Q^{(2)}
\text{ in }\mathbb Z[X]/(P_2),}
\tag{IA-R3.6}
```

and the quotient is unique, with

```math
\boxed{
D\beta_Q^{(2)}=[QW^{(2)}]_{P_2}.}
\tag{IA-R3.7}
```

### Integral Sheet Potentials, Work, And Decoder

For every integral defect vector,

```math
\boxed{
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\iff
\boldsymbol\delta
=
q\mathbf1+\mathsf A_d^{\mathrm{out}}\mathbf r
\quad
(q\in\mathbb Z,\ \mathbf r\in\mathbb Z^d).}
\tag{IA-R3.8}
```

The only ambiguity is

```math
(q,\mathbf r)
\sim
(q-D_{\mathrm{red}}m,\mathbf r+m\mathbf1),
\qquad m\in\mathbb Z.
```

Thus the anchored and minimum-normalized representatives
$\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)$ and
$\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta)$ have the common
cyclic gradient

```math
\mathbf c^{\mathrm{sh}}(\boldsymbol\delta)
:=
\nabla\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
=
\nabla\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta).
```

Every potential representative satisfies

```math
\boxed{
\langle\boldsymbol\delta,\nabla\mathbf r\rangle
=
\frac{\mathsf U+\mathsf V}{2}
\|\nabla\mathbf r\|_2^2.}
\tag{IA-R3.9}
```

If $\mathbf r$ is nonconstant, then

```math
\boxed{
\operatorname{osc}(\boldsymbol\delta)
\ge
\mathsf U+\mathsf V.}
\tag{IA-R3.10}
```

Equality holds exactly when a gauge shift makes
$\mathbf r=\mathbf1_A$ for a nonempty proper cyclic sheet set $A$; the
nonconstant defect values are $\mathsf U$ at entrances,
$D_{\mathrm{red}}$ inside, $-\mathsf V$ at exits, and $0$ outside.

In the concatenated legal-block domain of `IA-R2`, put

```math
M:=\operatorname{ht}(L),
```

and

```math
B_s:=-2^M(\delta_{s+1}-\delta_s).
```

Let $S$ also denote the forward cyclic shift on sheet vectors:

```math
(S\mathbf r)_s:=r_{s+1}.
```

Then

```math
\boxed{
\mathbf B
=
-2^M\mathsf A_d^{\mathrm{out}}\nabla\mathbf r,
\qquad
\langle S\mathbf r,\mathbf B\rangle
=
2^{M-1}(\mathsf U+\mathsf V)
\|\nabla\mathbf r\|_2^2.}
\tag{IA-R3.11}
```

If $\mathbf r$ is nonconstant, an integral superlevel set contains a cyclic
component $[a,b)$ with

```math
\boxed{
\delta_{a-1}-\delta_{b-1}
\ge
\mathsf U+\mathsf V.}
\tag{IA-R3.12}
```

For blocks of height at most $H$, define

```math
\mathcal M_0:=\sum_{t=0}^{u_0-1}\omega_t^{(0)},
\qquad
B_H:=(1-2^{-H})\mathcal M_0,
\qquad
C_H^{\mathrm{sh}}:=\left\lfloor B_H/\mathsf U\right\rfloor.
```

Every cofactor-admissible legal loss vector satisfies

```math
\boxed{
|c_s^{\mathrm{sh}}(\boldsymbol\delta)|
\le C_H^{\mathrm{sh}}
<u_0/3.}
\tag{IA-R3.13}
```

Assume $4C_H^{\mathrm{sh}}<D_{\mathrm{red}}$ and put

```math
h_s
:=
\operatorname{cent}_{D_{\mathrm{red}}}
\left(
\chi_{\mathrm{sh}}(L^{[s]})
-
\chi_{\mathrm{sh}}(L^{[0]})
\right).
```

Cofactor closure is equivalent to the exact decoded carries

```math
\boxed{
d\mid\sum_sh_s,
\quad
c_0^{\mathrm{sh}}=-\frac1d\sum_sh_s,
\quad
c_s^{\mathrm{sh}}=c_0^{\mathrm{sh}}+h_s,
\quad
|c_s^{\mathrm{sh}}|\le C_H^{\mathrm{sh}},}
\tag{IA-R3.14}
```

the anchored potential integration

```math
\boxed{
r_0=0,
\qquad
r_{s+1}=r_s+c_s^{\mathrm{sh}},
\qquad
r_d=0,}
\tag{IA-R3.15}
```

and constancy in $s$ of

```math
\boxed{
q_s
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
-
(\mathsf U r_{s+1}-\mathsf V r_s).}
\tag{IA-R3.16}
```

Let $w^{[s]}:=w(L^{[s]})$ be the rooted binary reduced block reconstructed
from the rooted bridge $L^{[s]}$, and abbreviate its least cylinder pair by

```math
\operatorname{ent}_s:=\operatorname{ent}(w^{[s]}),
\qquad
\operatorname{end}_s:=\operatorname{end}(w^{[s]}),
```

and put $\tau_s:=\operatorname{end}_s-\operatorname{ent}_s$. Then

```math
\boxed{
\chi_{\mathrm{sh}}(L^{[s]})
-
\chi_{\mathrm{sh}}(L^{[s']})
\equiv
\tau_{s'}-\tau_s
\pmod{D_{\mathrm{red}}}.}
\tag{IA-R3.17}
```

### Integral Seams And Legal Consequences

Write every integral lift of a least cylinder pair uniquely as

```math
\widehat R_s
=
\operatorname{ent}_s+\mathsf U k_s,
\qquad
\widehat H_s
=
\operatorname{end}_s+\mathsf V k_s.
```

The cofactor class vanishes exactly when some $a\in\mathbb Z$ gives constant
seams

```math
\boxed{
\widehat H_s-\widehat R_{s+1}=a
\qquad(s\bmod d).}
\tag{IA-R3.18}
```

A common lift shift changes $a$ by $-D_{\mathrm{red}}m$. The full integral
obstruction vanishes exactly when

```math
\boxed{
a\equiv0\pmod{D_{\mathrm{red}}},}
\tag{IA-R3.19}
```

in which case a common gauge gives exact cyclic gluing
$\widehat H_s=\widehat R_{s+1}$.

For `IA-R3.20`--`IA-R3.23`, assume $z_0<u_0$. Every maximum-rooted legal
reduced block begins with parity bits `11`; therefore

```math
\boxed{
\operatorname{ent}_s\equiv3\pmod4,
\qquad
\widehat R_s-\widehat R_{s+1}\in4\mathbb Z.}
\tag{IA-R3.20}
```

For a cofactor-closed tuple this gives

```math
\boxed{
\begin{array}{ll}
\text{either}
&
L^{[0]}=\cdots=L^{[d-1]}
\text{ and the concatenated word is a proper power},\\[1mm]
\text{or}
&
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V).
\end{array}}
\tag{IA-R3.21}
```

Every height-$H$ legal reduced bridge satisfies

```math
L_t^{[s]}
\le
\min\left\{
H,
\left\lfloor\frac{tz_0}{u_0}\right\rfloor
\right\},
```

so the exact legal loss envelope is

```math
\boxed{
B_H^{\mathrm{leg}}
:=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(
1-
2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}
\right).}
\tag{IA-R3.22}
```

Hence

```math
\boxed{
B_H^{\mathrm{leg}}<4(\mathsf U+\mathsf V)
\Longrightarrow
\text{no least-period noncoprime integer-admissible bridge of height }\le H.}
\tag{IA-R3.23}
```

Exact formula evaluation on the reduced closest positive rows gives first
survivors $(78,49)$ for $H=2$, $(73,46)$ for $H=3$, and $(65,41)$ for
$H=4$ or unrestricted height. At $(78,49)$ the sheet-carry alphabet is
$\{-4,0,4\}$.

Under full positive integral gluing,

```math
\boxed{
\max_s k_s
\le
\left\lfloor\frac{\mathsf V-1}{D_{\mathrm{red}}}\right\rfloor,
\qquad
\widehat R_s
<
\frac{\mathsf U^2}{D_{\mathrm{red}}}.}
\tag{IA-R3.24}
```

Conditional on the imported verified basin through $2^{71}$,

```math
\boxed{
\frac{\mathsf U^2}{D_{\mathrm{red}}}\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on the reduced row}.}
\tag{IA-R3.25}
```

The first reduced closest row where this ceiling exceeds that basin is
$(65,41)$, with
$\log_2(\mathsf U^2/D_{\mathrm{red}})=71.4551448\ldots$.

If distinct legal blocks first differ at temporal phase $t$, then

```math
\boxed{
v_2
\left(
\operatorname{ent}_s
-
\operatorname{ent}_{s'}
\right)
=
\left\lfloor\frac{tn_0}{u_0}\right\rfloor
-
\max\{L_t^{[s]},L_t^{[s']}\}.}
\tag{IA-R3.26}
```

Adjacent distinct height-$H$ blocks in a constant-seam tuple obey

```math
\boxed{
t
<
\frac{u_0}{n_0}
\left(
H+\log_2\frac{u_0}{3}+1
\right).}
\tag{IA-R3.27}
```

Under full gluing, the finite states $(L^{[s]},k_s)$ satisfy

```math
\boxed{
\operatorname{end}_s+\mathsf V k_s
=
\operatorname{ent}_{s+1}+\mathsf U k_{s+1},
\qquad
k_{s+1}
=
\left\lfloor
\frac{\operatorname{end}_s+\mathsf V k_s}{\mathsf U}
\right\rfloor.}
\tag{IA-R3.28}
```

The next entrance residue modulo $\mathsf U$ is forced, and cylinder
uniqueness makes this a deterministic finite partial map. This statement
does not exclude nontrivial directed cycles in that map.

### Universal Cofactor And Cyclotomic Gates

Let $\rho_{\mathrm{mech}}(n,u)$ be the rooted mechanical translation
numerator. Then

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
:=
\rho_{\mathrm{mech}}(n,u)-\rho(L)
\in\mathbb Z_{\ge0}.
```

The factorization
$\rho_{\mathrm{mech}}(n,u)
=D_{\mathrm{cof}}\rho_{\mathrm{mech}}(n_0,u_0)$ gives

```math
\boxed{
D\mid\rho(L)
\Longrightarrow
D_{\mathrm{cof}}
\mid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u).}
\tag{IA-R3.29}
```

For a legal singleton bridge $e_t$,
$\Delta_{\mathrm{mech}}^{\mathrm{root}}(e_t;n,u)=\omega_t/2$. Since
$D_{\mathrm{cof}}>1$ and $\gcd(D_{\mathrm{cof}},6)=1$,

```math
\boxed{
d>1
\Longrightarrow
D\nmid\rho(e_t)
\quad\text{for every legal singleton }e_t.}
\tag{IA-R3.30}
```

On the concatenated reduced-block domain, let $K$ be any legal reduced
bridge for which $K+e_t$ is legal. Form $L$ by using $K+e_t$ in the sheets
of a nonempty proper set $E\subsetneq\{0,\ldots,d-1\}$ and $K$ elsewhere.
With

```math
\delta
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K+e_t)
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K)
=
\omega_t^{(0)}2^{-K_t-1},
```

one has

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
D_{\mathrm{cof}}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K)
+
\delta
\sum_{s\in E}
\mathsf U^s\mathsf V^{d-1-s},
\qquad
D_{\mathrm{cof}}
\nmid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u).}
\tag{IA-R3.31}
```

Thus $D\nmid\rho(L)$. The repeated background and number of defective sheets
are unrestricted; the proper-subset and common-unit-defect hypotheses are
essential.

For the canonical inverse-power sheet defect

```math
\delta^{\mathrm{sh}}(S)
:=
\sum_{s=0}^{d-1}\delta_sS^{-s},
```

use its ordinary polynomial reversal
$S^{d-1}\delta^{\mathrm{sh}}(S)$. Write

```math
\Phi_e(\mathsf U,\mathsf V)
:=
\mathsf V^{\varphi(e)}\Phi_e(\mathsf U/\mathsf V).
```

Cofactor closure implies, for every $e\mid d$ with $e>1$,

```math
\boxed{
\Phi_e(\mathsf U,\mathsf V)
\mid
\operatorname{Res}_S
\left(
S^{d-1}\delta^{\mathrm{sh}}(S),\Phi_e(S)
\right).}
\tag{IA-R3.32}
```

If exactly two defect coefficients $\delta_i,\delta_j$ are nonzero units
modulo $D_{\mathrm{cof}}$, with $i<j$ and
$q=d/\gcd(d,j-i)$, then closure also implies

```math
\boxed{
D_{\mathrm{cof}}
\mid
\delta_j^q-(-1)^q\delta_i^q.}
\tag{IA-R3.33}
```

These are necessary gates only. A zero component resultant is an exact
cyclotomic cancellation pattern, and divisibility of a nonzero resultant is
not sufficient for legal admissibility.

### Proof Of IA-R3.0

The two geometric-series identities in `IA-R3.1` are direct telescoping.
If $f_dU=V$, then $WV=DU$. Conversely, $WV=DZ$ implies
$D(V-f_dZ)=0$; torsion-freeness of $\mathscr K_d$ proves `IA-R3.2`.
Commutativity gives the forward boundary repayment, while injectivity of
multiplication by $f_d$, the curl-free relation, and the displayed Bézout
identity reconstruct $U$, proving `IA-R3.3`.

Augmentation $S\mapsto1$ in the outer sheet circuit has cyclic kernel of
order $D_{\mathrm{cof}}$ and cyclic target of order $D_{\mathrm{red}}$.
This proves `IA-R3.4`; the cyclic extension splits precisely when the two
orders are coprime, and
$D_{\mathrm{cof}}\equiv d\mathsf V^{d-1}\pmod{D_{\mathrm{red}}}$ proves
`IA-R3.5`. The coprime quotient theorem and `IA-R3.1` at $d=1$ prove
`IA-R3.6`--`IA-R3.7`.

Solving the outer cyclic recurrence and imposing closure yields
`IA-R3.8` and its gauge ambiguity. Expanding
$\langle\mathsf A_d^{\mathrm{out}}\mathbf r,\nabla\mathbf r\rangle$
cyclically gives `IA-R3.9`. Integer coarea yields the oscillation bound,
its equality case, and the chord `IA-R3.10`--`IA-R3.12`; the sheet derivative
from `IA-R2` and cyclic summation by parts give `IA-R3.11`.
The legal loss envelope bounds the weighted averages, giving `IA-R3.13`.
Reduction modulo $D_{\mathrm{red}}$, centered lifting under
$4C_H^{\mathrm{sh}}<D_{\mathrm{red}}$, zero-sum integration, and the
constant-intercept test prove `IA-R3.14`--`IA-R3.17`.

The potential equations translate in both directions to constant seams.
A common lift absorbs the seam exactly modulo $D_{\mathrm{red}}$, proving
`IA-R3.18`--`IA-R3.19`. Legality forces initial bits `11` when $z_0<u_0$;
reduction modulo four, followed by `IA-R3.9`, proves
`IA-R3.20`--`IA-R3.21`. Coordinatewise monotonicity proves the exact
envelope and exclusion `IA-R3.22`--`IA-R3.23`. A maximal-lift seam gives
`IA-R3.24`; the imported basin gives `IA-R3.25`. Cylinder uniqueness at the
first differing bit proves `IA-R3.26`, the carry bound yields `IA-R3.27`,
and Euclidean division plus cylinder uniqueness proves `IA-R3.28`.

Finally, split the mechanical sum into $d$ reduced periods to obtain
`IA-R3.29`. The singleton loss is a $2$-$3$ monomial and the cofactor is
coprime to six, proving `IA-R3.30`. In `IA-R3.31`, the proper geometric
subsum is strictly between $0$ and $D_{\mathrm{cof}}$ and $\delta$ is a
unit modulo the cofactor. Factoring $D_{\mathrm{cof}}$ into homogeneous
cyclotomic factors and applying the resultant Bézout identity proves
`IA-R3.32`; the order of $S^{j-i}$ proves `IA-R3.33`.

## IA-R3.34 — Legal Reduced-Block Loss And Fourier Congruence

Source code: `CRF-R48`.

**Status: Proved** for concatenated endpoint-zero legal reduced bridges on a
noncoprime row.

Let $d>1$ and concatenate arbitrary rooted legal reduced blocks by

```math
L_{su_0+t}:=L_t^{[s]}.
```

Then $L$ is legal, and

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L^{[s]};n_0,u_0).}
```

Fix a baseline reduced bridge $K$ and put

```math
\delta_s
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K),
\qquad
\vartheta:=\mathsf U\mathsf V^{-1}
\pmod{D_{\mathrm{cof}}}.
```

Equivalently, the canonical inverse-power sheet polynomial satisfies

```math
\delta^{\mathrm{sh}}(\mathsf V/\mathsf U)
=
\sum_{s=0}^{d-1}\vartheta^s\delta_s
\pmod{D_{\mathrm{cof}}}.
```

Then

```math
\boxed{
D_{\mathrm{cof}}
\mid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\iff
\sum_{s=0}^{d-1}\vartheta^s\delta_s
\equiv0\pmod{D_{\mathrm{cof}}}.}
```

Indeed,

```math
\left\lfloor
\frac{(su_0+t)z}{u}
\right\rfloor
=
sz_0+
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

so the full weight is
$\mathsf U^s\mathsf V^{d-1-s}\omega_t^{(0)}$.
Endpoint zeros preserve legality at each block junction. Splitting the sum
proves the decomposition; subtracting the baseline contribution and dividing
by the unit $\mathsf V^{d-1}$ proves the Fourier congruence.

## IA-R3.35 — Positive Primitive Repayment And Exact Orbit Recovery

Source code: `CBR-R4`.

**Status: Proved** under the coprime positive-$D$ `CBR-R2` row hypotheses.
Orbit recovery assumes integer admissibility; full support additionally
assumes that the word is written with least period.

Let $M=\operatorname{ht}(L)$ and

```math
\mathcal V_L(X)
=
\sum_{r=0}^{u-1}v_r(L)X^{u-1-r},
\qquad
v_r(L)=2^{M-L_r^{\mathrm K}}.
```

Here $r_t=[tz]_u$ is the Knight rank of temporal phase $t$.

The canonical boundary identity is

```math
Q_L^{\mathrm K}
=
(X-1)\mathcal V_L-2^MP_2.
```

Therefore $Q_L^{\mathrm K}$ is admissible exactly when $\mathcal V_L$ is,
they have the same common factor with $P_2$ over every residue field, and

```math
\operatorname{Res}_2(Q_L^{\mathrm K})
=
\pm\operatorname{Res}_2(\mathcal V_L).
```

Under admissibility, $\beta_{\mathcal V_L}^{(2)}$ is coefficientwise
positive and primitive. If

```math
\beta_{\mathcal V_L}^{(2)}
=
\sum_{r=0}^{u-1}
\boldsymbol\beta^{(2)}[\mathcal V_L]_rX^r,
\qquad
\eta_t
:=
\boldsymbol\beta^{(2)}[\mathcal V_L]_{u-1-r_t},
```

then

```math
2^{1+a_t}\eta_{t+1}-3\eta_t=2^{M-L_t},
\qquad
v_2(\eta_t)=M-L_t.
```

Thus $x_t:=\eta_t/2^{M-L_t}$ is a positive odd integer satisfying

```math
2^{g_t+1}x_{t+1}-3x_t=1,
\qquad
g_t=a_t+L_t-L_{t+1},
```

and is exactly the odd-phase orbit represented by $L$. Moreover,

```math
\beta_{Q_L^{\mathrm K}}^{(2)}
=
(X-1)\beta_{\mathcal V_L}^{(2)}
```

in $\mathbb Z[X]/(P_2)$. If the word has least period, every one of the $u$
coefficients of $\beta_{Q_L^{\mathrm K}}^{(2)}$ is nonzero.

The exact resultant quotient can be computed from either repayment
representative:

```math
\boxed{
\operatorname{Res}_2(Q_L^{\mathrm K})
=
\pm D\operatorname{Res}_2
\left(\beta_{Q_L^{\mathrm K}}^{(2)}\right)
=
\pm D\operatorname{Res}_2
\left(\beta_{\mathcal V_L}^{(2)}\right).}
```

The two representatives have the same common factor with $P_2$ over every
residue field.

For the proof, $X-1$ is a unit modulo $P_2$, since
$(X-1)(1+\cdots+X^{u-1})\equiv1$. Positivity follows from the positive
coefficients of $\mathcal V_L$ and $W^{(2)}$; primitivity follows from a
maximum-height coefficient $v_r=1$. Backward propagation from such a phase
in the coefficient recurrence proves the exact valuations. A zero internal
boundary coefficient would repeat both a height and an odd orbit coordinate,
contradicting least period; the wrapped coefficient is nonzero by its unequal
dyadic valuations.

## IA-R3.36 — All-Gap Packing And Plateau-Rank Complexity

Source code: `CBR-R5`.

**Status: Proved** for least-period integer-admissible legal bridges under
the coprime positive-$D$ `CBR-R2` hypotheses. The final cycle-sequence
corollary additionally imports Laurent's estimate.

Write the source and repayment coefficients in temporal Knight order as

```math
q_t=[X^{r_t}]Q_L^{\mathrm K},
\qquad
\beta_t=
\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]_{r_t}.
```

Put

```math
M:=\operatorname{ht}(L),
\qquad
K:=\operatorname{plat}_{\mathrm K}(L).
```

They obey

```math
q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.
```

Across $\ell$ consecutive zero sources,

```math
3^\ell\mid\beta_t,
\qquad
|\beta_t|\ge3^\ell.
```

The $K$ nonzero source positions divide the cycle into gaps of lengths
$m_1,\ldots,m_K$, with $\sum_i m_i=u$. For every real $p\ge1$,

```math
\boxed{
\|\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]\|_p^p
\ge
\sum_{i=1}^K\frac{3^{pm_i}-1}{3^p-1}
\ge
\frac{K}{3^p-1}
\left(3^{pu/K}-1\right).}
```

In particular, with
$\delta_{\mathrm{row}}:=D/2^n$,

```math
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta_{\mathrm{row}}}
\|Q_L^{\mathrm K}\|_1
\le
\frac{2K\|Q_L^{\mathrm K}\|_\infty}
{3\delta_{\mathrm{row}}},
```

and the `CBR-R3` envelope gives

```math
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta_{\mathrm{row}}}
\left((K+1)2^M-K\right)
\le
\frac{2}{3\delta_{\mathrm{row}}}
\left((K+1)2^{K-2}-K\right).
```

For any sequence with $u_j\to\infty$ and
$\log(1/\delta_{\mathrm{row},j})=o(\sqrt{u_j})$,

```math
K_j
\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt{u_j}.
```

For a sequence of hypothetical nontrivial positive integer cycles, Laurent's
Corollary 2 with $m=10$ and $C_2(10)=25.2$ gives, with
$\mathcal L_j=n_j\log2-u_j\log3$ and $c=1+2/\log3$,

```math
\log\mathcal L_j
\ge
-25.2\log3
\left[
\max\{\log(cu_j)+0.38,10\}
\right]^2.
```

It follows that
$\log(1/\delta_{\mathrm{row},j})=O((\log u_j)^2)
=o(\sqrt{u_j})$ and therefore

```math
K_j
\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt{u_j}.
```

The recurrence iterated across a zero gap proves the divisibility. Full
support from `IA-R3.35` makes the divisible endpoint nonzero. Summing the
resulting geometric lower bounds and applying convexity proves the norm
packing. The Green cofactor formula bounds the largest repayment coefficient
by $2\|Q_L^{\mathrm K}\|_1/(3\delta_{\mathrm{row}})$; the longest gap and
the boundary envelope give the finite inequalities. Taking logarithms yields
the sequence bound. This is not a statement about an isolated row with
unquantified asymptotics.

## IA-R3.37 — Constant-Coefficient Repayment Energy

Source code: `CBR-R6`.

**Status: Proved** for every integer-admissible canonical boundary polynomial
under the coprime positive-$D$ `CBR-R2` hypotheses.

Put

```math
\alpha:=2^{1/u},
\qquad
\mathfrak a:=2^{n/u},
\qquad
\bar q_t:=\alpha^{r_t}q_t,
\qquad
\bar\beta_t:=\alpha^{r_t}\beta_t.
```

Then

```math
\bar q_{t+1}
=
\mathfrak a\bar\beta_t-3\bar\beta_{t+1}.
```

The Fourier eigenvalues are, up to phase,

```math
\lambda_k=\mathfrak a-3e^{2\pi ik/u},
\qquad
|\lambda_k|^2
=
(\mathfrak a-3)^2
+
12\mathfrak a\sin^2(\pi k/u).
```

Hence the exact energy and boundary-work identities are

```math
\boxed{
\sum_t\bar q_t^2
=
(\mathfrak a-3)^2\sum_t\bar\beta_t^2
+
3\mathfrak a
\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2,}
```

```math
\boxed{
\sum_t\bar q_{t+1}\bar\beta_t
=
(\mathfrak a-3)\sum_t\bar\beta_t^2
+
\frac32
\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2.}
```

Since $\bar q$ has exactly $\operatorname{plat}_{\mathrm K}(L)$ nonzero
terms, at least one boundary term is at least the second displayed total
divided by $\operatorname{plat}_{\mathrm K}(L)$.

The identity
$\alpha^{r_{t+1}}2^{1+a_t}=\mathfrak a\alpha^{r_t}$
removes the floor fluctuation. Fourier diagonalization proves the energy.
Multiplication by $\bar\beta_t$, cyclic summation, and

```math
\sum_t\bar\beta_t(\bar\beta_t-\bar\beta_{t+1})
=
\frac12\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2
```

prove the work identity and its localized average consequence.

## IA-R3.38 — Folded Two-Wall Repayment

Source code: `RBN-R12a`.

**Status: Proved** on coprime positive-$D$ rows with $z<u$, for an integrally
repayable source $Q$; the sign restrictions additionally assume that $Q$ is
a cap polynomial and use its positivity on the positive real axis.

Put $m=u-z$ and split the unique dyadic repayment quotient as

```math
\beta_Q^{(2)}=\beta_0+X^m\beta_1,
\qquad
\deg\beta_0<m,
\qquad
\deg\beta_1<z.
```

Then

```math
\boxed{
Q=(2X^z-3)\beta_0+(4-3X^{u-z})\beta_1.}
```

Moreover,

```math
\operatorname{Res}(2X^z-3,4-3X^{u-z})=\pm D,
```

and the associated rank-$u$ two-wall map has Smith form
$\operatorname{diag}(1,\ldots,1,D)$.

For a cap source $Q_J^{\mathrm K}$, put

```math
\alpha_{\mathrm{wall}}:=(3/2)^{1/z},
\qquad
\beta_{\mathrm{wall}}:=(4/3)^{1/(u-z)}.
```

Then $D>0$ is equivalent to
$\alpha_{\mathrm{wall}}<\beta_{\mathrm{wall}}$, and

```math
\beta_1(\alpha_{\mathrm{wall}})>0,
\qquad
\beta_0(\beta_{\mathrm{wall}})>0.
```

Comparing wrapped coefficients in
$Q=f_1\beta_Q^{(2)}$ gives the folded identity. The binomial resultant and
the cyclic cokernel give the Smith form. Cap positivity follows directly
from its interval representation for $0<x\le1$ and from its reciprocal
representation for $x\ge1$; evaluation at the two positive wall roots proves
the signs.

## IA-R3.39 — Reciprocal Positive Cap Representatives

Source code: `RBN-R12b`.

**Status: Proved** for every admissible cap $J$ on a coprime positive-$D$
row.

Let $B=1+\max J$ and use the canonical reciprocal boundary

```math
\widetilde Q_J^{\mathrm K}(X)
=
1-(1-X)\sum_{r\in J}X^r.
```

For $y=\gamma^{-1}$ in the finite row quotient, admissibility gives

```math
(1-y)\sum_{r\in J}y^r=1,
```

```math
\sum_{r\in J}y^r
=
2\sum_{r=0}^{u-1}y^r,
\qquad
2\sum_{r\in J}y^r
=
3\sum_{r=0}^{n-1}y^r.
```

Define the positive-coefficient polynomials

```math
H_{2,J}
:=
2\sum_{r=0}^{u-1}X^r-\sum_{r\in J}X^r,
```

```math
H_{3,J}
:=
3\sum_{r=0}^{n-1}X^r-2\sum_{r\in J}X^r.
```

Then

```math
\widetilde Q_J^{\mathrm K}
=(1-X)H_{2,J}+(2X^u-1),
```

```math
2\widetilde Q_J^{\mathrm K}
=(1-X)H_{3,J}+(3X^n-1),
```

and

```math
\boxed{
2^{u-B}|\operatorname{Res}_2(Q_J^{\mathrm K})|
=
|\operatorname{Res}(2X^u-1,H_{2,J})|,}
```

```math
\boxed{
2^{n-1}3^{n-B}|\operatorname{Res}_3(Q_J^{\mathrm K})|
=
|\operatorname{Res}(3X^n-1,H_{3,J})|.}
```

The geometric identities use $y^u=1/2$, $y^n=1/3$, and the fact that
$1-y$ is a unit at every prime dividing $D$. The polynomial identities are
their cleared forms. Reciprocal-root substitution in the resultant products
gives the exact powers of $2$ and $3$.

## IA-R3.40 — Reduced Folded-Operator Cokernel Boundary

Source code: `RBN-R12d`.

**Status: Proved** for every noncoprime positive-$D$ row.

Multiplication by the explicit polynomial $2X^z-3$ on
$\mathbb Z[X]/(P_2)$ preserves the decomposition by exponent classes modulo
$d$. On each class it is the reduced coprime operator. Therefore

```math
\boxed{
\operatorname{coker}(m_{2X^z-3})
\cong
(\mathbb Z/D_{\mathrm{red}}\mathbb Z)^d,
\qquad
\det(m_{2X^z-3})
=
\pm D_{\mathrm{red}}^d.}
```

Indeed, writing $Y=X^d$ makes each residue-class summand free of rank $u_0$,
and the coprime Smith-form calculation applies independently to all $d$
summands.

This is a negative boundary: the folded operator sees $d$ reduced moduli,
not the full modulus $D=D_{\mathrm{red}}D_{\mathrm{cof}}$. It cannot replace
the sheet cofactor layer in `IA-R3.0`.

## IA-R3.41 — Exact Finite Height-Two Wall Crossing

Source code: `RT-R11`.

**Status: Computer-assisted proved** on every reduced closest positive row
with $2\le u_0\le306$, with exhaustive short-code classification at
$(23,14)$.

Here a reduced closest positive row means

```math
n_0=\lceil u_0\lambda_3\rceil,
\qquad
\gcd(n_0,u_0)=1,
\qquad
D_{\mathrm{red}}>0.
```

The declared domain contains 187 such rows. For a reduced row define

```math
a_t^{(0)}
:=
\left\lfloor\frac{(t+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

and

```math
\Delta_{\max}^{(2)}(n_0,u_0)
:=
\max_{\substack{
L_0=L_{u_0}=0\\
0\le L_t\le2\\
L_{t+1}\le L_t+a_t^{(0)}
}}
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}(1-2^{-L_t}).
```

An exact three-state dynamic program gives

```math
\Delta_{\max}^{(2)}(21,13)
=3{,}492{,}780
<
2^{21}+3^{13}
=3{,}691{,}475,
```

but

```math
\boxed{
\Delta_{\max}^{(2)}(23,14)
=13{,}682{,}436
>
2^{23}+3^{14}
=13{,}171{,}577.}
```

Thus $(23,14)$ is the first wall crossing in the declared finite domain.
Its complete height-two language has 11,169 bridges, with 11,169 distinct
losses and 11,169 distinct translated codes. Here
$C_2^{\mathrm{sh}}=1$. Exactly 12 unordered pairs enter the short-decoder
range. For a rooted bridge in this paragraph, abbreviate

```math
\tau(L)
:=
\operatorname{end}(w(L))-\operatorname{ent}(w(L)),
```

where $w(L)$ is its reconstructed rooted binary block. Each retained pair has

```math
\chi_{\mathrm{sh}}(L')-\chi_{\mathrm{sh}}(L)=2,
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L')
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=2{,}354{,}660,
\qquad
\tau(L')-\tau(L)=-2,
```

decoded carry $(-1,1)$, and intercept oscillation

```math
(2^{23}+3^{14})-2{,}354{,}660
=10{,}816{,}917>0.
```

Hence none has constant intercept.

The dynamic program retains the exact maximum partial loss for every terminal
height in $\{0,1,2\}$ after each phase. At $(23,14)$ independent exhaustive
enumeration checks every legal transition, hashes every code pair in the
decoder range, and applies the exact carry/intercept test. The raw certificate
and command are recorded in
[`rt_legal_loss_wall_20260722_summary.md`](../../../../../working_data/resonant_transfer/rt_legal_loss_wall_20260722_summary.md).
Nothing beyond the stated finite row range or height cap is claimed.

## IA-R3.42 — Positive Top-Layer Peel

Source code: `RT-R15`.

**Status: Proved** as an identity under the `IA-R3.35` positive dense
repayment and its exact dyadic valuations.

Let

```math
(\mathsf A_a^{\mathrm{br}}U)_t
=
2^{a_t+1}U_{t+1}-3U_t
=
d_t,
\qquad
d_t=2^{M-L_t},
```

where $M=\operatorname{ht}(L)$, $U_t>0$, and
$v_2(U_t)=M-L_t$. Put

```math
J:=\{t:L_t=M\},
\qquad
e_t:=\mathbf1_J(t).
```

Then

```math
U_t':=\frac{U_t-e_t}{2}\in\mathbb Z_{\ge0}.
```

With

```math
L_t^-:=\min\{L_t,M-1\},
\qquad
d_t^-:=2^{M-1-L_t^-},
```

direct substitution gives

```math
\boxed{
(\mathsf A_a^{\mathrm{br}}U')_t
=
d_t^-+b_t^J,
\qquad
b_t^J=e_t-2^{a_t}e_{t+1}.}
```

Because $a_t\in\{0,1\}$ in this reduced mechanical setting,

```math
\boxed{
b_t^J\in\{-2,-1,0,1\}.}
```

Thus removing the top binary digit lowers the bridge height by one and
creates a bounded signed legal-boundary debt.

**Explicit non-result boundary.** It is not proved that the debt
$b^J$ can always be excluded by interval transfer or absorbed while
preserving positive integral repayment. That peel-absorption claim remains
conjectural and is not part of `IA-R3.42`.

## Current Family Boundary

The family proves exact all-row integral cofactor repayment, coprime quotient
repayment, the noncoprime sheet extension and decoder, legal reduced-block
loss/Fourier decomposition, positive primitive repayment and orbit recovery,
gap packing, repayment energy, two-wall and reciprocal realizations, the
reduced-operator negative boundary, one exact finite height-two certificate,
and the positive top-layer peel identity.

It does not prove that an arbitrary integral repayment has a positive legal
representative, that signed sheet repayments are separately positive, that
the folded reduced operator contains the missing sheet cofactor, that every
high bridge admits positivity-preserving peel absorption, or that the
deterministic finite lifted-cylinder map has no nontrivial cycle. In
particular, the family does not exclude all nontrivial positive integer
cycles.

## Source Map

| Canonical label | Source result | Source file | Exact role |
|---|---|---|---|
| `IA-R3.1`--`IA-R3.3` | `RT-R3`--`RT-R4` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | inner–outer cofactor factorization and compatible boundary repayment |
| `IA-R3.4`--`IA-R3.5` | `RT-R6` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | augmentation/cofactor extension and splitting criterion |
| `IA-R3.6`--`IA-R3.7` | `RBN-R7` | [`reciprocal-band-norm-results.md`](../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md) | unique coprime integral repayment quotient |
| `IA-R3.8`--`IA-R3.17` | `RT-R9` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | integral sheet potentials, work, oscillation, and short decoder |
| `IA-R3.18`--`IA-R3.19` | `RT-R12` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | lifted-cylinder seam factorization |
| `IA-R3.20`--`IA-R3.25` | `RT-R13` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | legal carry quantization, four-quantum alternative, envelope, and lift ceiling |
| `IA-R3.26`--`IA-R3.28` | `RT-R14` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | early divergence and finite lifted-cylinder graph |
| `IA-R3.29` | `CRF-R46` | [`constrained-rho-families-results.md`](../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md) | universal noncoprime cofactor gate |
| `IA-R3.30` | `CRF-R42` | [`constrained-rho-families-results.md`](../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md) | noncoprime singleton exclusion |
| `IA-R3.31` | `CRF-R49` | [`constrained-rho-families-results.md`](../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md) | identical unit-cell defects over a repeated background |
| `IA-R3.32`--`IA-R3.33` | `CRF-R53` | [`constrained-rho-families-results.md`](../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md) | cyclotomic and two-defect cofactor gates |
| `IA-R3.0` comparison surface | existing `IA-R3` master | [`ia-canonical-results.md`](../../results/ia-canonical-results.md) | prior consolidated statement and component numbering |
| `IA-R3.34` | `CRF-R48` | [`constrained-rho-families-results.md`](../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md) | legal block-loss decomposition and Fourier congruence |
| `IA-R3.35` | `CBR-R4` | [`central-bridge-results.md`](../../direct-exclusion/central-bridge/results/central-bridge-results.md) | positive primitive repayment and orbit recovery |
| `IA-R3.36` | `CBR-R5` | [`central-bridge-results.md`](../../direct-exclusion/central-bridge/results/central-bridge-results.md) | all-gap packing and plateau complexity |
| `IA-R3.37` | `CBR-R6` | [`central-bridge-results.md`](../../direct-exclusion/central-bridge/results/central-bridge-results.md) | constant-coefficient repayment energy |
| `IA-R3.38` | `RBN-R12a` | [`reciprocal-band-norm-results.md`](../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md) | folded two-wall quotient and signs |
| `IA-R3.39` | `RBN-R12b` | [`reciprocal-band-norm-results.md`](../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md) | reciprocal positive representatives and resultant transforms |
| `IA-R3.40` | `RBN-R12d` | [`reciprocal-band-norm-results.md`](../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md) | reduced folded-operator negative boundary |
| `IA-R3.41` | `RT-R11` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | finite height-two wall and decoder certificate |
| `IA-R3.42` | `RT-R15` | [`resonant-transfer-results.md`](../../shared-research/resonant-transfer/results/resonant-transfer-results.md) | exact positive top-layer peel; absorption excluded |
