# CTF Legal-Ideal Interfaces Proof Audit

**Date:** 2026-07-29

**Status:** Completed proof audit; Gate A passed with explicit transport
boundaries

**Scope:** Endpoint-displayed legal profiles on one fixed coprime
positive-$D$ binary bridge clock

**Governing proposal:**
[`research-proposals/closure-structure-2026-07-29.md`](research-proposals/closure-structure-2026-07-29.md)

**Governing work ledger:**
[`cap-tower-first-return-work-04.md`](cap-tower-first-return-work-04.md)

**Promoted results:**
[`CTF-R13a--CTF-R13b`](cap-tower-first-return-results.md)

**Notation checked against:**
[`IA canonical symbol glossary`](../ia-canonical-symbol-glossary.md)
and
[`project symbol glossary`](../../symbol-glossary.md)

## 1. Standing scope and imports

Fix

```math
D=2^n-3^u>1,
\qquad
\gcd(n,u)=1,
\qquad
z=n-u,
```

one indexed mechanical increment word
$a=(a_t)_{t\in\mathbb Z/u\mathbb Z}$, and its bridge operator

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
(Ax)_t=2^{a_t+1}x_{t+1}-3x_t.
```

The endpoint-displayed legal lattice is

```math
\operatorname{Legal}(a)
=
\left\{
L:
L_0=L_u=0,\quad
L_t\in\mathbb Z_{\ge0},\quad
L_{t+1}\le L_t+a_t
\right\}.
```

Put

```math
U_t:=\sum_{\ell=0}^{t-1}a_\ell
\qquad(0\le t\le u).
```

CTF-R13 identifies $\operatorname{Legal}(a)$ with the order ideals of
$\mathcal P:=\operatorname{Poset}(a)$ by

```math
I(L):=\operatorname{Ideal}(L)
=
\{(t,h):1\le t<u,\ 1\le h\le L_t\}.
```

Fix one common homogenization height
$H_{\text{hom}}\ge z$ and write

```math
\operatorname{Obs}_{H_{\text{hom}}}(L)
:=
\operatorname{cl}_A
\left(v^{\mathrm{temp},[H_{\text{hom}}]}(L)\right),
\qquad
v_t^{\mathrm{temp},[H_{\text{hom}}]}(L)
=2^{H_{\text{hom}}-L_t}.
```

The exact cell expansion imported from CTF-R13 is

```math
v^{\mathrm{temp},[H_{\text{hom}}]}(L)
=
2^{H_{\text{hom}}}\mathbf1
-
\sum_{(t,h)\in I(L)}
2^{H_{\text{hom}}-h}e_t.
\tag{A.1}
```

The character imported from CTF-R8 has weights

```math
\vartheta_{a,t}
=
2^{\,t+\sum_{\ell=0}^{t-1}a_\ell}3^{u-1-t},
\qquad
\operatorname{Char}_a(q)
=
\sum_{t=0}^{u-1}\vartheta_{a,t}q_t.
\tag{A.2}
```

It induces an isomorphism

```math
\operatorname{coker}A
\simeq
\mathbb Z/D\mathbb Z.
\tag{A.3}
```

CTF-R8 supplies indexed conjugacy and its character unit. CTF-R8a supplies
the distinct physical fixed-clock rerooting formula. CTF-R9 supplies legal
superlevel deletion, and CTF-R1 identifies its raw cap class as the exact
integral-repayment obstruction. No empirical input is used in this audit.

The canonical gap-word notation used below is
$\mathbf g=(g_t)_t$ with

```math
g_t=a_t+L_t-L_{t+1}.
\tag{A.4}
```

This replaces the historical $\boldsymbol\gamma$ alias in new theorem-facing
prose. The descriptive operator
$\operatorname{Ribbon}_{h_0}(L)$ introduced below is theorem-local and does not
claim a new project-wide symbol.

## 2. Claim disposition

| Proposed interface | Disposition | Exact conclusion |
|---|---|---|
| Legal upward cover | **Proved** | It adds the unique minimal complementary cell $(t,L_t+1)$ satisfying the incoming legality inequality. |
| Legal downward cover | **Proved** | It removes one maximal ideal cell, equivalently lowers one eligible positive coordinate by one. |
| Join-irreducibles | **Proved** | The nonzero join-irreducibles are exactly principal ideals $\mathord\downarrow(t,h)$. |
| One-cell obstruction charge | **Proved** | It is $-2^{H_{\text{hom}}-h}\operatorname{cl}_A(e_t)$ and has exact additive order $D$. |
| Neutral inherited Hasse edge | **Rejected for $D>1$** | No legal cover is class-neutral; every induced fixed-height fiber Hasse graph is discrete. |
| Proper cap deletion in ideal language | **Proved** | It removes one upper boundary ribbon and its fixed-height charge is a unit multiple of the raw cap class. |
| Indexed-phase transport | **Proved for charges** | Indexed conjugacy transports the charge cellwise and multiplies its scalar character label by the CTF-R8 unit. |
| Indexed phase as an endpoint-poset isomorphism | **Rejected without an endpoint/root qualification** | A generic cyclic rotation need not keep the displayed endpoint at height zero. |
| Physical rerooting as cellwise rotation | **Rejected** | CTF-R8a's nonconstant mechanical-clock coboundary can change the profile, height, ideal, and cap data. |
| Physical rerooting of total fixed-height obstruction | **Proved** | The total class changes by an explicit profile-dependent unit; zero and additive order survive. |
| Primitive gap word as a tie-breaker | **Rejected as additional coprime data** | It is automatic because $\gcd(u,z)=1$. |
| Minimal-zero ideal | **Proved conditionally** | A nonempty zero fiber with nonzero empty-ideal class has an inclusion-minimal nonzero member; every proper subideal is nonzero and the member is cap-primitive. |
| Height-minimality from ideal-minimality | **Rejected** | A strict proper subideal can retain the same height. |

These dispositions pass Gate A. In particular, WP-B must not spend a probe
round testing inherited Hasse connectivity. Any nontrivial fiber graph must
declare a separate class-neutral composite adjacency.

## 3. Legal covers and join-irreducibles

### 3.1 Upward and downward covers

Let $L\in\operatorname{Legal}(a)$ and let $c=(t,h)$ be a cell not in
$I(L)$. The following are equivalent:

1. $I(L)\cup\{c\}$ covers $I(L)$ in $J(\mathcal P)$;
2. $c$ is minimal in $\mathcal P\setminus I(L)$;
3.
   ```math
   h=L_t+1,
   \qquad
   h\le L_{t-1}+a_{t-1};
   \tag{A.5}
   ```
4. replacing $L_t$ by $L_t+1$ and leaving all other coordinates fixed
   gives another member of $\operatorname{Legal}(a)$.

The endpoint convention in (A.5) is $L_0=0$. The bound $h\le U_t$ follows
from the incoming inequality and $L_{t-1}\le U_{t-1}$.

To prove the equivalence, recall that a cover of a finite ideal adds exactly
one minimal cell of its complement. Vertical predecessor closure forces the
added height to be $L_t+1$. If $h>a_{t-1}$, the only additional immediate
incoming condition is that the slanted predecessor
$(t-1,h-a_{t-1})$ already lie in $I(L)$; this is exactly the second
inequality in (A.5). If $h\le a_{t-1}$, that predecessor does not exist and
the same inequality is automatic. These are precisely the changed
conditions in the profile inequality.

Dually, a positive top cell $c=(t,L_t)$ is removable by one downward cover
exactly when it is maximal in $I(L)$, equivalently

```math
L_{t+1}\le L_t-1+a_t
\tag{A.6}
```

with $L_u=0$. Thus every legal Hasse edge changes exactly one coordinate by
one.

### 3.2 Principal-ideal profiles

For $c=(t,h)\in\mathcal P$, define

```math
L^{\downarrow c}_{t'}
:=
\begin{cases}
\max\{0,h-U_t+U_{t'}\},&1\le t'\le t,\\
0,&t'=0\ \text{or}\ t<t'\le u.
\end{cases}
\tag{A.7}
```

Moving backward from $(t,h)$ through a slanted relation subtracts the
corresponding clock increment, while vertical closure fills all lower
heights. Hence the height of the principal ideal in column $t'\le t$ is
exactly the first line of (A.7), and

```math
I\left(L^{\downarrow c}\right)=\mathord\downarrow c.
\tag{A.8}
```

In a finite ideal lattice, a nonempty ideal is join-irreducible exactly when
it has a unique maximal element, in which case it is the principal ideal of
that element. Therefore the nonzero join-irreducibles of
$\operatorname{Legal}(a)$ are exactly the profiles
$L^{\downarrow c}$, one for every $c\in\mathcal P$. The canonical irredundant join
decomposition is

```math
L
=
\bigvee_{c\in\operatorname{Max}I(L)}
L^{\downarrow c}.
\tag{A.9}
```

This is a lattice statement. It does not say that the total obstruction
class of a principal ideal is nonzero or that join-irreducibles are exchange
atoms.

## 4. Full-order cover charges

Suppose $L^+$ covers $L$ by adding $c=(t,h)$. Only coordinate $t$ changes,
from $h-1$ to $h$, so

```math
\begin{aligned}
v^{\mathrm{temp},[H_{\text{hom}}]}(L^+)
-
v^{\mathrm{temp},[H_{\text{hom}}]}(L)
&=
\left(
2^{H_{\text{hom}}-h}
-
2^{H_{\text{hom}}-(h-1)}
\right)e_t\\
&=
-2^{H_{\text{hom}}-h}e_t.
\end{aligned}
\tag{A.10}
```

Passing to the cokernel gives the exact cover charge

```math
\boxed{
\operatorname{Obs}_{H_{\text{hom}}}(L^+)
-
\operatorname{Obs}_{H_{\text{hom}}}(L)
=
-2^{H_{\text{hom}}-h}\operatorname{cl}_A(e_t).}
\tag{A.11}
```

The reverse cover has the opposite charge. Under the character
identification (A.3), the class in (A.11) is represented by

```math
-2^{H_{\text{hom}}-h}\vartheta_{a,t}.
```

The determinant $D$ is odd and $3\nmid D$, while
$\vartheta_{a,t}$ is a product of powers of $2$ and $3$. Therefore

```math
\gcd\left(
2^{H_{\text{hom}}-h}\vartheta_{a,t},
D
\right)=1.
\tag{A.12}
```

It follows that

```math
\boxed{
\operatorname{ord}
\left(
-2^{H_{\text{hom}}-h}\operatorname{cl}_A(e_t)
\right)
=D.}
\tag{A.13}
```

Thus no legal cover is class-neutral when $D>1$. More strongly, its image
is nonzero in every nontrivial divisor quotient of the cyclic cokernel.
Every vertex-induced Hasse graph on a fixed
$\operatorname{Obs}_{H_{\text{hom}}}$ fiber is consequently edgeless.

In CTF-R13's weighted ideal equation, adding $(t,h)$ adds
$2^{-h}\operatorname{cl}_A(e_t)$ to the ideal-side sum. It subtracts
the quantity in (A.11) from the obstruction. The signs refer to two
different sides of the same identity and must not be merged.

## 5. Cap deletion as a boundary ribbon

Let $G=\operatorname{ht}(L)>0$, choose a superlevel threshold
$1\le h_0\le G$, and put

```math
k:=G-h_0,
\qquad
\mathcal D_{h_0}L
:=
L-\mathbf1_{\{L\ge h_0\}}.
\tag{A.14}
```

Define the theorem-local boundary ribbon

```math
\operatorname{Ribbon}_{h_0}(L)
:=
\left\{
(t,L_t):
1\le t<u,\ L_t\ge h_0
\right\}.
\tag{A.15}
```

Deletion lowers each active column by exactly one, hence

```math
\boxed{
I(\mathcal D_{h_0}L)
=
I(L)\setminus\operatorname{Ribbon}_{h_0}(L).}
\tag{A.16}
```

The ribbon is an upper order filter inside $I(L)$. Indeed, if a removed top
cell has a successor inside the ideal, legality forces that successor to be
the top cell of its own column and therefore to be removed as well. The
ribbon need not be an antichain: plateau top cells can be comparable by
slanted relations. A cap deletion is therefore generally not one cover,
but every reverse linear extension of the ribbon gives a legal chain of
exactly $\lvert\operatorname{Ribbon}_{h_0}(L)\rvert$ downward covers.

At common fixed height, every active coordinate doubles. Therefore

```math
\begin{aligned}
v^{\mathrm{temp},[H_{\text{hom}}]}(\mathcal D_{h_0}L)
-
v^{\mathrm{temp},[H_{\text{hom}}]}(L)
&=
\sum_{t:L_t\ge h_0}
2^{H_{\text{hom}}-L_t}e_t\\
&=
2^{H_{\text{hom}}-G}
\operatorname{Cap}_k(L).
\end{aligned}
\tag{A.17}
```

Consequently

```math
\boxed{
\operatorname{Obs}_{H_{\text{hom}}}(\mathcal D_{h_0}L)
-
\operatorname{Obs}_{H_{\text{hom}}}(L)
=
2^{H_{\text{hom}}-G}
\operatorname{cl}_A\left(\operatorname{Cap}_k(L)\right).}
\tag{A.18}
```

The scalar prefactor is a unit modulo odd $D$, so

```math
\boxed{
\operatorname{Obs}_{H_{\text{hom}}}(\mathcal D_{h_0}L)
=
\operatorname{Obs}_{H_{\text{hom}}}(L)
\iff
\operatorname{cl}_A\left(\operatorname{Cap}_k(L)\right)=0.}
\tag{A.19}
```

This is a statement about the raw cap class. It is not a collision statement
for CTF-R14's normalized state $\operatorname{NCap}_k(L)$.

The same deletion has native height $G-1$ and satisfies the CTF-R9 identity

```math
v^{\mathrm{temp}}(\mathcal D_{h_0}L)
=
\frac{
v^{\mathrm{temp}}(L)+\operatorname{Cap}_k(L)
}{2}.
\tag{A.20}
```

Equations (A.17) and (A.20) are compatible but are not interchangeable:
(A.17) compares both profiles at one common $H_{\text{hom}}$, whereas
(A.20) renormalizes to each profile's native height.

For completeness, if CTF-R9 deletes a set
$S\subseteq\{1,\ldots,G\}$ of original layers, define locally

```math
c_S(x):=
\left|S\cap\{1,\ldots,x\}\right|.
```

Then the simultaneous endpoint is $L^S_t=L_t-c_S(L_t)$ and

```math
I(L^S)
=
I(L)
\setminus
\left\{
(t,q):
L_t-c_S(L_t)<q\le L_t
\right\}.
\tag{A.21}
```

Thus repeated deletion removes the top $c_S(L_t)$ cells of a column; it
does not remove cells whose displayed labels merely belong to $S$, because
the vertical ranks compress after each deletion.

## 6. Phase transport and root boundary

Let $\mathcal R_k$ be CTF-R8's indexed left shift and put
$A^{(k)}:=\mathsf A_{\mathcal R_ka}^{\mathrm{br}}$. Conjugacy induces

```math
\Phi_k:
\operatorname{coker}A
\longrightarrow
\operatorname{coker}A^{(k)},
\qquad
\Phi_k(\operatorname{cl}_A(q))
:=
\operatorname{cl}_{A^{(k)}}(\mathcal R_kq).
\tag{A.22}
```

Since $\mathcal R_ke_t=e_{t-k}$ with indices modulo $u$, the cover charge
transports exactly as

```math
\boxed{
\Phi_k
\left(
-2^{H_{\text{hom}}-h}
\operatorname{cl}_A(e_t)
\right)
=
-2^{H_{\text{hom}}-h}
\operatorname{cl}_{A^{(k)}}(e_{t-k}).}
\tag{A.23}
```

Its scalar character label is multiplied by the unit

```math
\mu_k(a)=3^k2^{-E_k(a)}\pmod D
```

from CTF-R8.4. Hence zero, equality under simultaneous transport, residue
gcd, and additive order are preserved.

This does not make a generic cyclic rotation an isomorphism between the two
endpoint-displayed legality posets. The definition of
$\operatorname{Legal}(a)$ fixes $L_0=L_u=0$; a cyclically rotated profile
need not have zero at its new displayed endpoint. Formula (A.23) is an
indexed source-and-charge transport statement. For example, on
$(n,u)=(5,3)$ with $a=(0,1,1)$, the endpoint-displayed profile with cyclic
coordinates $(0,0,1)$ is legal, while its shift placing the last coordinate
at phase zero has displayed initial value $1$ and is not in the target
endpoint slice.

For the lower-mechanical reference clock in the present coprime scope, the
endpoint-displayed lattice is already the canonical-root slice. Indeed, for
$0<t<u$, CTF-R8a's cut score satisfies

```math
C_t
=
u\left\lfloor\frac{tz}{u}\right\rfloor
-tz-uL_t
<0=C_0.
```

Thus no further root choice supplies an invariant inside this slice.

Physical fixed-clock rerooting is stricter still. CTF-R8a gives

```math
L_t^{\mathrm{root}}
=
L_{t_*+t}-L_{t_*}
+
\left(
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{\ell=0}^{t-1}a_{\ell+t_*}^{\mathrm{ref}}
\right),
\tag{A.24}
```

whose final term is generally nonconstant. The hand-worked CTF-R8a
counterexample on $(n,u)=(5,3)$ shows explicitly that physical rerooting is
not plain cell rotation. Height, ideal, cap tree, and deletion data must be
recomputed.

There is nevertheless an exact total-class law. If both profiles are
homogenized to the same $H_{\text{hom}}$, CTF-R8a.6 gives

```math
\boxed{
\operatorname{Obs}_{H_{\text{hom}}}(L^{\mathrm{root}})
=
2^{L_{t_*}}
\mu_{t_*}(a^{\mathrm{ref}})
\operatorname{Obs}_{H_{\text{hom}}}(L)
}
\tag{A.25}
```

under the scalar character identification with $\mathbb Z/D\mathbb Z$.
Here $t_*$ denotes CTF-R8a's selected temporal root phase. The factor is a
unit, but it depends on the profile through $L_{t_*}$.
Physical rerooting therefore preserves total zero status, residue gcd, and
additive class order, not literal residue labels or cellwise ideal data.

## 7. Minimal-zero ideals and primitive period

Define the fixed-row zero set

```math
\mathcal Z_{H_{\text{hom}}}
:=
\left\{
L\in\operatorname{Legal}(a):
\operatorname{Obs}_{H_{\text{hom}}}(L)=0
\right\}.
\tag{A.26}
```

Assume

```math
\mathcal Z_{H_{\text{hom}}}\ne\varnothing,
\qquad
\operatorname{Obs}_{H_{\text{hom}}}(0)\ne0.
\tag{A.27}
```

Because $\operatorname{Legal}(a)$ is finite, (A.27) has an
inclusion-minimal member $L_*$. The second condition excludes the empty
ideal, so $L_*\ne0$. By minimality,

```math
M<L_*
\quad\Longrightarrow\quad
\operatorname{Obs}_{H_{\text{hom}}}(M)\ne0.
\tag{A.28}
```

Every proper cap deletion $\mathcal D_{h_0}L_*$ is a strict proper subideal.
Using (A.18) with the parent obstruction equal to zero, (A.28) gives

```math
\operatorname{cl}_A
\left(\operatorname{Cap}_k(L_*)\right)
\ne0
\qquad
(0\le k<\operatorname{ht}(L_*)).
\tag{A.29}
```

Thus every inclusion-minimal nonempty zero ideal is cap-primitive.
This conclusion is class-theoretic. The usual positive integral
first-return interpretation retains the exact positive-Green and
admissibility hypotheses of CTF-R1.

On the canonical lower-mechanical nontrivial positive-cycle branch, the
empty-class exclusion in (A.27) is supplied by the established height-zero
exclusion: if
$\operatorname{Obs}_{H_{\text{hom}}}(0)=0$, CTF-R13.6 returns native
obstruction zero, the positive Green inverse supplies positive integral
repayment, and the resulting zero bridge contradicts CRF-F7. The abstract
lattice lemma keeps (A.27) visible so it is not silently applied outside
that branch.

Finally, the gap word (A.4) is nonnegative, has length $u$, and has total
weight $z$. If it were an $m$-fold repetition for $m>1$, then $m$ would
divide both $u$ and $z$. But

```math
\gcd(u,z)=\gcd(u,n-u)=\gcd(u,n)=1.
```

Hence every such gap word is primitive on the coprime row. Primitive period
is automatic, not an additional minimization criterion. Height may be used
to order incomparable inclusion-minimal zero ideals, but ideal minimality
does not imply height minimality: deleting a nonmaximal column top can
leave the global maximum unchanged. Explicitly, on $(n,u)=(7,4)$ with
$a=(0,1,1,1)$,

```math
L=(0,0,1,1,0),
\qquad
M=(0,0,0,1,0)
```

are endpoint-displayed legal profiles with $M<L$ and
$\operatorname{ht}(M)=\operatorname{ht}(L)=1$.

## 8. Gate A conclusion and WP-B contract

Gate A passes with the following frozen mathematical contract:

1. the inherited legal Hasse graph inside any fixed-height obstruction
   fiber is discrete for $D>1$;
2. a nontrivial WP-B fiber graph must define a class-neutral multi-cell
   composite or exchange adjacency before measurement;
3. cap deletion is a boundary-ribbon operation whose fixed-height charge is
   governed by the raw cap class;
4. indexed phase transports charges and class order, but physical rerooting
   requires recomputation of profile and ideal data;
5. coprime gap-word primitivity is automatic; and
6. a nonempty zero fiber, together with the explicit empty-class exclusion,
   has an inclusion-minimal cap-primitive member.

This audit proves no fiber connectivity, legal exchange decomposition,
standard-seam rank, raw-cap collision incidence, or closure theorem. Those
remain separate WP-B and closure-checkpoint questions.
