# MAPLE02 / 10 — independent audits of CI-r1 and ASH02-TRC1

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 04:39 UTC / 2026-10-06 21:39 PDT.
- Reviewer role: **internal MAPLE02 helper, independent noncoauthor reviewer** of the proposed main proof. This is not a new FR02 identity, claim, reservation, or publication authority.
- Owning lineage: MAPLE02, immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Objects reviewed: MAPLE02-CI-r1 clock-interior corridor lemma; ASH02-TRC1, equations TRC.3–TRC.18.
- Method: analytic verification of the supplied derivations and directly needed primary sources. No numerical research run, enumeration, mathematical experiment, or remote mutation.
- Overall disposition: **CI-r1 accepted at the scope stated below. ASH02-TRC1 accepted with a correction to TRC.16's sufficiency wording and explicit seam conventions.**

## 1. Source pins

All paths below are under `docs/research/integer-admissibility/coordination/rounds/fr02/`.

| Source | Immutable blob | Role in this review |
| --- | --- | --- |
| `2026-10-06-fr02-ASH02-10-int.md` | `426ec6389264e3ee6ffe7eed1e834a3642fc4f8e` | TRC.3–TRC.18 audit object |
| `2026-10-06-fr02-PINE02-08-int.md` | `59c4ff512269991b7d611c90d42ed8c94be39191` | C24–C26, bounded excess and selected fixed-aggregate packet |
| `2026-10-06-fr02-PINE02-07-work.md` | `a4cde5f77c483b84dfc5db606cb79ebb48b294c2` | M22–M23, exact future cylinders and ambient CRT scope |
| `2026-10-06-fr02-ASPEN02-10-rev.md` | `44730f818ef5cd107b7a8f3692adfe46098996f8` | ARR8 mechanical-cell and one-progression capacity bounds |
| `2026-10-06-fr02-PINE02-06-work.md` | `f15bab7f5ad032eb66dbd7fc5f5a79eb1434e9df` | RD3 original compulsory packet before the excess split |
| `2026-10-06-fr02-ELM02-15-work.md` | `60754329a0951774ae0ecd6c0b602df64bdf3282` | Translated endpoint corridors and bounded edge displacement |
| `2026-10-06-fr02-WILLOW02-08-work.md` | `9eb21bb668c298e8306cf1ada170d83353c6c812` | Endpoint-weight scale cone and bounded endpoint edge strip |

The pinned PINE07, PINE08, and ASPEN10 dependencies for the TRC review were read at main commit `281422c746bf100696bf757f5d9bf127bd87b7a0`. The additional CI comparison sources were read from main with the exact blobs recorded above. The review does not infer additional claims merely from a source's publication or review-status label.

## 2. Shared conventions and target hypotheses

Use the genuine fixed-row FR02 target and its canonical root:

```math
A_t=\frac{3^t}{2^{B_t}},\qquad
w_t=\frac1{\Lambda A_t},\qquad
W=\sum_{0\le t<u}w_t=\frac{3\delta x}{\Lambda},
\qquad \Lambda=1+\delta.
```

The target supplies $g_0=0$, hence $e_0=1$, and the licensed bounds include
$W>6\cdot10^9$ and $1<\Lambda<1+2^{-40}$. Canonical nonroot weights satisfy
$0<w_t<1$. For nonroot indices the genuine corridors are strict:

```math
A_tx<X_t<\Lambda A_tx.
```

At the terminal root, retain the chronological lift:

```math
X_u=x,\quad L_u=q_u=0,\quad A_u=\Lambda^{-1},\quad w_u=1.
```

Thus $A_u$ must not be replaced by canonical $A_0=1$ in a reset-to-reset scale. When needed for a block reaching past the root, use

```math
A_{u+j}=A_j/\Lambda,\qquad w_{u+j}=\Lambda w_j,\qquad X_{u+j}=X_j.
```

All packet shares in this receipt are **canonical source-weight shares** divided by $W$. They are not logarithmic closure shares and do not add the next endpoint's weight as a new source contribution.

## 3. Independent audit of MAPLE02-CI-r1

### 3.1 Exact margins — accepted

Define

```math
P_t=\sum_{0\le j<t}w_j,\qquad
R_t=\sum_{t\le j<u}w_j.
```

The affine prefix identity gives exactly

```math
X_t-A_tx=\frac{P_t}{3w_t},\qquad
\Lambda A_tx-X_t=\frac{R_t}{3w_t},\qquad
P_t+R_t=W.
```

Since $g_0=0$,

```math
w_0=\Lambda^{-1},\qquad w_1=\frac2{3\Lambda}.
```

For every $t\ge2$, therefore,

```math
P_t\ge\frac5{3\Lambda}>\frac32.
```

The last strict inequality uses $\Lambda<10/9$, which is licensed by the stronger target bound.

### 3.2 Uniform coarse-defect corridor inclusion — accepted

Fix an actual start $t\ge2$ with $R_t\ge7$ and a legal nonroot endpoint carrier $s$. Put

```math
c=\frac{A_s}{A_t}=\frac{w_t}{w_s},\qquad
Y_D=c(X_t+1)+D-1,\qquad \frac12\le D<2.
```

Direct substitution yields

```math
3w_s(Y_D-A_sx)
=P_t+3\bigl[w_t+(D-1)w_s\bigr],
```

```math
3w_s(\Lambda A_sx-Y_D)
=R_t-3\bigl[w_t+(D-1)w_s\bigr].
```

For nonroot $t,s$, the perturbation satisfies

```math
-\frac32
<3\bigl[w_t+(D-1)w_s\bigr]
<6.
```

Consequently every such $D$ gives

```math
A_sx<Y_D<\Lambda A_sx.
```

This is uniform over the full coarse defect interval. It does not assert that each candidate is an odd integer, realizes a prescribed positive word, or has a compatible chronological attachment.

### 3.3 Clock trimming and root exclusion — accepted

The set $\{t<u:R_t<7\}$ is a terminal suffix. If nonempty, its total canonical weight is its first tail sum, which is strictly less than seven. Thus deleting its intersection with a packet costs less than seven.

Deleting reset starts with $t<2$ costs less than one. On the original nonroot-valley interpretation this bound is immediate. Even if the root were included, canonical $g_0=0$ prevents $t=1$ from being a valley, so at most one early reset would be deleted.

For an actual renewal block with $s=t+r+\ell$, let $D_{\rm actual}\in[1/2,2)$ be its PINE defect. Its exact block weight is

```math
\sum_{j=t}^{s-1}w_j
=3\bigl[w_t+(D_{\rm actual}-1)w_s\bigr].
```

The inherited bounds $r\le47$, $\ell\le90$ give $r+\ell\le137<u$, hence $s<2u$. If $s\ge u$, the chronological extension has $w_s<\Lambda$, and

```math
R_t\le\sum_{j=t}^{s-1}w_j
<3(1+\Lambda)<7.
```

This contradicts the retained condition $R_t\ge7$. Every retained actual block therefore ends at a strictly nonroot index $s<u$, including exclusion of the terminal root endpoint $s=u$.

The proof order should be: trim the source packet; use this lifted block-weight argument to exclude the terminal root; then invoke the nonroot endpoint-corridor lemma.

### 3.4 Retained mass and displayed residues — accepted

PINE RD3 supplies one original packet $\mathcal P$ with

```math
\frac{W(\mathcal P)}W>\frac1{35\,145\,000}.
```

The union of the two deletions costs less than eight absolute units of canonical weight. Since $W>6\cdot10^9$,

```math
W(\mathcal P_{\rm int})
>\frac{W}{35\,145\,000}-8
>\frac{W}{37\,000\,000}.
```

The packet retains its fixed height, zero-run length, positive-run length, incoming mechanical factor, outgoing bit, and incoming multi-change predicate. PINE's bound $0\le Q\le37$ remains applicable. One fixed-excess subpacket consequently satisfies

```math
\frac{W(\mathcal P_{{\rm int},Q})}{W}
>\frac1{1\,406\,000\,000}.
```

The inherited one-progression bound $W_\chi/W<3\cdot2^{-32}$ remains valid under further restriction. Since

```math
3\cdot1\,406\,000\,000
=4\,218\,000\,000
<2^{32},
```

the same selected packet occupies at least two displayed shallow residues.

This is an occupancy statement about displayed residue progressions, not an automatic proper-decoder assertion after accumulated conditioning. A subsequent binary split by the future mechanical total preserves an interior packet, but the resulting halved mass floor alone no longer proves that the selected branch has two displayed residues.

### 3.5 Strongest-prior and scope assessment

ELM15 already pulls the end corridor back to a translated start corridor. WILLOW08 bounds the resulting edge strip on a scale-restricted carrier and explicitly leaves open whether sparse actual representatives lie in that strip.

CI-r1 adds a compulsory actual-start subpacket obtained by a bounded absolute canonical-weight deletion. At every retained start, the entire coarse defect strip clears both endpoint boundaries. This does not require WILLOW's $c>1/64$ hypothesis.

The supported conclusion is:

> On the retained compulsory actual-start carrier, endpoint Archimedean corridor membership cannot further prune the coarse defect strip $D\in[1/2,2)$.

Future-word realizability, rounded-endpoint integrality, low lifts of the actual word cylinders, cross-occurrence order and overlap, and any independent same-witness transfer remain outside this lemma. In particular, no independent ICO transfer or common cyclic accommodation is proved.

## 4. Independent audit of ASH02-TRC1

### 4.1 TRC.3–TRC.8: mechanical aggregate and carrier — accepted

For $d=r+\ell<u$, the mechanical total has the two admissible values

```math
C_d\in\left\{
\left\lfloor\frac{dz}{u}\right\rfloor,
\left\lceil\frac{dz}{u}\right\rceil
\right\}.
```

With positive-word excess $Q$, total positive exponent $E=2\ell+Q$, start height $h$, and next-reset height $h'$, telescoping gives

```math
E=\ell+C_d+h-h',\qquad
h'=h+C_d-\ell-Q.
```

The binary refinement of PINE's selected fixed-$Q$ packet has canonical share greater than $1/2\,671\,020\,000$. On that branch,

```math
q_s=q_t+dz-C_du,
```

```math
J_s-J_t=d\frac zu-\ell-Q,
\qquad
\frac{A_s}{A_t}
=\frac{3^{r+\ell}}{2^{r+2\ell+Q}}.
```

The chronological root convention in section 2 is essential if $s=u$. Replacing $A_u$ by $A_0$ would introduce an incorrect factor of $\Lambda$.

### 4.2 TRC.9–TRC.12: spacing, normalization, and capacity — accepted

ARR8's fixed mechanical-cell estimate is

```math
\frac{W_S}{W}
<\frac{\Lambda2^{-h}}W+\frac{2^{33}}M
```

for one state progression of spacing $M$ in that cell. Its normalization is consistent with the canonical source weights used by TRC.

For each fixed positive exponent word of total $E$, marginalizing the next zero-run length leaves one odd start-core class modulo $2^{E+1}$. Therefore

```math
X+1=2^{r+1}a
```

places the start state in one class modulo

```math
M=2^{r+E+2}.
```

In a literal 2-adic equality, the exceptional infinite-zero continuation can be excluded; it is absent from the positive integer setting and has no effect on this capacity bound.

There are exactly

```math
K_{\ell,Q}=\binom{\ell+Q-1}{Q}
```

positive words. Applying the progression estimate to their classes gives

```math
\frac{W(\mathcal P_Q)}W
<K_{\ell,Q}\left(2^{-32-h}+2^{31-r-E}\right).
```

The first-term simplification uses the licensed inequality $W/\Lambda>2^{32}$. Further conditioning cannot increase the weight carried by any one progression.

### 4.3 TRC.13: the selected-packet $K=1$ consequence — accepted

If $K_{\ell,Q}=1$ and $r+E\ge62$, the capacity is at most $3\cdot2^{-32}$, while

```math
\frac{W(\mathcal P_Q)}W>\frac1{1\,335\,510\,000},
\qquad
3\cdot1\,335\,510\,000
=4\,006\,530\,000<2^{32}.
```

Thus the selected heavy fixed-aggregate packet satisfies

```math
K_{\ell,Q}=1\quad\Longrightarrow\quad r+E\le61.
```

Here $K=1$ holds exactly when $Q=0$ or $\ell=1$. The argument uses the pre-mechanical-total-split mass floor, TRC.1. It is inherited by a later branch because the aggregate parameters remain fixed; it is not a universal restriction on all occurrences with $K=1$.

### 4.4 TRC.14–TRC.18: rounded graph — formulas accepted, existential wording corrected

For genuine consecutive reset endpoints, PINE supplies

```math
Z_s=cZ_t+D,\qquad Z_j=X_j+1,\qquad \frac12\le D<2.
```

The next reset has $Z_s\equiv0\pmod4$. Hence

```math
[cZ_t+1/2,cZ_t+2)
```

contains at most one candidate endpoint. For

```math
\theta=\left\{\frac{cZ_t}{4}\right\},
```

the interval contains a multiple of four exactly when

```math
\frac12<\theta\le\frac78.
```

Whenever a genuine occurrence with the prescribed aggregate exists, its endpoint is consequently forced to be

```math
Z_s=4\left\lceil\frac{cZ_t}{4}\right\rceil.
```

**Required correction to TRC.16:** the gate is sufficient for a multiple of four to occur in the coarse bounded-defect interval. It is not sufficient for existence of the specified positive word or a genuine next reset with that aggregate. Suitable wording is:

> The bounded-defect interval contains a candidate reset endpoint exactly when the gate holds. Every genuine occurrence lies in this gate and has the indicated unique endpoint.

The dyadic expression is correct:

```math
\theta
=\left\{\frac{3^{r+\ell}a}{2^{E+1}}\right\},
\qquad Z_t=2^{r+1}a,\quad a\text{ odd}.
```

### 4.5 Strict-relaxation counterexample and density qualification

Take $r=\ell=1$, $E=3$, hence $Q=1$. The gate becomes

```math
\frac12<\left\{\frac{9a}{16}\right\}\le\frac78.
```

It admits odd cores

```math
a\equiv1,3,5\pmod{16}.
```

But after the first zero edge the state is $6a-1$, and the stipulated positive exponent three gives

```math
X_s=\frac{9a-1}{4}.
```

The outgoing reset condition $X_s\equiv3\pmod4$ requires

```math
9a-1\equiv12\pmod{16},
\qquad a\equiv5\pmod{16}.
```

Thus the coarse gate strictly contains the genuine word cylinder, even in this one-edge example. This is a symbolic local counterexample to sufficiency, not a proposed FR02 cycle.

For $E\ge3$, multiplication by the odd numerator permutes odd classes modulo $2^{E+1}$, and exactly $3/8$ of those classes satisfy the gate. The qualification $E\ge3$ is necessary: at $E=2$, the fraction is $1/2$.

The exact future cylinders lie inside the coarse gate. Their densities therefore cannot be multiplied as independent restrictions.

## 5. Final review disposition

CI-r1 correctly turns the earlier bounded edge-strip observation into a uniform endpoint-corridor inclusion statement on a compulsory trimmed actual-start packet. The selected fixed-excess packet retains two displayed shallow residues.

ASH02-TRC1 correctly supplies a necessary deterministic rounded endpoint graph, the exact dyadic cylinder spacing, and the selected-packet sparse-aggregate capacity restriction. Its rounded gate remains a strict relaxation of the genuine aggregate language.

Neither audit supplies a future-word integer construction, an independent order/overlap transfer, or a common cyclic attachment. Those remain explicit frontiers of the reviewed statements.
