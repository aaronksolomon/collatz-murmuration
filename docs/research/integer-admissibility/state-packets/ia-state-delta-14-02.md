# State Packet 14 — Cumulative Theory Delta 02

Date: 2026-09-04

Status: current theory-only supplement to State Packet 14; not standalone,
sent, or frozen

Baseline: [IA State Packet 14](./ia-state-packet-14.md), unchanged

The 02 label is the packet-local delta sequence, independent of IA direction
epochs. This cumulative delta supersedes the historical Delta 14.5 for future
handoffs.

## 1. Common Theory Context

```math
\boxed{
\mathrm{EIS\!-R35},\
\left.\mathrm{EIS\!-R36}\right|_{\mathrm{nonimplication}},\
\mathrm{XRS\!-R33}\text{--}\mathrm{XRS\!-R43},\
\mathrm{TFT\!-R1}\text{--}\mathrm{TFT\!-R13}}
\tag{SP14D2.1}
```

Throughout,

```math
0<z<u,\qquad n=u+z,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{SP14D2.2}
```

Packet 14 defines the legal bridge set $\mathcal L_{u,z}$, gap poset
$P=P_{u,z}$, ideal lattice $J(P)$, rooted numerator $\rho$, endpoint map
$E_D$, and cell masses $s_+(g)$. Put

```math
S_+(A):=\sum_{g\in A}s_+(g),\qquad
E_D(I)=1+\kappa_DS_+(I)\pmod D,\qquad
\kappa_D\in(\mathbb Z/D\mathbb Z)^\times.
\tag{SP14D2.3}
```

## 2. Endpoint Fibers And Translation

For $J\subsetneq I$ and $F:=I\setminus J$,

```math
\boxed{
E_D(I)=E_D(J)
\iff D\mid S_+(F)
\iff S_+(F)=mD
\quad(\exists!\,m\in\mathbb Z_{>0}).}
\tag{SP14D2.4}
```

Let $Q$ be a finite poset, $G$ a finite abelian group, and
$f:J(Q)\to G$. Define

```math
\begin{aligned}
d_f(r)
&:=\mathbf1_{\{\exists\,\varnothing\ne J\subsetneq I:
f(J)=f(I)=r\}},\\
\operatorname{Occ}_f(r)
&:=\mathbf1_{\{r\in f(J(Q))\}}.
\end{aligned}
\tag{SP14D2.5}
```

For $f_c:=f+c$,

```math
\boxed{
d_{f_c}(r)=d_f(r-c),\qquad
\operatorname{Occ}_{f_c}(r)=\operatorname{Occ}_f(r-c).}
\tag{SP14D2.6}
```

If a carrier is invariant under translations from $H\le G$ and determines
the translated zero query, then

```math
\boxed{
H\le\operatorname{Per}(d_f)
\quad\text{or}\quad
H\le\operatorname{Per}(\operatorname{Occ}_f),}
\tag{SP14D2.7}
```

respectively, where $\operatorname{Per}(q):=\{h:q(r+h)=q(r)\ \forall r\}$.
Moreover,

```math
\boxed{
\begin{aligned}
\gcd(|\{r:d_f(r)=1\}|,|G|)=1
&\Longrightarrow \operatorname{Per}(d_f)=\{0\},\\
\gcd(|f(J(Q))|,|G|)=1
&\Longrightarrow \operatorname{Per}(\operatorname{Occ}_f)=\{0\}.
\end{aligned}}
\tag{SP14D2.8}
```

Under either trivial-period conclusion, every sufficient homomorphic phase
carrier on the full translation orbit is injective.

On a connected labeled graph, the oriented differences
$f(v)-f(u)$ determine $f$ up to one additive constant. Since
$E_D(\varnothing)=1$, the complete labeled Hasse-difference field determines
$E_D$ exactly.

Finally,

```math
\boxed{
\#f^{-1}(0)=0
\iff
\forall I\in J(Q),\
f(I)=0\Longrightarrow
\exists J\subsetneq I:\ f(J)=0.}
\tag{SP14D2.9}
```

There exists a positive coprime canonical row satisfying

```math
\boxed{
\exists A\ne B:\ E_D(A)=E_D(B),
\qquad
\forall J\subsetneq I:\ E_D(J)\ne E_D(I).}
\tag{SP14D2.10}
```

Thus endpoint multiplicity does not imply a comparable collision.

## 3. Boundary, Phase, And Complexity

For a rooted word $w$ of weight $u$, let $p_t(w)$ be the position of its
$(t+1)$st one, $0\le t<u$. For every nonempty boundary carrier $C$, define

```math
\begin{aligned}
p_t^-(C)&:=\min_{L\in C}p_t(w(L)),&
p_t^+(C)&:=\max_{L\in C}p_t(w(L)),\\
\rho^-(C)&:=\min_{L\in C}\rho(w(L)),&
\rho^+(C)&:=\max_{L\in C}\rho(w(L)),\\
\operatorname{Var}(C)
&:=|\{t:p_t^-(C)<p_t^+(C)\}|,&
\operatorname{RankDiam}(C)
&:=\sum_{t=0}^{u-1}(p_t^+(C)-p_t^-(C)).
\end{aligned}
\tag{SP14D2.10a}
```

### 3.1 Target-covariant boundary states (XRS-R33)

For $a\in[0,D)$, a prefix $P_b$ of length $b$ and weight $r$, and a suffix
$V_c$ of length $N$ containing the final $c$ one-bits, define

```math
\begin{aligned}
\operatorname{PrefState}_b(P_b;a)
&:=[3^{-u}a-3^{-r}\rho(P_b)]_{2^b},\\
\operatorname{SufState}_c(V_c;a)
&:=[-2^{-n}a+2^{-N}\rho(V_c)]_{3^c}.
\end{aligned}
\tag{SP14D2.11}
```

If $\rho(W)=a+xD$ has boundary data $(P_b,V_c)$, then

```math
\boxed{
x\equiv\operatorname{PrefState}_b(P_b;a)\pmod{2^b},
\qquad
x\equiv\operatorname{SufState}_c(V_c;a)\pmod{3^c}.}
\tag{SP14D2.12}
```

The two binary children realize both lifts:

```math
\boxed{
\operatorname{PrefState}_{b+1}(P_b\epsilon;a)
\equiv
\operatorname{PrefLift}_{b+1}(P_b;a)+\epsilon2^b
\pmod{2^{b+1}}.}
\tag{SP14D2.13}
```

Every suffix child $V'=1\,0^gV_c$ satisfies

```math
\boxed{
\operatorname{SufState}_{c+1}(V';a)
\equiv
\operatorname{SufLift}_{c+1}(V_c;a)
+3^c2^{-(N+g+1)}
\pmod{3^{c+1}},}
\tag{SP14D2.14}
```

so the zero ternary lift digit is absent.

### 3.2 Slack and path envelopes (XRS-R34--R36)

Let $C$ be a compatible nonempty carrier at $M=2^b3^c$,
$T=a+xD$, and

```math
L:=\frac{T-\rho^-(C)}M,\qquad
H:=\frac{\rho^+(C)-T}M,\qquad
W:=L+H.
\tag{SP14D2.15}
```

For a compatible child $C'$ at $rM$, $r\in\{2,3\}$, put

```math
e_-:=\frac{\rho^-(C')-\rho^-(C)}M,\qquad
e_+:=\frac{\rho^+(C)-\rho^+(C')}M.
```

Then $e_\pm\ge0$ and

```math
\boxed{(L',H')=\left(\frac{L-e_-}{r},\frac{H-e_+}{r}\right).}
\tag{SP14D2.16}
```

Along $C_0\supset\cdots\supset C_k$, with
$M_i=r_iM_{i-1}$ and $\operatorname{Rad}_i=M_i/M_0$, define

```math
\operatorname{LowDeb}_i
:=\sum_{\nu=1}^i\operatorname{Rad}_{\nu-1}e_\nu^-,
\qquad
\operatorname{HighDeb}_i
:=\sum_{\nu=1}^i\operatorname{Rad}_{\nu-1}e_\nu^+.
```

Then

```math
\boxed{
\operatorname{Rad}_iL_i=L_0-\operatorname{LowDeb}_i,\qquad
\operatorname{Rad}_iH_i=H_0-\operatorname{HighDeb}_i,}
\tag{SP14D2.17}
```

and the pulled-back terminal envelope is

```math
\boxed{
\operatorname{LowDeb}_k+
\operatorname{Rad}_k[0,W_k]_{\mathbb Z}.}
\tag{SP14D2.18}
```

The exact address set

```math
\operatorname{Addr}_M(C)
:=\left\{\frac{\rho(w)-\rho^-(C)}M:w\in C\right\}
```

obeys

```math
\boxed{
\operatorname{Addr}_M(C)
=\bigsqcup_{C'}
\left(e_-(C')+r\operatorname{Addr}_{rM}(C')\right).}
\tag{SP14D2.19}
```

For $\phi=\operatorname{TgtPhase}_D(C,M;a)$,

```math
\boxed{
N_{\mathrm{env}}(\phi;W)=
\begin{cases}
0,&W<\phi,\\
1+\left\lfloor\dfrac{W-\phi}{D}\right\rfloor,&W\ge\phi.
\end{cases}}
\tag{SP14D2.20}
```

Hence $W\ge D-1$ iff every target has an envelope query, whereas $W<D$
gives at most one query per target.

```math
\boxed{
\operatorname{Rad}_k>1,\ (L_k,H_k)=(L_0,H_0)
\Longrightarrow
L_0=H_0=\operatorname{LowDeb}_k=\operatorname{HighDeb}_k=0.}
\tag{SP14D2.21}
```

For $W,W'>0$,

```math
\boxed{
\theta'=\frac{\theta-\alpha}{1-\alpha-\beta},\qquad
\theta:=\frac LW,\quad
\alpha:=\frac{e_-}W,\quad
\beta:=\frac{e_+}W.}
\tag{SP14D2.22}
```

### 3.3 Full phase, cycle window, and internal edges (XRS-R37--R38)

For $Q\mid D$, $Q>1$,

```math
\boxed{
\operatorname{TgtPhase}_Q(C',rM;a)
=
\left[r^{-1}
\left(\operatorname{TgtPhase}_Q(C,M;a)-e_-\right)\right]_Q.}
\tag{SP14D2.23}
```

For every leaf $h$ of a finite legal partition tree,

```math
\boxed{
\left[
\forall h:\ W_h<D,\
\operatorname{TgtPhase}_D(C_h,M_h;a)>W_h
\right]
\Longrightarrow
a\notin E_D(C_0).}
\tag{SP14D2.24}
```

Allowing arbitrary leafwise $Q_h\mid D$, including $Q_h=D$, is equivalent
to this full-$D$ test.

Conditional on the imported verified-basin bound, a hypothetical nontrivial
positive cycle has

```math
B:=2^{71}\le x\le U:=\lfloor m_{\mathrm{mech}}(n,u)\rfloor,
```

and its target-zero queries are exactly

```math
\boxed{
\begin{aligned}
\mathcal Q_{\mathrm{cyc}}(C)
={}&
\left[
\left\lceil\frac{BD-\rho^-(C)}M\right\rceil,
\left\lfloor\frac{UD-\rho^-(C)}M\right\rfloor
\right]_{\mathbb Z}\\
&\cap[0,W]_{\mathbb Z}
\cap\left(\operatorname{TgtPhase}_D(C,M;0)+D\mathbb Z\right).
\end{aligned}}
\tag{SP14D2.25}
```

```math
\boxed{M>U-B\Longrightarrow|\mathcal Q_{\mathrm{cyc}}(C)|\le1.}
\tag{SP14D2.26}
```

An internal cover move at coordinate $t$ has
$\Delta_t=2^{p_t-1}3^{u-1-t}$ and

```math
\boxed{\Delta_t\ge MD\Longrightarrow W\ge D.}
\tag{SP14D2.27}
```

### 3.4 Two roots, determinant lifts, and exact method bounds

For $W=PV$, $|P|=j$, and $|P|_1=k$,

```math
\boxed{2^j\rho(VP)-3^k\rho(PV)=D\rho(P).}
\tag{SP14D2.28}
```

If $x_0=\rho(PV)/D$ and $x_j=\rho(VP)/D$, then

```math
\boxed{2^jx_j-3^kx_0=\rho(P).}
\tag{SP14D2.29}
```

For coprime $Q,R>1$ with $QR\mid D$, define

```math
\operatorname{PhaseLift}_{Q,R}
:=[Q^{-1}(\phi_R-\phi_Q)]_R,\qquad
\operatorname{LiftCap}_Q(W,\phi_Q)
:=\left\lfloor\frac{W-\phi_Q}{Q}\right\rfloor.
```

When $\phi_Q\le W<QR$,

```math
\boxed{
\phi_{QR}=\phi_Q+Q\operatorname{PhaseLift}_{Q,R},}
\tag{SP14D2.30}
```

and

```math
\boxed{
\phi_{QR}\le W
\iff
\operatorname{PhaseLift}_{Q,R}
\le\operatorname{LiftCap}_Q(W,\phi_Q)<R.}
\tag{SP14D2.31}
```

Exact marginal phase plus exact lift is therefore the exact joint phase.

Every nonempty boundary carrier satisfies

```math
\boxed{
\operatorname{Var}(C)
\le\operatorname{RankDiam}(C)
\le W.}
\tag{SP14D2.32}
```

There is an explicit infinite legal family $C_m$ with

```math
\boxed{
\operatorname{Width}_6(C_m)<D,\qquad
\operatorname{Var}(C_m)=m-2\to\infty,\qquad
\Delta_e<6D\ \text{for every internal edge}.}
\tag{SP14D2.33}
```

Its quotient is $x=1$.

There is also an explicit legal cube of size $2^{u-4}$ with trivial endpoint-
occupancy translation period. Any homomorphic phase quotient deciding all
translated occupancy queries satisfies

```math
\boxed{|H|\ge D.}
\tag{SP14D2.34}
```

Finally, the two-root affine block map is injective and has arbitrarily large
aligned arithmetic progressions on which neither marginal projection
contracts.

## 4. Target-Fiber Certificate Theory

### 4.1 Transcript intervals and decision value (TFT-R1--R5)

For a cell transcript $\tau=(Q_\tau^+,Q_\tau^-)$, put

```math
A_\tau:=\downarrow Q_\tau^+,\qquad
B_\tau:=P\setminus\uparrow Q_\tau^-,\qquad
F_\tau:=B_\tau\setminus A_\tau.
```

If $A_\tau\subseteq B_\tau$, then

```math
\boxed{
\mathcal B_\tau=[A_\tau,B_\tau]\cong J(F_\tau),\qquad
S_+(A_\tau)\le S_+(I)\le S_+(B_\tau)
\quad(I\in\mathcal B_\tau).}
\tag{SP14D2.35}
```

The endpoints are attained and

```math
\boxed{
|\mathcal B_\tau|=1
\iff F_\tau=\varnothing
\iff S_+(F_\tau)=0.}
\tag{SP14D2.36}
```

For

```math
t_D(a):=[\kappa_D^{-1}(a-1)]_D,
```

one has

```math
\boxed{
[S_+(A_\tau),S_+(B_\tau)]
\cap(t_D(a)+D\mathbb Z)=\varnothing
\Longrightarrow a\notin E_D(\mathcal B_\tau).}
\tag{SP14D2.37}
```

Define

```math
\boxed{
V_a(A,B)=
\begin{cases}
|[A,B]|,&\operatorname{MassMiss}_{(A,B)}(a)=1,\\
0,&A=B\ \text{and the state is not a miss},\\
\displaystyle
\max_{g\in B\setminus A}
\min\!\left\{
V_a(A\cup\downarrow g,B),
V_a(A,B\setminus\uparrow g)
\right\},&\text{otherwise}.
\end{cases}}
\tag{SP14D2.38}
```

At the root,

```math
\boxed{
\begin{aligned}
V_a=0&\iff a\in E_D(J(P)),\\
V_a=1&\iff a\notin E_D(J(P))
\ \text{and every complete miss tree has a singleton leaf},\\
V_a\ge2&\iff
\text{a complete nonreconstructive miss tree exists}.
\end{aligned}}
\tag{SP14D2.39}
```

A legal ideal has a proper mass-miss interval neighborhood iff an incident
Hasse edge is a mass miss. One ideal with no rejecting incident edge forces
$V_a=1$ for an absent target.

### 4.2 Exact excluded families (TFT-R6--R8)

Put

```math
W_{u,z}:=S_+(P),\qquad
\rho_{\mathrm{mech}}
:=\sum_{t=0}^{u-1}2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

Then

```math
\boxed{
W_{u,z}
=\frac{\rho_{\mathrm{mech}}-(3^u-2^u)}4.}
\tag{SP14D2.40}
```

The targets rejected at the root are exactly

```math
\boxed{
\mathcal H_{\mathrm{root}}(u,z)
=\{1+\kappa_Dt\pmod D:W_{u,z}<t<D\},}
\tag{SP14D2.41}
```

with

```math
\boxed{
|\mathcal H_{\mathrm{root}}|
=D-\min(D,W_{u,z}+1),\qquad
E_D^{-1}(a)=\varnothing
\quad(a\in\mathcal H_{\mathrm{root}}).}
\tag{SP14D2.42}
```

Assume $W_{u,z}<D$. For $g\in P$, define

```math
d_g:=S_+(P_{\le g}),\qquad
u_g:=S_+(P_{\ge g}),\qquad
i_g:=S_+(P_{\parallel g}).
```

One query gives hulls $[0,W_{u,z}-u_g]$ and $[d_g,W_{u,z}]$; its internal
gap has size

```math
\boxed{
\max\{0,d_g+u_g-W_{u,z}-1\}
=\max\{0,s_+(g)-i_g-1\}.}
\tag{SP14D2.43}
```

For the unique Frobenius-top cell,

```math
\boxed{
s_+(F_{u,z})=2^{u-3},\qquad
|\mathcal G_{F_{u,z}}|=\max(0,2^{u-3}-1),\qquad
q_{F_{u,z}}=1.}
\tag{SP14D2.44}
```

Thus this universal one-cell family has a singleton leaf.

### 4.3 Bounded-depth families and deficit duality (TFT-R9--R11)

Let $\mathcal M_q(A,B)$ be the mass-miss targets whose state retains at
least $q$ legal ideals. Define

```math
\begin{aligned}
\mathcal C_q^{(0)}(A,B)&:=\mathcal M_q(A,B),\\
\mathcal C_q^{(h)}(A,B)
&:=\mathcal M_q(A,B)\cup
\bigcup_{g\in B\setminus A}
\left(
\mathcal C_q^{(h-1)}(A\cup\downarrow g,B)
\cap
\mathcal C_q^{(h-1)}(A,B\setminus\uparrow g)
\right).
\end{aligned}
\tag{SP14D2.45}
```

Then

```math
\boxed{
a\in\mathcal C_q^{(h)}(A,B)
\iff
\begin{array}{l}
\text{a complete cell-query miss tree of depth }\le h\\
\text{exists with at least }q\text{ ideals at every leaf}.
\end{array}}
\tag{SP14D2.46}
```

For a root-allowed target, put

```math
r_D(a):=W_{u,z}-t_D(a).
```

Complementation gives

```math
\boxed{
a\in E_D(J(P))
\iff r_D(a)\in S_+(\mathcal U(P)),}
\tag{SP14D2.47}
```

and conjugates the complete bounded-depth game, reversing phase intervals
and preserving compatible populations.

### 4.4 Exact adversary and fixed pivots (TFT-R12--R13)

For an upper-filter state $C\subseteq G$ and retained mass
$r\in[S_+(C),S_+(G)]$, put

```math
\ell_r:=r-S_+(C),\qquad
u_r:=S_+(G)-r,
```

and, for $g\in G\setminus C$,

```math
\delta_g^+:=S_+(P_{\ge g}\setminus C),\qquad
\delta_g^-:=S_+(G\cap P_{\le g}).
```

The query rejects $r$ on both replies iff

```math
\boxed{\delta_g^+>\ell_r\quad\text{and}\quad\delta_g^->u_r.}
\tag{SP14D2.48}
```

The exact survival recurrence is

```math
\boxed{
\begin{aligned}
\mathsf A_r^{(0)}(C,G)
&:=\mathbf1_{\{r\in[S_+(C),S_+(G)]\}},\\
\mathsf A_r^{(h)}(C,G)
&:=\mathbf1_{\{r\in[S_+(C),S_+(G)]\}}
\prod_{g\in G\setminus C}
\max\!\left\{
\mathsf A_r^{(h-1)}(C\cup P_{\ge g},G),
\mathsf A_r^{(h-1)}(C,G\setminus P_{\le g})
\right\}.
\end{aligned}}
\tag{SP14D2.49}
```

For a fixed legal pivot $J$, define

```math
\begin{aligned}
M_h^+(J)
&:=\max_{\substack{X\subseteq\operatorname{Max}(J)\\|X|\le h}}
S_+(\downarrow X),\\
M_h^-(J)
&:=\max_{\substack{Y\subseteq\operatorname{Min}(P\setminus J)\\|Y|\le h}}
S_+(\uparrow Y).
\end{aligned}
```

It retains target phase $t$ through every transcript of length at most $h$
iff

```math
\boxed{
M_h^+(J)\le t,\qquad
M_h^-(J)\le W_{u,z}-t.}
\tag{SP14D2.50}
```

If $h$ covers both boundary antichains, this is equivalent to $S_+(J)=t$.

## 5. Prime-Window Scope Note

For prime $D$,

```math
\boxed{
\frac D{\gcd(D,E)}
=
\begin{cases}
1,&E\equiv0\pmod D,\\
D,&E\not\equiv0\pmod D,
\end{cases}
\qquad
q\in\operatorname{Hom}(\mathbb Z/D\mathbb Z,H)
\Longrightarrow
q=0\ \text{or}\ \ker q=\{0\}.}
\tag{SP14D2.51}
```

Hence there are no proper determinant-factor carries or nontrivial
homomorphic phase quotients. If $\mathscr F_{41}$ and $\mathscr F_{42}$ are
the scalable families of XRS-R41 and XRS-R42, then, within their proved
parameter ranges,

```math
\boxed{
(\mathscr F_{41}\cup\mathscr F_{42})
\cap
\left\{(u,z):
0<n-u\log_2 3\le z/2^{71}\right\}
=\varnothing.}
\tag{SP14D2.52}
```

**Scope.** This excludes only those two families from the cycle-facing strip;
nonlinear target-specialized states and prime-value infinitude are untreated.
