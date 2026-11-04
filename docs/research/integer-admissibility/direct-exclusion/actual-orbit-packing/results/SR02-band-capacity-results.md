# SR02 Shared Band Capacity and Canonical Rank

Date: 2026-11-04. Status: canonical integration; destination review recorded in
[CPR1/06](../../../coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-int.md).
This file follows the [results standard](../../../../results-file-standard.md).

## Common Result Context

Use the shortcut map $T(x)=x/2$ for even ordinary integers and
$T(x)=(3x+1)/2$ for odd ones. The target is one positive integer cycle of
least shortcut period $n=10456$, with $u=6597$ odd source states.
Let $m$ be its actual minimum and $c$ its canonical root: the cut at the
maximum of $uj-na_j$, where $a_j$ counts odd inputs before boundary $j$.
All positions and states below belong to this same rotated word.

Imported proved [SRNP-R1/R2/R8](SR01-native-placement-results.md) give:
$m\ge605$, $m\le960407$, $m\le c$, $m\ge c-980$,
$c\equiv7$ or $11\pmod{12}$. Actual proper splits have
$m\to y=m+d\to m$, $d\in4\mathbb Z_{>0}$,
$d<(Q-1)m$, $Q=2^{485}/3^{306}$, and $(Q-1)960407<983$.
In early proper orientations $c=y$; in late proper and full orientations
$c=m$. All orientations are retained; $c$ is not a bound on every state.
Actual odd states are distinct and prime to three.

Put $D=2^n-3^u>0$, $\eta=D/3^u$, $\varepsilon=n-u\log_2 3>0$.
For the canonical odd positions $p_j$ set

```math
b_j=\lfloor nj/u\rfloor,\quad d_j=b_j-p_j\ge0,\quad
r_j=nj-ub_j,\quad s(j)=u-r_j,\quad
q_j=2^{b_j}/3^{j+1},\quad C=\sum_{j=0}^{u-1}3^{u-1-j}2^{b_j}.
\tag{SRBC-CTX.1}
```

The ranks $s(j)$ permute $1,\ldots,u$. The same SRNP imports give

```math
C/D<960484,\quad 0<\eta<1/604,\quad
\Delta_C=\sum_jq_j(1-2^{-d_j}),\quad c=C/D-\Delta_C/\eta.
\tag{SRBC-CTX.2}
```

The bound on $\eta$ follows from SRNP's
$\lceil(3^u-2^u)/D\rceil=605$; no external cycle bound is used.

<a id="srbc-r1"></a>
## SRBC-R1 — Shared source and image capacity

**Status:** Proved. **Bound Result.** Let $I=[m,2m)$,
$h=\#\{\text{odd cycle sources }x\ge2m\}$, and let $L_b$ count cyclic
windows of $b$ odd-to-odd transitions all of whose $b+1$ states lie in $I$.
For $1\le b<u$,

```math
u-(b+1)h\le L_b<\frac{m}{3^{b+1}}+\frac{4(b+1)}3.
\tag{SRBC-R1}
```

**Proof.** An internal odd transition $x'=(3x+1)/2^e$ has $e=1$ or $2$;
$e\ge3$ would put $x'<m$. Its endpoints force the map

```math
F_m(x)=\begin{cases}(3x+1)/2,&m\le x<(4m-1)/3,\\
(3x+1)/4,&(4m-1)/3\le x<2m.\end{cases}
\tag{SRBC-R1.1}
```

In coordinates $t=x-m$, a lift is
$G(t)=(m+1+3t)/2$ for $t<(m-1)/3$, and
$G(t)=(3m+1+3t)/4$ otherwise, extended by $G(t+m)=G(t)+m$.
The branches agree at their common threshold; the period seam has a
positive jump of $1/4$. Thus $G$ is strictly increasing, right-continuous
and degree one, and $F_m$ is injective and preserves circular order.

If $g_j=e_j-1$, then $\sum_{j<k}g_j=\lfloor G^k(t)/m\rfloor$.
For $0\le t<m$, each such floor changes at most once, because
$G^k(0)\le G^k(t)<G^k(0)+m$. Hence the first $b$ floors partition $I$
into at most $b+1$ half-open word cells $J_w$; no word recurs in separated
cells since its cumulative-floor vector is coordinatewise nondecreasing.

Write $\ell_w=|J_w|$, $E_w=\sum e_j$, $M_w=2^{E_w+1}$.
Native admission, including the last endpoint's oddness, is one class
modulo $M_w$. In a half-open interval it has at most
$K=\lceil\ell_w/M_w\rceil$ representatives. Among consecutive progression
indices at most $K-\lfloor K/3\rfloor$ are prime to three. Therefore

```math
N_w<\frac{2\ell_w}{3M_w}+\frac43,\qquad
\frac{\ell_w}{M_w}=\frac{|F_m^b(J_w)|}{2\cdot3^b}.
\tag{SRBC-R1.2}
```

The latter equality uses the branch derivative $3^b/2^{E_w}$.
Images of the disjoint cells are disjoint inside $I$, so their lengths
sum to at most $m$. Summing proves the strict upper bound. Each high
state spoils at most $b+1$ cyclic windows, proving the lower bound.
For maximal low-band episodes of lengths $\ell_i$ when $0<h<u$,
$L_b=\sum_i(\ell_i-b)_+$; this retains actual temporal overlap.

<a id="srbc-r2"></a>
## SRBC-R2 — High visits charge the same canonical numerator

**Status:** Proved. **Bound Result.** On the full target domain,

```math
m\le c\le915263,\qquad h\ge889.
\tag{SRBC-R2}
```

For an actual proper split additionally

```math
d\le936,\qquad y\le916199.
\tag{SRBC-R2.1}
```

**Proof, canonical transfer.** Write $S_j=\sum_{t<j}2^{p_t}/3^{t+1}$.
Affine composition gives
$X_j=(3^j/2^{p_j})(c+S_j)$ and
$0\le S_j<u(1+\eta)/3<2203$.
A clean slot ($d_j=0$) therefore satisfies
$X_j<2^{r_j/u}(c+2203)$. If also $X_j\ge2m$ and $m\ge c-g$,
its rank satisfies

```math
s(j)<u\log_2\frac{c+2203}{c-g}.
\tag{SRBC-R2.2}
```

For an advanced slot ($d_j\ge1$) of rank $s$,

```math
q_j(1-2^{-d_j})\ge q_j/2
=\frac1{12}2^{(s+j\varepsilon)/u}
>\frac1{12}+\frac{\log2}{12u}s.
\tag{SRBC-R2.3}
```

Also $\log2>56/81$, by the first two terms of
$2\int_0^{1/3}(1-t^2)^{-1}dt$. When all clean high slots have ranks
in $1,\ldots,32$, at least $k=h-32$ high advanced slots have distinct
ranks at least 33. For any positive integer lower bound $k$ on that count,

```math
\Delta_C> A(k):=\frac{k}{12}+\frac{7k(k+65)}{243u}.
\tag{SRBC-R2.4}
```

This prices those slots once. No product or earlier defect charge is added.

**Proof, bootstrap from adopted bounds.** At $b=5$, the adopted
$m\le960407$ gives $L_5<1325+314/729$, hence $h\ge879$.
If $c\ge925000$, use $g=980$ in (SRBC-R2.2). Since
$\log(1+x)<x$ and
$6597\cdot81\cdot3183<33\cdot56\cdot924020$,
all clean high ranks are at most 32. At least 847 high slots are advanced,
so $\Delta_C>847/12$ and
$c<960484-604(847/12)=917851+2/3<925000$, a contradiction.
Thus $c<925000$, in particular $m\le c\le933143$.
This analytic bootstrap replaces the older coordination finite-cap dependency;
it claims no independent new loss or optimized bound.

**Proof, shared-image refinement and one feedback.** Using the deliberately
weaker intermediate cap $933143$, SRBC-R1 gives
$L_5<1288+23/729$, hence $h\ge885$.
For proper splits,
$983\cdot933143<956\cdot960407$ gives $d<956$ and therefore $d\le952$.
All branches consequently satisfy $m\ge c-952$.
If $c\ge914000$, (SRBC-R2.2) confines clean high ranks to 32, since
$6597\cdot81\cdot3155<33\cdot56\cdot913048$.
Taking $k=853$,

```math
604A(853)-44999=\frac{2835162}{4809213}>0.
\tag{SRBC-R2.5}
```

Thus $c<915485$, and $c\equiv7,11\pmod{12}$ gives $c\le915479$.
The other case $c<914000$ already satisfies that cap.
Apply SRBC-R1 once to $m\le915479$:
$L_5<1263+584/729$, so $h\ge889$. Keeping the same $g=952$ and
threshold $914000$, take $k=857$ to obtain

```math
604A(857)-45219=\frac{3119586}{4809213}>0.
\tag{SRBC-R2.6}
```

Therefore $c<915265$ and its native residue gives $c\le915263$.
Finally $983\cdot915263<940\cdot960407$ implies $d\le936$;
$y=m+d\le916199$. No cap on the peak follows.

<a id="srbc-r3"></a>
## SRBC-R3 — Pointwise canonical and correction interface

**Status:** Proved. For this same ordered canonical word, define
$\theta_j=2^{p_j}/3^{j+1}$, $S_j=\sum_{i<j}\theta_i$, and
$\phi(x)=\log(1+1/(3x))$. Then

```math
X_j=\frac{c+S_j}{3\theta_j},\quad
\phi(X_j)=\log\frac{c+S_{j+1}}{c+S_j},\quad
\Delta_C=\sum_j(q_j-\theta_j).
\tag{SRBC-R3}
```

Membership in a numerical cell is exactly
$L\le X_j<R\iff3L\theta_j\le c+S_j<3R\theta_j$.

**Proof.** Substitute the affine expression for $X_j$ and
$S_{j+1}-S_j=\theta_j$; also $\theta_j=q_j2^{-d_j}$.
Consecutive odd indices telescope to one logarithmic ratio. A wrapping
interval is split at the canonical cut. Even boundary anchors still use
their actual shortcut positions. The identities hold for positive rational
affine profiles as well; they are no additional integrality charge.

## Open boundary and source map

The capacity counts eligible integer candidates, not their compatibility at
all native joins. The cap and high-visit floor do not exclude the row.
The reviewed Q5-R control shows that the explicitly weakened rational
all-parsing model remains nonempty; its exact omitted integer predicates
are preserved in the integration disposition, not imported as native feasibility.

Sources: [QUARTZ2/04](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-work.md),
[band v2](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/band-source-v2.md),
[band v3](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/band-source-v3.md),
[gap/feedback review](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/gap-feedback-review.md),
[final assembly review](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/final-assembly-review.md).
SRBC-R3: [TOPAZ2/05 §§2.2–4](../../../coordination/rounds/sr02/2026-11-02-sr02-TOPAZ2-05-work.md)
and [QUARTZ's independent review](../../../coordination/rounds/sr02/2026-11-02-sr02-QUARTZ2-05-files/late-topaz-review.md).
The analytic bootstrap and actual destination statements receive separate
review in CPR1/06. Intermediate cap/count versions are absorbed, not added.
