# Unbounded Trajectories — Work Ledger 02

Date opened: 2026-07-15

Status: active append-only work ledger

This is the active successor to
[`unbounded-trajectories-work.md`](./unbounded-trajectories-work.md).  The first
volume remains the historical record through the initial prefix-ceiling probes,
AB-envelope correction, active-limiter accounting round, and IA
reorientation.

New entries begin with `Entry 1` and are appended sequentially at EOF.  Exact
claims and bounded computational results are promoted to
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md);
forward strategy is maintained in
[`prefix-no-drop-ceiling-directions.md`](./prefix-no-drop-ceiling-directions.md).
Raw probe records and factual summaries remain under
`working_data/unbounded_trajectories/`.

## Seed Context

### Problem

For a finite parity word $w$ of length $n$ with $u$ one-bits,

```math
T_w(x_0)=\frac{3^ux_0+\rho(w)}{2^n}.
```

At every positive-denominator prefix time $t$, define

```math
D_t=2^t-3^{u_t}>0,
\qquad
P_t(w)=\frac{\rho(w[:t])}{D_t}.
```

For the declared prefix set $\mathcal S(w)$,

```math
F_{\mathrm{eff}}(w)
=
\min_{t\in\mathcal S(w)}P_t(w).
```

If all selected prefixes remain above the window start, then
$x_0\le F_{\mathrm{eff}}(w)$.  The objective is to turn useful windows from a
hypothetical least-start unbounded trajectory into either cumulative descent
or rigidity incompatible with a nonperiodic integer orbit.

### Established Inputs

The governing results file records:

- the prefix affine identity and positive-denominator ceiling;
- the effective no-drop implication;
- the active-limiter accounting identity on its shared prefix domain;
- prefix-cylinder pinning modulo $2^n$;
- the exact finite effective-extremality census on $43$ declared rows;
- the five-seed loss-avoidance panel;
- the handoff smoke diagnostic and active-limiter sign calibration.

Two corrections are fixed:

1. raw endpoint ceiling is not AB-extremal because of finite boundary
   artifacts; $F_{\mathrm{eff}}$ is the surviving comparison quantity;
2. limiter migration is nonnegative, but the active-compression term can be
   negative and is not a monotone obstruction without another inequality.

No established result excludes an unbounded trajectory.

### IA Boundary

Current IA supplies reusable affine, parity-cylinder, AB-envelope, and Green-
response infrastructure.  Its canonical rooted cycle loss, legal bridge
language, and sparse residue nonattainment are cycle-specific.  An exact
state/phase repeat obtained here creates a cycle candidate; its discharge
depends on a cycle theorem proved for that candidate's class.

The verified basin $X_{\mathrm{known}}$ becomes relevant only after an actual
trajectory entry below it is proved.  A small effective ceiling is a constraint
on the window start, not itself an attained orbit value.

### Current Work Order

1. State a proof-facing ending-zero boundary convention for effective AB or
   replacement-envelope extremality.
2. Determine whether the existing $n\le32$ exact panel certifies that precise
   convention or requires a corrected finite rerun.
3. Formulate one deterministic useful-window selection rule for a least-start
   unbounded trajectory.
4. Derive exact overlap bookkeeping before treating effective losses as
   cumulative.
5. Specify a falsifiable multiscale rigidity certificate using limiter phases,
   prefix transport, and exact nested residues.
6. Keep any terminal cycle handoff conditional on the cycle theorem actually
   available.

### Computation Discipline

Each computation must answer one stated structural question and preserve its
exact domain, selection policy, streamed records, logs, and factual summary.
Do not use a compute entry to choose the proof architecture.  Add one compact
ledger entry after a computation round is complete, not one entry per run.

## Entry 1 — 2026-08-01 — Open-Shadow And Signed-Descent Reorientation

### Request And Scope

The user asked to resume the unbounded-trajectory problem ahead of a possible
closure of the coprime and noncoprime IA obstruction branches, using the latest
IA methodology and especially the signed-descent-polygon mechanics. The round
was authorized to derive, conjecture, and run theorem-facing probes, and to
establish the standard results, empirical-results, work-ledger, and source
stack.

This entry records the theory round. It does not reconcile the canonical
directions file, IA debt matrices, root TODOs, state packets, or navigation.

### Audit Of The July Starting Point

The July prefix-ceiling work remains useful provenance, but four limitations
prevented it from serving as the current theorem-facing architecture:

1. all five “above $10^{15}$” starts lie below the now imported verified basin
   $2^{71}$;
2. the sampled windows were not uniformly selected as actual no-drop
   future-minimum excursions;
3. the strict-winner extremality falsifier did not test whether non-AB words
   co-maximize the declared statistic; and
4. the handoff smoke compared shallow local residues, not a global CRT large
   enough to determine a state.

The older active-limiter sign correction was retained: limiter migration is
nonnegative, but active compression can be negative. The current results keep
the exact July identities as UT-R1--UT-R5 while superseding
$F_{\mathrm{eff}}$ theorem-facing with the defect-sensitive floor lift and
rational shadow.

### Exact Theory Return And Audit

Parallel open-ended theory and independent algebra audits produced the
following promoted chain. Every item was rechecked against the current AB,
cycle-bounds, CRF, selector-phase, and SDP result statements before promotion.

| Result | Status | Content retained |
|---|---|---|
| UT-R6 | Proved | A least unbounded start has a canonical strictly rising ladder of odd suffix minima; its trajectory tends to infinity and has no repeats. |
| UT-R7 | Proved | For a ladder excursion, $\rho_t=D_tm+2^tH_t$ with the parity-sharp interior height $H_t\ge d+1+w_t$; positive and negative $D_t$ have explicitly different inequality directions. |
| UT-R8 | Proved using imported AB/CB/CC results | The rational periodic shadow strictly dominates every state of a positive-$D$ no-drop excursion, so $x<m(w)\le M(n,u)<0.211n^{14.3}$ for $n\ge4$; CRF bridge loss and support walls transfer without divisibility. |
| UT-R9 | Proved | A first positive-$D$ prefix is an ending-zero, top-row, near-resonant crossing; its resolved factors are injective, its sufficiently long word is nonmechanical, and for $n\ge505$ its quarter-cut suffix pins the internal state exactly. |
| UT-R10 | Proved using Siefken Proposition 31 | The suffix ladder aligns exactly with finite $\Psi_+$ segments. Positive total bare deficit on a no-drop segment obeys $N^{-13.3}\le\Delta\ln2<k/r_{\min}$ and hence $r_{\min}<kN^{13.3}$. |
| UT-R11 | Computer-assisted proved | The only nondecreasing positive-denominator one-block $\Psi_+$ transition is the fixed point $1\mapsto1$; every such block from $r>1$ strictly descends. |
| UT-R12 | Proved | The open descent path matrix has rectangular Smith form all ones. Cyclic torsion appears only on closure, and its open residual is the endpoint charge $D\mid(x_n-x_0)$. A two-sided descent word pins a centered state modulo $2^{N_+}3^{P_-}$. |

The central new comparison is UT-R8:

```math
X_t-x_t
=
\frac{3^{u_t}}{2^t}
\frac{2^n(x_n-x_0)}D>0.
```

It repairs the July concern that cyclic minimax could not be used on a finite
trajectory. The cyclic word is used only to construct a positive rational
comparison profile; neither integer closure nor cyclic divisibility is
assumed.

The principal SDP boundary is equally important. For the open path matrix,
the first- and last-deleted maximal minors are respectively powers of two and
three, so their gcd is one. IA torsion is created by closing the path. In the
physical word,

```math
\rho(w)=Dx_0+2^n(x_n-x_0),
```

and therefore the cyclic obstruction vanishes precisely when the endpoint
displacement is zero modulo $D$. Closing both IA obstruction branches does not
by itself exclude an open rising trajectory.

### Proved One-Block Reduction Before Computation

For one $\Psi_+$ block, positive $D_{p,h}$ and nondecrease give

```math
D_{p,h}M\le2^h-1,
\qquad
h=\left\lceil p\log_2\frac32\right\rceil.
```

CC-R11 then gives

```math
2^p<1000(2p)^{13.3},
```

which fails at $p=200$ and increasingly thereafter. Thus the proposed
one-block statement was reduced before execution to the exact finite domain
$1\le p\le199$.

### Open Claims And Proposed Research Interfaces

The theory pass proposed the following debts. They are recorded as open and
have not been promoted into the canonical directions file:

1. exclude an infinite supercritical ballot tail
   $u_t>t/\lambda_3$ at every future-minimum prefix;
2. prove positive total bare deficit on a useful multi-block no-drop segment,
   or control a genuine additive-correction rescue;
3. quantify the loss below $M(n,u)$ forced by pairwise distinct resolved
   factors;
4. translate that factor complexity into bridge support, coarea, SDP cell
   count, or semimodule generator excess;
5. manufacture endpoint-charge zero or direct descent rather than importing
   cyclic IA nonvanishing; and
6. seek a generalized tight-ray return theorem for $2^pM-1$ with controlled
   odd quotient $M$.

These claims define the residual boundary; they are not a research-direction
selection or an unbounded-trajectory exclusion.

### Documentation Disposition

The theorem chain was promoted to
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md),
the source locators to [`sources.md`](./sources.md), and finite observational
findings to
[`unbounded-trajectories-emp-results.md`](./unbounded-trajectories-emp-results.md).
The July directions file was intentionally left unchanged pending an explicit
strategy-reconciliation request.

## Entry 2 — 2026-08-01 — Exact Open-Descent Computation Round

### Structural Questions

The completed round tested two narrowly stated questions:

1. On two exhaustive odd-start panels, can a no-drop prefix of the exact
   positive descent map $\Psi_+$ survive when its cumulative bare multiplier
   is not expanding?
2. On the analytically exhaustive one-block exponent domain, which
   positive-denominator blocks can fail to decrease?

### Implementation And Verification

The shared exact transition logic is in
[`collatz/syracuse_descent.py`](../../../collatz/syracuse_descent.py).
The streaming probes are
[`tools/probe_syracuse_first_descent.py`](../../../tools/probe_syracuse_first_descent.py)
and
[`tools/probe_syracuse_one_block_classifier.py`](../../../tools/probe_syracuse_one_block_classifier.py).
Both use arbitrary-precision integer arithmetic and stream row records,
events, checkpoints, metadata, summaries, and visible progress.

Focused tests completed:

```text
tests/test_probe_syracuse_first_descent.py: 4 passed
tests/test_probe_syracuse_one_block_classifier.py: 3 passed
```

The full repository suite was not run, in accordance with repository policy.

### Detached Runs And Results

All runs used the required detached `screen -dmS NAME /bin/zsh SCRIPT`
pattern with stdout and stderr combined in durable logs.

| Session | Exact domain | Completed finding |
|---|---|---|
| `collatz_ut_psi_2p22` | All $2{,}097{,}151$ odd starts $3\le r\le2^{22}-1$ | Every start reached a smaller $\Psi_+$ state; $1{,}560{,}526$ no-drop prefixes were all bare expanding; zero correction rescues. |
| `collatz_ut_psi_hi` | All $2{,}097{,}152$ odd starts $2^{71}+1\le r\le2^{71}+2^{22}-1$ | Every start reached a smaller $\Psi_+$ state; $1{,}561{,}198$ no-drop prefixes were all bare expanding; zero correction rescues. |
| `collatz_ut_oneblock` | Every exponent $1\le p\le199$ and every odd quotient surviving the exact size gate | The unique nondecreasing positive-$D$ solution was $(p,h,M,r,r')=(1,1,1,1,1)$. |

The low panel completed $3{,}657{,}677$ transitions. Its longest first descent
used $52$ steps from $4{,}053{,}039$, and its largest state was
$155{,}679{,}475{,}405$.

The above-basin panel completed $3{,}658{,}350$ transitions. Its longest first
descent used $61$ steps from
$2{,}361{,}183{,}241{,}434{,}826{,}214{,}171$, and its largest state was
$377{,}661{,}727{,}190{,}860{,}783{,}362{,}585{,}463$.

The one-block classifier completed all $199$ exponent rows. Only one odd
quotient survived any exact size gate, and it was the fixed point recorded
above. Combined with Entry 1's analytic cutoff, this discharged UT-R11.

### Artifacts And Boundary

The single reviewed multi-run report is
[`syracuse_first_descent_20260801_summary.md`](../../../working_data/unbounded_trajectories/syracuse_first_descent_20260801_summary.md).
It records every command, launcher, session name, raw CSV, log, live summary,
and SHA-256 checksum.

The two panels are finite exhaustive domains, not a uniform first-descent
theorem. In particular, zero observed correction rescues does not exclude one
at a larger state or longer multi-block horizon. The one-block result is
uniform only because its finite CSV certificate is coupled to the separate
analytic reduction.

## Entry 3 — 2026-08-01 — Independent Proof And Artifact Audit

Two independent read-only audits checked the promoted theorem chain and the
probe/document stack. Their concrete findings were repaired in the current
results, sources, empirical-results, index, tools, tests, and consolidated
summary.

### Mathematical Repairs And Sharpening

1. The CB-R3 strict strip excludes top-row boundary cases with $n/u=2$.
   UT-R8 now handles $(n,u)=(4,2),(6,3)$ directly by their all-$A$ value
   $M(n,u)=1$. For a rising first crossing, lengths $n\le4$ are impossible;
   the remaining boundary pair $(6,3)$ is incompatible with
   $n=\lceil u\lambda_3\rceil$. Thus UT-R9 invokes CB-R3 only in its proved
   strict range.
2. The one-block height estimate now uses

   ```math
   -\log_2(1-2^{-p})\le1,
   ```

   retaining the strict preceding inequality at $p=1$.
3. Returning from the conservative CC-R11 reduction to the stronger absolute
   UT-S2 statement gives, with $N=p+h$,

   ```math
   \frac12N^{-13.3}2^N\le D_{p,h}<2^h,
   \qquad
   2^p<2(2p)^{13.3}.
   ```

   This already fails at $p=128$ and increasingly thereafter. The analytic
   domain is therefore $p\le127$; the completed run through $p=199$ contains
   $72$ extra certificate rows.
4. The factor-complexity onset was made explicit. The elementary bounds
   $\beta_{\mathrm{rec}}<0.37$ and
   $0.211n^{14.3}+1<n^{14.5}$ prove $B_n<n/2$ for every $n\ge1400$.
5. The asymptotic endpoint-charge comparison was restricted explicitly to the
   first-crossing top row where UT-R9's height cap applies.

### Documentation And Artifact Repairs

The empirical definition now excludes the empty prefix, the CRF source map is
assigned to UT-R8 where it is used, and the results file contains the compact
external bibliography required beside the full source register. Bařina Table
10 remains the strict $2^{71}$ locator without attributing the same wording to
the conclusion.

The consolidated report now records all exact `screen -dmS` launches and
status-check commands. Per-run Markdown files are named `*_status.md` and are
streaming checkpoint/status artifacts; the sole reviewed multi-run
`*summary*.md` is
[`syracuse_first_descent_20260801_summary.md`](../../../working_data/unbounded_trajectories/syracuse_first_descent_20260801_summary.md).
The description of the census now says two disjoint panels totaling more than
four million starts, not one consecutive interval.

The artifact audit independently matched every checksum, command, domain,
cardinality, transition total, no-drop total, extremum, completion flag, local
link, and the cross-document $n\ge1400$ statement.

## Entry 4 — 2026-08-02 — Endpoint-Charged SDP Import And Frontier Sharpening

### Import Question

The new signed-descent-polygon ledger was audited against the open
first-positive-denominator segment. The question was not whether the cyclic
IA obstruction itself transfers, but which positive-mass, rung, carry, and
bottom-support proofs use only finite legal-bridge algebra after the endpoint
charge is retained explicitly.

### Proved Open-Path Promotions

The completed audit promoted UT-R13--UT-R21. The principal exact statements
are:

1. for endpoint rise $e=x_n-m>0$,

   ```math
   \frac D{2^n}m
   +e
   +\frac{W_{\mathrm{row}}(I(L))}{6\cdot2^n}
   <\frac u3,
   ```

   so $e<u/3$ and the physical word lies on an exact endpoint-charged
   $24D$ ladder;
2. fixed charge, rather than charge zero, is enough for unique rung decoding
   and neutral-filter translation;
3. on coprime rows the endpoint target becomes the explicit inhomogeneous
   Knight/flat-core class, and a neutral child translates
   $(m,m+e)$ to $(m+4d,m+4d+e)$;
4. every comparable charged pair has the full SDP-R18k carry corridor,

   ```math
   \nu_2(d)=p+U_p-L_p-2,
   \qquad
   \nu_3(d)\ge u-q-1,
   ```

   with adjacent comparability possible only when
   $\varepsilon\ge\log_2(28/27)$;
5. a decoded charged ground has a unique first-phase pin and fewer than
   $48$ supported phases; and
6. one bottom gap forces exactly $L=e_p$ or
   $L=e_p+e_{p+1}$.

The charged-ground residue need not be primitive. Its exact replacement is

```math
\gcd(G_e,D)=\gcd(M_{u,z}-2^ne,D),
\qquad
\gcd(\gcd(G_e,D),e)=1.
```

Thus endpoint-target and charged-ground nonprimitivity occupy disjoint prime
sets. The exceptional case $G_e=D$ was kept explicit: the mechanical empty
ideal then shares the charge and is a virtual lower rung, rather than a
nonzero rung in UT-R14's strict ladder.

### Scope Boundary

The following new SDP conclusions remain cycle-facing and were not promoted:
the $1867$ support floor, the $934$ bottom-gap floor, the $1915/48$ ground
separation, its verified-basin period consequence, the zero-target SDP-R18i
resultant, and the resulting exclusion of cycle-facing no-wrap rungs at level
at least two. In the open problem, a no-wrap first-crossing profile on level
at least two collapses to two sparse families but is not thereby excluded.

The fixed-charge ladder and positive mass hold on every gcd branch through
SDN-R3a. The bottom-gap trichotomy, charged phase pin, carry corridor, and
support wall promoted here remain coprime statements. Extending comparable
filter and bottom-antichain control to torsion sheets is still an explicit
proof debt.

## Entry 5 — 2026-08-02 — Exact Charged-Frontier Computation Round

### Declared Predicates

The completed round tested two theorem-facing predicates.

1. On complete small top rows, a realizable rising strict-first-crossing
   profile above the strict nonzero charged ground should contain a lower
   nonzero same-charge profile; any such child should retain the UT-R15
   strict ballot condition.
2. In the exact UT-R21 sparse shapes $L=e_p$ and
   $L=e_p+e_{p+1}$, the least positive parity-cylinder representative should
   not have positive endpoint rise. Coprime rows are the theorem domain and
   noncoprime rows are recorded separately as controls.

### Implementation And Focused Verification

The full legal-bridge tool is
[`tools/probe_ut_charged_bridge.py`](../../../tools/probe_ut_charged_bridge.py),
with focused tests in
[`tests/test_probe_ut_charged_bridge.py`](../../../tests/test_probe_ut_charged_bridge.py).
It distinguishes UT-R14's strict nonzero ground from UT-R19's mechanical
virtual rung, checks exact UT-R13 slack, stratifies gcd branches, verifies the
physical UT-R15 translation directly, binds resume state to source and
mechanics hashes, and streams durable attempt-tagged partial chunks through
every expensive row stage.

The sparse tool is
[`tools/probe_ut_sparse_charged.py`](../../../tools/probe_ut_sparse_charged.py),
with focused tests in
[`tests/test_probe_ut_sparse_charged.py`](../../../tests/test_probe_ut_sparse_charged.py).
It enumerates every legal singleton and adjacent-pair bridge on the declared
top rows, reconstructs the exact parity cylinder, verifies the affine
endpoint independently, separates coprime and noncoprime rows, and streams
candidate, witness, row, event, checkpoint, metadata, and live-status
artifacts.

Focused verification completed before production:

```text
tests/test_probe_ut_charged_bridge.py: 6 passed
tests/test_probe_ut_sparse_charged.py: 5 passed
Ruff format check: passed
Ruff check: passed
```

The full repository suite was not run, in accordance with repository policy.

### Exact Finite Results

The complete bridge census covered all $12$ top rows $3\le u\le14$, of which
$8$ are coprime and $4$ noncoprime. It enumerated $55{,}321$ legal profiles,
including one mechanical profile per row, and scored $55{,}309$ nonzero
profiles in $55{,}303$ charge fibers. Among $30{,}081$
strict-first-crossing ballot profiles, none realized positive endpoint rise.
Consequently H1 had no eligible source. The sole strict nonzero comparable
child edge occurred on the noncoprime control row $u=10$, moved from charged
level $3$ to level $1$, preserved the strict ballot condition, and had
endpoint rise $-2802$ at both endpoints. No mechanical virtual child edge
occurred.

The sparse census covered every row $3\le u\le500$: $306$ coprime and $192$
noncoprime rows. Its two completed runs enumerated $145{,}534$ legal sparse
profiles, comprising $73{,}016$ singletons, $72{,}518$ adjacent pairs, and
$124{,}251$ profiles with exactly one bottom gap. Of the total, $89{,}396$
profiles lie on coprime rows and $1{,}272$ satisfy the strict-first-crossing
ballot predicate. No candidate on either gcd stratum had positive canonical
endpoint rise. The largest endpoint rise was $-2$, at the adjacent profile
$(u,p)=(4,2)$; among one-bottom profiles it was $-3$, attained by the
singleton $(u,p)=(3,2)$ and the adjacent profile $(u,p)=(5,2)$. There were
no proved-interface violations.

### Artifacts And Exact Boundary

All three runs used detached `screen -dmS NAME /bin/zsh SCRIPT` launchers and
combined stdout/stderr logs. The sole reviewed multi-run report is
[`ut_charged_frontier_20260802_summary.md`](../../../working_data/unbounded_trajectories/ut_charged_frontier_20260802_summary.md).
It records the exact launch commands, session names, status checks, domains,
counts, raw JSONL/JSON/status/log paths, source bindings, and SHA-256
checksums. UT-E2 promotes only the program-shaping sparse finite result.

The full bridge result is exhaustive only through $u=14$ and cannot establish
comparability for a rising source because none occurs there. The sparse
result is exhaustive only for the singleton and adjacent-pair families
through $u=500$. It says nothing about wrap profiles, exceptional
multi-bottom no-wrap profiles, arbitrary charged atoms, or the unproved
torsion-sheet bottom reduction. Neither finite result excludes an unbounded
trajectory.

## Entry 6 — 2026-08-02 — Charged Open-Descent Strategy Reconciliation

### Directions Migration

The workspace was migrated to the sequential direction-epoch model already
used by integer admissibility. The former monolithic directions document is
preserved without strategic rewriting as the frozen
[`directions/ut-directions-01.md`](./directions/ut-directions-01.md).
Its old canonical path,
[`prefix-no-drop-ceiling-directions.md`](./prefix-no-drop-ceiling-directions.md),
is now a stable pointer to the one active epoch and its frozen predecessors.

The charged open-descent framing is the sole active
[`directions/ut-directions-02.md`](./directions/ut-directions-02.md).
The dated
[`reconciliation snapshot`](./snapshots/ut-charged-open-descent-reconciliation-2026-08-02.md)
freezes the accepted UT-R6--UT-R21 spine, the SDP transfer boundary, the
branch reduction, the residual debts, and the exact finite computation
boundary at the epoch change.

### Accepted Program Framing

The lead reduction now starts with the least-unbounded suffix-minimum ladder
and splits into:

1. an infinite realized supercritical-ballot tail; or
2. a first positive-denominator crossing, where multi-block correction rescue
   and endpoint-charged geometry must both be closed.

The second branch retains four coprime charged classes: mechanical,
wrap/skip-multiple, one-bottom sparse, and exceptional multi-bottom no-wrap.
The positive mass and fixed-charge ladder hold on every gcd branch, but the
bottom/carry reduction remains a separate noncoprime sheet debt.

UT-E2 sharpens the immediate one-bottom target without changing theorem
status. The next narrow proof objective is a uniform sign theorem showing
that every legal singleton or adjacent-pair top-row word has negative
canonical endpoint rise. A direct cylinder-numerator inequality or a charged
inhomogeneous polynomial argument is admissible; the cycle-only zero-target
resultant is not. The completed bridge census does not justify universal
comparability because its rising-source predicate was vacuous.

### Residual Priorities

Direction 02 records four P0 debts: multi-block correction rescue, coprime
charged crossing geometry, noncoprime charged sheet geometry, and infinite
supercritical-ballot exclusion. Charged translation/no-lift recurrence is P1
and generalized tight-ray return is P2. No reconciliation statement is a
boundedness claim.

## Entry 7 — 2026-08-02 — Support Rigidity, Sparse Closure, And Charged Sheet Gates

### Frontier Question

After the Direction 02 reconciliation, the newest SDP and SDN ledger results
were re-audited against the open first-crossing problem. The push asked four
separate questions: whether factor injectivity forces large bridge support,
whether that mechanism closes the one-bottom finite certificate, which new
sheet-seam statements survive nonzero endpoint charge, and whether the
zero-target consecutive-core resultant has a valid charged replacement.

### Proved Promotions

The completed proofs are recorded as UT-R22--UT-R25.

1. **UT-R22, proved.** If $s=\sigma(L)$ and

   ```math
   B_s(n)=\left\lceil s+2+14.3\log_2n\right\rceil,
   ```

   then every rising first crossing on the hypothetical least-unbounded
   ladder satisfies

   ```math
   n\le(2s+2)B_s(n).
   ```

   The resulting explicit support floor is

   ```math
   s>
   \frac{
   \sqrt{(A_n-1)^2+2n}-(A_n+1)
   }2,
   \qquad
   A_n=3+14.3\log_2n.
   ```

   On nonzero coprime crossings this transfers to explicit square-root-scale
   bottom-count and endpoint-slack floors. Combining the support barrier with
   the uniform no-wrap support ceiling proves that every coprime rising first
   crossing with $n\ge65{,}536$ is nonzero and wrap.
2. **UT-R23, computer-assisted proved.** For either one-bottom shape
   $L=e_p$ or $L=e_p+e_{p+1}$, an analytic factor-complexity argument excludes
   $n\ge505$. The remaining domain has $u\le335$ and is contained in the
   exact sparse run through $u=500$. The exact checker found no positive
   canonical endpoint rise, and later representatives in the same parity
   cylinder lower the rise by $kD$. The coprime one-bottom no-wrap class is
   therefore empty.
3. **UT-R24, proved.** On positive noncoprime rows, the charged seam weight is
   at most $24(j+1)D$ on rung $j$; the physical seam count is smaller than
   $4(u-3e)$; and a ground seam forces
   $\varepsilon>\log_2(25/24)$. No nonempty neutral filter can be supported
   only on the distinguished bottom seam antichain. A positive seam has exact
   dyadic carry $sn_0-h_s$, while a zero seam forces an extra carry and cannot
   return to the physical start.
4. **UT-R25, proved.** On the coprime nonterminal consecutive-core domain,
   the explicit nonzero-charge polynomials

   ```math
   A=X(2+X^m-X^{m+\ell})-12e(X-1)
   ```

   and

   ```math
   F=X^{u-m}-X^\ell+1-6eX^{u-m-1}(X-1)
   ```

   have a nonzero integer resultant divisible by $D$. The recorded Hadamard
   bound keeps the endpoint coefficient $e$ explicit, but does not yet
   contradict divisibility.

The same audit strengthened the already named interfaces without changing
their labels. UT-R19's phase pins apply to both temporal ends of every decoded
charged rung, its gcd type persists along the ladder, and $G_e=D$ supplies a
virtual empty level $-1$ for every decoded nonzero rung. UT-R20's carry
corridor retains the terminal ternary pin, and UT-R21.6 gives the additional
dyadic carry for one-bottom parents used before UT-R23 closes that class.

### Direct Finite Certificate For UT-R23

UT-R23 cites the raw exact certificate rather than treating empirical UT-E2
as a proved premise. Both runs bind source SHA-256
`b3730945b1e820c3949aae044a67115deceffa8f5f8bbb41862c9e17f0010c00`.
The candidate-file hashes are

```text
538576631890c804e30279ef27f34f9b6478ce243fd9a18614be871a2ac309ed  ut_sparse_charged_u250_20260802_candidates.jsonl
d4e540be88479e380892b93e14fce8094f01fc7d0c0c26acf322f7a13598bd4a  ut_sparse_charged_u251_500_20260802_candidates.jsonl
```

and the row-file hashes are

```text
3a46e23d32100ece1938f9c33a84568d9f3e795c544de86fb17ead383a4b4298  ut_sparse_charged_u250_20260802_rows.jsonl
79e8fcb2b1f941a2a6b53c5c7d2a288966ff91810c3f1e09f32f389f28326a75  ut_sparse_charged_u251_500_20260802_rows.jsonl
```

The literal launch commands, metadata, raw paths, and verification boundary
remain in
[`ut_charged_frontier_20260802_summary.md`](../../../working_data/unbounded_trajectories/ut_charged_frontier_20260802_summary.md).

### Program Consequences And Boundaries

The coprime frontier has changed materially. One-bottom no-wrap is closed,
and every coprime rising first crossing with $n\ge65{,}536$ must be nonzero
wrap. The remaining no-wrap work is a finite mechanical front and an
exceptional multi-bottom domain below that horizon; the numerical horizon by
itself is not a tractable enumeration. The lead infinite-row coprime target
is now wrap geometry, using square-root-scale support, bottom count, endpoint
slack, factor injectivity, rung phase pins, and the charged resultant gate.

On noncoprime rows, bottom-seam-antichain filters are closed and the physical
seam/carry interfaces are exact. Pure strict-interior and mixed
bottom-seam--strict-interior filters, and a sheet-level bottom reduction,
remain open. SDN-R7c's $55/96$ cofactor floor
does not transfer: its needed cofactor divisibility is equivalent in the
charged fiber to $D_{\mathrm{cof}}\mid e$, while
$0<e<u/3<D_{\mathrm{cof}}$. Cycle-only support floors, basin consequences,
and full-zero closure are likewise not used. UT-R25 is a fresh charged
derivation, not a substitution of SDP-R18i's zero-target polynomial.

The active Direction 02 was updated in place to reflect this post-epoch
frontier movement. Larger sparse censuses are retired. Computation is now
restricted to stated wrap, resultant, analytically reduced finite-front,
mixed/strict-interior sheet, correction-rescue, or recurrence predicates.
None of UT-R22--UT-R25 proves boundedness.

## Entry 8 — 2026-08-02 — Latest SDN Tail Transfer And All-Row Wrap Frontier

### Scope Audit

The newest signed-descent noncoprime ledger tail, SDN-R7e--SDN-R7i, was
re-audited clause by clause against the physical first-crossing fiber. The
useful division is not coprime versus noncoprime, but closure-free positive
mass versus full-zero cofactor content.

Two substantial blocks transfer:

1. SDN-R7f's first/last positive-filter valuations use only the typed positive
   weights and fixed-charge spacing. They therefore give all-row rung phase
   pins, comparable-rung dyadic and ternary divisibility, skip barriers,
   contact windows, a two-sided parent carry lock, and the charged-atom
   equivalence.
2. SDN-R7g's temporal predecessor rule and its support classification before
   cofactor divisibility are also charge-free. They give the all-row bottom
   formula, $\sigma(L)\le2b$, the one-bottom sparse shapes, and the complete
   connected/disconnected two-bottom list.

The full-zero clauses do not transfer. With
$C=D_{\mathrm{cof}}$, the physical endpoint-charge identity gives

```math
4S_c\equiv-2^ne\pmod C,
\qquad
\gcd(S_c,C)=\gcd(e,C),
\qquad
C\nmid S_c,
```

because $0<e<u/3<C$. Thus SDN-R7e's full cofactor content and the principal
SDN-R7h--SDN-R7i conclusions cannot be imported. In particular, their
three-bottom floor, seam vanishing, last-sheet localization,
$\varepsilon>\log_2 3$, and first-sheet ground lock retain endpoint-zero
scope.

### Promoted Results

The audit strengthened UT-R22 and UT-R23 and produced UT-R26--UT-R30.

1. **UT-R22, strengthened.** The support wall now gives the additive all-row
   endpoint-slack bound

   ```math
   u-3e
   >3\frac D{2^n}m
   +\frac{
   \sqrt{(A_n-1)^2+2n}-(A_n+1)
   }{8\cdot2^\varepsilon},
   ```

   together with an explicit charged-level lower bound.
2. **UT-R23, strengthened in scope.** Its analytic tail and exact finite
   certificate exclude the two one-bottom temporal shapes without using
   no-wrap or coprimality. UT-R26 records the resulting all-row conclusion.
3. **UT-R26, computer-assisted proved.** Ordinary and full-sheet ideals have
   the same temporal bottom formula. Every nonzero rising first crossing has
   at least two bottoms; typed no-wrap forces $j\in\{0,1\}$; and
   $n\ge65{,}536$ forces every survivor on every gcd branch to be nonzero,
   wrap, and on $j\ge2$.
4. **UT-R27, proved.** Bottom count itself controls shadow height and binary
   factor complexity:

   ```math
   n\le(4b+2)
   \left\lceil b+2+14.3\log_2n\right\rceil.
   ```

   Hence $b>\tfrac12\sqrt n-O(\log n)$ on every row. The positive bottom
   weights also yield an independent endpoint-slack floor and the all-row
   no-wrap separation
   $\varepsilon>\log_2(49/48)$ and $u>3m/49+3e$.
5. **UT-R28, proved.** Every charged level satisfies

   ```math
   n<65{,}536(j+1)^2,
   \qquad
   j+1>\frac{\sqrt n}{256}.
   ```

   Wrap additionally forces simultaneous support, bottom-weight, and least-
   bottom mass floors, an additive slack term, and a quantitative deficit
   below the mechanical trough.
6. **UT-R29, proved.** The entire closure-free positive-filter carry corridor
   is all-row. In particular, a parent with first dyadic order $r_j^{(2)}$
   and terminal ternary order $\tau_j$ admits only lower skips divisible by
   $2^{r_j^{(2)}}3^{\tau_j}$.
7. **UT-R30, proved.** Two bottoms imply $\sigma(L)\le4$, $H_L\le2$, and
   $n<2048$. Connected supports reduce to ten explicit coefficient types;
   disconnected supports reduce to two height-one components. On noncoprime
   rows these shapes obey the charged cofactor congruence above rather than
   the full-zero divisibility used in SDN-R7h--SDN-R7i.

### Frontier Consequences

The one-bottom branch is now closed on every gcd row, not only in the
coprime no-wrap class. The $65{,}536$ nonzero/wrap/rung-two horizon is also
all-row, and every fixed rung has an effective finite horizon. The infinite
first-crossing frontier is therefore a genuinely charged wrap problem with
square-root-scale support and bottom count, growing rung number, exact
two-sided carry, and explicit endpoint slack. Two bottoms survive only in a
finite front below $2048$ with a small shape list and a charged cofactor gate.

The residual noncoprime problem is no longer to invent a sheet bottom
reduction. It is to exclude pure strict-interior or mixed
bottom-seam--strict-interior neutral filters and to exploit the inhomogeneous
cofactor residue rather than the unavailable full-zero divisibility. On all
rows, the lead wrap alternative remains: force a dynamically usable proper
$24dD$ filter, or exclude a charged atom directly from the physical endpoint,
ballot, factor-injectivity, rung-growth, and carry constraints.

No new computation was warranted in this round. The sparse class is already
closed by UT-R23/UT-R26, and the transferred statements are analytic. Future
probes remain gated on a precise wrap-to-filter, charged-atom, cofactor, or
finite-front falsification predicate. Direction 02 and the canonical indexes
were reconciled to this all-row frontier. None of UT-R26--UT-R30 proves
boundedness.

## Entry 9 — 2026-08-03 — Charge-Zero Specialization And Shared Order-Ideal Audit

### Question And Scope

One deliberately bounded unification round tested whether the cyclic
endpoint-zero system and the charged first-crossing system admit a common
order-ideal descent. The round used exact algebra and theorem-scope audit
only; no probe was run. Its standalone record is the
[`charged-order-ideal` workspace](./charged-order-ideal/), with proved
statements in
[`charged-order-ideal-results.md`](./charged-order-ideal/charged-order-ideal-results.md)
and claim-by-claim checks in the
[`proof audit`](./charged-order-ideal/charged-order-ideal-proof-audit-2026-08-03.md).

### Promoted Shared Results

1. **COI-R1, proved.** For fixed lifted endpoint displacement $e$, the
   normalized order-ideal mass and decoded source lie on one affine leaf:

   ```math
   S(I_j)=G_e+jD,
   \qquad
   x=X_{\star,e}-4j,
   \qquad
   x+4j=X_{\star,e}.
   ```

   The endpoint-zero specialization is exactly the OAC ground, including
   the noncoprime cofactor scaling. Residue charge zero means only $D\mid e$;
   closure at the selected source requires $e=0$.
2. **COI-R2, proved on every gcd row.** Removing a neutral upper filter of
   normalized mass $rD$ sends

   ```math
   (j,x,x+e)\longmapsto(j-r,x+4r,x+4r+e)
   ```

   and preserves $e$, $x+4j$, and $x+e+4j$. The exact ballot criterion is
   also all-row. Every internal noncoprime seam phase is protected, so a
   ballot-safe filter avoids the distinguished bottom seam antichain.
3. **COI-R3, proved.** The open fixed-displacement endpoint matrix has Smith
   form $\operatorname{diag}(1,\ldots,1,D)$ independently of $e$. Its target
   class is $[2^ne]_D$, of order $D/\gcd(D,e)$. On a noncoprime row,
   $\gcd(S,D_{\mathrm{cof}})=\gcd(e,D_{\mathrm{cof}})$; the endpoint-zero
   stratum restores full cofactor divisibility, whereas a physical rising
   crossing has the opposite nondivisibility.
4. **COI-R4, proved.** If a realized word is a proper power $w=v^m$, its odd
   repetition cofactor $C_m$ divides the exact endpoint displacement $e$.
   Hence $C_m\nmid e$, in particular $0<|e|<C_m$, excludes the proposed
   repetition. A strict rising first crossing is primitive already from its
   first-crossing boundary; the new theorem constrains arbitrary realized
   repeated finite segments.
5. **COI-R5, proved.** A positive least-state, least-period cycle has a
   canonical first positive-denominator cut. A proper cut is precisely a
   rising charged first crossing; a terminal cut is an endpoint-zero
   strict-first-crossing loop and enters OAC whenever it lies in the OAC
   strip. This supplies a common finite object without importing any
   cycle-scale inequality into UT.

### Consequence For The UT Frontier

The all-row local child/ballot interface is closed. In particular, the
former noncoprime question of whether a sheet-neutral child obeys the same
ballot rule is no longer open, and every mixed filter using a distinguished
seam-bottom cell is known to hit the barrier. The residual sheet filter
problem splits cleanly:

1. exclude pure strict-interior neutral filters; or
2. make a barrier-hitting mixed filter yield a state below the source root.

The round does **not** produce a combined coordinate descent. Rung descent
$j\mapsto j-r$ is exactly compensated by source ascent $x\mapsto x+4r$.
For $e=0$, cyclic least-period/least-state minimality can act on the resulting
closed word. For $e>0$, the child is only another finite segment: no proved
map transports the original suffix-minimum or unbounded-tail witness to it,
and ballot failure gives an earlier positive denominator rather than a
below-root state.

### Program Disposition

Keep OAC and UT as separate closure fronts sharing the COI theorem layer.
OAC should continue its endpoint-zero extremal/carry completion; UT should
continue correction rescue, wrap/filter/atom geometry, pure-interior sheet
filters, and the infinite supercritical branch. Reopen a combined closure
program only after proving a continuation theorem for a charged child or a
barrier-hit-to-below-root theorem. Direction 02 was reconciled to this
sharper boundary. No claim here proves trajectory boundedness or excludes
all nontrivial cycles.

## Entry 10 — 2026-08-12 — Fixed-Row Noncompression Reconciliation

### Source And Scope

The user supplied an external GPT assessment of the UT program after the IA
fixed-row noncompression reset.  The exact return is preserved at
[`ut-noncompression-return-2026-08-12.txt`](./snapshots/ut-noncompression-return-2026-08-12.txt),
SHA-256
`f8f0fccd00124fbfb7529f9c64e1a4cbdd45a86f3b28b54f563b69a4f7c0c8cd`.

The return was checked against UT-R6--UT-R30, COI-R1--COI-R4, the active UT
Direction 02, and the IA fixed-row noncompression proof audit and Direction
10.  No computation was requested or run.

### Claim Disposition

| Received claim | Verification status | Disposition |
|---|---|---|
| A least unbounded orbit supplies infinitely many strictly increasing suffix minima | already proved | retain UT-R6 |
| Each suffix minimum has the supercritical/crossing split | already proved | retain UT-R9 |
| A positive-deficit completed-block crossing from $m_j$ obeys $0<\Delta_j<k_j/(m_j\ln2)$ | proved direct corollary after extending the crossing to its containing Syracuse-block end | promote as UT-R31 with the two-log bound and normalized limit |
| Single-crossing charged transport does not transport the original unbounded tail or force below-root descent | already established scope boundary | retain COI-R2 and UT Section 10; use in strategy |
| The developed single-crossing program is on the same noncoercive footing as IA fixed-row work | strategic synthesis, not an impossibility theorem | snapshot, ledger, and Direction 03 only |
| D1 and cross-crossing recurrence remain viable | open strategic assessment | Direction 03 only |
| Branch A is at least as hard as the original divergence problem | unproved difficulty assessment | snapshot only; not adopted as a theorem or route ranking |
| No fixed-row or charged-bridge proof can work | not established and not claimed by the return's scoped conclusion | explicit nonclaim |

### Promoted Exact Corollary

For a first crossing from every suffix minimum $m_j$, extend the crossing only
through the end of its containing positive Syracuse block. The crossing
already has positive binary deficit, and the extra zero steps preserve that
sign. UT-R6 makes $r_{j,0}=m_j$ the least sampled state and gives a strict
completed-block endpoint rise. UT-R10 therefore yields

```math
0<\Delta_j<\mathcal E_j<\frac{k_j}{m_j\ln2}.
```

The imported two-log bound also gives

```math
N_j^{-13.3}\le\Delta_j\ln2<\frac{k_j}{m_j},
\qquad
m_j<k_jN_j^{13.3}.
```

Since $m_j\to\infty$, $\Delta_j/k_j\to0$ along the full Branch B sequence.
This is UT-R31. It is a bound on repeated rescue, not a block-complexity
bound, recurrence theorem, or boundedness proof. The audit therefore sharpens
the received return: the sign is automatic on the completed-block version of
every Branch B crossing.

### Strategy Reconciliation

Direction 03, **Cross-Scale Suffix-Minimum Dynamics**, replaces Direction 02
as the active epoch.  It promotes three P0 interfaces:

1. turn UT-R31 into infinite-rescue rigidity;
2. exclude an infinite realized supercritical address; and
3. construct a cross-crossing finite-state, well-founded, or complete-state
   recurrence law.

Direction 02 is frozen as the charged open-descent dictionary.  Its wrap,
filter, atom, resultant, sheet, carry, and finite-front problems remain exact
supporting interfaces but are no longer standalone P0 programs without a
connector to the actual suffix-minimum sequence.  This is an explicit
strategy reconciliation, not a mathematical nonviability theorem.
