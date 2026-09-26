# Root-forced fixed collars and a complete height-one return obstruction

Owner: `cr05/LYNX2/01`. Created 2026-09-25, America/Los_Angeles.  
Status: author analytic proofs and completed exact bounded certificates; independent semantic review pending. No full periodic R1 witness is asserted.  
Baseline: `3f09e84da43121ac087f819c1a263f63df805fa4`; frozen CR03-R1, unchanged. The local comparison below is an OUTER rejection test, not an added R1 condition.

## 1. Common source and genuine delta

Use the complete [screened R1 model][r1], [saturated R0][r0] and [full original relation][car]. In particular, each witness is one finite distribution on legal profiles with one complete record, original anchored integer tuple and root. Write

```math
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,\quad
c_t=2^{1+a_t},\qquad c_tv_{t+1}-3v_t=y_t,
\qquad v_0=x.
```

A fixed-profile corridor between two original integer endpoints is an actual integer trajectory, by the two-ended dyadic/triadic denominator argument of [RR-R49.1][islands]. Its interior states are odd; the incoming equations make them units modulo three. This is imported, not a new local rigidity theorem.

The first contribution is a root-dependent FORCING statement on arbitrary global heights: the first rise is not freely selectable after the original root is supplied. In the terminal-maximum stratum there is a second, reverse arithmetic selector for the last rise. These statements use whole fixed intervals with original endpoints; they never propagate extra observation tests through a mixed interior.

The finite consequence is complete over ALL height-one records on one row. It is not a larger cutoff for the old six-rise motif, not a single chosen-record example, and not a height-unrestricted row exclusion.

## 2. LA1 — the first rise is forced by the original root

**Theorem (R1 level, all core rows and global heights).** Fix a positive-rise R1 witness at root $x$, and let $p$ be the first recorded rising edge in temporal order from zero. Starting with $X_0=x$, compare the actual odd exponent $e_t=\nu_2(3X_t+1)$ with $1+a_t$. The first mismatch must occur precisely at $t=p$ and must satisfy

```math
a_p=1,\qquad e_p=1.
\tag{LA1}
```

Before it, $e_t=1+a_t$ and $X_{t+1}=(3X_t+1)/2^{1+a_t}$. If the first mismatch instead has $e_t>1+a_t$, no positive-rise R1 witness at that row/root exists. If all exponents agree through the row, no positive-rise record can be supplied by that root. The mechanical branch is treated separately.

**Proof.** Every supported legal profile has height zero through phase $p$: it begins at zero, has no rising edge before $p$, and cannot decrease below zero. Thus $y_t=1$ throughout that prefix. Its right endpoint $p$ and the rising endpoint $p+1$ are ORIGINAL anchors. The whole fixed interval from zero to $p$ has integer endpoints, so the imported two-ended argument gives the actual odd integer trajectory and the exact flat exponents $1+a_t$. At $p$ the profile rises from zero to one, necessarily on an $a_p=1$ edge. Its actual exponent is $1+a_p+0-1=1$, which is the first mismatch. Conversely a mismatch earlier than a proposed first rise contradicts its fixed zero-height interval. Since $a_t$ is zero or one and actual exponents are positive integers, the only possible downward mismatch is exactly (LA1); any larger exponent would demand a negative height before the first rise. QED.

This is a necessary root-to-record selector; it does not assert that a root with the correct first mismatch extends to any periodic witness. In particular, it does not license using actual OddNext on a later mixed corridor.

An explicit necessary first-rise cylinder is also available. With

```math
B_p=\sum_{i=0}^{p-1}2^{m_i}3^{p-1-i},\qquad
X_p=\frac{3^p x+B_p}{2^{m_p}},
```

original oddness at the rise endpoint gives $X_p\equiv3\pmod4$, hence

```math
3^p x+B_p\equiv3\,2^{m_p}\pmod{2^{m_p+2}}.
\tag{LA1-cylinder}
```

All other old gates remain necessary; this congruence is not a substitute for them. The output to fronts A/C is the actual forced leading fixed interval and first rise, at the same root and without an assumed motif. It need not contain many original starts for a B capacity test.

## 3. LA2 — terminal-maximum records have a reverse forced collar

**Theorem (R1 level, explicit terminal stratum).** Let the record maximum be $H\ge1$, and suppose $g=H+1$, so the original terminal anchor has height $H$. Its actual state is

```math
Z=\frac{2^{H+2}x-1}{3}.
```

If this is not a positive odd unit, the old terminal-anchor clause already rejects. Otherwise the last rise is determined uniquely by scanning backwards from this state. At position $t$ with current right state $Z$, test the flat predecessor

```math
F_t(Z)=\frac{2^{1+a_t}Z-1}{3}.
```

If it is a positive odd unit, retain it and continue backwards at height $H$. If it is not, the only possible last rise requires $a_t=1$ and the predecessor

```math
B_t(Z)=\frac{2Z-1}{3}
```

to be a positive odd unit. That position is the forced last rising edge, from $H-1$ to $H$. If neither is permitted before reaching the head, the terminal-maximum record/root is rejected.

**Proof.** After the last rise $p$, the profile is nonincreasing and ends at its global maximum $H$. Hence every supported profile is identically $H$ on $[p+1,u-1]$, and the last rise is from $H-1$ to $H$. The two original endpoints make this constant suffix an actual integer trajectory. A candidate integer predecessor for exponent $e\ge1$ is an odd unit exactly when $2^eZ\bmod9$ is four or seven. At $a_t=1$, the flat and rising exponents are two and one, respectively. They cannot both pass because doubling four or seven modulo nine gives eight or five, neither allowed. At every flat edge the actual flat predecessor passes and no rising predecessor can pass; at the actual last rise the rising predecessor passes and the flat one cannot. The scan therefore finds the unique last rise, or correctly rejects the stratum if neither alternative is possible. Positivity is retained explicitly. QED.

**Boundary.** This does NOT apply when $g<H+1$: the terminal descending corridor may contain higher levels and may mix. It does not turn every backwards PRE projection into a singleton. The forward and reverse collars must be compatible on the SAME record/root, including any overlap; separate successful scans are not a periodic witness.

The bounded collar audit checks the $H=1,g=2$ specialization at the unchanged row/root range below, against independent enumeration of every constant-high suffix. The all-height assertion is analytic, not a computational extrapolation.

## 4. H1-RETURN/R0 — exact comparison receipt

1. **Domain.** The core row, profiles of height at most one, every complete rise placement and rise count. For positive rise, terminal strata are precisely $g=1,2$. Mechanical height zero is separate. The finite application below fixes $(n,u)=(65,41)$; no claimed row range is inferred from this example.
2. **Observation and source.** Retain the original all-rise anchors and their heights. One actual R1 witness supplies all consecutive rise responses. No independent source is substituted at any original anchor. The outer test subsequently forgets cross-corridor correlations, which only enlarges the admissible set.
3. **Root window and pins.** Since $1/2\le y_t\le1$ and the Green root is positive, enlarge the true window to $\lceil m_{\rm mech}/2\rceil\le x\le\lfloor m_{\rm mech}\rfloor$, with original $x\equiv3\pmod4$ and $2^{g+1}x\equiv1\pmod3$. Retain the actual terminal state $(2^{g+1}x-1)/3$ and its unit condition. The exact PS interval is omitted only in the outer test.
4. **Witness inclusion.** LA1 fixes the first node. Every R1 witness maps to an increasing-time chain of actual original rise states and local common-support convex intervals. A genuine zero maps through the R1 point-mass inclusion. No converse is asserted.
5. **Inherited restrictions.** Exact local legal profiles, original rising-edge states, original rise-end SUC, next-anchor PRE, same-local-support conditioning, positive odd/unit rise states and the root-pinned terminal are imposed. Applicable G25 is imposed. Exact histogram, other global screens, both injections and any remaining original clauses are omitted ONLY for outer rejection. They would have to be restored on one source for a positive witness.
6. **Demand/charging.** A Boolean reachability question on one periodic state chain; no sum of overlapping charges or independent root choices. Each component uses the same left/right response as its neighbours.
7. **Boundary/nonvacuity.** Every fall position is included; no preselected six-rise motif, greedy spacing or inner source face is required. Merged graph nodes can forget path-dependent consistency and cannot create a false rejection. A locally closed trace is merely a candidate for the global common-source problem.
8. **Prior.** This global increasing-time graph uses the existing TC simultaneous-plateau idea from [RR-R50][prefix] and constant-corridor integrality from RR-R49. The changed obligation is ALL rise placements and actual periodic closure on the stated height-one row, not another certificate on one motif.

## 5. LA3 — same-plateau local transitions and full return inclusion

Let $p<q$ be consecutive height-zero rise starts, with left state $r=x_p$. Every supported height-one profile has exactly one high plateau

```math
K\in\{1,\ldots,q-p-1\},\qquad
L_i=\mathbf1_{\{p+1,\ldots,p+K\}}(i)\quad(p\le i\le q).
```

Write $d=q-p$, and define

```math
P=2\,3^d,\quad Q=2^{m_q-m_p+1},\quad
C_K=\sum_{i=p}^{q-1}2^{m_i-m_p}3^{q-1-i}\,2^{1-L_i(K)}.
\tag{LA3-transfer}
```

For a common local distribution the endpoint satisfies $Qs-Pr=\mathbb E C_K$. The sequence $C_K$ strictly decreases with $K$.

At the ORIGINAL rise-end anchor $p+1$, the state is $(3r+1)/2$. Its original successor prediction fixes

```math
f_p(r)=3+a_{p+1}-\nu_2(9r+5).
```

For $q\ge p+2$, values zero and one permit respectively $K=1$ and $K\ge2$; every other value rejects. At the ORIGINAL next rise start $q$, filter those SAME plateau lengths by

```math
2^{1+a_{q-1}+\mathbf1_{\{K=d-1\}}}s\bmod9\in\{4,7\}.
\tag{LA3-pre}
```

Only then take the closed interval between their extreme $C_K$ values. Keep every positive odd-unit $s\equiv3\pmod4$ in that interval, and every possible next mechanically allowed rise $q$. The same-source bound $s<2m_{\rm mech}$ is valid for these height-zero original anchors and may be imposed. It follows from the positive Green map and its mechanical-source bound, not from assigning the mean root to each atom.

For $g=1$, set $q=u-1$ and $s=(4x-1)/3$, with terminal height zero. The same filters apply, without a rising-residue requirement on $s$. In the present slope domain, G25 requires $\max(L_{u-3},L_{u-2})\ge f([x]_{108})$ with the inherited table. In the last plateau this is automatic for floor zero, requires $K\ge d-2$ for floor one, and is impossible for larger floors. Thus it is imposed on the SAME final plateau before convexification.

For $g=2$, the last suffix is constant height one by LA2. Set $q=u-1$, $s=(8x-1)/3$ and use $K=d-1$ for its SOURCE cells. The endpoint itself has height one, so the exact closing equation is

```math
2(Pr+C_{d-1})=Qs.
\tag{LA3-high-terminal}
```

Here $d=1$ is permitted: the last rise endpoint is the terminal original anchor. Its successor is phase zero, hence its predicted height is zero. For $d\ge2$, the rise-end successor has height one. The original terminal PRE condition uses predecessor height zero when $d=1$ and one otherwise; its exponent must remain positive. These boundary cases are included in both implementations.

**LA3 soundness theorem.** Every height-one R1 witness gives a path from the LA1 first node to a root-pinned terminal in H1-RETURN/R0.

**Proof.** Each interval above contains all local restrictions of the actual common distribution; its mean endpoint therefore lies in the filtered interval. Enumerating every possible next rise and keeping the same actual endpoint preserves that witness's complete chronological chain. The first fixed corridor is LA1. The two terminal cases exhaust $g=1,2$ and use the actual original terminal response, not an independently supplied port. The finite graph has strictly increasing temporal indices, so every possible rise count is represented. Omitting the remaining global constraints and merging nodes can add paths, but cannot delete the path of a genuine R1 witness. QED.

No source determinization is presumed in the mixed middle. Empty return therefore rejects the whole record class; a nonempty return would not prove even one globally consistent source.

## 6. LA4 — every height-at-most-one record on (65,41) is rejected

**Finite-certificate theorem, author proof plus exact executions; independent semantic review pending.** On $(n,u)=(65,41)$, for EVERY original record $\theta$ with $H\le1$ and EVERY original candidate root,

```math
\mathscr R^{\rm CR03-R1}(\theta,x)=\varnothing.
\tag{LA4}
```

Equivalently, any full R1 escape on this row must have $H\ge2$. This is not height-unrestricted row exclusion.

The exact mechanical root is

```math
m_{\rm mech}=\frac{364625035073295549935}{420491770248316829},
\qquad 434\le x\le867\quad(H=1).
```

The original root/terminal congruences leave 72 root/terminal pairs. After the terminal-unit, applicable G25 and first-corridor tests, 20 pairs enter the graph. Across them, the complete graph has 73 reachable original rise states and ZERO terminal returns. LA3 proves that every possible height-one R1 witness would appear in this outer graph; its empty return proves rejection. The mechanical $H=0$ singleton has root $m_{\rm mech}$, which is not an integer, so it is rejected separately.

### Exact evidence and distinct implementations

[Primary integer-transfer program](../code/height_one_return.py) uses $(P,Q,C_K)$ and the first-exponent-mismatch selector. [Second program](../code/verify_height_one_return.py) imports no primary module: it enumerates all possible first rises directly, propagates Fraction states through their fixed prefixes, and computes every deterministic corridor endpoint by sequential Green recurrence. It then filters literal source heights and takes exact intervals. Both include the high-terminal endpoint normalization and the adjacent-terminal case.

Their [primary output](../data/height-one-return.json), [second output](../data/height-one-return-verification.json), and [exact comparison](../data/verification-summary.json) agree root by root on the first rise, graph-state count, edge count, and absence of return. Primary discovery examined 286 first-filtered endpoint candidates; the second implementation examined 569 broader raw candidates. These are different internal counters, not a discrepancy. The second output lists the actual reachable nodes for independent replay.

The [reverse-collar audit](../code/collar_audit.py), [output](../data/collar-audit.json), compares LA2 with independently enumerated constant-high suffixes on all 36 $g=2$ root pairs; 24 have a unit terminal. Agreement is exact. Forward-selector checks are in the second graph program. These are same-author checks, NOT external independent review of the mathematical statements.

### Preserved failures and correction

The earlier two-rise and fixed-initial-island attempts found no candidate; their negative outcomes concern only their stated search domains and are not premises of LA4. One initially listed row had $D<0$, causing an assertion before the first search; the revised program skipped the three out-of-core rows without replacing them. At $(65,41)$ the two-TOTAL-rise case is already rejected by the imported G1/G17 inequality $65\le64$. This is not new mathematics, nor a refutation of HAWK2's distinct rank-one residual formulation.

The first graph version had a reversed terminal-dependent first-rise upper-index guard. The correct allowed maxima are $p\le u-3$ for $g=1$ and $p\le u-2$ for $g=2$. The corrected guard was recorded before verification, both original versions are preserved, and the exact root-by-root comparison confirms that this fixed run's outcome did not change: its possible first rises were only one and three. The separate explicit-first-rise implementation uses the correct range from its construction. This correction is disclosed rather than treating an untested boundary as sound.

The [run record](../run.md) contains preregistrations, commands, resource limits and all outcomes. No dependency installation, paid job, enlarged root range, or unbounded search occurred. No positive full-witness branch was reached or experimentally validated.

## 7. Consequence, prior and next discriminator

| Claim | Strongest prior | Genuine change / limitation |
|---|---|---|
| LA1 root-forced first rise | Whole fixed-corridor integrality; parity cylinders; original all-rise selector | Makes leading structure a function of the actual root, at arbitrary global height; not a new edge law |
| LA2 terminal-maximum reverse selector | Same integer-island argument and original modulo-nine unit arithmetic | Fixes the last rise in the exact $g=H+1$ stratum; fails to cover lower terminal heights |
| LA3 complete H1 return inclusion | RR-R50 TC local intervals | Composes ALL rise placements with the actual periodic terminal, not one prescribed motif; still an outer model |
| LA4 whole H1 row class | LA3 plus exact finite evaluation | Rejects every height-one record on the one stated row; no arbitrary-height or unbounded-row theorem |
| Full periodic relaxed escape | Frozen R1 | Not constructed; higher-height source coupling remains unresolved |

**HAWK2 / COBR3 / ORCA3:** at the benchmark row, a proposed full escape must have height at least two; at any row/root its first rise must obey LA1. Terminal-maximum escape additionally has the reverse forced collar LA2. These are SAME-root obligations, not independently selectable boundary conditions. The finite lower-height obstruction does not force useful good-region density at higher heights.

**TIGR2 / FOX2 / IBEX3:** the fixed-prefix large-state lifting controls remain compatible with this result: the graph imposes the actual periodic end pin and covers all rise placements within the stated row/height class. LA1 and LA2 give root-adaptive boundary structure without assuming the six-rise motif. No all-state local ban or retrospective strengthening of RR-R50 is asserted.

**RAVN2 / independent reviewer:** audit LA1/LA2's use of ORIGINAL endpoints; LA3's entire-rise-language inclusion and the SAME filtered plateau; and the high-terminal normalization and first-rise boundary in LA4. Replay either small exact program. A finite count audit alone does not establish the outer-model inclusion. All new LA claims await independent semantic review.

The next full-witness discriminator is a higher-height periodic source satisfying these collars and every original clause, rather than separate open integer segments or another supplied-tuple hull calculation. All terminal strata not covered by LA2 remain explicitly open at the general analytic level.

[r1]: ../../../../../descent-completion/relative-response/results/RR-screened-carrier-model.md
[r0]: ../../../../../descent-completion/relative-response/results/RR-saturated-carrier-model.md
[car]: ../../../../../descent-completion/relative-response/results/RR-common-carrier-model.md
[islands]: ../../../../../descent-completion/relative-response/results/RR-integer-island-results.md
[prefix]: ../../../../../descent-completion/relative-response/results/RR-root-prefix-results.md
