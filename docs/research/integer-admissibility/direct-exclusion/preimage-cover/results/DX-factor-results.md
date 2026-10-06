# Physical-factor family exclusion

Date: 2026-09-19. Status: proved symbolic results; no full-row exclusion.
This file follows the [results-file standard](../../../../results-file-standard.md),
including stable labels, explicit status/scope, derivations and reusable
named subresults. [Detailed derivation](../proofs/DX-factor-connector.md);
[work ledger](../work/DX-work-01.md). No computational certificate is a premise.

## Common Result Context

```math
\begin{gathered}
n=u+z,\quad u,z\in\mathbb Z_{>0},\quad0<z<u,\quad
\gcd(u,z)=1,\quad D=2^n-3^u>1,\\
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad a_t=U_{t+1}-U_t,\\
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,\
L_{t+1}\le L_t+a_t\},\\
g_t=a_t+L_t-L_{t+1},\quad j_t=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t},\\
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},\quad
x_L=\rho(w(L))/D,\quad m_{\mathrm{mech}}=\rho(w(0))/D,\\
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\},\quad H(L)=\max_tL_t,\\
\operatorname{rise}(L)=\sum_{t=0}^{u-1}(L_{t+1}-L_t)_+,\quad
\operatorname{chg}(L)=\#\{t:L_t\ne L_{t+1}\},\\
p_w^{\mathrm{cyc}}(\ell)=\#\{(w_j,\ldots,w_{j+\ell-1}):j\bmod n\}.
\tag{DX-C.1}
\end{gathered}
```

All words/indices are cyclic; $U_t,m_t,H$ are local coordinates.
$(x)_+=\max(x,0)$. No minimum orbit root, basin floor, prime determinant,
exposure or minimality is assumed.

**Imported proved:** RWZ-R31a gives $p_{w(0)}^{\mathrm{cyc}}(s)=s+1$
for $1\le s<n$, and mechanical balance bounds zeros in a length-$s$ factor
by $\lceil sz/n\rceil$. TRA-S105 gives distinct positive integral physical
states on zeros and
```math
X_t^{\mathrm{odd}}<2^{L_t+1}m_{\mathrm{mech}},\quad
X_j^{\mathrm{ph}}<3\cdot2^{H(L)}m_{\mathrm{mech}}+\tfrac12,\quad
X_0^{\mathrm{ph}}=x_L,\quad X_t^{\mathrm{odd}}=X_{j_t}^{\mathrm{ph}}.
\tag{DX-C.2}
```

States obey $X_{j+1}^{\mathrm{ph}}=(3^{w_j}X_j^{\mathrm{ph}}+w_j)/2$.
Equal length-$\ell$ factors at distinct integral starts force their state
difference to be divisible by $2^\ell$.

## DX-R1 — General-height physical-factor bound

**Bound Result. Status: proved.** For every $L\in\mathcal L_{u,z}$ and
integer $1\le\ell<n$,
```math
p_{w(L)}^{\mathrm{cyc}}(\ell)
\le\ell+1+\operatorname{rise}(L)+(\ell-1)\operatorname{chg}(L)
\le\ell+1+(2\ell-1)\operatorname{rise}(L).
\tag{DX-R1.1}
```

```math
\begin{gathered}
L\in\mathcal Z_{u,z},\quad 2^\ell\ge3\cdot2^{H(L)}m_{\mathrm{mech}}+\tfrac12\\
\Longrightarrow n\le\ell+1+\operatorname{rise}(L)+(\ell-1)\operatorname{chg}(L).
\tag{DX-R1.2}
\end{gathered}
```

**Derivation.** Every upward bridge edge is $+1$ and deletes its mechanical
zero. A downward edge of size $d$ inserts $d$ zeros; total inserted length
equals $\operatorname{rise}(L)$. A deletion seam affects at most $\ell-1$
factor starts; an inserted block affects at most $d+\ell-1$. Windows avoiding
these marked sites remain mechanical factors. Their union bound gives the
first inequality; downward-edge count is at most upward variation, giving
$\operatorname{chg}\le2\operatorname{rise}$. The state ceiling and distinctness
in DX-C.2 require $n$ distinct factors at the displayed zero threshold.

**Discussion.** At height one this recovers TRA-S126.1. It generalizes that
physical edit count, not an obstruction independent of full phase.

## DX-R2 — Reversed isolated-swap family

Define
```math
\begin{gathered}
L_t^{\mathrm{base}}=\mathbf1_{\{2\le t<u\}},\quad
\mathcal A_{u,z}=\{r:2\le r<u,\ a_r=1\},\\
\mathcal B_{u,z}^{\mathrm{hole}}
=\{L^J:L_t^J=L_t^{\mathrm{base}}-\mathbf1_{\{t\in J\}},\
J\subseteq\mathcal A_{u,z}\},\\
\operatorname{CubeFac}(\ell)=(\ell+3)2^{\lceil(\ell+2)z/n\rceil}+2\ell.
\tag{DX-R2.1}
\end{gathered}
```

**Bound Result. Status: proved.** Every member is legal, $H(L)\le1$,
$\#\mathcal B_{u,z}^{\mathrm{hole}}=2^{z-1}$, and for $1\le\ell$, $\ell+2<n$,
```math
\begin{gathered}
L\in\mathcal B_{u,z}^{\mathrm{hole}}\Longrightarrow
p_{w(L)}^{\mathrm{cyc}}(\ell)\le\operatorname{CubeFac}(\ell),\\
2^\ell\ge6m_{\mathrm{mech}}+\tfrac12,\quad\operatorname{CubeFac}(\ell)<n
\Longrightarrow\mathcal B_{u,z}^{\mathrm{hole}}\cap\mathcal Z_{u,z}=\varnothing.
\tag{DX-R2.2}
\end{gathered}
```

**Derivation.** Positive $D$ implies $z/u>1/2$, so the base rises legally
at odd index two. After a hole $r$ a rise is allowed by $a_r=1$; arbitrary
subsets, including adjacent holes, remain legal. There are $z-1$ eligible
sites and different subsets give different bridges. The base word deletes
the mechanical zero at physical position two and appends a zero. A hole
shifts its odd bit from $m_r-1$ to $m_r$, a disjoint $10\to01$ swap.
At most $2\ell$ factor starts meet the splice or appended zero. Each other
factor has a length-$(\ell+2)$ mechanical preimage, of which there are at
most $\ell+3$ types, each with at most $\lceil(\ell+2)z/n\rceil$ zeros.
Selecting arbitrary subsets of swap pairs overcounts all possible images.
This is TRA-S106's counting argument with reversed swaps. DX-C.2 gives rejection.

**Bound Result. Frontier specialization.** On
```math
(n,u,z)=(217976794617,137528045312,80448749305),\qquad
m_{\mathrm{mech}}<2^{75},
```

the imported ceiling in TRA-S106/XRS-R30 and $\ell=78$ give
```math
6m_{\mathrm{mech}}+\tfrac12<2^{78},\quad
\operatorname{CubeFac}(78)\le81\cdot2^{30}+156=86973087900<n,\quad
\mathcal B_{u,z}^{\mathrm{hole}}\cap\mathcal Z_{u,z}=\varnothing.
\tag{DX-R2.3}
```

**Discussion.** This excludes $2^{80448749304}$ bridges, not the whole row.
The family does not generally contain all height-at-most-one bridges; at
$z=u-1$ it does. It differs from TRA-S106's height-two swap cube.

## DX-R3 — Localized odd-height factor rejection

**Status: proved.** Let $t\ne s\pmod u$, $h\in\mathbb Z_{\ge0}$,
$L_t,L_s\le h$, and $1\le\ell<n$. Then
```math
\begin{gathered}
(w_{j_t},\ldots,w_{j_t+\ell-1})=(w_{j_s},\ldots,w_{j_s+\ell-1}),\quad
2^\ell\ge2^{h+1}m_{\mathrm{mech}}\\
\Longrightarrow L\notin\mathcal Z_{u,z}.
\tag{DX-R3.1}
\end{gathered}
```

**Derivation.** Under the zero assumption, DX-C.2 bounds the two distinct
integer starting states strictly between zero and $2^{h+1}m_{\mathrm{mech}}$.
Equal factors make their difference divisible by $2^\ell$. Its absolute
value is positive and smaller than that divisor, a contradiction.

**Discussion.** This uses the existing pointwise S105 bound instead of one
global maximum height. Absence of such a collision does not imply integrality.

## DX-R4 — Absolute-cylinder distinct-state capacity

**Bound Result. Status: proved.** For a binary block $V$ of length
$1\le\ell<n$, let $q=|V|_1$ and

```math
\begin{gathered}
T_V(x)=(3^qx+\rho(V))/2^\ell,\qquad
r_V=\operatorname{ent}(V)=[-3^{-q}\rho(V)]_{2^\ell},\\
c_\ell(V,B)=\#\{x\in\mathbb Z:1\le x\le B,\ x\equiv r_V\pmod{2^\ell}\},\\
B_t=\begin{cases}
\lfloor m_{\mathrm{mech}}\rfloor,&t=0,\\
\lfloor(2^{L_t+1}\rho(w(0))-1)/D\rfloor,&t\ne0.
\end{cases}
\tag{DX-R4.1}
\end{gathered}
```

Group the distinct odd starts having factor $V$ and sort their ceilings as
$B_{(1)}\le\cdots\le B_{(k)}$. Then

```math
L\in\mathcal Z_{u,z}\Longrightarrow
c_\ell(V,B_{(i)})\ge i\quad(1\le i\le k).
\tag{DX-R4.2}
```

These inequalities are equivalent to the existence of distinct representatives
for this group's bounded cylinder domains. In particular, a single empty
domain or any failed capacity inequality excludes $L$ from the zero fiber.

**Derivation.** Parity-cylinder lifting gives the unique entrance class $r_V$.
DX-C.2 gives the strict nonroot ceiling and distinctness; the root satisfies
$x_L\le m_{\mathrm{mech}}$ because $L_t\ge0$. The formula for $B_t$ converts
the strict rational bound to an integral upper endpoint. The group's domains
are nested. Distinct representatives force the $i$th domain to contain at
least $i$ elements. Conversely choose the $i$th smallest positive member of
$r_V+2^\ell\mathbb Z$ for the $i$th domain.

**Discussion.** This certifies only the relaxed assignment within a factor
group. Passing every group does not supply the transition equations between
groups. The cylinder calculation is existing parity theory; the refinement
retains its absolute residue and heterogeneous state ceilings.

## DX-R5 — Interval-only prefix pruning requires root pinning

For a canonical prefix $P$ of length $b$, define the local integer interval
and its screened root domain by

```math
\begin{gathered}
A=\max\{1,\lceil(3^u-2^u)/D\rceil\},\qquad
B=\lfloor m_{\mathrm{mech}}\rfloor,\\
\mathscr X(P)=[A,B]\cap\mathbb Z\cap(3+4\mathbb Z)
\cap\bigl(\operatorname{ent}(P)+2^b\mathbb Z\bigr),\qquad
M(P)=\#\mathscr X(P).
\tag{DX-R5.1}
\end{gathered}
```

**Bound Result. Status: proved.** For $b\ge2$ and $M(P)>0$,

```math
\{M(P0),M(P1)\}
=\{\lfloor M(P)/2\rfloor,\lceil M(P)/2\rceil\},\qquad
M(P\beta)=0\Longrightarrow M(P)=1.
\tag{DX-R5.2}
```

For $M(\varnothing)>0$, every prefix beginning $11$ satisfies

```math
M(P)\in\left\{
\left\lfloor\frac{M(\varnothing)}{2^{b-2}}\right\rfloor,
\left\lceil\frac{M(\varnothing)}{2^{b-2}}\right\rceil\right\}
\quad(b\ge2).
\tag{DX-R5.3}
```

For $M(\varnothing)>1$, the first singleton on a surviving branch therefore
occurs, if reached, at depth
$2+\lfloor\log_2M(\varnothing)\rfloor$ or
$2+\lceil\log_2M(\varnothing)\rceil$. For $M(\varnothing)=1$ the root is
already pinned at depth zero.

Thus an interval-only, one-bit canonical-prefix tree with nonempty initial
root domain first rejects a legal child cylinder only after its parent has
pinned one integer root. That integer determines the full forward trajectory.

**Derivation.** Since $t\le j_t\le m_t$,
$3^u-2^u\le\rho(L)\le\rho(w(0))$. Also $a_0=L_0=L_1=0$, so every canonical
word begins $11$ and an integral root is $3\pmod4$. For $b\ge2$, writing
$x=\operatorname{ent}(P)+2^bk$ identifies $\mathscr X(P)$ with consecutive
integers $k$. The endpoint is
$\operatorname{end}(P)+3^{|P|_1}k$; its next parity alternates with $k$.
The two consecutive-integer parity classes have the displayed cardinalities.
Likewise a consecutive interval of $M(\varnothing)$ integers in $3+4\mathbb Z$
has either floor or ceiling occupancy in every residue class modulo $2^b$,
giving DX-R5.3 and the first-singleton depth window.
At depths zero and one the mandatory legal bit is $1$ and is already imposed
by the initial $3\pmod4$ screening, so no legal family is rejected there.

**Discussion.** The restriction concerns this exact interval/cylinder test,
not extra arithmetic constraints, disconnected root sets, capacity tests,
multi-site observations or all analytic methods. Initial empty root intervals
are outside the nonempty-parent conclusion. A multi-bit query may skip over
the intermediate singleton in its unreported binary refinement; this is not
an exception to the stated one-bit theorem.
Canonical legality can eliminate candidate roots before pinning by forbidding
their next bit; that discards no legal completion family. The theorem concerns
rejection of legal word families, not the count of surviving integers.

## DX-R6 — Canonical-prefix root-cover bound

Use $A,B,\mathscr X(P),M(P)$ from DX-R5. The following counting operators and
$b_*$ are local to this result. Define
```math
\begin{gathered}
\operatorname{Ent}(s)=-s\log_2s-(1-s)\log_2(1-s),\quad 0<s<1,\\
\operatorname{Pref}_b=\{P\in\{0,1\}^b:
\forall k\in\{0,\ldots,b\},\ n|P[0:k]|_1\ge uk,\
|P[0:k]|_1\le u,\ |P[0:k]|_1+n-k\ge u\},\\
\operatorname{Cnt}_b=\#\operatorname{Pref}_b.
\tag{DX-R6.1}
\end{gathered}
```

**Bound Result.** **Status: proved.** For $0\le b\le n$,
```math
\operatorname{Cnt}_b
\le\sum_{q=\lceil bu/n\rceil}^{b}\binom bq
\le2^{b\operatorname{Ent}(u/n)}.
\tag{DX-R6.2}
```
Suppose $M:=M(\varnothing)\ge2$ and $b_*:=2+\lceil\log_2M\rceil\le n$.
Split occupied cylinders until the first forbidden prefix or depth $b_*$;
an earlier singleton has only its actual itinerary to advance. This partitions
the initial root set into zero-free AP classes and unresolved singleton roots.
If $\operatorname{Cov}$ is the total number of pieces, then
```math
\begin{gathered}
\#\{\text{unresolved singleton roots}\}
\le\operatorname{Cnt}_{b_*}\le2^{b_*\operatorname{Ent}(u/n)},\\
\operatorname{Cov}\le1+\sum_{b=0}^{b_*-1}\operatorname{Cnt}_b
\le1+\frac{2^{b_*\operatorname{Ent}(u/n)}-1}
                 {2^{\operatorname{Ent}(u/n)}-1}
=O\!\left(M^{\operatorname{Ent}(u/n)}\right).
\tag{DX-R6.3}
\end{gathered}
```
The implicit constant may depend on $u/n$. It is uniform on a fixed compact
subinterval of $(1/2,1)$. In the near-critical limit $u/n\to1/\log_2 3$ the
exponent tends to $\operatorname{Ent}(1/\log_2 3)<1$.

**Derivation.** Every legal prefix has at least $bu/n$ ones. For
$y=(u/n)/(1-u/n)>1$, the binomial tail is at most
$y^{-bu/n}(1+y)^b=2^{b\operatorname{Ent}(u/n)}$.
DX-R5 makes every occupied depth-$b_*$ cylinder singleton. Every surviving
root determines a different legal prefix there. Each forbidden prefix is
shared by all its integers, so its class is zero-free. Contract unary edges
in the occupied tree: leaves equal one plus the number of two-child nodes.
These occur only before $b_*$ and have legal parents, giving the sum bound.
Continuing a singleton to its first failure or return test does not increase
the number of leaves. Finally $b_*<3+\log_2M$ unless the logarithm is
integral, where the stronger equality $b_*=2+\log_2M$ holds.

**Bound Result.** **Status: proved (dyadic-envelope specialization).** For
$2\le b_{\max}\le n$, put
$\mathscr E_{b_{\max}}=[1,2^{b_{\max}}-1]\cap(3+4\mathbb Z)$.
For $2\le b\le b_{\max}$,
```math
\begin{gathered}
\#\{x\in\mathscr E_{b_{\max}}:\text{its first }b\text{ bits lie in }
\operatorname{Pref}_b\}=2^{b_{\max}-b}\operatorname{Cnt}_b,\\
\operatorname{Bad}_b:=2\operatorname{Cnt}_{b-1}-\operatorname{Cnt}_b
\quad(3\le b\le b_{\max}),\\
2^{b_{\max}-2}=2^{b_{\max}-b}\operatorname{Cnt}_b+
\sum_{k=3}^{b}2^{b_{\max}-k}\operatorname{Bad}_k.
\tag{DX-R6.4}
\end{gathered}
```
The counts have the exact recurrence
```math
\begin{gathered}
c_{0,0}=1,\quad c_{b,q}=0\text{ outside the legal depth/weight states},\\
c_{b,q}=\mathbf1_{\{0\le q\le\min(b,u),\ nq\ge ub,\ q+n-b\ge u\}}
             (c_{b-1,q}+c_{b-1,q-1})\quad(1\le b\le n),\qquad
\operatorname{Cnt}_b=\sum_q c_{b,q}.
\tag{DX-R6.5}
\end{gathered}
```
Here $c_{b,q}$ is the local count of prefixes legal at every earlier depth.

**Derivation.** Every canonical prefix begins $11$. Parity-cylinder bijectivity
gives exactly $2^{b_{\max}-b}$ representatives of each such length-$b$ prefix in
$\mathscr E_{b_{\max}}$. Extending every legal prefix by both bits proves the recurrence
and partitions the envelope by its first forbidden prefix, giving the identity.

**Bound Result.** **Status: proved (matching entropy rate).** For $1\le b\le n$,
```math
\frac1b\binom b{\lceil bu/n\rceil}\le\operatorname{Cnt}_b.
\tag{DX-R6.6}
```
Uniformly for $u/n$ in a fixed compact subinterval of $(1/2,1)$ as $b\to\infty$,
```math
\log_2\operatorname{Cnt}_b=b\operatorname{Ent}(u/n)+O(\log b).
\tag{DX-R6.7}
```

**Derivation.** Put $q=\lceil bu/n\rceil\le u$. Every weight-$q$ binary word
has a cyclic rotation whose prefixes have at least $qk/b\ge uk/n$ ones:
rotate at a minimum of the cumulative walk with increments $bP_k-q$.
Every rotation orbit has at most $b$ words. Such a rotation also has at most
$u$ ones in every prefix; the remaining-weight lower bound follows from
$uk/n\ge u-n+k$. This proves DX-R6.6. For $0<q<b$, the weight-$q$ term is a
mode of the binomial distribution with parameter $q/b$, giving
$\binom bq\ge2^{b\operatorname{Ent}(q/b)}/(b+1)$.
Combine with DX-R6.2 and $q/b=u/n+O(1/b)$ to obtain DX-R6.7.

**Discussion.** Unresolved pins are candidates, not excluded roots. The bound
supplies neither their nonreturn nor a logarithmic certificate cover. A
dyadic envelope may strictly exceed the actual root interval. Sublinear
growth in its cardinality can still be prohibitive when that cardinality is
exponential in the row parameters. DX-R6.7 is a survivor-count boundary for
the dyadic-envelope prefix relaxation, not a proof-complexity lower bound
or a lower bound for the actual row's narrower root interval.

## DX-R7 — Mechanical-phase ceiling

**Bound Result.** **Status: proved (direct specialization of TRA-PR.3).**
For every legal bridge and every odd phase,
```math
\begin{gathered}
X_t^{\mathrm{odd}}(L)\le2^{L_t}X_t^{\mathrm{odd}}(0),\\
L\in\mathcal Z_{u,z}\Longrightarrow
X_t^{\mathrm{odd}}(L)\le
\left\lfloor2^{L_t}X_t^{\mathrm{odd}}(0)\right\rfloor.
\tag{DX-R7.1}
\end{gathered}
```
The row-only mechanical profile is determined without the tested bridge:
```math
X_0^{\mathrm{odd}}(0)=m_{\mathrm{mech}},\qquad
2^{a_t+1}X_{t+1}^{\mathrm{odd}}(0)=3X_t^{\mathrm{odd}}(0)+1.
\tag{DX-R7.2}
```

**Derivation.** TRA-PR.3 gives
$X^{\mathrm{odd}}(L)=\operatorname{diag}(2^L)\mathsf A_0^{-1}2^{-L}$,
where every entry of $\mathsf A_0^{-1}$ is positive and
$\mathsf A_0^{-1}\mathbf1=X^{\mathrm{odd}}(0)$.
Apply $2^{-L}\le\mathbf1$, then integrality for zeros. The recurrence is the
mechanical odd-step equation. These ceilings can replace DX-R4's coarse
ceilings; the factor-group feasibility proof is unchanged.

**Discussion.** This is an existing positive-kernel bound retained at full
odd-phase resolution, not a new obstruction independent of that kernel.
It remains independent of the other bridge heights and does not supply
transition compatibility between the bounded cylinder domains.

## DX-R8 — Shared-endpoint future connector

**Status: proved.** Use $\operatorname{Pref}_b$ from DX-R6. For a binary
prefix $P$ of length $b$ and weight $q$, write the local aliases
$r_P=\operatorname{ent}(P)$ and $e_P=\operatorname{end}(P)$. Then
```math
T^b(r_P+2^bk)=e_P+3^qk,\qquad
0\le r_P<2^b,\quad0\le e_P<3^q\quad(k\in\mathbb Z_{\ge0}).
\tag{DX-R8.1}
```
For $P,Q\in\operatorname{Pref}_b$,
```math
\begin{gathered}
|P|_1=|Q|_1=q,\quad e_P=e_Q\\
\Longrightarrow\quad
\forall k,j\in\mathbb Z_{\ge0},\quad
T^{b+j}(r_P+2^bk)=T^{b+j}(r_Q+2^bk).
\tag{DX-R8.2}
\end{gathered}
```
Their future canonical-prefix tests agree at each common total depth through
$n$. Thus $(b,q,e_P)$ is an exact future-deadline quotient when the two
prefixes have the same allowed free-quotient set.

**Derivation.** The parity-cylinder affine formula proves the first equality.
Start with $(b,q,r,e)=(0,0,0,0)$. Adding root bit $\beta\in\{0,1\}$ gives
$v=e+\beta3^q$, with $0\le v<2\cdot3^q$. If $v$ is even, the child
endpoint is $v/2<3^q$; if odd, it is $(3v+1)/2\le3^{q+1}-1$.
This proves the endpoint range inductively. Equal $(q,e)$ give identical
states for every shared $k$; determinism gives equal futures and equal
accumulated odd counts at every later depth.

**Discussion.** This transfers future deadline failure, not final periodic
return: distinct roots have different targets in $T^n(x)=x$. Non-dyadic
root intervals may give different allowed quotient sets, which must be
retained when using this connector.

## DX-R9 — Canonical endpoint-fiber width

**Bound Result.** **Status: proved.** For $2\le b\le n$ and feasible weight
$q$, define the following result-local operators; $c_{b,q}$ is DX-R6.5:
```math
\begin{gathered}
\operatorname{Width}_{b,q}
=\sum_{i=0}^{q-1}
\frac{2^{\min(\lfloor in/u\rfloor,b-q+i)}-2^i}{3^{i+1}},\qquad
\operatorname{MultCap}_{b,q}=1+\left\lfloor
\frac{\operatorname{Width}_{b,q}}4\right\rfloor,\\
\mathscr F_{b,q}(e)=\{P\in\operatorname{Pref}_b:|P|_1=q,
\operatorname{end}(P)=e\},\\
\#\mathscr F_{b,q}(e)\le\operatorname{MultCap}_{b,q},\\
\operatorname{States}_b:=\#\{(|P|_1,\operatorname{end}(P)):
P\in\operatorname{Pref}_b\}
\ge\sum_{q:c_{b,q}>0}
\left\lceil\frac{c_{b,q}}{\operatorname{MultCap}_{b,q}}\right\rceil.
\tag{DX-R9.1}
\end{gathered}
```

**Derivation.** List the one-positions of $P$ as $j_0<\cdots<j_{q-1}$.
Legality at depth $j_i$ and the space for the remaining ones give
$i\le j_i\le\min(\lfloor in/u\rfloor,b-q+i)$. Hence
```math
1-(2/3)^q\le\frac{\rho(P)}{3^q}
=\sum_{i<q}\frac{2^{j_i}}{3^{i+1}}
\le1-(2/3)^q+\operatorname{Width}_{b,q}.
\tag{DX-R9.2}
```
For two prefixes in one fiber, the affine equation gives
$r_P-r_Q=(\rho(Q)-\rho(P))/3^q$. All such distinct entrances are
$3\pmod4$, by the mandatory prefix $11$. They therefore occupy an interval
of width at most $\operatorname{Width}_{b,q}$ with spacing at least four.
This proves the fiber bound; partition each weight stratum for the state
lower bound.

**Bound Result.** **Status: proved (near-critical entropy preservation).**
Write the local positive slope gap $s_{n,u}=n/u-\log_2 3$. Then
```math
\operatorname{MultCap}_{b,q}\le1+\frac{b2^{bs_{n,u}}}{12},\qquad
\operatorname{States}_b\ge
\frac{\operatorname{Cnt}_b}{1+b2^{bs_{n,u}}/12}.
\tag{DX-R9.3}
```
Along any sequence of rows and depths with $b\to\infty$, $b\le n$ and
$bs_{n,u}=O(1)$,
```math
\log_2\operatorname{States}_b
=b\operatorname{Ent}(u/n)+O(\log b).
\tag{DX-R9.4}
```

**Derivation.** Dropping the negative summands in the width gives
$\operatorname{Width}_{b,q}\le\frac13\sum_{i<q}2^{is_{n,u}}
\le b2^{bs_{n,u}}/3$. Divide by four for the multiplicity bound and sum
fiber sizes. Under the displayed scaling this loses only $O(\log b)$ bits
relative to $\operatorname{Cnt}_b$; DX-R6.7 and
$\operatorname{States}_b\le\operatorname{Cnt}_b$ give DX-R9.4.

**Discussion.** This is a limitation of merging equal-depth, equal-weight,
equal-endpoint canonical prefixes. It is not a lower bound for variable-time
coalescence, dominance certificates, symbolic family rejection or all methods.
It concerns the dyadic-prefix population, not the actual narrower root interval.

## DX-R10 — Variable-time shared-tail rejection

**Status: proved.** Let $x\in\mathbb Z_{>0}$ have a legal prefix of length
$b$ and odd weight $q$, and let $y=T^b(x)$. For any $d\ge1$ with $b+d\le n$,
write $c=\sum_{j=0}^{d-1}(T^j(y)\bmod2)$. Then
```math
nq-ub<ud-nc
\Longrightarrow n(q+c)<u(b+d)
\Longrightarrow x\text{ cannot realize a canonical zero on row }(n,u).
\tag{DX-R10.1}
```
Consequently, any finite or infinite family of legal arrivals
$(x_i,b_i,q_i)$ at the same integer $y$, with a common witnessed future
$(d,c)$, satisfies
```math
\forall i,\quad b_i+d\le n,\quad nq_i-ub_i<ud-nc
\Longrightarrow\forall i,\quad x_i\text{ fails the canonical lower barrier}.
\tag{DX-R10.2}
```

**Derivation.** The shared integer determines the same $d$ future bits and
therefore the same $c$ future odd steps for each arrival. Rearranging the
strict inequality gives the forbidden prefix count at its own total depth
$b_i+d$. A zero has no such forbidden canonical prefix.

**Discussion.** An arbitrary representative's failure transfers only after
checking the displayed allowance and horizon for every other arrival. The
connector does not prove that a large family reaches one endpoint cheaply;
it does not discard the work needed to construct or pin those arrivals.

**Bound Result.** **Status: proved (long-run ancestral cover).** Let the
following $h,Y,y,d$ be local integer parameters, $h\ge2$, $Y\ge1$:
```math
\begin{gathered}
x_y=2^hy-1\quad(1\le y\le Y),\qquad
y=3^a d,\quad3\nmid d,\qquad y'=2^a d,\\
1\le y'\le y\le Y,\quad3\nmid y',\qquad T^a(x_{y'})=x_y,\\
\#\{y':1\le y'\le Y,\ 3\nmid y'\}=Y-\lfloor Y/3\rfloor.
\tag{DX-R10.3}
\end{gathered}
```
Suppose every representative $x_r$, $1\le r\le Y$, $3\nmid r$, has an
actual lower-barrier failure at depth $F_r\le n$. Then all $x_y$ have a
lower-barrier failure by depth $F_{y'}-a\le n$ and none is a canonical zero.

**Derivation.** The first $a$ steps of $x_{y'}=2^{h+a}d-1$ are odd and give
$T^a(x_{y'})=3^a2^hd-1=x_y$. Their lower-barrier slack is $a(n-u)\ge0$;
a representative's failure cannot occur inside this all-odd prefix.
Subtracting that nonnegative slack from its later failed prefix proves
failure of the corresponding prefix from $x_y$. Removing the multiples
of three counts the representatives. The identity includes $a=0$.

**Discussion.** The condition $3\nmid r$ here concerns the *parameter*, not
the integer $x_r$. An ancestral representative need not be cyclic and may
be divisible by three. Its actual lower-barrier failure must be established;
mere exclusion of that representative as a cycle does not transfer.

## DX-R17 — Physical low-height occupancy and dyadic mass

**Bound Result.** **Status: Proved.** Let $L\in\mathcal L_{u,z}$.
Every physical position has a unique representation $j=j_t+k$,
$0\le t<u$, $0\le k\le g_t$. Define the following operators only
within this result:

```math
\begin{aligned}
\operatorname{EffHt}_L(j_t+k)
&:=\begin{cases}
L_t,&k=0,\\
L_t+1-k,&1\le k\le g_t,
\end{cases}\\
\operatorname{LowPhys}_h(L)
&:=\#\{0\le j<n:\operatorname{EffHt}_L(j)\le h\}
\qquad(h\in\mathbb Z_{\ge0}).
\end{aligned}
\tag{DX-R17.1}
```

Retain the base length defined in
[DXF.C6](../proofs/DX-factor-connector.md#optional-elimination-of-height)
and the unweighted temporal coordinate of
[WFE-W2](../../word-floor-exclusion/results/word-floor-exclusion-results.md#wfe-w2--low-height-mass-identity):

```math
\begin{gathered}
\operatorname{BaseLen}(n,u)
:=\min\{b\in\mathbb Z_{\ge1}:2^b\ge3m_{\mathrm{mech}}+\tfrac12\},
\qquad b:=\operatorname{BaseLen}(n,u),\\
Q_2(L):=\sum_{t=0}^{u-1}2^{-L_t}.
\tag{DX-R17.2}
\end{gathered}
```

For every full-zero profile and every integer $h\ge0$,

```math
\boxed{
L\in\mathcal Z_{u,z}\Longrightarrow
\operatorname{LowPhys}_h(L)
\le h+b+1+\operatorname{rise}(L)
 +(h+b-1)\operatorname{chg}(L).}
\tag{DX-R17.3}
```

Consequently,

```math
\boxed{
L\in\mathcal Z_{u,z}\Longrightarrow
Q_2(L)\le
\bigl(\operatorname{chg}(L)+1\bigr)\operatorname{BaseLen}(n,u)
+\operatorname{rise}(L)+2.}
\tag{DX-R17.4}
```

**Proof.**

1. **Physical state envelope.** Legality and $a_t\le1$ give
   $g_t\le L_t+1$, so $0\le\operatorname{EffHt}_L(j)\le H(L)$.
   At an odd position, (DX-C.2) gives
   $X_{j_t}^{\mathrm{ph}}<2^{L_t+1}m_{\mathrm{mech}}
   <3\cdot2^{L_t}m_{\mathrm{mech}}+1/2$.
   At a subsequent zero position, the physical recurrence gives

   ```math
   X_{j_t+k}^{\mathrm{ph}}
   =\frac{3X_{j_t}^{\mathrm{ph}}+1}{2^k}
   <3\cdot2^{L_t+1-k}m_{\mathrm{mech}}+\tfrac12
   \qquad(1\le k\le g_t).
   \tag{DX-R17.5}
   ```

   Thus every position counted by $\operatorname{LowPhys}_h(L)$ has
   state strictly below $3\cdot2^h m_{\mathrm{mech}}+1/2$.
2. **Integer separation.** Put $\ell=h+b\ge1$. The base-length
   condition gives $2^\ell\ge3\cdot2^h m_{\mathrm{mech}}+1/2$.
   On the full-zero branch the physical states are distinct positive
   integers. If two counted positions had the same length-$\ell$ factor,
   its affine identity would make their nonzero starting-state difference
   divisible by $2^\ell$. Its absolute value is strictly below
   $3\cdot2^h m_{\mathrm{mech}}+1/2\le2^\ell$, a contradiction.
3. **Factor count.** When $\ell<n$, counted positions therefore have
   distinct factors. Apply (DX-R1.1),
   $p_{w(L)}^{\mathrm{cyc}}(\ell)
   \le\ell+1+\operatorname{rise}(L)+(\ell-1)\operatorname{chg}(L)$,
   to prove (DX-R17.3). If $\ell\ge n$, its right side is at least
   $\ell+1\ge n$, while $\operatorname{LowPhys}_h(L)\le n$.
4. **Temporal dyadic mass.** The odd starts form a subset of the
   physical starts. With the following count local to this proof,

   ```math
   \begin{gathered}
   \operatorname{LowOdd}_{<k}(L):=\#\{t:L_t<k\}\qquad(k\ge1),\\
   \operatorname{LowOdd}_{<k}(L)
   \le\operatorname{LowPhys}_{k-1}(L)
   \le k+b+\operatorname{rise}(L)
   +(k+b-2)\operatorname{chg}(L),\\
   Q_2(L)=\sum_{k\ge1}2^{-k}\operatorname{LowOdd}_{<k}(L).
   \tag{DX-R17.6}
   \end{gathered}
   ```

   The last equality is WFE-W2's layer identity, also obtained directly
   from $2^{-L_t}=\sum_{k>L_t}2^{-k}$. Sum the preceding bound and
   use $\sum_{k\ge1}2^{-k}=1$ and $\sum_{k\ge1}k2^{-k}=2$
   to obtain (DX-R17.4).

**Discussion.** This extends DX-R3's odd-start localization to physical
phases and derives an unweighted temporal dyadic-mass bound from DX-R1.
No exposure, minimality, basin bound, or logarithmic-form estimate is a
premise. For rational nonzero-phase profiles, integer separation instead
applies to denominator-cleared states and does not imply (DX-R17.3).
The result does not establish MCC or exclude profiles satisfying its bounds.

The physical count uses a weak effective-height cutoff; WFE-W2's temporal
odd count uses a strict cutoff. The unweighted $Q_2$ here is distinct from
[WFE-W8](../../word-floor-exclusion/results/word-floor-exclusion-results.md#wfe-w8--exact-canonical-root-green-measure-and-sharpened-dyadic-ceiling)'s
weighted $Q_{2,\pi_0}=\sum_t\pi_0(t)2^{-L_t}$, where
$\pi_0(t)=2^{t+U_t}3^{u-1-t}/\rho(w(0))$. Any conversion to an orbit-floor or
basin exclusion requires that result's separate weight and scope bounds.

Sources: [RWZ](../../root-word-zero-exclusion/results/root-word-zero-exclusion-results.md),
[TRA-S105–S106](../../../shared-research/tractable-row-atlas/results/tra-phase-rejection-results.md),
[TRA-S126](../../../shared-research/tractable-row-atlas/results/tra-mcc-results.md),
[WFE-W2 and WFE-W8](../../word-floor-exclusion/results/word-floor-exclusion-results.md),
[DC theory work, Entry 5](../../../descent-completion/work/DC-work-01.md#entry-5--minimality-return-and-factor-bound-overlap).

## DX-R18 — Mechanical-Edit Incidence Packing

**Bound Result.** **Status: Proved; the uniform support consequence
additionally imports CC-R11.**

Define the support cardinality and the theorem-local entropy function by

```math
\begin{gathered}
\sigma(L):=\#\{0\le t<u:L_t>0\},\\
\operatorname{EditEnt}(p):=
\begin{cases}
-2p\log_2p-(1-2p)\log_2(1-2p),&0\le p\le1/3,\\
\log_2 3,&p\ge1/3,
\end{cases}
\qquad 0\log_2 0:=0.
\end{gathered}
\tag{DX-R18.1}
```

**Bound Result. Selected-start lemma.** For every legal $L$, every integer
$\ell\ge1$ with $2\ell<n$, and every nonempty set $\mathcal A$ of physical starts,

```math
\begin{gathered}
\mathcal A\subseteq\mathbb Z/n\mathbb Z,\quad N:=|\mathcal A|,\\
\#\{w(L)[j:j+\ell]:j\in\mathcal A\}=N\\
\Longrightarrow\quad
\boxed{\log_2N\le\log_2(2\ell+1)
 +\ell\operatorname{EditEnt}\!\left(\frac{\operatorname{rise}(L)}N\right).}
\end{gathered}
\tag{DX-R18.2}
```

All factor intervals are cyclic. No integrality or height bound is required
in this lemma.

**Bound Result. Zero-height specialization.** Put

```math
\ell_0:=\min\{\ell\in\mathbb Z_{\ge1}:2^\ell\ge2m_{\mathrm{mech}}\},
\qquad N_{\mathrm{odd},0}:=u-\sigma(L)\ge1.
\tag{DX-R18.3}
```

Then

```math
\boxed{
L\in\mathcal Z_{u,z},\quad2\ell_0<n
\Longrightarrow
N_{\mathrm{odd},0}\le(2\ell_0+1)
2^{\ell_0\operatorname{EditEnt}(\operatorname{rise}(L)/N_{\mathrm{odd},0})}.}
\tag{DX-R18.4}
```

**Bound Result. Physical-low-height specialization.** With DX-R17's
effective-height count and base length, set

```math
h\in\mathbb Z_{\ge0},\qquad
N_h^{\mathrm{ph}}:=\operatorname{LowPhys}_h(L),\qquad
\ell_h^{\mathrm{ph}}:=h+\operatorname{BaseLen}(n,u).
\tag{DX-R18.5}
```

Then

```math
\boxed{
L\in\mathcal Z_{u,z},\quad N_h^{\mathrm{ph}}>0,\quad2\ell_h^{\mathrm{ph}}<n
\Longrightarrow
N_h^{\mathrm{ph}}\le(2\ell_h^{\mathrm{ph}}+1)
2^{\ell_h^{\mathrm{ph}}\operatorname{EditEnt}(\operatorname{rise}(L)/N_h^{\mathrm{ph}})}.}
\tag{DX-R18.6}
```

**Bound Result. Uniform support density.** The imported
[CC-R11 denominator bound](../../../../cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound)
and [RR-R21.1 mechanical numerator ceiling](../../../descent-completion/relative-response/results/relative-response-results.md#rr-r21-logarithmic-matched-continuation-forces-closing)
give

```math
\begin{gathered}
D>\frac{2^n}{1000n^{13.3}},\qquad
\rho(w(0))<\frac u3\,2^n,\\
m_{\mathrm{mech}}<\frac{1000}{3}n^{14.3},\qquad
\ell_0\le\frac{143}{10}\log_2 n+O(1),\qquad
2\ell_0<n\quad(n\text{ sufficiently large}).
\end{gathered}
\tag{DX-R18.7}
```

Uniformly on the common domain,

```math
\boxed{
\exists c>0\ \exists n_0\ \forall(n,u)\ \forall L\in\mathcal Z_{u,z}:
\quad n\ge n_0\Longrightarrow\sigma(L)\ge cu.}
\tag{DX-R18.8}
```

**Proof.**

1. For $d_t=L_{t+1}-L_t$, legality gives $d_t\le a_t\le1$. A positive increment
   deletes the one mechanical zero following that odd phase. A negative
   increment inserts $-d_t$ zeros after the retained mechanical gap. The
   zero total increment gives exactly $\operatorname{rise}(L)$ deletions and
   $\operatorname{rise}(L)$ inserted zeros. Mark each inserted output zero by
   $\mathtt i$, the retained one preceding each deleted zero by $\mathtt d$,
   and every other retained output position by $\mathtt k$. Each of the first
   two marker types has $\operatorname{rise}(L)$ occurrences.

2. At any physical output start, choose the mechanical cursor at the next
   original bit to be consumed. Given its length-$2\ell$ mechanical factor
   and the next $\ell$ output labels, decode $\mathtt i$ by outputting zero and consuming
   no mechanical bit; decode $\mathtt k$ by outputting and consuming one mechanical
   bit; decode $\mathtt d$ by outputting the current mechanical one and consuming it
   together with its following deleted zero. At most $2\ell$ mechanical bits
   are needed. This includes starts inside inserted blocks and windows
   crossing the canonical cut. RWZ-R31a supplies $2\ell+1$ possible mechanical
   factors. Distinct output factors therefore have distinct chosen codes.

3. Let $p=\operatorname{rise}(L)/N$. If $0<p<1/3$, assign label probabilities
   $p,p,1-2p$ and use the uniform distribution on the $2\ell+1$ mechanical-factor values.
   The distinct chosen codes have positive product weights $q_j$ with
   $\sum_jq_j\le1$. Arithmetic-geometric mean gives
   $\log_2N\le N^{-1}\sum_j(-\log_2q_j)$. Each marker belongs to at most $\ell$
   selected windows, so the total count of each edit label is at most
   $\ell\operatorname{rise}(L)$. An edit label costs more than $\mathtt k$ because $p<1-2p$.
   Substitution bounds the mean code cost by
   $\log_2(2\ell+1)+\ell\operatorname{EditEnt}(p)$, proving (DX-R18.2).
   For $p\ge1/3$ use uniform label probabilities; for $p=0$ all labels are
   $\mathtt k$ and $N\le2\ell+1$.
   This product distribution is a counting device, not a claim that
   overlapping observed factors are independent.

4. The $N_{\mathrm{odd},0}$ odd starts with $L_t=0$ are distinct physical starts. On a full
   zero, DX-C.2 places their distinct positive integer states below
   $2m_{\mathrm{mech}}\le2^{\ell_0}$. Equal length-$\ell_0$ factors would make a positive
   state difference, strictly less than $2^{\ell_0}$, divisible by $2^{\ell_0}$.
   Thus those factors are distinct; apply (DX-R18.2). The bound $N_{\mathrm{odd},0}\ge1$
   follows from $L_0=0$. Similarly DX-R17.5 bounds states counted by $N_h^{\mathrm{ph}}$
   strictly below $3\cdot2^h m_{\mathrm{mech}}+1/2\le2^{\ell_h^{\mathrm{ph}}}$.
   The same distinct-factor
   argument gives (DX-R18.6).

5. Divide the numerator ceiling by the CC-R11 denominator bound and use
   $u<n$ to obtain (DX-R18.7). Its constants are uniform in the common
   strip $u<n<2u$. The function $\operatorname{EditEnt}$ is continuous at zero and increasing
   on $[0,1/3]$. Choose a fixed $c\in(0,1/4)$ sufficiently small that
   $(143/10)\operatorname{EditEnt}(c/(1-c))<1$. If $\sigma(L)\le cu$ along arbitrarily large
   zero rows, then $N_{\mathrm{odd},0}\ge(1-c)u$ and $\operatorname{rise}(L)\le\sigma(L)$ give
   $\operatorname{rise}(L)/N_{\mathrm{odd},0}\le c/(1-c)$. The left side of (DX-R18.2) is at least
   $\log_2n+O(1)$, while (DX-R18.7) bounds its right side by
   $[(143/10)\operatorname{EditEnt}(c/(1-c))]\log_2n+O(\log\log n)$.
   The fixed coefficient is below one, a contradiction for sufficiently
   large $n$. This proves the uniform assertion (DX-R18.8).

**Discussion.** The combinatorial estimate does not require a zero.
Its integer-state specializations do. Neither exposure, phase minimality,
maximum height nor a minimum-state root is assumed. The support bound
does not assert existence of zeros or exclude the whole common domain.

Source: [DC theory work, Entry 18](../../../descent-completion/work/DC-work-01.md#entry-18--mechanical-edit-packing-and-exclusion-inside-a-nonempty-root-fiber).
