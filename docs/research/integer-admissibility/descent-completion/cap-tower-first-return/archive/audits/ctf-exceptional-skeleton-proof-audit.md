# CTF Exceptional-Skeleton Proof Audit

Date: 2026-07-30

Status: proof audit complete; exact finite falsification reconciled

Received source:
[`ctf-exceptional-skeleton-return-2026-07-30.txt`](./snapshots/ctf-exceptional-skeleton-return-2026-07-30.txt)

The source was generated without the post-pilot CTF state. This audit
therefore checks each claim against the current results rather than treating
the return as a continuation of the active theory synthesis. No statement in
this file has a stable `CTF-R*` label or promoted-result status.

## 1. Scope And Notation

Fix a coprime positive-denominator row with mechanical increment word
$a\in\{0,1\}^u$, weight $z$, $n:=u+z$, and

```math
D=2^{u+z}-3^u>0.
```

Let $L$ be a canonically rooted legal profile with
$H:=\operatorname{ht}(L)>0$, native dense source
$v^{\mathrm{temp}}(L)=2^{H-L}$, and positive integral repayment

```math
\mathsf A_a^{\mathrm{br}}\eta
=
v^{\mathrm{temp}}(L),
\qquad
\nu_2(\eta_t)=H-L_t.
```

Write

```math
J_h:=\{t:L_t\ge h\},
\qquad
c_h:=\operatorname{comp}_{\mathrm{temp}}(h),
\qquad
m_{\mathrm{top}}:=c_H.
```

The received notation is translated as follows.

| Received | Audit notation and disposition |
|---|---|
| $H$ | Local abbreviation for the canonical $\operatorname{ht}(L)$ |
| $m$ | $m_{\mathrm{top}}=\operatorname{comp}_{\mathrm{temp}}(H)$ |
| $\varsigma$ | $\operatorname{slack}_{\mathrm{co}}(L):=z+1-H-m_{\mathrm{top}}$ |
| $e$ | $e_{\mathrm{exc}}(L)$, the number of nonstandard top-to-top arcs |
| $(A,B,q)$ | The existing CTF-R3 arc data $(A_i,B_i,q_i^{\mathrm{FR}})$ |
| $X_t$ | The theorem-local actual odd state $X_t^{\mathrm{odd}}$ |
| $(H,\operatorname{Vol})$ minimality | Not retained; CTF-R13b inclusion-minimal zero ideals are stronger |

The descriptive slack notation was initially local to this audit. It is now
promoted in CTF-R15a and entered in the canonical symbol registry.

## 2. Audited Structural Claims

### ES-A1. Actual odd-state normalization and entrance congruence

**Disposition: proved; primitivity conclusion already covered by CTF-R13b.**

Define

```math
X_t^{\mathrm{odd}}
:=
2^{L_t-H}\eta_t.
```

The exact repayment valuations make every $X_t^{\mathrm{odd}}$ a positive
odd integer. Substituting
$\eta_t=2^{H-L_t}X_t^{\mathrm{odd}}$ into the bridge equation gives

```math
2^{g_t+1}X_{t+1}^{\mathrm{odd}}
-3X_t^{\mathrm{odd}}
=1,
\qquad
g_t=a_t+L_t-L_{t+1}.
\tag{ES-A1.1}
```

At a top entrance $t_i$, CTF-R2 gives

```math
L_{t_i}=H-1,
\qquad
L_{t_i+1}=H,
\qquad
g_{t_i}=0.
```

Since the top indicator vanishes at $t_i$,

```math
x_i
=
\eta'_{t_i}
=
\frac{\eta_{t_i}}2
=
X_{t_i}^{\mathrm{odd}}.
\tag{ES-A1.2}
```

Equation (ES-A1.1) and oddness of
$X_{t_i+1}^{\mathrm{odd}}$ give

```math
\boxed{x_i\equiv3\pmod4.}
\tag{ES-A1.3}
```

The return's separate proper-power exclusion is not new: CTF-R13b already
proves that the temporal gap word on a coprime row is primitive.

### ES-A2. Superlevel-component-union lowering

**Disposition: proved as a legal move and exact charge formula; its
minimality consequence is subsumed by CTF-R13b.**

Fix $1\le h\le H$. Let $E$ be a nonempty union of cyclic components of
$J_h$, put

```math
e_E:=\mathbf1_E,
\qquad
s_E:=v^{\mathrm{temp}}(L)e_E,
\qquad
L^E:=L-e_E.
\tag{ES-A2.1}
```

Then $L^E$ is legal. Indeed, away from a boundary of $E$ the legal step
inequality is unchanged. At an entrance to $E$, lowering the target makes
the inequality weaker. At an exit,

```math
L_t\ge h>L_{t+1},
```

so $L_{t+1}-L_t\le-1\le a_t-1$, exactly the strengthened inequality after
lowering the source coordinate. Since $h\ge1$, no zero-height coordinate is
lowered and the canonical minimum remains zero.

For any common $H_{\mathrm{hom}}\ge z$, direct subtraction gives the
fixed-height identity

```math
\boxed{
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L^E)
-
v^{\mathrm{temp},[H_{\mathrm{hom}}]}(L)
=
2^{H_{\mathrm{hom}}-H}s_E.}
\tag{ES-A2.2}
```

At native height, exactly one of the following holds:

```math
\operatorname{ht}(L^E)=H
\quad\Longrightarrow\quad
v^{\mathrm{temp}}(L^E)
=v^{\mathrm{temp}}(L)+s_E,
\tag{ES-A2.3}
```

```math
\operatorname{ht}(L^E)=H-1
\quad\Longrightarrow\quad
v^{\mathrm{temp}}(L^E)
=\frac{v^{\mathrm{temp}}(L)+s_E}{2}.
\tag{ES-A2.4}
```

Because multiplication by $2$ is a cokernel automorphism,
if $L$ has zero obstruction then

```math
\boxed{
\operatorname{Obs}_{H_{\mathrm{hom}}}(L^E)=0
\iff
\operatorname{cl}_{\mathsf A_a^{\mathrm{br}}}(s_E)=0.}
\tag{ES-A2.5}
```

If $L=L_*$ is the inclusion-minimal nonzero zero ideal supplied by
CTF-R13b, then every nonempty $E$ gives the strict legal subideal
$L^E<L_*$. CTF-R13b.9 therefore already implies that the class in
(ES-A2.5) is nonzero. A new lexicographic
$(H,\operatorname{Vol})$ minimality principle is unnecessary.

### ES-A3. Exact coarea-slack decomposition

**Disposition: proved from the CTF-R3 coarea ledger.**

Let $\operatorname{rise}(L)$ be the number of temporal edges on which
$L_{t+1}=L_t+1$. Legality and $a_t\in\{0,1\}$ imply that every positive
rise has size one. Each rise is the unique cyclic entrance to one component
of exactly one positive superlevel, and every such component has one
entrance. Hence

```math
\boxed{
\operatorname{rise}(L)
=
\sum_{h=1}^Hc_h.}
\tag{ES-A3.1}
```

The CTF-R3 bound $\operatorname{rise}(L)\le z$ and
$c_H=m_{\mathrm{top}}$ now give

```math
\boxed{
\begin{aligned}
\operatorname{slack}_{\mathrm{co}}(L)
&:=z+1-H-m_{\mathrm{top}}
\\
&=
\bigl(z-\operatorname{rise}(L)\bigr)
+
\sum_{h=1}^{H-1}(c_h-1)
\ge0.
\end{aligned}}
\tag{ES-A3.2}
```

Thus the two terms count, respectively, mechanical one-edges on which the
profile does not rise and excess lower-superlevel components.

The canonical endpoint clock sharpens nonnegativity. Since $0<z<u$,

```math
a_{u-1}
=
z-\left\lfloor\frac{(u-1)z}{u}\right\rfloor
=1.
```

But $L_u=L_0=0\le L_{u-1}$, so the terminal mechanical one-edge is not a
rise. Therefore

```math
z-\operatorname{rise}(L)\ge1,
\qquad
\boxed{\operatorname{slack}_{\mathrm{co}}(L)\ge1.}
\tag{ES-A3.3}
```

The return's zero-slack branch is consequently empty on the canonical
endpoint-displayed CTF clock.

### ES-A4. Standard top arc and exceptional-arc bound

**Disposition: proved, including cyclic endpoints and $H=1$.**

Extend the mechanical word periodically. Since

```math
\frac zu
>
\log_2 3-1
>
\frac12,
```

every cyclic length-two window contains a one:

```math
a_t+a_{t+1}
=
\left\lfloor\frac{(t+2)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\ge1.
\tag{ES-A4.1}
```

Hence $a$ has no cyclic occurrence of $00$.

Consider a top-to-top interval of temporal length two with height pattern

```math
H-1,\ H,\ H-1
```

and increment pattern $(1,0)$. CTF-R2 gives peeled sources $(-1,2)$.
Therefore its CTF-R3 contraction is

```math
\boxed{
(A_i,B_i,q_i^{\mathrm{FR}})
=(8,9,5),
\qquad
8x_{i+1}-9x_i=5.}
\tag{ES-A4.2}
```

After the local shift $y_i:=x_i+5$, this becomes

```math
\boxed{8y_{i+1}=9y_i.}
\tag{ES-A4.3}
```

Call precisely these arcs standard and all other top-to-top arcs
exceptional.

For $H\ge2$, map each top component to its containing component of
$J_{H-1}$, and let $b$ be the number of $J_{H-1}$ components that meet the
top level. Thus $1\le b\le c_{H-1}$. If $b\ge2$, exactly $b$ cyclic
top-to-top transitions cross between such components; if $b=1$, there is no
different-component transition.

Within one $J_{H-1}$ component, every edge after one top entrance and before
the next is a non-rise. If none is a mechanical one-edge, they are all
zero-edges. The no-$00$ property forces the interval to have length two;
its second increment is then zero, so (ES-A4.2) applies. The cyclic return
from the last top component to the first may leave the sole top-bearing
$J_{H-1}$ component when $b=1$, but that interval contains the terminal
unused one-edge from ES-A3. Consequently every noncrossing exceptional arc
contains a distinct edge with

```math
a_t=1,
\qquad
L_{t+1}\le L_t.
```

The top-to-top intervals partition the temporal cycle, so these edges can
be charged injectively. Their total number is
$z-\operatorname{rise}(L)$.

If $b\le c_{H-1}-1$, charge all crossing arcs to distinct units of
$c_{H-1}-1$ and every remaining exceptional arc to its unused one-edge. If
$b=c_{H-1}\ge2$, the crossing interval containing the terminal edge is
charged to that unused one-edge, while the other $c_{H-1}-1$ crossing arcs
use the component budget. If $b=c_{H-1}=1$, there are no crossing arcs and
the unused-one charge suffices. Uniformly, for $H\ge2$,

```math
\begin{aligned}
e_{\mathrm{exc}}(L)
&\le
\bigl(c_{H-1}-1\bigr)
+
\bigl(z-\operatorname{rise}(L)\bigr)
\\
&\le
\operatorname{slack}_{\mathrm{co}}(L).
\end{aligned}
\tag{ES-A4.4}
```

For $H=1$, there are no between-component transitions. Every exceptional
arc has a distinct unused one-edge, and ES-A3.2 reduces to

```math
e_{\mathrm{exc}}(L)
\le
z-\operatorname{rise}(L)
=
\operatorname{slack}_{\mathrm{co}}(L).
\tag{ES-A4.5}
```

Finally, at least one arc is exceptional. If all
$m_{\mathrm{top}}\ge1$ arcs were standard, the CTF-R3 product identities
would give

```math
\frac{2^{u+z}}{3^u}
=
\prod_i\frac{A_i}{B_i}
=
\left(\frac89\right)^{m_{\mathrm{top}}}
<1,
```

contrary to $D>0$. Therefore

```math
\boxed{
1
\le
e_{\mathrm{exc}}(L)
\le
\operatorname{slack}_{\mathrm{co}}(L).}
\tag{ES-A4.6}
```

In particular,

```math
\operatorname{slack}_{\mathrm{co}}(L)=1
\Longrightarrow
e_{\mathrm{exc}}(L)=1,
```

and slack two implies at most two exceptional arcs.

This proves the combinatorial structural hinge. Calling the contracted
object a circuit of “rank $e_{\mathrm{exc}}$” remains deferred until the
contraction and its retained arithmetic data are defined exactly.

## 3. Audited Consequences

### ES-A5. Standard runs and the global run-length gate

**Disposition: proved.**

If $k\ge0$ consecutive arcs are standard, iteration of (ES-A4.3) gives

```math
8^ky_{\mathrm{out}}
=
9^ky_{\mathrm{in}}.
```

Coprimality of $8^k$ and $9^k$ gives an integer $s>0$ with

```math
y_{\mathrm{in}}=8^ks,
\qquad
y_{\mathrm{out}}=9^ks.
```

Both endpoints satisfy $y=x+5\equiv0\pmod4$ by (ES-A1.3). Since $9^k$ is
odd,

```math
\boxed{
y_{\mathrm{in}}=8^ks,
\qquad
y_{\mathrm{out}}=9^ks,
\qquad
s\in4\mathbb Z_{>0}.}
\tag{ES-A5.1}
```

Let $Y^\sharp$ be any valid uniform bound $x_i\le Y^\sharp$. Every standard
run therefore satisfies

```math
\boxed{4\cdot8^k\le Y^\sharp+5.}
\tag{ES-A5.2}
```

The $m_{\mathrm{top}}-e_{\mathrm{exc}}$ standard arcs occupy at most
$e_{\mathrm{exc}}$ cyclic runs, including zero-length runs. One run has
length at least

```math
\left\lceil
\frac{m_{\mathrm{top}}}{e_{\mathrm{exc}}}
\right\rceil-1
\ge
\left\lceil
\frac{m_{\mathrm{top}}}
{\operatorname{slack}_{\mathrm{co}}(L)}
\right\rceil-1.
```

Thus every candidate obeys the exact global gate

```math
\boxed{
4\cdot
8^{
\left\lceil
m_{\mathrm{top}}/
\operatorname{slack}_{\mathrm{co}}(L)
\right\rceil-1
}
\le
Y^\sharp+5.}
\tag{ES-A5.3}
```

### ES-A6. Proper two-sided CRT radius

**Disposition: proved on the positive integral CTF-R3 branch.**

Distinct top entrances cannot be adjacent: one phase cannot simultaneously
have heights $H$ and $H-1$. Hence every top-to-top arc has temporal length
at least two.

Take $r\ge1$ arcs backward and $r$ arcs forward from an entrance. The CTF-R3a
block congruences determine its amplitude modulo

```math
B_-A_+,
\qquad
B_-\ge3^{2r},
\qquad
A_+\ge2^{2r}.
```

The dyadic and ternary factors are coprime, so the modulus is at least
$36^r$. Put

```math
r_{\mathrm{CRT}}
:=
1+\left\lfloor\log_{36}Y^\sharp\right\rfloor.
\tag{ES-A6.1}
```

Then $36^{r_{\mathrm{CRT}}}>Y^\sharp$. If
$m_{\mathrm{top}}>2r_{\mathrm{CRT}}$, the window is proper and its least
nonnegative CRT representative $c_i$ must pass

```math
\boxed{
1\le c_i\le Y^\sharp,
\qquad
c_i\equiv3\pmod4.}
\tag{ES-A6.2}
```

Failure of either condition is an exact proper-window witness. Identical
decorated proper windows have the same CRT representative and hence the same
actual odd state. Determinism then makes the temporal gap word periodic,
contradicting the coprime-row primitivity already proved in CTF-R13b.

### ES-A7. Exceptional-skeleton contraction and rank one

**Disposition: proved as exact arithmetic; “rank” means the number of
vertices after homogeneous standard-run contraction, not matrix rank.**

Contract each maximal standard run through (ES-A5.1) into the adjacent
exceptional arcs. This produces a cyclic shifted circuit with exactly
$e_{\mathrm{exc}}$ vertices, retains the full products
$2^{u+z}$ and $3^u$, and retains positive states in
$4\mathbb Z_{>0}$. Define its exceptional-skeleton rank to be this vertex
count. ES-A4.6 then gives

```math
\boxed{
\operatorname{rank}_{\mathrm{exc}}(L)
=
e_{\mathrm{exc}}(L)
\le
\operatorname{slack}_{\mathrm{co}}(L).}
\tag{ES-A7.1}
```

In rank one, put $k=m_{\mathrm{top}}-1$. The exceptional arc has

```math
A_E=2^{u+z-3k},
\qquad
B_E=3^{u-2k},
\qquad
A_Ex_0-B_Ex_k=q_E^{\mathrm{FR}}.
\tag{ES-A7.2}
```

Define the shifted exceptional source

```math
\widetilde q_E
:=
q_E^{\mathrm{FR}}+5(A_E-B_E).
\tag{ES-A7.3}
```

Substitution of
$y_0=8^ks$, $y_k=9^ks$, and
$s\in4\mathbb Z_{>0}$ gives

```math
\boxed{
\widetilde q_E
=
Ds
\in
4D\mathbb Z_{>0}.}
\tag{ES-A7.4}
```

This divisibility is exact and stronger than
$D\mid\widetilde q_E$.

### ES-A8. Rank-two elimination

**Disposition: proved as exact arithmetic.**

After contracting the two standard runs, write the shifted rank-two circuit
as

```math
\widehat A_1y_2-\widehat B_1y_1=\widehat q_1,
\qquad
\widehat A_2y_1-\widehat B_2y_2=\widehat q_2,
\tag{ES-A8.1}
```

with

```math
\widehat A_1\widehat A_2=2^{u+z},
\qquad
\widehat B_1\widehat B_2=3^u,
\qquad
y_1,y_2\in4\mathbb Z_{>0}.
```

The two eliminations give

```math
\boxed{
Dy_1
=
\widehat B_2\widehat q_1
+
\widehat A_1\widehat q_2,}
\tag{ES-A8.2}
```

```math
\boxed{
Dy_2
=
\widehat A_2\widehat q_1
+
\widehat B_1\widehat q_2.}
\tag{ES-A8.3}
```

Both right sides must therefore lie in $4D\mathbb Z_{>0}$.

### ES-A9. Repaired amplitude cap

**Disposition: proved after replacing the return's unsupported additive
constant.**

Put

```math
\varepsilon:=\varepsilon_{n,u},
\qquad
\vartheta:=2^{\varepsilon/u},
\qquad
G_\vartheta(d):=\sum_{j=0}^{d-1}\vartheta^j,
\qquad
C_H:=\max\{2,2^{H-1}\}.
```

Every positive peeled-source coordinate is at most $C_H$. For an interval
of $d$ temporal odd steps, mechanical balance gives

```math
-1+\frac{d\varepsilon}{u}
<
\log_2\frac{A_I}{B_I}
<
1+\frac{d\varepsilon}{u}.
\tag{ES-A9.1}
```

Expanding the contracted source and discarding its negative terms yields,
for every top arc of length $\ell_i$,

```math
\boxed{
\frac{q_i^{\mathrm{FR}}}{B_i}
<
\frac{2C_H}{3}G_\vartheta(\ell_i).}
\tag{ES-A9.2}
```

Since $\ell_i\ge2$ and $\sum_i\ell_i=u$, discrete convexity gives

```math
\sum_iG_\vartheta(\ell_i)
\le
S_{u,m_{\mathrm{top}}}(\vartheta)
:=
G_\vartheta(u-2m_{\mathrm{top}}+2)
+
(m_{\mathrm{top}}-1)G_\vartheta(2).
\tag{ES-A9.3}
```

Let $x_*=\min_i x_i$. The CTF-R3 closure identity and
$\log_2(1+t)<t/\log 2$ give

```math
\boxed{
x_*
<
\frac{2C_H}
{3\varepsilon\log 2}
S_{u,m_{\mathrm{top}}}(\vartheta).}
\tag{ES-A9.4}
```

For an interval of length $d$ from $x_*$ to another entrance, block
contraction gives

```math
x_i
=
\frac{B_I}{A_I}x_*
+
\frac{q_I}{A_I}.
```

Equation (ES-A9.1) gives $B_I/A_I<2$. A suffix expansion, using
$A_t\ge2$ at each temporal step, gives the safe estimate

```math
\frac{q_I}{A_I}
<
C_H\sum_{j=0}^{d-1}\vartheta^{-j}
\le
C_Hd
\le
C_Hu.
\tag{ES-A9.5}
```

Therefore every top entrance satisfies

```math
\boxed{
x_i
<
\widehat Y_{n,u,H,m_{\mathrm{top}}}^{\mathrm{ES}}
:=
\frac{4C_H}
{3\varepsilon\log 2}
S_{u,m_{\mathrm{top}}}(\vartheta)
+
C_Hu.}
\tag{ES-A9.6}
```

One may use

```math
Y^\sharp
:=
\min\left\{
Y_{n,u,H},
\widehat Y_{n,u,H,m_{\mathrm{top}}}^{\mathrm{ES}}
\right\}.
\tag{ES-A9.7}
```

The return asserted the smaller additive term
$2C_Hu/3$ without deriving it. ES-A9.5 proves $C_Hu$ instead; the
asymptotic improvement from order $2^Hu^2/\varepsilon$ to
$2^Hu/\varepsilon$ remains.

In rank one, $d=u-2k$ in (ES-A9.2), and (ES-A7.4) gives the necessary scalar
gate

```math
\boxed{
4(2^\varepsilon-1)9^k
<
\frac{2C_H}{3}G_\vartheta(u-2k)
+
5\left(
2^\varepsilon\left(\frac98\right)^k-1
\right).}
\tag{ES-A9.8}
```

The reverse weak inequality excludes that rank-one candidate.

### ES-A10. Digit-wall localization

**Disposition: localization proved; singleton-lift and finite-language
claims remain open.**

Choose a digit depth $B$ with $2^B>2Y^\sharp$ and use the established CTF-R5
high-digit state
$\eta_{\mathrm{hi}}^{(B)}$. At a top entrance,
$\eta_t=2x_i<2^B$. By ES-A1.3, a surviving candidate has $x_i\ge3$, so
$Y^\sharp\ge3$. On a standard arc, the sole internal top state is

```math
X_{t+1}^{\mathrm{odd}}
=
\frac{3x_i+1}{2}
<
2Y^\sharp
<
2^B.
```

Thus the high-digit state vanishes at every phase of every standard arc:

```math
\boxed{
\eta_{\mathrm{hi},t}^{(B)}=0
\quad
\text{on every standard arc}.}
\tag{ES-A10.1}
```

All nontrivial high-digit excursions are consequently confined to the
$e_{\mathrm{exc}}\le\operatorname{slack}_{\mathrm{co}}$ exceptional arcs.

The return's further assertion that fixing a quotient pattern leaves an
affine parameter interval of width at most
$2^B/\max\{A_I,B_I\}$ was not derived from the current CTF-R5 excursion
definitions. Even after that estimate, the endpoint convention must be
fixed before width one implies a singleton integer lift. The proposed
finite bounded-carry atom language is therefore not proved by this audit.

## 4. Current Claim Disposition

| Received claim | Current status |
|---|---|
| Actual odd-state recurrence and $x_i\equiv3\pmod4$ | Proved in ES-A1 |
| Proper-power exclusion | Already CTF-R13b |
| Component-union lowering and source charge | Proved in ES-A2 |
| Laminar-zero-free minimal object | Already follows from CTF-R13b inclusion minimality |
| Coarea-slack identity | Proved in ES-A3 |
| Standard $(8,9,5)$ arc and shift by $5$ | Proved in ES-A4 |
| $\operatorname{slack}_{\mathrm{co}}\ge1$ and $1\le e_{\mathrm{exc}}\le\operatorname{slack}_{\mathrm{co}}$ | Proved in ES-A3--ES-A4 |
| Standard-run and proper-window CRT consequences | Proved in ES-A5--ES-A6 |
| Rank-one and rank-two contraction identities | Proved in ES-A7--ES-A8 |
| Sharper global amplitude bound | Proved with repaired constant in ES-A9 |
| Bounded-carry localization | Proved in ES-A10 |
| Carry singleton-lift and finite-language claims | Open |
| Two-front closure architecture | Strategic only |

## 5. Next Audit Step

The frozen exact scan is complete and reconciled with this claim matrix.
CTF-R15--CTF-R15c record the proved statements, and CTF-E18 records the
program-shaping finite findings. The surviving theory problem is the
nonvacuous slack-one/rank-one frontier, followed by slack two/rank two; the
received zero-slack branch is empty on the canonical clock.
