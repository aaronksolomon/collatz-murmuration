# Charged Order-Ideal Bridge Results

Date: 2026-08-03

Status: active standalone cross-program results layer; no cycle exclusion or
trajectory-boundedness theorem claimed

This file follows the
[`Research Results File Standard`](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules.  It isolates the common finite order-ideal system beneath the cyclic
[`Order-Apéry Carry`](../../integer-admissibility/descent-completion/order-apery-carry/navigation/README.md) (`OAC`)
and charged
[`unbounded-trajectories`](../) (`UT`) programs.
Chronology, rejected overstatements, and the program disposition are in the
[`work ledger`](./charged-order-ideal-work.md) and
[`proof audit`](./charged-order-ideal-proof-audit-2026-08-03.md).

## 1. Setting And Notation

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

Write $\lambda_3:=\log_2 3$.

Let $L$ be a nonzero normalized legal temporal profile, with ordinary
coprime ideal or typed noncoprime sheet ideal $I(L)$ as appropriate.  Put

```math
M:=M_{u,z},
\qquad
\Delta(L):=M-\rho(L),
\qquad
S(I(L)):=\frac{W_{\mathrm{row}}(I(L))}{24}
=\frac{\Delta(L)}4.
\tag{COI-1.1}
```

Here $W_{\mathrm{row}}$ means the ordinary positive weight on a coprime row
and the scalar weight of the typed sheet lift otherwise.  The sheet labels
remain part of the legal object.

If the rooted word is realized from an integer $x$ to $x+e$, its **lifted
endpoint displacement** is $e\in\mathbb Z$, and

```math
\rho(L)=Dx+2^ne.
\tag{COI-1.2}
```

Its residue charge is only

```math
c(L):=[\rho(L)]_D=[2^ne]_D.
\tag{COI-1.3}
```

The lifted integer $e$, not just $c(L)$, is retained throughout.  A proper
contained legal child $K<L$ is **neutral** when its removed upper filter
$F=I(L)\setminus I(K)$ has

```math
S(F)=rD
\qquad(r\in\mathbb Z_{>0}).
\tag{COI-1.4}
```

## 2. Imported Foundations

The following statements are imported only under their source hypotheses.

1. `OAC-R1`, `SDP-R18g`, `SDN-R3a`, and `UT-R13` give the typed positive
   weight identity (COI-1.1), its $24$-divisibility, and fixed-numerator
   decoding.
2. `UT-R14` gives the all-row fixed-residue ladder and lower-rung/neutral-
   filter equivalence.  `OAC-R2` and `SDN-R7e` identify its endpoint-zero
   ground on the cyclic coprime and noncoprime branches.
3. `UT-R5` and the parity-cylinder identity used in `UT-R15` give the unique
   entrance residue
   $R(v)\equiv-3^{-u}\rho(v)\pmod {2^n}$.
4. `UT-R12` gives the open Smith form and endpoint identity; `UT-R18` gives
   the exact order of the endpoint-charge class.
5. The elementary numerator and determinant factorization of a proper power,
   also recorded in `SDN-R7.3`, is sign-independent. `UT-R13.8` gives
   $0<e<u/3$ on a physical rising first crossing.
6. `UT-R30.3` gives the physical noncoprime cofactor relation.  The cyclic
   endpoint-zero cofactor scaling is `SDN-R7e.3` and `OAC-R2`.
7. The elementary small-length clause of `UT-R9` excludes a rising first
   positive-denominator cut of length at most four.

No external paper is imported directly by this file.  Exact local sources
and transitive attribution boundaries are recorded in
[`sources.md`](./sources.md).

## COI-R1. Lifted-Charge Ladder And Affine Leaf

**Status: Proved on every nonempty lifted-$e$ fiber of nonzero legal profiles
in the setting above.**

Fix $e\in\mathbb Z$ and suppose at least one pair $(L,x)$ satisfies
(COI-1.2).  Define $G_e$ as the unique integer in $\{1,\ldots,D\}$ such that

```math
4G_e\equiv M-2^ne\pmod D,
\tag{COI-R1.1}
```

where $G_e=D$ represents the zero residue, and put

```math
X_{\star,e}
:=
\frac{M-2^ne-4G_e}{D}.
\tag{COI-R1.2}
```

Then every member of the lifted-$e$ fiber has a unique rung
$j\in\mathbb Z_{\ge0}$ satisfying

```math
\boxed{
S(I(L))=G_e+jD,
\qquad
x=X_{\star,e}-4j.}
\tag{COI-R1.3}
```

Equivalently,

```math
\boxed{x+4j=X_{\star,e}.}
\tag{COI-R1.4}
```

Each rung contains at most one rooted profile.  The residue-charge ladder of
`UT-R14` is the quotient shadow of this lifted system: if
$c=[2^ne]_D$, then $G_e=G_c$.

At $e=0$,

```math
G_0=G_{\mathrm{OAC}},
\qquad
1\le G_0<D,
\qquad
X_{\star,0}=X_\star,
\tag{COI-R1.5}
```

on both gcd branches.  In the noncoprime case,

```math
G_0=D_{\mathrm{cof}}G_0^{\mathrm{red}},
\tag{COI-R1.6}
```

exactly as in `OAC-R2` and `SDN-R7e`.

**Proof.** Since $D$ is odd, multiplication by four is invertible modulo
$D$, so (COI-R1.1) defines exactly one representative in
$\{1,\ldots,D\}$.  Combining (COI-1.1) and (COI-1.2) gives

```math
4S(I(L))=M-Dx-2^ne.
\tag{COI-R1.7}
```

Thus $S(I(L))\equiv G_e\pmod D$.  Both quantities are positive, with $G_e$
the least positive representative of its residue, so
$S(I(L))=G_e+jD$ for a unique $j\ge0$.  Substitution in (COI-R1.7) gives
(COI-R1.2)--(COI-R1.4).  Fixed-numerator decoding gives at most one rooted
profile per rung.

When $e=0$, $\rho(L)=Dx$ and $\rho(L)\equiv3D\pmod4$, so
$x\equiv3\pmod4$.  Equation (COI-R1.3) gives
$X_{\star,0}=x+4j>0$ and $X_{\star,0}\equiv3\pmod4$.  Moreover,

```math
DX_{\star,0}=M-4G_0<M,
```

while

```math
D(X_{\star,0}+4)=M+4(D-G_0)\ge M.
```

Thus $X_{\star,0}$ is exactly the largest positive integer congruent to
three modulo four whose $D$-multiple is below $M$: it is the $X_\star$
defining `OAC-R2`.  The coprime ground theorem and `SDN-R7e` give $G_0<D$
and the scaling (COI-R1.6).  $\square$

**Scope.** Residue charge zero means $D\mid e$, not necessarily $e=0$ for
the chosen realization.  It does make the word itself integer-admissible:
if $c(L)=0$, put $q=\rho(L)/D$.  Since
$D\equiv-3^u\pmod {2^n}$,

```math
q\equiv-3^{-u}\rho(L)\equiv R(L)\pmod {2^n},
```

so $q$ realizes the rooted word, and affine evaluation gives $T_L(q)=q$.
Exact closure at the chosen start still requires the lifted condition $e=0$.

## COI-R2. All-Row Neutral Transport And Protected Ballot Boundary

**Status: Proved on every typed positive row.  The first-crossing clause
additionally assumes a top row
$n=\lceil u\lambda_3\rceil$ with
$0<\varepsilon_{n,u}<1$.**

Let $K<L$ be decoded nonzero legal profiles on the same row, and suppose

```math
S(I(L)\setminus I(K))=rD,
\qquad
r\ge1.
\tag{COI-R2.1}
```

Write $j$ for the lifted-$e$ rung of $L$.  Then $j\ge r$, and $K$ lies on
rung $j-r$.

If $L$ is realized from $x$ to $x+e$, then $K$ is realized from $x+4r$ to
$x+4r+e$:

```math
\boxed{
(j,x,x+e)
\longmapsto
(j-r,x+4r,x+4r+e).}
\tag{COI-R2.2}
```

In particular,

```math
e,
\quad
[2^ne]_D,
\quad
x+4j,
\quad
x+e+4j
\tag{COI-R2.3}
```

are invariant under every neutral child edge.

Now assume

```math
n=\lceil u\lambda_3\rceil,
\qquad
\varepsilon:=n-u\lambda_3\in(0,1),
\tag{COI-R2.4}
```

and let $H$ be any normalized legal temporal profile on that row.  Define

```math
\mathcal B_{\mathrm{bal}}(n,u)
=
\left\{
1\le t<u:
\left\{\frac{tz}{u}\right\}
\le
\frac{t\varepsilon}{u}
\right\}.
\tag{COI-R2.5}
```

Then every proper prefix of $H$ has negative denominator if and only if

```math
\boxed{
H_t\ge1
\qquad
(t\in\mathcal B_{\mathrm{bal}}(n,u)).}
\tag{COI-R2.6}
```

Thus a neutral child of a rising first crossing is ballot-safe exactly when
it retains the protected boundary cells

```math
\mathcal P_{\mathrm{bal}}
=
\{(t,1):t\in\mathcal B_{\mathrm{bal}}(n,u)\}.
\tag{COI-R2.7}
```

On a noncoprime row, write
$u=du_0$ and $z=dz_0$.  Every internal bottom seam phase
$t=su_0$, $1\le s<d$, belongs to $\mathcal B_{\mathrm{bal}}$, so

```math
\boxed{
\text{a ballot-safe sheet-neutral filter avoids the entire distinguished
bottom seam antichain}.}
\tag{COI-R2.8}
```

**Proof.** From (COI-1.1) and (COI-R2.1),

```math
\rho(K)=\rho(L)+4rD.
\tag{COI-R2.9}
```

The universal parity-cylinder congruence and
$D\equiv-3^u\pmod {2^n}$ give

```math
R(K)
\equiv
R(L)+4r
\pmod {2^n}.
\tag{COI-R2.10}
```

Hence $x+4r$ realizes $K$.  Direct affine evaluation gives

```math
\begin{aligned}
2^nT_K(x+4r)
&=3^u(x+4r)+\rho(L)+4rD\\
&=2^n(x+e)+4r(3^u+D)\\
&=2^n(x+4r+e),
\end{aligned}
```

proving (COI-R2.2)--(COI-R2.3).  No coprimality step occurs.

For the ballot statement, put

```math
P_H(t)=\left\lfloor\frac{tz}{u}\right\rfloor-H_t.
```

For $1\le t<u$, the last prefix containing exactly $t$ one-bits has negative
denominator exactly when

```math
t+P_H(t)<t\lambda_3,
```

or

```math
H_t>
\frac{t\varepsilon}{u}
-\left\{\frac{tz}{u}\right\}.
\tag{COI-R2.11}
```

The right side lies in $(-1,1)$.  Since $H_t$ is a nonnegative integer,
(COI-R2.11) is automatic off the set (COI-R2.5) and is exactly $H_t\ge1$
on it.  Earlier prefixes inside the same zero gap contain fewer zeros than
its last prefix, hence have a still smaller dyadic term.  In the final gap,
every proper prefix has length at most $n-1$, and

```math
2^{n-1}<3^u
```

because $n=\lceil u\lambda_3\rceil$.  Thus the displayed last-prefix checks
cover every proper prefix.  This proves (COI-R2.6)--(COI-R2.7) on every gcd
row.

Finally, at $t=su_0$,

```math
\left\{\frac{tz}{u}\right\}
=\{sz_0\}=0
<\frac{t\varepsilon}{u},
```

so both a rising first-crossing parent and a ballot-safe child have height at
least one at $t=su_0$.  Under the typed cell correspondence `SDN-R1.9`, the
cell $(su_0,1)$ is exactly the $s$th distinguished bottom seam cell.
Therefore the removed filter omits every such cell, proving (COI-R2.8).
$\square$

**Scope.** This edge is a gauge transport, not numerical descent: lowering
the rung raises both physical endpoints.  Ballot safety preserves a finite
first-crossing segment but does not preserve membership in a chosen
unbounded orbit, a suffix-minimum tail, or unbounded continuation.  Ballot
failure exposes an earlier positive denominator; it does not by itself
produce a state below the original root.

## COI-R3. Fixed-Displacement Smith Family And Zero-Target Stratum

**Status: Proved.**

For $k$ positive descent blocks, let $A$ be the $k\times(k+1)$ open path
matrix whose $i$th row has $-3^{p_i}$ in column $i$ and
$2^{p_i+h_i}$ in column $i+1$.  Let $B$ be the square matrix obtained by
appending the endpoint row

```math
(-1,0,\ldots,0,1),
```

so the appended equation is $x_k-x_0=e$.  With

```math
u=\sum_i p_i,
\qquad
n=\sum_i(p_i+h_i),
\qquad
D=2^n-3^u,
```

one has

```math
\boxed{
\operatorname{SNF}(A)=\operatorname{diag}(1,\ldots,1),
\qquad
\operatorname{SNF}(B)=\operatorname{diag}(1,\ldots,1,D).}
\tag{COI-R3.1}
```

The matrix $B$ is the same for every fixed displacement $e$; only its
right-hand side changes.  Under the resulting cyclic obstruction coordinate,

```math
\boxed{
[\rho(w)]_D=[2^ne]_D,
\qquad
\operatorname{ord}_D[\rho(w)]
=\frac{D}{\gcd(D,e)}.}
\tag{COI-R3.2}
```

At $e=0$ the target has order one.  For a physical rising first crossing,
`UT-R18` sharpens the positive target to

```math
\operatorname{ord}_D[\rho(w)]>\frac{3D}{u}.
\tag{COI-R3.3}
```

On a positive noncoprime row, put $C=D_{\mathrm{cof}}$.  Every decoded
lifted-$e$ profile satisfies

```math
4S(I_j)\equiv-2^ne\pmod C,
\qquad
\gcd(S(I_j),C)=\gcd(e,C).
\tag{COI-R3.4}
```

The endpoint-zero cyclic ladder therefore satisfies

```math
C\mid S(I_j),
\tag{COI-R3.5}
```

whereas a physical suffix-minimum rising first crossing, for which
$0<e<u/3<C$, satisfies

```math
C\nmid S(I_j).
\tag{COI-R3.6}
```

**Proof.** `UT-R12` proves the first Smith form.  Expanding $\det B$ along
the path leaves the two endpoint products, so

```math
|\det B|
=
\prod_i2^{p_i+h_i}-\prod_i3^{p_i}
=D.
```

The $k\times k$ minors of $A$ occur among the $k\times k$ minors of $B$.
Their gcd is one, so the product of the first $k$ Smith invariants of $B$ is
one.  The determinant gives the final invariant $D$, proving (COI-R3.1).

Equation (COI-1.2) proves the class identity in (COI-R3.2); since $2^n$ is
a unit modulo odd $D$, the displayed order follows.  Equation (COI-R3.3) is
`UT-R18`.  Reducing (COI-R1.7) modulo $C$ proves the congruence in
(COI-R3.4), because $C\mid M,D$.  Both $4$ and $2^n$ are units modulo odd
$C$, so it also proves the gcd equality.  Setting $e=0$ gives
(COI-R3.5), consistently with `SDN-R7e.3`.  The physical bound
$0<e<u/3<C$ gives (COI-R3.6), which is the nondivisibility clause of
`UT-R30.3`.  $\square$

**Interpretation.** Lifted endpoint displacement $e=0$ is regular inside the
square fixed-boundary matrix family: there is no additional rank or
Smith-form jump there.  It is singular in the target, decoder, and dynamics.
The actual operator transition is from free open endpoints to any fixed
endpoint relation; the zero right-hand side then activates cyclic period and
cofactor structure that physical positive displacement does not share.

## COI-R4. Proper-Power Charge Gate

**Status: Proved for every realized repeated finite segment with positive
one-count. For this result only, the repeated base need not lie on a positive
row.**

Let $w=v^m$ with $m\ge2$, where $v$ has length $N\ge1$, contains $U\ge1$
one-bits, and

```math
D_0:=2^N-3^U\ne0.
```

The nonvanishing is automatic by unique prime factorization, but is displayed
to make the quotient below explicit.

Define the odd repetition cofactor

```math
C_m
:=
\frac{2^{mN}-3^{mU}}{2^N-3^U}
=
\sum_{a=0}^{m-1}2^{Na}3^{U(m-1-a)}.
\tag{COI-R4.1}
```

If $w$ maps an integer $x$ to $x+e$, then

```math
\boxed{C_m\mid e.}
\tag{COI-R4.2}
```

Consequently,

```math
\boxed{
 C_m\nmid e
 \Longrightarrow
 w\ne v^m,
 \qquad
 0<|e|<C_m
 \Longrightarrow
 w\ne v^m.}
\tag{COI-R4.3}
```

In particular, a physical rising first-positive-denominator word is not a
proper power.

**Proof.** Direct affine composition, equivalently the proper-power
identities recorded in `SDN-R7.3`, gives

```math
\rho(w)=C_m\rho(v),
\qquad
2^{mN}-3^{mU}=C_mD_0.
```

The endpoint identity for $w$ therefore becomes

```math
C_m\rho(v)=C_mD_0x+2^{mN}e.
\tag{COI-R4.4}
```

Only the $a=0$ term in (COI-R4.1) is odd, so $C_m$ is odd.  Hence
$\gcd(C_m,2^{mN})=1$, and (COI-R4.4) proves $C_m\mid e$.

For a physical rising first crossing, the total one-count would be $u=mU$
and its positive full determinant $C_mD_0$ forces $D_0>0$. Moreover,
`UT-R13.8` gives

```math
0<e<\frac{mU}{3}.
```

But

```math
C_m\ge3^{U(m-1)}>\frac{mU}{3}.
```

For $m=2$, $3^U\ge3U>2U/3$.  Increasing $m$ multiplies the left side by
$3^U\ge3$, while the right side grows by the factor $(m+1)/m<2$.
Induction proves the last inequality.  A positive multiple of $C_m$ cannot
lie below $C_m$, proving the physical first-crossing consequence.  The two
general implications in (COI-R4.3) follow directly from (COI-R4.2).
$\square$

**Zero-fiber contrast.** At $e=0$, (COI-R4.2) is automatic and cancellation
of $C_m$ recovers the shorter fixed-point equation. On a positive cyclic
row this is the integer-admissibility equivalence `SDN-R7.4`.
Proper-power reduction is therefore available on the cyclic fiber but is
impossible for a physical rising first crossing.
The latter also follows directly from the strict first-crossing boundary:
if $w=v^m$ had positive denominator, its proper prefix $v$ would already
have positive denominator.  COI-R4.2 is stronger because it constrains
arbitrary realized repeated segments, not only first crossings.

## COI-R5. Least-State Cycle First-Crossing Cut

**Status: Proved for every least-period positive integer cycle.  For this
result only, the complete cycle row need not lie in the standing strip
$0<z<u$; that condition is restored wherever the OAC model is invoked.  No
imported cycle-scale bound is used.**

Let $(x_t)_{t\in\mathbb Z}$ be a positive Collatz cycle of least state period
$N$, root it at

```math
x_0=m:=\min_{0\le t<N}x_t,
```

and let $u_t$ be the number of one-bits in its first $t$ steps.  Put

```math
D_t:=2^t-3^{u_t},
\qquad
\tau:=\min\{1\le t\le N:D_t>0\}.
\tag{COI-R5.1}
```

Then $\tau$ exists, the $\tau$th crossing step ends in a zero-bit, and

```math
\boxed{
\tau=\lceil u_\tau\lambda_3\rceil,
\qquad
0<\tau-u_\tau\lambda_3<1.}
\tag{COI-R5.2}
```

Exactly one of the following holds.

1. If $\tau<N$, then

   ```math
   e:=x_\tau-m>0,
   ```

   every intermediate state is strictly larger than $m$, and the prefix is
   a rising strict first-positive-denominator segment with a normalized
   legal charged profile.  If its profile $L$ is nonzero, `COI-R1`--`COI-R2`
   apply; $L=0$ is the separate mechanical/virtual-rung boundary.  The
   remaining cycle word is a return continuation from $m+e$ to $m$.
2. If $\tau=N$, then $e=0$ and the complete cycle word is an endpoint-zero
   strict first-crossing loop.  When its row lies in the standing OAC strip,
   a nonzero $L$ is exactly an OAC full-zero profile; $L=0$ is the separate
   zero-bridge boundary.

**Proof.** At the full period, (COI-1.2) with $e=0$ gives
$\rho(w)=D_Nm>0$, so $D_N>0$ and $\tau$ exists.  For $t>0$, one cannot have
$D_t=0$ because no positive powers of two and three are equal.  Thus
$D_t<0$ for $0<t<\tau$.

The first bit is one: a zero-bit step from the least state would send $m$ to
$m/2<m$.  Hence $D_1=2-3<0$ and $\tau\ge2$.

Let $s_t=t-u_t\lambda_3$.  If the crossing bit were one, then

```math
s_\tau-s_{\tau-1}=1-\lambda_3<0,
```

which cannot move $s_{\tau-1}<0$ to $s_\tau>0$.  Hence it is zero,
$u_{\tau-1}=u_\tau$, and

```math
\tau-1<u_\tau\lambda_3<\tau,
```

proving (COI-R5.2).

In the proper-cut case, the elementary small-length clause of `UT-R9`
excludes $\tau\le4$.  Hence $u_\tau\ge3$, $\tau\ge5$, and
$0<z=\tau-u_\tau<u_\tau$.  Positivity and reduction modulo eight give
$D_\tau>1$.  Write the cut as

```math
1\,0^{\gamma_0}1\,0^{\gamma_1}\cdots
1\,0^{\gamma_{u_\tau-1}}
```

and put $P(t)=\sum_{a<t}\gamma_a$.  Every proper completed block has
$D_{t+P(t)}<0$, so

```math
P(t)<t(\lambda_3-1)<\frac{tz}{u_\tau}.
```

Thus

```math
U_t:=\left\lfloor\frac{tz}{u_\tau}\right\rfloor,
\qquad
a_t:=U_{t+1}-U_t,
\qquad
L_t=\left\lfloor\frac{tz}{u_\tau}\right\rfloor-P(t)\ge0,
\qquad
L_0=L_{u_\tau}=0,
```

and
$a_t+L_t-L_{t+1}=\gamma_t\ge0$.  This proves normalized legality and the
standing COI row hypotheses for a proper cut.

If $\tau=N$ and the complete row lies in the standing OAC strip, the same
$P(t)$ argument applies to every proper completed block and proves normalized
legality there as well.

Least state period makes $x_0,\ldots,x_{N-1}$ distinct, so $m$ occurs only
at $t=0$ modulo $N$.  If $\tau<N$, every state through the cut is therefore
strictly larger than $m$ after time zero, and in particular $e>0$.  If
$\tau=N$, periodicity gives $x_\tau=m$ and $e=0$.  $\square$

**Boundary cases.** The trivial $1\leftrightarrow2$ cycle reaches the second
case on the boundary $n=2u$ and is outside the standing strip $0<z<u$.
The theorem does not assert that a positive-rise cycle prefix has nonzero
residue charge; its lifted $e$ is the correct coordinate.

## 3. Consequences And Exact Open Boundary

The maximal established common object is

```math
\boxed{
\text{typed charged ideal}
+\text{ exact displacement}
+\text{ interval/circle boundary data}.}
```

Within it:

- the mass ladder, neutral filters, affine endpoint transport, and
  first/last carry mechanics are charge-uniform;
- the top-row ballot boundary is a protected set of cells on every gcd row;
- cycle words and open first crossings meet at the finite object isolated by
  `COI-R5`; and
- lifted displacement $e=0$ recovers OAC exactly, while arbitrary repeated
  realized segments obey the charge divisibility gate `COI-R4`.

The same structure does **not** give a common well-founded counterexample
descent.  A neutral child lowers $j$ but raises $x$ by the compensating amount
$4r$.  At $e=0$ it is automatically another closed word, so least period and
rung support the conditional OAC minimality argument.  At $e>0$ it is merely
another finite segment at a larger start.  Collatz dynamics is not invariant
under additive translation, and no theorem transports the future from
$x+e$ to $x+e+4r$.

The following remain open:

1. transport of an unbounded-tail witness through a ballot-safe child;
2. a theorem making ballot failure force an actual state below the source
   root;
3. an internal-realization theorem placing a charged child on the original
   orbit;
4. an upward completion at smaller start together with continuation
   transport; and
5. the independent infinite-supercritical branch of UT Direction 02.

Therefore `COI-R1`--`COI-R5` justify a shared finite theorem layer, not a
merger of IA Direction 07 and UT Direction 02.

## 4. Source Map

No direct external bibliography is required: every logical import is a
repository theorem whose own source register governs any transitive external
dependency.

| Result | Repository proof sources |
|---|---|
| COI-R1 | OAC-R1--OAC-R2, UT-R13--UT-R14, SDP-R18g/SDP-R18j, and SDN-R3a/SDN-R7e |
| COI-R2 | COI-R1, the all-row positive lift, UT-R5, the parity-cylinder identity used in UT-R15, the temporal exponent identity of SDP-R18g, and the typed SDN-R1 cell correspondence |
| COI-R3 | UT-R12, UT-R18, SDN-R7e, and UT-R30 |
| COI-R4 | Elementary affine repetition factorization (also SDN-R7.3--SDN-R7.4), UT-R12.2, and UT-R13.8 for the physical specialization |
| COI-R5 | Direct affine composition, positivity, least-period distinctness, multiplicative independence of $2$ and $3$, and the elementary UT-R9 small-length clause |

The exact file-level paths and scope notes are in
[`sources.md`](./sources.md).
