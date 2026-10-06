# Green Envelope And Integer Shadowing Results

Date: 2026-08-04; maintained through 2026-08-15

Status: active standalone results layer; no positive-cycle exclusion or Green
no-crossing theorem claimed

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules.  It records the dynamic consequences that remain genuinely distinct
after comparison with the canonical Green/operator library.  Chronology and
strategy are in the
[`work ledger`](../work/green-envelope-shadowing-work.md), and the overlap and proof
disposition is in the
[`original proof audit`](../archive/audits/green-envelope-shadowing-proof-audit-2026-08-04.md)
and the later
[`coprime-boundary audit`](../../order-apery-carry/archive/audits/OAC-coprime-boundary-audit.md).

## 1. Setting And Reconciled Notation

Fix a positive loss-ladder row

```math
n>u>0,
\qquad
z:=n-u,
\qquad
0<z<u,
\qquad
D:=2^n-3^u>1.
```

For $0\le t\le u$, put

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
```

and for $0\le t<u$ put $a_t:=U_{t+1}-U_t$.  A displayed legal bridge is
$L=(L_t)_{0\le t\le u}$ with

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

Its zero-gap word is

```math
g_t(L):=a_t+L_t-L_{t+1}\in\mathbb Z_{\ge0}.
```

The common-clock zero-prefix coordinate is

```math
\boxed{
\mathfrak p_t(L)
:=
U_t-L_t
=
\sum_{s=0}^{t-1}g_s(L).}
\tag{GES-1.1}
```

This replaces the received temporary use of bare $P_t$, which is reserved
elsewhere for a suffix multiplier.  If $L$ is positive integer-admissible,
let $x_t(L)$ be its positive odd state at temporal phase $t$ and define the
common-clock scaled state

```math
\boxed{
X_t^{\mathrm{clk}}(L)
:=
2^{\mathfrak p_t(L)}x_t(L).}
\tag{GES-1.2}
```

For a pair $L,M$, use

```math
\Delta_t^{\mathrm{clk}}(M,L)
:=
X_t^{\mathrm{clk}}(M)-X_t^{\mathrm{clk}}(L).
```

The pairwise crossing flux is denoted
$\Phi_{\mathrm{cr}}(M,L)$ below.  The base $\mathsf G$ remains reserved for
genuine rational source-to-response inverse operators; no integral cofactor
or scaled trajectory introduced here is renamed a Green operator.

## 2. Imported Foundations And Overlap Boundary

The following results are imported only at their proved scope.

1. `IA-R2.0` supplies the legal bridge language, odd/bridge transfer gauge,
   genuine mechanical Green operator $\mathsf G_a^{\mathrm{br}}$, positive
   response, mechanical character, and numerator identities.
2. `IA-R2.14` gives arbitrary aligned same-row Green response.  The
   comparison recurrence below is a common-clock refinement, not a
   replacement theorem.
3. `IA-R2.27` decomposes bridge loss into nested bridge-height superlevels.
   GES-R1 instead decomposes the common-clock source into terminal zero-level
   pulses; the two layer systems are not identified.
4. `CTF-R7` and `CTF-R12a` give integral same-class coalescence and its finite
   signed-digit code.  They do not prove response sign.
5. `CTF-R13` proves that legal bridges form a distributive lattice under
   pointwise bridge minimum and maximum.  It does not imply legality of an
   envelope selected by response order at each phase.
6. `IA-R3.22`--`IA-R3.23` use a coordinatewise legal height ceiling to bound
   noncoprime reduced-block loss.  That static extremal bridge is not the
   response-selected pairwise envelope of GES-R3.
7. `IA-R3.37` gives a Fourier repayment-energy identity for canonical
   boundary polynomials.  The crossing-energy identity below concerns a
   different pairwise source redistribution and is not that theorem under a
   new name.
8. `OAC-R1`--`OAC-R2` give normalized positive ideal mass and the full-zero
   ladder. `OAC-R5`, `OAC-R13`, and `OAC-R15` give the first-crossing defect,
   strict unit-carry obstruction, and cover-star bounds used in GES-R6.

The accumulated zero prefix $\mathfrak p_t(L)=U_t-L_t$ is already implicit
in the canonical identity for the physical odd position
$j_t=t+U_t-L_t$.  What is new here begins with its use as a common-clock
state coordinate and with the envelope/flux consequences derived from that
coordinate.

## GES-R1. Common-Clock Normal Form And Ordered Zero Pulses

**Status: Proved for every positive integer-admissible legal bridge on the
stated row.  The recurrence is a direct diagonal refinement of `IA-R2.0`;
the ordered-pulse decomposition is an exact new normal form.**

The common-clock path obeys

```math
0=\mathfrak p_0(L)
\le\mathfrak p_1(L)
\le\cdots
\le\mathfrak p_u(L)=z,
\qquad
0\le\mathfrak p_t(L)\le U_t.
\tag{GES-R1.1}
```

The scaled integer state has exact valuation

```math
\nu_2\left(X_t^{\mathrm{clk}}(L)\right)
=
\mathfrak p_t(L),
```

and satisfies the constant-coefficient recurrence and twisted boundary

```math
\boxed{
2X_{t+1}^{\mathrm{clk}}(L)
-3X_t^{\mathrm{clk}}(L)
=2^{\mathfrak p_t(L)},}
\tag{GES-R1.2}
```

```math
\boxed{
X_u^{\mathrm{clk}}(L)
=2^zX_0^{\mathrm{clk}}(L).}
\tag{GES-R1.3}
```

Consequently,

```math
\boxed{
Dx_0(L)
=
\sum_{t=0}^{u-1}
2^{t+\mathfrak p_t(L)}3^{u-1-t}
=
\rho(L).}
\tag{GES-R1.4}
```

For $1\le h\le z$, define the zero-level hitting time

```math
\tau_L(h)
:=
\min\{0\le t\le u:\mathfrak p_t(L)\ge h\}.
```

Then

```math
\boxed{
\tau_L(h)
\ge
\left\lceil\frac{hu}{z}\right\rceil,}
\tag{GES-R1.5}
```

and the source is the ordered terminal-step decomposition

```math
\boxed{
2^{\mathfrak p_t(L)}
=
1+
\sum_{h=1}^{z}
2^{h-1}\mathbf1_{\{t\ge\tau_L(h)\}}.}
\tag{GES-R1.6}
```

Substitution into the numerator gives

```math
\boxed{
\begin{aligned}
Dx_0(L)
={}&3^u-2^u\\
&+
\sum_{h=1}^{z}
2^{h-1+\tau_L(h)}
\left(
3^{u-\tau_L(h)}-2^{u-\tau_L(h)}
\right).
\end{aligned}}
\tag{GES-R1.7}
```

**Proof.** Equation (GES-1.1) and legality give
$\mathfrak p_{t+1}-\mathfrak p_t=g_t\ge0$, while $L_t\ge0$ gives
$\mathfrak p_t\le U_t$.  Multiply
$2^{g_t+1}x_{t+1}-3x_t=1$ by $2^{\mathfrak p_t}$ and use
$\mathfrak p_{t+1}=\mathfrak p_t+g_t$ to obtain (GES-R1.2).
The periodic odd-state boundary gives (GES-R1.3), and iteration gives
(GES-R1.4).

If $\mathfrak p_t\ge h$, then $U_t\ge h$, which proves (GES-R1.5).
The elementary identity $2^r=1+\sum_{h=1}^r2^{h-1}$ proves
(GES-R1.6).  Summing each terminal geometric tail proves (GES-R1.7).
$\square$

## GES-R2. Common-Clock Comparison And Ordered-Pulse Forcing

**Status: Proved for two distinct positive integer-admissible legal profiles
on one row.  It refines the existing same-row Green response without proving
Green no-crossing.**

For two profiles $L,M$, abbreviate
$\Delta_t:=\Delta_t^{\mathrm{clk}}(M,L)$.  Then

```math
\boxed{
2\Delta_{t+1}-3\Delta_t
=
2^{\mathfrak p_t(M)}-2^{\mathfrak p_t(L)},}
\tag{GES-R2.1}
```

```math
\boxed{\Delta_u=2^z\Delta_0.}
\tag{GES-R2.2}
```

Distinct decoded profiles satisfy

```math
\boxed{\Delta_t\ne0\quad(0\le t\le u).}
\tag{GES-R2.3}
```

On the OAC full-zero ladder, orient the pair so that
$x_0(M)>x_0(L)$.  If their rung indices differ by $m$, then

```math
\boxed{\Delta_0=4m.}
\tag{GES-R2.4}
```

Define the response and control ratios

```math
\mathcal R_t
:=
\frac{X_t^{\mathrm{clk}}(M)}{X_t^{\mathrm{clk}}(L)},
\qquad
\mathcal S_t
:=
2^{\mathfrak p_t(M)-\mathfrak p_t(L)}.
```

Then

```math
\boxed{
\mathcal R_{t+1}
=
(1-\theta_t)\mathcal R_t+
\theta_t\mathcal S_t,
\qquad
\theta_t:=\frac1{3x_t(L)+1},}
\tag{GES-R2.5}
```

and

```math
\boxed{
\prod_{t=0}^{u-1}(1-\theta_t)
=
\frac{3^u}{2^n}.}
\tag{GES-R2.6}
```

Finally, the comparison source is an ordered family of one signed interval
pulse per zero level:

```math
\boxed{
2^{\mathfrak p_t(M)}-2^{\mathfrak p_t(L)}
=
\sum_{h=1}^{z}2^{h-1}
\left(
\mathbf1_{\{t\ge\tau_M(h)\}}
-
\mathbf1_{\{t\ge\tau_L(h)\}}
\right).}
\tag{GES-R2.7}
```

**Proof.** Subtract GES-R1.2 for the two profiles to obtain
(GES-R2.1), and subtract the boundaries for (GES-R2.2).  If
$\Delta_t=0$, the two common-clock states have the same $2$-adic valuation,
so their exponents and odd states agree.  The next odd gap is determined by
$\nu_2(3x_t+1)$; deterministic forward propagation then makes the profiles
identical, proving (GES-R2.3).  Equation (GES-R2.4) is the OAC root-state
spacing.

Divide the two recurrences in GES-R1.2 and use
$X_t^{\mathrm{clk}}(L)=2^{\mathfrak p_t(L)}x_t(L)$ to prove
(GES-R2.5).  Multiplying
$1-\theta_t=3x_t(L)/(3x_t(L)+1)$ around the odd cycle telescopes to
(GES-R2.6).  Subtracting the two copies of GES-R1.6 proves
(GES-R2.7). $\square$

## GES-R3. Legal Upper Envelope And Localized Odd Crossing Flux

**Status: Proved for two distinct positive integer-admissible legal profiles
on one row.  The lower response envelope is not claimed to define a legal
path.**

Write $X_t^L:=X_t^{\mathrm{clk}}(L)$ and
$X_t^M:=X_t^{\mathrm{clk}}(M)$.  Define

```math
X_t^\vee:=\max\{X_t^L,X_t^M\},
\qquad
X_t^\wedge:=\min\{X_t^L,X_t^M\}.
```

Let $\mathfrak p_t^\vee$ and $\mathfrak p_t^\wedge$ be the exponent paths
of whichever trajectory realizes the corresponding envelope at phase $t$.
By GES-R2.3, the selection is unique.  Let

```math
\mathcal C(L,M)
:=
\{t:\Delta_t\Delta_{t+1}<0\},
```

and define the local crossing flux

```math
\boxed{
f_t^{\mathrm{cr}}
:=
2|\Delta_{t+1}|
\mathbf1_{\{t\in\mathcal C(L,M)\}}.}
\tag{GES-R3.1}
```

The response-selected upper exponent path is legal:

```math
\boxed{
0=\mathfrak p_0^\vee
\le\mathfrak p_1^\vee
\le\cdots
\le\mathfrak p_u^\vee=z,
\qquad
\mathfrak p_t^\vee\le U_t.}
\tag{GES-R3.2}
```

The two envelopes obey the exact flux-transfer equations

```math
\boxed{
2X_{t+1}^\vee-3X_t^\vee
=
2^{\mathfrak p_t^\vee}+f_t^{\mathrm{cr}},}
\tag{GES-R3.3}
```

```math
\boxed{
2X_{t+1}^\wedge-3X_t^\wedge
=
2^{\mathfrak p_t^\wedge}-f_t^{\mathrm{cr}}>0.}
\tag{GES-R3.4}
```

At a crossing, the upper source has the exact form

```math
\boxed{
2^{\mathfrak p_t^\vee}+f_t^{\mathrm{cr}}
=
2^{\mathfrak p_t^\vee}c_t^{\mathrm{odd}},
\qquad
c_t^{\mathrm{odd}}\in\{3,5,7,\ldots\}.}
\tag{GES-R3.5}
```

Away from a crossing, put $c_t^{\mathrm{odd}}=1$.  The odd states selected
by the upper envelope therefore form a positive integral generalized Collatz
circuit

```math
\boxed{
2^{g_t^\vee+1}x_{t+1}^\vee-3x_t^\vee
=c_t^{\mathrm{odd}},
\qquad
g_t^\vee:=\mathfrak p_{t+1}^\vee-\mathfrak p_t^\vee\ge0.}
\tag{GES-R3.6}
```

Thus a crossing preserves upper-path legality, positivity, integrality, and
oddness; it changes only the unit source into a localized odd source.

**Proof.** At a switch with $\Delta_t>0>\Delta_{t+1}$,
(GES-R2.1) forces
$\mathfrak p_t(M)<\mathfrak p_t(L)$.  The upper envelope selects $M$ at
$t$ and $L$ at $t+1$, so

```math
\mathfrak p_{t+1}^\vee
=
\mathfrak p_{t+1}(L)
\ge
\mathfrak p_t(L)
>
\mathfrak p_t(M)
=
\mathfrak p_t^\vee.
```

The opposite switch is symmetric; nonswitch steps inherit monotonicity from
one original path.  This proves (GES-R3.2).

For the displayed switch, write
$\mathfrak p_t(M)=p$, $\mathfrak p_t(L)=p+h$ with $h>0$.  Unique
$2$-adic valuation gives $\Delta_t=2^pk$ for an odd positive integer $k$,
and (GES-R2.1) becomes

```math
2\Delta_{t+1}
=
2^p(3k+1-2^h).
```

Sign reversal gives $2^h-1-3k>0$.  Direct substitution yields

```math
f_t^{\mathrm{cr}}
=2^p(2^h-1-3k),
```

```math
2^{\mathfrak p_t^\vee}+f_t^{\mathrm{cr}}
=2^p(2^h-3k),
```

```math
2^{\mathfrak p_t^\wedge}-f_t^{\mathrm{cr}}
=2^p(1+3k)>0.
```

These are (GES-R3.3)--(GES-R3.4).  The factor
$2^h-3k$ is a positive odd integer greater than one, proving
(GES-R3.5).  Divide (GES-R3.3) by $2^{\mathfrak p_t^\vee}$ to obtain
(GES-R3.6). $\square$

## GES-R4. Global Crossing Flux And Conditional Root-State Descent

**Status: Proved for the GES-R3 pair.  Divisibility of the global flux is a
conditional branch, not a theorem that every crossing is neutral.**

Define the global crossing flux

```math
\boxed{
\Phi_{\mathrm{cr}}(M,L)
:=
\sum_{t=0}^{u-1}
2^t3^{u-1-t}f_t^{\mathrm{cr}}.}
\tag{GES-R4.1}
```

Let $L_{\max}$ denote the member of the pair with larger rooted state at
phase zero, and let $\widehat L$ be the legal bridge determined by

```math
\widehat L_t:=U_t-\mathfrak p_t^\vee.
```

Then

```math
\boxed{
D\max\{x_0(L),x_0(M)\}
=
\rho(\widehat L)+\Phi_{\mathrm{cr}}(M,L).}
\tag{GES-R4.2}
```

No crossing occurs at $t=0$, and every local flux is even.  Therefore

```math
\boxed{
\Phi_{\mathrm{cr}}(M,L)
\in4\mathbb Z_{\ge0},}
\tag{GES-R4.3}
```

with strict positivity exactly when the crossing set is nonempty.  In the
OAC normalized mass coordinate,

```math
\boxed{
S_+\bigl(I(\widehat L)\bigr)
-
S_+\bigl(I(L_{\max})\bigr)
=
\frac{\Phi_{\mathrm{cr}}(M,L)}4.}
\tag{GES-R4.4}
```

If the crossing set is nonempty and the flux is $D$-neutral, then

```math
D\mid\Phi_{\mathrm{cr}}(M,L)
\Longrightarrow
\Phi_{\mathrm{cr}}(M,L)=4rD
\quad(r\in\mathbb Z_{>0}),
```

and $\widehat L$ is positive integer-admissible with rooted state

```math
\boxed{
x_0(\widehat L)
=
\max\{x_0(L),x_0(M)\}-4r.}
\tag{GES-R4.5}
```

This is a strict **root-state descent** from the larger member of the pair.
It is not asserted to be an order-ideal child or a lower OAC rung; in the OAC
rung orientation, decreasing the rooted state increases the rung index.

**Proof.** The endpoint relation in GES-R2 makes the same member maximal at
$t=0$ and $t=u$.  Iterate (GES-R3.3) around the twisted boundary to obtain
(GES-R4.2).  Since both exponent paths start at zero, (GES-R2.1) gives
$2\Delta_1=3\Delta_0$, so $t=0$ cannot be a crossing.  Every remaining
term in (GES-R4.1) is divisible by $4$, proving (GES-R4.3).

Subtract the numerator identity
$\rho(J)=\rho_{\mathrm{mech}}-4S_+(I(J))$ for $J=L_{\max},\widehat L$
to prove (GES-R4.4).  If $D$ divides the positive flux, oddness of $D$ and
(GES-R4.3) give $\Phi_{\mathrm{cr}}=4rD$.  Equation (GES-R4.2) gives
(GES-R4.5).  Positivity of $\rho(\widehat L)$ makes the displayed integer
positive, and the standard word-divisibility criterion makes
$\widehat L$ integer-admissible. $\square$

## GES-R5. Strict Green-Uncrossing Source Energy

**Status: Proved for every GES-R3 pair.  This is a pairwise source-energy
law, distinct from the boundary-polynomial energy of `IA-R3.37`.**

At phase $t$, put

```math
s_t^L:=2^{\mathfrak p_t(L)},
\qquad
s_t^M:=2^{\mathfrak p_t(M)},
```

```math
s_t^\vee:=2^{\mathfrak p_t^\vee}+f_t^{\mathrm{cr}},
\qquad
s_t^\wedge:=2^{\mathfrak p_t^\wedge}-f_t^{\mathrm{cr}}.
```

Then

```math
\boxed{s_t^\vee+s_t^\wedge=s_t^L+s_t^M.}
\tag{GES-R5.1}
```

At every crossing,

```math
\boxed{
s_t^\vee s_t^\wedge-s_t^Ls_t^M
=
6|\Delta_t\Delta_{t+1}|.}
\tag{GES-R5.2}
```

Consequently,

```math
\boxed{
\begin{aligned}
&\sum_{t=0}^{u-1}
\left((s_t^L)^2+(s_t^M)^2\right)
-
\sum_{t=0}^{u-1}
\left((s_t^\vee)^2+(s_t^\wedge)^2\right)\\
&\qquad
=
12\sum_{t\in\mathcal C(L,M)}
|\Delta_t\Delta_{t+1}|.
\end{aligned}}
\tag{GES-R5.3}
```

Thus uncrossing preserves total source and strictly decreases quadratic
source energy whenever a crossing occurs.  It does not purify the odd source
coefficients from GES-R3.5.

**Proof.** Equation (GES-R5.1) follows directly from the equal positive flux
added to one source and removed from the other.  At the switch used in the
proof of GES-R3, substitute

```math
\Delta_t=2^pk,
\qquad
|\Delta_{t+1}|
=
2^{p-1}(2^h-1-3k)
```

and the two source factors from that proof.  Expansion gives
(GES-R5.2).  For two pairs with equal sum, the difference between their
sums of squares is twice the reversed difference of their products.
Summation proves (GES-R5.3). $\square$

## GES-R6. Carry Overshoot Is Exact Pseudo-Orbit Drift

**Status: Proved for every decoded OAC parent and legal child obtained by
deleting a removable filter of the displayed mass.  The high-corner
departure conclusion additionally assumes a strict inclusion-minimal first
crossing and uses OAC-R5/OAC-R13.**

Let $I(L)$ be a decoded parent with rooted integer state $x$, and let deleting
a removable filter $F$ produce the legal child $M$.  Write

```math
S_+(F)=mD+e,
\qquad
m\ge1,
\qquad
0\le e<D,
```

and define the integer rung target

```math
x^\dagger:=x+4m.
```

Then

```math
\boxed{
\rho(M)=Dx^\dagger+4e,
\qquad
x_M=x^\dagger+\frac{4e}{D},}
\tag{GES-R6.1}
```

where $x_M$ is the rational periodic point of the child word.  Its one-period
drift at the integer target is

```math
\boxed{
T_{w(M)}(x^\dagger)
=
x^\dagger+\frac{4e}{2^n}.}
\tag{GES-R6.2}
```

For any physical prefix $W$ of length $\ell$ containing $o$ one-bits,

```math
\boxed{
T_W(x_M)-T_W(x^\dagger)
=
\frac{3^o}{2^\ell}\frac{4e}{D}.}
\tag{GES-R6.3}
```

In particular,

```math
e=0
\iff
x^\dagger
\text{ is the exact periodic point of }w(M).
```

Now assume $F$ is a strict inclusion-minimal first crossing,

```math
S_+(F)=D+e,
\qquad
e>0,
```

and let $r=\operatorname{corn}(F)$.  If $r\ge5$, then

```math
0<4e<D<2^n,
```

so

```math
\boxed{
0<T_{w(M)}(x^\dagger)-x^\dagger<1.}
\tag{GES-R6.4}
```

Therefore the integer orbit starting at $x^\dagger$ must leave the formal
child parity itinerary before the end of its $n$ physical steps.

**Proof.** Deletion lowers ideal mass and hence raises the numerator:

```math
\rho(M)
=
\rho(L)+4S_+(F)
=
D(x+4m)+4e.
```

This is (GES-R6.1).  Substitute the numerator into
$2^nT_{w(M)}(y)=3^uy+\rho(M)$ at $y=x^\dagger$ and use
$D=2^n-3^u$ to prove (GES-R6.2).  Affine transport of the initial
discrepancy proves (GES-R6.3).

For a strict first crossing, OAC-R5 gives
$e<D/(r-1)$.  If $r\ge5$, then $4e<D$, which proves (GES-R6.4).  An integer
that followed every branch of $w(M)$ would remain integral after all $n$
steps, contradicting the nonintegral endpoint in (GES-R6.4). $\square$

## GES-R6a. Carry-Overshoot Residue Permutation

**Status: Proved in the complete scope of GES-R6.**

For the defect $e$ in GES-R6.1,

```math
\boxed{
\left[3^{-u}\rho(M)\right]_D
=\left[4e3^{-u}\right]_D
=\left[4e2^{-n}\right]_D.}
\tag{GES-R6a.1}
```

Moreover,

```math
\boxed{
e\longmapsto\left[4e2^{-n}\right]_D
\text{ is a permutation of }\mathbb Z/D\mathbb Z.}
\tag{GES-R6a.2}
```

**Proof.** GES-R6.1 gives $\rho(M)=Dx^\dagger+4e$. Since
$\gcd(D,6)=1$ and $3^u\equiv2^n\pmod D$, both inverses exist and

```math
\left[3^{-u}\rho(M)\right]_D
=\left[4e3^{-u}\right]_D
=\left[4e2^{-n}\right]_D.
```

The multiplier $4\cdot2^{-n}$ is a unit modulo $D$, proving
(GES-R6a.2). $\square$

**Discussion.** A small Archimedean defect $e$ alone gives no upper bound on
the least residue in (GES-R6a.1), because the conversion is a unit
permutation. This does not assert that legally arising defects realize every
residue; any concentration theorem must use additional structure of that
legal subset.

## 3. Exact Open Interfaces

### GES-C1. Ordered-Pulse Integrality / Green No-Crossing

**Status: Conjectural.  This is a common-clock reformulation and modest
strengthening of the existing positive Green no-crossing interface, not a
proved consequence of GES-R1--GES-R5.**

Let $\mathfrak p,\mathfrak q$ be nondecreasing integer paths with

```math
\mathfrak p_0=\mathfrak q_0=0,
\qquad
\mathfrak p_u=\mathfrak q_u=z,
\qquad
0\le\mathfrak p_t,\mathfrak q_t\le U_t,
```

and suppose an integral sequence $Y$ satisfies

```math
2Y_{t+1}-3Y_t
=2^{\mathfrak q_t}-2^{\mathfrak p_t},
\qquad
Y_u=2^zY_0.
```

The proposed conclusion is

```math
Y_0>0
\Longrightarrow
Y_t>0
\quad\text{for every }t.
```

The canonical CTF interface is usually stated for same-class, fixed-height
legal responses.  GES-C1 omits the fixed-height clause and is therefore not
silently identified with that narrower open statement.

### GES-C2. Integral Shadowing--Flux Completion

**Status: Conjectural.**

For a cycle-facing decoded coprime parent and a strict first-crossing child,
compare the true integer orbit of $x^\dagger$ from GES-R6 with the formal
child itinerary.  The proposed dichotomy is:

1. its first binary departure and any terminal ternary rejoining are
   arithmetically incompatible; or
2. a rigorously constructed common-clock envelope has positive
   $D$-neutral crossing flux and therefore yields the GES-R4 root-state
   descent.

GES-R6 proves departure in the high-corner branch, but it does not construct
a same-row periodic comparison after departure, prove rejoining, or connect
that open orbit segment to the periodic envelope hypotheses of GES-R3.
Those are the missing shadowing steps.

## 4. Consequences And Boundary

The proved dynamic spine is

```math
\text{two decoded same-row profiles}
\longrightarrow
\begin{cases}
\text{one-signed common-clock difference},\\
\text{legal upper envelope with localized odd crossing flux}.
\end{cases}
```

In the crossing branch, $D$-neutral global flux gives a strict root-state
descent; nonneutral flux is localized but not excluded.  For a strict
high-corner first-crossing child, the nearest integer rung target must leave
the formal child itinerary, but no theorem yet forces a periodic rejoining or
neutral envelope flux.

This file does **not** prove:

1. positive Green no-crossing;
2. $D\mid\Phi_{\mathrm{cr}}$ for every crossing;
3. purification of the odd coefficients $c_t^{\mathrm{odd}}$;
4. that the GES-R4 profile is an order-ideal child or lower OAC rung;
5. that an open integer itinerary after GES-R6 departure supplies a periodic
   same-row comparator; or
6. positive-cycle exclusion.

## 5. Source Map

| Result | Dependencies and overlap disposition |
|---|---|
| GES-R1 | IA-R2.0 bridge/odd gauge; direct common-clock conjugation and terminal-pulse expansion |
| GES-R2 | GES-R1; IA-R2.14 and CTF-R7/CTF-R12a retained as the prior same-row/same-class response library |
| GES-R3 | GES-R2 switch arithmetic; CTF-R13 does not subsume response-selected envelope legality |
| GES-R4 | GES-R3, IA-R2 mechanical character, and OAC-R1 normalized mass identity |
| GES-R5 | GES-R3 local switch normal form; distinct from IA-R3.37 boundary-polynomial energy |
| GES-R6 | Standard affine word return, OAC mass/numerator relation, OAC-R5, and OAC-R13 |
| GES-R6a | GES-R6.1 and the unit congruence $3^u\equiv2^n\pmod D$ |

No external literature is newly imported by GES-R1--GES-R6a.  All
dependencies are repository theorems or elementary derivations displayed
here.
