# CTF Root and Phase Transport Proof Audit

**Date:** 2026-07-28

**Status:** Complete proof and scope audit for the structural core of CTF-M4a;
promoted as CTF-R8 and CTF-R8a

**Source proposal:**
[`ctf-geometry-mechanics-proposal-2026-07-28.md`](./ctf-geometry-mechanics-proposal-2026-07-28.md)

**Established CTF package:**
[`cap-tower-first-return-results.md`](./cap-tower-first-return-results.md)

**Imported bridge language:**
[`constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md)

This audit separates two operations that the M4a proposal places at one
interface:

1. cyclic conjugacy of an indexed operator and all of its state fields; and
2. canonical rerooting of a physical gap necklace while resetting to the
   fixed lower-mechanical clock.

The first operation is coordinate permutation. The second contains a
nonconstant clock coboundary and can change the profile height, source, cap
tree, and every subsequent scale annotation. The two operations must therefore
receive distinct durable keys. The proof core is algebraic. Section 7 imports
CTF-E1's finite construction facts, but this audit performs no new
computation.

## 1. Standing scope and exact imports

Fix a coprime positive-$D$ row in the binary increment strip:

```math
z:=n-u,
\qquad
D:=2^n-3^u>1,
\qquad
0<z<u,
\qquad
\gcd(n,u)=1.
```

This is the scope of every row in the staged M1--M4 panel. The degenerate
$D=1$ character group is outside that panel; its residue-transport statement
would be vacuous.

Hence

```math
\gcd(u,z)=\gcd(u,n-u)=1.
```

All phase indices below lie in $\mathbb Z/u\mathbb Z$. For any cyclic vector
$x$, define the theorem-local left rotation

```math
(\mathcal R_sx)_t:=x_{t+s}.
\tag{P.1}
```

Thus an entry originally at phase $j$ occurs at phase $j-s$ after applying
$\mathcal R_s$.

For any binary increment word $a$ of weight $z$, put

```math
A_a:=\mathsf A_a^{\mathrm{br}},
\qquad
(A_ax)_t=2^{a_t+1}x_{t+1}-3x_t.
\tag{P.2}
```

The exact imports are:

- IA-R1.0, for the determinant and Smith form of the indexed bridge operator
  and the resulting scalar character isomorphism
  $\operatorname{coker}A_a\cong\mathbb Z/D\mathbb Z$;
- IA-R2.1, for the exact diagonal bridge gauge used in the physical-reroot
  character transport below;
- CRF-R6, which proves the bridge/gap inverse

  ```math
  \gamma_t=a_t+L_t-L_{t+1}
  ```

  and characterizes legal maximum-rooted bridges;
- CRF-R6a, which proves that $\gcd(u,z)=1$ gives a unique maximum-walk
  odd-phase root and a bijection between cyclic gap necklaces of weight $z$
  and legal endpoint-zero bridges;
- CTF-R6--R6a, which define the modular debt, Archimedean carry, and
  synchronization fields on one indexed row; and
- CTF-R7a and CTF-R7c for interval contractions and rational first-return
  annotations after a phase convention has been fixed; and
- CTF-E1, only for the raw-enumerator uniqueness and finite population claim
  in Section 7.

The IA-R1.0 and IA-R2.1 imports are stated in
[`ia-canonical-results.md`](../ia-canonical-results.md).

CRF-F4's maximum-plateau tie-break is not needed in the present coprime
scope, because CRF-R6a makes the maximum root unique. It becomes relevant
only in a later noncoprime extension.

## 2. Claim dispositions

| M4a claim | Disposition | Exact boundary |
|---|---|---|
| Indexed cyclic conjugacy | **Pass** | Every cyclic integral increment word and every shift; legality and positivity are not needed for the operator identity. |
| Source, response, and scale-field transport | **Pass** | Coordinatewise rotation on the same phase-conjugacy orbit. |
| Cokernel-class transport | **Pass with correction** | The abstract class and its additive order transport, but the integer character label is multiplied by an explicit unit and is not generally unchanged. |
| Cap-tree transport | **Pass after cyclic serialization** | The object must be a normalized legal profile. Components must be stored cyclically; ordinary nonwrapping interval endpoints are not phase-equivariant. |
| Return-partition transport | **Pass after cyclic serialization** | The object must be a positive-height legal profile. A height-zero profile and a generic source-only object have no top-entrance return partition. |
| Fixed-clock canonical rerooting | **Pass as a separate map** | Normalized legal profiles on the fixed lower-mechanical clock; the map is not plain rotation. |
| Physical-reroot class transport | **Pass with a separate unit** | Zero status, gcd, and additive order are invariant; the literal residue is multiplied by $\nu_{\mathrm{root}}(L)$, not merely by the indexed-phase unit. |
| Reconstructive rooted quotient | **Pass** | The rooted gap word plus one necklace phase reconstructs the unique fixed-clock normalized representative. |
| Coprime stabilizers | **Pass; necessarily trivial** | Both the mechanical increment word and every gap word of weight $z$ are primitive when $\gcd(u,z)=1$. |
| Raw CTF-E1 deduplication | **Already complete by construction** | The endpoint-zero records are already one representative per nonzero physical gap necklace. |
| Generic M1 control rooting | **Not applicable without a profile** | A source-only U0 or U1 object has phase transport but no cap tree or canonical bridge root. |

No result here proves compression, a finite motif grammar, a cap-deletion
composition law, cell-edit connectivity, or a closure theorem.

## 3. Indexed phase conjugacy

Let

```math
a':=\mathcal R_sa,
\qquad
x':=\mathcal R_sx.
```

At phase $t$,

```math
\begin{aligned}
(A_{a'}x')_t
&=
2^{a_{t+s}+1}x_{t+s+1}-3x_{t+s}\\
&=
(\mathcal R_sA_ax)_t.
\end{aligned}
```

Therefore

```math
\boxed{
A_{\mathcal R_sa}\mathcal R_s
=
\mathcal R_sA_a,
\qquad
A_{\mathcal R_sa}
=
\mathcal R_sA_a\mathcal R_{-s}.}
\tag{P.3}
```

This proves a genuine conjugacy of indexed operators. Define the indexed
phase relation

```math
(a,L)\sim_{\mathrm{ph}}(\widetilde a,\widetilde L)
\iff
\exists s:
\quad
(\widetilde a,\widetilde L)
=
(\mathcal R_sa,\mathcal R_sL).
\tag{P.4}
```

The same relation applies to a source-only object by replacing $L$ with its
indexed source $q$. It never identifies objects on different rows.

Equation (P.3) also induces the exact cokernel isomorphism

```math
\Phi_s:
\operatorname{coker}A_a
\longrightarrow
\operatorname{coker}A_{\mathcal R_sa},
\qquad
\Phi_s\!\left(q+A_a\mathbb Z^u\right)
:=
\mathcal R_sq+A_{\mathcal R_sa}\mathbb Z^u.
\tag{P.4a}
```

It is well-defined by (P.3), and $\Phi_{-s}$ is its inverse. Thus abstract
class equality, the zero class, and additive class order are preserved before
choosing any scalar character coordinate.

### 3.1 Source, response, and scale fields

Let $L$ be a phase-labelled profile, let $H=\max_tL_t$, and put

```math
v_t(L):=2^{H-L_t},
\qquad
y:=A_a^{-1}v(L).
```

Rotation preserves $H$, so

```math
v(\mathcal R_sL)=\mathcal R_sv(L).
```

Equation (P.3) then gives

```math
A_{\mathcal R_sa}^{-1}v(\mathcal R_sL)
=
\mathcal R_sy.
\tag{P.5}
```

For the CTF-R6 modular solution $P_B$, coordinatewise rotation preserves the
box $\{0,\ldots,2^B-1\}^u$. Uniqueness of the solution modulo $2^B$ therefore
gives

```math
\widetilde P_B=\mathcal R_sP_B,
\qquad
\widetilde Q_B^{\mathrm{mod}}=\mathcal R_sQ_B^{\mathrm{mod}},
\qquad
\widetilde b_B=\mathcal R_sb_B.
\tag{P.6}
```

Coordinatewise floor commutes with rotation. Hence the CTF-R6a fields obey

```math
\begin{aligned}
\widetilde Z_B^{\mathrm{ar}}
&=\mathcal R_sZ_B^{\mathrm{ar}},\\
\widetilde{\operatorname{Carry}}_B^{\mathrm{ar}}
&=\mathcal R_s\operatorname{Carry}_B^{\mathrm{ar}},\\
\widetilde\beta_B&=\mathcal R_s\beta_B,\\
\widetilde{\operatorname{Sync}}_B
&=\mathcal R_s\operatorname{Sync}_B.
\end{aligned}
\tag{P.7}
```

Thus transient lengths, vector periods, class-shadow periods,
Archimedean extinction depth, synchronization, support cardinalities, and
cyclic support-component counts are phase invariants. A stored cycle digest
whose payload includes the coordinate order is not itself invariant; its
states must first be transported to the frozen reference clock.

### 3.2 Exact character transport unit

For an arbitrary phase-labelled $a$, define the normalized cyclic character
using the theorem-local weights

```math
\vartheta_{a,t}
:=
2^{\,t+\sum_{j=0}^{t-1}a_j}3^{u-1-t},
\qquad
\operatorname{Char}_a(q)
:=
\sum_{t=0}^{u-1}\vartheta_{a,t}q_t.
\tag{P.8}
```

The coefficient of $x_t$ in
$\operatorname{Char}_a(A_ax)$ cancels for $t\ne0$. At phase zero the
wraparound coefficient is

```math
2^{u+\sum_ta_t}-3^u
=
2^n-3^u
=D.
```

Hence the chosen normalization satisfies

```math
\operatorname{Char}_a(A_ax)=Dx_0.
\tag{P.9}
```

Let $q\in\mathbb Z^u$ and $y=A_a^{-1}q$. Since
$D A_a^{-1}$ is integral, every $Dy_t$ is an integer. The bridge recurrence
gives

```math
2^{a_t+1}Dy_{t+1}
=
3Dy_t+Dq_t.
```

Because $D$ is odd, powers of two are units modulo $D$, and therefore

```math
Dy_{t+1}
\equiv
3\,2^{-(a_t+1)}Dy_t
\pmod D.
\tag{P.10}
```

For $0\le s<u$, put

```math
E_s(a)
:=
\sum_{j=0}^{s-1}(a_j+1),
\qquad
\mu_s(a)
:=
3^s2^{-E_s(a)}
\pmod D.
\tag{P.11}
```

$3$ is also a unit modulo $D$, since
$D\equiv2^n\not\equiv0\pmod3$. Thus every $\mu_s(a)$ is a unit.

By (P.3), the response to $\mathcal R_sq$ under
$A_{\mathcal R_sa}$ is $\mathcal R_sy$. Applying (P.9)--(P.10) gives

```math
\boxed{
\operatorname{Char}_{\mathcal R_sa}(\mathcal R_sq)
\equiv
\mu_s(a)\operatorname{Char}_a(q)
\pmod D.}
\tag{P.12}
```

The direction and sign can be checked already at one step:

```math
2^{a_0+1}Dy_1
=
3Dy_0+Dq_0
```

gives the target phase-zero character $Dy_1$ as
$3\,2^{-(a_0+1)}Dy_0$ modulo $D$. Thus (P.12) uses the inverse dyadic
power, not its positive power, for the left-rotation convention (P.1).
There is no determinant-orientation sign because (P.9) normalizes the
character to $Dx_0$, not to $\det(A_a)x_0$.

The full-lap check is

```math
E_u(a)=u+\sum_ta_t=n,
\qquad
\mu_u(a)=3^u2^{-n}\equiv1\pmod D.
\tag{P.13}
```

The units also satisfy the phase cocycle

```math
\mu_{r+s}(a)
\equiv
\mu_r(\mathcal R_sa)\mu_s(a)
\pmod D,
\tag{P.14}
```

with indices reduced modulo $u$ using (P.13).

Consequently, phase transport preserves:

- whether the class is zero;
- its additive order in the cyclic cokernel;
- every gcd with $D$; and
- equality of two classes after both are transported by the same shift.

It does not preserve the chosen integer residue label literally. In
particular, every cap-character residue at a fixed depth is multiplied by
the same unit $\mu_s(a)$.

### 3.3 Cyclic cap and return transport

Let $L$ be a normalized legal profile. Every level set and every top set
rotates coordinatewise. For a positive level $h$, serialize a cyclic component
by

```math
(h,p,\ell),
```

where $p$ is its first phase and $\ell$ is its cyclic length. Under
$\mathcal R_s$ this token becomes

```math
(h,p-s,\ell).
\tag{P.15}
```

This representation is phase-equivariant even when the component crosses
phase zero. A pair of ordinary endpoints $(p,q)$ without a wrap flag is not.
Parent relations in the laminar cap tree transport through the same phase
map.

If $L$ has positive height and $t$ is a top entrance, then $t-s$ is the
corresponding entrance after rotation. A return arc should likewise be
serialized as its start and cyclic length. Its ordered increment word,
interval coefficients, contracted source, and endpoint states are unchanged
after simultaneous transport of the operator, source, and phases. The cyclic
list of arcs is merely reanchored.

A height-zero normalized profile has an empty cap tree and no top-entrance
return partition. A generic source-only object has neither structure. Those
layers therefore receive typed not-applicable statuses rather than empty
records that could be confused with positive-height data.

## 4. Fixed-clock canonical rerooting

Now freeze the lower-mechanical reference clock

```math
a_t^{\mathrm{ref}}
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
\tag{P.16}
```

Let $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ be a fixed-clock normalized legal
profile:

```math
L_t\in\mathbb Z_{\ge0},
\qquad
\min_tL_t=0,
\qquad
L_{t+1}\le L_t+a_t^{\mathrm{ref}}.
\tag{P.17}
```

Define its physical gap word

```math
\gamma_t
:=
a_t^{\mathrm{ref}}+L_t-L_{t+1}.
\tag{P.18}
```

Legality gives $\gamma_t\ge0$, and telescoping gives

```math
\sum_t\gamma_t=z.
\tag{P.19}
```

### 4.1 Unique root selector

For $0\le k<u$, put

```math
C_k
:=
u\sum_{t=0}^{k-1}\gamma_t-kz
\tag{P.20}
```

and extend $C$ periodically. If $C_i=C_j$ with $0\le i<j<u$, then

```math
u\sum_{t=i}^{j-1}\gamma_t=(j-i)z.
```

Since $\gcd(u,z)=1$, this forces $u\mid j-i$, which is impossible.
Therefore the $C_k$ are pairwise distinct and have a unique maximizer
$s_*$.

Define

```math
\gamma_t^{\mathrm{root}}
:=
\gamma_{t+s_*}.
\tag{P.21}
```

For $0<t<u$,

```math
u\sum_{r=0}^{t-1}\gamma_{r+s_*}-tz
=
C_{s_*+t}-C_{s_*}
<0.
```

The prefix sum is integral, so

```math
\sum_{r=0}^{t-1}\gamma_{r+s_*}
\le
\left\lfloor\frac{tz}{u}\right\rfloor.
```

The fixed-clock canonical rooted bridge is consequently

```math
\boxed{
L_t^{\mathrm{root}}
:=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}\gamma_{r+s_*},
\qquad
0\le t\le u.}
\tag{P.22}
```

It is nonnegative with
$L_0^{\mathrm{root}}=L_u^{\mathrm{root}}=0$, and CRF-R6 recovers
$\gamma^{\mathrm{root}}$ from it. This is exactly the CRF-R6a unique
maximum-root bridge.

### 4.2 The clock-reset coboundary

Substituting (P.18) into (P.22) gives

```math
\sum_{r=0}^{t-1}\gamma_{r+s_*}
=
\sum_{r=0}^{t-1}a_{r+s_*}^{\mathrm{ref}}
+L_{s_*}-L_{s_*+t}.
```

Hence

```math
\boxed{
L_t^{\mathrm{root}}
=
L_{s_*+t}-L_{s_*}
+
\left(
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}a_{r+s_*}^{\mathrm{ref}}
\right).}
\tag{P.23}
```

The parenthesized term is the mechanical-clock coboundary. It is generally
not constant. Therefore fixed-clock canonical rerooting is not

```math
L\longmapsto\mathcal R_{s_*}L.
```

It rotates the physical gap word and then resets the mechanical clock to
$a^{\mathrm{ref}}$. Profile height, source normalization, cap components,
top entrances, the literal obstruction-residue label, and scale seeds may all
change. Those fields must be recomputed from $L^{\mathrm{root}}$ rather than
transported by (P.5)--(P.7). The obstruction class nevertheless obeys the
separate exact unit law below.

### 4.3 Physical-reroot character unit

Let

```math
H':=\operatorname{ht}(L^{\mathrm{root}}),
\qquad
\chi^{\mathrm{src}}(L)
:=
\operatorname{Char}_{a^{\mathrm{ref}}}(v(L)).
```

The IA-R2.1 bridge gauge identifies

```math
x_t:=2^{L_t-H}y_t
```

as the physical response coordinate. Rotating the physical gap necklace by
$s_*$ sends the new phase-zero coordinate to $x_{s_*}$. Since
$L_0^{\mathrm{root}}=0$, this gives

```math
y_0^{\mathrm{root}}
=
2^{H'-H+L_{s_*}}y_{s_*}.
```

Equations (P.9)--(P.12) therefore imply

```math
\boxed{
\chi^{\mathrm{src}}(L^{\mathrm{root}})
\equiv
\nu_{\mathrm{root}}(L)\,\chi^{\mathrm{src}}(L)
\pmod D,
\qquad
\nu_{\mathrm{root}}(L)
:=
2^{H'-H+L_{s_*}}\mu_{s_*}(a^{\mathrm{ref}}).}
\tag{P.23a}
```

The exponent may be negative; it is interpreted in the unit group modulo the
odd integer $D$. Thus physical rerooting preserves zero-class status,
$\gcd(\chi^{\mathrm{src}}(L),D)$, and additive obstruction-class order,
although its literal residue label generally changes. The unit
$\nu_{\mathrm{root}}(L)$ is
distinct from the pure indexed-phase unit $\mu_s$ because it includes the
bridge-gauge normalization factor.

### 4.4 Hand-worked counterexample

Take

```math
(n,u,z)=(5,3,2),
\qquad
D=5,
\qquad
a^{\mathrm{ref}}=(0,1,1),
```

and the normalized cyclic profile

```math
L=(1,0,0).
```

It is legal because

```math
0\le1+0,
\qquad
0\le0+1,
\qquad
1\le0+1
```

on the three cyclic edges. Its gap word is

```math
\boldsymbol\gamma=(1,1,0).
```

The centered walk values are

```math
(C_0,C_1,C_2)=(0,1,2),
```

so $s_*=2$ and

```math
\boldsymbol\gamma^{\mathrm{root}}
=
\mathcal R_2\boldsymbol\gamma
=
(0,1,1)
=
a^{\mathrm{ref}}.
```

Equation (P.22) gives

```math
\left(L_0^{\mathrm{root}},
L_1^{\mathrm{root}},
L_2^{\mathrm{root}},
L_3^{\mathrm{root}}\right)
=(0,0,0,0).
```

Its cyclic profile is therefore $(0,0,0)$.

By contrast,

```math
\mathcal R_2L=(0,1,0),
\qquad
\mathcal R_2a^{\mathrm{ref}}=(1,0,1).
```

Thus a positive-height normalized fixed-clock profile can be another
phase presentation of the height-zero physical necklace. Plain rotation
neither returns the reference clock nor produces the canonical rooted
profile. In a later rooted cell graph, such identifications can create
self-loops, parallel edges, and collisions with the height-zero control.

## 5. Reconstructive inverse and quotient relations

The two quotient relations now have distinct meanings.

The indexed phase quotient is (P.4). On the fixed-clock normalized language,
define the physical-root relation by

```math
L\sim_{\mathrm{root}}\widetilde L
\iff
\exists p:
\quad
\boldsymbol\gamma(\widetilde L)
=
\mathcal R_p\boldsymbol\gamma(L).
\tag{P.24}
```

Equivalently, the two profiles have the same
$\boldsymbol\gamma^{\mathrm{root}}$ and the same
$L^{\mathrm{root}}$. Relation (P.24) is not the restriction of
$\sim_{\mathrm{ph}}$ to the fixed reference clock: a nonzero rotation of
$a^{\mathrm{ref}}$ leaves that fixed-clock slice.

To prove reconstruction, fix a canonical rooted gap word
$\boldsymbol\gamma^{\mathrm{root}}$ and a phase $p$. Put

```math
\gamma_t^{(p)}
:=
(\mathcal R_p\boldsymbol\gamma^{\mathrm{root}})_t.
```

Define an integral path by

```math
d_0:=0,
\qquad
d_{t+1}:=d_t+a_t^{\mathrm{ref}}-\gamma_t^{(p)}.
\tag{P.25}
```

Both words have weight $z$, so $d_u=d_0$. Normalize by

```math
L_t^{(p)}
:=
d_t-\min_{0\le j<u}d_j.
\tag{P.26}
```

Then $\min_tL_t^{(p)}=0$, and (P.25) gives

```math
\gamma_t^{(p)}
=
a_t^{\mathrm{ref}}
+L_t^{(p)}-L_{t+1}^{(p)}
\ge0.
```

Thus $L^{(p)}$ is a normalized legal fixed-clock profile with the requested
gap rotation. Any two solutions of the first-difference equation differ by a
constant, so normalization makes (P.26) unique.

If $s_*$ is the root shift of an input profile, then its inverse necklace
phase is

```math
p\equiv-s_*\pmod u.
\tag{P.27}
```

The rooted gap word plus this one phase therefore reconstructs the original
normalized profile exactly.

## 6. Trivial coprime stabilizers

Suppose $\mathcal R_sa^{\mathrm{ref}}=a^{\mathrm{ref}}$ for some nonzero
$s$. Then $a^{\mathrm{ref}}$ has a proper period $d<u$. Writing
$u=kd$ with $k>1$, its total weight is $z=kz_0$ for the weight $z_0$ of one
period. Hence $k$ divides both $u$ and $z$, contradicting
$\gcd(u,z)=1$.

Therefore

```math
\operatorname{Stab}(a^{\mathrm{ref}})=\{0\}.
\tag{P.28}
```

The same argument applies to every nonnegative gap word of length $u$ and
weight $z$:

```math
\operatorname{Stab}(\boldsymbol\gamma)=\{0\}.
\tag{P.29}
```

It follows that:

1. every indexed phase orbit has size $u$, regardless of any extra symmetry
   of $L$ or $q$, because the clock itself is primitive;
2. every physical gap necklace has exactly $u$ distinct phase-labelled
   rotations, only one of which is the canonical maximum root;
3. the phase $p$ in (P.26) is unique; and
4. a nontrivial stabilizer in a staged coprime M4a output is an implementation
   failure, not an empirical motif.

Nontrivial stabilizers become possible only after the scope is enlarged
beyond coprime rows.

## 7. Consequence for the raw CTF-E1 population

The complete raw CTF-E1 input consists of positive-height endpoint-zero
profiles on the fixed reference clock, satisfying the CRF-R6 legal bridge
inequalities. CRF-R6a states that these bridges are in bijection with physical
gap necklaces of weight $z$ after their unique maximum rooting.

Consequently, within each indexed row:

```math
\boxed{
\text{two raw CTF-E1 records represent the same physical necklace}
\iff
\text{their bridge vectors are equal}.}
\tag{P.30}
```

The raw enumeration emits each bridge vector once and excludes the
height-zero bridge. Therefore M4a should report no physical-necklace
deduplication within CTF-E1 itself. Its nontrivial rooted quotient begins on:

- the U4 normalized fixed-clock control language;
- the future complete normalized cell-edit language; and
- phase presentations introduced while transporting edit endpoints.

These languages may contain several normalized fixed-clock representatives
of one physical necklace, including representatives whose canonical root is
the excluded height-zero bridge.

## 8. Precise M4a artifact boundary

M4a should persist two keys, not one overloaded “canonical root” key.

### 8.1 Indexed phase key

For a phase-labelled clock known to be conjugate to
$a^{\mathrm{ref}}$, use the unique shift $s_{\mathrm{ref}}$ such that

```math
\mathcal R_{s_{\mathrm{ref}}}a=a^{\mathrm{ref}}.
```

Transport every indexed field by the same shift. A reconstructive phase key
contains at least:

```math
(n,u,\text{object type},a^{\mathrm{ref}},
\mathcal R_{s_{\mathrm{ref}}}L)
```

for a profile, or the correspondingly transported $q$ for a source-only
object. Store $s_{\mathrm{ref}}$ and its inverse separately. Generic U0--U1
sources can enter this quotient even when no $L$ exists.

### 8.2 Physical rooted key

For a typed normalized legal profile, use

```math
(n,u,\boldsymbol\gamma^{\mathrm{root}})
```

or equivalently $(n,u,L^{\mathrm{root}})$. Store:

- the input-to-root shift $s_*$;
- the inverse phase $p=-s_*$;
- the clock-coboundary data or a reconstructive digest of (P.23);
- the physical-reroot character unit $\nu_{\mathrm{root}}(L)$ and its exact
  residue, gcd, zero-status, and class-order checks;
- the rooted profile and its derived source;
- an exact inverse-reconstruction flag using (P.25)--(P.26); and
- the originating normalized vertex ID.

Generic sources without a profile receive an explicit not-applicable root
status. An integralized legal-ray source may retain its originating legal
profile link, but the scaled source itself is not a canonically normalized
dyadic profile.

### 8.3 Minimum durable tables

A staged implementation should have durable equivalents of:

1. `rows`: $(n,u,z,D)$, reference clock, clock period, and convention
   version;
2. `indexed_objects`: input provenance, object type, indexed clock, profile
   or source, and M1 foreign keys where applicable;
3. `phase_maps`: reference-clock shift, inverse shift, transport unit
   $\mu_s$, stabilizer, and exact reconstruction status;
4. `rooted_profiles`: physical rooted key, rooted gap word, rooted bridge,
   rooted source, and typed derived annotations;
5. `root_maps`: normalized vertex, rooted vertex, $s_*$, inverse phase,
   coboundary certificate, and inverse-reconstruction result; and
6. `transport_checks`: layer name, source and target digests, exact check
   result, and a durable failure witness when false, including separate rows
   for the indexed unit $\mu_s$ and physical-reroot unit
   $\nu_{\mathrm{root}}(L)$.

Cyclic cap components should use `(height,start,length)` records. Return arcs
should likewise retain a cyclic start and length. On a large indexed-phase
extension, one representative plus coordinate shifts is sufficient; writing
all $u$ conjugate copies would duplicate exact data. For the physical
fixed-clock quotient, one rooted representative plus inverse phase is
sufficient only through (P.25)--(P.26), followed by recomputation of all
derived fields. Those fields are not obtained by shifting the rooted
representative. Exhaustive all-shift verification belongs in the small pilot.

Existing M1 state and cycle IDs may be reused only after their states have
been transported to the reference clock. A digest containing the original
coordinate order is not a phase quotient key.

## 9. Downstream graph boundary

The proposal's two cell graphs remain distinct:

1. the normalized graph has fixed-clock vertices $L$ and its own source,
   response, and charge; and
2. the rooted graph maps each endpoint through (P.20)--(P.23).

A rooted edge must retain:

- its normalized edge ID;
- both endpoint root maps;
- both inverse phases;
- the common indexed alignment used to compare charges and intervals; and
- whether the rooted endpoints coincide.

Root mapping can turn distinct normalized edges into parallel rooted edges or
self-loops. It can also change height, so a normalized fixed-height edge need
not remain fixed-height after rooting. Rooted source differences and
obstruction charges must be recomputed; they are not phase transports of the
normalized edge charge unless the two endpoint maps happen to be the same
pure conjugacy. Equation (P.23a) checks each endpoint residue under its own
root unit, but because those units may differ it does not turn a normalized
edge charge into a single transported rooted-edge charge.

M4b and M4c may use this frozen interface independently. M4d may compare their
return data only after common refinement and after retaining the endpoint
phase maps.

## 10. Audit conclusion

The structural core of M4a is proof-grade on the staged coprime rows once it
is split into indexed phase conjugacy and fixed-clock canonical rerooting.
The former is an exact equivariance with the character-unit correction
(P.12). The latter is the CRF-R6a maximum-root selector plus the
clock-coboundary reset (P.23), its separate physical character unit (P.23a),
and the reconstructive inverse (P.25)--(P.26).

M4a remains logically meaningful regardless of M1--M2 motif compression and
M3 exchange outcomes. Those outcomes may change how much scale data is
attached to each rooted vertex, but not the existence or necessity of the
two transport maps. The theorem core is promoted as CTF-R8 and CTF-R8a; the
audit itself makes no strategy reconciliation.
