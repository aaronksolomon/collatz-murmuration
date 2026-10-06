# Mechanical-Head Rejection And The Adjacent Root Classes

Date: 2026-09-19; updated 2026-09-22. Status: verified analytic and computer-assisted head
rejection; retained conditional realization/minimality statements.

This file follows the [results-file standard](../../../../results-file-standard.md),
including stable labels, explicit status and scope, derivations and reusable
named subresults. The numbered proofs and displayed arithmetic are the proof
record. See the [audit](../audits/TRA-head-closure-audit.md) and
[work Entry 31](../work/tractable-row-atlas-work-02.md#entry-31-head-rejection-and-adjacent-roots).
The preceding [S98–S104](tra-phase-minimal-results.md) and
[S105–S112](tra-phase-rejection-results.md) retain their original scopes.

## Common Result Context

```math
\begin{gathered}
n=u+z,\quad u,z\in\mathbb Z_{>0},\quad0<z<u,\quad
\gcd(u,z)=1,\quad D=2^n-3^u>1,\\
u\ge64,\qquad \frac{19}{12}<\frac nu<\frac{65}{41},\qquad
m_{\mathrm{mech}}(n,u)<2^{75},\\
U_t=\lfloor tz/u\rfloor,\quad m_t=\lfloor tn/u\rfloor,\quad
 a_t=U_{t+1}-U_t,\\
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\\
g_t(L)=a_t+L_t-L_{t+1},\quad j_t(L)=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\\
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\quad
m_{\mathrm{mech}}(n,u)=\rho(w(0))/D,\\
\operatorname{EndRes}_D(L)=[\rho(w(L))]_D,\quad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:\operatorname{EndRes}_D(L)=0\},\quad
x_L=\rho(w(L))/D.
\tag{TRA-HC.1}
\end{gathered}
```

All sets of bridges below are subsets of $\mathcal L_{u,z}$.
$K<L$ means $K\le L$ coordinatewise and $K\ne L$.
$\operatorname{MinPhase}_0$ is the set of zeros having no proper legal zero
descendant. Physical bits are zero-indexed; temporal indices label odd
positions. The root is canonical maximum-walk, not assumed to be an orbit
minimum. On a zero, $x_L$ is a positive integer and its prescribed word is
its actual parity word. The imported numerator formula gives
$0<x_L\le m_{\mathrm{mech}}$.

Retain the S98 downsets

```math
\tau_c=\lceil(c+1)u/z\rceil,\qquad
\operatorname{PrefDown}_c=\{L:L_t=0\ (0\le t<\tau_c)\}.
\tag{TRA-HC.2}
```

The present hypotheses give $\tau_{16}=30$, $\tau_{25}=45$, $\tau_{26}=47$,
$\tau_{27}=48$; all four trim parameters are allowed since $z\ge38$.
The inclusions are
$\operatorname{PrefDown}_{27}\subsetneq\operatorname{PrefDown}_{26}
\subsetneq\operatorname{PrefDown}_{25}
\subsetneq\operatorname{PrefDown}_{16}$.

**Imported proved.** Fixed-row numerator injectivity and strict increase of
$x_K$ under $K<L$ are Packet 14 `MW14.19b`. S112 gives, for proper zero
descent and its first/last changed indices $r,s$,
$\nu_2(x_K-x_L)=j_r(L)$ and $3^{u-1-s}\mid x_K-x_L$.
The displayed-row mechanical ceiling is Packet 14 `MW14.XRS30.3`.
The optional lower bound $x_L\ge2^{71}$ is invoked only where explicitly
stated, never in the head rejection or head–tail theorems.

## TRA-S113 — Reference Head And First Legal Departure

**Bound Result.** **Status: Proved.** Set

```math
\begin{gathered}
V_{\mathrm{ref}}=1101101101011011010,\quad |V_{\mathrm{ref}}|=19,\quad
|V_{\mathrm{ref}}|_1=12,\\
D_{\mathrm{ref}}=2^{19}-3^{12}=-7153,\quad
\rho_{\mathrm{ref}}=\rho(V_{\mathrm{ref}})=1568693,\quad
x_{\mathrm{ref}}=\rho_{\mathrm{ref}}/D_{\mathrm{ref}}.
\tag{TRA-S113.1}
\end{gathered}
```

Its rational parity word is $V_{\mathrm{ref}}^\infty$, and

```math
\begin{gathered}
m_t=\lfloor19t/12\rfloor\quad(0\le t\le48),\\
(m_{45},m_{46},m_{47},m_{48})=(71,72,74,76),\\
w(0)[0:77]=V_{\mathrm{ref}}^\infty[0:77],\\
\text{first mismatch of a positive integer }x\text{ from }V_{\mathrm{ref}}^\infty
=\nu_2(7153x+\rho_{\mathrm{ref}}).
\tag{TRA-S113.2}
\end{gathered}
```

For every nonzero legal bridge, with $r=\min\operatorname{supp}(L)$,

```math
L_r=1,\quad a_{r-1}=1,\qquad
\text{first physical difference from }w(0)\text{ is }0\to1
\text{ at }m_r-1.
\tag{TRA-S113.3}
```

**Proof.**

1. For any rational $p/t$ strictly between $19/12$ and $65/41$,
   $t=41(12p-19t)+12(65t-41p)\ge53$; both bracketed integers are positive.
   Thus no integer threshold of denominator at most 48 separates $19/12$
   from $n/u$. This proves the floor identity, including multiples of 12
   where the lower endpoint is already integral. The one positions of
   $V_{\mathrm{ref}}$ are
   $0,1,3,4,6,7,9,11,12,14,15,17$; their extensions by $19$ coincide with
   these floors. All bits through position 76 therefore agree.
2. Direct affine composition gives
   $T_{V_{\mathrm{ref}}}(x)=(3^{12}x+1568693)/2^{19}$, proving (S113.1).
   The fixed point has odd denominator. Rotated fixed numerators satisfy
   $2\rho_{j+1}=3^{w_j}\rho_j+w_jD_{\mathrm{ref}}$, which forces the
   declared parity at each phase, hence gives the periodic parity word.
3. For distinct odd-denominator rationals, equal parities hold exactly
   while their difference has positive dyadic valuation. Each common
   branch multiplies that difference by $1/2$ or $3/2$, reducing its
   valuation by one. The first mismatch is its initial valuation.
   For $x-x_{\mathrm{ref}}=(7153x+\rho_{\mathrm{ref}})/7153$ this is
   the last identity in (S113.2). Positive $x$ differs from the negative
   reference, so this valuation is finite.
4. Legality at the first nonzero coordinate gives
   $1\le L_r\le a_{r-1}\le1$. Earlier ones are fixed; the displaced one
   moves from $m_r$ to $m_r-1$, a mechanical zero. Later one positions
   are strictly greater than this position. Thus this is the first
   physical difference and has the asserted orientation.

**Discussion.** The negative rational reference is used only for parity
arithmetic. No negative-integer realization, signed-cycle transfer, or
arbitrary-rotation version of canonical legality is used. The underlying
parity congruence is elementary; the reference choice and rejection
certificates below are the present application.

## TRA-S114 — Rejection Of The Enlarged Head Downset

**Bound Result.** **Status: Proved.** Under the common context,

```math
\operatorname{PrefDown}_{26}\cap\mathcal Z_{u,z}=\varnothing,
\qquad
\operatorname{PrefDown}_{27}\cap\mathcal Z_{u,z}=\varnothing.
\tag{TRA-S114.1}
```

In particular these conclusions hold on

```math
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\\
12n-19u=2688674476>0,\quad65u-41n=2274365983>0.
\tag{TRA-S114.2}
\end{gathered}
```

**Proof.**

1. A member of $\operatorname{PrefDown}_{26}$ fixes its first 47 one
   positions, the last being $m_{46}=72$. All later ones are at least 73
   by legality. Thus its first 73 bits equal $V_{\mathrm{ref}}^\infty[0:73]$,
   with 47 ones. A zero root must satisfy

   ```math
   0<x<2^{75},\qquad7153x+\rho_{\mathrm{ref}}=k2^{73},\qquad
   k\in\{3558,10711,17864,25017\}.
   \tag{TRA-S114.3}
   ```

   Indeed $\rho_{\mathrm{ref}}\equiv2186\pmod{7153}$,
   $2^{73}\equiv3555\pmod{7153}$, and
   $3555\cdot3558\equiv2186\pmod{7153}$.
   The root interval selects exactly these four integers in the single
   coefficient class modulo 7153.
2. If $k=3558=2\cdot1779$ or $k=17864=8\cdot2233$, the first mismatch is
   respectively physical 74 or 76. Both are mechanical ones, contradicting
   the $0\to1$ requirement in S113.
3. The reference state at phase $73\equiv16\pmod{19}$ is
   $-4187950/7153$ (the prefix of length 16 has weight 11 and numerator
   479207). For odd $k$, the candidate therefore has

   ```math
   X_{73}^{\mathrm{ph}}=\frac{3^{47}k-4187950}{7153},\quad
   X_{74}^{\mathrm{ph}}=\frac{3^{48}k-12556697}{2\cdot7153}.
   \tag{TRA-S114.4}
   ```

   For $k=25017$, the latter numerator is zero modulo 16:
   $3^{48}\equiv1$, $25017\equiv9$, $12556697\equiv9\pmod{16}$.
   Thus $8\mid X_{74}^{\mathrm{ph}}$, so bits 74,75,76 are all zero.
   The new one at 73 is only the 48th one; the 49th cannot meet the legal
   deadline $j_{48}\le m_{48}=76$.
4. For $k=10711$, $X_{73}^{\mathrm{ph}}\equiv31\pmod{64}$ (use
   $3^{47}\equiv43$, $4187950\equiv46$, $7153\equiv49\pmod{64}$).
   Its next six bits are $111110$, of weight five. Then

   ```math
   X_{79}^{\mathrm{ph}}=
   \frac{3^{52}\cdot10711-1016162567}{64\cdot7153}
   \equiv272449\pmod{2^{21}},
   \tag{TRA-S114.5}
   ```

   where the exact modular certificate is

   ```math
   \begin{gathered}
   3^{52}\equiv93127185\pmod{2^{27}},\\
   93127185\cdot10711-1016162567-64\cdot7153\cdot272449
   =6495\cdot2^{27}.
   \tag{TRA-S114.6}
   \end{gathered}
   ```

   The representative has the exact itinerary

   ```math
   272449\xrightarrow{10101000}28735
   \xrightarrow{111111}327320
   \xrightarrow{000}40915
   \xrightarrow{1100}23015.
   \tag{TRA-S114.7}
   ```

   These 21 bits contain 11 ones. Congruence modulo $2^{21}$ transfers
   precisely these 21 parities to the candidate, giving $47+5+11=63$
   ones in its first 100 bits. Canonical legality instead requires

   ```math
   |w(L)[0:N]|_1\ge\lceil Nu/n\rceil\quad(0\le N\le n),\qquad
   \lceil100u/n\rceil=64.
   \tag{TRA-S114.8}
   ```

   To prove the first inequality, each index $t<Nu/n$ has
   $j_t\le m_t=\lfloor tn/u\rfloor<N$. The slope interval proves the
   second. Here $u\ge64$ implies $n\ge102$, so this is a within-row
   prefix, not a multi-lap argument. The contradiction rejects $k=10711$.
5. All four roots are rejected. The inclusion of the narrower downset gives
   the second conclusion in (S114.1); the packet ceiling and (S114.2) give
   the displayed specialization.

For $\operatorname{PrefDown}_{27}$, the first 48 one positions are fixed
through $m_{47}=74$, and later ones are at least 75. Thus its first 75 bits
are fixed to the reference.

**Bound Result.** This 75-bit prefix has the simpler certificate

```math
x_{75}=\frac{4466\,2^{75}-\rho_{\mathrm{ref}}}{7153}\in(0,2^{75}),\qquad
\nu_2(7153x_{75}+\rho_{\mathrm{ref}})=76.
\tag{TRA-S114.9}
```

**Proof.** $2^{75}\equiv-86\pmod{7153}$ and
$-86\cdot4466\equiv2186\pmod{7153}$ determine the unique candidate in
that interval. Since $4466=2\cdot2233$, its first mismatch is the mechanical
one at position 76. This directly rejects $\operatorname{PrefDown}_{27}$;
it is the $k=17864$ case of the enlarged certificate.

**Discussion.** This rejects every legal tail in the stated row domain,
without height, support, plateau, full-minimality or move-class restrictions.
The proof does not use the retained lower state window. The representative
272449 is a parity certificate, not an asserted ancestor of the candidate.

## TRA-S115 — Twenty-Six First-Departure Classes

**Bound Result.** **Status: Proved.** Define

```math
\operatorname{FirstDef}_{\mathrm{ref}}
=\bigl(\{2,5,8,10,13,16,18\}+19\{0,1,2,3\}\bigr)\cap[0,70],
\quad |\operatorname{FirstDef}_{\mathrm{ref}}|=26.
\tag{TRA-S115.1}
```

Every zero satisfies

```math
\begin{gathered}
r=\min\operatorname{supp}(L)\le45,\quad L_r=1,\quad a_{r-1}=1,\\
\nu_2(7153x_L+\rho_{\mathrm{ref}})=m_r-1
\in\operatorname{FirstDef}_{\mathrm{ref}}.
\tag{TRA-S115.2}
\end{gathered}
```

Moreover,

```math
\operatorname{MinPhase}_0\subseteq\operatorname{PrefDown}_{27}
\iff\mathcal Z_{u,z}=\varnothing.
\tag{TRA-S115.3}
```

**Proof.** S114 excludes first support at or after 47, and also excludes
$L=0$. First support cannot be 46 since $a_{45}=m_{46}-m_{45}-1=0$.
For $r\le45$, the reference and mechanical head still coincide at the
first departure $m_r-1$. Apply S113. Each zero of the 19-bit reference is
followed by a one; its zero positions in one period are exactly the seven
listed offsets. Up to 70 there are three full groups of seven and five
further positions, totaling 26. This gives the exact first-departure
stratification. Finally every occupied zero fiber in the finite legal
poset contains a minimal element. Since S114 rejects the proposed containing
downset, (S115.3) follows in both directions.

**Discussion.** No class is asserted occupied. Coverage by these 26 classes
is proved; coverage by the rejected head downset remains equivalent to
full-row exclusion in the present domain, not an available normalization.

## TRA-S116 — Root Progression In The Adjacent Layer

**Bound Result.** **Status: Proved necessary conditions.** Put

```math
x_{\mathrm{base}}=\frac{7005\,2^{70}-\rho_{\mathrm{ref}}}{7153},\quad
0<x_{\mathrm{base}}<2^{70},\qquad
x^{(i)}=x_{\mathrm{base}}+i2^{71}\quad(0\le i\le15).
\tag{TRA-S116.1}
```

Then

```math
\begin{gathered}
L\in\operatorname{PrefDown}_{25}\cap\mathcal Z_{u,z}
\Longrightarrow\min\operatorname{supp}(L)=45,\quad L_{45}=1,\quad
x_L\in\{x^{(i)}:0\le i\le15\},\\
x_L\ge2^{71}\Longrightarrow i\in\{1,\ldots,15\},\qquad
x^{(i)}\le\lfloor m_{\mathrm{mech}}(n,u)\rfloor,\\
x^{(i)}\equiv22+14i\pmod{81}.
\tag{TRA-S116.2}
\end{gathered}
```

**Proof.** S115 and the definition of the downset force first support 45,
hence first physical mismatch 70. Matching the first 70 reference bits gives
$7153x+\rho_{\mathrm{ref}}=k2^{70}$. The coefficient class is
$k=7005+7153t$, since $7005\,2^{70}\equiv\rho_{\mathrm{ref}}\pmod{7153}$.
The interval $0<x<2^{75}$ gives precisely $0\le t\le31$.
Exact first mismatch 70 requires $k$ odd, hence $t=2i$.
This gives (S116.1) and the first conclusion; the optional lower window
removes $i=0$. Finally $2^{70}\equiv7$, $2^{71}\equiv14$,
$7153^{-1}\equiv13\pmod{81}$ give the last congruence.

**Discussion.** These are root candidates, not closed orbits. Each has
first mismatch at the permitted mechanical zero 70, so the first-mismatch
orientation alone supplies no rejection of this adjacent layer. The actual
ceiling $x^{(i)}\le\lfloor m_{\mathrm{mech}}\rfloor$ remains required.

## TRA-S117 — Three-Terminal-Position Rejection

**Bound Result.** **Status: Proved.** Define

```math
\operatorname{HeadTail}_k
=\{L\in\operatorname{PrefDown}_{25}:L_{u-k}=\cdots=L_{u-1}=0\}
\quad(k=2,3).
\qquad
\operatorname{HeadTail}_3\cap\mathcal Z_{u,z}=\varnothing.
\tag{TRA-S117.1}
```

**Proof.**

1. The last three mechanical odd positions are $n-5,n-4,n-2$, by the slope
   interval. Fixing their heights to zero fixes the suffix
   $V_3=11010$, with length five, weight three and numerator 23.
   If $X_3^{\mathrm{in}}$ is its entering odd state on a zero orbit, closure
   gives $32x=27X_3^{\mathrm{in}}+23$, hence $x\equiv10\pmod{27}$.
2. S116 therefore requires $i\equiv3\pmod{27}$, leaving only $i=3$ in
   $0\le i\le15$. But $x^{(3)}\equiv64\pmod{81}$, so
   $(32x^{(3)}-23)/27\equiv0\pmod3$.
3. An odd state on a closed integer orbit cannot be divisible by three:
   its preceding odd state $X^{\mathrm{prev}}$ and intervening $g$ zeros
   obey $2^{g+1}X_3^{\mathrm{in}}=3X^{\mathrm{prev}}+1$.
   Reduction modulo three contradicts the value in step 2.

**Discussion.** This is the absent zero ternary-lift digit of the existing
suffix-child arithmetic, proved directly here. It rejects all allowed middle
geometries and heights, without the lower state window or minimality.

## TRA-S118 — Two-Terminal-Position Necessary Conditions

**Bound Result.** **Status: Proved necessary conditions.** Every zero in
$\operatorname{HeadTail}_2$ satisfies

```math
\begin{gathered}
x_L\in\{x^{(3)},x^{(12)}\},\quad h=L_{u-3},\\
\begin{array}{c|c}
x_L&h\pmod6\\\hline
x^{(3)}&2,4\\
x^{(12)}&1,5
\end{array}
\qquad x_L\le\lfloor m_{\mathrm{mech}}(n,u)\rfloor.
\tag{TRA-S118.1}
\end{gathered}
```

**Proof.**

1. The fixed suffix is $V_2=1010$, with length four, weight two and
   numerator seven. Thus $16x=9X_2^{\mathrm{in}}+7$ and $x\equiv1\pmod9$.
   S116 gives $i\equiv3\pmod9$, leaving $i=3,12$.
2. The congruences modulo 81 give respectively
   $X_2^{\mathrm{in}}=(16x-7)/9\equiv5,4\pmod9$.
   Since $a_{u-3}=0$ and $L_{u-2}=0$, the preceding zero gap equals $h$.
   Hence $X_2^{\mathrm{prev}}=(2^{h+1}X_2^{\mathrm{in}}-1)/3$.
3. Integrality and nondivisibility of this preceding odd state by three
   require $2^{h+1}X_2^{\mathrm{in}}\equiv4$ or $7\pmod9$.
   The six-periodic powers of two give $h\equiv2,4\pmod6$ for residue five,
   and $h\equiv1,5\pmod6$ for residue four. This proves the table.

**Discussion.** The tail height remains a free legal parameter subject to
these necessary congruences. Neither candidate is asserted realized.

## TRA-S119 — Conditional Full Minimality And Forced Neutral Endpoints

**Bound Result.** **Status: Proved implications about hypothetical zeros.**

```math
\begin{gathered}
L\in\operatorname{HeadTail}_2\cap\mathcal Z_{u,z},\quad x_L=x^{(12)}
\Longrightarrow L\in\operatorname{MinPhase}_0,\\
|\{L\in\operatorname{HeadTail}_2:\rho(w(L))=Dx^{(12)}\}|\le1.
\tag{TRA-S119.1}
\end{gathered}
```

If $L$ is instead such a zero with root $x^{(3)}$, every proper legal
same-phase descendant $K<L$ satisfies

```math
\begin{gathered}
x_K=x^{(12)},\quad x_K-x_L=9\cdot2^{71},\\
\min\{t:K_t<L_t\}=46,\quad\max\{t:K_t<L_t\}=u-3,\\
L_{46}=1,\qquad K_{46}=0.
\tag{TRA-S119.2}
\end{gathered}
```

**Proof.**

1. $\operatorname{HeadTail}_2$ is downward closed. Every zero descendant
   remains in it and strict descent increases the root, by positive
   numerator loss. S118 leaves only the two ordered roots
   $x^{(3)}<x^{(12)}$. Thus no proper zero descendant of the larger root
   exists, and a descendant of the smaller must have the larger root.
   Fixed-row numerator injectivity gives the cardinality bound.
2. For such a pair let $r,s$ be the first and last changed coordinates.
   The exact S112 divisors give
   $j_r(L)=\nu_2(9\cdot2^{71})=71$ and
   $u-1-s\le\nu_3(9\cdot2^{71})=2$.
   The last two heights are fixed, so $s\le u-3$; consequently $s=u-3$.
3. S116 gives $L_{45}=K_{45}=1$ and $j_{45}(L)=70$, so $r>45$.
   Strict increase of one positions gives $j_r(L)\ge70+(r-45)$.
   With $j_r(L)=71$ this forces $r=46$. Since $m_{46}=72$,
   $L_{46}=1$. A proper decrease at that coordinate forces $K_{46}=0$.

**Discussion.** Every legal neutral removal is covered. Occupancy of either
root fiber, and existence of a removal from the smaller-root fiber, remain
unproved. An occupied larger-root fiber would already be fully minimal and
would lie outside $\operatorname{PrefDown}_{27}$; its admission still requires
$x^{(12)}\le\lfloor m_{\mathrm{mech}}\rfloor$ and realization of its numerator
by a legal bridge with the stated boundary values.

## TRA-S127 — Exclusion Of The Adjacent Mechanical-Head Downset

**Bound Result.** **Status: Computer-assisted proved.** Retain the complete
common context. For a positive integer $x$, put

```math
\operatorname{OddCount}_x(N)
=\sum_{j=0}^{N-1}\bigl(T^j(x)\bmod2\bigr),\qquad
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even}.\end{cases}
\tag{TRA-S127.1}
```

The sixteen roots $x^{(i)}$ of TRA-S116.1 satisfy

```math
\forall i\in\{0,\ldots,15\}\quad
\exists N_i\in\{1,\ldots,108\}:\quad
65\operatorname{OddCount}_{x^{(i)}}(N_i)-41N_i<0.
\tag{TRA-S127.2}
```

Consequently,

```math
\operatorname{PrefDown}_{25}\cap\mathcal Z_{u,z}=\varnothing,
\qquad
\operatorname{HeadTail}_2\cap\mathcal Z_{u,z}=\varnothing.
\tag{TRA-S127.3}
```

**Proof.**

1. The exact finite certificate (S127.2) covers the complete sixteen-root
   list, including $i=0$. The optional lower root window is not used.
2. Suppose $L\in\operatorname{PrefDown}_{25}\cap\mathcal Z_{u,z}$.
   S116 gives $x_L=x^{(i)}$ for some $i$. Its actual parity sequence is
   the repetition of the legal word $w(L)$ of length $n$ and weight $u$.
   If $A_t$ counts the ones in its first $t$ bits, legality gives
   $nA_t-ut\ge0$ for $0\le t<n$: when $a=A_t<u$, the next one position
   satisfies $t\le j_a(L)=\lfloor an/u\rfloor-L_a\le an/u$; when
   $a=u$, the inequality is immediate.
3. For arbitrary $N\ge0$, write $N=kn+t$ with $0\le t<n$. Periodicity
   gives

   ```math
   \operatorname{OddCount}_{x_L}(N)=ku+A_t,\qquad
   n\operatorname{OddCount}_{x_L}(N)-uN=nA_t-ut\ge0.
   \tag{TRA-S127.4}
   ```

   Since $u/n>41/65$, every $N\ge1$ must satisfy

   ```math
   65\operatorname{OddCount}_{x_L}(N)-41N
   \ge\left(\frac{65u}{n}-41\right)N>0.
   \tag{TRA-S127.5}
   ```

   Applying this to $N_i$ from (S127.2) gives a contradiction.
4. The second conclusion follows from
   $\operatorname{HeadTail}_2\subseteq\operatorname{PrefDown}_{25}$.

**Bound Result.** Every remaining hypothetical zero has

```math
\begin{gathered}
L\in\mathcal Z_{u,z},\quad r=\min\operatorname{supp}(L)
\Longrightarrow r\le43,\\
\operatorname{FirstShift}(L):=\min\{j_t(L):L_t>0\}
=j_r(L)=m_r-1
=\nu_2(7153x_L+\rho_{\mathrm{ref}})\le67.
\tag{TRA-S127.6}
\end{gathered}
```

**Proof.** S115 gives $r\le45$, while (S127.3) excludes $r=45$.
S113 gives $m_{43}=68$ and $m_{44}=69$, so
$a_{43}=m_{44}-m_{43}-1=0$. The first-support condition
$a_{r-1}=1$ therefore excludes $r=44$. Thus $r\le43$ and
$m_r-1\le m_{43}-1=67$. S113 gives $L_r=1$, strict increase of the one
positions gives the displayed minimum, and S115 identifies its valuation.

**Compute Support.** The exact sixteen-root obligation (S127.2), its full
parity-prefix witnesses, and independent integer verification are recorded
in the [finite-prefix certificate](../proofs/TRA-pinned-head-certificate.md).

**Discussion.** All TRA-HC hypotheses are retained, including the strict
slope interval and mechanical root ceiling. The proof requires neither
$N_i\le n$ nor minimum-state rooting, least period, or general convergence.
The S118/S119 implications remain correct, but both root-fiber antecedents
are now excluded on this common domain. No full-row exclusion or MCC is
claimed.

## TRA-S128 — Exceptional First-Departure Head Exclusion

**Bound Result.** *Computer-assisted proved on TRA-HC.* Define

```math
\mathcal H=\{L\in\mathcal Z_{u,z}:r=\min\operatorname{supp}(L)=43,
\ L_{44}=0\}.
\tag{TRA-S128.1}
```

Then

```math
\mathcal H=\varnothing.
\tag{TRA-S128.2}
```

**Proof.** The S113 reference physical word has block `011` in positions
$67,68,69$. For $L\in\mathcal H$, the first-departure rules replace this
block by `101`; all other positions below 70 agree. The weight remains 45,
while the parity numerator changes by

```math
3\,2^{67}-3\,2^{68}=-3\,2^{67}.
\tag{TRA-S128.3}
```

S116 gives the unswapped entrance
$e_{\mathrm{ref}}=(7005\,2^{70}-1568693)/7153$. Affine inversion across
the remaining 44 odd steps turns (S128.3) into an entrance change
$3^{-44}2^{67}\equiv2^{67}\pmod {2^{70}}$. Reducing
$e_{\mathrm{ref}}-7\,2^{67}$ gives

```math
x_L\equiv e:=\frac{5969\,2^{67}-1568693}{7153}\pmod {2^{70}},
\qquad 0<e<2^{70}.
\tag{TRA-S128.4}
```

The common ceiling $x_L<2^{75}$ leaves exactly

```math
x_i=e+i2^{70},\qquad 0\le i<32.
\tag{TRA-S128.5}
```

The exact certificate gives, for every $i$, a first prefix depth
$72\le N_i\le99$ with

```math
65\operatorname{OddCount}_{x_i}(N_i)-41N_i\le0.
\tag{TRA-S128.6}
```

If $L\in\mathcal H$, its prescribed legal word is the actual periodic parity
word of $x_L$. But TRA-S127.4–.5 gives
$65\operatorname{OddCount}_{x_L}(N)-41N>0$ for every $N\ge1$, contradicting
(S128.6).

**Compute Support.** The complete witness table and a standalone exact checker
are recorded in the
[CE-01 certificate](../proofs/TRA-CE01-head-certificate.md). The
[preregistration](../../../descent-completion/preregistrations/CE01-head-cert-01.md)
fixes the finite domain and stopping rule. The
[source audit](../audits/TRA-CE01-audit.md) reconciles the analytic reduction.

**Discussion.** This removes only the $r=43,L_{44}=0$ exceptional head. It
does not establish persistence of another first-edit trial, a neutral child,
MCC, or full-row exclusion.

## TRA-S129 — Exhaustive 45-Bit Mechanical-Head Exclusion

**Bound Result.** **Status: Computer-assisted proved.** Retain the complete
common context and the definitions in TRA-S127.1. Set

```math
P_{45}=V_{\mathrm{ref}}^\infty[0:45],\qquad
e_{45}=[-1568693\,7153^{-1}]_{2^{45}}=737824103419,
\tag{TRA-S129.1}
```

and

```math
\mathscr X_{45}
=\{e_{45}+i2^{45}:0\le i<2^{30}\}.
\tag{TRA-S129.2}
```

The exact finite certificate establishes

```math
\forall x\in\mathscr X_{45}\quad
\exists N\in\{1,\ldots,482\}:\quad
65\operatorname{OddCount}_x(N)-41N\le0.
\tag{TRA-S129.3}
```

Consequently,

```math
\operatorname{PrefDown}_{16}\cap\mathcal Z_{u,z}=\varnothing,
\tag{TRA-S129.4}
```

and every remaining hypothetical zero satisfies

```math
L\in\mathcal Z_{u,z},\quad r=\min\operatorname{supp}(L)
\Longrightarrow
r\le28,\qquad \operatorname{FirstShift}(L)=m_r-1\le43.
\tag{TRA-S129.5}
```

**Proof.** The strict slope interval gives
$7/12<z/u<24/41$, hence
$\tau_{16}=\lceil17u/z\rceil=30$. If
$L\in\operatorname{PrefDown}_{16}$, then $L_t=0$ for $0\le t<30$.
TRA-S113 therefore fixes the first 45 physical bits of $w(L)$ to $P_{45}$.
The rational reference identity in TRA-S113 gives the exact entrance
congruence $x_L\equiv e_{45}\pmod {2^{45}}$. Since a zero has
$0<x_L\le m_{\mathrm{mech}}<2^{75}$ and $0<e_{45}<2^{45}$, its root belongs
to the complete set $\mathscr X_{45}$ in (S129.2).

For every root in that set, (S129.3) contradicts the strict canonical-prefix
inequality TRA-S127.5. This proves (S129.4). A remaining nonzero bridge must
have $r<30$. Moreover,

```math
m_{28}=44,\qquad m_{29}=45,\qquad
a_{28}=m_{29}-m_{28}-1=0,
\tag{TRA-S129.6}
```

so TRA-S113.3 forbids first support at $r=29$. Hence $r\le28$, and
$\operatorname{FirstShift}(L)=m_r-1\le m_{28}-1=43$.

**Compute Support.** The exact domain, coverage proof, arithmetic-safety
conditions, two implementations and independent local replay are recorded in
the [AR-02 head-45 certificate](../proofs/TRA-AR02-head45-certificate.md).

**Discussion.** This excludes the complete 45-bit mechanical-head cylinder
below the existing TRA-HC root ceiling. It does not exclude the remaining
sixteen first-support classes, establish full-row exclusion or prove MCC.

## Source Map And Scope Boundary

S113 uses elementary legality and rational parity congruence; the chosen
19-bit reference is specified in full. S114's four-case arithmetic rejects
the complete legal tail class in the common context. S115 is the finite-poset
and first-departure consequence; S116 is the adjacent prefix arithmetic.
S117–S118 specialize the existing prefix/suffix root congruences and the
nonzero ternary-lift condition. S119 uses S112's exact neutral-difference
valuation and fixed-row numerator injectivity. S127 combines S116's complete
root reduction, a verified finite-prefix certificate, and the periodic
extension of the canonical prefix inequality. S128 combines the S113
first-departure head arithmetic with the S127 prefix inequality and an exact
32-root finite certificate. S129 combines the S113 reference entrance and
first-departure rule with the S127 prefix inequality and an independently
replayed exhaustive $2^{30}$-root certificate.

Imports: [Packet 14](../../../state-packets/current/ia-state-packet-14.md),
[Delta 02 §3.1](../../../state-packets/current/ia-state-delta-14-02.md), and
[TRA-S112](tra-phase-rejection-results.md#tra-s112--temporal-localization-of-neutral-zero-removals).
No new external theorem is imported. The exact constants and finite parity
identities in S113–S119 are part of analytic proofs; S127 is an exhaustive
computer-assisted certificate for the named sixteen-root obligation, and S128
is an exhaustive computer-assisted certificate for the named 32-root
exceptional-head obligation. S129 is an exhaustive computer-assisted
certificate for the complete 45-bit reference-head cylinder below $2^{75}$.

The rejection of $\operatorname{PrefDown}_{16}$ includes the narrower
$\operatorname{PrefDown}_{25}$, $\operatorname{PrefDown}_{26}$,
$\operatorname{PrefDown}_{27}$ and $\operatorname{HeadTail}_2$ families in
this domain. It proves neither full-row exclusion nor coverage by any other
rejected family.
