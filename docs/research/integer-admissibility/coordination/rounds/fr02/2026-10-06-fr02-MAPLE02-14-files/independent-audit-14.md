# MAPLE02 / 14 — independent audit of renewal-chain corridor inclusion and the selected length cap

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 05:08 UTC / 2026-10-06 22:08 PDT.
- Reviewer role: **internal MAPLE02 helper, independent noncoauthor reviewer** of both candidates. No new FR02 identity, reservation, or claim is made.
- Owning lineage: MAPLE02, immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Objects reviewed: CI-r2 for successive actual renewal endpoints; its four-pair and seven-pair applications; the analytic improvement of the selected heavy positive-run bound to $\ell_*\le67$.
- Disposition: **accepted with the explicit selected-population, root-seam, and overlapping-chain qualifications below**.
- Resources: analytic reasoning and source inspection only. No mathematical enumeration, numerical research run, or remote mutation.

## 1. Source pins and review scope

All source paths are under `docs/research/integer-admissibility/coordination/rounds/fr02/`.

| Source | Exact blob | Publication or inspected commit | Input used |
| --- | --- | --- | --- |
| `fr02-direct.md` | `c58ea2b48bbd69749294a8dd021af32f78776170` | Current repaired runtime; unchanged pinned direction | FR02-T1/T2 canonical exponent and height relations; licensed target and root range |
| `2026-10-06-fr02-PINE02-04-work.md` | `e2752d7e3b69f93f885c32562420c5a06dc79ed9` | Directly read primary source | Actual renewal defect in $[1/2,2)$ and chronological root endpoint convention |
| `2026-10-06-fr02-MAPLE02-10-work.md` | `00bb31b924b93cd583c2e61e8b2c594e10b56afb` | `b61f9d38ec3b94407722c00ac7c16bc8bedae979` | Independently audited CI-r1 exact clock margins |
| `2026-10-06-fr02-MAPLE02-11-work.md` | `3221aadc05c17afb33c8d1525c7a60adcbe3989d` | `39ec924182003fe72884c36de74de57f493b6ef0` | Directly read PC-r1 prefix-capacity theorem |
| `2026-10-06-fr02-ASPEN02-12-work.md` | `f061f2dad585bed9a1c15f21e59cbe29f6845738` | `8507f0429355798f4a794bd333dd52b4ebb6ea7b` | ARR10 actual heavy population, original matching, and earlier-label inventory |
| `2026-10-06-fr02-MAPLE02-13-work.md` | `04bf9251dfa5f5343d5703bdf3febde2796d7b60` | `72e3e48ddc1d4121f0f049b1209c03a6a0923c2e` | Directly read same-family PC/CI transfer and untrimmed high-excess matching |
| `2026-10-06-fr02-MAPLE02-13-files/independent-audit-13.md` | `2178fcbd0a47424d9c466ff59a1ff82bbe047a5e` | `72e3e48ddc1d4121f0f049b1209c03a6a0923c2e` | Verified published noncoauthor receipt for the inherited matching input |
| `2026-10-06-fr02-ASPEN02-13-work.md` | `fb85285a371a89f0198e21088cece11fd7423996` | `d00002738cf6c9a0ea9f0b72a45abc57de1bc760` | Directly read ARR11.1/ARR11.6 and explicit identification of the same selected population |
| `2026-10-06-fr02-WILLOW02-08-work.md` | `9eb21bb668c298e8306cf1ada170d83353c6c812` | Previously directly read primary source | Ownership of the scale-cone population and its coupled aggregate inequality |

This review uses the independently checked conservative ARR10 matching constants. It does not need or newly audit ASPEN13's stronger weighted-matching calculation.

The full genuine target is retained: all licensed root intervals, all sixteen surviving S129 head classes, and the full positive exponent alphabet. No root-minimum assumption, binary alphabet restriction, determinant primality, or head-to-bulk selector is introduced.

## 2. Canonical root is a reset: exact source proof

FR02-T1 gives $1<n/u<2$. FR02-T2 supplies

```math
B_t=\lfloor tn/u\rfloor-L_t,\qquad
e_t=B_{t+1}-B_t\ge1,\qquad
L_0=L_u=0,\qquad L_t\ge0.
```

At the first edge,

```math
e_0=\lfloor n/u\rfloor-L_1=1-L_1\ge1.
```

Thus $L_1=0$, $e_0=1$, and $g_0=e_0-1=0$. At the final edge,

```math
\lfloor (u-1)n/u\rfloor=n-2,
\qquad
e_{u-1}=2+L_{u-1}\ge2,
\qquad
g_{u-1}=1+L_{u-1}\ge1.
```

Therefore the canonical root is a reset endpoint. FR02-T3 also explicitly records the terminal gap bound $G=g_{u-1}\ge1$. This proof uses the licensed canonical coordinate relations, **not** an assumption that the chosen root is a minimum.

## 3. CI-r2: arbitrary finite renewal depth

Write

```math
w_j=\frac1{\Lambda A_j},\qquad
P_t=\sum_{0\le j<t}w_j,\qquad
R_t=\sum_{t\le j<u}w_j.
```

The exact margins are

```math
X_t-A_tx=\frac{P_t}{3w_t},\qquad
\Lambda A_tx-X_t=\frac{R_t}{3w_t}.
```

Since $e_0=1$,

```math
w_0=\Lambda^{-1},\qquad
w_1=\frac2{3\Lambda},\qquad
t\ge2\Longrightarrow P_t\ge\frac5{3\Lambda}>\frac32.
```

All canonical nonroot weights lie strictly between zero and one. Let $v_0=t$ be an actual nonroot reset start with $t\ge2$, and let $v_1,v_2,\ldots$ be its successive actual reset endpoints in chronological order.

### 3.1 First-root exclusion without a time horizon

Suppose the first canonical root endpoint occurs at $v_j=u$. Its chronological weight is $\widehat w_u=1$; all earlier endpoint weights are less than one. The actual PINE defects satisfy $D_i\in[1/2,2)$.

Telescoping the normalized actual renewal equations gives

```math
R_t
=3\left[
w_t+\sum_{i<j}D_iw_{v_i}+(D_j-1)\cdot1
\right]
<3\bigl[1+2(j-1)+1\bigr]
=6j.
```

Consequently, for any integer $m\ge1$,

```math
\boxed{
R_t\ge6m+1
\quad\Longrightarrow\quad
v_1,\ldots,v_m<u.
}
```

The argument requires no bound on the temporal distance to these endpoints and no upper bound on the intervening renewal lengths. The canonical root-reset proof ensures that a first-root endpoint cannot be skipped by this chronological sequence.

### 3.2 Every coarse defect vector clears every endpoint corridor

Keep the actual phase, height, and homogeneous scale chain, with

```math
c_i=\frac{A_{v_i}}{A_{v_{i-1}}}
=\frac{w_{v_{i-1}}}{w_{v_i}}.
```

For arbitrary real $D_1,\ldots,D_m\in[1/2,2)$, define candidates by

```math
\widetilde Z_0=X_t+1,
\qquad
\widetilde Z_i=c_i\widetilde Z_{i-1}+D_i,
\qquad
\widetilde X_i=\widetilde Z_i-1.
```

At endpoint $v_j$, the normalized perturbation is exactly

```math
T_j
=3\left[
w_t+\sum_{i<j}D_iw_{v_i}+(D_j-1)w_{v_j}
\right].
```

The candidate lower and upper margins are

```math
3w_{v_j}(\widetilde X_j-A_{v_j}x)=P_t+T_j,
```

```math
3w_{v_j}(\Lambda A_{v_j}x-\widetilde X_j)=R_t-T_j.
```

Once the first-root argument has established nonroot endpoints,

```math
-\frac32<T_j<6j.
```

The lower bound uses nonnegativity of every intermediate $D_iw_{v_i}$ and $D_j-1\ge-1/2$. The upper bound uses $D_i<2$ and all endpoint weights below one. Therefore

```math
\boxed{
t\ge2,\quad R_t\ge6m+1
\Longrightarrow
A_{v_j}x<\widetilde X_j<\Lambda A_{v_j}x
\quad(1\le j\le m)
}
```

for every real defect vector in the coarse box.

### 3.3 Pointwise chain scope

This proves endpoint-corridor inclusion along each retained actual phase chain, anchored at its actual initial state. It does not assert that arbitrary defects are integers, are positive-word realizable, or satisfy all intermediate-state corridors.

Chains from different starts can overlap. The pointwise conclusion does **not** permit independent simultaneous defect-vector assignments to a shared phase. If two candidate paths reach the same actual phase, their assigned state values must agree; the corridor inequalities do not establish that agreement.

No sum of chain weights across different starts is used below. Thus overlap does not invalidate the trimming or matching count, but remains a genuine constraint on any later simultaneous construction.

## 4. Uniform bad-set weight and low-state count

For $m\ge1$, define the bad set among nonroot canonical phases:

```math
\mathcal B_m
=\{0<t<u:\ t<2\ \text{or}\ R_t<6m+1\}.
```

The tail-clock condition selects a terminal suffix whose total canonical weight is strictly less than $6m+1$. Among nonroot phases the early condition adds at most phase one, of weight less than one. Hence

```math
W(\mathcal B_m)<6m+2.
```

At height $h\le9$,

```math
w_t
=2^{-h-q_t/u}\Lambda^{t/u-1}
>\frac1{1024\Lambda}.
```

Therefore the bad low-state count satisfies

```math
N_{\rm bad}(m)<1024\Lambda(6m+2).
```

Let $A_m=1024(6m+2)$. Whenever $A_m(\Lambda-1)<1$, integrality gives

```math
\boxed{N_{\rm bad}(m)\le A_m.}
```

The target bound $\Lambda-1<2^{-40}$ verifies this condition for both applications below. This is one global count of the bad low-state set; there is no additional factor for endpoint role, height, mechanical cell, or future aggregate.

In an endpoint-disjoint matching, each bad vertex belongs to at most one matched pair. Deleting all pairs incident to a bad vertex consequently removes at most $N_{\rm bad}(m)$ pairs.

## 5. Four repeated-label pairs with thirteen-renewal corridor inclusion

Start from ARR10's original endpoint-disjoint matching of at least $3{,}366{,}553$ actual pairs. Set $m=13$. Then

```math
A_{13}=1024(6\cdot13+2)=81{,}920.
```

After deletion, at least

```math
3{,}366{,}553-81{,}920=3{,}284{,}633
```

pairs remain. ARR10's earlier-start label inventory is at most $1{,}094{,}240$, and

```math
3{,}284{,}633
>3\cdot1{,}094{,}240
=3{,}282{,}720.
```

Thus four retained pairs share one earlier-start aggregate

```math
(h,\chi_{55},r,\ell_*,Q,C).
```

Both endpoints of each pair have $t\ge2$ and $R_t\ge79$. At each of these eight actual starts, all first thirteen renewal endpoints are nonroot, and every coarse real defect vector passes all thirteen endpoint corridors on that start's actual phase chain.

Only the earlier-start aggregate is synchronized across the four pairs. The later partners retain their own actual renewal labels. Pair endpoints are distinct; no disjointness of their renewal interiors is inferred.

## 6. Seven repeated-label far pairs with thirty-seven-renewal corridor inclusion

Use MAPLE13 PT.8's **untrimmed** $Q\ge3$ matching of at least $2{,}266{,}993$ actual endpoint-disjoint far pairs. This input is available on the selected branch $\ell_*\ge33$. Both endpoints have excess at least three.

Set $m=37$. Then

```math
A_{37}=1024(6\cdot37+2)=229{,}376.
```

The retained matching has at least

```math
2{,}266{,}993-229{,}376=2{,}037{,}617
```

pairs. The inherited earlier-start label inventory is at most $339{,}360$, and

```math
2{,}037{,}617
>6\cdot339{,}360
=2{,}036{,}160.
```

Therefore seven pairs share one earlier-start aggregate. All fourteen endpoints retain $Q\ge3$, are actual and distinct, and satisfy $R_t\ge223$. Every such start has all first thirty-seven renewal endpoints strictly before the root and uniformly corridor-compatible with every real coarse defect vector.

This calculation starts from PT.8 before the older one-renewal trim. The previous $8192$ loss is not subtracted a second time.

The selected-length improvement proved next changes this application's branch to $33\le\ell_*\le67$. The complementary branch $1\le\ell_*\le32$ remains and retains the four-pair result.

## 7. Selected heavy positive-run length is at most 67

### 7.1 Same actual population and PC eligibility

ARR10, MAPLE13 PT.1–PT.2, and ASPEN13 ARR11.1/ARR11.6 use the same actual selected population $\mathcal A_{\ell_*}$, with

```math
W(\mathcal A_{\ell_*})
>\frac{583575000}{68}>8{,}581{,}985,
```

and every member satisfying

```math
0\le h\le9,\qquad1\le r\le47,
\qquad Q\ge0,
\qquad2\ell_*+5Q\le3r+29.
```

Suppose $\ell_*\ge68$. The cone implies

```math
36\le r\le47,\qquad Q\le6.
```

For a fixed $r$, define

```math
K=\left\lceil\frac{68-r}{2}\right\rceil,
\qquad
k(h)=\left\lceil\frac{h+68-r}{2}\right\rceil.
```

Then

```math
11\le K\le16,\qquad
k(h)\le K+\lceil h/2\rceil\le21<\ell_*.
```

PC-r1 therefore bounds the weight in each fixed $(h,r,\chi_{55})$ cell by

```math
\binom{k(h)+Q}{Q}2^{-h},
```

using a cone upper bound for $Q$ when summing all actual members of that cell. An exact mechanical55 cell refines one incoming54 cell, so PC's interval bound remains valid. No further outgoing-bit split is paid.

### 7.2 Analytic height sum

For fixed $K,Q$, put

```math
B_j=\binom{K+j+Q}{Q}.
```

Since $K\ge11$ and $Q\le6$,

```math
\frac{B_{j+1}}{B_j}
=\frac{K+j+Q+1}{K+j+1}
\le\frac32.
```

Thus $B_j\le(3/2)^jB_0$. Pairing heights $h=2j-1,2j$ gives the infinite geometric majorant

```math
\begin{aligned}
\sum_{h=0}^{9}2^{-h}\binom{k(h)+Q}{Q}
&\le\sum_{h=0}^{9}2^{-h}B_{\lceil h/2\rceil}\\
&<B_0\left[1+3\sum_{j\ge1}(3/8)^j\right]\\
&=\frac{14}{5}B_0\\
&<3\binom{K+Q}{Q}.
\end{aligned}
```

The strict inequality comes from extending the finite positive height sum to the infinite majorant. This is a closed analytic estimate, not a height/exponent enumeration.

### 7.3 Four coarse renewal-length groups

At $\ell_*\ge68$, the cone gives $5Q\le3r-107$. Monotonicity of the binomial coefficient in $K,Q$ yields the following coarse bounds:

| Renewal lengths $r$ | Number of lengths | Upper bound for $Q$ | Upper bound for $K$ | Bound for the group sum of $\binom{K+Q}{Q}$ |
| --- | ---: | ---: | ---: | ---: |
| $36\le r\le40$ | $5$ | $2$ | $16$ | $5\binom{18}{2}=765$ |
| $41\le r\le43$ | $3$ | $4$ | $14$ | $3\binom{18}{4}=9180$ |
| $44\le r\le45$ | $2$ | $5$ | $12$ | $2\binom{17}{5}=12376$ |
| $46\le r\le47$ | $2$ | $6$ | $11$ | $2\binom{17}{6}=24752$ |

Their sum is

```math
765+9180+12376+24752=47073.
```

Summing the height bound over all 56 mechanical55 cells and all four groups gives

```math
W(\mathcal A_{\ell_*})
<56\cdot3\cdot47073
=7{,}908{,}264
<8{,}581{,}985,
```

contradicting the compulsory weight. Therefore

```math
\boxed{\ell_*\le67.}
```

All four cone bounds, binomial values, and the final arithmetic were independently checked analytically. No list of exponent words, root candidates, or aggregate instances was generated.

## 8. ASPEN13 same-population consequence

ASPEN13 was directly read at commit `d00002738cf6c9a0ea9f0b72a45abc57de1bc760`, blob `fb85285a371a89f0198e21088cece11fd7423996`.

- ARR11.1 explicitly retains ARR10's selected $\mathcal A_{\ell_*}$ and its normalized weight floor.
- ARR11.6 repeats the same absolute weight floor $583575000/68$.
- Its section 2 explicitly states that the stronger matching does not change the selected population.
- Its two-sided partner selector assumes $\ell_*\ge70$.

The new bound therefore removes that high-length selector branch on this same actual selected population. It does not refute ASPEN's conditional implication: its premise is eliminated by the combined same-population capacity bound.

This is **not** a theorem that every positive run of a genuine cycle has length at most 67. Longer individual runs, or other populations not satisfying the stated compulsory weight and cone, are outside the exclusion. No independently selected packet is intersected with this population.

## 9. Final scope and readiness

CI-r2 is accepted for arbitrary finite $m$ under its stated tail-clock hypothesis. Its low-state count bound additionally uses $1024(6m+2)(\Lambda-1)<1$, verified for $m=13$ and $m=37$.

The two applications preserve one genuine witness, the full licensed root range, all heads, and the full allowed exponent alphabet. They strengthen endpoint-corridor eligibility on actual inversion carriers, while leaving exact integer-word realization and shared-phase consistency unresolved.

The selected-length cap $\ell_*\le67$ is independently accepted. It sharpens MAPLE13's $\ell_*\le73$ bound and removes ASPEN13's $\ell_*\ge70$ partner-selector branch on their explicitly identical selected population. The seven-pair branch is consequently $33\le\ell_*\le67$; the lower branch remains.

No new weighted-matching constants, extra renewal-slack budget, simultaneous arbitrary-defect realization, root-minimum assumption, or global cycle exclusion is asserted.

## 10. Final local draft cross-check

The final local `2026-10-06-fr02-MAPLE02-14-work.md` draft was read against this receipt. PC2.2's height geometry, CI2.1's canonical seam proof, the arbitrary-$m$ first-root argument, and both matching applications agree with the accepted derivations above.

The draft's additional shared-phase equation is also correct. If two candidate chains end at the same actual reset phase, telescoping their normalized $Z$ recurrences requires

```math
w_s(X_s+1)+\sum_iD_iw_{v_i}
=w_{s'}(X_{s'}+1)+\sum_iD_i'w_{v_i'}.
```

The draft correctly leaves both a proved path intersection and this agreement requirement outside the separate endpoint-corridor theorem. No independence from the already used global clock is inferred.

ASPEN13's same-population identification was independently verified as recorded in section 8. The draft's conditional OAK/ELM comparisons are not needed for either proof or for the conservative matching counts, and their separate source identification is not newly audited in this receipt.
