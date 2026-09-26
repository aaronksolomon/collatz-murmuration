# BEAR2/01 — a uniform rapid-return / exchange alternative

Owner: continuing BEAR2; [primary and BF1–BF3](../../2026-09-25-cr05-BEAR2-01-work.md).  
Created: 2026-09-25 22:25 -07:00 (America/Los_Angeles).  
Status: author-proved BF4–BF6; independent review pending. No canonical IDs or promotion.  
Object and source baseline: unchanged CR03-R1 at `3f09e84da43121ac087f819c1a263f63df805fa4`, with the primary's exact RR-R48/R49/R1 blob pins.  
Scope: a forcing theorem on ALL admitted records in the displayed height-one/quadratic mechanical-root sector, plus a general-height conditional export. It is not another selected example and not full-row exclusion.

## 1. The finite interface and the genuine change

For a positive-rise original record, consecutive rise starts $t_j$ have base heights $b_j$ and temporal spacings $e_j$. Call a link regular exactly when

```math
b_{j+1}=b_j,\qquad e_j\in\{3,4,5\}.
```

Every regular link consists of an observed rise and a nonincreasing unit-drop corridor of at most four edges. It is fixed profile-by-profile within any supplied R1 witness by RR-R48.1. Thus original valley windows lying wholly in these links carry actual integer trajectories by RR-R49.1, although the remaining source may still mix.

Write $R_{\le h}$ for the number of rise starts at base at most $h$, and $E_{\le h}$ for the number of exceptional links beginning at such a base. The primary proves, with $r=19/11$,

```math
T_j=1\ (-4\le j\le0),\quad
T_q=2T_{q-3}+3T_{q-4}+4T_{q-5},\quad
F(q)=(q+1)T_q\le(q+1)r^{q+4}.
\tag{1.1}
```

At ANY $1\le q<u$ with $\lfloor qn/u\rfloor-1\ge1$, every admitted root satisfies

```math
M_\theta(x)\le2^{\lfloor qn/u\rfloor-h-2}
\quad\Longrightarrow\quad
R_{\le h}\le qE_{\le h}+F(q),
\qquad M_\theta(x)=\min(m_{\rm mech},\Lambda x).
\tag{1.2}
```

There is ONE common word budget across all eligible regions and bases. Neither a greedy schedule, a single long island, independent local sources, nor distinctness of arbitrary hidden states is assumed. The strict pressure margin is

```math
2(11/19)^3+3(11/19)^4+4(11/19)^5
=2439723/2476099<1,
\qquad r^2=361/121<3.
\tag{1.3}
```

## 2. BF4 — fragmentation or root growth, with the scale chosen uniformly

Fix constants $C,c>0$, $B,\eta\ge0$, $0<\beta\le1$ and $\lambda_*>0$. Consider any sequence of core records with $u\to\infty$, $n/u\ge\lambda_*$, integer cutoffs

```math
h_u\le\eta\log_2u+o(\log u),\qquad
R_{\le h_u}\ge c u^\beta,
```

and an R1 admission at root $x$ with $M_\theta(x)\le C u^B$. Suppose

```math
\sigma:=\frac{(B+\eta)\log_2(19/11)}{\lambda_*}<\beta.
\tag{BF4-range}
```

**BF4.** For the record/root-independent horizon

```math
q_u=\max\left\{2,\left\lceil
\frac{\log_2(Cu^B)+h_u+3}{n/u}\right\rceil\right\},
```

all sufficiently large such records satisfy $q_u<u$ and

```math
F(q_u)=u^{\sigma+o(1)},\qquad
E_{\le h_u}\ge\frac{R_{\le h_u}-F(q_u)}{q_u}
\ge\frac{c u^\beta}{2q_u}.
\tag{BF4}
```

In the first displayed estimate, equality denotes the safe asymptotic upper exponent: precisely $F(q_u)\le u^{\sigma+o(1)}$, not a claimed matching lower bound.

**Proof.** The chosen horizon has
$q_u(n/u)\ge\log_2(Cu^B)+h_u+3$ unless the maximum takes two, in which case the same inequality still holds. Consequently

```math
\lfloor q_u n/u\rfloor-1
\ge\log_2(Cu^B)+h_u+1,
```

and the modulus premise of (1.2) holds. Also
$q_u\le((B+\eta)/\lambda_*)\log_2u+o(\log u)+O(1)$, so (1.1) gives the asserted upper exponent. It is less than $\beta$; hence $F(q_u)=o(u^\beta)$ and the last inequality follows from (1.2). QED.

Replacing the supplied-root bound by $m_{\rm mech}\le C u^B$ makes this condition simultaneous for ALL candidate roots. Equivalently, if $E_{\le h_u}=o(u^\beta/\log u)$ and $h_u\le\eta\log_2u+o(\log u)$, any sequence of admissions with the displayed low-base rise population must obey

```math
\liminf\frac{\log_2 M_\theta(x)}{\log_2u}
\ge \frac{\beta\lambda_*}{\log_2(19/11)}-\eta.
\tag{BF4-root}
```

When the right side is nonpositive this is not a useful root-growth constraint. This implication is conditional on a low-base rise population; its occurrence at arbitrary global height has not been proved. It does, however, remove the need for one macroscopic regular island: a subcritical aggregate fragmentation budget suffices.

## 3. BF5 — ALL height-one admitted records require many exceptional spacings

Fix $C>0$. Work on arbitrary positive coprime core rows satisfying

```math
m_{\rm mech}\le C u^2.
\tag{BF5-row}
```

For $u$ sufficiently large depending only on $C$, define the integer horizon

```math
q_C(u)=\max\{2,\min\{q\ge1:3^q\ge8Cu^2\}\}.
\tag{BF5-q}
```

Let $\theta$ be ANY original record of maximum height exactly one. Every rise starts at height zero and every cyclic rise spacing is at least two. Let

```math
E(\theta)=\#\{j:e_j=2\text{ or }e_j\ge6\}.
\tag{BF5-E}
```

**BF5 (uniform necessary alternative).** There exists $u_0(C)$ such that, for every row (BF5-row) with $u\ge u_0(C)$ and EVERY height-one original record,

```math
\exists x\in J_\theta:\ \mathscr R^{\rm CR03-R1}(\theta,x)\ne\varnothing
\quad\Longrightarrow\quad
E(\theta)\ge\frac{n}{64q_C(u)}.
\tag{BF5}
```

Thus $E=\Omega_C(u/\log u)$ is unavoidable in this entire admitted height-one sector. In particular, EVERY genuine height-one zero on these rows has this property by R1 soundness. No particular schedule, source face, terminal gap or chosen record per row is assumed. A record violating the explicit eventual inequality has NO admission at any original root.

### Proof: first force the rise population using an already imposed gate

In height one, the effective height of every physical position is at most one. Hence the R1 physical low-height count at cutoff one is $N_1=n$ for EVERY supporting legal profile. Put

```math
b=\min\{j\ge1:2^j\ge3m_{\rm mech}+1/2\},\qquad L=b+1.
```

Under (BF5-row), $L\le2\log_2u+O_C(1)$. For sufficiently large $u$ the horizon $2L<n$ holds, so the already imposed R1 screen RR-SCR.4 gives

```math
n\le(2L+1)2^{L\operatorname{EditEnt}(R/n)}.
\tag{BF5-density-screen}
```

This is the actual SAME supporting profile's screen, not an added zero-only gate. The imported entropy is increasing on $[0,1/3]$ and equals

```math
\operatorname{EditEnt}(p)=-2p\log_2p-(1-2p)\log_2(1-2p)
```

there. At $p=1/32$,

```math
\operatorname{EditEnt}(1/32)
=5/16+(15/16)\log_2(16/15)<7/16.
```

Indeed $\ln(1+1/15)<1/15$ and $\ln2>1/2$ give the strict bound $1/8$ on the second term. If $R/n\le1/32$, the screen's right side is
$O_C((\log u)u^{7/8})=o(u)$, contradicting $n>u$. Thus, uniformly over all these nonempty R1 records,

```math
R>n/32
\tag{BF5-density}
```

for sufficiently large $u$.

### Proof: match the alphabet capacity to the arithmetic scale

The core strip gives $\lambda>\log_2 3$. With $q=q_C(u)$,

```math
2^{\lfloor q\lambda\rfloor-1}>3^q/4
\ge2Cu^2\ge2M_\theta(x).
```

For sufficiently large $u$, $1\le q<u$ and the physical exponent is positive. Hence (1.2) with $h=0$ gives $R\le qE+F(q)$. But

```math
q=2\log_3u+O_C(1),\qquad
F(q)=O_C\!\left((\log u)u^{\sigma_0}\right),\qquad
\sigma_0=\frac{2\log(19/11)}{\log3}<1.
```

The strict inequality follows exactly from $361<363$, not a rounded logarithm. Thus $F(q)\le n/64$ eventually. Combining with (BF5-density) yields (BF5). All cutoffs depend only on $C$ and fixed constants, not the record, root, tuple, source, number of regions or fall positions. QED.

**What is and is not forced.** The conclusion does not demand a long greedy island, a large true variation support, or a particular forbidden motif. It demands a quantified number of departures from the low-capacity hill language. The height-one mechanical branch is absent because its maximum height is zero; the general BF1–BF3 formula is trivial when there are no rises. The model's mechanical branch and trivial-cycle exception are otherwise unchanged. Height-one terminal strata $g=1,2$ are both retained.

## 4. BF6 — rapid two-step returns OR conservative exchange rank

In the same height-one sector, let

```math
R_2=\#\{j:e_j=2\},\qquad L_6=\#\{j:e_j\ge6\}.
```

Use EXACTLY the RR-R48 full-interval residual graph after removing the original locally fixed intervals of RR-R48.1, constant intervals and observed edges. Do not replace it by a punctured support graph or remove additional arithmetically fixed cyclic components without rechecking the statement. Let its conservative cycle rank be $r_{\rm ex}$.

**Geometric transfer.** On every such legal original height-one record,

```math
L_6\le r_{\rm ex}+4.
\tag{BF6-geometry}
```

**Proof.** In a rise interval of spacing at least six, the nonincreasing segment from the rise successor to the next rise start has length at least five and drops from one to zero. Unless an additional original anchor lies strictly inside it, that segment is one residual corridor, not covered by RR-R48.1. Apart from rises and their successors, the original policy adds only the three positions $\{0,1,u-1\}$. Their interiors belong to at most three distinct rise intervals. Therefore, if $k$ residual nonconstant corridors remain, $k\ge L_6-3$.

Every residual nonconstant corridor has full height interval $\{0,1\}$. Its graph is $K_{k,2}$ with isolated vertices treated as usual, and $r_{\rm ex}=(k-1)_+$. Thus $k\le r_{\rm ex}+1$ and $L_6\le r_{\rm ex}+4$. This deliberately safe constant keeps every auxiliary-anchor and terminal split. QED.

Combining $E=R_2+L_6$ with BF5 gives the covering structural alternative

```math
\boxed{R_2+r_{\rm ex}\ge\frac{n}{64q_C(u)}-4}
\tag{BF6}
```

on EVERY R1-admitted height-one record in the stated eventual quadratic row regime, and hence on every hypothetical zero in that sector.

The meaning is precise: rapid two-temporal-step returns between rises, or repeated conservative histogram exchanges across the height-zero/one cut, must grow at least on the $u/\log u$ scale. This is a statement about the ORIGINAL RECORD. A genuine zero remains a point mass; BF6 does not assert that it varies, that the rank is attained, or that a large rank supplies an R1 witness.

## 5. Adversarial boundaries of this particular pressure proof

The exception alphabet is not arbitrary bookkeeping. At the critical weight $t=1/\sqrt3$, the abstract regular-link pressure is

```math
2t^3+3t^4+4t^5=1/3+10/(9\sqrt3)<1.
```

Adding the single length-two decoration instead gives a value above one, since $100>27$. Adding the five length-six decorations also gives a value above one, since $900>507$. Thus blindly allowing either exception type destroys THIS subcritical decorated-language estimate at the quadratic arithmetic scale. This is a method boundary of the deliberately overcounting language, not evidence of a mechanically realizable R1 escape or a theorem that no sharper arithmetic code can handle those types.

A record with many six/seven spacings can geometrically escape BF5 by having $E=R$. That is compatible with HAWK2's proposed adverse family, not a counterexample to BF5. The next obligations are exactly to constrain the two-step-return branch or the high-exchange/long-link branch on the same root and source. High context capacity alone is not full periodic admission.

The growth margin is small: $r^2<3$ is only the rational inequality $361<363$. No practical finite cutoff or small-row exclusion is claimed. The small exact audit supports the code/charging/rank identities; it cannot certify an asymptotic onset or any full R1 witness.

## 6. Prior comparison and downstream tasks

| Payload | Strongest prior / overlap | Actual delta and boundary |
|---|---|---|
| Integer trajectories and same-source cap | RR-R48.1, RR-R49.1 | Imported unchanged. |
| Arbitrary 3/4/5 code | RR-R49.3 greedy 4/5 code | Wider non-greedy class with weaker pressure; removes prescribed schedule. |
| Fragment shielding | RAVN2-E1 and HAWK2-AF2 independently developed the same original-start footprint mechanism | Consolidate the elementary mechanism, not three discoveries; BF3 applies it to specified hill-language exceptions. |
| BF4 general-height export | BF1–BF3; RR-R49.4 | Fragmentation/root-growth alternative without a single long island; low-base rise mass still conditional. |
| BF5 | BF3 plus the already imposed full-height R1 entropy screen | Forces exceptions on ALL height-one admitted records in the quadratic mechanical-root regime; not a selected construction. |
| BF6 | BF5 plus RR-R48 full-interval graph and original auxiliary-anchor policy | Cross-front rapid-return/rank alternative for every record in the covered sector; not actual-variation forcing. |
| General heights, larger root exponents, noncoprime cycles | CR05 open fronts | Not covered by BF5/BF6; BF4 gives the precise conditional interface. |

**A front:** BF6 is the requested record-level dichotomy in a nontrivial scale sector. Attack many rapid two-step returns or the large conservative rank branch without identifying rank with actual mixing. BF4 accepts a proved low-base rise population at general height.

**B front / OTTR3:** audit the pressure and scale margin rather than assume the old greedy language is needed. Seek a stronger code for the two exception types; the displayed above-one pressures locate the first failure of a naive extension.

**C front:** the short-return count is not a new fixed motif list. Determine whether many such actual returns force a decoder composition or a state-scale restriction. Any imported finite ceiling must concern the same actual state.

**Independent reviewers:** BF5's global-screen-to-rise-density argument and BF6's three-auxiliary-anchor accounting are the new vulnerable transfers. Reuse the canonical integer-island proof; no new periodic witness or extra propagation is hidden here.
