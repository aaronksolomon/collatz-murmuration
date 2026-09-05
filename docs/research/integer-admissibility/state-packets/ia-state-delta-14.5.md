# Integer Admissibility — Theory Delta Through IA 14.5

Date: 2026-09-02

Status: compact theory-only supplement to State Packet 14; not a standalone
state packet or external handoff

Baseline: [`IA State Packet 14`](./ia-state-packet-14.md), retained unchanged

## 1. Exact Intake Boundary

This delta selectively retains the reusable theorem layer established after
Packet 14:

```math
\boxed{
\mathrm{EIS\!-\!R35},\qquad
\left.\mathrm{EIS\!-\!R36}\right|_{\mathrm{nonimplication}},\qquad
\mathrm{XRS\!-\!R33}\text{--}\mathrm{XRS\!-\!R34}.}
\tag{D14.5.1}
```

All notation and common hypotheses are those of Packet 14. In particular,

```math
0<z<u,\qquad n=u+z,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{D14.5.2}
```

No direction, computation plan, probe outcome, priority, or unpromoted claim
is included.

## 2. Endpoint Fibers And Absolute-Phase Firewalls

### 2.1 Coherent wraps (`EIS-R35a`)

Let $E_D:\mathcal J_{u,z}\to\mathbb Z/D\mathbb Z$ be the canonical endpoint
map and let $S_+(F)$ be the positive cell mass of a skew filter. For legal
ideals $J\subsetneq I$, put $F:=I\setminus J$. Then

```math
\boxed{
E_D(I)=E_D(J)
\iff D\mid S_+(F)
\iff S_+(F)=mD
\text{ for a unique }m\in\mathbb Z_{>0}.}
\tag{D14.5.3}
```

Hence every endpoint fiber is an antichain exactly when no nonempty legal
upper-filter difference has mass divisible by $D$.

### 2.2 Translation and gauge (`EIS-R35b`--`EIS-R35d`)

Let $P$ be a finite poset, $G$ a finite abelian group, and
$f:\mathcal J(P)\to G$. Define

```math
d_f(r):=
\mathbf1_{\{\exists\,\varnothing\ne J\subsetneq I:
f(J)=f(I)=r\}},
\qquad
\operatorname{Per}(d_f):=
\{h\in G:d_f(r+h)=d_f(r)\ \forall r\in G\}.
\tag{D14.5.4}
```

For $f_c:=f+c$,

```math
\boxed{d_{f_c}(r)=d_f(r-c).}
\tag{D14.5.5}
```

If a carrier $\mathcal T$ satisfies
$\mathcal T(f_{c+h})=\mathcal T(f_c)$ for every $h$ in a subgroup $H\le G$
and determines $d_{f_c}(0)$ for every $c$, then

```math
\boxed{H\le\operatorname{Per}(d_f).}
\tag{D14.5.6}
```

Conversely, $c+\operatorname{Per}(d_f)$ determines $d_{f_c}(0)$; thus
$G/\operatorname{Per}(d_f)$ is the coarsest group-quotient phase label with
this property. Writing $\Delta_f:=\{r:d_f(r)=1\}$,

```math
\boxed{
\gcd(|\Delta_f|,|G|)=1
\Longrightarrow
\operatorname{Per}(d_f)=\{0\}.}
\tag{D14.5.7}
```

Under (D14.5.7), every homomorphic phase carrier sufficient for zero descent
on all translates is injective.

For a connected finite graph with oriented edge set $\mathcal E$, the labeled
difference field

```math
\operatorname{EdgeDiff}(f)
:=(f(v)-f(u))_{(u,v)\in\mathcal E}
\tag{D14.5.8}
```

determines $f$ up to one additive constant. The Hasse graph of
$\mathcal J_{u,z}$ is connected and $E_D(\varnothing)=1$, so its complete
labeled cover-difference field plus this anchor reconstructs $E_D$ exactly.
Thus unanchored differences lose precisely the global additive phase; the
complete anchored field is reconstructive.

### 2.3 Zero control and occupancy (`EIS-R35e`--`EIS-R35f`)

For a finite ideal lattice, put

```math
\operatorname{Hit}_f(0):=\#\{I:f(I)=0\},\qquad
\operatorname{NDesc}_f(0):=d_f(0).
\tag{D14.5.10}
```

Then

```math
\operatorname{NDesc}_f(0)=1
\Longrightarrow
\operatorname{Hit}_f(0)\ge2,
\tag{D14.5.11}
```

and the exact well-founded descent criterion is

```math
\boxed{
\operatorname{Hit}_f(0)=0
\iff
\forall I,\quad
f(I)=0\Longrightarrow\exists J\subsetneq I:\ f(J)=0.}
\tag{D14.5.12}
```

Consequently, neutral-descent exclusion implies zero-fiber exclusion only
with the additional bridge

```math
\operatorname{Hit}_f(0)>0
\Longrightarrow
\operatorname{NDesc}_f(0)=1.
\tag{D14.5.13}
```

For a finite nonempty set $A$ and $f:A\to G$, define

```math
\operatorname{Occ}_f(r):=\mathbf1_{\{r\in f(A)\}},\qquad
\operatorname{Per}(\operatorname{Occ}_f)
:=\{h:\operatorname{Occ}_f(r+h)=\operatorname{Occ}_f(r)\ \forall r\}.
\tag{D14.5.14}
```

The analogues of (D14.5.5)--(D14.5.7) hold for occupancy. In particular,

```math
\boxed{
\gcd(|f(A)|,|G|)=1
\Longrightarrow
\operatorname{Per}(\operatorname{Occ}_f)=\{0\},}
\tag{D14.5.15}
```

and every homomorphic phase carrier sufficient for zero occupancy on all
translates is injective.

### 2.4 Multiplicity Does Not Force Comparability (`EIS-R36`)

The exact finite certificate is retained only for the structural
nonimplication it proves:

```math
\boxed{
\exists\text{ a positive coprime row}:\quad
\left[\exists A\ne B:\ E_D(A)=E_D(B)\right]
\ \land\
\left[\forall J\subsetneq I:\ E_D(J)\ne E_D(I)\right].}
\tag{D14.5.17}
```

Thus endpoint multiplicity alone does not supply coherent positive mass,
neutral descent, or a comparable zero pair. The finite onset values and row
census are not retained.

## 3. Boundary-Lift And Slack Laws (`XRS-R33`--`XRS-R34`)

The `SG-0P`-audited identities are promoted as the following two results.

Let a completion carrier $C$ fix a length-$b$ prefix $P$ with $r$ one-bits
and a length-$N$ suffix $V$ containing the final $c$ one-bits. Let
$M:=2^b3^c$, $a\in[0,D)$, and $T:=a+xD$. The target-parametrized CRT state is

```math
\operatorname{PrefState}_b(P;a)
:=[3^{-u}a-3^{-r}\rho(P)]_{2^b},
\qquad
\operatorname{SufState}_c(V;a)
:=[-2^{-n}a+2^{-N}\rho(V)]_{3^c},
\tag{D14.5.23}
```

```math
x\equiv\operatorname{PrefState}_b(P;a)\pmod{2^b},
\qquad
x\equiv\operatorname{SufState}_c(V;a)\pmod{3^c}.
\tag{D14.5.23a}
```

For $\epsilon\in\{0,1\}$, appending $\epsilon$ to $P$ realizes the two
binary lifts, where the lift operators use the same expressions as
(D14.5.23) reduced modulo $2^{b+1}$ and $3^{c+1}$, respectively:

```math
\boxed{
\operatorname{PrefState}_{b+1}(P\epsilon;a)
\equiv
\operatorname{PrefLift}_{b+1}(P;a)+\epsilon2^b
\pmod{2^{b+1}}.}
\tag{D14.5.24}
```

Every suffix child containing the final $c+1$ one-bits has the form
$V'=1\,0^gV$. Its state satisfies

```math
\boxed{
\operatorname{SufState}_{c+1}(V';a)
\equiv
\operatorname{SufLift}_{c+1}(V;a)
+3^c2^{-(N+g+1)}
\pmod{3^{c+1}}.}
\tag{D14.5.25}
```

The coefficient of $3^c$ is $1$ or $2$ modulo $3$; the zero ternary lift is
absent, and an occupied lift fixes the parity of $g$.

Let $\rho^-(C)$ and $\rho^+(C)$ be the endpoint numerators of the
coordinatewise extremal completions. Then

```math
L_M(C;x,a):=\frac{T-\rho^-(C)}M,
\qquad
H_M(C;x,a):=\frac{\rho^+(C)-T}M
\tag{D14.5.26}
```

are integers, and $x$ is envelope-hard exactly when $L_M,H_M\ge0$.

For the compatible prefix child, define

```math
C_0:=\{L\in C:p_r(L)\ge b+1\},
\qquad
C_1:=\{L\in C:p_r(L)=b\},
\tag{D14.5.26a}
```

```math
d_0:=\frac{\rho^-(C_0)-\rho^-(C)}M,
\qquad
d_1:=\frac{\rho^+(C)-\rho^+(C_1)}M.
\tag{D14.5.27}
```

If the compatible bit is $0$ or $1$, respectively,

```math
\boxed{
(L_{2M},H_{2M})(C_0)
=\left(\frac{L_M-d_0}{2},\frac{H_M}{2}\right),
\qquad
(L_{2M},H_{2M})(C_1)
=\left(\frac{L_M}{2},\frac{H_M-d_1}{2}\right).}
\tag{D14.5.28}
```

When both bit-children are nonempty, $d_0,d_1\in\mathbb Z_{>0}$. If
$J_0=\{r,\ldots,q\}$ is the maximal forward unit-tight run in the lower
extremal one-position vector, then

```math
\boxed{
d_0=\sum_{t\in J_0}2^{p_t^-(C)-b}3^{u-1-t-c},
\qquad
d_1=\left(2^{p_r^+(C)-b}-1\right)3^{u-1-r-c}.}
\tag{D14.5.29}
```

For any state-compatible suffix child $C'$, put

```math
e_-:=\frac{\rho^-(C')-\rho^-(C)}M,
\qquad
e_+:=\frac{\rho^+(C)-\rho^+(C')}M.
\tag{D14.5.30}
```

Then $e_-,e_+\in\mathbb Z_{\ge0}$ and

```math
\boxed{
(L_{3M},H_{3M})(C')
=\left(\frac{L_M-e_-}{3},\frac{H_M-e_+}{3}\right).}
\tag{D14.5.31}
```

The strict prefix-width contraction

```math
\operatorname{Width}_M(C):=
\frac{\rho^+(C)-\rho^-(C)}M,
\qquad
\operatorname{Width}_{2M}(C_\epsilon)
\le\frac{\operatorname{Width}_M(C)-1}{2}
\tag{D14.5.32}
```

requires both legal bit-children to be nonempty. With one legal child the
debit may vanish; if the selected child is absent, refinement terminates
before the budget update. Suffix debits may also vanish. The laws are exact
and target-covariant; they do not by themselves yield zero selectivity,
forced proper loss, or an all-row exclusion.
