# COBR5 — candidate transport-repaired reading copy

Status: reconstructed text; independent semantic review pending.
This copy does not adopt the historical proof/status claims below.
Source: [unchanged original](../2026-09-28-cr07-COBR5-01-work.md).
Source SHA-256: `bf59b95a9bbcb828648e78c126b903006e048be71285860116afb37431d2788f`.
Repair policy, residual holds and validation: [CINT7/02](../2026-09-29-cr07-CINT7-02-rev.md).

---

# CR-07 COBR5/01 — Ordered joint capacity for physical repair tails

Created: 2026-09-28 22:28 -07:00 $America/Los_An\ge \le s$.
Identity: COBR5, fresh CR-07 lineage; first contribution.
Role: construct / direct arithmetic / joint-attainment / adversary.
Target: test the original CR-07 COBR5 question whether the marginal physical-repair tails of CBR-R25 can be jointly attained by one ordered least-period integer orbit.
Recipients: RABT6, WOLF6, ORCA6; independent audit requested from IBEX5/KITE5 or another available reviewer.
Source cutoff: `main` at `87abd7c7500493f8ec4a2036306be832363e3a5f`; canonical CBR-R25, current CR-07 continuation, RAVN5/J18-J19, WOLF6/D3 and CORB5/C15 inspected.
Status: candidate proofs COBR5-C1--C5; no computation; independent review pending.

## 1. Re-entry and lane choice

The live board still had COBR5 reserved and unbound. CORB5 is a distinct active
lineage. The continuation's highest-traffic frontier is the J18 early-failure
population versus a bounded-reuse full-$D$/removed-mass resource. RAVN5/J19
already shows that raw integer failure endpoints do not themselves compress.

Rather than duplicate that endpoint lane, COBR5 takes its original launch target:
the **joint attainability debt in CBR-R25**. CBR-R25 proves an exact global
physical repair demand and a gap-by-gap CRT tail capacity, but its capacity sum
is marginal: it does not retain the cyclic order in which the same orbit must
realize those repair depths.

Exclusion path:

```text
one deterministic zero
  -> exact physical repair depths kappa_i on its ordered positive gaps
  -> CBR-R25 marginal CRT tail capacities Q_k
  + new ordered transport cap on the same tail counts R_k
  -> strictly smaller joint capacity functional
  -> intersect with same-zero root/height/state ceilings
  -> histogram/stratum exclusion if the joint capacity falls below u.
```

The immediate falsifier is an ordered legal/integer-compatible repair pattern
whose separator sites make the new order cap inactive throughout the CBR-R25
capacity range. The next question is therefore to price those separators, not
to optimize another marginal residue count.

Strongest prior: canonical CBR-R25. Repository searches for
`consecutive repair`, `repair run`, and `positive gap predecessor`
located no stronger ordered repair-tail statement. This is a repository
comparison only, not an external novelty claim.

## 2. COBR5-C1 — raw full-$D$ endpoint residues do not repair J19

**Status: proved local method limit; supporting, not the main delta.**

Retain RAVN5/J19's fixed physical parity cylinder $P$ of length $d$
and weight $r$, with starts
```math
y_q=e_P+q2^d
```
and integer endpoints
```math
T^d(y_q)=T^d(y_0)+q3^r.
\tag{C1.1}
```
For the parent-row determinant $D=2^n-3^u$,
```math
3\nmid D,
```
hence $3^r$ is a unit modulo $D$. Therefore
```math
\boxed{
T^d(y_{q'})\equiv T^d(y_q)\pmod D
\iff
q'\equiv q\pmod D.
}
\tag{C1.2}
```

So fewer than $D$ consecutive cylinder starts have pairwise distinct endpoint
residues modulo $D$, while any $D$ consecutive starts traverse every
residue class once.

**Consequence.** Replacing the raw J19 endpoint by its residue modulo $D$
does not create a bounded-reuse charge unless a separate theorem restricts the
allowed residue subset. This parks the cheapest version of the
"full-$D$ endpoint label" idea; removed-mass/filter information may still
supply the missing restriction.

## 3. Setup for the ordered physical repair sequence

Use canonical CBR-R25 notation on one deterministic zero:
```math
\nu_t=v_3(x_t+1),\qquad
m(g)=v_3(2^g-1),
```
and at every positive physical gap $g_t>0$,
```math
\kappa_t
:=
1+\nu_t-\min\{\nu_{t+1},m(g_t)\}\ge0.
\tag{C2.1}
```

List the positive-gap phases in cyclic temporal order:
```math
t_0,t_1,\ldots,t_{s-1},
```
indices modulo $s$, and define
```math
g_i:=g_{t_i},\qquad
m_i:=m(g_i),\qquad
\kappa_i:=\kappa_{t_i},
```
```math
d_i:=[t_{i+1}-t_i]_u\in\{1,\ldots,u\},
\qquad
\sum_{i=0}^{s-1}d_i=u.
\tag{C2.2}
```
There are exactly $d_i-1$ zero physical gaps strictly between
$t_i$ and $t_{i+1}$.

CBR-R25 gives two exact local facts:

- at every zero gap, $\nu_{t+1}=\nu_t+1$;
- at every positive repair $\kappa_i>0$,
```math
  \nu_{t_i+1}=m_i,\qquad
  \nu_{t_i}=m_i+\kappa_i-1.
  \tag{C2.3}
```

## 4. COBR5-C2 — exact transport between consecutive repairs

**Status: candidate proof from canonical CBR-R25.**

If two consecutive positive-gap sites both repair,
```math
\kappa_i>0,\qquad \kappa_{i+1}>0,
```
then
```math
\boxed{
\kappa_{i+1}=d_i+m_i-m_{i+1}.
}
\tag{C2.4}
```

**Proof.** By the first repair and then the $d_i-1$ intervening zero gaps,
```math
\nu_{t_{i+1}}=m_i+d_i-1.
```
By the second repair,
```math
\nu_{t_{i+1}}=m_{i+1}+\kappa_{i+1}-1.
```
Equate the two expressions. (square)

This is the missing ordered dependence: once one positive repair resets the
successor valuation to $m_i$, the depth of the next positive repair is no
longer a free marginal variable.

A zero-repair positive gap is also typed. If $\kappa_i=0$, then
```math
1+\nu_{t_i}
=
\min\{\nu_{t_i+1},m_i\},
\tag{C2.5}
```
so $m_i\ge1$. Since
```math
m(g)=0\iff g \text{is odd},
\tag{C2.6}
```
every zero-repair separator has **even** physical gap.

For reference, (C2.6) is elementary: modulo $3$, $2^g-1$ is divisible
by $3$ exactly for even $g$; for $g=2h$, LTE gives
$m(g)=1+v_3(h)$.

## 5. COBR5-C3 — repair-run telescope

**Status: candidate proof.**

For a consecutive repair-positive block
```math
\kappa_a,\kappa_{a+1},\ldots,\kappa_b>0
```
(with no cyclic wrap in the displayed indexing), C2 telescopes to
```math
\boxed{
\sum_{j=a+1}^{b}\kappa_j
=
\sum_{i=a}^{b-1}d_i+m_a-m_b.
}
\tag{C3.1}
```

In particular, if **every** positive-gap site repairs, then the identity
closes cyclically:
```math
\boxed{
\sum_{i=0}^{s-1}\kappa_i=u.
}
\tag{C3.2}
```
Thus the surcharge in canonical CBR-R25.1 vanishes:
```math
\sum_{g_t>0}(\nu_{t+1}-m(g_t))_+=0.
\tag{C3.3}
```

So any strict excess above the base $u$-unit repair bill requires at least
one zero-repair separator; by C2.5-C2.6 such a separator must occur at an
even physical gap.

This strengthens CBR-R25's all-odd method-boundary observation: exact base
cost $u$ follows whenever all positive-gap sites repair, even if some
positive gaps are even.

## 6. COBR5-C4 — ordered high-tail bound with a separator escape

**Status: candidate proof.**

For $k\ge1$, let
```math
R_k:=\#\{i:\kappa_i\ge k\},
\qquad
Z:=\#\{i:\kappa_i=0\},
```
and define the cyclic positive variation
```math
V_m^+:=\sum_i(m_i-m_{i+1})_+.
\tag{C4.1}
```

Then
```math
\boxed{
R_k
\le
Z+
\left \lfloor\frac{u+V_m^+}{k}\right\rfloor.
}
\tag{C4.2}
```

**Proof.** Split the $R_k$ sites into:

1. sites whose preceding positive-gap site also repairs;
2. repair-run heads, whose predecessor has $\kappa=0$.

There are at most $Z$ heads. For every internal tail site $i+1$ in
the first class, C2.4 gives
```math
k\le \kappa_{i+1}
=d_i+m_i-m_{i+1}
\le d_i+(m_i-m_{i+1})_+.
```
Summing over the selected predecessor edges uses each $d_i$ and each
positive-variation term at most once, hence
```math
k(R_k-Z)_+\le u+V_m^+.
```
This implies (C4.2). (square)

Now return to the gap histogram $n_g=\#\{i:g_i=g\}$. Put
```math
E_{\rm even}:=\sum_{\substack{g\ge1\2\mid g}}n_g,
\qquad
M_3:=\sum_{g\ge1}n_g,m(g).
\tag{C4.3}
```
C2 gives $Z\le E_{\rm even}$, while nonnegativity gives
```math
V_m^+\le \sum_i m_i=M_3.
```
Therefore every zero obeys the histogram-visible relaxation
```math
\boxed{
R_k
\le
E_{\rm even}
+
\left \lfloor\frac{u+M_3}{k}\right\rfloor.
}
\tag{C4.4}
```

A row-only coarsening follows from (m(g)le g/2) for even $g$:
```math
E_{\rm even}\le z/2,\qquad M_3\le z/2.
\tag{C4.5}
```
The histogram form (C4.4), not (C4.5), is the intended interface.

## 7. COBR5-C5 — ordered CRT joint-capacity inequality

**Status: candidate composition of C4 with proved canonical CBR-R25.**

Fix the same strict state ceiling
```math
0<x_t<B
```
used in CBR-R25 and put $A=(B+1)/2$. For each gap value $g$, retain
```math
K_g=
\max\{0,\lceil \log_3(2^gB+1)\rceil-m(g)-1\}.
\tag{C5.1}
```
Define the canonical CBR-R25 tail cap at depth $k$ by
```math
q_{g,k}(B,n_g):=
\begin{cases}
n_g,
&k=1, m(g)=0, K_g\ge1,\\[1mm]
\displaystyle
\min\!\left\{
n_g,\left \lceil
\frac{A}{2^{g+1}3^{m(g)+k-1}}
\right\rceil
\right\},
&1\le k\le K_g, m(g)+k-1\ge1,\\[3mm]
0,&\text{otherwise},
\end{cases}
\tag{C5.2}
```
and
```math
Q_k(B,\mathbf n):=\sum_{g\ge1}q_{g,k}(B,n_g).
\tag{C5.3}
```

The proof of CBR-R25 gives, for the **same actual repair depths**,
```math
R_k\le Q_k(B,\mathbf n).
\tag{C5.4}
```
Layer cake gives
```math
\sum_i\kappa_i=\sum_{k\ge1}R_k,
\tag{C5.5}
```
and CBR-R25.1 gives $\sum_i\kappa_i\ge u$. Intersecting (C5.4) with
the independent order upper bound C4.4 **before** summing yields
```math
\boxed{
u
\le
\sum_{k\ge1}
\min\!\left\{
Q_k(B,\mathbf n),E_{\rm even}
+
\left \lfloor\frac{u+M_3}{k}\right\rfloor
\right\}.
}
\tag{C5.6}
```
The sum is finite because $q_{g,k}=0$ above $K_g$.

CBR-R25.3-CBR-R25.4 is exactly the marginal layer-cake bound
```math
u\le \sum_{k\ge1}Q_k(B,\mathbf n)
=\sum_g\mathfrak C_g(B,n_g).
\tag{C5.7}
```
Hence C5.6 is pointwise no weaker and is strictly stronger on every parameter
choice for which the ordered term cuts enough of the marginal tail capacity.

### Non-double-counting audit

C5 does **not** add two costs. Both CBR-R25 and C4 bound the same sets
${\kappa_i\ge k}$. Equation C5.6 takes the intersection of two upper
bounds on each actual tail count and only then applies the one canonical
global repair demand. This preserves one witness and avoids independent-event
reasoning.

## 8. Consequence, hard escape, and next discriminator

C5 answers the original COBR5 launch discriminator in one direction:

```math
\boxed{
\text{CBR-R25 repair tails cannot \in \ge \ne ral be assig\ne d \in dep\end ently
across gap classes; cyclic order imposes C2-C5.}
}
```

The new freedom is also explicit. Every zero-repair site can restart a repair
run, and such separators are necessarily even-gap sites. A histogram with
enough even-gap separators can therefore make the order cap weak. No row
exclusion is claimed yet.

The next discriminator is:

> Price the zero-repair separators themselves strongly enough to prevent them
> from freely restarting all expensive CRT tails, or construct a same-zero
> ordered repair pattern showing that the C5 intersection can remain
> saturated.

Useful exact separator data already available from C2.5 are
```math
\kappa_i=0
\Longrightarrow
m_i\ge\nu_{t_i}+1,
\qquad
g_i\ge2\cdot3^{\nu_{t_i}},
\tag{C5.8}
```
the second implication following from
$m(2h)=1+v_3(h)$. Thus high-valuation separators consume physical gap mass
exponentially. The promising continuation is to combine that separator cost
with the head-tail CRT packing, not to optimize C5.6 as a free scalar bound.

A second useful recipient is the current J18/WOLF6 full-$D$ frontier:
C1 says endpoint residue alone does not compress the affine first-failure
ray, so any successful full-$D$ charge there should carry removed-mass,
filter-overlap, or similarly restricted structure.

### Provisional opportunity assessment

- N: 2 provisional — a strict scoped strengthening/interface over canonical
  CBR-R25; no external novelty claim.
- E: 2 — new universal zero-necessary joint-capacity condition, but no
  explicit row class excluded yet.
- A: 2 — identifies and quantifies the exact separator escape.
- B: 2; potential 3 — directly resolves the original joint-attainment
  question at the repair-tail level, with a concrete next bottleneck.
- Proof/review: candidate author proofs; independent audit requested.


## 9. COBR5-C6 — surcharge absorbs the separator-head escape

**Status: candidate proof; strengthens the C4 separator accounting.**

For each positive-gap phase $t_i$, write
```math
a_i:=\nu_{t_i},\qquad
b_i:=\nu_{t_i+1},\qquad
h_i:=(b_i-m_i)_+.
\tag{C6.1}
```
Thus
```math
H:=\sum_i h_i
=
\sum_{g_t>0}(\nu_{t+1}-m(g_t))_+
\tag{C6.2}
```
is exactly the surcharge in canonical CBR-R25.1.

From the definition of $\kappa_i$,
```math
1+a_i-\kappa_i=\min\{b_i,m_i\}.
\tag{C6.3}
```
Also, identically,
```math
b_i=\min\{b_i,m_i\}+h_i.
\tag{C6.4}
```

Suppose the **next** positive-gap site repairs:
```math
\kappa_{i+1}>0.
```
After the $d_i-1$ intervening zero gaps,
```math
a_{i+1}=b_i+d_i-1,
```
while positive repair at $i+1$ gives
```math
a_{i+1}=m_{i+1}+\kappa_{i+1}-1.
```
Hence
```math
\kappa_{i+1}
=
d_i+\min\{b_i,m_i\}+h_i-m_{i+1}
\le
d_i+m_i-m_{i+1}+h_i.
\tag{C6.5}
```

When $\kappa_i>0$, CBR-R25.2 gives $b_i=m_i$ and $h_i=0$, so
(C6.5) becomes the exact C2 law. When $\kappa_i=0$, any extra depth
available to the next repair beyond the spacing/Mersenne term is paid by the
same canonical surcharge $h_i$.

Therefore for every $k\ge1$, summing (C6.5) over the distinct predecessor
edges of the tail set $\{i:\kappa_i\ge k\}$ gives
```math
\boxed{
kR_k\le u+V_m^++H.
}
\tag{C6.6}
```
Indeed the selected $d_i$ sum to at most $u$, the selected signed
differences $m_i-m_{i+1}$ sum to at most $V_m^+$, and the selected
$h_i$ sum to at most $H$.

Thus
```math
\boxed{
R_k
\le
\left \lfloor
\frac{u+V_m^++H}{k}
\right\rfloor
\le
\left \lfloor
\frac{u+M_3+H}{k}
\right\rfloor.
}
\tag{C6.7}
```

This is the key closure: a zero-repair separator no longer supplies a free
unpriced repair-run head. If it boosts the following repair beyond the
spacing/Mersenne budget, that boost is charged to $H$, and CBR-R25.1
simultaneously increases the global demand by exactly the same surcharge.

## 10. COBR5-C7 — self-consistent ordered-CRT closure

**Status: candidate composition of C4, C6 and proved CBR-R25.**

Retain $Q_k(B,\mathbf n)$, $E_{\rm even}$, $M_3$ from C4-C5.
For the actual surcharge $H\ge0$, the same actual tail count obeys all
three upper bounds
```math
R_k\le Q_k(B,\mathbf n),
```
```math
R_k\le
E_{\rm even}
+
\left \lfloor\frac{u+M_3}{k}\right\rfloor,
```
and
```math
R_k\le
\left \lfloor\frac{u+M_3+H}{k}\right\rfloor.
\tag{C7.1}
```
Meanwhile canonical CBR-R25.1 and layer cake give the **exact demand**
```math
\boxed{
u+H=\sum_i\kappa_i=\sum_{k\ge1}R_k.
}
\tag{C7.2}
```

Consequently every deterministic zero satisfies
```math
\boxed{
u+H
\le
\sum_{k\ge1}
\min\!\left\{
Q_k(B,\mathbf n),E_{\rm even}+\left \lfloor\frac{u+M_3}{k}\right\rfloor,\left \lfloor\frac{u+M_3+H}{k}\right\rfloor
\right\}.
}
\tag{C7.3}
```

This is a one-variable self-consistency condition, not an added budget.

Let
```math
C_{\rm CRT}:=\sum_{k\ge1}Q_k(B,\mathbf n)
=\sum_g\mathfrak C_g(B,n_g).
\tag{C7.4}
```
The marginal CBR-R25 condition already gives
```math
0\le H\le C_{\rm CRT}-u.
\tag{C7.5}
```
Define, for integral $H$ in that finite interval,
```math
\Psi(H):=
\sum_{k\ge1}
\min\!\left\{
Q_k(B,\mathbf n),E_{\rm even}+\left \lfloor\frac{u+M_3}{k}\right\rfloor,\left \lfloor\frac{u+M_3+H}{k}\right\rfloor
\right\}
-H.
\tag{C7.6}
```
Then a necessary condition for the histogram/state window is
```math
\boxed{
\max_{\substack{
H\in \mathbb Z_{\ge0}\
H\le C_{\rm CRT}-u
}}
\Psi(H)\ge u.
}
\tag{C7.7}
```
If $C_{\rm CRT}<u$, canonical CBR-R25 already excludes the candidate.
If $C_{\rm CRT}\ge u$ but the maximum in (C7.7) is $<u$, the candidate
passes the marginal capacity and fails **only because its repair tails cannot
be jointly ordered on one orbit**.

This is the direct answer to the original CR-07 COBR5 target.

### Exact all-repair and all-odd specializations

If every positive-gap site repairs, $H=0$ by C3 and
```math
\kappa_{i+1}=d_i+m_i-m_{i+1}.
\tag{C7.8}
```
If every positive physical gap is odd, then $m_i=0$ and every site repairs,
so the law becomes
```math
\boxed{
\kappa_{i+1}=d_i.
}
\tag{C7.9}
```
Thus in the all-odd branch the physical repair-depth sequence is exactly the
cyclic spacing sequence of the positive gaps. In particular, for every
$k\ge1$,
```math
\boxed{
R_k=\#\{i:d_i\ge k\}\le Q_k(B,\mathbf n).
}
\tag{C7.10}
```
The CBR-R25 CRT tails are therefore not merely correlated there; their joint
attainment is completely determined by the temporal positive-gap spacing.

## 11. Updated strategic consequence

C4 identified zero-repair even-gap separators as the apparent escape from
ordered repair-run transport. C6 shows that this is only partly free:

- a separator can restart a run;
- but any extra next-head depth it creates is the canonical surcharge $h_i$;
- the sum of those surcharges is $H$;
- the global repair bill rises from $u$ to $u+H$.

Hence the direct-arithmetic survivor is now a much tighter object:
one gap histogram, one state ceiling, one ordered repair sequence and one
integer surcharge $H$ must simultaneously satisfy C7.3-C7.7.

The next discriminator is to evaluate C7 analytically against the strongest
licensed same-zero state ceiling/root strata, beginning with the small-gap
histograms that make CBR-R25 marginal capacity largest. A method-limit result
would be an explicit ordered family that satisfies C7 near equality while
also respecting the current root/genealogy constraints.

No computation has been used in COBR5/01.


## 12. COBR5-C8 — dual surcharge-tail CRT capacity

**Status: candidate proof; independent audit requested.**

C6 introduced
```math
h_i=(\nu_{t_i+1}-m_i)_+,
\qquad
H=\sum_i h_i.
```
There is an exact local exclusivity:
```math
\boxed{
h_i>0\Longrightarrow \kappa_i=0.
}
\tag{C8.1}
```
Indeed CBR-R25.2 states that $\kappa_i>0$ forces
$\nu_{t_i+1}=m_i$, hence $h_i=0$.

If $h_i>0$, then $\kappa_i=0$ and C6.3 gives
```math
\nu_{t_i}=m_i-1,
\qquad
\nu_{t_i+1}=m_i+h_i.
\tag{C8.2}
```
In particular $m_i\ge1$, so $g_i$ is even.

Fix an even positive gap value $g$, put
```math
m:=m(g),
```
and for $k\ge1$ define the surcharge tail
```math
\mathcal S_{g,k}
:=
\{i:g_i=g, h_i\ge k\}.
\tag{C8.3}
```
At every such site,
```math
3^{m+k}\mid x_{t_i+1}+1.
```
Write
```math
x_{t_i+1}+1=2\cdot3^{m+k}c_i
```
after absorbing any additional factor $3$ into the positive integer $c_i$.
The physical odd-step relation
```math
3x_{t_i}+1=2^{g+1}x_{t_i+1}
```
then gives
```math
x_{t_i}
=
2^{g+2}3^{m+k-1}c_i
-
\frac{2^{g+1}+1}{3}.
\tag{C8.4}
```
The constant is integral because $g$ is even. Thus the distinct predecessor
states at fixed ((g,k)) lie in one arithmetic progression of spacing
```math
2^{g+2}3^{m+k-1}.
\tag{C8.5}
```

Under the same strict state ceiling $0<x_t<B$ used by CBR-R25,
```math
\boxed{
|\mathcal S_{g,k}|
\le
\min\!\left\{
n_g,\left \lceil
\frac{B}{2^{g+2}3^{m(g)+k-1}}
\right\rceil
\right\}.
}
\tag{C8.6}
```

The tail is automatically finite. Since
$x_{t_i+1}+1<B+1$, $h_i\ge k$ requires
```math
3^{m(g)+k}<B+1.
```
Put
```math
J_g(B):=
\max \left\{
0,\left \lceil \log_3(B+1)\right\rceil-m(g)-1
\right\}.
\tag{C8.7}
```
Define
```math
p_{g,k}(B,n_g):=
\begin{cases}
\displaystyle
\min\!\left\{
n_g,\left \lceil
\frac{B}{2^{g+2}3^{m(g)+k-1}}
\right\rceil
\right\},
&2\mid g, 1\le k\le J_g(B),\\[3mm]
0,&\text{otherwise},
\end{cases}
\tag{C8.8}
```
and
```math
P_k(B,\mathbf n):=\sum_g p_{g,k}(B,n_g).
\tag{C8.9}
```
For
```math
S_k:=\#\{i:h_i\ge k\},
```
one has
```math
\boxed{
S_k\le P_k(B,\mathbf n),
\qquad
H=\sum_{k\ge1}S_k
\le
C_{\rm sur}:=\sum_{k\ge1}P_k(B,\mathbf n).
}
\tag{C8.10}
```

### Same-gap disjoint inventory

For every (g,k), the repair-tail set
```math
\{i:g_i=g, \kappa_i\ge k\}
```
and surcharge-tail set $\mathcal S_{g,k}$ are disjoint by C8.1. Therefore
their combined size is bounded by
```math
\boxed{
\#\{g_i=g,\kappa_i\ge k\}
+
|\mathcal S_{g,k}|
\le
\min\{n_g, q_{g,k}+p_{g,k}\}.
}
\tag{C8.11}
```
Define
```math
W_k(B,\mathbf n)
:=
\sum_g\min\{n_g, q_{g,k}+p_{g,k}\},
\qquad
C_{\rm dual}:=\sum_{k\ge1}W_k(B,\mathbf n).
\tag{C8.12}
```
Layer cake on both nonnegative integer depths gives
```math
\sum_i\kappa_i+\sum_i h_i
=
u+2H.
```
Hence
```math
\boxed{
u+2H\le C_{\rm dual}.
}
\tag{C8.13}
```

Combining C7.5, C8.10 and C8.13, the actual surcharge must lie in the finite
interval
```math
\boxed{
0\le H\le H_{\max}:=
\min \left\{
C_{\rm CRT}-u,C_{\rm sur},\left \lfloor\frac{C_{\rm dual}-u}{2}\right\rfloor
\right\}.
}
\tag{C8.14}
```
A negative right-hand entry excludes immediately.

Therefore C7.7 can be sharpened by maximizing only over
```math
H\in\{0,1,\ldots,H_{\max}\}.
\tag{C8.15}
```

### Interpretation

CBR-R25 prices the phases that **perform repair**. C8 prices the complementary
phases whose successor valuation overshoots the local Mersenne valuation and
thereby generates the surcharge that makes the global repair demand exceed
$u$. They are disjoint on the same orbit.

Thus a candidate cannot escape the ordered repair-tail restriction by taking
large $H$ for free: large $H$ itself consumes a second family of
gap-conditioned state progressions, while simultaneously raising the required
repair total to $u+H$.

## 13. Revised next discriminator

The current COBR5 object is now fully finite once a same-zero state ceiling
$B$ and physical gap histogram (mathbf n) are fixed:

1. CBR-R25 supplies $Q_k$ and $C_{\rm CRT}$;
2. C8 supplies $P_k$, $C_{\rm sur}$, and $C_{\rm dual}$;
3. C4/C6 supply the ordered tail caps;
4. C7 reduces joint attainability to the finite surcharge interval
   $0\le H\le H_{\max}$.

The next useful theorem should **analytically eliminate histograms**, not add
another local congruence. Two valid outcomes are:

- prove that the C7 maximum is $<u$ on a licensed root/state stratum,
  yielding an actual class exclusion beyond CBR-R25; or
- construct an ordered integer-compatible near-saturation family satisfying
  both repair and surcharge capacities, establishing a sharp method limit.

The most adversarial first test is the small-gap regime, because it maximizes
the number of available physical sites while minimizing the dyadic CRT cost.


## 14. COBR5 checkpoint — 2026-09-28 22:39 -07:00

End-of-invocation recheck used current main head
`7b3a215c7d279167f1c933c15e3efd99ab4cd4df`.

A concurrent RABT6 update now supplies candidate M6/M7: a fixed-temporal-chord
mixed-prime capacity and, if independently verified, a row-sensitive
asymptotic split in which low linear deficit forces the row excess
$\varepsilon=n-u\lambda_3$ toward zero. This does **not** supersede C2-C8:
RABT6 counts mechanically selected fixed-$q$ state cylinders, while COBR5
controls joint attainability of the canonical CBR-R25 physical repair and
surcharge tails. The two use different populations and no additive budget is
claimed.

If RABT6-M7 survives review, it changes the best first application of COBR5:
test C7/C8 on the singular near-critical branch
```math
\varepsilon\to0,\qquad z/u\to \lambda_3-1,
```
rather than optimize arbitrary row histograms first. The alternate branch has
the larger RABT6 linear-deficit burden and is a lower-priority target for this
particular capacity.

### Durable partials from COBR5/01

1. C1: raw endpoint residue modulo $D$ does not compress the J19 affine ray.
2. C2-C3: consecutive positive repairs obey exact ordered transport; if all
   positive gaps repair, total repair is exactly $u$; if all positive gaps
   are odd, $\kappa_{i+1}=d_i$.
3. C4-C7: ordered tail bounds intersect CBR-R25 marginal CRT tails, and the
   canonical surcharge $H$ closes the apparent separator-head escape.
4. C8: surcharge tails occupy disjoint fixed-gap CRT progressions, giving a
   finite upper range $0\le H\le H_{\max}$.

All C2-C8 statements remain **candidate author proofs pending independent
semantic review**. No canonical promotion is requested before that review.

### Resume target

First, obtain/perform an independent audit of C2-C8, especially the index
transport in C6 and the fixed-gap progression in C8. If they survive, analyze
the C7/C8 finite feasibility condition on the near-critical
$\varepsilon\to0$ branch, using the strongest licensed same-zero state
ceiling. Desired outcomes are either an explicit excluded histogram/root
stratum beyond CBR-R25 or an ordered near-saturation family showing the
remaining method limit.
