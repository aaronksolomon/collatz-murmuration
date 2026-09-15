# Cofactor Separation, Family Rejection And Distributed Support

Date: 2026-09-11. Status: verified analytic results and explicit open boundaries.

This file follows the [results-file standard](../../../../results-file-standard.md),
including stable labels, explicit status and scope, derivations, and reusable
named subresults. The numbered proofs are the proof record. See the
[claim and symbol audit](../audits/TRA-phase-rejection-audit.md) and
[work Entry 30](../work/tractable-row-atlas-work-02.md#entry-30-cofactor-rejection-and-zero-coverage).
The preceding [TRA-S98–S104](tra-phase-minimal-results.md) are unchanged.

## Common Result Context

```math
\begin{gathered}
n=u+z,\quad (u,z)\in\mathbb Z_{>0}^2,\quad0<z<u,\quad
\gcd(u,z)=1,\quad D=2^n-3^u>1,\\
U_t=\lfloor tz/u\rfloor,\quad m_t=\lfloor tn/u\rfloor,\quad
 a_t=U_{t+1}-U_t,\\
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\\
g_t(L)=a_t+L_t-L_{t+1},\quad j_t(L)=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\\
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\quad
m_{\mathrm{mech}}=m_{\mathrm{mech}}(n,u)=\rho(w(0))/D,\quad H=\operatorname{ht}(L),\\
q=\operatorname{Cof}_D(w(L))=D/\gcd(D,\rho(w(L))),\quad
\operatorname{EndRes}_D(L)=[\rho(w(L))]_D,\quad
\mathcal Z_{u,z}=\{L:\operatorname{EndRes}_D(L)=0\},\\
\operatorname{MinPhase}_a=\{L:\operatorname{EndRes}_D(L)=a,
\ \nexists K<L\text{ with }\operatorname{EndRes}_D(K)=a\}.
\tag{TRA-PR.1}
\end{gathered}
```

Here $q$ is a local abbreviation for the full target cofactor, not the
noncoprime sheet cofactor. All bridges in sets below belong to
$\mathcal L_{u,z}$. Extend $a,L,g$ cyclically and $m_{t+u}=m_t+n$.
Physical indices are modulo $n$; odd indices are modulo $u$.
$K<L$ denotes strict coordinatewise descent. Put

```math
\begin{gathered}
x_L=\rho(w(L))/D,\quad X_0^{\mathrm{ph}}(L)=x_L,\quad
X_{j+1}^{\mathrm{ph}}=
\begin{cases}X_j^{\mathrm{ph}}/2,&w_j=0,\\
(3X_j^{\mathrm{ph}}+1)/2,&w_j=1,\end{cases}\quad
X_t^{\mathrm{odd}}=X_{j_t(L)}^{\mathrm{ph}},\\
p_w^{\mathrm{cyc}}(\ell)=|\{(w_j,\ldots,w_{j+\ell-1}):j\bmod n\}|,\\
\operatorname{supp}(L)=\{t:0\le t<u,\ L_t>0\},\quad
\sigma(L)=|\operatorname{supp}(L)|,\\
I(L)=\{[zt]_u+(h-1)u:1\le t<u,\ 1\le h\le L_t\},\quad
b_{\min}(I)=|I\cap\{1,\ldots,z-1\}|.
\tag{TRA-PR.2}
\end{gathered}
```

The states are positive rational fixed profiles of the prescribed word;
no minimum-state assumption is imposed on its canonical root.

**Imported proved.** Delta 03 `SP14D3.7a`–`.7b` supplies

```math
\begin{gathered}
(\mathsf A_Lf)_t=2^{1+g_t(L)}f_{t+1}-3f_t,\quad
X^{\mathrm{odd}}(L)=\mathsf A_L^{-1}\mathbf1,\\
(\mathsf A_0^{-1}f)_t
=\frac1D\sum_{k=0}^{u-1}2^{m_{t+k}-m_t}3^{u-1-k}f_{t+k},\quad
X^{\mathrm{odd}}(L)=\operatorname{diag}(2^L)\mathsf A_0^{-1}2^{-L}.
\tag{TRA-PR.3}
\end{gathered}
```

Packet 14 `MW14.19b` supplies fixed-row numerator injectivity and
$\rho(w(K))-\rho(w(L))=4S_+(I(L)\setminus I(K))$ for $K\le L$.
Its normalized endpoint has $E_D(\varnothing)=1$ and the same zero set as
$\rho(w(L))$ (`MW14.19`–`.19a`), hence $0\notin\mathcal Z_{u,z}$.
`RWZ-R31a` / `MW14.45` gives
$p_{w(0)}^{\mathrm{cyc}}(s)=s+1$ for $1\le s<n$.
The root ceiling $m_{\mathrm{mech}}<2^{75}$ on the displayed row is
`MW14.XRS30.3`. S100 supplies the uniform effective polynomial bound.

## TRA-S105 — Cofactor–Factor Multiplicity

**Bound Result.** **Status: Proved.** Every legal bridge satisfies

```math
\begin{gathered}
m_{\mathrm{mech}}\le X_t^{\mathrm{odd}}(0)<2m_{\mathrm{mech}},\quad
X_t^{\mathrm{odd}}(L)<2^{L_t+1}m_{\mathrm{mech}},\\
0<X_j^{\mathrm{ph}}(L)<\operatorname{StateCeil}_H,qquad
\operatorname{StateCeil}_H:=3\cdot2^Hm_{\mathrm{mech}}+\tfrac12.
\tag{TRA-S105.1}
\end{gathered}
```

For integers $\ell\ge1$, $M\ge2$, if one length-$\ell$ cyclic factor occurs
at $M$ distinct physical starts, then

```math
\begin{gathered}
\operatorname{Cof}_D(w(L))\operatorname{StateCeil}_H>(M-1)2^\ell,\\
p_{w(L)}^{\mathrm{cyc}}(\ell)<n
\Longrightarrow\operatorname{Cof}_D(w(L))>2^\ell/\operatorname{StateCeil}_H,\\
L\in\mathcal Z_{u,z},\quad2^\ell\ge\operatorname{StateCeil}_H
\Longrightarrow p_{w(L)}^{\mathrm{cyc}}(\ell)=n.
\tag{TRA-S105.2}
\end{gathered}
```

**Proof.**

1. Each $m_{t+k}-m_t$ is either $m_k$ or $\lceil kn/u\rceil$. Comparing
   the positive sum in (PR.3) with phase zero gives the mechanical bounds;
   the upper bound is strict since the $k=0$ term is unchanged. Positivity
   and $2^{-L}\le\mathbf1$ give the general odd-state bound. An odd
   departure is followed by $(3X_t^{\mathrm{odd}}+1)/2$; following zero
   steps decrease it. This also bounds the odd states themselves by
   $\operatorname{StateCeil}_H$.
2. For the numerator $\rho_j$ of the word rooted at physical $j$,
   $2\rho_{j+1}=3^{w_j}\rho_j+w_jD$. Since $\gcd(D,6)=1$, the gcd
   with $D$ is invariant under rotation. Thus all
   $X^{\mathrm{clr}}_j:=qX_j^{\mathrm{ph}}$ are positive integers with the same denominator
   normalization. Their recurrence is $2X^{\mathrm{clr}}_{j+1}=3^{w_j}X^{\mathrm{clr}}_j+w_jq$.
   Since $q$ is odd, this forces $X^{\mathrm{clr}}_j\equiv w_j\pmod2$, so it is the
   deterministic parity map $X^{\mathrm{clr}}\mapsto X^{\mathrm{clr}}/2$ or $(3X^{\mathrm{clr}}+q)/2$.
3. A repeated scaled state would give a shorter period dividing $n$ and
   repeat its parity word. The number of repetitions would divide both
   $n$ and $u$, contradicting coprimality. Thus the $n$ states are distinct.
4. Equal factors of weight $v$ at starts $i,j$ give
   $2^\ell(X^{\mathrm{clr}}_{i+\ell}-X^{\mathrm{clr}}_{j+\ell})=3^v(X^{\mathrm{clr}}_i-X^{\mathrm{clr}}_j)$.
   The starting states therefore lie in one residue class modulo $2^\ell$.
   Their span is at least $(M-1)2^\ell$ and strictly below
   $q\operatorname{StateCeil}_H$. The remaining implications follow.

**Discussion.** This is a quantitative consequence of the existing full
cofactor. It is neither a second additive obstruction nor a restriction to
prime determinants. Backward-block separation already appears in RWZ-R2;
here the separation is forward dyadic and uses a rational height envelope.

## TRA-S106 — Uniform Cube Rejection

**Bound Result.** **Status: Proved.** For $0\le c\le z-2$ define
$\tau_c=\lceil(c+1)u/z\rceil$, $b_c=\tau_c+c$, and let
$\operatorname{Cube}_c$ consist of

```math
L_t=\begin{cases}0,&t<\tau_c,\\1+k_t,&\tau_c\le t<u,\end{cases}
\quad L_u=0,\qquad
k_t\in\{0,1\}\ (t>\tau_c,\ a_{t-1}=1),\quad k_t=0\text{ otherwise}.
\tag{TRA-S106.1}
```

The associated S98 downset is
$\operatorname{PrefDown}_c=\{L:L_t=0\ (0\le t<\tau_c)\}$.
For $\ell\ge1$, $\ell+2<n$,

```math
\begin{gathered}
L\in\operatorname{Cube}_c\Longrightarrow
p_{w(L)}^{\mathrm{cyc}}(\ell)\le\operatorname{CubeFac}(\ell),\quad
\operatorname{CubeFac}(\ell):=(\ell+3)2^{\lceil(\ell+2)z/n\rceil}+2\ell,\\
2^\ell\ge12m_{\mathrm{mech}}+\tfrac12,\quad
\operatorname{CubeFac}(\ell)<n
\Longrightarrow \operatorname{Cube}_c\cap\mathcal Z_{u,z}=\varnothing.
\tag{TRA-S106.2}
\end{gathered}
```

On the strict-record row,

```math
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\\
c=27,\quad\tau_c=48,\quad b_c=75,\quad\ell=79,\\
\lceil81z/n\rceil\le30,\quad
\operatorname{CubeFac}(79)\le82\cdot2^{30}+158=88046829726<n,\\
\operatorname{Cube}_{27}\cap\mathcal Z_{u,z}=\varnothing,\qquad
|\operatorname{Cube}_{27}|=2^{80448749276}.
\tag{TRA-S106.3}
\end{gathered}
```

All these members are also fully phase-minimal by S98/S102.

**Proof.**

1. For the selector identically zero, deleting the zero at mechanical
   physical position $b_c$ shifts all later ones left by one and adds a
   terminal zero. Exactly,
   $w(L)=w(0)[0:b_c]w(0)[b_c+1:n]0$.
   A selected $k_t=1$ shifts that one one further position left, performing
   an $01\to10$ swap within the shifted mechanical segment. Its preceding
   gap is one because $a_{t-1}=1$. The eligible pairs are disjoint: even
   consecutive rise sites place their pairs two physical positions apart.
2. Exclude windows crossing the interior splice and windows containing the
   extra terminal zero. At most $\ell-1+\ell\le2\ell$ starts are excluded.
   Every other window is a mechanical window, possibly altered by the
   selected swaps. Extend its mechanical preimage by one bit on each side;
   this contains every pair that can affect it. A length-$(\ell+2)$
   mechanical factor has at most $\lceil(\ell+2)z/n\rceil$ zeros by balance,
   hence no more eligible $01$ pairs. There are at most $\ell+3$ extended
   mechanical factors. Allowing all subsets of their pairs only overcounts,
   including unchanged prefix windows and pairs disabled near the splices.
   This proves the factor bound.
3. Height is at most two, so S105 gives the rejection implication. On the
   displayed row, $12m_{\mathrm{mech}}+1/2<2^{79}$ and $27z<10n$ imply
   the exact inequalities in (S106.3). S102 supplies the cube cardinality
   and full phase-minimality; no member enumeration or root decoding occurs.

**Bound Result.** For a sequence of rows with $n\to\infty$, fixed $A\ge0$,
$z/n\to\operatorname{ZeroFrac}_\infty>0$, and $m_{\mathrm{mech}}\le n^A$,

```math
A\operatorname{ZeroFrac}_\infty<1\Longrightarrow
\operatorname{Cube}_c\cap\mathcal Z_{u,z}=\varnothing
\quad\text{eventually, uniformly over allowed }c.
\tag{TRA-S106.4}
```

**Proof.** Choose $\ell=\max(1,\lceil\log_2(12m_{\mathrm{mech}}+1/2)\rceil)$.
Then $\ell=O(1+\log n)$, $\ell+2<n$ eventually, and the first term in
$\operatorname{CubeFac}(\ell)$ is at most
$O((1+\log n)n^{A z/n})=o(n)$ under the strict exponent condition.
The exceptional $2\ell$ term is also $o(n)$. Apply (S106.2).
For near-critical rows, $\operatorname{ZeroFrac}_\infty=(\lambda_3-1)/\lambda_3$, so the
criterion is $A<\lambda_3/(\lambda_3-1)$.

**Discussion.** The row-family exponent hypothesis is not supplied by the
unspecified effective exponent in S100. The factor bound applies to the
isolated-swap cube, not to every height-two legal bridge. The rejection
itself does not require the S98 minimality certificate.

## TRA-S107 — Odd-Run Cofactor Bound

**Bound Result.** **Status: Proved.** If $w(L)$ has $r\ge1$ consecutive ones
starting at physical $j_t(L)$, then

```math
\operatorname{Cof}_D(w(L))>
\frac{2^r}{2^{L_t+1}m_{\mathrm{mech}}+1}.
\tag{TRA-S107.1}
```

For $L^{\mathrm{cap},c}_t=(U_t-c)_+$ ($t<u$),
$L^{\mathrm{cap},c}_u=0$, $0\le c\le z-2$,

```math
\begin{gathered}
\operatorname{Cof}_D(w(L^{\mathrm{cap},c}))>
\frac{2^{u-\tau_c}}{4m_{\mathrm{mech}}+1},\\
2^{u-\tau_c}\ge4m_{\mathrm{mech}}+1
\Longrightarrow L^{\mathrm{cap},c}\notin\mathcal Z_{u,z}.
\tag{TRA-S107.2}
\end{gathered}
```

With S100's logarithmic choice of $c$, this cofactor exceeds
$2^{u-O(\log u)}$ on every sufficiently large row in the common context.
The displayed-row cap with $c=27$ is rejected without the defect-floor import.

**Proof.** In the scaled orbit of S105, iteration of an odd run gives
$2^r(X^{\mathrm{clr}}_{j+r}+q)=3^r(X^{\mathrm{clr}}_j+q)$. Hence $2^r\mid X^{\mathrm{clr}}_j+q$, and positivity implies
$2^r\le X^{\mathrm{clr}}_j+q=q(X_t^{\mathrm{odd}}+1)<q(2^{L_t+1}m_{\mathrm{mech}}+1)$.
The cap has $u-\tau_c$ consecutive ones starting at height one. S100 then
gives the asymptotic bound. On the displayed row,
$4m_{\mathrm{mech}}+1<2^{78}<2^{u-48}$.

**Discussion.** The odd-run identity is the cofactor-scaled version of the
standard identity in AOP-R13; the height-sensitive denominator consequence
and its cap specialization are the present conclusions.

## TRA-S108 — Constant-Height Run Restriction

**Bound Result.** **Status: Proved.** A run here consists of $G\le u$
consecutive distinct cyclic odd indices, all with height $h\ge0$.
For every integer $k\ge1$,

```math
G\ge2k+2\Longrightarrow
\operatorname{Cof}_D(w(L))\,2^{h+1}m_{\mathrm{mech}}>2^{m_k}.
\tag{TRA-S108.1}
```

In particular, set

```math
k_h=\min\{k\ge1:2^{m_k}>2^{h+1}m_{\mathrm{mech}}\}.
\qquad
L\in\mathcal Z_{u,z}\Longrightarrow G\le2k_h+1.
\tag{TRA-S108.2}
```

Any admissible upper bound $k\ge k_h$ can replace $k_h$ in this conclusion.

**Proof.** Internal gaps of the run equal the mechanical $a_t$.
The length-$k$ factors of $a$ number at most $k+1$: the intercept in
$\mathbb R/\mathbb Z$ is partitioned by at most $k$ nonzero thresholds,
with the circular cut adding at most one interval. The $G$ vertices give
$G-k\ge k+2$ distinct starts whose entire $k$-gap blocks remain internal.
Two gap words coincide. Their physical block length is at least
$m_k=\lfloor kn/u\rfloor$; S105's transfer congruence makes their distinct
scaled starting states congruent modulo $2^{m_k}$. Both are positive and
less than $q2^{h+1}m_{\mathrm{mech}}$. This proves (S108.1), then (S108.2).
The premise forces $k<u$, so the pigeonhole argument never counts repeated
starts on multiple laps. The all-zero bridge is already excluded from the
zero fiber by the normalized endpoint import in the common context.

## TRA-S109 — Zero-Complete Distributed-Support Domain

**Bound Result.** **Status: Proved.** Let $k_0$ be as in S108, and let
$c_{\mathrm{supp}}(L)$ count cyclic components of the nonempty support.
Every zero satisfies

```math
\begin{gathered}
u-\sigma(L)\le(2k_0+1)c_{\mathrm{supp}}(L),\\
\sigma(L)\ge\left\lceil\frac{u}{2k_0+2}\right\rceil,\qquad
b_{\min}(I(L))\ge\left\lceil\frac{\sigma(L)}2\right\rceil,\\
\mathcal Z_{u,z}\subseteq\operatorname{GapAdm}_{k_0}:=
\{L\ne0:\text{every cyclic zero-height run has length at most }2k_0+1\}.
\tag{TRA-S109.1}
\end{gathered}
```

For the displayed row, $k_0\le48$ and

```math
\begin{gathered}
\text{every zero-height run has length at most }97,\\
\sigma(L)\ge1403347402,\qquad b_{\min}(I(L))\ge701673701,\\
r=\min\operatorname{supp}(L),\ s=\max\operatorname{supp}(L)
\Longrightarrow r+(u-1-s)\le97,\quad s-r+1\ge u-97.
\tag{TRA-S109.2}
\end{gathered}
```

For the principal downsets of S98,

```math
\begin{gathered}
\tau_c\ge2k_0+2\Longrightarrow
\operatorname{PrefDown}_c\cap\mathcal Z_{u,z}=\varnothing,\\
\text{displayed row:}\quad
L_0=\cdots=L_{97}=0\Longrightarrow L\notin\mathcal Z_{u,z},\\
L\in\operatorname{PrefDown}_{27}\cap\mathcal Z_{u,z}
\Longrightarrow48\le\min\operatorname{supp}(L)\le97.
\tag{TRA-S109.3}
\end{gathered}
```

Uniformly as $u\to\infty$ in the common context,

```math
L\in\mathcal Z_{u,z}\Longrightarrow
\sigma(L)=\Omega(u/\log u),\qquad b_{\min}(I(L))=\Omega(u/\log u).
\tag{TRA-S109.4}
```

**Proof.**

1. A zero has nonempty support and $L_0=0$, so its support and complement
   have the same positive number of cyclic components. S108 at height zero
   bounds each complement component. Since $c_{\mathrm{supp}}\le\sigma$,
   $u\le(2k_0+2)\sigma$.
2. The bottom inequality is the existing SDP-R18l.8; directly, bottom cells
   occur at supported rise sites $a_{t-1}=1$. Positive $D$ forces $z/u>1/2$,
   so $a$ has no consecutive zeros. If $L_t>0$ and $a_{t-1}=0$, legality
   gives $L_{t-1}>0$ and $a_{t-2}=1$. Taking the predecessor injects
   nonbottom support sites into bottom sites. This inequality holds for all
   legal bridges, independently of the zero assumption.
3. On the displayed row $m_{48}=76$ and $2m_{\mathrm{mech}}<2^{76}$,
   proving $k_0\le48$, not an assertion of equality. Thus
   $\lceil u/98\rceil=1403347402$ and its half-ceiling is $701673701$.
   The complement run through the canonical cut has length $r+u-1-s$.
4. A downset forcing an initial zero run longer than the allowed maximum
   has no zero. This gives (S109.3). Finally S100 implies
   $k_0=O(\log u)$; substitute in (S109.1).

**Discussion.** These conditions cover every hypothetical zero, not merely
minimal zeros. They do not place those zeros in a mechanical-prefix downset
or the isolated-swap cube. The all-phase geometric counterfamilies remain
consistent with these zero-specific statements.

## TRA-S110 — Tail-Anchored Minima Outside The Head Downset

**Bound Result.** **Status: Proved.** For an integer $k_{\mathrm{tail}}\ge1$
with $u-k_{\mathrm{tail}}>3$ and $3^{k_{\mathrm{tail}}}>m_{\mathrm{mech}}$, set

```math
\operatorname{TailDown}_{k_{\mathrm{tail}}}
=\{L:L_t=0\ (u-k_{\mathrm{tail}}\le t<u)\}.
\tag{TRA-S110.1}
```

The full raw phase is injective on this downset and every member is fully
phase-minimal. It contains the height-two family

```math
L_t=\begin{cases}1+k_t,&2\le t<u-k_{\mathrm{tail}},\\0,&\text{otherwise},\end{cases}
\quad L_u=0,\qquad
k_2=0,\quad k_t\in\{0,1\}\ (2<t<u-k_{\mathrm{tail}},\ a_{t-1}=1),
\quad k_t=0\text{ otherwise}.
\tag{TRA-S110.2}
```

Its first support index is $2$, support size $u-k_{\mathrm{tail}}-2$,
bottom count $U_{u-k_{\mathrm{tail}}-1}$, and its unique cyclic zero-height
run has length $k_{\mathrm{tail}}+2$. On the displayed row,

```math
\begin{gathered}
k_{\mathrm{tail}}=48,\quad3^{48}>2^{76}>m_{\mathrm{mech}},\\
\text{every member of (S110.2) is fully phase-minimal, has height at most two,}\\
\text{has zero-height run length }50<97,\quad
L\notin\operatorname{PrefDown}_{27}.
\tag{TRA-S110.3}
\end{gathered}
```

**Proof.** The last $k_{\mathrm{tail}}$ one positions are mechanical and
fixed; every other numerator term is divisible by $3^{k_{\mathrm{tail}}}$.
Equal raw phases therefore give a difference divisible by
$3^{k_{\mathrm{tail}}}D$, but positivity bounds its magnitude strictly
below that number. Injectivity of integer numerators forces equality.
Downward closure gives full minimality. Since $U_1=0$, $U_2=1$, and
$a_1=1$, the family rises legally at $2$; every optional extra unit rises
only at an allowed edge, and the terminal drop is legal. The support and
bottom counts follow directly. The displayed inequalities then prove the
stated nonimplication.

**Discussion.** This refutes generic head coverage even after adding
height at most two and the displayed 97-site necessary zero-run bound.
It does not construct a zero outside the head downset. No assertion is
made that these controls satisfy every other zero-necessary condition.

## TRA-S111 — Persistent Extra Height Outside The Cube

**Status: Proved.** Suppose $0\le c\le z-2$, $2^{b_c}>m_{\mathrm{mech}}$,
and $\tau_c<t\le u-3$ with $a_{t-1}=1$, $a_t=0$.
In the height-one tail on $[\tau_c,u-1]$, replace heights $t,t+1$ by two.
The resulting bridge satisfies

```math
\begin{gathered}
L\in\operatorname{PrefDown}_c\setminus\operatorname{Cube}_c,\quad
\operatorname{ht}(L)=2,\quad\operatorname{supp}(L)=[\tau_c,u-1],\\
L\in\operatorname{MinPhase}_{\operatorname{EndRes}_D(L)}.
\tag{TRA-S111.1}
\end{gathered}
```

On the displayed row with $c=27$, $t=50$ is admissible.

**Proof.** The local pattern $1,2,2,1$ rises at an allowed edge and is flat
across the mechanical zero edge. It is legal and vanishes before $\tau_c$,
hence belongs to the S98 downset and is fully minimal. At $t+1$ it violates
the cube's isolated-extra-height condition. For the explicit specialization,
$(U_{49},U_{50},U_{51})=(28,29,29)$ and $50>48$.

**Discussion.** Minimality, exact support and height at most two do not
force isolated swaps. S106's factor estimate has not been proved for this
larger class; this example alone is not a numerical violation of that estimate.

## TRA-S112 — Temporal Localization Of Neutral Zero Removals

**Bound Result.** **Status: Proved corollary of the existing neutral-filter
edge divisors, with the root-window specialization below.** For
$K<L$ in $\mathcal Z_{u,z}$, put
$r=\min\{t:K_t<L_t\}$, $s=\max\{t:K_t<L_t\}$ and
$\Delta x=x_K-x_L$. Then

```math
\begin{gathered}
\Delta x=\frac1D\sum_{t=r}^{s}2^{j_t(L)}3^{u-1-t}(2^{L_t-K_t}-1)>0,\\
\nu_2(\Delta x)=j_r(L),\quad3^{u-1-s}\mid\Delta x,\quad
2^{j_r(L)}3^{u-1-s}\le\Delta x.
\tag{TRA-S112.1}
\end{gathered}
```

If additionally $x_K,x_L\ge B>0$ and
$\operatorname{RootWidth}:=\lfloor m_{\mathrm{mech}}\rfloor-B$, then
existence of this pair forces $\operatorname{RootWidth}>0$ and

```math
\begin{gathered}
\Delta x\le\operatorname{RootWidth},\quad
r\le\lfloor\log_2\operatorname{RootWidth}\rfloor,\quad
s\ge u-1-\lfloor\log_3\operatorname{RootWidth}\rfloor,\\
s-r+1\ge u-\lfloor\log_2\operatorname{RootWidth}\rfloor
-\lfloor\log_3\operatorname{RootWidth}\rfloor.
\tag{TRA-S112.2}
\end{gathered}
```

On the displayed row, under the retained $B=2^{71}$ cycle window,

```math
j_r(L)\le74,\qquad s\ge u-48,\qquad s-r+1\ge u-121.
\tag{TRA-S112.3}
```

**Proof.** Nonzero terms have an odd factor $2^{L_t-K_t}-1$.
Strict increase of physical one positions makes the first nonzero term
uniquely smallest in dyadic valuation. Every term contains $3^{u-1-s}$.
Since $\gcd(D,6)=1$, dividing by $D$ preserves the exact dyadic valuation
and ternary divisor. This is precisely RWZ-R6.2–.4 in temporal coordinates:
for $F=I(L)\setminus I(K)$, $\Delta x=4S_+(F)/D$,
$\operatorname{edge}_2(F)=j_r(L)$ and
$\operatorname{edge}_3(F)=u-1-s$. RWZ-R29b already applies the mechanical
root ceiling to this edge product. Here the stated lower root window gives
$\Delta x\le\operatorname{RootWidth}$. Use $j_r(L)\ge r$ for the span bound.
Finally $\operatorname{RootWidth}<2^{75}<3^{48}$ gives (S112.3).

**Discussion.** The span is measured in the fixed canonical temporal cut.
The bound rules out removals confined to a short ordinary head, tail or
interval in that cut. It does not rule out a short cyclic interval crossing
the cut, or separated small pieces. It bounds neither removed cardinality
nor component count and proves no neutral-removal existence.

## Exact Open Boundary

For any allowed $c$ with $2^{b_c}>m_{\mathrm{mech}}$, the following statements
are not proved here:

```math
\operatorname{MinPhase}_0\subseteq\operatorname{PrefDown}_c,
\qquad
\operatorname{PrefDown}_c\cap\mathcal Z_{u,z}=\varnothing.
\tag{TRA-PR.OPEN}
```

The first is equivalent to every zero outside that downset having a
contained zero descendant inside it, by finite descent and downward closure.
S106–S107 reject the stated cube and cap; S109 rejects sufficiently deep
prefixes. None of these supplies either displayed open statement in general.

## Source Map

S105 uses the established numerator, rotation and positive gauge identities.
S106 uses mechanical balance and RWZ-R31a's factor count; S107 extends the
standard AOP-R13 odd-run identity to the target cofactor. S108 uses the
mechanical gap-factor count also used by RWZ-R3, with the present rational
state envelope rather than that result's extra minimum-root hypotheses.
S109 imports SDP-R18l.8 and S100. S110 is the ternary suffix counterpart
of S98; S111 is an explicit legal omission from S106. S112 is attributed
as a temporal/window corollary of RWZ-R6 and RWZ-R29b.

Source texts: [Packet 14](../../../state-packets/current/ia-state-packet-14.md),
[Delta 03](../../../state-packets/current/ia-state-delta-14-03.md),
[RWZ results](../../../direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md),
[SDP results](../../../descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md),
[AOP results](../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md).
No new external import or numerical search is used.
