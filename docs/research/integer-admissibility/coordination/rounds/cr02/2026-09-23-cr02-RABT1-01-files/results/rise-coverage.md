# RABT1 — Rise-budget coverage and phase-aware integer successors

Date: 2026-09-23. Status: candidate analytic statements with proofs; independent review and canonical promotion pending. Follows the [results standard](../../../../../../results-file-standard.md). Shared model: **CR02-R0**, frozen in [RABT1/01 Entry 2](../../2026-09-23-cr02-RABT1-01-work.md), commit `76a9d49d71cefe1cbd4a37b30a2c19ca5bd34c2a`. These are sound refinements of R0, NOT a silent revision of its base relation. No full-row exclusion or full-baseline strictness is asserted.

## Prior comparison before claims

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta required | Disposition / owner |
|---|---|---|---|---|
| Rise as deleted-zero count and total upward variation | DX-R1 proof / DX-R18 proof; DXF.C5–C7; legal gap dictionary | duplicate | None | Import, not a new count theorem |
| Exact additional rise cost of a prescribed height; two-sided envelope | GC-R5 upper anchor caps; positive-variation identity | strengthening of the envelope interface; broader historical overlap unresolved | Account for the SAME global rise budget and both neighboring anchors | Candidate proof below; RABT1 |
| All-rise observation policy covers every legal/zero parent by saturated records | R0-OBS, DX edit dictionary, launch COV | corollary/coverage specialization | Quantified observation cost and mandatory hidden-corridor structure, without assuming congestion | Retain as explicit first-half COV; RABT1 |
| OddNext determines successor HEIGHT as well as value | GC-C.1 odd recurrence; DX-R22 OddNext injection | corollary; candidate strengthening of R0's omitted placement coupling | Force the prescribed temporal successor into the residual height/rise inventory | Candidate sound cut; strictness needs a complete R0 witness |
| Full-row rejection by these laws | R0-COV and the preceding necessary conditions | unresolved | Reject every candidate in the covered saturated subclass, including high-R/reconstructive branches | Not established |

Repository comparison is against the named source statements, not an external-literature novelty certificate. The coverage law is valuable even if its positive-variation algebra is elementary or previously known. No new global theorem identifier is allocated here.

## Common context

Use the positive coprime row and legal bridges from R0. Write $R=\operatorname{rise}(L)$, and let $A$ be a cyclic anchor set containing $0$, with nonnegative fixed heights $h_a$. The record gives $R$ exactly, although some intermediate statements use the relaxation $\operatorname{rise}(L)\le R$. Set

```math
E(p,q)=\sum_{t=p}^{q-1}a_t=m_q-m_p-(q-p),
\qquad
V_A=\sum_{(p,q)\text{ consecutive anchors}}(h_q-h_p)_+,
\qquad s_A=R-V_A.
\tag{RC.1}
```

Lift the final cyclic interval in the natural way. Every anchor interval must satisfy $h_q-h_p\le E(p,q)$ to admit a legal completion. A full source histogram or integer-state requirement can narrow the envelopes below; neither is ignored when claiming an R0 consequence.

## 1. Exact least-rise interpolation and hidden-excursion budget

**Bound Result. Status: proved candidate.** Assuming those anchor feasibility inequalities, the minimum rise of a nonnegative legal completion with those anchors is exactly $V_A$.

For an unanchored phase $i$ between consecutive anchors $p<i<q$, requiring $L_i=h\in\mathbb Z_{\ge0}$ raises this minimum by exactly

```math
\operatorname{dist}\bigl(h,[\min(h_p,h_q),\max(h_p,h_q)]\bigr),
\tag{RC.2}
```

provided $h-h_p\le E(p,i)$ and $h_q-h\le E(i,q)$; otherwise no such legal completion exists. Thus the EXACT allowable integer range at this one phase under anchors and rise AT MOST R, before imposing the histogram, is

```math
\begin{aligned}
\operatorname{lo}_i
&=\max\{0,\ h_q-E(i,q),\ \min(h_p,h_q)-s_A\},\\
\operatorname{hi}_i
&=\min\{h_p+E(p,i),\ \max(h_p,h_q)+s_A\}.
\end{aligned}
\tag{RC.3}
```

An empty interval or $s_A<0$ rejects. These remain necessary bounds for an R0 carrier with EXACT R and its histogram. No joint-attainment claim for independently selected endpoint extrema is made.

**Proof.** In an interval from height $b$ to height $c$, upward variation is at least $(c-b)_+$. If $c\ge b$, attain this by choosing $c-b$ of the available $a_t=1$ edges as unit rises and keeping the rest flat. If $c<b$, one downward jump and otherwise flat steps attain zero rise. All intermediate heights remain nonnegative. Concatenate independently on the disjoint anchor intervals. This proves the first claim and also the split-interval statement. The extra rise cost is

```math
(h-h_p)_+ +(h_q-h)_+ -(h_q-h_p)_+
=\operatorname{dist}\bigl(h,[\min(h_p,h_q),\max(h_p,h_q)]\bigr).
```

The two mechanical-cap inequalities and extra cost at most $s_A$ are precisely (RC.3).

**Common-budget extension.** For ANY set of additional pinned phases, merge their heights into $A$ and compute $V_{A'}$. The exact least-rise requirement is $V_{A'}\le R$, together with each successive mechanical-cap inequality. Do NOT sum (RC.2) over arbitrary individual new points: overlapping excursions can pay for several points. Computing the variation of their jointly ordered height list gives the correct common charge. This is the no-double-charge form used below.

**Saturation.** If $s_A=0$, every legal completion is monotone on each anchor interval: nondecreasing when $h_q>h_p$, nonincreasing when $h_q<h_p$, and constant when they agree. Indeed any variation in the opposite direction would make the interval's upward variation exceed $(h_q-h_p)_+$, leaving positive excess in the disjoint sum. In source coordinates these are LINEAR order constraints on $y_i=2^{-L_i}$; they do not follow merely by retelescoping repayment.

## 2. A covering policy with every hidden corridor nonincreasing

**Bound Result. Status: proved candidate coverage corollary.** For a legal L with $R\ge1$, let

```math
U(L)=\{t:L_{t+1}=L_t+1\},\qquad |U(L)|=R,
\qquad O=U(L),\qquad \ell=2,
\qquad A=\{0,1,u-1\}\cup U(L)\cup(U(L)+1).
\tag{RC.4}
```

Every observed factor is $W_t=11$: a rise requires $a_t=1$, so $g_t=a_t+L_t-L_{t+1}=0$. This is an R0 record with

```math
|O|=R,\qquad |A|\le\min(u,2R+3),\qquad V_A=R.
\tag{RC.5}
```

For R=0 use ell=2, O={0}, A={0,1,u-1}; the histogram already forces L=0. Therefore, allowing the displayed parameter slices, EVERY zero in EVERY terminal-gap stratum enters the class of records obtained by this policy. No integer-state congestion is assumed.

In every legal completion of a record from (RC.4), the R observed unit rises exhaust the recorded total R. All other temporal edges are nonincreasing. Equivalently, the following is a sound refinement on the SAME R0 source:

```math
\Phi_{\mathrm{rise}}(\theta):\qquad
2y_{t+1}=y_t\ (t\in O),\qquad
y_{t+1}\ge y_t\ (t\notin O).
\tag{RC.6}
```

The first constraints are already anchored; the second are new requirements on unobserved $a_t=1$ edges. At $a_t=0$ they are already in C3. They define monotone falling/flat corridors between the recorded rises.

**Proof.** Every positive legal increment is exactly one, so their number is R. Each recorded rise is between adjacent anchored phases and contributes one to $V_A$. All remaining anchor intervals have no rise in L and have nonincreasing endpoints, contributing zero. This proves $V_A=R$ and the size bounds. Any completion with these anchors has those same R rises; its total rise is R, so there are no others. The source inequalities follow. C6 supplies the genuine integer witness when L is a zero.

**Exact COV boundary.** This proves the FIRST implication in R0-COV for the saturated-record class, with policy cost (RC.5). The SECOND implication—rejection of that class for all x in J—is NOT proved. If a fixed rise bound $R\le R_*$ is independently licensed, the single budget $K=\min(u,2R_*+3)$, $M=\max(1,R_*)$, ell=2 covers that class. Large R may make K=u, a reconstructive boundary explicitly retained. The existing DXF.C6–C7 already gives $R\ge\sqrt{n/2}-O(\log n)$ on sufficiently large zeros; do not relabel that old bound as new or infer a uniformly constant-sized observation cover here.

### Nonreconstruction control, not an integer survivor

At $(n,u,z)=(21,13,8)$ the mechanical increments are

```math
a=(0,1,0,1,1,0,1,0,1,1,0,1,1).
```

Two legal profiles are

```math
L^{(1)}=(0,0,1,1,2,1,0,0,0,1,1,0,0),
\qquad
L^{(2)}=(0,0,1,1,2,0,0,0,0,1,1,1,0).
\tag{RC.7}
```

They have the same $(g,R,c_0,c_1,c_2)=(1,3,7,5,1)$, the same rise set $O=\{1,3,8\}$, the same ell=2 factors 11, and the same anchor data on $A=\{0,1,2,3,4,8,9,12\}$. Thus the covering observation need not recover the whole word, even at height two. It is a positive legal carrier control only: no full-zero root or complete R0 feasible integer witness is asserted.

The additional legal source

```math
L^{\mathrm{extra}}=(0,0,1,1,2,0,0,1,0,1,1,0,0)
\tag{RC.8}
```

has the same histogram and anchors/observed factors but an additional rise at edge six. Its dyadic source passes the original capped histogram/adjacency geometry, and fails (RC.6). It is NOT in the record's exact-R carrier. This identifies the omitted coupling in R0: its aggregate R is used in scalar gates, not to restrict all source permutations. Since this example does not supply integer root/anchors, it is NOT an S1 strictness certificate for the complete R0 model. That distinction must survive any later use.

## 3. Zero-necessary phase-aware successor inventory

**Status: proved candidate necessary condition for positive integer zeros.** For an anchored integer odd state x_t define

```math
e_t=\nu_2(3x_t+1),\qquad
\widehat h_{t+1}=h_t+1+a_t-e_t,\qquad
\widehat x_{t+1}=\operatorname{OddNext}(x_t).
\tag{RC.9}
```

Every genuine zero witness must satisfy $L_{t+1}=\widehat h_{t+1}$, with the prescribed TEMPORAL successor, not an arbitrary state having the same image grade.

Consequently, extend the anchored data by all the distinct successor positions $A+1$. A necessary cut on an R0 witness is:

1. No predicted height is negative. At an already anchored successor it agrees with its recorded height and state.
2. Each newly predicted height lies in (RC.3), and all new anchors TOGETHER obey mechanical-cap feasibility and $V_{A\cup(A+1)}\le R$.
3. For every height h, the number of newly predicted, previously unanchored successor positions of height h is at most $c_h-\#\{t\in A:h_t=h\}$.
4. On the source itself one may impose the stronger one-generation alignment $y_{t+1}=2^{-\widehat h_{t+1}}$. Its Green response then equals the predicted integer odd successor automatically.

Items 1–3 are a sound finite inventory/placement screen; item 4 is the stronger source cut. Each is a refinement of R0, not part of the frozen base. The map t to t+1 is injective, so the residual histogram count charges each new position once. The common variation in item 2, not a sum of overlapping one-point excursion costs, charges the rise budget.

**Proof.** The true odd edge obeys $2^{1+g_t}X_{t+1}=3X_t+1$ with odd $X_{t+1}$, so $e_t=1+g_t$. Substitute $g_t=a_t+L_t-L_{t+1}$ to obtain (RC.9). The remaining conditions are (RC.2)–(RC.3), the exact global histogram and phase-index uniqueness. Finally the fixed mechanical Green recurrence gives $v_{t+1}=(3v_t+y_t)/2^{1+a_t}$. With $v_t=2^{-h_t}x_t$ and the predicted dyadic source, $v_{t+1}/y_{t+1}=(3x_t+1)/2^{e_t}=\widehat x_{t+1}$.

**Residue version.** If (RC.3) yields the necessary successor interval $[l_i,u_i]$, then

```math
\max(1,h_t+1+a_t-u_i)\le\nu_2(3x_t+1)
\le h_t+1+a_t-l_i.
\tag{RC.10}
```

This is an explicit finite union of dyadic entrance classes, rather than an assumption of a favorable inventory. In a saturated NONINCREASING corridor it gives $e_t\ge1+a_t$. In particular, at its a_t=1 edges an anchored integer state must be $1\pmod4$; at an observed rise it must instead be $3\pmod4$. Thus the global recorded rise budget can force an additional parity bit without independently enlarging the physical observation horizon. The bit is a derived zero-necessary consequence, not a free observation added to R0.

**Absorption boundary.** At an edge whose two dyadic sources are already anchored, this alignment follows from the Green recurrence and the odd endpoint condition; credit the existing relation. It can add information only across an unobserved successor. Iterating the stronger alignment through the entire row reconstructs the orbit and is NOT claimed as a new algorithm. The intended bounded test uses one generation and its shared histogram/rise debt.

## 4. What is established and what remains

Established analytically: an exact anchor/rise envelope; a quantified all-g covering policy with mandatory monotone hidden corridors; a nonreconstructing legal control; and a necessary joint successor-height/rise/histogram test from actual integer anchors. This connects the carrier side to the integer transport side without assuming congestion or recycling repayment saturation.

Not established: a complete R0 integer witness removed by these cuts; uniform exclusion of the covered class; a small observation bound for every high-R zero; external novelty. The geometric extra-rise control is not substituted for S1. TIGR1 may test the discrete successor screen or a stronger internal source cut on R0; CFOX1 may seek a complete simultaneous witness. Any later adoption into the base relation requires R1, while the present sound-refinement and coverage statements stay pinned to R0.

Sources: [GC-R3–R7](../../../../../direct-exclusion/geometric-complexity/results/GC-response-results.md), [DX-R18](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), [DX-R19–R23](../../../../../direct-exclusion/preimage-cover/results/DX-transport-results.md), [DXF.C5–C7](../../../../../direct-exclusion/preimage-cover/proofs/DX-factor-connector.md), and the [shared R0 receipt](../../2026-09-23-cr02-RABT1-01-work.md). Exact finite audits, if run, will use this contribution's preregistered run record; none is a proof premise.

## 5. Collaboration extension — terminal root classes force the LAST peak

**Bound Result. Status: proved candidate corollary.** Import [TIGR1/01 Entry 2, PRE/T1/T2](../../2026-09-23-cr02-TIGR1-01-work.md), inspected blob `d6714482efb8414d2b0bede5c6c327c31a63fe46`. Its inverse unit test is the arithmetic premise; the new contribution here is its complete first terminal root-class table and localization to the mandatory saturated-record tail. This is still a sound refinement of R0, not a change to R0 or a full-row exclusion.

Take $g=1$ and $n/u<5/3$. The core gives $a_{u-2}=1$, and this slope gives $a_{u-3}=0$. Set $Y=(4x-1)/3$. The R0 terminal pins and unit condition leave exactly the following six root residues modulo 108:

| $x\bmod108$ | $Y\bmod9$ | Allowed $L_{u-2}\bmod6$ | Necessary $\max(L_{u-3},L_{u-2})$ floor |
|---|---:|---|---:|
| 19 | 7 | 2, 4 | 3 |
| 31 | 5 | 1, 3 | 2 |
| 55 | 1 | 0, 2 | 1 |
| 67 | 8 | 3, 5 | 4 |
| 91 | 4 | 0, 4 | 0 |
| 103 | 2 | 1, 5 | 1 |

These are necessary floors, not claims of joint attainability or sufficiency. The 67-row is exactly TIGR1-T1/T2; it is credited, not reissued as a new result.

**Proof.** The boundary class is $x\equiv7\pmod{12}$. Write $x=7+12j$ modulo108. Then $Y\equiv7j\pmod9$, so excluding $3\mid Y$ removes $j=0,3,6$, leaving the displayed classes. If $h=L_{u-2}$, the preceding odd exponent is $k=2+h$, and TIGR1-PRE requires $2^{2+h}Y\pmod9\in\{4,7\}$. The period-six table gives the displayed height residues and minima $h_*=2,1,0,3,0,1$.

For the first four classes (19,31,55,67), the smallest permitted h is $h_*$ and $Z=(2^{2+h_*}Y-1)/3\equiv1\pmod3$. The next permitted h is at least $h_*+2$. If both last two heights were at most $h_*$, they would have to satisfy $L_{u-2}=h_*$ and $k'=1+L_{u-3}-h_*=1$ (positivity uses $a_{u-3}=0$). But $(2Z-1)/3$ is not an integer. Thus their maximum is at least $h_*+1$. For classes91 and103 the one-edge minima already give the displayed floors; no stronger second-edge claim is needed. This proves all six rows using only the same two physical odd edges.

For an all-rise record with R>0, let $t_* =\max O$ and let $H_{\rm tail}=h_{t_*+1}$, the recorded height immediately after the last rise. There are no later rises in ANY legal completion of this record, so

```math
H_{\rm tail}\ge\max\{L_{u-3},L_{u-2}\}
\quad(g=1,\ n/u<5/3).
\tag{RC.11}
```

Indeed the last rise cannot be at u-2 because the terminal height is zero; it cannot be at u-3 because a_{u-3}=0. Both displayed phases therefore lie in the subsequent nonincreasing corridor. Consequently the table's final column is a necessary lower bound on the LAST recorded peak, even when much higher peaks occur earlier. For R=0 put H_tail=0; the same table is a necessary condition for the mechanical case.

**Coverage consequence.** Every zero in the displayed slope/g stratum enters the all-rise record class of §2, and its candidate root must lie in one of the six table classes with the corresponding last-peak floor. For example, all saturated records with H_tail<=2 are rejected at roots19 and67 modulo108, even if their GLOBAL maximum height is arbitrarily larger. This is a genuine excluded record/root subclass and a mandatory localization law. It does not prove that every root class or every saturated record is rejected. The other g strata remain covered by §2's observation policy, but not by this specialized six-row table; the general PRE formula uses $Y=(2^{g+1}x-1)/3$ and $k=3+h-g$.

The forward screen in §3 and TIGR1's backward screen may be combined on the SAME residual histogram and joint variation budget. Do not count the same predicted position or excursion twice. This extension changes no frozen R0 data field: t_* and H_tail are derived from the already recorded complete rise set.

| Added claim | Strongest repository prior | Relationship | Genuine delta | Disposition / owner |
|---|---|---|---|---|
| Six-class terminal floors | TIGR1-PRE/T1/T2; PS terminal pins | corollary / finite residue completion | Complete current boundary-class coverage, not only root67 | Candidate analytic table; RABT1, credit TIGR1 |
| Last-peak localization and rejected saturated subclasses | TIGR1 height floor + RC.4–RC.6 | strengthening of placement consequence / coverage corollary | Terminal demand cannot be paid by an unrelated earlier peak | Retain for joint coverage; RABT1 |

The bounded audit registered before this extension checks §§1–3 and the fixed geometric controls, not this six-row table. The table has the direct modular proof above; no extra execution or unregistered extension was performed.
