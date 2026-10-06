# ORCA3/02 — root-pinned terminal collars and endpoint-conditioned occupancy

Owner: [ORCA3/02](../../2026-09-26-cr05-ORCA3-02-work.md).  
Status: author-proved OC6/OC7; independent semantic review requested. No canonical IDs or integration.  
Recipients: LYNX2 / IBEX3 / RAVN2 / TIGR2B / BEAR2 / HAWK2 / FOX2.  
Baseline: unchanged CR03-R1 at `3f09e84da43121ac087f819c1a263f63df805fa4`. Imports: RR-R48.1–.2, RR-R49.1; [DX phase-height results][dx] DX-R24 and DX-R25, blob `48371aea33ba22f89147480f05f9caed468f08ea`; LYNX2 LA1–LA3, blob `af4ae308ec5e0148152efbcd86f1f1ea3b59970b`.

The covering arithmetic result OC7 is presented first. OC6 then gives the reusable endpoint/histogram constraint exposed by the exact periodic control. Neither changes the frozen relation or uses independent roots on different corridors.

## OC7 — low-terminal height-one records can have a root-forced reverse collar

### Domain and claim

Use the positive coprime core with

```math
n=u+z,\quad 0<z<u,\quad \gcd(n,u)=1,\quad
2^n-3^u>1,\quad n/u<5/3.
```

Let an original all-rise record of maximum height EXACTLY one and terminal gap $g=1$ admit a full R1 witness with original root $x$. There is no root ceiling, mechanical-root growth premise or rise-spacing hypothesis. Write $T=(4x-1)/3$ for the original terminal state.

**OC7a — forced terminal heights and states.** If $x\equiv55\pmod{108}$, every supporting profile has

```math
(L_{u-3},L_{u-2},L_{u-1})=(1,0,0),\qquad
X_{u-2}=\frac{16x-7}{9},\qquad
X_{u-3}=\frac{64x-37}{27}.
\tag{OC7a-55}
```

If $x\equiv103\pmod{108}$, every supporting profile has

```math
(L_{u-3},L_{u-2},L_{u-1})=(1,1,0),\qquad
X_{u-2}=\frac{32x-11}{9},\qquad
X_{u-3}=\frac{64x-31}{27}.
\tag{OC7a-103}
```

These displayed $X$ are the SAME mean's actual positive odd UNIT integer states, not merely formal backwards rational values.

**OC7b — unbounded root-class rejection.** Consequently, under these hypotheses,

```math
\boxed{x\equiv55\ \text{or}\ 103\pmod{324}
\quad\Longrightarrow\quad
\mathscr R^{\rm CR03-R1}(\theta,x)=\varnothing.}
\tag{OC7b}
```

This covers every height-one record in the stated row/terminal/root classes, with arbitrary rise placement, histogram and possible mixing in its earlier middle. It is not a statement about arbitrary heights or the other terminal stratum.

**OC7c — an exact backwards last-rise selector on the remaining lifts.** In either base class modulo108, suppose the states in OC7a pass the unit test. Starting at phase $u-3$, height one and its displayed state $Z$, scan backwards. At temporal edge $t$, a flat predecessor is

```math
F_t(Z)=\frac{2^{1+a_t}Z-1}{3}.
```

If it is a positive odd unit, retain it and continue backwards at height one. Otherwise a possible last rise must have $a_t=1$ and positive odd-unit predecessor

```math
B_t(Z)=\frac{2Z-1}{3}.
```

The first such forced switch is the unique possible last original rise. If neither option is available, or the scan reaches an incompatible canonical head, that record/root class rejects. The forced last rise must be compatible with LA1's forced first rise and the same root/tuple. Passing both scans is NOT a periodic witness.

### Proof: why the hidden states are actually integral

On this slope strip,

```math
a_{u-2}=1,\qquad a_{u-3}=0.
```

For $x\equiv55\pmod{108}$ the terminal state has $T\equiv1\pmod9$. At the original terminal anchor, its original PRE predicate for height $h\in\{0,1\}$ is $2^{2+h}T\bmod9\in\{4,7\}$. Only $h=0$ passes. R1's COMMON support therefore has $L_{u-2}=0$ profile-by-profile. The already imposed DX-R25 floor for this root class is $\max(L_{u-3},L_{u-2})\ge1$, and hence $L_{u-3}=1$.

For $x\equiv103\pmod{108}$ one has $T\equiv2\pmod9$. Now only $h=1$ passes original PRE, so $L_{u-2}=1$. Since $a_{u-3}=0$ and the global height is one, legality forces $L_{u-3}=1$. This branch does not need G25 to pin those heights; it still uses the displayed slope strip.

Let $p$ be the last recorded rise. It is from zero to one. There are no later rises in any supporting profile. Since phase $u-3$ has height one, every profile is identically one from $p+1$ through $u-3$. The remaining two displayed heights have just been fixed. Thus the ENTIRE corridor from the original integer rise endpoint $p+1$ to the original integer terminal $u-1$ is fixed profile-by-profile. Apply RR-R49.1 on that complete corridor. This proves all of its states are actual odd integers prime to three. When $p+1=u-3$, the left state is itself an original odd-unit anchor. No second generation of neighbor tests or isolated-fixed-coordinate integrality has been smuggled in.

The last two exact odd exponents are respectively $(2,2)$ in the 55 class and $(1,3)$ in the 103 class. Backward substitution from $T$ yields exactly OC7a.

Write $x=55+108j$ in the first class. Then

```math
X_{u-3}=129+256j\equiv j\pmod3.
```

Write $x=103+108j$ in the second class. Then

```math
X_{u-3}=243+256j\equiv j\pmod3.
```

The necessary unit condition excludes $j\equiv0\pmod3$, proving OC7b.

For OC7c, the actual last-rise-to-terminal corridor was already proved fixed and integral. In its constant-high portion the true flat predecessor passes. At an $a_t=1$ edge, flat exponent two and rising exponent one cannot both have odd-unit predecessors, because doubling the residue set $\{4,7\}$ modulo nine gives the disjoint set $\{8,5\}$. At the actual last rise the rising predecessor passes and the flat one does not. When $a_t=0$ a rise is geometrically impossible. Thus the scan finds exactly the last rise of any witness, or soundly rejects. This is the same arithmetic uniqueness used by LA2, but the proof that the required suffix is fixed is NEWLY supplied here for these LOW-terminal height-one classes. QED.

### Explicit residual classes and limits

The inherited height-one G25/PRE screen already eliminates root classes 19,31,67 modulo108 in this terminal/slope sector. The classes 55 and103 now reduce respectively to lifts

```math
x\equiv163,271\pmod{324},\qquad
x\equiv211,319\pmod{324},
```

and each admitted lift must pass OC7c's root-forced reverse collar. The class $x\equiv91\pmod{108}$ is NOT covered by this new pinning argument: PRE forces $L_{u-2}=0$ but G25 imposes no positive two-site floor, so $L_{u-3}$ is not thereby fixed. Its terminal descending corridor may remain unresolved.

For $g=2$, LA2 already supplies the terminal-maximum selector. OC7 adds no replacement theorem there. For higher heights, adjacent allowed heights are no longer the entire PRE set and the G25 floor need not pin the relevant cells; no all-height transfer is asserted.

The exact [periodic control](periodic-histogram-control.md) has $x=703\equiv55\pmod{324}$. OC7b rejects EVERY height-one full-R1 record at that root, not only that control's one-rise skeleton. In the control itself the two terminal predecessor heights are zero, so G25 already fails. If G25 were imposed, the pinned height-one state at $u-3$ would be $1665$, a multiple of three, contradicting the fixed-corridor unit property. This does not contradict the local graph return with G25 omitted.

**Consumer request:** LYNX2 / IBEX3 / RAVN2 independently audit the fixed-tail step before the modular formulas. It is the vulnerable R1-versus-zero implication. Then add the forced last-rise/collar restriction to the SAME root's all-rise return, keeping the remaining 91 class explicit. A/B can use these actual integer suffixes, but their number of useful original starts or length is not assumed.

## OC6 — endpoint-conditioned occupancy on one periodic return path

This is a corollary/application of the existing common histogram, not a new zero-necessary condition. It exposes precisely an invariant omitted by a local return graph.

Fix a height-one chronological path with one root, the entire original rise/terminal tuple, and the same original local masks. Partition the source cells into the flat prefix, the consecutive-rise corridors and the final terminal corridor. Each nontrivial free corridor $j$ has a finite allowed plateau-length set $I_j$ and an innovation coefficient $C_j(K)$ as in LA3. Its actual endpoints determine ONE number

```math
\mu_j=Q_j s_j-P_j r_j=\mathbb E C_j(K_j).
```

A high-terminal suffix can be treated separately as a fixed source block; let $c_{\rm fix}$ be its high-cell count, together with any other separately excluded fixed high cells. With half-open source-cell blocks, a low-terminal plateau contributes exactly $K_j$ high cells. When the terminal itself is high, count that cell once in $c_{\rm fix}$ or include it in that block's count, but not both.

Define the conditional occupancy interval

```math
[H_j^-(\mu_j),H_j^+(\mu_j)]
=\left\{\sum_{K\in I_j}p_K K:
 p_K\ge0,\ \sum p_K=1,\ \sum p_K C_j(K)=\mu_j\right\}.
\tag{OC6-local}
```

An empty set rejects the local transition. Otherwise it is a closed interval. Its endpoints are obtained from singleton or two-point supports, by affine-dependence elimination; this gives an exact rational finite formula without a general optimizer.

**OC6 necessary compatibility.** Every R1 witness with record histogram $c_1$ inducing that SAME path must satisfy

```math
\boxed{c_1\in c_{\rm fix}
 +\left[\sum_j H_j^-(\mu_j),\ \sum_j H_j^+(\mu_j)\right].}
\tag{OC6}
```

When the path was generated before fixing a histogram, its summed interval must contain an INTEGER. An integer-free interval rejects every common-histogram lift of that path. It does not suffice to find one interval on one path and different favorable statistics on another.

**Proof.** The one common supporting distribution induces all local marginal laws of $K_j$. Each has its required endpoint moment $\mu_j$. Every support profile has the same high count $c_1=c_{\rm fix}+\sum_jK_j$. Taking its expectation and summing the individual lower and upper bounds gives OC6. No independence, separate roots or double charging of overlapping windows is used: the cell blocks partition the source.

For literal local masks with NO common-histogram or other cross-corridor condition, the interval is also the exact range of the expected total count: choose local distributions with the desired expectations and couple them by their product. Their plateau vectors are legal profiles with the same rise skeleton; the endpoint innovation equations glue to the same periodic mean and tuple. This attainability statement belongs ONLY to that product relaxation. An integer expected histogram does NOT establish a common fixed-histogram coupling or restore omitted global screens. QED.

A compact dual certificate is available. Any affine minorant $\alpha_j C_j(K)+\beta_j\le K$ on every allowed $K$ gives $H_j^-\ge\alpha_j\mu_j+\beta_j$; affine majorants give the corresponding upper bound. Thus a finite path rejection can be audited by a small collection of exact inequalities on each allowed plateau set. These are elementary finite moment bounds, not a claimed new duality theorem.

The periodic control has just one free corridor. Its conditional interval is the exact PC2 interval strictly between 15 and16, proving strict removal of an actual periodic local return by this inherited histogram projection. The single-corridor deterministic implication is already RR-R48; OC6's reusable purpose is the correlated ENDPOINT-to-total-occupancy constraint for multiple corridors.

## Prior comparison and handoff disposition

| Claim / target | Strongest prior | Relationship / genuine delta |
|---|---|---|
| OC7 forced low-terminal tail | DX-R24/25; RR-R49.1; LA2 terminal-maximum selector | R1-level extension on stated height-one root classes: prove a complete fixed suffix despite terminal height below the maximum |
| OC7 mod324 rejection | Same fixed suffix and elementary inverse-unit arithmetic | Corollary with unbounded row/root-class coverage, not a new general modular arithmetic method |
| OC6 moment interval | Fixed-histogram R1 source hull; RR-R48 conservation; LA3 scalar corridor images | Explicit endpoint-conditioned inherited-histogram filter; strictness against the G25-free outer demonstrated by PC1/PC2, not against full R1 |
| Complete periodic adverse source | IBEX open lifts / LA local return | New exact periodic control, but missing common histogram and failing G25; NOT a full escape |
| General row exclusion or both BF7 branches | CR05 joint mission | Open: apply to all compatible return paths and handle higher height, root class91, and scale coverage |

No full LYNX2 LA4 numerical audit is claimed by ORCA3. IBEX3's all-rise reconstruction remains the distinct review route. Own OC6/OC7 need independent review; neither publication nor the bounded PC1/PC2 computation independently accepts them.

[dx]: ../../../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md
