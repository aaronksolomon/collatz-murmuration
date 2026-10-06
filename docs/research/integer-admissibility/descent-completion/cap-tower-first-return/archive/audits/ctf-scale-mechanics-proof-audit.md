# CTF Scale-Mechanics Proof Audit

**Date:** 2026-07-28

**Status:** Complete proof and symbol audit of the digit-debt and dual-orbit
package

**Source proposal:**
[`ctf-geometry-mechanics-proposal-2026-07-28.md`](./ctf-geometry-mechanics-proposal-2026-07-28.md)

This audit checks the exact identities in §§4--5 of the source proposal
before results-file promotion. It separates general odd-determinant algebra
from binary-strip, legal-profile, positivity, and finite-panel conclusions.

## 1. Standing scope

Fix one indexed row and cyclic phase alignment. Put

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
(Ax)_t=2^{a_t+1}x_{t+1}-3x_t,
```

```math
D:=2^n-3^u>0,
\qquad
\det A=(-1)^{u-1}D.
```

For the CTF claims, assume $\gcd(n,u)=1$, $a_t\in\{0,1\}$, and let $L$ be a
canonically rooted legal profile of height $H$. Write

```math
v:=v^{\mathrm{temp}}(L),
\qquad
v_t=2^{H-L_t},
\qquad
y:=A^{-1}v\in\mathbb Q_{>0}^u.
```

Use the document-local class and class-order operators

```math
\operatorname{cl}_A(q):=q+A\mathbb Z^u,
\qquad
o_A(q):=
\operatorname{ord}\!\left(\operatorname{cl}_A(q)\right).
```

The bracket $[q]_2$ always denotes the coordinatewise least parity
representative. No unsubscripted bracket denotes a cokernel class in this
audit.

For $B\ge1$, define

```math
P_B:=\operatorname{Code}_B(L)
\in\{0,\ldots,2^B-1\}^u,
```

by the unique congruence

```math
AP_B\equiv v\pmod{2^B},
```

and put

```math
Q_B^{\mathrm{mod}}
:=
\operatorname{Debt}_B(L)
:=
\frac{v-AP_B}{2^B}
\in\mathbb Z^u.
```

Initialize $P_0=0$ and $Q_0^{\mathrm{mod}}=v$.

## 2. Symbol disposition

| Symbol | Scope decision |
|---|---|
| $A$ | Local shorthand for the canonical bridge operator; never the physical operator $A_w$ or a contracted coefficient $A_i$. |
| $\operatorname{cl}_A(q)$ | Document-local cokernel-class operator; avoids the globally reserved necklace $[w]$. |
| $o_A(q)$ | Document-local additive class order; avoids the canonical selector and pin-lift $\tau$ families. |
| $P_B$ | Local modular code; the physical-prefix symbol is $\mathcal P$. |
| $Q_B^{\mathrm{mod}}$ | Modular debt; its superscript distinguishes it from the canonical return-quality family $Q_j$. |
| $b_B$ | Scale bit vector; not the canonical carry source $\kappa_j$. |
| $Z_B^{\mathrm{ar}}$, $\operatorname{Carry}_B^{\mathrm{ar}}$ | Document-local Archimedean quotient and its bridge image. |
| $\operatorname{Sync}_B$ | Document-local difference of the two scale orbits. |

The proposal's temporary $\kappa_j$ and $\lambda_j$ quality metrics were
removed during this audit because they collided with canonical carry and
slope notation. No new symbol in this package is promoted to the project
glossary by the audit alone.

## 3. Claim dispositions

| Claim | Disposition | Exact scope |
|---|---|---|
| Bridge determinant orientation | Pass after correction | $\det A=(-1)^{u-1}D$; every modular argument uses $\|\det A\|=D$. |
| Code compatibility and debt update | Pass | Any fixed integral $A$ with odd determinant and $A\equiv I\pmod2$. |
| Bit predicate $b_B=[Q_B^{\mathrm{mod}}]_2$ | Pass | Same algebraic scope. |
| Full source reconstruction | Pass | Same algebraic scope. |
| First debt equals the coupled top peel | Pass | Every legal dyadic profile; no integral repayment hypothesis. |
| Top cap layers determine $P_B$ | Pass | Every legal dyadic profile; they do not determine the full debt. |
| Seven-symbol post-height alphabet | Pass | Binary strip $a_t\in\{0,1\}$ and $B>H$. |
| One-phase causal cone | Pass | Two states on the same indexed row; initial difference support must be declared. |
| Exact cokernel rotation and period divisibility | Pass | Odd-order cokernel; vector-period conclusion is necessary, not sufficient. |
| Zero class equals eventual debt termination | Pass | Positive rational-response locus. |
| Full integral terminating basin | Pass | The basin inside $A\mathbb Z^u$ is exactly $A\mathbb Z_{\ge0}^u$. |
| Archimedean orbit follows the debt step | Pass | Every $y\in\mathbb Q_{\ge0}^u$. |
| One-scale synchronization iff $y$ is integral | Pass | Positive rational-response locus. |
| Synchronization-defect recurrence | Pass | Same fixed-row scope. |
| “Severe wall” interpretation | Heuristic consequence | Exact synchronization theorem plus the exact finite absence of class zero; not a separate exclusion theorem. |
| CTF-E5 excursions belong to the Archimedean orbit | Pass as symbol translation | Exact at the declared top-adaptive depth; the witnesses remain nonintegral. |

The rational cap-deletion and rational source-side first-return extensions
listed elsewhere in Phase I are not part of this §§4--5 audit.

## 4. Determinant correction

The cyclic bridge determinant is

```math
\det A
=
(-1)^{u-1}(2^n-3^u)
=
(-1)^{u-1}D.
```

The earlier CTF-R1b proof used only that the determinant is odd and has
magnitude $D$. Its sentence has been repaired from $\det A=D$ to
$|\det A|=D$; no theorem conclusion changes.

## 5. Code and debt recurrence

Because $|\det A|=D$ is odd, $A$ is invertible modulo $2^B$ for every
$B\ge1$. Reduction of the unique solution at depth $B+1$ gives the unique
solution at depth $B$, so there is a unique $b_B\in\{0,1\}^u$ such that

```math
P_{B+1}=P_B+2^Bb_B.
```

Subtract the depth-$B$ and depth-$(B+1)$ source decompositions:

```math
v=AP_B+2^BQ_B^{\mathrm{mod}}
```

and

```math
v=A(P_B+2^Bb_B)+2^{B+1}Q_{B+1}^{\mathrm{mod}}.
```

Division by $2^B$ gives

```math
Q_B^{\mathrm{mod}}
=
Ab_B+2Q_{B+1}^{\mathrm{mod}},
```

hence

```math
\boxed{
Q_{B+1}^{\mathrm{mod}}
=
\frac{Q_B^{\mathrm{mod}}-Ab_B}{2}.}
\tag{A.1}
```

Since $A\equiv I\pmod2$, reduction of the preceding identity modulo $2$
gives

```math
\boxed{b_B=[Q_B^{\mathrm{mod}}]_2.}
\tag{A.2}
```

Iterating the code recurrence and substituting in the source equation yields

```math
\boxed{
v
=
A\sum_{j=0}^{B-1}2^jb_j
+2^BQ_B^{\mathrm{mod}}.}
\tag{A.3}
```

Thus the scale orbit plus emitted bits is lossless.

## 6. First scale and cap determination

For the dyadic legal source,

```math
[v_t]_2=1
\iff
H-L_t=0.
```

Therefore $b_0=e^{\mathrm{top}}$ and

```math
\boxed{
Q_1^{\mathrm{mod}}
=
\frac{v-Ae^{\mathrm{top}}}{2}
=q^{\mathrm{peel}}.}
\tag{A.4}
```

This is a source identity. CTF-R2's positive peeled response, endpoint pins,
and valuation conclusions still require its integral-repayment hypotheses.

For every $B\ge1$,

```math
v-\operatorname{Cap}_{B-1}(L)
\in2^B\mathbb Z^u,
```

where the cap is the full source when $B-1\ge H$. Hence

```math
P_B
\equiv
A^{-1}\operatorname{Cap}_{B-1}(L)
\pmod{2^B}.
```

The top $B$ codistance layers determine $P_B$. They do not determine
$Q_B^{\mathrm{mod}}$, because

```math
Q_B^{\mathrm{mod}}
=
\frac{v-\operatorname{Cap}_{B-1}}{2^B}
+
\frac{\operatorname{Cap}_{B-1}-AP_B}{2^B},
```

whose first term retains all lower layers.

## 7. Post-height alphabet and causal support

For $B>H$,

```math
0<v_t<2^B,
\qquad
0\le P_{B,t}<2^B.
```

Coordinatewise,

```math
Q_{B,t}^{\mathrm{mod}}
=
\frac{
v_t-2^{a_t+1}P_{B,t+1}+3P_{B,t}
}{2^B}.
```

If $a_t=1$, this lies strictly between $-4$ and $4$; if $a_t=0$, it lies
strictly between $-2$ and $4$. Integrality therefore gives

```math
-3\le Q_{B,t}^{\mathrm{mod}}\le3,
```

and the sharper lower bound $Q_{B,t}^{\mathrm{mod}}\ge-1$ when $a_t=0$.

For two states $q,\widetilde q$ on the same indexed row, put
$S=\operatorname{supp}(\widetilde q-q)$. Their parity-bit difference is
supported in $S$, and (A.1) gives

```math
\operatorname{supp}
\left(
\operatorname{Step}_a^{\mathrm{debt}}(\widetilde q)
-\operatorname{Step}_a^{\mathrm{debt}}(q)
\right)
\subseteq
S\cup(S-1).
```

Here $S-1:=\{t-1:t\in S\}$ in cyclic phase indexing. Thus dependence expands
by at most one phase per scale step. This statement does not apply to an edit
that changes the indexed row operator, and a height-renormalizing profile edit
generally starts with global $\operatorname{supp}\Delta v$.

## 8. Cokernel shadow and terminating basin

From (A.3),

```math
\operatorname{cl}_A(v)
=
2^B\operatorname{cl}_A(Q_B^{\mathrm{mod}}).
```

Multiplication by $2^B$ is invertible in the odd-order cokernel, so

```math
\boxed{
\operatorname{cl}_A(Q_B^{\mathrm{mod}})
=
2^{-B}\operatorname{cl}_A(v).}
\tag{A.5}
```

If $o:=o_A(v)>1$, this class orbit has exact period
$\operatorname{ord}_o(2)$. If the integer vector orbit has eventual period
$T$, then necessarily

```math
\operatorname{ord}_o(2)\mid T.
```

The converse is not claimed.

On the positive rational-response locus,

```math
\boxed{
\operatorname{cl}_A(v)=0
\iff
\exists B:\ Q_B^{\mathrm{mod}}=0.}
\tag{A.6}
```

Indeed, if $y=A^{-1}v\in\mathbb Z_{>0}^u$, choose $B$ with
$2^B>\max_ty_t$. Then $P_B=y$ and $Q_B^{\mathrm{mod}}=0$. Conversely, zero
debt gives $v=AP_B$ and $y=P_B\in\mathbb Z_{\ge0}^u$; the standing positive
response makes it strictly positive.

More generally, for every $z\in\mathbb Z^u$,

```math
\operatorname{Step}_a^{\mathrm{debt}}(Az)
=
A\left\lfloor\frac z2\right\rfloor.
\tag{A.7}
```

Iteration gives

```math
\left(\operatorname{Step}_a^{\mathrm{debt}}\right)^B(Az)
=
A\left\lfloor\frac z{2^B}\right\rfloor.
```

This reaches zero for some $B$ exactly when $z\in\mathbb Z_{\ge0}^u$.
Therefore the full terminating basin inside $A\mathbb Z^u$ is exactly
$A\mathbb Z_{\ge0}^u$.

CTF-R5a additionally supplies the uniform depth $B_{\mathrm{dig}}$ only in
its proved scope $u\ge2$ and $0<z<u$. The $D=1$, $(n,u)=(2,1)$ calibration
is separate.

## 9. Archimedean orbit

Define

```math
Z_B^{\mathrm{ar}}
:=
\left\lfloor\frac y{2^B}\right\rfloor,
\qquad
\operatorname{Carry}_B^{\mathrm{ar}}
:=
AZ_B^{\mathrm{ar}}.
```

The coordinatewise digit

```math
\beta_B
:=
Z_B^{\mathrm{ar}}-2Z_{B+1}^{\mathrm{ar}}
```

belongs to $\{0,1\}^u$. Moreover,

```math
Z_{B+1}^{\mathrm{ar}}
=
\left\lfloor\frac{Z_B^{\mathrm{ar}}}{2}\right\rfloor,
```

so (A.7) gives

```math
\boxed{
\operatorname{Carry}_{B+1}^{\mathrm{ar}}
=
\operatorname{Step}_a^{\mathrm{debt}}
\left(
\operatorname{Carry}_B^{\mathrm{ar}}
\right).}
\tag{A.8}
```

Because $y$ is finite and nonnegative, $Z_B^{\mathrm{ar}}=0$ for all large
$B$. The Archimedean carry orbit always terminates. The positive supports
$\{t:Z_{B,t}^{\mathrm{ar}}>0\}$ are nested decreasing; their forward-scale
components may shrink, split, and die, but cannot be born or merge. The
signed support of $\operatorname{Carry}_B^{\mathrm{ar}}$ need not be nested.

## 10. Exact synchronization

The two scale states satisfy

```math
A^{-1}Q_B^{\mathrm{mod}}
=
\frac{y-P_B}{2^B},
\qquad
A^{-1}\operatorname{Carry}_B^{\mathrm{ar}}
=
\left\lfloor\frac y{2^B}\right\rfloor.
```

If they agree at one depth $B$, then

```math
y
=
P_B
+2^B\left\lfloor\frac y{2^B}\right\rfloor
\in\mathbb Z^u.
```

Conversely, if $y$ is integral, invertibility of $A$ modulo $2^B$ makes
$P_B$ the coordinatewise residue of $y$ modulo $2^B$. Therefore

```math
y
=
P_B
+2^BZ_B^{\mathrm{ar}},
```

and applying $A$ gives equality of the two scale states at every depth.
Thus

```math
\boxed{
Q_B^{\mathrm{mod}}
=
\operatorname{Carry}_B^{\mathrm{ar}}
\text{ for one }B
\iff
y\in\mathbb Z_{>0}^u
\iff
\text{equality holds for every }B.}
\tag{A.9}
```

Finally, define

```math
\operatorname{Sync}_B
:=
Q_B^{\mathrm{mod}}
-\operatorname{Carry}_B^{\mathrm{ar}}.
```

Since

```math
\operatorname{Carry}_B^{\mathrm{ar}}
=
A\beta_B
+2\operatorname{Carry}_{B+1}^{\mathrm{ar}},
```

subtraction from the modular recurrence gives

```math
\boxed{
\operatorname{Sync}_{B+1}
=
\frac{
\operatorname{Sync}_B-A(b_B-\beta_B)
}{2}.}
\tag{A.10}
```

The exact “wall” is therefore failure of the modular and Archimedean orbits
to synchronize. This is an equivalence, not an explanation of why the legal
dyadic source family misses the diagonal.

## 11. Finite-evidence translation

CTF-E1 contains no class-zero profile on its exact
$1{,}552{,}622$-profile domain. By (A.9), no profile in that panel has
$\operatorname{Sync}_B=0$ at any scale.

At CTF-E5's declared top-adaptive depth,
$Z_B^{\mathrm{ar}}$ is exactly its rational high-state coordinate. The
recorded excursions therefore belong to the Archimedean orbit. Because every
witness is nonintegral, none is a modular/Archimedean synchronization
specimen.

These are translations of established finite findings, not new universal
claims.

## 12. Audit decision

The digit-debt recurrence, bounded alphabet, cokernel shadow, terminating
basin, Archimedean recurrence, and synchronization theorem all pass with
proof-grade derivations and explicit scopes. They form one coherent proved
package suitable for compact results-file promotion.

The audit does not show that the package is compressive, canonical, or useful
for closure. Those are the declared questions for the M1--M2 pilot. No probe,
directions update, state-packet update, or debt-table update is authorized by
this audit.
